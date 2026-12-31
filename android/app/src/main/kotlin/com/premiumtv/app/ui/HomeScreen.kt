@file:OptIn(androidx.compose.ui.ExperimentalComposeUiApi::class)

package com.premiumtv.app.ui

import android.content.Context
import android.view.KeyEvent as NativeKey
import androidx.activity.compose.BackHandler
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.focusGroup
import androidx.compose.foundation.focusable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawing
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items as gridItems
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Clear
import androidx.compose.material.icons.filled.PlayArrow
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.LaunchedEffect
import kotlinx.coroutines.delay
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.focus.focusRestorer
import androidx.compose.ui.focus.onFocusChanged
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.input.key.onPreviewKeyEvent
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalFocusManager
import androidx.compose.ui.platform.LocalSoftwareKeyboardController
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.premiumtv.app.BuildConfig
import com.premiumtv.app.data.CategoryGroup
import com.premiumtv.app.data.Channel
import com.premiumtv.app.data.Library
import com.premiumtv.app.data.channelRowKey
import com.premiumtv.app.data.Programme
import com.premiumtv.app.data.RefreshInfo
import com.premiumtv.app.data.RefreshTrigger
import com.premiumtv.app.data.WatchXpState
import com.premiumtv.app.ui.LiveFeedStatus.Answering
import com.premiumtv.app.ui.LiveFeedStatus.Checking
import com.premiumtv.app.ui.LiveFeedStatus.Silent
import com.premiumtv.app.data.LiveClock
import com.premiumtv.app.data.LocalMarket
import com.premiumtv.app.ui.parseKickoff
import com.premiumtv.app.ui.teamKey
import com.premiumtv.app.update.AppUpdateState
import com.premiumtv.app.update.DiagnosticStatus
import com.premiumtv.app.update.DiagnosticsReport
import coil.compose.AsyncImage
import coil.compose.AsyncImagePainter
import coil.request.ImageRequest
import java.text.SimpleDateFormat
import java.util.Locale
import java.util.TimeZone
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.isActive
import kotlinx.coroutines.withContext
import org.json.JSONArray
import org.json.JSONObject

/** The home screen's sections. AppRoot keeps the choice while a channel plays. */
enum class HomeTab(val label: String) {
    Channels("Channels"),
    Events("Live Events"),
    Guide("Guide"),
    Settings("Settings"),
}

// internal for the same reason as TvViewModel.channelIndex: the prepared index
// (LiveEvents.kt) is a module detail, and a public composable cannot expose it.
@Composable
internal fun HomeScreen(
    library: Library,
    now: Long,
    status: String,
    refreshInfo: RefreshInfo,
    updateInfo: AppUpdateState,
    diagnostics: DiagnosticsReport?,
    diagnosticsRunning: Boolean,
    tab: HomeTab,
    viewerName: String,
    selectedCategory: String?,
    onCategoryChange: (String?) -> Unit,
    onTabChange: (HomeTab) -> Unit,
    guideState: CableGuideState,
    // 1.1.17: the library's live-game and backup-feed lookups, built once per
    // library on a background dispatcher by TvViewModel. Null until the first
    // index is ready, which is why the Live Events tab can say "preparing".
    channelIndex: ChannelIndex? = null,
    recentChannels: List<Channel> = emptyList(),
    favoriteChannels: List<Channel> = emptyList(),
    // 1.1.7 local channels: the stations that match the viewer's ZIP/state/
    // country/location, resolved by AppRoot from the bundled directory.
    localChannels: List<Channel> = emptyList(),
    localLabel: String = "",
    localMarkets: List<String> = emptyList(),
    // The saved local market, for the Live Events clock's zone suggestions:
    // its longitude is the only position the clock reads (nothing new leaves
    // the device).
    localMarket: LocalMarket? = null,
    onEditLocalChannels: () -> Unit = {},
    favoriteUrls: Set<String> = emptySet(),
    onToggleFavorite: (Channel) -> Unit = {},
    onSelect: (Channel) -> Unit,
    // 1.1.30: the list the Channels tab is showing, so CH+ / CH- inside the
    // player walk what the viewer was browsing (AppRoot falls back to the
    // whole library when nothing was browsed, e.g. after the guide).
    onBrowsingChannels: (List<Channel>) -> Unit = {},
    onForceRefresh: () -> Unit,
    onReset: () -> Unit,
    onCheckForUpdate: () -> Unit,
    onDownloadUpdate: () -> Unit,
    onInstallUpdate: () -> Unit,
    onCheckForBugs: () -> Unit,
    // 1.1.14: the last fatal error recorded on this device, and the action that
    // forgets it. Null means the last run ended normally.
    lastCrash: com.premiumtv.app.update.RecordedCrash? = null,
    onClearCrashLog: () -> Unit = {},
    // 1.1.0 dead-feed memory: how many channels are hidden, and the Settings
    // action that gives them another chance.
    hiddenChannelCount: Int = 0,
    onRestoreHiddenChannels: () -> Unit = {},
    // 1.0.8 Live Events: which games' feeds answered the live check.
    liveFeedStatus: Map<String, LiveFeedStatus> = emptyMap(),
    liveProbeRunning: Boolean = false,
    onProbeLiveEvents: () -> Unit = {},
    // A channel playing in the docked side player (1.1.2): its panel owns the
    // first Back press, so the browser's own navigation stands aside for it.
    playerDocked: Boolean = false,
    // 1.1.37: that channel's stream, so "Surprise me" never reopens it.
    playingUrl: String = "",
    // 1.1.5 sleep timer: epoch millis, 0 when off. Settings sets it; AppRoot
    // owns the timer so it keeps running while the viewer browses.
    sleepTimerEndsAt: Long = 0L,
    onSetSleepTimer: (Int) -> Unit = {},
    onCancelSleepTimer: () -> Unit = {},
    // 1.1.49 theme system: Settings → Themes edits these; AppRoot persists
    // them and resolves the palette before recomposing the app.
    themeMode: String = THEME_MODE_SYSTEM,
    themeId: String = DEFAULT_THEME_ID,
    xpState: WatchXpState = WatchXpState(),
    onThemeModeChange: (String) -> Unit = {},
    onChooseTheme: (TvTheme) -> Boolean = { true },
) {
    val palette = LocalTvPalette.current
    // Back leaves the Guide or Settings for Channels before it leaves the app,
    // the way a cable box's Back/Exit closes its guide. One ladder, two ways in:
    // the dispatcher (a gesture, or a Back that arrives with nothing focused)
    // and the key path in the preview handler below, which is the press a remote
    // actually makes with a tab or a Settings button focused. On Android TV that
    // focused control takes the Back key first and Compose spends it clearing
    // focus, so a lone BackHandler only left the tab on the second press (the
    // same defect PlayerScreen fixes for the player's controls).
    var themesOpen by rememberSaveable { mutableStateOf(false) }
    LaunchedEffect(tab) { if (tab != HomeTab.Settings) themesOpen = false }
    // Back closes the Themes screen to Settings before it leaves the tab.
    fun handleTabBack() {
        if (tab == HomeTab.Settings && themesOpen) {
            themesOpen = false
        } else {
            onTabChange(HomeTab.Channels)
        }
    }
    val tabBackEnabled = tab != HomeTab.Channels && !playerDocked
    BackHandler(enabled = tabBackEnabled) { handleTabBack() }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .background(MaterialTheme.colorScheme.background)
            // Edge-to-edge is right on a TV, where there are no system bars,
            // but on a phone the header sat under the status bar. The player
            // stays full-bleed; only the browser respects the safe area.
            .windowInsetsPadding(WindowInsets.safeDrawing)
            .onPreviewKeyEvent { event ->
                val native = event.nativeKeyEvent
                when {
                    // The GUIDE button on a TV remote opens the guide from anywhere.
                    native.keyCode == NativeKey.KEYCODE_GUIDE -> {
                        if (native.action == NativeKey.ACTION_UP) onTabChange(HomeTab.Guide)
                        true
                    }
                    // Consuming both halves keeps the focus system from spending
                    // the press and the dispatcher from running the ladder twice.
                    native.keyCode == NativeKey.KEYCODE_BACK && tabBackEnabled -> {
                        if (native.action == NativeKey.ACTION_UP) handleTabBack()
                        true
                    }
                    else -> false
                }
            },
    ) {
        // The title, the version plaque and the status line share the first row;
        // the tabs get their own scrollable row, so on a narrow screen the
        // weighted status line keeps its width (the emulator smoke check looks
        // for "<count> channels" in it).
        //
        // Preview builds (bundle preview_features: cable-guide) show the
        // cable-style grid as the Guide tab; stable builds keep the "what's on
        // now" list there.
        val cableGuide = library.meta.previewFeatures.contains("cable-guide")
        // Scheduled kickoff times and the curated team crest URLs, both
        // bundled with the app data by build_bundle.py. Read off the UI
        // thread once; they are small static files.
        val context = LocalContext.current.applicationContext
        var teamLogos by remember { mutableStateOf(emptyMap<String, String>()) }
        var schedule by remember { mutableStateOf(emptyMap<String, Long>()) }
        LaunchedEffect(Unit) {
            teamLogos = withContext(Dispatchers.Default) { context.readTeamLogos() }
            schedule = withContext(Dispatchers.Default) { context.readSchedule() }
        }
        // The scraper's live-game feeds, grouped by sport for the Live Events
        // tab and for the LIVE labels on the channel cards.
        //
        // 1.1.17: the grouping and the feed index are derived once per library,
        // off the UI thread, by TvViewModel (see ChannelIndex in LiveEvents.kt).
        // This screen used to run both passes inside its first composition and
        // the channel-open path ran them again; on a TV stick that was a
        // visible stall the moment the browser drew. All that is left here is
        // the cheap merge that adds the bundled kickoff times.
        val index = channelIndex
        val offlineFixtures = remember { context.readOfflineFixtures() }
        val liveSections = remember(index, schedule, offlineFixtures) {
            val sections = index?.sections.orEmpty()
            val withKickoffs = if (schedule.isEmpty()) {
                sections
            } else {
                sections.map { section ->
                    section.copy(
                        events = section.events.map { event ->
                            event.copy(kickoffUtc = schedule[event.key] ?: event.kickoffUtc)
                        },
                    )
                }
            }
            // 1.1.43: a fixture the publish gate refused has no playlist entry
            // left, so it is rebuilt from the schedule document and listed as
            // "stream offline". It is never dropped from the tab.
            if (offlineFixtures.isEmpty()) withKickoffs
            else withKickoffs + LiveEventSection("Offline", offlineFixtures)
        }
        val liveIndex = remember(index) { index?.byUrl.orEmpty() }
        // Opening the Live Events tab asks each game's feed whether it still
        // answers (once); the tab's own refresh button re-asks on demand.
        LaunchedEffect(tab, liveSections) {
            if (tab == HomeTab.Events && liveSections.isNotEmpty() && liveFeedStatus.isEmpty()) {
                onProbeLiveEvents()
            }
        }
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .padding(start = SCREEN_GUTTER, end = SCREEN_GUTTER, top = 18.dp, bottom = 10.dp),
        ) {
            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Text(
                    text = "PremiumTV",
                    style = MaterialTheme.typography.headlineSmall,
                    color = palette.gold,
                    fontWeight = FontWeight.Bold,
                )
                Spacer(modifier = Modifier.width(10.dp))
                VersionPlaque(BuildConfig.VERSION_NAME)
                Spacer(modifier = Modifier.width(12.dp))
                Text(
                    text = viewerName,
                    style = MaterialTheme.typography.labelMedium,
                    color = palette.mutedText,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                    modifier = Modifier.widthIn(max = 100.dp),
                )
                Spacer(modifier = Modifier.width(16.dp))
                Text(
                    text = when {
                        library.guideLoading -> "${library.channels.size} channels · Loading guide…"
                        library.guideError != null -> "${library.channels.size} channels · Guide unavailable"
                        else -> "${library.channels.size} channels · ${library.programmes.size} with guide"
                    },
                    style = MaterialTheme.typography.labelMedium,
                    color = if (library.guideLoading) palette.gold else palette.mutedText,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                    textAlign = TextAlign.End,
                    modifier = Modifier.weight(1f),
                )
            }
            Spacer(modifier = Modifier.height(10.dp))
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .horizontalScroll(rememberScrollState())
                    .focusRestorer()
                    .focusGroup(),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                TabChip(HomeTab.Channels.label, tab == HomeTab.Channels) { onTabChange(HomeTab.Channels) }
                Spacer(modifier = Modifier.width(12.dp))
                TabChip(HomeTab.Events.label, tab == HomeTab.Events) { onTabChange(HomeTab.Events) }
                Spacer(modifier = Modifier.width(12.dp))
                TabChip(HomeTab.Guide.label, tab == HomeTab.Guide) { onTabChange(HomeTab.Guide) }
                Spacer(modifier = Modifier.width(12.dp))
                TabChip(HomeTab.Settings.label, tab == HomeTab.Settings) { onTabChange(HomeTab.Settings) }
            }
        }

        var wasRefreshing by remember { mutableStateOf(false) }
        var showResult by remember { mutableStateOf(false) }
        val guideStartedAt = remember(library.guideLoading) { System.currentTimeMillis() }
        LaunchedEffect(refreshInfo.inProgress) {
            if (refreshInfo.inProgress) {
                wasRefreshing = true
                showResult = false
            } else if (wasRefreshing) {
                showResult = true
                delay(15_000L)
                showResult = false
            }
        }
        if (refreshInfo.inProgress || library.guideLoading || showResult) {
            LibraryActivity(
                active = refreshInfo.inProgress || library.guideLoading,
                message = when {
                    refreshInfo.inProgress -> status.ifBlank { "Starting refresh…" }
                    library.guideLoading -> "Channels ready · Loading programme guide…"
                    else -> refreshInfo.lastMessage
                },
                startedAt = if (refreshInfo.inProgress) refreshInfo.lastAttemptAtMillis else guideStartedAt,
            )
        }

        when (tab) {
            HomeTab.Channels -> CategoriesScreen(
                library, now, liveIndex, onSelect, recentChannels, favoriteChannels,
                favoriteUrls, onToggleFavorite, playerDocked, selectedCategory, onCategoryChange,
                playingUrl = playingUrl,
                localChannels = localChannels, localLabel = localLabel, localMarkets = localMarkets,
                onEditLocalChannels = onEditLocalChannels,
                onBrowsingChannels = onBrowsingChannels,
            )
            HomeTab.Events -> EventsScreen(
                sections = liveSections,
                feedStatus = liveFeedStatus,
                probeRunning = liveProbeRunning,
                onSelect = onSelect,
                onRefresh = onProbeLiveEvents,
                teamLogos = teamLogos,
                schedule = schedule,
                preparing = channelIndex == null,
                marketLongitude = localMarket?.longitude,
            )
            HomeTab.Guide -> if (cableGuide) {
                CableGuideScreen(library = library, now = now, state = guideState, onSelect = onSelect)
            } else {
                GuideScreen(library, now, liveIndex, onSelect)
            }
            HomeTab.Settings -> SettingsScreen(
                library = library,
                status = status,
                now = now,
                sleepTimerEndsAt = sleepTimerEndsAt,
                onSetSleepTimer = onSetSleepTimer,
                onCancelSleepTimer = onCancelSleepTimer,
                refreshInfo = refreshInfo,
                updateInfo = updateInfo,
                diagnostics = diagnostics,
                diagnosticsRunning = diagnosticsRunning,
                onForceRefresh = onForceRefresh,
                onReset = onReset,
                onCheckForUpdate = onCheckForUpdate,
                onDownloadUpdate = onDownloadUpdate,
                onInstallUpdate = onInstallUpdate,
                onCheckForBugs = onCheckForBugs,
                lastCrash = lastCrash,
                onClearCrashLog = onClearCrashLog,
                hiddenChannelCount = hiddenChannelCount,
                onRestoreHiddenChannels = onRestoreHiddenChannels,
                localChannels = localChannels,
                localLabel = localLabel,
                localMarkets = localMarkets,
                onEditLocalChannels = onEditLocalChannels,
                themesOpen = themesOpen,
                onThemesOpenChange = { themesOpen = it },
                themeMode = themeMode,
                themeId = themeId,
                xpState = xpState,
                onThemeModeChange = onThemeModeChange,
                onChooseTheme = onChooseTheme,
            )
        }
    }
}

