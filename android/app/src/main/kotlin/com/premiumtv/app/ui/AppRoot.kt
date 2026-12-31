package com.premiumtv.app.ui

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.lifecycle.viewmodel.compose.viewModel
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import android.os.SystemClock
import androidx.compose.ui.unit.dp
import com.premiumtv.app.TvViewModel
import com.premiumtv.app.update.PerfLog
import com.premiumtv.app.data.CategoryGroup
import com.premiumtv.app.data.Channel
import com.premiumtv.app.data.ChannelHealthStore
import com.premiumtv.app.data.LocalChannelSettings
import com.premiumtv.app.data.LocalDirectory
import com.premiumtv.app.data.LocalSelection
import com.premiumtv.app.data.LoadState
import com.premiumtv.app.data.readLocalChannelDirectory
import com.premiumtv.app.data.UnlockResult
import com.premiumtv.app.data.WatchXpState
import com.premiumtv.app.data.WatchXpStore
import com.premiumtv.app.data.XpPolicy
import com.premiumtv.app.data.hiddenChannelCount
import com.premiumtv.app.data.visibleChannels
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.withContext

@Composable
fun AppRoot(viewModel: TvViewModel = viewModel()) {
    // 1.1.49: the theme and XP stores live at the root, so mode/theme changes
    // repaint the whole app in one frame and XP earned in the player is kept
    // in the same state Settings → Themes reads.
    val appContext = LocalContext.current.applicationContext
    val themeStore = remember(appContext) { ThemeStore(appContext) }
    val xpStore = remember(appContext) { WatchXpStore(appContext) }
    var themePrefs by remember { mutableStateOf(themeStore.load()) }
    var xpState by remember { mutableStateOf(xpStore.load()) }
    val systemDark = isSystemInDarkTheme()
    val palette = resolveTheme(
        mode = themePrefs.mode,
        systemDark = systemDark,
        themeId = themePrefs.themeId,
        unlockedIds = xpState.unlockedThemes,
    )

    // Pressing OK on a theme card: unlock exactly once when needed, then
    // select it. False means the card should show "Need N more XP".
    val chooseTheme: (TvTheme) -> Boolean = { theme ->
        val current = xpState
        val result = if (theme.cost > 0 && theme.id !in current.unlockedThemes) {
            XpPolicy.unlock(current, theme.id, theme.cost)
        } else {
            UnlockResult(current, unlocked = true, alreadyOwned = true, shortfall = 0)
        }
        if (!result.unlocked) {
            false
        } else {
            if (result.state != current) {
                xpState = result.state
                xpStore.save(result.state)
            }
            themePrefs = themePrefs.copy(themeId = theme.id)
            themeStore.saveThemeId(theme.id)
            true
        }
    }
    val changeThemeMode: (String) -> Unit = { mode ->
        val normalized = normalizeThemeMode(mode)
        themePrefs = themePrefs.copy(mode = normalized)
        themeStore.saveMode(normalized)
    }
    // One second of continuous live playback: feed the XP policy and persist
    // when XP was awarded or the local day rolled over.
    val onWatchSecond: () -> Int = {
        val current = xpState
        val result = XpPolicy.award(current, 1, System.currentTimeMillis())
        if (result.gained > 0 || result.state.day != current.day) {
            xpState = result.state
            xpStore.save(result.state)
        } else if (result.state != current) {
            xpState = result.state
        }
        result.gained
    }

    PremiumTvTheme(palette = palette) {
        AppRootContent(
            viewModel = viewModel,
            themeMode = themePrefs.mode,
            themeId = themePrefs.themeId,
            xpState = xpState,
            onThemeModeChange = changeThemeMode,
            onChooseTheme = chooseTheme,
            onWatchSecond = onWatchSecond,
        )
    }
}