// --------------------------------------------------------------- channels tab

@Composable
private fun CategoriesScreen(
    library: Library,
    now: Long,
    liveIndex: Map<String, LiveEvent>,
    onSelect: (Channel) -> Unit,
    recentChannels: List<Channel> = emptyList(),
    favoriteChannels: List<Channel> = emptyList(),
    favoriteUrls: Set<String> = emptySet(),
    onToggleFavorite: (Channel) -> Unit = {},
    // The docked side player owns Back while it is up (1.1.2); see HomeScreen.
    playerDocked: Boolean = false,
    selectedCategory: String?,
    onCategoryChange: (String?) -> Unit,
    localChannels: List<Channel> = emptyList(),
    localLabel: String = "",
    localMarkets: List<String> = emptyList(),
    onEditLocalChannels: () -> Unit = {},
    onBrowsingChannels: (List<Channel>) -> Unit = {},
    // 1.1.37: the stream in the docked player, so "Surprise me" never reopens it.
    playingUrl: String = "",
) {
    // A null selection is the category landing page. All channels is an
    // explicit selection, so Back always has a predictable destination.
    var categorySort by rememberSaveable { mutableStateOf(CategorySort.Published) }
    var channelSort by rememberSaveable { mutableStateOf(ChannelSort.Default) }
    var query by rememberSaveable { mutableStateOf("") }
    var searchEditing by remember { mutableStateOf(false) }
    var channelNumber by remember { mutableStateOf("") }
    var channelNumberMessage by remember { mutableStateOf<String?>(null) }
    var consumeSelectUntilUp by remember { mutableStateOf(false) }
    val currentChannels = rememberUpdatedState(library.channels)
    val currentOnSelect = rememberUpdatedState(onSelect)
    val trimmed = query.trim()

    fun tuneEnteredChannel(number: String) {
        channelNumber = ""
        val channel = findChannelByNumber(currentChannels.value, number)
        if (channel == null) {
            channelNumberMessage = "No channel $number"
        } else {
            channelNumberMessage = "Tuning to $number · ${channel.name}"
            currentOnSelect.value(channel)
        }
    }

    val selectChannel = remember {
        { channel: Channel ->
            channelNumber = ""
            channelNumberMessage = null
            currentOnSelect.value(channel)
        }
    }

    LaunchedEffect(channelNumber, searchEditing) {
        if (channelNumber.isBlank() || searchEditing) return@LaunchedEffect
        val entered = channelNumber
        delay(CHANNEL_NUMBER_ENTRY_DELAY_MS)
        tuneEnteredChannel(entered)
    }
    LaunchedEffect(searchEditing) {
        if (searchEditing) {
            channelNumber = ""
            channelNumberMessage = null
        }
    }
    LaunchedEffect(channelNumberMessage) {
        if (channelNumberMessage != null) {
            delay(1_500L)
            channelNumberMessage = null
        }
    }

    // Leaving a category or a search: Back's second step and the pane's
    // "◀ All categories" chip both run this, so it is defined once.
    fun backToCategories() {
        query = ""
        onCategoryChange(null)
    }

    // One ladder, two ways in: the dispatcher (a gesture, or a Back that arrives
    // with nothing focused) and the key path in the preview handler below, which
    // is the press a viewer makes with a channel card focused. On Android TV
    // that focused control takes the Back key first and Compose spends it
    // clearing focus, so a lone BackHandler only cleared the category on the
    // second press - the defect PlayerScreen fixed for the player's controls.
    // A half-typed channel number is cancelled first, so Back never leaves a
    // category the viewer was only trying to type into.
    fun handleBack() {
        if (channelNumber.isNotBlank()) {
            channelNumber = ""
            channelNumberMessage = null
        } else {
            backToCategories()
        }
    }
    val backEnabled = channelNumber.isNotBlank() ||
        ((selectedCategory != null || query.isNotBlank()) && !playerDocked)
    BackHandler(enabled = backEnabled) { handleBack() }

    // Search is library-wide: a remote's on-screen keyboard is painful enough
    // without having to be in the right category first. The lower-cased text of
    // every channel is built once with the library (LibrarySearch.kt), not three
    // strings per channel on every keystroke.
    val searchIndex = remember(library.channels) { LibrarySearchIndex(library.channels) }
    val matches = remember(searchIndex, trimmed) {
        if (trimmed.isEmpty()) null else searchIndex.matches(trimmed)
    }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .onPreviewKeyEvent { event ->
                val native = event.nativeKeyEvent
                val selectKey = native.keyCode == NativeKey.KEYCODE_DPAD_CENTER ||
                    native.keyCode == NativeKey.KEYCODE_ENTER ||
                    native.keyCode == NativeKey.KEYCODE_NUMPAD_ENTER

                // Once the tuner consumes OK-down, consume repeats and its
                // matching up-event too; otherwise the focused card could
                // receive only the release and launch a second channel.
                if (selectKey && consumeSelectUntilUp) {
                    if (native.action == NativeKey.ACTION_UP) consumeSelectUntilUp = false
                    return@onPreviewKeyEvent true
                }
                // An editing search owns Back (the field's own handler below
                // closes it), so the browser's ladder stands aside for it.
                if (searchEditing) return@onPreviewKeyEvent false
                // The browser's Back, on the key path: same ladder, taken before
                // the focused card's focus can spend the press.
                if (native.keyCode == NativeKey.KEYCODE_BACK && backEnabled) {
                    if (native.action == NativeKey.ACTION_UP) handleBack()
                    return@onPreviewKeyEvent true
                }
                val navigationKey = native.keyCode == NativeKey.KEYCODE_DPAD_UP ||
                    native.keyCode == NativeKey.KEYCODE_DPAD_DOWN ||
                    native.keyCode == NativeKey.KEYCODE_DPAD_LEFT ||
                    native.keyCode == NativeKey.KEYCODE_DPAD_RIGHT
                if (navigationKey && channelNumber.isNotBlank() && native.action == NativeKey.ACTION_DOWN) {
                    channelNumber = ""
                    channelNumberMessage = null
                }
                if (selectKey && channelNumber.isNotBlank() && native.action == NativeKey.ACTION_DOWN) {
                    consumeSelectUntilUp = true
                    tuneEnteredChannel(channelNumber)
                    return@onPreviewKeyEvent true
                }

                val character = channelNumberCharacterForKey(native.keyCode)
                if (character != null) {
                    if (native.action == NativeKey.ACTION_DOWN && native.repeatCount == 0) {
                        when {
                            character in '0'..'9' &&
                                channelNumber.count { it in '0'..'9' } < CHANNEL_NUMBER_MAX_DIGITS -> {
                                channelNumber += character
                            }
                            character == '.' && channelNumber.isNotBlank() && '.' !in channelNumber -> {
                                channelNumber += character
                            }
                        }
                        channelNumberMessage = null
                    }
                    return@onPreviewKeyEvent native.action == NativeKey.ACTION_DOWN ||
                        native.action == NativeKey.ACTION_UP
                }
                false
            },
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(start = SCREEN_GUTTER, end = SCREEN_GUTTER, bottom = 8.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            ChannelSearchField(
                query = query,
                onQueryChange = { query = it },
                onEditingChanged = { searchEditing = it },
                modifier = Modifier.weight(1f),
            )
            // 1.1.37: Surprise me — a random channel from exactly the list on
            // screen, never a spare feed and never the one already playing.
            MiniAction("⤮ Surprise me") {
                val pool = when {
                    trimmed.isNotEmpty() -> searchIndex.matches(trimmed)
                    selectedCategory == null || selectedCategory == SHELF_ALL -> library.channels
                    selectedCategory == SHELF_RECENT -> recentChannels
                    selectedCategory == SHELF_FAVORITES -> favoriteChannels
                    selectedCategory == SHELF_LOCAL -> localChannels
                    else -> library.channels.filter { it.group == selectedCategory }
                }
                surpriseChannel(pool, currentUrl = playingUrl)?.let(selectChannel)
            }
        }

        Box(modifier = Modifier.weight(1f).fillMaxWidth()) {
            Row(modifier = Modifier.fillMaxSize()) {
                if (selectedCategory == null && matches == null) {
                    CategoryRail(
                        library = library,
                        sort = categorySort,
                        selected = null,
                        recentChannels = recentChannels,
                        favoriteChannels = favoriteChannels,
                        onSelect = {
                            channelNumber = ""
                            channelNumberMessage = null
                            onCategoryChange(it ?: SHELF_ALL)
                            query = ""
                        },
                        onCycleSort = { categorySort = categorySort.next },
                        localChannels = localChannels,
                        localLabel = localLabel,
                        localMarkets = localMarkets,
                        onEditLocalChannels = onEditLocalChannels,
                        modifier = Modifier.fillMaxSize().padding(start = SCREEN_GUTTER, end = SCREEN_GUTTER),
                    )
                } else {
                    val found = matches
                    if (found != null) {
                        Column(modifier = Modifier.weight(1f).fillMaxHeight()) {
                            // 1.1.30: surf through the search results, in the
                            // order they are shown, once a channel is open.
                            LaunchedEffect(found) { onBrowsingChannels(found) }
                            MiniAction("◀ All categories") { backToCategories() }
                            PaneHeader(
                                title = "${found.size} channels match “$trimmed”",
                                subtitle = "Searching every category",
                                actionLabel = "Sort · ${channelSort.label}",
                                onAction = { channelSort = channelSort.next },
                            )
                            if (found.isEmpty()) {
                                CenteredMessage(
                                    "No channels match “$trimmed”.\n\nTry part of a name, a category like News, " +
                                        "or a country like US.",
                                )
                            } else {
                                ChannelGrid(
                                    channels = remember(found, channelSort) { channelSort.sort(found) },
                                    programmes = library.programmes,
                                    liveIndex = liveIndex,
                                    now = now,
                                    favoriteUrls = favoriteUrls,
                                    onToggleFavorite = onToggleFavorite,
                                    onSelect = selectChannel,
                                )
                            }
                        }
                    } else {
                        val channels = remember(
                            library.channels, selectedCategory, recentChannels, favoriteChannels,
                            localChannels,
                        ) {
                            when (selectedCategory) {
                                SHELF_ALL -> library.channels
                                SHELF_RECENT -> recentChannels
                                SHELF_FAVORITES -> favoriteChannels
                                SHELF_LOCAL -> localChannels
                                else -> library.channels.filter { it.group == selectedCategory }
                            }
                        }
                        val visible = remember(channels, channelSort) { channelSort.sort(channels) }
                        val title = when (selectedCategory) {
                            SHELF_ALL -> "All channels"
                            SHELF_RECENT -> "Recently watched"
                            SHELF_FAVORITES -> "Favorites"
                            SHELF_LOCAL -> "Local channels"
                            else -> selectedCategory.orEmpty()
                        }
                        Column(modifier = Modifier.weight(1f).fillMaxHeight()) {
                            // The category or shelf on screen is the list CH+
                            // and CH- walk while this channel is playing.
                            LaunchedEffect(visible) { onBrowsingChannels(visible) }
                            MiniAction("◀ All categories") { backToCategories() }
                            PaneHeader(
                                title = title,
                                subtitle = "${visible.size} channels" +
                                    if (selectedCategory != null) " in this category" else "",
                                actionLabel = "Sort · ${channelSort.label}",
                                onAction = { channelSort = channelSort.next },
                            )
                            if (visible.isEmpty()) {
                                CenteredMessage(
                                    when (selectedCategory) {
                                        SHELF_RECENT -> "Nothing here yet. Channels you open show up here."
                                        SHELF_FAVORITES -> "No favorites yet. Press ☆ on a channel to add one."
                                        SHELF_LOCAL -> if (localLabel.isBlank() || localLabel == "Not set") {
                                            "Add a location, ZIP code or state to see the local stations here."
                                        } else {
                                            "No published local station plays for $localLabel right now. " +
                                                "Try another ZIP code or state in Settings → Local channels."
                                        }
                                        else -> "No channels are published in this category right now."
                                    },
                                )
                            } else {
                                ChannelGrid(
                                    channels = visible,
                                    programmes = library.programmes,
                                    liveIndex = liveIndex,
                                    now = now,
                                    favoriteUrls = favoriteUrls,
                                    onToggleFavorite = onToggleFavorite,
                                    onSelect = selectChannel,
                                )
                            }
                        }
                    }
                }
            }
            if (channelNumber.isNotBlank() || channelNumberMessage != null) {
                ChannelNumberOverlay(
                    number = channelNumber,
                    message = channelNumberMessage,
                    modifier = Modifier
                        .align(Alignment.BottomEnd)
                        .padding(end = SCREEN_GUTTER, bottom = SCREEN_GUTTER),
                )
            }
        }
    }
}