@Composable
private fun AppRootContent(
    viewModel: TvViewModel,
    themeMode: String,
    themeId: String,
    xpState: WatchXpState,
    onThemeModeChange: (String) -> Unit,
    onChooseTheme: (TvTheme) -> Boolean,
    onWatchSecond: () -> Int,
) {
    val state by viewModel.state.collectAsState()
    val status by viewModel.status.collectAsState()
    val refreshInfo by viewModel.refreshInfo.collectAsState()
    val updateInfo by viewModel.updateInfo.collectAsState()
    val diagnostics by viewModel.diagnostics.collectAsState()
    val diagnosticsRunning by viewModel.diagnosticsRunning.collectAsState()
    // 1.1.14: the previous run's fatal error, if it left one behind.
    val lastCrash by viewModel.lastCrash.collectAsState()
    val liveFeedStatus by viewModel.liveFeedStatus.collectAsState()
    val liveProbeRunning by viewModel.liveProbeRunning.collectAsState()
    val loadProgress by viewModel.loadProgress.collectAsState()
    // 1.1.17: the library's live-game and backup-feed lookups, built once per
    // library off the UI thread. The browser and the channel-open path read it
    // instead of re-parsing every channel name on the main thread.
    val channelIndex by viewModel.channelIndex.collectAsState()

    // The guide's "now" has to move on its own; the listings are keyed to real
    // clock times, so a static value would leave yesterday's show on screen.
    var now by remember { mutableStateOf(System.currentTimeMillis() / 1000L) }
    val resumed by rememberLifecycleResumed()
    // 1.1.49: the one-minute guide clock stops while the app is not RESUMED.
    LaunchedEffect(resumed) {
        if (!resumed) return@LaunchedEffect
        now = System.currentTimeMillis() / 1000L
        while (true) {
            delay(60_000L)
            now = System.currentTimeMillis() / 1000L
        }
    }

    // The channel and its server list (backup feeds, or the other streams of
    // the same live game) - resolved when the viewer picks a channel.
    var playing by remember { mutableStateOf<Pair<Channel, List<Channel>>?>(null) }
    // The side player: a channel keeps playing in the docked right-hand panel
    // while the category rail and channel list stay usable.
    var sidePlayer by rememberSaveable { mutableStateOf(false) }
    // 1.1.30 channel surfing: the list the Channels tab was showing when a
    // channel opened. CH+ / CH- inside the player walk this list, so the keys
    // follow the category, shelf or search the viewer is actually browsing.
    // The library is the fallback when nothing was browsed (the guide, the
    // events tab, or a channel reopened at launch).
    var browsingChannels by remember { mutableStateOf<List<Channel>>(emptyList()) }
    // Recently watched + Favorites (1.0.6), persisted per device.
    val appContext = LocalContext.current.applicationContext
    val setupPrefs = remember(appContext) { appContext.getSharedPreferences("premiumtv_setup", android.content.Context.MODE_PRIVATE) }
    var setupComplete by remember { mutableStateOf(setupPrefs.getBoolean("complete", false)) }
    var viewerName by remember { mutableStateOf(setupPrefs.getString("viewer_name", "Viewer") ?: "Viewer") }
    val shelves = remember { PersonalShelves(appContext) }

    // 1.1.7 local channels: the viewer's area (location, ZIP, state or country)
    // is stored on this device and filters the published local stations. The
    // directory is bundled beside the channel list, so matching needs no network.
    val localSettings = remember(appContext) { LocalChannelSettings(appContext) }
    var localSelection by remember { mutableStateOf(localSettings.selection()) }
    var localDirectory by remember { mutableStateOf<LocalDirectory?>(null) }
    var showLocalSetup by remember { mutableStateOf(false) }
    // 1.1.11: the question is asked once, after setup, because a first launch
    // that opens on a categories list cannot show local stations the viewer
    // never asked for. Declining is remembered, so it is asked exactly once.
    var localAsked by remember { mutableStateOf(localSettings.asked()) }
    LaunchedEffect(Unit) {
        localDirectory = withContext(Dispatchers.Default) { appContext.readLocalChannelDirectory() }
    }
    var vodChannelsById by remember { mutableStateOf(emptyMap<String, List<Channel>>()) }
    LaunchedEffect(Unit) {
        vodChannelsById = withContext(Dispatchers.Default) {
            appContext.readVodCatalog().associate { it.id to it.asChannels() }
        }
    }
    var recentKeys by remember { mutableStateOf(shelves.recentKeys()) }
    var favoriteKeys by remember { mutableStateOf(shelves.favoriteKeys()) }
    val toggleFavorite: (Channel) -> Unit = { channel ->
        favoriteKeys = shelves.toggleFavorite(channel.url)
    }

    // 1.1.0 dead-feed memory: a feed the player watched fail is remembered, and
    // a channel whose every feed failed is filtered out of the browser until
    // the next refresh (or Settings → Restore hidden channels).
    val health = remember { ChannelHealthStore(appContext) }
    var deadUrls by remember { mutableStateOf(health.deadUrls()) }
    val recordFeedFailure: (Channel) -> Unit = { channel ->
        health.recordDead(channel.url)
        deadUrls = health.deadUrls()
    }

    // 1.1.5 sleep timer: a wall-clock deadline, so it survives a refresh, a
    // docked flip and a process restart. AppRoot owns the wait, which means it
    // also keeps ticking while the viewer browses beside the side player.
    val sleepTimer = remember(appContext) { SleepTimer(appContext) }
    var sleepTimerEndsAt by remember { mutableStateOf(sleepTimer.endAtMillis()) }
    var sleepNotice by remember { mutableStateOf(false) }
    LaunchedEffect(Unit) {
        // Expired while the app was not running: nothing is playing yet, so
        // just disarm it instead of showing a notice for a player that is not up.
        if (sleepTimerEndsAt in 1L until System.currentTimeMillis()) {
            sleepTimer.clear()
            sleepTimerEndsAt = 0L
        }
    }
    LaunchedEffect(sleepTimerEndsAt) {
        val endsAt = sleepTimerEndsAt
        if (endsAt <= 0L) return@LaunchedEffect
        val remaining = endsAt - System.currentTimeMillis()
        if (remaining > 0L) delay(remaining)
        if (System.currentTimeMillis() < endsAt) return@LaunchedEffect
        val hadPlayer = playing != null
        playing = null
        sidePlayer = false
        sleepTimer.clear()
        sleepTimerEndsAt = 0L
        sleepNotice = hadPlayer
    }
    LaunchedEffect(sleepNotice) {
        if (sleepNotice) {
            delay(15_000L)
            sleepNotice = false
        }
    }
    val setSleepTimer: (Int) -> Unit = { minutes ->
        sleepTimer.setMinutes(minutes)
        sleepTimerEndsAt = sleepTimer.endAtMillis()
        sleepNotice = false
    }
    val cancelSleepTimer: () -> Unit = {
        sleepTimer.clear()
        sleepTimerEndsAt = 0L
    }

    // Held here rather than in HomeScreen, which leaves the composition while a
    // channel plays: closing the player returns to the same tab and, in the
    // guide, to the same highlighted show.
    var tab by rememberSaveable { mutableStateOf(HomeTab.Channels) }
    var selectedCategory by rememberSaveable { mutableStateOf<String?>(null) }
    val guideState = rememberCableGuideState()

    when (val current = state) {
        LoadState.Loading -> LoadingScreen(
            title = "Loading channels…",
            detail = "Getting your TV library ready.",
            progress = loadProgress,
        )

        is LoadState.Error -> LoadErrorScreen(
            message = current.message,
            onRetry = { viewModel.load() },
        )

        is LoadState.Ready -> {
            val selection = playing
            // The library the browser is allowed to show: channels whose every
            // feed is known dead drop out, and a category with nothing left
            // drops out with them.
            val visibleLibrary = remember(current.library, deadUrls) {
                val channels = visibleChannels(current.library.channels, deadUrls)
                val counts = channels.groupingBy { it.group }.eachCount()
                val groups = current.library.groups.mapNotNull { group ->
                    val count = counts[group.name] ?: 0
                    if (count > 0) CategoryGroup(group.name, count) else null
                }
                current.library.copy(channels = channels, groups = groups)
            }
            val hiddenCount = remember(current.library, deadUrls) {
                hiddenChannelCount(current.library.channels, deadUrls)
            }
            // These were rebuilt on every AppRoot recomposition (including the
            // once-a-minute clock tick), scanning the whole library per shelf.
            val favoriteUrlSet = remember(favoriteKeys) { favoriteKeys.toSet() }
            val recentShelf = remember(recentKeys, visibleLibrary.channels) {
                resolveShelf(recentKeys, visibleLibrary.channels)
            }
            val favoriteShelf = remember(favoriteKeys, visibleLibrary.channels) {
                resolveShelf(favoriteKeys, visibleLibrary.channels)
            }
            val localChannels = remember(visibleLibrary.channels, localDirectory, localSelection) {
                localDirectory?.channelsFor(visibleLibrary.channels, localSelection) ?: emptyList()
            }
            // The markets the answer resolves to, for the header on the local
            // shelf: "2 stations in Lancaster, PA" has to be able to say which
            // markets it counted, and a state with several markets offers them.
            val localMarkets = remember(localDirectory, localSelection) {
                localDirectory?.marketsFor(localSelection)?.map { it.label }.orEmpty()
            }
            // The saved market itself, so the Live Events clock can offer that
            // part of the world's zones. Only its longitude is read, on the
            // device, and nothing about it leaves the app.
            val localMarket = remember(localDirectory, localSelection) {
                localDirectory?.marketsFor(localSelection)?.firstOrNull()
            }

            BoxWithConstraints(modifier = Modifier.fillMaxSize()) {
                // The dock is a readable column on a TV and never more than
                // 42% of a narrow screen, so the browser keeps the majority of
                // the width - the point of watching in the corner. A phone-sized
                // window (a test emulator, a tablet in portrait) has no room for
                // two usable panes, so there the same panel floats over the
                // right edge instead of squeezing the browser to nothing.
                val narrow = maxWidth < 720.dp
                val dockWidth = if (narrow) {
                    (maxWidth * 0.62f).coerceIn(220.dp, 320.dp)
                } else {
                    (maxWidth * 0.40f).coerceIn(300.dp, 420.dp)
                }

                // Browser on the left, docked player on the right. The player
                // slot is reserved here and the player itself is the same call
                // site below, so flipping to full screen never rebuilds the
                // ExoPlayer or restarts the stream.
                Row(modifier = Modifier.fillMaxSize()) {
                    Box(
                        modifier = Modifier
                            .weight(1f)
                            .fillMaxHeight(),
                    ) {
                        if (selection == null || sidePlayer) {
                            HomeScreen(
                                library = visibleLibrary,
                                now = now,
                                status = status,
                                refreshInfo = refreshInfo,
                                updateInfo = updateInfo,
                                diagnostics = diagnostics,
                                diagnosticsRunning = diagnosticsRunning,
                                tab = tab,
                                viewerName = viewerName,
                                selectedCategory = selectedCategory,
                                onCategoryChange = { selectedCategory = it },
                                onTabChange = { tab = it },
                                guideState = guideState,
                                channelIndex = channelIndex,
                                recentChannels = recentShelf,
                                favoriteChannels = favoriteShelf,
                                localChannels = localChannels,
                                localLabel = localSelection.label(),
                                localMarkets = localMarkets,
                                localMarket = localMarket,
                                onEditLocalChannels = { showLocalSetup = true },
                                favoriteUrls = favoriteUrlSet,
                                onToggleFavorite = toggleFavorite,
                                hiddenChannelCount = hiddenCount,
                                onRestoreHiddenChannels = {
                                    health.clear()
                                    deadUrls = emptySet()
                                },
                                onBrowsingChannels = { browsingChannels = it },
                                onSelect = { channel ->
                                    // Opening a channel files it under Recently watched.
                                    shelves.recordRecent(channel.url)
                                    recentKeys = shelves.recentKeys()
                                    val vodServers = vodChannelsById[channel.id]
                                    if (vodServers != null && vodServers.isNotEmpty()) {
                                        playing = vodServers.first() to vodServers
                                    } else {
                                        // 1.1.17: two hash lookups from the
                                        // prepared index instead of a full
                                        // regex pass over the library. The
                                        // scan remains only as a fallback for
                                        // the millisecond before the first index
                                        // is ready, and PerfLog records that it
                                        // happened so Settings can say so.
                                        val startedAt = SystemClock.elapsedRealtime()
                                        val index = channelIndex
                                        val servers = index?.serversFor(channel)
                                            ?: serversFor(channel, current.library.channels)
                                        PerfLog.recordChannelOpen(
                                            durationMs = SystemClock.elapsedRealtime() - startedAt,
                                            usedIndex = index != null,
                                        )
                                        playing = channel to servers
                                    }
                                    // 1.1.2: a channel opens in the docked side player first,
                                    // with the browser still usable beside it. One press on
                                    // the picture (or “⤢ Big screen”) grows the same player
                                    // to full screen; Back tucks it away again.
                                    sidePlayer = true
                                },
                                onForceRefresh = { viewModel.forceRefresh() },
                                onReset = { viewModel.resetToBundled() },
                                onCheckForUpdate = { viewModel.checkForUpdates() },
                                onDownloadUpdate = { viewModel.downloadUpdate() },
                                onInstallUpdate = { viewModel.installUpdate() },
                                onCheckForBugs = { viewModel.runDiagnostics() },
                                lastCrash = lastCrash,
                                onClearCrashLog = { viewModel.clearCrashLog() },
                                liveFeedStatus = liveFeedStatus,
                                liveProbeRunning = liveProbeRunning,
                                onProbeLiveEvents = { viewModel.refreshLiveEvents() },
                                // The docked panel owns Back while it is up: its
                                // own hint promises that, and without it the
                                // press fell through to the app and exited.
                                playerDocked = sidePlayer && selection != null,
                                playingUrl = selection?.first?.url ?: "",
                                sleepTimerEndsAt = sleepTimerEndsAt,
                                onSetSleepTimer = setSleepTimer,
                                onCancelSleepTimer = cancelSleepTimer,
                                themeMode = themeMode,
                                themeId = themeId,
                                xpState = xpState,
                                onThemeModeChange = onThemeModeChange,
                                onChooseTheme = onChooseTheme,
                            )
                        }
                    }
                    if (selection != null && sidePlayer && !narrow) {
                        // Reserve the dock's width so the browser is never
                        // covered by the picture.
                        Spacer(modifier = Modifier.width(dockWidth).fillMaxHeight())
                    }
                }

                if (selection != null) {
                    val channel = selection.first
                    val playerModifier = if (sidePlayer) {
                        Modifier
                            .align(Alignment.CenterEnd)
                            .width(dockWidth)
                            .fillMaxHeight()
                    } else {
                        Modifier.fillMaxSize()
                    }
                    Box(modifier = playerModifier) {
                        PlayerScreen(
                            channel = channel,
                            servers = selection.second,
                            programmes = current.library.programmes[channel.id].orEmpty(),
                            now = now,
                            onWatchSecond = onWatchSecond,
                            expanded = !sidePlayer,
                            onExpand = { sidePlayer = false },
                            onMinimize = { sidePlayer = true },
                            onClose = {
                                playing = null
                                sidePlayer = false
                            },
                            isFavorite = channel.url in favoriteKeys,
                            onToggleFavorite = { toggleFavorite(channel) },
                            deadUrls = deadUrls,
                            surfChannels = browsingChannels.ifEmpty { current.library.channels },
                            // Surfing replaces the playing channel in place, so
                            // the layout stays as it is: full screen stays full
                            // screen, the dock stays docked.
                            onSurf = { next ->
                                shelves.recordRecent(next.url)
                                recentKeys = shelves.recentKeys()
                                val nextServers = channelIndex?.serversFor(next)
                                    ?: serversFor(next, current.library.channels)
                                playing = next to nextServers
                            },
                            onFeedFailed = recordFeedFailure,
                            onChannelDead = recordFeedFailure,
                        )
                    }
                }

                if (sleepNotice) {
                    SleepTimerEndedBanner(
                        onDismiss = { sleepNotice = false },
                        modifier = Modifier
                            .align(Alignment.TopCenter)
                            .padding(top = 18.dp),
                    )
                }
            }
        }
    }

    // The update popup floats above every screen except a player that is
    // actually up - full screen *or* docked. Cutting into a programme that is
    // already playing is worse than waiting for the viewer to come back, and a
    // dialog window takes the remote's focus and its Back key with it: with the
    // dock open, Back is promised to the dock ("Back to tuck, Back to close"),
    // so a popup arriving late over a docked channel would swallow the press
    // and leave the panel stuck open. The check is decided from the last cached
    // notice at startup, so a viewer with nothing playing still sees it on the
    // next launch.
    if (!setupComplete && state is LoadState.Ready) {
        SetupDialog { name ->
            setupPrefs.edit().putString("viewer_name", name).putBoolean("complete", true).apply()
            viewerName = name
            setupComplete = true
            // Local channels stay opt-in: the shelf opens this dialog when the
            // viewer taps it, so first launch is never blocked by a prompt.
        }
    }

    // The location question, asked once: right after setup when the viewer has
    // never answered, or whenever the local shelf or Settings asks for it. It
    // never blocks a channel that is playing, and "Skip for now" is remembered
    // as an answer so a viewer who says no is not asked again on every launch.
    // An update popup outranks it: a build with a serious fix must get its
    // message out before anything else takes the remote's focus.
    val noticeFirst = updateInfo.notice != null && updateInfo.noticeVisible
    val askForLocalArea = state is LoadState.Ready &&
        (showLocalSetup || (setupComplete && !localAsked && !noticeFirst)) && playing == null
    if (askForLocalArea) {
        LocalChannelsDialog(
            directory = localDirectory,
            initial = localSelection,
            onSave = { selection ->
                localSelection = selection
                localSettings.save(selection)
                localSettings.markAsked()
                localAsked = true
                showLocalSetup = false
                // A saved answer opens the local shelf, so the point of the
                // question is visible immediately instead of two taps away.
                if (selection.hasSelection) {
                    tab = HomeTab.Channels
                    selectedCategory = null
                }
            },
            onDismiss = {
                // Back dismisses without an answer, and that is an answer too:
                // the question must not reappear over the home screen on every
                // launch. Settings → Local channels reopens it on demand.
                localSettings.markAsked()
                localAsked = true
                showLocalSetup = false
            },
            onDecline = {
                // "Skip for now" clears any earlier answer as well, so a viewer
                // who changes their mind is not left with a stale market.
                localSettings.markAsked()
                localAsked = true
                localSettings.clear()
                localSelection = LocalSelection()
                showLocalSetup = false
            },
        )
    }

    val notice = updateInfo.notice
    if (setupComplete && notice != null && updateInfo.noticeVisible && playing == null) {
        UpdateNoticeDialog(
            notice = notice,
            installedVersion = updateInfo.currentVersion,
            newestVersion = updateInfo.latestStableVersion ?: updateInfo.availableVersion,
            updateAvailable = updateInfo.updateAvailable,
            onUpdate = {
                viewModel.dismissUpdateNotice()
                tab = HomeTab.Settings
                // Rule 5 in docs/UPDATES.md still holds: no background
                // downloads. The popup opens the update centre and re-checks
                // GitHub; the installer downloads on the Settings button.
                viewModel.checkForUpdates()
            },
            onDismiss = { viewModel.dismissUpdateNotice() },
        )
    }
}