/** The two personal shelves, which sit in the rail like categories. */
private const val SHELF_ALL = "\u0000all"
private const val SHELF_RECENT = "\u0000recent"
private const val SHELF_FAVORITES = "\u0000favorites"
private const val SHELF_LOCAL = "\u0000local"

/** Category picker: All channels, personal shelves, then published categories. */
@Composable
private fun CategoryRail(
    library: Library,
    sort: CategorySort,
    selected: String?,
    recentChannels: List<Channel>,
    favoriteChannels: List<Channel>,
    localChannels: List<Channel> = emptyList(),
    localLabel: String = "",
    localMarkets: List<String> = emptyList(),
    onEditLocalChannels: () -> Unit = {},
    onSelect: (String?) -> Unit,
    onCycleSort: () -> Unit,
    modifier: Modifier = Modifier,
) {
    val palette = LocalTvPalette.current
    // 1.1.43: backup feeds are servers of their primary, not rows of their own.
    val byGroup = remember(library.channels) { primaryChannels(library.channels).groupBy { it.group } }
    val categories = remember(library.groups, sort) { sort.sort(library.groups) }
    Column(modifier = modifier) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(end = 12.dp, top = 2.dp, bottom = 6.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Text(
                text = "CATEGORIES",
                style = MaterialTheme.typography.labelSmall,
                color = palette.mutedText,
                fontWeight = FontWeight.Bold,
                letterSpacing = 1.2.sp,
                modifier = Modifier.weight(1f),
            )
            MiniAction("⇅ ${sort.label}") { onCycleSort() }
        }
        LazyColumn(
            // Restore the last row when D-pad traversal leaves and re-enters
            // the category rail instead of starting at row one each time.
            modifier = Modifier
                .fillMaxSize()
                .focusRestorer()
                .focusGroup(),
            contentPadding = PaddingValues(end = 12.dp, bottom = 48.dp),
            verticalArrangement = Arrangement.spacedBy(6.dp),
        ) {
            item(key = "rail|all") {
                CategoryListRow(
                    name = "All channels",
                    count = library.channels.size,
                    glyph = "▦",
                    selected = selected == SHELF_ALL,
                    onClick = { onSelect(null) },
                )
            }
            item(key = "rail|local") {
                CategoryListRow(
                    name = if (localLabel.isBlank() || localLabel == "Not set") {
                        "Local channels"
                    } else {
                        "Local channels · ${localMarkets.firstOrNull() ?: localLabel}"
                    },
                    count = localChannels.size,
                    glyph = "⌖",
                    selected = selected == SHELF_LOCAL,
                    onClick = {
                        if (localChannels.isEmpty()) onEditLocalChannels() else onSelect(SHELF_LOCAL)
                    },
                )
            }
            if (recentChannels.isNotEmpty()) {
                item(key = "shelf|recent") {
                    CategoryListRow(
                        name = "Recently watched",
                        count = recentChannels.size,
                        glyph = "◷",
                        selected = selected == SHELF_RECENT,
                        onClick = { onSelect(SHELF_RECENT) },
                    )
                }
            }
            if (favoriteChannels.isNotEmpty()) {
                item(key = "shelf|favorites") {
                    CategoryListRow(
                        name = "Favorites",
                        count = favoriteChannels.size,
                        glyph = "★",
                        selected = selected == SHELF_FAVORITES,
                        onClick = { onSelect(SHELF_FAVORITES) },
                    )
                }
            }
            items(items = categories, key = { it.name }) { group ->
                val channels = byGroup[group.name].orEmpty()
                if (channels.isNotEmpty()) {
                    // 1.1.49: keyed row + remembered callback, so a focus move
                    // does not rebuild the rail or re-measure its items.
                    key(group.name) {
                        val onRowClick = remember(group.name, onSelect) { { onSelect(group.name) } }
                        CategoryListRow(
                            name = group.name,
                            count = channels.size,
                            icon = placeholderIconFor(group.name),
                            selected = selected == group.name,
                            onClick = onRowClick,
                        )
                    }
                }
            }
        }
    }
}

/** A category rail row: the drawn mark, the name, the count and a chevron. */
@Composable
private fun CategoryListRow(
    name: String,
    count: Int,
    onClick: () -> Unit,
    icon: ImageVector? = null,
    glyph: String? = null,
    selected: Boolean = false,
) {
    val palette = LocalTvPalette.current
    var focused by remember { mutableStateOf(false) }
    Surface(
        modifier = Modifier
            .fillMaxWidth()
            .onFocusChanged { focused = it.isFocused }
            .tvClickable(onClick)
            .focusOutline(focused, RoundedCornerShape(12.dp)),
        shape = RoundedCornerShape(12.dp),
        color = when {
            focused -> palette.cardBackgroundFocused
            selected -> palette.selectedRow
            else -> palette.cardBackground
        },
    ) {
        Row(
            modifier = Modifier.padding(horizontal = 12.dp, vertical = 10.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            if (icon != null) {
                Icon(
                    imageVector = icon,
                    contentDescription = null,
                    tint = if (selected || focused) palette.focusRing else palette.gold,
                    modifier = Modifier.size(22.dp),
                )
                Spacer(modifier = Modifier.width(10.dp))
            }
            if (glyph != null) {
                Text(
                    text = glyph,
                    color = if (selected || focused) palette.focusRing else palette.gold,
                    fontWeight = FontWeight.Bold,
                    fontSize = 16.sp,
                )
                Spacer(modifier = Modifier.width(10.dp))
            }
            Text(
                text = name,
                style = MaterialTheme.typography.bodyMedium,
                color = palette.onSurface,
                fontWeight = if (selected) FontWeight.Bold else FontWeight.SemiBold,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier.weight(1f),
            )
            // Categories read as a list, 1.1.0 style: the channel count sits small on the right
            // edge of every rail row, with a chevron saying the row changes the pane beside it.
            Text(
                text = count.toString(),
                style = MaterialTheme.typography.labelSmall,
                color = if (selected) palette.focusRing else palette.mutedText,
            )
            Spacer(modifier = Modifier.width(6.dp))
            Text(
                text = "❯",
                color = if (focused) palette.focusRing else palette.mutedText,
                fontWeight = FontWeight.Bold,
                fontSize = 12.sp,
            )
        }
    }
}

/** The right-hand pane's title row, with the sort control on the far edge. */
@Composable
private fun PaneHeader(
    title: String,
    subtitle: String,
    actionLabel: String,
    onAction: () -> Unit,
) {
    val palette = LocalTvPalette.current
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .padding(start = 20.dp, end = SCREEN_GUTTER, top = 2.dp, bottom = 8.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Column(modifier = Modifier.weight(1f)) {
            Text(
                text = title,
                style = MaterialTheme.typography.titleMedium,
                color = palette.onSurface,
                fontWeight = FontWeight.SemiBold,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
            )
            Text(
                text = subtitle,
                style = MaterialTheme.typography.labelSmall,
                color = palette.mutedText,
            )
        }
        Spacer(modifier = Modifier.width(12.dp))
        MiniAction(actionLabel, onAction)
    }
}

/** One small, focusable chip used for sort controls. Amber ring when focused. */
@Composable
private fun MiniAction(label: String, onClick: () -> Unit) {
    val palette = LocalTvPalette.current
    var focused by remember { mutableStateOf(false) }
    Surface(
        modifier = Modifier
            .onFocusChanged { focused = it.isFocused }
            .focusOutline(focused, RoundedCornerShape(14.dp), restColor = Color.Transparent)
            .tvClickable(onClick),
        shape = RoundedCornerShape(14.dp),
        color = if (focused) palette.chipBackgroundFocused else palette.chipBackground,
    ) {
        Text(
            text = label,
            style = MaterialTheme.typography.labelSmall,
            color = if (focused) palette.focusRing else palette.mutedText,
            fontWeight = FontWeight.SemiBold,
            modifier = Modifier.padding(horizontal = 10.dp, vertical = 6.dp),
        )
    }
}

@Composable
private fun ChannelGrid(
    channels: List<Channel>,
    programmes: Map<String, List<Programme>>,
    liveIndex: Map<String, LiveEvent>,
    now: Long,
    favoriteUrls: Set<String>,
    onToggleFavorite: (Channel) -> Unit,
    onSelect: (Channel) -> Unit,
) {
    LazyVerticalGrid(
        columns = GridCells.Adaptive(168.dp),
        // The restorer sends D-pad traversal back to the last focused card
        // after it leaves the grid for another focus group.
        modifier = Modifier
            .fillMaxSize()
            .focusRestorer()
            .focusGroup(),
        contentPadding = PaddingValues(
            start = SCREEN_GUTTER,
            end = SCREEN_GUTTER,
            top = 4.dp,
            bottom = 48.dp,
        ),
        horizontalArrangement = Arrangement.spacedBy(CARD_GAP),
        verticalArrangement = Arrangement.spacedBy(CARD_GAP),
    ) {
        gridItems(
            items = channels,
            // One definition of a channel's row identity, shared with the
            // de-duplication that guarantees it is unique (data/LibrarySanitize.kt).
            key = { channelRowKey(it) },
        ) { channel ->
            // 1.1.49 TV smoothness: each card keeps its own identity and its
            // callbacks are remembered per channel, so a focus move in the grid
            // does not rebuild or re-measure the rest of the list.
            key(channelRowKey(channel)) {
                val listing = remember(channel, programmes[channel.id], now) {
                    nowPlaying(programmes[channel.id].orEmpty(), now)
                }
                val event = liveIndex[channel.url]
                val subtitle = when {
                    listing != null -> listing.title
                    event != null -> "LIVE · ${event.sport}"
                    else -> "No listing published"
                }
                val onCardClick = remember(channel, onSelect) { { onSelect(channel) } }
                val onCardFavorite = remember(channel, onToggleFavorite) {
                    { onToggleFavorite(channel) }
                }
                ChannelCard(
                    channel = channel,
                    isFavorite = channel.url in favoriteUrls,
                    onToggleFavorite = onCardFavorite,
                    subtitle = subtitle,
                    onClick = onCardClick,
                )
            }
        }
    }
}

/**
 * The TV-friendly search field: click-to-activate (1.0.6).
 *
 * D-pad focus merely passing over the field used to put it straight into
 * editing mode, so browsing past it "automatically searched". Now focus only
 * highlights it; an explicit OK/click opens editing (and the keyboard), and
 * the IME Search action or Back closes it again. One focus stop either way.
 */
@Composable
private fun ChannelSearchField(
    query: String,
    onQueryChange: (String) -> Unit,
    onEditingChanged: (Boolean) -> Unit,
    modifier: Modifier = Modifier,
) {
    val palette = LocalTvPalette.current
    var focused by remember { mutableStateOf(false) }
    var editing by remember { mutableStateOf(false) }
    val keyboard = LocalSoftwareKeyboardController.current
    val focusManager = LocalFocusManager.current
    val editFocus = remember { FocusRequester() }
    fun changeEditing(value: Boolean) {
        if (editing == value) return
        editing = value
        onEditingChanged(value)
    }
    LaunchedEffect(editing) {
        if (editing) {
            // 1.1.17: requestFocus() throws when the field is not attached
            // (closing search or switching tabs in the same frame). Focus is a
            // courtesy here, never a reason to stop the app.
            if (editFocus.requestFocusSafely()) keyboard?.show()
        }
    }
    // Closing search is a ladder too, and it needs both ways in for the same
    // reason as the browser's: with the field focused (or editing), a remote's
    // Back is taken by the focus system before the BackHandler sees it.
    fun closeEditing() {
        keyboard?.hide()
        changeEditing(false)
        focusManager.clearFocus()
    }
    BackHandler(enabled = editing) { closeEditing() }
    Surface(
        modifier = modifier
            .height(48.dp)
            .onFocusChanged { focused = it.isFocused }
            .onPreviewKeyEvent { event ->
                val native = event.nativeKeyEvent
                if (!editing || native.keyCode != NativeKey.KEYCODE_BACK) return@onPreviewKeyEvent false
                if (native.action == NativeKey.ACTION_UP) closeEditing()
                true
            }
            // Activation is a click/OK only: focus (the TV "hover") highlights
            // the field but must not open the keyboard or start a search.
            .then(if (editing) Modifier else Modifier.tvClickable { changeEditing(true) })
            .focusOutline(focused, RoundedCornerShape(24.dp)),
        shape = RoundedCornerShape(24.dp),
        color = if (focused) palette.cardBackgroundFocused else palette.cardBackground,
    ) {
        Row(
            modifier = Modifier
                .fillMaxSize()
                .padding(horizontal = 16.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Icon(
                imageVector = Icons.Filled.Search,
                contentDescription = null,
                tint = if (focused) palette.focusRing else palette.mutedText,
                modifier = Modifier.size(20.dp),
            )
            Spacer(modifier = Modifier.width(10.dp))
            Box(modifier = Modifier.weight(1f)) {
                if (query.isEmpty()) {
                    Text(
                        text = if (editing) "Type to search…" else "Search · remote digits tune",
                        style = MaterialTheme.typography.bodyMedium,
                        color = palette.mutedText,
                    )
                }
                if (editing) {
                    BasicTextField(
                        value = query,
                        onValueChange = onQueryChange,
                        singleLine = true,
                        textStyle = MaterialTheme.typography.bodyMedium.copy(color = palette.onSurface),
                        cursorBrush = SolidColor(palette.gold),
                        keyboardOptions = KeyboardOptions(imeAction = ImeAction.Search),
                        keyboardActions = KeyboardActions(
                            onSearch = { closeEditing() },
                        ),
                        modifier = Modifier
                            .fillMaxWidth()
                            .focusRequester(editFocus),
                    )
                } else if (query.isNotEmpty()) {
                    Text(
                        text = query,
                        style = MaterialTheme.typography.bodyMedium,
                        color = palette.onSurface,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis,
                    )
                }
            }
            if (query.isNotEmpty()) {
                Spacer(modifier = Modifier.width(8.dp))
                Box(
                    modifier = Modifier
                        .size(28.dp)
                        .focusable()
                        .tvClickable { onQueryChange("") },
                    contentAlignment = Alignment.Center,
                ) {
                    Icon(
                        imageVector = Icons.Filled.Clear,
                        contentDescription = "Clear search",
                        tint = palette.mutedText,
                        modifier = Modifier.size(18.dp),
                    )
                }
            }
        }
    }
}

// ---------------------------------------------------------- live events tab

@Composable
private fun EventsScreen(
    sections: List<LiveEventSection>,
    feedStatus: Map<String, LiveFeedStatus>,
    probeRunning: Boolean,
    teamLogos: Map<String, String>,
    schedule: Map<String, Long>,
    onSelect: (Channel) -> Unit,
    onRefresh: () -> Unit,
    // The first index is still being built in the background (1.1.17): say so
    // instead of claiming the playlist carries no games.
    preparing: Boolean = false,
    // The saved local market's longitude, when the viewer set one: the clock
    // offers that part of the world's zones next to the device's own.
    marketLongitude: Double? = null,
) {
    val palette = LocalTvPalette.current
    val resumed by rememberLifecycleResumed()
    // Which clock this screen's kickoff times are read in (data/LiveClock.kt).
    // The device's own zone unless the viewer picked another one; the pick is
    // stored on the device only.
    val clockContext = LocalContext.current
    val clockPrefs = remember(clockContext) {
        clockContext.getSharedPreferences("premiumtv_clock", Context.MODE_PRIVATE)
    }
    var clockChoice by remember(clockPrefs) {
        mutableStateOf(LiveClock.loadChoice(clockPrefs.getString(LiveClock.STORAGE_KEY, "")))
    }
    val deviceZone = remember { LiveClock.deviceZone() }
    if (sections.isEmpty() && preparing) {
        CenteredMessage("Preparing the live games…\n\nThe playlist is being indexed in the background.")
        return
    }
    if (sections.isEmpty()) {
        CenteredMessage(
            "No live games are in the current playlist.\n\n" +
                "Game feeds appear here while the repository's scrapers find " +
                "them on air - check back around kickoff, or browse the " +
                "Sports channels in the Channels tab."
        )
        return
    }
    val totalGames = sections.sumOf { it.events.size }
    val totalFeeds = sections.sumOf { section -> section.events.sumOf { it.servers.size } }
    // A second-accurate clock for the "Not live yet" countdowns. It only runs
    // while this tab is composed, so leaving the tab stops the ticker.
    var now by remember { mutableStateOf(System.currentTimeMillis() / 1000L) }
    // A one-second clock is only needed while a card shows a kickoff countdown
    // (inside the hour). Otherwise the tab ticked 60 times a minute and rebuilt
    // its whole sorted section list for nothing.
    // 1.1.49: the countdown clock only ticks while the app is RESUMED.
    LaunchedEffect(sections, resumed) {
        if (!resumed) return@LaunchedEffect
        while (isActive) {
            val clock = System.currentTimeMillis() / 1000L
            now = clock
            val countdownVisible = sections.any { section ->
                section.events.any { event ->
                    val kickoff = event.kickoffUtc
                    kickoff != null && kickoff > clock && kickoff - clock <= 3_600L
                }
            }
            delay(if (countdownVisible) 1_000L else 30_000L)
        }
    }
    val upcomingCount = sections.sumOf { section ->
        section.events.count { it.kickoffUtc != null && it.kickoffUtc > now }
    }
    // 1.1.43 time filter: "Live Now", then "Upcoming" with its kickoff; ended
    // games are hidden. Rebuilt at most once a minute, even while the countdown
    // text updates every second.
    val ordered = remember(sections, feedStatus, now / 60) {
        eventTimeSections(sections.flatMap { section -> section.events }, now)
    }
    val answering = feedStatus.values.count { it == Answering }
    val decided = feedStatus.values.count { it != Checking }
    LazyColumn(
        modifier = Modifier.fillMaxSize(),
        contentPadding = PaddingValues(bottom = 48.dp),
    ) {
        item(key = "events-head") {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(start = SCREEN_GUTTER, end = SCREEN_GUTTER, top = 8.dp, bottom = 2.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Column(modifier = Modifier.weight(1f)) {
                    Text(
                        text = "Live & upcoming games",
                        style = MaterialTheme.typography.titleMedium,
                        color = palette.onSurface,
                        fontWeight = FontWeight.SemiBold,
                    )
                    Text(
                        text = when {
                            probeRunning -> "Checking which games are still on air…"
                            decided > 0 -> "$totalGames games across $totalFeeds streams · " +
                                "$answering live · $upcomingCount not live yet"
                            else -> "$totalGames games across $totalFeeds streams · Live Now, then Upcoming · " +
                                "a game with more than one stream switches servers by itself"
                        },
                        style = MaterialTheme.typography.labelSmall,
                        color = if (probeRunning) palette.gold else palette.mutedText,
                    )
                }
                Spacer(modifier = Modifier.width(12.dp))
                FocusButton(
                    if (probeRunning) "Refreshing…" else "⟳ Refresh live games",
                    enabled = !probeRunning,
                ) { onRefresh() }
            }
        }
        item(key = "events-clock") {
            LiveClockRow(
                now = now,
                choice = clockChoice,
                deviceZone = deviceZone,
                marketLongitude = marketLongitude,
                events = sections.flatMap { section -> section.events },
                onChoose = { zone ->
                    clockChoice = zone
                    clockPrefs.edit().putString(LiveClock.STORAGE_KEY, zone).apply()
                },
            )
        }
        items(items = ordered, key = { "section|${it.sport}" }) { section ->
            Column(modifier = Modifier.fillMaxWidth().padding(vertical = 8.dp)) {
                Row(
                    modifier = Modifier.padding(
                        start = SCREEN_GUTTER,
                        end = SCREEN_GUTTER,
                        bottom = 8.dp,
                    ),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Icon(
                        imageVector = placeholderIconFor(section.sport),
                        contentDescription = null,
                        tint = palette.gold,
                        modifier = Modifier.size(22.dp),
                    )
                    Spacer(modifier = Modifier.width(10.dp))
                    Text(
                        text = section.sport,
                        style = MaterialTheme.typography.titleMedium,
                        color = palette.onSurface,
                        fontWeight = FontWeight.SemiBold,
                    )
                    Spacer(modifier = Modifier.width(10.dp))
                    Text(
                        text = section.events.size.toString(),
                        style = MaterialTheme.typography.labelMedium,
                        color = palette.mutedText,
                    )
                }
                LazyRow(
                    modifier = Modifier.focusRestorer().focusGroup(),
                    contentPadding = PaddingValues(horizontal = SCREEN_GUTTER),
                    horizontalArrangement = Arrangement.spacedBy(CARD_GAP),
                ) {
                    itemsIndexed(
                        items = section.events,
                        key = { _, event -> event.key },
                    ) { _, event ->
                        EventCard(
                            event = event,
                            status = feedStatus[event.key],
                            now = now,
                            teamLogos = teamLogos,
                            clockZone = LiveClock.resolveZone(clockChoice, deviceZone),
                            // A game with no working feed is listed but not clickable (1.1.43).
                            onClick = { event.servers.firstOrNull()?.let(onSelect) },
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun EventCard(
    event: LiveEvent,
    status: LiveFeedStatus?,
    now: Long,
    teamLogos: Map<String, String>,
    // The zone the tab's clock is set to, so a card and the clock above it can
    // never show two different times for one kickoff.
    clockZone: String = "",
    onClick: () -> Unit,
) {
    val palette = LocalTvPalette.current
    val teams = remember(event.title) { teamsOf(event.title) }
    val kickoffUtc = event.kickoffUtc
    val upcoming = kickoffUtc != null && kickoffUtc > now
    val secondsLeft = kickoffUtc?.let { kickoff -> (kickoff - now).takeIf { left -> left > 0 } }
    var focused by remember { mutableStateOf(false) }
    val scale = animateFloatAsState(
        targetValue = if (focused) 1.03f else 1f,
        animationSpec = tween(durationMillis = 110, easing = FastOutSlowInEasing),
        label = "eventCardScale",
    )
    Surface(
        modifier = Modifier
            .width(320.dp)
            .height(196.dp)
            .graphicsLayer {
                scaleX = scale.value
                scaleY = scale.value
            }
            .onFocusChanged { focused = it.isFocused }
            .tvClickable(onClick)
            .focusOutline(focused, RoundedCornerShape(12.dp)),
        shape = RoundedCornerShape(12.dp),
        color = if (focused) palette.cardBackgroundFocused else palette.cardBackground,
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(12.dp),
        ) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                // A refused fixture keeps its place on the tab (1.1.43).
                val offline = event.servers.isEmpty()
                val (pillColor, pillText) = when {
                    offline -> palette.offlinePill to "Stream offline"
                    status == Answering -> palette.liveRed to "LIVE"
                    upcoming -> palette.upcomingPill to "Not live yet"
                    status == Silent -> palette.offlinePill to "NO SIGNAL"
                    else -> palette.goldDim to "CHECKING"
                }
                Box(
                    modifier = Modifier
                        .background(pillColor, RoundedCornerShape(4.dp))
                        .padding(horizontal = 6.dp, vertical = 2.dp),
                ) {
                    Text(
                        text = pillText,
                        style = MaterialTheme.typography.labelSmall,
                        color = palette.onAccent,
                        fontWeight = FontWeight.Bold,
                        letterSpacing = 0.8.sp,
                    )
                }
                Spacer(modifier = Modifier.width(8.dp))
                Text(
                    text = event.sport,
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.mutedText,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                )
            }
            Spacer(modifier = Modifier.height(8.dp))
            if (teams != null) {
                EventTeamRow(name = teams.first, logoUrl = teamLogos[teamKey(teams.first)])
                Spacer(modifier = Modifier.height(6.dp))
                Text(
                    text = "vs",
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.mutedText,
                    modifier = Modifier.padding(start = 44.dp),
                )
                Spacer(modifier = Modifier.height(2.dp))
                EventTeamRow(name = teams.second, logoUrl = teamLogos[teamKey(teams.second)])
            } else {
                Text(
                    text = event.title,
                    style = MaterialTheme.typography.titleSmall,
                    color = palette.onSurface,
                    maxLines = 2,
                    overflow = TextOverflow.Ellipsis,
                    modifier = Modifier.weight(1f),
                )
            }
            if (upcoming) {
                Spacer(modifier = Modifier.height(4.dp))
                Text(
                    text = "Kickoff in ${countdownText(secondsLeft ?: 0)}",
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.gold,
                    fontWeight = FontWeight.SemiBold,
                )
                Text(
                    text = "Starts ${kickoffTime(event.kickoffUtc ?: 0L, clockZone)}",
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.mutedText,
                )
            } else {
                Spacer(modifier = Modifier.weight(1f))
            }
            Row(verticalAlignment = Alignment.CenterVertically) {
                Icon(
                    imageVector = Icons.Filled.PlayArrow,
                    contentDescription = null,
                    tint = if (event.servers.isEmpty()) palette.mutedText else palette.gold,
                    modifier = Modifier.size(14.dp),
                )
                Spacer(modifier = Modifier.width(6.dp))
                Text(
                    text = when {
                        event.servers.isEmpty() -> "No working stream right now"
                        event.servers.size > 1 -> "${event.servers.size} streams · automatic fallback"
                        else -> "1 stream"
                    },
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.mutedText,
                    maxLines = 1,
                )
            }
        }
    }
}

/** One team line of an event card: its crest and its name. */
@Composable
private fun EventTeamRow(name: String, logoUrl: String?) {
    val palette = LocalTvPalette.current
    Row(verticalAlignment = Alignment.CenterVertically) {
        TeamLogo(name = name, logoUrl = logoUrl, size = 34.dp)
        Spacer(modifier = Modifier.width(10.dp))
        Text(
            text = name,
            style = MaterialTheme.typography.bodyMedium,
            color = palette.onSurface,
            fontWeight = FontWeight.SemiBold,
            maxLines = 1,
            overflow = TextOverflow.Ellipsis,
        )
    }
}

/** A team's official crest when the repository has one, the drawn badge otherwise. */
@Composable
private fun TeamLogo(name: String, logoUrl: String?, size: Dp = 32.dp) {
    val context = LocalContext.current
    var failed by remember(name, logoUrl) { mutableStateOf(false) }
    Box(modifier = Modifier.size(size), contentAlignment = Alignment.Center) {
        TeamCrest(name = name, modifier = Modifier.fillMaxSize(), size = size)
        if (logoUrl != null && !failed) {
            // 1.1.49: crests decode at a fixed 96 px instead of full resolution.
            val request = remember(logoUrl, context) {
                ImageRequest.Builder(context)
                    .data(logoUrl)
                    .size(96)
                    .crossfade(false)
                    .build()
            }
            AsyncImage(
                model = request,
                contentDescription = null,
                contentScale = ContentScale.Fit,
                modifier = Modifier.fillMaxSize(),
                onState = { state ->
                    if (state is AsyncImagePainter.State.Error) failed = true
                },
            )
        }
    }
}

// ------------------------------------------------------------------ guide tab
// ------------------------------------------------------------------ guide tab

@Composable
private fun GuideScreen(
    library: Library,
    now: Long,
    liveIndex: Map<String, LiveEvent>,
    onSelect: (Channel) -> Unit,
) {
    val palette = LocalTvPalette.current
    if (library.guideLoading) {
        CenteredMessage("Channels are ready.\nLoading programme listings…")
        return
    }
    if (library.guideError != null) {
        CenteredMessage(
            "${library.guideError}\n\n" +
                "You can still browse and play channels from the Channels tab."
        )
        return
    }

    // The synthetic live-event rows only need a window that contains "now";
    // rebuilding every channel, remapping every programme and re-sorting the
    // list once a minute while this tab was open was wasted work.
    val entries = remember(library.channels, library.programmes, liveIndex) {
        val withGuide = library.channels
            .mapNotNull { channel ->
                val list = library.programmes[channel.id]
                if (list.isNullOrEmpty()) null else channel to list
            }
        // The scrapers' live-game feeds share placeholder EPG ids, so no
        // upstream guide ever lists them. The name itself says what is on:
        // show the matchup as the listing instead of "nothing listed".
        val eventRows = library.channels.mapNotNull { channel ->
            val event = liveIndex[channel.url] ?: return@mapNotNull null
            if (!library.programmes[channel.id].isNullOrEmpty()) return@mapNotNull null
            channel to listOf(
                Programme(
                    channelId = channel.id,
                    start = now - 6L * 3600L,
                    end = now + 18L * 3600L,
                    title = event.title,
                    desc = "Live ${event.sport} event feed. Game streams are " +
                        "published without an upstream schedule, so the " +
                        "matchup comes from the playlist itself.",
                    category = event.sport,
                    icon = "",
                    episode = "",
                ),
            )
        }
        (withGuide + eventRows).sortedBy { it.first.name.lowercase() }
    }

    if (entries.isEmpty()) {
        CenteredMessage(
            "No programme listings are in this build.\n" +
                "Every channel still opens from the Channels tab."
        )
        return
    }

    LazyColumn(
        modifier = Modifier.fillMaxSize(),
        contentPadding = PaddingValues(
            start = SCREEN_GUTTER,
            end = SCREEN_GUTTER,
            bottom = 48.dp,
        ),
        verticalArrangement = Arrangement.spacedBy(10.dp),
    ) {
        item {
            Text(
                text = "What's on now · ${entries.size} channels with listings",
                style = MaterialTheme.typography.titleMedium,
                color = palette.onSurface,
                modifier = Modifier.padding(bottom = 6.dp),
            )
        }
        itemsIndexed(
            items = entries,
            key = { index, entry -> "$index|${entry.first.id}|${entry.first.url}" },
        ) { _, entry ->
            val (channel, programmes) = entry
            GuideRow(
                channel = channel,
                programmes = programmes,
                now = now,
                onClick = { onSelect(channel) },
            )
        }
    }
}

@Composable
private fun GuideRow(
    channel: Channel,
    programmes: List<Programme>,
    now: Long,
    onClick: () -> Unit,
) {
    val palette = LocalTvPalette.current
    var focused by remember { mutableStateOf(false) }
    val current = nowPlaying(programmes, now)
    val next = nextUp(programmes, now)

    Surface(
        modifier = Modifier
            .fillMaxWidth()
            .heightIn(min = 96.dp)
            .onFocusChanged { focused = it.isFocused }
            .tvClickable(onClick)
            .focusOutline(focused, RoundedCornerShape(12.dp), restColor = palette.restStroke),
        shape = RoundedCornerShape(12.dp),
        color = if (focused) palette.cardBackgroundFocused else palette.cardBackground,
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 16.dp, vertical = 12.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Box(
                modifier = Modifier
                    .width(72.dp)
                    .height(56.dp),
                contentAlignment = Alignment.Center,
            ) {
                ChannelLogoBox(
                    channel = channel,
                    modifier = Modifier.fillMaxSize(),
                )
            }
            Spacer(modifier = Modifier.width(16.dp))
            Column(modifier = Modifier.weight(1f)) {
                Text(
                    text = channel.name,
                    style = MaterialTheme.typography.titleSmall,
                    color = palette.onSurface,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                )
                Spacer(modifier = Modifier.height(4.dp))
                if (current != null) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Box(
                            modifier = Modifier
                                .background(palette.liveRed, RoundedCornerShape(4.dp))
                                .padding(horizontal = 6.dp, vertical = 2.dp),
                        ) {
                            Text(
                                text = "NOW",
                                style = MaterialTheme.typography.labelSmall,
                                color = palette.onAccent,
                                fontWeight = FontWeight.Bold,
                                letterSpacing = 0.6.sp,
                            )
                        }
                        Spacer(modifier = Modifier.width(8.dp))
                        Text(
                            text = current.title,
                            style = MaterialTheme.typography.bodyMedium,
                            color = palette.onSurface,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis,
                            modifier = Modifier.weight(1f, fill = false),
                        )
                        Spacer(modifier = Modifier.width(12.dp))
                        Text(
                            text = formatRange(current.start, current.end),
                            style = MaterialTheme.typography.labelSmall,
                            color = palette.mutedText,
                        )
                    }
                    Spacer(modifier = Modifier.height(6.dp))
                    ProgressLine(fraction = progressOf(current, now))
                } else {
                    Text(
                        text = "Nothing listed at this hour",
                        style = MaterialTheme.typography.bodySmall,
                        color = palette.mutedText,
                    )
                }
                if (next != null) {
                    Spacer(modifier = Modifier.height(6.dp))
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text(
                            text = "NEXT",
                            style = MaterialTheme.typography.labelSmall,
                            color = palette.mutedText,
                            fontWeight = FontWeight.Bold,
                        )
                        Spacer(modifier = Modifier.width(8.dp))
                        Text(
                            text = "${formatClock(next.start)} · ${next.title}",
                            style = MaterialTheme.typography.bodySmall,
                            color = palette.mutedText,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis,
                        )
                    }
                }
            }
        }
    }
}

/** Small playbill-style plaque: the shipped version under the brand name. */
@Composable
private fun VersionPlaque(version: String) {
    val palette = LocalTvPalette.current
    Box(
        modifier = Modifier
            .border(
                width = 1.dp,
                color = palette.goldDim,
                shape = RoundedCornerShape(6.dp),
            )
            .padding(horizontal = 8.dp, vertical = 3.dp),
    ) {
        Text(
            text = version,
            style = MaterialTheme.typography.labelSmall,
            color = palette.goldDim,
            fontWeight = FontWeight.SemiBold,
            letterSpacing = 0.8.sp,
            maxLines = 1,
        )
    }
}

@Composable
private fun ProgressLine(fraction: Float) {
    val palette = LocalTvPalette.current
    Box(
        modifier = Modifier
            .fillMaxWidth()
            .height(4.dp)
            .background(palette.track, RoundedCornerShape(2.dp)),
    ) {
        Box(
            modifier = Modifier
                .fillMaxWidth(fraction.coerceIn(0f, 1f))
                .height(4.dp)
                .background(palette.gold, RoundedCornerShape(2.dp)),
        )
    }
}

// --------------------------------------------------------------- settings tab

private fun formatMegabytes(bytes: Long): String =
    String.format(java.util.Locale.US, "%.1f MB", bytes / (1024.0 * 1024.0))

@Composable
private fun SettingsScreen(
    library: Library,
    status: String,
    now: Long,
    sleepTimerEndsAt: Long = 0L,
    onSetSleepTimer: (Int) -> Unit = {},
    onCancelSleepTimer: () -> Unit = {},
    refreshInfo: RefreshInfo,
    updateInfo: AppUpdateState,
    diagnostics: DiagnosticsReport?,
    diagnosticsRunning: Boolean,
    onForceRefresh: () -> Unit,
    onReset: () -> Unit,
    onCheckForUpdate: () -> Unit,
    onDownloadUpdate: () -> Unit,
    onInstallUpdate: () -> Unit,
    onCheckForBugs: () -> Unit,
    lastCrash: com.premiumtv.app.update.RecordedCrash? = null,
    onClearCrashLog: () -> Unit = {},
    hiddenChannelCount: Int = 0,
    onRestoreHiddenChannels: () -> Unit = {},
    localChannels: List<Channel> = emptyList(),
    localLabel: String = "",
    localMarkets: List<String> = emptyList(),
    onEditLocalChannels: () -> Unit = {},
    themesOpen: Boolean = false,
    onThemesOpenChange: (Boolean) -> Unit = {},
    themeMode: String = THEME_MODE_SYSTEM,
    themeId: String = DEFAULT_THEME_ID,
    xpState: WatchXpState = WatchXpState(),
    onThemeModeChange: (String) -> Unit = {},
    onChooseTheme: (TvTheme) -> Boolean = { true },
) {
    val palette = LocalTvPalette.current
    val meta = library.meta
    var showDetails by rememberSaveable { mutableStateOf(false) }
    // Restore the D-pad to the Themes row after ThemeScreen's Back; the row is
    // the only focus target that left composition when Themes opened.
    val themesFocus = remember { FocusRequester() }
    var themesWereOpen by remember { mutableStateOf(false) }
    LaunchedEffect(themesOpen) {
        if (themesOpen) {
            themesWereOpen = true
        } else if (themesWereOpen) {
            themesWereOpen = false
            repeat(5) {
                if (themesFocus.requestFocusSafely()) return@LaunchedEffect
                delay(50L)
            }
        }
    }
    val busy = refreshInfo.inProgress || library.guideLoading
    val guideLine = when {
        library.guideLoading -> "loading…"
        library.guideError != null -> "unavailable"
        else -> "${library.programmes.size} channels with guide"
    }
    // 1.1.49: the Themes screen replaces the Settings list until Back.
    if (themesOpen) {
        ThemeScreen(
            mode = themeMode,
            themeId = themeId,
            xpState = xpState,
            onModeChange = onThemeModeChange,
            onChooseTheme = onChooseTheme,
            onBack = { onThemesOpenChange(false) },
        )
        return
    }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .verticalScroll(rememberScrollState())
            .padding(start = SCREEN_GUTTER, end = SCREEN_GUTTER, bottom = 48.dp),
    ) {
        // ---------------------------------------------------- version card
        // One compact card replaces the old three headings: the version, what
        // it carries and the only three actions most people need.
        Surface(
            modifier = Modifier.fillMaxWidth(),
            shape = RoundedCornerShape(16.dp),
            color = palette.cardBackground,
            border = BorderStroke(1.dp, palette.goldDim.copy(alpha = 0.45f)),
        ) {
            Column(modifier = Modifier.padding(horizontal = 20.dp, vertical = 16.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Column(modifier = Modifier.weight(1f)) {
                        Text(
                            text = "PremiumTV",
                            style = MaterialTheme.typography.labelMedium,
                            color = palette.goldDim,
                            fontWeight = FontWeight.Bold,
                            letterSpacing = 1.4.sp,
                        )
                        Text(
                            text = "Version ${BuildConfig.VERSION_NAME}",
                            style = MaterialTheme.typography.headlineSmall,
                            color = palette.onSurface,
                            fontWeight = FontWeight.Bold,
                        )
                    }
                    Text(
                        text = if (meta.libraryScope == "all") "GLOBAL LIBRARY" else "STABLE · USA",
                        style = MaterialTheme.typography.labelMedium,
                        color = if (meta.libraryScope == "all") palette.gold else palette.mutedText,
                        fontWeight = FontWeight.Bold,
                        letterSpacing = 1.2.sp,
                    )
                }
                Spacer(modifier = Modifier.height(10.dp))
                Row(modifier = Modifier.fillMaxWidth()) {
                    CompactStat("Channels", library.channels.size.toString(), Modifier.weight(1f))
                    CompactStat("Categories", library.groups.size.toString(), Modifier.weight(1f))
                    CompactStat("Guide", guideLine, Modifier.weight(1.4f))
                }
                Spacer(modifier = Modifier.height(6.dp))
                Text(
                    text = "Library built ${meta.generatedUtc.ifBlank { "unknown" }}",
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.mutedText,
                )
            }
        }

        Spacer(modifier = Modifier.height(14.dp))

        // ------------------------------------------------------- actions
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .horizontalScroll(rememberScrollState()),
            horizontalArrangement = Arrangement.spacedBy(10.dp),
        ) {
            FocusButton(
                if (busy) "Refreshing…" else "Force refresh",
                enabled = !busy,
            ) { onForceRefresh() }
            FocusButton(
                if (updateInfo.checking) "Checking…" else "Check for update",
                enabled = !updateInfo.busy,
            ) { onCheckForUpdate() }
            FocusButton(
                if (diagnosticsRunning) "Checking for bugs…" else "Check for bugs",
                enabled = !diagnosticsRunning,
            ) { onCheckForBugs() }
            if (updateInfo.updateAvailable) {
                FocusButton(
                    when {
                        updateInfo.downloading && updateInfo.progressPercent >= 0 ->
                            "Downloading… ${updateInfo.progressPercent}%"
                        updateInfo.downloading -> "Downloading…"
                        updateInfo.installerReady -> "Install update"
                        else -> "Download update"
                    },
                    enabled = !updateInfo.busy,
                ) {
                    if (updateInfo.installerReady) onInstallUpdate() else onDownloadUpdate()
                }
            }
        }

        // One status line, not a paragraph: whichever action ran last wins.
        val statusLine = when {
            refreshInfo.inProgress -> status.ifBlank { "Refreshing all data…" }
            library.guideLoading -> "Channels ready · loading the guide…"
            updateInfo.error != null -> updateInfo.error
            diagnosticsRunning -> "Checking the library for bugs…"
            diagnostics != null -> diagnostics.headline
            status.isNotBlank() -> status
            else -> updateInfo.message
        }
        Spacer(modifier = Modifier.height(10.dp))
        Text(
            text = statusLine,
            style = MaterialTheme.typography.bodySmall,
            color = when {
                updateInfo.error != null -> palette.errorText
                refreshInfo.inProgress || diagnosticsRunning -> palette.gold
                else -> palette.mutedText
            },
            maxLines = 2,
            overflow = TextOverflow.Ellipsis,
        )

        // ---------------------------------------------------- sleep timer
        Spacer(modifier = Modifier.height(14.dp))
        SleepTimerCard(
            now = now,
            endsAtMillis = sleepTimerEndsAt,
            onSet = onSetSleepTimer,
            onCancel = onCancelSleepTimer,
        )

        // --------------------------------------------------- bug check card
        if (diagnostics != null) {
            Spacer(modifier = Modifier.height(12.dp))
            DiagnosticsCard(diagnostics)
        }

        // ------------------------------------------------- last crash (1.1.14)
        if (lastCrash != null) {
            Spacer(modifier = Modifier.height(12.dp))
            CrashLogCard(lastCrash, onClearCrashLog)
        }

        // -------------------------------------------------- local channels
        Spacer(modifier = Modifier.height(14.dp))
        Surface(
            modifier = Modifier.fillMaxWidth(),
            shape = RoundedCornerShape(14.dp),
            color = palette.cardBackground,
            border = BorderStroke(1.dp, palette.panelStroke),
        ) {
            Column(modifier = Modifier.padding(horizontal = 18.dp, vertical = 12.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Column(modifier = Modifier.weight(1f)) {
                        Text(
                            text = "Local channels",
                            style = MaterialTheme.typography.titleSmall,
                            color = palette.onSurface,
                            fontWeight = FontWeight.SemiBold,
                        )
                        Text(
                            text = when {
                                localLabel.isBlank() || localLabel == "Not set" ->
                                    "Add your location, ZIP or state to find local stations."
                                localChannels.isEmpty() ->
                                    "$localLabel · no published station plays there right now."
                                else -> "$localLabel · ${localChannels.size} station(s)" +
                                    if (localMarkets.isNotEmpty()) " in ${localMarkets.joinToString(", ")}" else ""
                            },
                            style = MaterialTheme.typography.labelSmall,
                            color = palette.mutedText,
                        )
                    }
                    Spacer(modifier = Modifier.width(10.dp))
                    FocusButton("Set area") { onEditLocalChannels() }
                }
            }
        }

        Spacer(modifier = Modifier.height(14.dp))

        // ------------------------------------------------------ quick facts
        Surface(
            modifier = Modifier.fillMaxWidth(),
            shape = RoundedCornerShape(14.dp),
            color = palette.cardBackground,
            border = BorderStroke(1.dp, palette.panelStroke),
        ) {
            Column(modifier = Modifier.padding(horizontal = 18.dp, vertical = 10.dp)) {
                CompactRow(
                    "Themes",
                    "${themeById(themeId).name} · ${themeModeLabel(themeMode)} · ${xpState.xp} XP",
                    rowModifier = Modifier.focusRequester(themesFocus),
                    onClick = { onThemesOpenChange(true) },
                )
                CompactRow("Newest stable release", updateInfo.latestStableVersion ?: "Not checked yet")
                CompactRow(
                    "Last update check",
                    if (updateInfo.lastCheckedAtMillis > 0L) {
                        formatRefreshInstant(updateInfo.lastCheckedAtMillis)
                    } else {
                        "Not yet"
                    },
                )
                CompactRow(
                    "Last successful refresh",
                    if (refreshInfo.lastSuccessAtMillis > 0L) {
                        formatRefreshInstant(refreshInfo.lastSuccessAtMillis)
                    } else {
                        "Not yet"
                    },
                )
                CompactRow(
                    "Next background check",
                    if (refreshInfo.nextAutomaticAtMillis > 0L) {
                        formatRefreshInstant(refreshInfo.nextAutomaticAtMillis)
                    } else {
                        "Being scheduled"
                    },
                )
                CompactRow(
                    "Showing",
                    if (library.refreshed) "Latest copy downloaded by the app" else "Data bundled in this APK",
                )
                CompactRow(
                    "Dead channels hidden",
                    if (hiddenChannelCount > 0) {
                        "$hiddenChannelCount channel(s) whose every feed failed. Hidden for 7 days."
                    } else {
                        "None — every published channel is on the list"
                    },
                )
            }
        }

        if (hiddenChannelCount > 0) {
            Spacer(modifier = Modifier.height(10.dp))
            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Text(
                    text = "Channels the player watched fail are hidden until the next refresh. " +
                        "Restore them to try again — a dead link may have come back.",
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.mutedText,
                    modifier = Modifier.weight(1f),
                )
                Spacer(modifier = Modifier.width(12.dp))
                FocusButton("Restore hidden channels") { onRestoreHiddenChannels() }
            }
        }

        Spacer(modifier = Modifier.height(10.dp))
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            FocusButton(if (showDetails) "Hide details" else "Show details", enabled = true) {
                showDetails = !showDetails
            }
            FocusButton("Reset to bundled data", enabled = !busy) { onReset() }
        }

        if (showDetails) {
            Spacer(modifier = Modifier.height(12.dp))
            Surface(
                modifier = Modifier.fillMaxWidth(),
                shape = RoundedCornerShape(14.dp),
                color = palette.insetBackground,
                border = BorderStroke(1.dp, palette.panelStroke),
            ) {
                Column(modifier = Modifier.padding(horizontal = 18.dp, vertical = 10.dp)) {
                    CompactRow("Source playlist", meta.playlist.ifBlank { "unknown" })
                    CompactRow("Source guide", meta.guide.ifBlank { "unknown" })
                    CompactRow("Playlist URL", meta.playlistUrl.ifBlank { "(not bundled)" })
                    CompactRow("Guide URL", meta.guideUrl.ifBlank { "(not bundled)" })
                    if (meta.windowStart > 0L) {
                        CompactRow("Guide window", "${formatDay(meta.windowStart)} – ${formatDay(meta.windowEnd)}")
                    }
                    if (meta.previewFeatures.isNotEmpty()) {
                        CompactRow("Preview features", meta.previewFeatures.sorted().joinToString())
                    }
                    CompactRow("Last refresh result", refreshInfo.lastMessage)
                }
            }
        }

        Spacer(modifier = Modifier.height(16.dp))
        Text(
            text = "Force refresh downloads the playlist and guide again. Checks and " +
                "downloads use GitHub only; the bug check stays on this device. " +
                "PremiumTV ${BuildConfig.VERSION_NAME} — publicly listed streams only.",
            style = MaterialTheme.typography.labelSmall,
            color = palette.mutedText,
        )
    }
}

@Composable
private fun CompactStat(label: String, value: String, modifier: Modifier = Modifier) {
    val palette = LocalTvPalette.current
    Column(modifier = modifier.padding(end = 8.dp)) {
        Text(
            text = label,
            style = MaterialTheme.typography.labelSmall,
            color = palette.mutedText,
        )
        Text(
            text = value,
            style = MaterialTheme.typography.bodyMedium,
            color = palette.onSurface,
            fontWeight = FontWeight.SemiBold,
            maxLines = 1,
            overflow = TextOverflow.Ellipsis,
        )
    }
}

@Composable
private fun CompactRow(
    label: String,
    value: String,
    rowModifier: Modifier = Modifier,
    onClick: (() -> Unit)? = null,
) {
    val palette = LocalTvPalette.current
    var focused by remember { mutableStateOf(false) }
    // Two columns fit a TV comfortably; on a narrow window the fixed 190 dp
    // label used to squeeze the value to a few characters. Stack instead.
    // 1.1.49: a row with onClick is a focusable Settings entry (Themes), on
    // the same two-column pattern as the read-only facts.
    val modifier = if (onClick != null) {
        rowModifier
            .fillMaxWidth()
            .padding(vertical = 2.dp)
            .onFocusChanged { focused = it.isFocused }
            .focusOutline(focused, RoundedCornerShape(10.dp), restColor = Color.Transparent)
            .tvClickable(onClick)
            .background(
                if (focused) palette.cardBackgroundFocused else palette.cardBackground,
                RoundedCornerShape(10.dp),
            )
            .padding(horizontal = 10.dp, vertical = 4.dp)
    } else {
        rowModifier.fillMaxWidth().padding(vertical = 4.dp)
    }
    BoxWithConstraints(modifier = modifier) {
        if (maxWidth < 420.dp) {
            Column {
                Text(
                    text = label,
                    style = MaterialTheme.typography.labelMedium,
                    color = palette.mutedText,
                )
                Text(
                    text = value,
                    style = MaterialTheme.typography.bodySmall,
                    color = palette.onSurface,
                )
            }
        } else {
            Row(verticalAlignment = Alignment.Top) {
                Text(
                    text = label,
                    style = MaterialTheme.typography.labelMedium,
                    color = palette.mutedText,
                    modifier = Modifier.width(190.dp),
                )
                Text(
                    text = value,
                    style = MaterialTheme.typography.bodySmall,
                    color = palette.onSurface,
                    modifier = Modifier.weight(1f),
                )
            }
        }
    }
}

/**
 * The last fatal error this device recorded (1.1.14).
 *
 * 1.1.12 wrote the record but showed it nowhere, so a crash could only be
 * reported as "it crashed". This shows the class, message, time and first
 * frames, which is what makes a fix possible, and clears it on request so an
 * old crash does not keep appearing after it has been dealt with.
 */
@Composable
private fun CrashLogCard(
    crash: com.premiumtv.app.update.RecordedCrash,
    onClear: () -> Unit,
) {
    val palette = LocalTvPalette.current
    Surface(
        modifier = Modifier.fillMaxWidth(),
        shape = RoundedCornerShape(14.dp),
        color = palette.cardBackground,
        border = BorderStroke(1.dp, palette.errorText.copy(alpha = 0.55f)),
    ) {
        Column(modifier = Modifier.padding(horizontal = 18.dp, vertical = 12.dp)) {
            Text(
                text = "Last crash",
                style = MaterialTheme.typography.titleSmall,
                color = palette.errorText,
                fontWeight = FontWeight.Bold,
            )
            Spacer(modifier = Modifier.height(4.dp))
            Text(
                text = crash.summary,
                style = MaterialTheme.typography.bodySmall,
                color = palette.onSurface,
            )
            val context = listOf(
                crash.recordedAt,
                if (crash.thread.isNotBlank()) "thread ${crash.thread}" else "",
            ).filter { it.isNotBlank() }.joinToString(" · ")
            if (context.isNotBlank()) {
                Spacer(modifier = Modifier.height(2.dp))
                Text(
                    text = context,
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.mutedText,
                )
            }
            crash.frames.take(6).forEach { frame ->
                Text(
                    text = frame,
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.mutedText,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                )
            }
            Spacer(modifier = Modifier.height(8.dp))
            FocusButton("Clear crash log") { onClear() }
        }
    }
}

@Composable
private fun DiagnosticsCard(report: DiagnosticsReport) {
    val palette = LocalTvPalette.current
    val accent = when {
        report.problemCount > 0 -> palette.errorText
        report.warningCount > 0 -> palette.gold
        else -> palette.ok
    }
    Surface(
        modifier = Modifier.fillMaxWidth(),
        shape = RoundedCornerShape(14.dp),
        color = palette.cardBackground,
        border = BorderStroke(1.dp, accent.copy(alpha = 0.55f)),
    ) {
        Column(modifier = Modifier.padding(horizontal = 18.dp, vertical = 12.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(
                    text = report.headline,
                    style = MaterialTheme.typography.titleSmall,
                    color = accent,
                    fontWeight = FontWeight.Bold,
                    modifier = Modifier.weight(1f),
                )
                Text(
                    text = "${report.okCount} ok · ${report.warningCount} warn · ${report.problemCount} fail",
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.mutedText,
                )
            }
            Spacer(modifier = Modifier.height(6.dp))
            for (check in report.checks) {
                val color = when (check.status) {
                    DiagnosticStatus.Ok -> palette.ok
                    DiagnosticStatus.Warning -> palette.gold
                    DiagnosticStatus.Problem -> palette.errorText
                }
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(vertical = 3.dp),
                    verticalAlignment = Alignment.Top,
                ) {
                    Text(
                        text = when (check.status) {
                            DiagnosticStatus.Ok -> "OK"
                            DiagnosticStatus.Warning -> "WARN"
                            DiagnosticStatus.Problem -> "FAIL"
                        },
                        style = MaterialTheme.typography.labelSmall,
                        color = color,
                        fontWeight = FontWeight.Bold,
                        modifier = Modifier.width(52.dp),
                    )
                    Text(
                        text = check.label,
                        style = MaterialTheme.typography.bodySmall,
                        color = palette.onSurface,
                        fontWeight = FontWeight.SemiBold,
                        modifier = Modifier.width(150.dp),
                    )
                    Text(
                        text = check.detail,
                        style = MaterialTheme.typography.bodySmall,
                        color = palette.mutedText,
                        modifier = Modifier.weight(1f),
                    )
                }
            }
        }
    }
}

/** Seconds remaining until kickoff, as "mm:ss", "h:mm:ss" or "dd hh:mm:ss". */
private fun countdownText(seconds: Long): String =
    when {
        seconds < 3600 -> String.format(Locale.US, "%02d:%02d", seconds / 60, seconds % 60)
        seconds < 86400 ->
            String.format(Locale.US, "%d:%02d:%02d", seconds / 3600, (seconds % 3600) / 60, seconds % 60)
        else ->
            String.format(
                Locale.US, "%dd %02d:%02d:%02d",
                seconds / 86400, (seconds % 86400) / 3600, (seconds % 3600) / 60, seconds % 60,
            )
    }

/** A scheduled kickoff in the device's local time, e.g. "5:45 PM". */
private fun kickoffTime(kickoffUtcSeconds: Long, zone: String = ""): String =
    LiveClock.kickoffText(kickoffUtcSeconds * 1000L, zone)

/**
 * The Live Events clock: one ticking clock, in the zone every kickoff on the
 * tab is read in, plus the zone picker and the next-kickoff line.
 *
 * A kickoff is one instant, and "5:45 PM" only means something next to the
 * clock it is read on - so the clock and the cards are always the same zone
 * (data/LiveClock.kt decides which one, and never leaves the device).
 */
@Composable
private fun LiveClockRow(
    now: Long,
    choice: String,
    deviceZone: String,
    marketLongitude: Double?,
    events: List<LiveEvent>,
    onChoose: (String) -> Unit,
) {
    val palette = LocalTvPalette.current
    val nowMs = now * 1000L
    val zone = remember(choice, deviceZone) { LiveClock.resolveZone(choice, deviceZone) }
    val clock = remember(now, zone) { LiveClock.clockText(nowMs, zone) }
    val offset = remember(now, zone) { LiveClock.offsetLabel(nowMs, zone) }
    val delta = remember(now, zone, deviceZone) { LiveClock.deltaLabel(nowMs, zone, deviceZone) }
    val upcoming = remember(events, now) {
        LiveClock.nextKickoff(events.map { it.kickoffUtc to it.title }, now)
    }
    val summary = remember(now, zone, deviceZone, events) {
        LiveClock.summary(
            now, choice, deviceZone,
            events.map { it.kickoffUtc to it.title },
        )
    }
    // The picker is a plain cycling button rather than a dropdown: a remote
    // has no pointer, and one press per zone beats a nested menu on a TV.
    val zones = remember(deviceZone, marketLongitude) {
        LiveClock.suggestZones(deviceZone, marketLongitude)
    }
    // The cycle starts at the device's own clock ("follow the device"), then
    // walks the offered zones and returns to the top.
    val cycle = remember(zones, deviceZone) {
        listOf("") + zones.map { it.zone }.filter { it != deviceZone }
    }
    fun step(direction: Int) {
        if (cycle.size <= 1) return
        val index = cycle.indexOf(choice).takeIf { it >= 0 } ?: 0
        onChoose(cycle[(index + direction + cycle.size) % cycle.size])
    }
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .padding(start = SCREEN_GUTTER, end = SCREEN_GUTTER, top = 2.dp, bottom = 8.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Box(
            modifier = Modifier
                .size(8.dp)
                .background(
                    if (upcoming != null && upcoming.first - now in 0..3600) palette.gold else palette.mutedText,
                    RoundedCornerShape(50),
                ),
        )
        Spacer(modifier = Modifier.width(9.dp))
        Column(modifier = Modifier.weight(1f)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(
                    text = clock,
                    style = MaterialTheme.typography.titleSmall,
                    color = palette.onSurface,
                    fontWeight = FontWeight.Bold,
                )
                Spacer(modifier = Modifier.width(8.dp))
                Text(
                    text = LiveClock.zoneLabel(zone) + " · " + offset +
                        if (delta.isNotEmpty()) " · $delta" else "",
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.mutedText,
                )
            }
            if (upcoming != null) {
                Text(
                    text = "Next kickoff in " +
                        LiveClock.countdownText(upcoming.first - now) + " · " +
                        LiveClock.kickoffStamp(upcoming.first * 1000L, choice, deviceZone),
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.gold,
                    fontWeight = FontWeight.SemiBold,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                )
            }
            Text(
                text = summary,
                style = MaterialTheme.typography.labelSmall,
                color = palette.mutedText,
                maxLines = 2,
                overflow = TextOverflow.Ellipsis,
            )
        }
        Spacer(modifier = Modifier.width(10.dp))
        FocusButton("◀") { step(-1) }
        Spacer(modifier = Modifier.width(6.dp))
        Text(
            text = if (choice.isEmpty()) "Device clock" else LiveClock.zoneLabel(zone),
            style = MaterialTheme.typography.labelMedium,
            color = palette.onSurface,
            maxLines = 1,
        )
        Spacer(modifier = Modifier.width(6.dp))
        FocusButton("▶") { step(1) }
    }
}

/** The on-demand test catalogue shipped beside the channel list. */
internal fun Context.readVodCatalog(): List<VodItem> = parseVodCatalog(readAsset("vod-catalog.json"))

/** Reads one bundled JSON asset, or null when it is absent or unreadable. */
private fun Context.readAsset(name: String): String? = try {
    assets.open("bundle/$name").use { input -> input.bufferedReader().readText() }
} catch (_: Exception) {
    null
}

/** Team crest URLs keyed by the alias-collapsed team name key. */
private fun Context.readTeamLogos(): Map<String, String> {
    val text = readAsset("team-logos.json") ?: return emptyMap()
    return try {
        val logos = JSONObject(text).getJSONObject("logos")
        buildMap {
            for (i in 0 until logos.length()) {
                val key = logos.names().getString(i)
                put(key, logos.getString(key))
            }
        }
    } catch (_: Exception) {
        emptyMap()
    }
}

/**
 * The fixtures the publish gate refused: no playlist entry is left, but the
 * schedule document records each one as `offline` so the tab can list it with
 * no streams instead of dropping it (1.1.43).
 */
private fun Context.readOfflineFixtures(): List<LiveEvent> {
    val text = readAsset("live-schedule.json") ?: return emptyList()
    return try {
        val games = JSONObject(text).getJSONArray("games")
        buildList {
            for (i in 0 until games.length()) {
                val game = games.getJSONObject(i)
                if (!game.optBoolean("offline", false)) continue
                val key = game.optString("key")
                if (key.isBlank()) continue
                add(
                    LiveEvent(
                        sport = game.optString("sport").ifBlank { "Sports" },
                        title = game.optString("title").ifBlank { key },
                        key = key,
                        servers = emptyList(),
                        kickoffUtc = parseKickoff(game.optString("kickoff_utc")),
                    ),
                )
            }
        }
    } catch (_: Exception) {
        emptyList()
    }
}

/** Matchup key -> kickoff epoch seconds. */
private fun Context.readSchedule(): Map<String, Long> {
    val text = readAsset("live-schedule.json") ?: return emptyMap()
    return try {
        val games = JSONObject(text).getJSONArray("games")
        buildMap {
            for (i in 0 until games.length()) {
                val game = games.getJSONObject(i)
                val key = game.optString("key")
                if (key.isBlank()) continue
                parseKickoff(game.optString("kickoff_utc"))?.let { put(key, it) }
            }
        }
    } catch (_: Exception) {
        emptyMap()
    }
}
