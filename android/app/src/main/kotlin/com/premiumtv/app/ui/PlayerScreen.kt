package com.premiumtv.app.ui

import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.Handler
import android.os.Looper
import android.util.Log
import android.view.KeyEvent as NativeKey
import android.widget.Toast
import androidx.activity.compose.BackHandler
import androidx.annotation.OptIn
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.focusable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxScope
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateMapOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.focus.onFocusChanged
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.RectangleShape
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.input.key.KeyEventType
import androidx.compose.ui.input.key.onPreviewKeyEvent
import androidx.compose.ui.input.key.type
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleEventObserver
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.media3.common.AudioAttributes
import androidx.media3.common.C
import androidx.media3.common.MediaItem
import androidx.media3.common.PlaybackException
import androidx.media3.common.Player
import androidx.media3.common.TrackGroup
import androidx.media3.common.TrackSelectionOverride
import androidx.media3.common.Tracks
import androidx.media3.common.util.UnstableApi
import androidx.media3.datasource.DefaultDataSource
import androidx.media3.datasource.DefaultHttpDataSource
import androidx.media3.exoplayer.DefaultLoadControl
import androidx.media3.exoplayer.DefaultRenderersFactory
import androidx.media3.exoplayer.ExoPlayer
import androidx.media3.exoplayer.source.DefaultMediaSourceFactory
import androidx.media3.exoplayer.source.MediaSource
import androidx.media3.exoplayer.trackselection.DefaultTrackSelector
import androidx.media3.extractor.DefaultExtractorsFactory
import androidx.media3.extractor.ts.DefaultTsPayloadReaderFactory
import androidx.media3.ui.PlayerView
import com.premiumtv.app.BuildConfig
import com.premiumtv.app.data.Channel
import com.premiumtv.app.data.ChannelReport
import com.premiumtv.app.data.Programme
import com.premiumtv.app.data.healthyServersFirst
import java.util.Locale

internal data class AudioTrackCandidate(
    val label: String,
    val language: String,
    val supported: Boolean,
    val selected: Boolean,
    val isSecondary: Boolean,
)

private data class BoundAudioTrack(
    val trackGroup: TrackGroup,
    val trackIndex: Int,
    val candidate: AudioTrackCandidate,
)

/**
 * Picks the best supported audio track index when none is active yet, skipping
 * SAP / commentary / descriptive tracks if a primary supported track exists.
 */
internal fun selectPreferredAudioTrackIndex(candidates: List<AudioTrackCandidate>): Int {
    if (candidates.isEmpty()) return -1
    val primaryIdx = candidates.indexOfFirst { it.supported && !it.isSecondary }
    if (primaryIdx >= 0) return primaryIdx
    return candidates.indexOfFirst { it.supported }
}

internal fun isSecondaryAudioLabel(label: String?, roleFlags: Int = 0): Boolean {
    val secondaryRoles = C.ROLE_FLAG_ALTERNATE or C.ROLE_FLAG_COMMENTARY or C.ROLE_FLAG_DESCRIBES_VIDEO
    if ((roleFlags and secondaryRoles) != 0) return true
    val text = label?.lowercase(Locale.ROOT).orEmpty()
    return Regex("\\b(sap|descriptive|description|dvs|commentary|clean|karaoke)\\b").containsMatchIn(text)
}

internal fun formatPlaybackClock(ms: Long): String {
    if (ms <= 0L) return "0:00"
    val totalSec = ms / 1000L
    val hours = totalSec / 3600L
    val minutes = (totalSec % 3600L) / 60L
    val seconds = totalSec % 60L
    return if (hours > 0L) {
        String.format(Locale.US, "%d:%02d:%02d", hours, minutes, seconds)
    } else {
        String.format(Locale.US, "%d:%02d", minutes, seconds)
    }
}

private const val TAG = "PremiumTV"
private const val VOD_RESUME_PREFS = "premiumtv_vod_positions"

/**
 * How long the full-screen information overlay stays up on its own (1.1.29).
 *
 * It is an identity card for the channel that just opened, not a permanent
 * frame around the picture: it covers score bugs and other on-screen graphics
 * (the same complaint that removed the bottom buttons in 1.1.4). Ten seconds
 * is enough to read the channel, the programme and its description; after
 * that it leaves the picture alone and any remote key brings it back.
 */
private const val INFO_OVERLAY_VISIBLE_MS = 10_000L

private fun loadSavedVodPositionMs(context: Context, id: String): Long {
    if (!id.startsWith("vod-")) return 0L
    return context.getSharedPreferences(VOD_RESUME_PREFS, Context.MODE_PRIVATE)
        .getLong(id, 0L)
}

private fun saveVodPositionMs(context: Context, id: String, posMs: Long, durMs: Long) {
    if (!id.startsWith("vod-") || posMs < 0L) return
    val prefs = context.getSharedPreferences(VOD_RESUME_PREFS, Context.MODE_PRIVATE)
    if (durMs > 20_000L && posMs >= durMs - 12_000L) {
        prefs.edit().remove(id).apply()
    } else if (posMs >= 5_000L) {
        prefs.edit().putLong(id, posMs).apply()
    }
}

/**
 * Playback with automatic multi-server backup (1.1.0) and software FFmpeg +
 * multi-track audio recovery (1.1.3).
 *
 * A channel's feeds are walked by ONE ExoPlayer: when a feed fails, stalls or
 * is already known to be dead, the player hands the same player instance the
 * next server's media source. The 1.0.9 crash fix holds here — no player is
 * rebuilt mid-screen and the PlayerView is never left pointing at a released
 * instance.
 *
 * 1.1.0 changes what the viewer sees. The side player is no longer a floating
 * card over the browser: it is a docked panel on the right (see [SidePanel]),
 * with the category rail and channel list filling the rest of the screen the
 * way IPTV Smarters Pro arranges them. The panel is small while you browse and
 * one press on the picture — or on "⤢ Big screen" — grows it to full screen.
 *
 * When every feed for a channel has failed, [onChannelDead] lets the app hide
 * that channel until the next refresh instead of leaving it in the list to be
 * tapped again.
 */
@OptIn(UnstableApi::class)
@Composable
fun PlayerScreen(
    channel: Channel,
    servers: List<Channel>,
    programmes: List<Programme>,
    now: Long,
    expanded: Boolean = true,
    onExpand: () -> Unit = {},
    onMinimize: () -> Unit = {},
    onClose: () -> Unit,
    // 1.1.30 channel surfing: the list the viewer was browsing, and the one
    // callback that opens another channel without leaving the player.
    surfChannels: List<Channel> = emptyList(),
    onSurf: (Channel) -> Unit = {},
    isFavorite: Boolean = false,
    onToggleFavorite: () -> Unit = {},
    deadUrls: Set<String> = emptySet(),
    onFeedFailed: (Channel) -> Unit = {},
    onChannelDead: (Channel) -> Unit = {},
    // 1.1.49 XP for watching: called once per playing second; returns the XP
    // gained (0 or 1), so the player only shows its toast on a real award.
    onWatchSecond: () -> Int = { 0 },
) {
    val context = LocalContext.current
    val palette = LocalTvPalette.current
    val resumed by rememberLifecycleResumed()
    val isVodItem = channel.id.startsWith("vod-")

    // The feed list is frozen for the life of this channel: health updates
    // arrive while the viewer is already watching, and re-sorting the list
    // underneath them would move the index they are on. Known-dead feeds sink
    // to the back once, when the channel opens.
    val playlist = remember(channel.url) {
        val full = if (servers.any { it.url == channel.url }) servers else listOf(channel) + servers
        healthyServersFirst(full, deadUrls)
    }
    var serverIndex by remember(channel.url) {
        mutableStateOf(playlist.indexOfFirst { it.url == channel.url }.coerceAtLeast(0))
    }

    /**
     * The feed at [index], clamped into the playlist (1.1.17).
     *
     * Every read used to index the playlist with the server index clamped to
     * `lastIndex`, which throws `IllegalArgumentException` the moment an empty
     * list reaches it - clamping into `0..-1` is exactly that. A library
     * refreshed while a channel was open, or a feed list that somehow arrived
     * empty, would have stopped the app inside a listener instead of showing
     * the error card.
     */
    fun feedAt(index: Int): Channel =
        playlist.getOrNull(index.coerceIn(0, (playlist.size - 1).coerceAtLeast(0))) ?: channel

    val current = feedAt(serverIndex)

    // Keyed by channel: opening another channel over the side player must not
    // inherit the last one's error card or its "switching servers" notice.
    var errorMessage by remember(channel.url) { mutableStateOf<String?>(null) }
    var switchNotice by remember(channel.url) { mutableStateOf<String?>(null) }
    var audioNotice by remember(channel.url) { mutableStateOf<String?>(null) }
    var buffering by remember(channel.url) { mutableStateOf(true) }
    var backupsUsed by remember(channel.url) { mutableIntStateOf(0) }
    var audioFallbackUsed by remember(channel.url) { mutableStateOf(false) }
    var vodResumeApplied by remember(channel.url) { mutableStateOf(false) }
    // In-place retries already spent on each feed of this channel, keyed by
    // server index so a fresh feed always gets its own budget. It is a snapshot
    // state map, not a plain MutableMap: the buffering watchdog reads it and
    // must re-run when a retry is spent, otherwise the `LaunchedEffect` key
    // below would not change and the watchdog would never fire again.
    val feedRetries = remember(channel.url) { mutableStateMapOf<Int, Int>() }

    var isPlaying by remember { mutableStateOf(true) }
    var playerReady by remember(channel.url) { mutableStateOf(false) }
    var xpToast by remember { mutableStateOf<String?>(null) }
    var xpToastVisible by remember { mutableStateOf(false) }
    var xpToastSeq by remember { mutableIntStateOf(0) }
    var isMuted by remember { mutableStateOf(false) }
    var positionMs by remember(channel.url) { mutableLongStateOf(0L) }
    var durationMs by remember(channel.url) { mutableLongStateOf(0L) }
    var boundAudioTracks by remember(channel.url) { mutableStateOf<List<BoundAudioTrack>>(emptyList()) }

    // 1.1.29 overlay recall. The information overlay used to be composed for
    // the whole session: it could never be dismissed, and once a viewer left
    // it behind (or docked the player) nothing brought it back on the big
    // screen. Now it appears when a channel opens, hides itself after
    // [INFO_OVERLAY_VISIBLE_MS], and is restored by any remote key or by the
    // ⓘ Info button - never by leaving and reopening the channel.
    var infoVisible by remember(channel.url) { mutableStateOf(true) }
    // 1.1.31: a recall counter. Setting `infoVisible = true` is not a state
    // change when the card is already up, so the auto-hide timer below kept its
    // original deadline and a card recalled at second nine vanished a second
    // later. Every recall bumps this instead, and the timer keys on it.
    var infoRecalls by remember(channel.url) { mutableStateOf(0) }

    // The one way the card is put back: show it, and give it its full ten
    // seconds again. Used by every remote key, the ⓘ Info button, a tune and
    // the notices - never by toggling, because the key press that activates
    // the ⓘ Info button has already recalled the card, and a toggle then hid
    // the card the viewer just asked to see.
    fun recallInfo() {
        infoVisible = true
        infoRecalls++
    }

    // A feed switch, an audio change or an error is something the viewer has to
    // read, so those reopen the overlay and restart its timer.
    LaunchedEffect(switchNotice, audioNotice) {
        if (errorMessage == null) recallInfo()
    }
    LaunchedEffect(infoVisible, infoRecalls, channel.url, errorMessage) {
        if (!infoVisible || errorMessage != null) return@LaunchedEffect
        kotlinx.coroutines.delay(INFO_OVERLAY_VISIBLE_MS)
        infoVisible = false
    }

    // 1.1.30 channel surfing. A remote's CH+ / CH- keys walk [surfChannels] -
    // the category, shelf or search result the viewer was looking at when they
    // opened this channel - and its number keys tune by channel number through
    // the same [findChannelByNumber] the browser's tuner uses. Every result is
    // confirmed by the information card, which names the channel now playing;
    // the entry itself shows in the shared [ChannelNumberOverlay].
    var numberEntry by remember(channel.url) { mutableStateOf("") }
    var tuneMessage by remember { mutableStateOf<String?>(null) }

    fun surf(delta: Int): Boolean {
        val target = channelSurfTarget(surfChannels, channel.url, delta) ?: return false
        numberEntry = ""
        tuneMessage = null
        onSurf(target)
        return true
    }

    fun tuneToChannelNumber(entered: String) {
        if (entered.isBlank()) return
        numberEntry = ""
        val target = findChannelByNumber(surfChannels, entered)
        tuneMessage = when {
            target == null -> "No channel ${entered.trim()}"
            target.url == channel.url -> "Already on ${entered.trim()}"
            else -> "Tuning to ${entered.trim()} · ${target.name}"
        }
        if (target != null && target.url != channel.url) onSurf(target)
        recallInfo()
    }

    // Multi-digit numbers: wait for the last digit, exactly as the browser's
    // tuner does, so "1" then "2" tunes to 12 rather than to 1 and then 2.
    LaunchedEffect(numberEntry, channel.url) {
        if (numberEntry.isBlank()) return@LaunchedEffect
        kotlinx.coroutines.delay(CHANNEL_NUMBER_ENTRY_DELAY_MS)
        tuneToChannelNumber(numberEntry)
    }
    LaunchedEffect(tuneMessage) {
        if (tuneMessage == null) return@LaunchedEffect
        kotlinx.coroutines.delay(1_500L)
        tuneMessage = null
    }

    // ONE ExoPlayer for the whole screen, configured with:
    // - EXTENSION_RENDERER_MODE_ON + decoder fallback so bundled FFmpeg decodes
    //   AC-3, E-AC-3, DTS, FLAC, ALAC, PCM and MP2/MP3/AAC when hardware lacks them.
    // - Mixed-MIME / sample-rate / channel-count audio adaptiveness for FAST ad pods.
    // - Explicit media AudioAttributes + audio focus.
    val player = remember {
        val renderersFactory = DefaultRenderersFactory(context)
            .setEnableDecoderFallback(true)
            .setExtensionRendererMode(DefaultRenderersFactory.EXTENSION_RENDERER_MODE_ON)
        val trackSelector = DefaultTrackSelector(context).apply {
            setParameters(
                buildUponParameters()
                    .setExceedAudioConstraintsIfNecessary(true)
                    .setExceedRendererCapabilitiesIfNecessary(true)
                    .setAllowAudioMixedMimeTypeAdaptiveness(true)
                    .setAllowAudioMixedSampleRateAdaptiveness(true)
                    .setAllowAudioMixedChannelCountAdaptiveness(true)
            )
        }
        val audioAttributes = AudioAttributes.Builder()
            .setUsage(C.USAGE_MEDIA)
            .setContentType(C.AUDIO_CONTENT_TYPE_MOVIE)
            .build()
        val loadControl = DefaultLoadControl.Builder()
            // Media3 defaults can retain roughly 50 seconds. Live events need
            // enough protection for normal jitter, not an unnecessary delay.
            .setBufferDurationsMs(
                /* minBufferMs = */ 3_000,
                /* maxBufferMs = */ 12_000,
                /* bufferForPlaybackMs = */ 1_000,
                /* bufferForPlaybackAfterRebufferMs = */ 2_000,
            )
            .build()
        ExoPlayer.Builder(context)
            .setRenderersFactory(renderersFactory)
            .setTrackSelector(trackSelector)
            .setLoadControl(loadControl)
            .setAudioAttributes(audioAttributes, /* handleAudioFocus = */ true)
            .build()
            .apply {
                playWhenReady = true
                volume = 1f
            }
    }

    // One place that starts a feed, whether it is the first attempt, a backup
    // server or an in-place retry. Keeps the audio re-arm identical on all three.
    //
    // `remember` matters: the listener and the buffering watchdog both capture
    // this lambda, and a fresh instance on every recomposition would either keep
    // running against the values it closed over or force those effects to be
    // rebuilt mid-playback. Keyed to the player, which is the only thing it
    // really depends on; the feed arrives as an argument.
    val startFeed: (Channel) -> Unit = remember(player) {
        { source ->
            buffering = true
            audioNotice = null
            boundAudioTracks = emptyList()
            // 1.1.17: building a media source is the one step in the player that
            // can fail for a reason the viewer cannot act on - an empty URL, a
            // scheme Media3 cannot open, a decoder extension that did not load
            // on this box. None of those may take the process down: the panel
            // shows its error card and the backup walk stays in charge, which
            // is what a dead feed already did.
            try {
                player.trackSelectionParameters = player.trackSelectionParameters
                    .buildUpon()
                    .clearOverridesOfType(C.TRACK_TYPE_AUDIO)
                    .setTrackTypeDisabled(C.TRACK_TYPE_AUDIO, false)
                    .build()
                val mediaSource = mediaSourceFor(context, source)
                if (mediaSource == null) {
                    buffering = false
                    switchNotice = null
                    errorMessage = "This feed has no usable stream URL. Try another server or channel."
                } else {
                    player.setMediaSource(mediaSource)
                    player.prepare()
                }
            } catch (error: Exception) {
                Log.w(TAG, "The feed's media source could not be built", error)
                buffering = false
                switchNotice = null
                errorMessage = "This feed could not be opened (${error.javaClass.simpleName}). " +
                    "Try another server or channel."
            } catch (outOfMemory: OutOfMemoryError) {
                Log.e(TAG, "Opening this feed needed more memory than this device allows", outOfMemory)
                buffering = false
                switchNotice = null
                errorMessage = "This device ran out of memory opening this feed. Try another channel."
            }
        }
    }

    LaunchedEffect(player, current) { startFeed(current) }

    // Poll the playback clock only for VOD: its transport bar needs position
    // and resume persistence. A live channel has no position to show, and the
    // old 2 Hz loop woke the UI thread and recomposed the panel's details
    // twice a second for the whole of every live programme.
    LaunchedEffect(player, channel.id, isVodItem, resumed) {
        if (!isVodItem) return@LaunchedEffect
        // 1.1.49: no off-screen VOD clock while the app is backgrounded.
        if (!resumed) return@LaunchedEffect
        var ticks = 0
        while (true) {
            positionMs = player.currentPosition.coerceAtLeast(0L)
            val dur = player.duration
            durationMs = if (dur != C.TIME_UNSET && dur > 0L) dur else 0L
            ticks += 1
            if (durationMs > 0L && ticks % 10 == 0) {
                saveVodPositionMs(context, channel.id, positionMs, durationMs)
            }
            kotlinx.coroutines.delay(500L)
        }
    }

    // The listener, the watchdog and the buffer-fault path all read
    // serverIndex and playlist at call time, so these stay keyed to the
    // callback instead of being rebuilt on every hop.
    val reportFailed = rememberUpdatedState(onFeedFailed)
    val reportDead = rememberUpdatedState(onChannelDead)

    // Buffering watchdog: a feed that never leaves buffering (stuck manifest,
    // geo-block timeout, dead HLS variant) must not leave the spinner up
    // forever. 1.1.12 separates the two cases it used to conflate:
    //
    //  - A feed that has ALREADY rendered a frame and then stalls gets one
    //    cheap in-place retry, because a short buffer underrun is normal on a
    //    live edge. Only a repeated stall walks to the next server.
    //  - A feed that has never rendered a frame gets the same bounded in-place
    //    retry, then the backup walk. On a single-feed channel it now says so
    //    instead of silently doing nothing, which was the old
    //    `playlist.size > 1` branch: one feed that stalled simply left the
    //    spinner running.
    val retriesForCurrentFeed = feedRetries[serverIndex] ?: 0
    LaunchedEffect(buffering, serverIndex, playlist.size, errorMessage, retriesForCurrentFeed) {
        if (!buffering || errorMessage != null) return@LaunchedEffect
        kotlinx.coroutines.delay(if (isVodItem) 25_000L else 12_000L)
        if (!buffering || errorMessage != null) return@LaunchedEffect
        val retriesForFeed = feedRetries[serverIndex] ?: 0
        if (retriesForFeed < 1) {
            feedRetries[serverIndex] = retriesForFeed + 1
            switchNotice = "This feed is taking too long — reconnecting…"
            startFeed(feedAt(serverIndex))
            return@LaunchedEffect
        }
        val next = autoNextServerIndex(serverIndex, playlist.size)
        if (next != null) {
            backupsUsed += 1
            serverIndex = next
            switchNotice = serverSwitchNotice(ServerSwitchReason.Stalled, next, playlist.size)
        } else {
            // The walk is over (or there never was anywhere to walk).
            buffering = false
            switchNotice = null
            errorMessage = exhaustedServerMessage(playlist.size)
            reportDead.value(channel)
        }
    }

    // Leaving the app pauses; coming back resumes only if the viewer had not
    // paused it themselves.
    val lifecycleOwner = LocalLifecycleOwner.current
    // Channel identity belongs to this observer: PlayerScreen reuses one
    // ExoPlayer when the viewer switches feeds/channels, so an unkeyed effect
    // would keep saving lifecycle changes under the first channel's id.
    DisposableEffect(player, lifecycleOwner, channel.id, channel.url, isVodItem) {
        var resumeOnStart = false
        val observer = LifecycleEventObserver { _, event ->
            when (event) {
                Lifecycle.Event.ON_STOP -> {
                    if (isVodItem && durationMs > 0L) {
                        saveVodPositionMs(context, channel.id, player.currentPosition, durationMs)
                    }
                    resumeOnStart = player.playWhenReady
                    // A lifecycle event can arrive in the same frame the player
                    // is released (leaving the screen while the app goes to the
                    // background); a released player refuses both calls.
                    runCatching { player.pause() }
                }
                Lifecycle.Event.ON_START -> if (resumeOnStart) runCatching { player.play() }
                else -> Unit
            }
        }
        lifecycleOwner.lifecycle.addObserver(observer)
        onDispose {
            if (isVodItem && durationMs > 0L) {
                saveVodPositionMs(context, channel.id, player.currentPosition, durationMs)
            }
            lifecycleOwner.lifecycle.removeObserver(observer)
        }
    }

    DisposableEffect(player) {
        onDispose { player.release() }
    }

    DisposableEffect(player, channel.url) {
        val listener = object : Player.Listener {
            override fun onPlayerError(error: PlaybackException) {
                buffering = false
                // 1.1.12: a dropped segment or a slow CDN edge is not a dead
                // feed. Retry it in place (bounded) before spending the
                // channel's backup server, which is the difference between a
                // one-second blip and the error card on a single-feed channel.
                val retriesForFeed = feedRetries[serverIndex] ?: 0
                val decision = decideRetry(
                    fault = classifyErrorCode(error.errorCode),
                    alreadyRetried = retriesForFeed,
                    attemptedServerSwitch = backupsUsed > 0,
                )
                if (decision.retryInPlace) {
                    feedRetries[serverIndex] = retriesForFeed + 1
                    switchNotice = decision.notice
                    // Re-prepare the same feed: that rebuilds the sample
                    // pipeline and re-opens the HTTP connection, which is what
                    // recovers a dropped segment or a stale CDN edge.
                    startFeed(feedAt(serverIndex))
                    return
                }
                val failed = feedAt(serverIndex)
                // Remember the dead feed so the next open (or the next
                // channel's server list) does not lead with it.
                reportFailed.value(failed)
                val next = autoNextServerIndex(serverIndex, playlist.size)
                if (next != null) {
                    backupsUsed += 1
                    serverIndex = next
                    switchNotice = serverSwitchNotice(ServerSwitchReason.Failed, next, playlist.size)
                } else {
                    switchNotice = null
                    errorMessage = error.message ?: "This stream could not be played."
                    // Every feed failed: hide the channel until the next
                    // refresh instead of offering it again.
                    reportDead.value(channel)
                }
            }

            override fun onPlaybackStateChanged(playbackState: Int) {
                buffering = playbackState == Player.STATE_BUFFERING
                playerReady = playbackState == Player.STATE_READY
                if (playbackState == Player.STATE_READY) {
                    errorMessage = null
                    switchNotice = null
                    if (isVodItem && !vodResumeApplied) {
                        vodResumeApplied = true
                        val saved = loadSavedVodPositionMs(context, channel.id)
                        val dur = player.duration
                        if (saved >= 5_000L && dur != C.TIME_UNSET && saved < dur - 12_000L) {
                            player.seekTo(saved)
                        }
                    }
                } else if (playbackState == Player.STATE_ENDED && isVodItem) {
                    val dur = player.duration
                    if (dur != C.TIME_UNSET && dur > 0L) {
                        saveVodPositionMs(context, channel.id, dur, dur)
                    }
                }
            }

            override fun onIsPlayingChanged(playingNow: Boolean) {
                isPlaying = playingNow
            }

            override fun onTracksChanged(tracks: Tracks) {
                // 1.1.17: a track layout comes straight from the stream and a
                // player callback must never be the place the app dies. A
                // layout this build cannot read costs the audio menu, not the
                // process.
                try {
                    val audioGroups = tracks.groups.filter { it.type == C.TRACK_TYPE_AUDIO }
                    if (audioGroups.isEmpty()) {
                        boundAudioTracks = emptyList()
                        return
                    }
                    val collected = mutableListOf<BoundAudioTrack>()
                    var ordinal = 1
                    for (group in audioGroups) {
                        for (tIdx in 0 until group.length) {
                            val format = group.getTrackFormat(tIdx)
                            val lang = format.language?.uppercase(Locale.ROOT).orEmpty()
                            val rawLabel = format.label?.trim().orEmpty()
                            val display = when {
                                rawLabel.isNotBlank() && lang.isNotBlank() &&
                                    !rawLabel.uppercase(Locale.ROOT).contains(lang) -> "$rawLabel · $lang"
                                rawLabel.isNotBlank() -> rawLabel
                                lang.isNotBlank() -> lang
                                else -> "Track $ordinal"
                            }
                            ordinal += 1
                            collected += BoundAudioTrack(
                                trackGroup = group.mediaTrackGroup,
                                trackIndex = tIdx,
                                candidate = AudioTrackCandidate(
                                    label = display,
                                    language = lang,
                                    supported = group.isTrackSupported(tIdx),
                                    selected = group.isTrackSelected(tIdx),
                                    isSecondary = isSecondaryAudioLabel(format.label, format.roleFlags),
                                ),
                            )
                        }
                    }
                    val supportedOnly = collected.filter { it.candidate.supported }
                    boundAudioTracks = supportedOnly

                    if (supportedOnly.isNotEmpty()) {
                        audioNotice = null
                        val anySelectedSupported = supportedOnly.any { it.candidate.selected }
                        if (!anySelectedSupported) {
                            val bestIdx = selectPreferredAudioTrackIndex(collected.map { it.candidate })
                            if (bestIdx >= 0) {
                                val chosen = collected[bestIdx]
                                player.trackSelectionParameters = player.trackSelectionParameters
                                    .buildUpon()
                                    .clearOverridesOfType(C.TRACK_TYPE_AUDIO)
                                    .setTrackTypeDisabled(C.TRACK_TYPE_AUDIO, false)
                                    .addOverride(TrackSelectionOverride(chosen.trackGroup, listOf(chosen.trackIndex)))
                                    .build()
                            }
                        }
                    } else if (!isVodItem && hasBackupServer(serverIndex, playlist.size) && !audioFallbackUsed) {
                        audioFallbackUsed = true
                        val next = nextServerIndex(serverIndex, playlist.size, 1)
                        serverIndex = next
                        switchNotice = "Unsupported audio codec on previous feed — trying Server ${next + 1} of ${playlist.size}…"
                    } else {
                        audioNotice = "Audio codec on this feed is not supported on this device"
                    }
                } catch (error: Exception) {
                    Log.w(TAG, "The stream's audio track layout could not be read", error)
                }
            }
        }
        player.addListener(listener)
        onDispose { player.removeListener(listener) }
    }

    // 1.1.49 XP for watching: tick once per second only while a live channel is
    // really playing (STATE_READY && isPlaying) and the app is RESUMED. VOD
    // resume screens and the loading screen never tick. A pause ends the loop;
    // the policy keeps the remainder seconds across it.
    val currentOnWatchSecond by rememberUpdatedState(onWatchSecond)
    LaunchedEffect(isPlaying, playerReady, isVodItem, resumed, channel.url) {
        if (!isPlaying || !playerReady || isVodItem || !resumed) return@LaunchedEffect
        while (true) {
            kotlinx.coroutines.delay(1_000L)
            val gained = currentOnWatchSecond()
            if (gained > 0) {
                xpToast = "＋$gained XP"
                xpToastVisible = true
                xpToastSeq += 1
            }
        }
    }
    // The toast holds for about two seconds and fades out.
    LaunchedEffect(xpToastSeq) {
        if (xpToast == null) return@LaunchedEffect
        xpToastVisible = true
        kotlinx.coroutines.delay(1_600L)
        xpToastVisible = false
        kotlinx.coroutines.delay(400L)
        xpToast = null
    }

    val togglePlayPause: () -> Unit = {
        if (player.isPlaying) player.pause() else player.play()
        isPlaying = player.isPlaying
    }
    val toggleMute: () -> Unit = {
        val nextMuted = !isMuted
        isMuted = nextMuted
        player.volume = if (nextMuted) 0f else 1f
    }
    val skipByMs: (Long) -> Unit = { delta ->
        val dur = player.duration
        val maxPos = if (dur != C.TIME_UNSET && dur > 0L) dur else Long.MAX_VALUE
        val target = (player.currentPosition + delta).coerceIn(0L, maxPos)
        player.seekTo(target)
        positionMs = target
    }
    val cycleAudioTrack: () -> Unit = {
        if (boundAudioTracks.size > 1) {
            val currentIdx = boundAudioTracks.indexOfFirst { it.candidate.selected }.coerceAtLeast(0)
            val next = boundAudioTracks[(currentIdx + 1) % boundAudioTracks.size]
            player.trackSelectionParameters = player.trackSelectionParameters
                .buildUpon()
                .clearOverridesOfType(C.TRACK_TYPE_AUDIO)
                .setTrackTypeDisabled(C.TRACK_TYPE_AUDIO, false)
                .addOverride(TrackSelectionOverride(next.trackGroup, listOf(next.trackIndex)))
                .build()
            audioNotice = "Audio · ${next.candidate.label}"
        }
    }

    // Manual server switching wraps (a person pressing the button expects to
    // cycle); the automatic walk does not.
    val hopServer: (Int) -> Unit = { delta ->
        errorMessage = null
        buffering = true
        val next = nextServerIndex(serverIndex, playlist.size, delta)
        serverIndex = next
        switchNotice = serverSwitchNotice(ServerSwitchReason.Manual, next, playlist.size)
    }

    // Back rides the same ladder as the layout, exactly as the card's line on
    // the big screen and the hint under the docked layout say: on the big
    // screen it tucks the channel into the docked side player, and in the dock
    // it closes the panel and hands the browser back. 1.1.2 opens channels
    // docked, so the closing press is the same one the viewer makes first -
    // without a handler for it, Back left the app. Half-typed channel numbers
    // are cancelled first, so Back never closes a player the viewer was only
    // trying to type into.
    fun handleBack() {
        if (numberEntry.isNotBlank()) {
            numberEntry = ""
            tuneMessage = null
        } else if (expanded) onMinimize() else onClose()
    }

    // Two ways in, one ladder. The dispatcher below is the system's path: a
    // gesture, or a Back that arrives while none of the player's controls has
    // focus. The key path in the player's own preview handler is the one a
    // viewer actually uses, because on Android TV a focused control takes the
    // Back key first and Compose spends that press clearing its focus: with a
    // button focused, the first press only dropped the focus and the picture
    // stayed full screen, and the second press tucked it. The emulator gate
    // caught exactly that after the ⓘ Info OK.
    BackHandler(enabled = true) { handleBack() }

    val activeAudioLabel = boundAudioTracks.firstOrNull { it.candidate.selected }?.candidate?.label
        ?: boundAudioTracks.firstOrNull()?.candidate?.label

    // The remote's keys are delivered to the focused subtree, so a full-screen
    // player has to own the focus: a channel card in the browser behind it
    // would otherwise keep it and CH+ / the number pad would go nowhere.
    // Taken when the player grows to full screen and when it changes channel;
    // DPAD then moves to the buttons as usual.
    val playerFocus = remember { FocusRequester() }
    LaunchedEffect(expanded, channel.url) {
        if (expanded) playerFocus.requestFocusSafely()
    }

    Surface(
        modifier = Modifier
            .fillMaxSize()
            .focusRequester(playerFocus)
            // Only the full-screen picture is itself a focus target. In the dock
            // that root has no focus ring and no OK action, so a D-pad landing
            // on it is a dead stop; the picture and the panel's buttons below
            // are the dock's focusable controls, and leaving the root out of
            // the focus tree also leaves the browser's focus alone on opening.
            .then(if (expanded) Modifier.focusable() else Modifier)
            // Any key press recalls the overlay, and the key still reaches the
            // control it was meant for (false = not consumed) - except Back,
            // the channel keys and the number pad, which are the player's own
            // and are consumed so they cannot also click a focused button.
            .onPreviewKeyEvent { event ->
                val native = event.nativeKeyEvent
                // Back is taken here, before the focus system can spend the
                // press on clearing the focused control's focus (which left a
                // remote's first Back doing nothing at all). Consuming both
                // halves also keeps the dispatcher's BackHandler from running
                // the same ladder a second time.
                if (native.keyCode == NativeKey.KEYCODE_BACK) {
                    if (event.type == KeyEventType.KeyUp) handleBack()
                    return@onPreviewKeyEvent true
                }
                if (!expanded) return@onPreviewKeyEvent false
                val down = native.action == NativeKey.ACTION_DOWN
                if (event.type == KeyEventType.KeyDown) recallInfo()
                if (down) {
                    when (native.keyCode) {
                        NativeKey.KEYCODE_CHANNEL_UP -> if (surf(1)) return@onPreviewKeyEvent true
                        NativeKey.KEYCODE_CHANNEL_DOWN -> if (surf(-1)) return@onPreviewKeyEvent true
                    }
                }
                val character = channelNumberCharacterForKey(native.keyCode)
                if (character != null) {
                    if (down && native.repeatCount == 0) {
                        when {
                            character in '0'..'9' &&
                                numberEntry.count { it in '0'..'9' } < CHANNEL_NUMBER_MAX_DIGITS ->
                                numberEntry += character
                            character == '.' && numberEntry.isNotBlank() && '.' !in numberEntry ->
                                numberEntry += character
                        }
                        tuneMessage = null
                    }
                    return@onPreviewKeyEvent true
                }
                if (down && numberEntry.isNotBlank()) {
                    val tuneKey = native.keyCode == NativeKey.KEYCODE_DPAD_CENTER ||
                        native.keyCode == NativeKey.KEYCODE_ENTER ||
                        native.keyCode == NativeKey.KEYCODE_NUMPAD_ENTER
                    if (tuneKey) {
                        tuneToChannelNumber(numberEntry)
                        return@onPreviewKeyEvent true
                    }
                    val navigationKey = native.keyCode == NativeKey.KEYCODE_DPAD_UP ||
                        native.keyCode == NativeKey.KEYCODE_DPAD_DOWN ||
                        native.keyCode == NativeKey.KEYCODE_DPAD_LEFT ||
                        native.keyCode == NativeKey.KEYCODE_DPAD_RIGHT
                    if (navigationKey) numberEntry = ""
                }
                false
            },
        shape = if (expanded) RectangleShape else RoundedCornerShape(16.dp),
        // The video stage stays black in every theme; only the docked panel
        // takes the themed surface.
        color = if (expanded) Color.Black else palette.sidePanelBackground,
        border = if (expanded) null else BorderStroke(1.dp, palette.panelStroke),
    ) {
        // One Column for both layouts, with the same video call site, so the
        // PlayerView is never torn down and re-attached to the player during a
        // side-player flip (the 1.0.8 black-screen shape).
        Column(modifier = Modifier.fillMaxSize()) {
            val videoModifier = if (expanded) {
                Modifier
                    .fillMaxWidth()
                    .weight(1f)
            } else {
                Modifier
                    .fillMaxWidth()
                    .padding(10.dp)
                    .aspectRatio(16f / 9f)
            }

            Box(modifier = videoModifier) {
                AndroidView(
                    modifier = Modifier.fillMaxSize(),
                    factory = { ctx ->
                        PlayerView(ctx).also { view ->
                            view.player = player
                            // One controller owns the picture. Media3's built-in
                            // controller drew its own play/pause (and a second
                            // scrubber on a VOD) on top of the Compose row, and
                            // a remote's OK press could land on either. The
                            // Compose chrome below is the only control layer;
                            // the view takes no focus, so DPAD reaches it and
                            // Back still reaches the BackHandler.
                            view.useController = false
                            view.isFocusable = false
                            view.setBackgroundColor(android.graphics.Color.BLACK)
                        }
                    },
                    update = { view ->
                        if (view.player !== player) view.player = player
                    },
                )

                if (expanded) {
                    BigScreenChrome(
                        channel = channel,
                        programmes = programmes,
                        now = now,
                        playlistSize = playlist.size,
                        serverIndex = serverIndex,
                        backupsUsed = backupsUsed,
                        buffering = buffering,
                        errorMessage = errorMessage,
                        switchNotice = switchNotice,
                        audioNotice = audioNotice,
                        infoVisible = infoVisible,
                        onRecallInfo = { recallInfo() },
                        isPlaying = isPlaying,
                        isVodItem = isVodItem,
                        isMuted = isMuted,
                        audioTrackCount = boundAudioTracks.size,
                        activeAudioLabel = activeAudioLabel,
                        onTogglePlayPause = togglePlayPause,
                        onSkipByMs = skipByMs,
                        onToggleMute = toggleMute,
                        onCycleAudioTrack = cycleAudioTrack,
                        onRetryAll = {
                            errorMessage = null
                            buffering = true
                            serverIndex = nextServerIndex(serverIndex, playlist.size, 1)
                        },
                        onClose = onClose,
                    )
                    // 1.1.49: the small "＋1 XP" toast, fading out after two
                    // seconds, lives in the player's own overlay.
                    XpToast(
                        text = xpToast,
                        visible = xpToastVisible,
                        modifier = Modifier
                            .align(Alignment.BottomStart)
                            .padding(start = 28.dp, bottom = 28.dp),
                    )
                    // The tuner's own overlay, shared with the browser, sits
                    // over the picture while digits are being entered and
                    // while the one-line result is shown.
                    if (numberEntry.isNotBlank() || tuneMessage != null) {
                        ChannelNumberOverlay(
                            number = numberEntry,
                            message = tuneMessage,
                            modifier = Modifier
                                .align(Alignment.BottomEnd)
                                .padding(end = 28.dp, bottom = 28.dp),
                        )
                    }
                } else {
                    SidePlayerPicture(
                        buffering = buffering,
                        errorMessage = errorMessage,
                        onExpand = onExpand,
                    )
                    // The docked side player earns XP too, so it shows the same
                    // fading toast over its picture.
                    XpToast(
                        text = xpToast,
                        visible = xpToastVisible,
                        modifier = Modifier
                            .align(Alignment.BottomStart)
                            .padding(start = 10.dp, bottom = 10.dp),
                    )
                }
            }

            if (!expanded) {
                SidePanelDetails(
                    modifier = Modifier.weight(1f),
                    channel = channel,
                    programmes = programmes,
                    now = now,
                    serverIndex = serverIndex,
                    playlistSize = playlist.size,
                    backupsUsed = backupsUsed,
                    switchNotice = switchNotice,
                    audioNotice = audioNotice,
                    errorMessage = errorMessage,
                    isVodItem = isVodItem,
                    isPlaying = isPlaying,
                    isMuted = isMuted,
                    positionMs = positionMs,
                    durationMs = durationMs,
                    audioTrackCount = boundAudioTracks.size,
                    activeAudioLabel = activeAudioLabel,
                    isFavorite = isFavorite,
                    onToggleFavorite = onToggleFavorite,
                    onTogglePlayPause = togglePlayPause,
                    onToggleMute = toggleMute,
                    onSkipByMs = skipByMs,
                    onCycleAudioTrack = cycleAudioTrack,
                    onHopServer = hopServer,
                    onExpand = onExpand,
                    onClose = onClose,
                )
            }
        }
    }
}

/** The small "＋1 XP" toast, shared by the full-screen and docked players. */
@Composable
private fun XpToast(text: String?, visible: Boolean, modifier: Modifier = Modifier) {
    val palette = LocalTvPalette.current
    val toastText = text ?: return
    val toastAlpha by animateFloatAsState(
        targetValue = if (visible) 1f else 0f,
        animationSpec = tween(durationMillis = 350),
        label = "xpToastAlpha",
    )
    Text(
        text = toastText,
        style = MaterialTheme.typography.labelMedium,
        color = palette.onAccent,
        fontWeight = FontWeight.Bold,
        modifier = modifier
            .graphicsLayer { alpha = toastAlpha }
            .background(palette.overlayCard, RoundedCornerShape(8.dp))
            .padding(horizontal = 10.dp, vertical = 4.dp),
    )
}

/**
 * Sends a report for the feed that would not play to the PremiumTV report
 * service. The service files the GitHub issue with the repository's token, so
 * the viewer stays in the player: no browser, no sign-in, no Submit button.
 */
@Composable
private fun ReportProblemButton(
    channel: Channel,
    serverIndex: Int,
    playlistSize: Int,
    errorMessage: String?,
) {
    val context = LocalContext.current
    FocusButton("Report problem") {
        val name = channel.name
        val group = channel.group
        val stream = channel.url
        val message = errorMessage.orEmpty()
        // The POST is blocking, so it runs off the UI thread; the result comes
        // back as one short toast.
        Thread {
            val result = ChannelReport.submit(
                channelName = name,
                group = group,
                streamUrl = stream,
                serverIndex = serverIndex,
                serverCount = playlistSize,
                error = message,
                appVersion = "PremiumTV Android ${BuildConfig.VERSION_NAME}",
                platform = "Android ${android.os.Build.VERSION.RELEASE}",
            )
            Handler(Looper.getMainLooper()).post {
                Toast.makeText(context, result.message, Toast.LENGTH_LONG).show()
            }
        }.start()
    }
}

/** The picture itself: click it (or press OK on it) to go full screen. */
@Composable
private fun SidePlayerPicture(
    buffering: Boolean,
    errorMessage: String?,
    onExpand: () -> Unit,
) {
    val palette = LocalTvPalette.current
    var focused by remember { mutableStateOf(false) }
    Box(
        modifier = Modifier
            .fillMaxSize()
            .onFocusChanged { focused = it.isFocused }
            .focusOutline(focused, RoundedCornerShape(12.dp), restColor = palette.restStroke)
            .tvClickable(onExpand),
        contentAlignment = Alignment.Center,
    ) {
        if (errorMessage != null) {
            Column(
                horizontalAlignment = Alignment.CenterHorizontally,
                modifier = Modifier.padding(horizontal = 8.dp),
            ) {
                Text(
                    text = "No signal",
                    style = MaterialTheme.typography.labelMedium,
                    color = palette.onAccent,
                    fontWeight = FontWeight.Bold,
                )
                Text(
                    text = "All feeds tried",
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.mutedText,
                    textAlign = TextAlign.Center,
                )
            }
        } else if (buffering) {
            Text(
                text = "Loading…",
                style = MaterialTheme.typography.labelSmall,
                color = palette.onAccent,
            )
        }
        // The affordance is always visible: a small ⤢ badge in the corner.
        Text(
            text = "⤢",
            style = MaterialTheme.typography.titleMedium,
            color = palette.gold,
            modifier = Modifier
                .align(Alignment.TopEnd)
                .padding(6.dp),
        )
    }
}

/**
 * Everything under the picture in the side panel: the channel, what is on now,
 * which server is carrying it, the primary action buttons, and the built-in
 * transport + audio controls.
 */
@Composable
private fun SidePanelDetails(
    modifier: Modifier = Modifier,
    channel: Channel,
    programmes: List<Programme>,
    now: Long,
    serverIndex: Int,
    playlistSize: Int,
    backupsUsed: Int,
    switchNotice: String?,
    audioNotice: String?,
    errorMessage: String?,
    isVodItem: Boolean,
    isPlaying: Boolean,
    isMuted: Boolean,
    positionMs: Long,
    durationMs: Long,
    audioTrackCount: Int,
    activeAudioLabel: String?,
    isFavorite: Boolean,
    onToggleFavorite: () -> Unit,
    onTogglePlayPause: () -> Unit,
    onToggleMute: () -> Unit,
    onSkipByMs: (Long) -> Unit,
    onCycleAudioTrack: () -> Unit,
    onHopServer: (Int) -> Unit,
    onExpand: () -> Unit,
    onClose: () -> Unit,
) {
    val palette = LocalTvPalette.current
    val currentProgramme = nowPlaying(programmes, now)
    // The details get whatever height the picture leaves. A 1280x720 TV leaves
    // little of it, so the column scrolls instead of pushing the two buttons
    // off the panel - the buttons must always be reachable by a remote.
    Column(
        modifier = modifier
            .fillMaxWidth()
            .verticalScroll(rememberScrollState())
            .padding(start = 14.dp, end = 14.dp, top = 2.dp, bottom = 12.dp),
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(
                text = if (isVodItem) "ON DEMAND" else "WATCHING NOW",
                style = MaterialTheme.typography.labelSmall,
                color = palette.gold,
                fontWeight = FontWeight.Bold,
                letterSpacing = 1.2.sp,
                modifier = Modifier.weight(1f),
            )
            if (playlistSize > 1) {
                Text(
                    text = "AUTO BACKUP",
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.onGold,
                    fontWeight = FontWeight.Bold,
                    modifier = Modifier
                        .background(palette.focusRing, RoundedCornerShape(999.dp))
                        .padding(horizontal = 8.dp, vertical = 2.dp),
                )
            }
        }
        Spacer(modifier = Modifier.height(6.dp))
        Text(
            text = channel.name,
            style = MaterialTheme.typography.titleSmall,
            color = palette.onSurface,
            fontWeight = FontWeight.Bold,
            maxLines = 2,
            overflow = TextOverflow.Ellipsis,
        )
        if (currentProgramme != null) {
            Spacer(modifier = Modifier.height(2.dp))
            Text(
                text = "Now · ${currentProgramme.title}",
                style = MaterialTheme.typography.bodySmall,
                color = palette.gold,
                maxLines = 2,
                overflow = TextOverflow.Ellipsis,
            )
        }
        Spacer(modifier = Modifier.height(4.dp))
        Text(
            text = serverStatusLine(serverIndex, playlistSize, playlistSize > 1),
            style = MaterialTheme.typography.labelSmall,
            color = palette.mutedText,
        )
        if (backupsUsed > 0 && playlistSize > 1) {
            Text(
                text = "Switched feeds automatically $backupsUsed×",
                style = MaterialTheme.typography.labelSmall,
                color = palette.focusRing,
            )
        }

        val notice = when {
            errorMessage != null -> exhaustedServerMessage(playlistSize)
            switchNotice != null -> switchNotice
            audioNotice != null -> audioNotice
            else -> null
        }
        if (notice != null) {
            Spacer(modifier = Modifier.height(6.dp))
            Text(
                text = notice,
                style = MaterialTheme.typography.labelSmall,
                color = if (errorMessage != null) palette.errorText else palette.focusRing,
                maxLines = 3,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier
                    .fillMaxWidth()
                    .background(palette.insetBackground, RoundedCornerShape(8.dp))
                    .padding(horizontal = 8.dp, vertical = 6.dp),
            )
            if (errorMessage != null) {
                Spacer(modifier = Modifier.height(8.dp))
                ReportProblemButton(channel, serverIndex, playlistSize, errorMessage)
            }
        }

        Spacer(modifier = Modifier.height(10.dp))
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            // Keeping this label exact matters: the emulator smoke gate taps
            // "⤢ Big screen" to prove the flip does not restart the stream.
            FocusButton("⤢ Big screen", Modifier.weight(1f)) { onExpand() }
            FocusButton("✕ Close", Modifier.weight(1f)) { onClose() }
        }
        Spacer(modifier = Modifier.height(8.dp))
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            if (playlistSize > 1) {
                FocusButton("◀ Server", Modifier.weight(1f)) { onHopServer(-1) }
                FocusButton("Server ▶", Modifier.weight(1f)) { onHopServer(1) }
            }
            FocusButton(if (isFavorite) "★" else "☆", Modifier.weight(0.6f)) { onToggleFavorite() }
        }

        Spacer(modifier = Modifier.height(10.dp))
        SideTransportBar(
            isVodItem = isVodItem,
            isPlaying = isPlaying,
            isMuted = isMuted,
            positionMs = positionMs,
            durationMs = durationMs,
            audioTrackCount = audioTrackCount,
            activeAudioLabel = activeAudioLabel,
            onTogglePlayPause = onTogglePlayPause,
            onToggleMute = onToggleMute,
            onSkipByMs = onSkipByMs,
            onCycleAudioTrack = onCycleAudioTrack,
        )

        Spacer(modifier = Modifier.height(6.dp))
        Text(
            text = "OK on the picture for full screen · Back closes this panel",
            style = MaterialTheme.typography.labelSmall,
            color = palette.mutedText,
            maxLines = 2,
        )
    }
}

/** Compact transport & audio bar inside the docked side player. */
@Composable
private fun SideTransportBar(
    isVodItem: Boolean,
    isPlaying: Boolean,
    isMuted: Boolean,
    positionMs: Long,
    durationMs: Long,
    audioTrackCount: Int,
    activeAudioLabel: String?,
    onTogglePlayPause: () -> Unit,
    onToggleMute: () -> Unit,
    onSkipByMs: (Long) -> Unit,
    onCycleAudioTrack: () -> Unit,
) {
    val palette = LocalTvPalette.current
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .background(palette.panelBackground, RoundedCornerShape(10.dp))
            .padding(horizontal = 10.dp, vertical = 8.dp),
        verticalArrangement = Arrangement.spacedBy(6.dp),
    ) {
        if (isVodItem && durationMs > 0L) {
            val ratio = (positionMs.toFloat() / durationMs.toFloat()).coerceIn(0f, 1f)
            LinearProgressIndicator(
                progress = { ratio },
                modifier = Modifier.fillMaxWidth().height(4.dp),
                color = palette.gold,
                trackColor = palette.track,
            )
            Text(
                text = "${formatPlaybackClock(positionMs)} / ${formatPlaybackClock(durationMs)}",
                style = MaterialTheme.typography.labelSmall,
                color = palette.mutedText,
            )
        } else {
            Text(
                text = "● LIVE STREAM",
                style = MaterialTheme.typography.labelSmall,
                color = palette.liveText,
                fontWeight = FontWeight.Bold,
            )
        }
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .horizontalScroll(rememberScrollState()),
            horizontalArrangement = Arrangement.spacedBy(6.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            FocusButton(if (isPlaying) "❚❚ Pause" else "▶ Play") { onTogglePlayPause() }
            if (isVodItem && durationMs > 0L) {
                FocusButton("↺ 10s") { onSkipByMs(-10_000L) }
                FocusButton("10s ↻") { onSkipByMs(10_000L) }
            }
            FocusButton(if (isMuted) "🔇 Unmute" else "🔊 Mute") { onToggleMute() }
            if (audioTrackCount > 1) {
                val label = activeAudioLabel?.take(12) ?: "Audio"
                FocusButton("🔊 $label ($audioTrackCount)") { onCycleAudioTrack() }
            }
        }
    }
}

/** The full-screen player's overlays: title, status, error card and buttons. */
@Composable
private fun BoxScope.BigScreenChrome(
    channel: Channel,
    programmes: List<Programme>,
    now: Long,
    playlistSize: Int,
    serverIndex: Int,
    backupsUsed: Int,
    buffering: Boolean,
    errorMessage: String?,
    switchNotice: String?,
    audioNotice: String?,
    infoVisible: Boolean,
    onRecallInfo: () -> Unit,
    isPlaying: Boolean,
    isVodItem: Boolean,
    isMuted: Boolean,
    audioTrackCount: Int,
    activeAudioLabel: String?,
    onTogglePlayPause: () -> Unit,
    onSkipByMs: (Long) -> Unit,
    onToggleMute: () -> Unit,
    onCycleAudioTrack: () -> Unit,
    onRetryAll: () -> Unit,
    onClose: () -> Unit,
) {
    val palette = LocalTvPalette.current
    // 1.1.29: the card is on demand. The ⓘ Info button and any remote key put
    // it back; it removes itself ten seconds after the last such ask (1.1.31
    // restarts that clock on every recall), so the picture keeps the screen it
    // was bought for.
    if (infoVisible) {
        ChannelInfoCard(
            modifier = Modifier.align(Alignment.TopStart),
            channel = channel,
            currentProgramme = nowPlaying(programmes, now),
            upcoming = nextUp(programmes, now),
            playlistSize = playlistSize,
            serverIndex = serverIndex,
            backupsUsed = backupsUsed,
            audioNotice = audioNotice,
        )
    }

    if (errorMessage != null) {
        Box(
            modifier = Modifier
                .align(Alignment.Center)
                .widthIn(max = 640.dp)
                .background(palette.overlayCard, RoundedCornerShape(16.dp))
                .padding(28.dp),
        ) {
            Column(horizontalAlignment = Alignment.CenterHorizontally) {
                Text(
                    text = "This stream is not playing",
                    style = MaterialTheme.typography.titleMedium,
                    color = palette.onSurface,
                    fontWeight = FontWeight.Bold,
                    textAlign = TextAlign.Center,
                )
                Spacer(modifier = Modifier.height(10.dp))
                Text(
                    text = exhaustedServerMessage(playlistSize) + " " + errorMessage.orEmpty(),
                    style = MaterialTheme.typography.bodySmall,
                    color = palette.mutedText,
                    textAlign = TextAlign.Center,
                )
                Spacer(modifier = Modifier.height(10.dp))
                Text(
                    text = "This channel is hidden from the browser until the next refresh. " +
                        "Most failures are dead upstream links, and the repository's nightly " +
                        "link check removes them.",
                    style = MaterialTheme.typography.bodySmall,
                    color = palette.mutedText,
                    textAlign = TextAlign.Center,
                )
                Spacer(modifier = Modifier.height(18.dp))
                Row {
                    FocusButton("Back to channels") { onClose() }
                    Spacer(modifier = Modifier.width(16.dp))
                    ReportProblemButton(channel, serverIndex, playlistSize, errorMessage)
                    if (playlistSize > 1) {
                        Spacer(modifier = Modifier.width(16.dp))
                        FocusButton("Try the servers again") { onRetryAll() }
                    }
                }
            }
        }
    } else if (switchNotice != null) {
        Box(
            modifier = Modifier
                .align(Alignment.Center)
                .widthIn(max = 560.dp)
                .background(palette.overlayCard, RoundedCornerShape(14.dp))
                .padding(horizontal = 24.dp, vertical = 16.dp),
        ) {
            Text(
                text = switchNotice.orEmpty(),
                style = MaterialTheme.typography.bodyMedium,
                color = palette.gold,
                textAlign = TextAlign.Center,
            )
        }
    } else if (buffering) {
        Text(
            text = "Loading…",
            style = MaterialTheme.typography.titleMedium,
            color = palette.onAccent,
            modifier = Modifier.align(Alignment.Center),
        )
    }

    // Audio controls pinned top-right so bottom-right server/layout chrome never crowds narrow screens.
    Row(
        modifier = Modifier
            .align(Alignment.TopEnd)
            .padding(end = 32.dp, top = 24.dp),
        horizontalArrangement = Arrangement.spacedBy(10.dp),
    ) {
        // The transport Media3's controller used to provide, in the one control
        // layer that is left. Labels match the docked bar's, so the same words
        // mean the same thing in both layouts.
        FocusButton(if (isPlaying) "❚❚ Pause" else "▶ Play") { onTogglePlayPause() }
        if (isVodItem) {
            FocusButton("↺ 10s") { onSkipByMs(-10_000L) }
            FocusButton("10s ↻") { onSkipByMs(10_000L) }
        }
        // The overlay's one permanent control: reachable by remote in every
        // state, so the channel card is never "gone until you leave".
        FocusButton("ⓘ Info") { onRecallInfo() }
        FocusButton(if (isMuted) "🔇 Unmute" else "🔊 Mute") { onToggleMute() }
        if (audioTrackCount > 1) {
            val label = activeAudioLabel?.take(12) ?: "Audio"
            FocusButton("🔊 $label ($audioTrackCount)") { onCycleAudioTrack() }
        }
    }
}

/**
 * The full-screen player's information card: which channel this is, which
 * server carries it, what is on now, what follows, and any audio warning [1.1.29].
 *
 * It is its own composable so the overlay can be shown and hidden without
 * touching the player, the error card or the controls: hiding it here cannot
 * hide a failure message or a button.
 */
@Composable
private fun ChannelInfoCard(
    modifier: Modifier = Modifier,
    channel: Channel,
    currentProgramme: Programme?,
    upcoming: Programme?,
    playlistSize: Int,
    serverIndex: Int,
    backupsUsed: Int,
    audioNotice: String?,
) {
    val palette = LocalTvPalette.current
    // "CH 12 · Sports" when the playlist publishes a number for the channel,
    // the category alone when it does not. The number is what the remote's
    // quick tune accepts, so showing it closes that loop.
    val tuning = listOfNotNull(
        channel.chno.trim().takeIf { it.isNotBlank() }?.let { "CH $it" },
        channel.group.trim().takeIf { it.isNotBlank() },
    ).joinToString(" · ")
    Column(
        modifier = modifier.padding(start = 32.dp, top = 24.dp, end = 32.dp),
        verticalArrangement = Arrangement.spacedBy(4.dp),
    ) {
        Text(
            text = channel.name,
            style = MaterialTheme.typography.headlineSmall,
            color = palette.onAccent,
            fontWeight = FontWeight.Bold,
            maxLines = 1,
            overflow = TextOverflow.Ellipsis,
        )
        if (tuning.isNotBlank()) {
            Text(
                text = tuning,
                style = MaterialTheme.typography.labelSmall,
                color = palette.mutedText,
            )
        }
        if (playlistSize > 1) {
            Text(
                text = serverStatusLine(serverIndex, playlistSize, true),
                style = MaterialTheme.typography.labelSmall,
                color = palette.gold,
            )
            if (backupsUsed > 0) {
                Text(
                    text = "Automatic backup moved you $backupsUsed× this session",
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.focusRing,
                )
            }
        }
        if (audioNotice != null) {
            Text(
                text = audioNotice,
                style = MaterialTheme.typography.labelSmall,
                color = palette.focusRing,
            )
        }
        if (currentProgramme != null) {
            Text(
                text = "Now · ${currentProgramme.title}",
                style = MaterialTheme.typography.bodyMedium,
                color = palette.gold,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
            )
            if (currentProgramme.desc.isNotBlank()) {
                Text(
                    text = currentProgramme.desc,
                    style = MaterialTheme.typography.bodySmall,
                    color = palette.mutedText,
                    maxLines = 2,
                    overflow = TextOverflow.Ellipsis,
                    modifier = Modifier.fillMaxWidth(0.55f),
                )
            }
        }
        // The macOS player has shown "next" since 1.0.5; the full-screen
        // Android card was the one surface that only said what was on now.
        if (upcoming != null && upcoming.start != currentProgramme?.start) {
            Text(
                text = "Next · ${upcoming.title} · ${formatClock(upcoming.start)}",
                style = MaterialTheme.typography.labelSmall,
                color = palette.mutedText,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
            )
        }
        // Back tucks the channel into the docked side player, and the picture
        // no longer carries a permanent line saying so - that line sat over the
        // stream for the whole session. The instruction lives in this card
        // instead: it is shown when a channel opens, brought back by any remote
        // key or the ⓘ Info button, and gone from the picture after ten seconds.
        Text(
            text = "Back tucks this into the side player · it keeps playing",
            style = MaterialTheme.typography.labelSmall,
            color = palette.mutedText,
        )
    }
}

/**
 * One server's media source, carrying that feed's own referrer / origin /
 * user-agent and permissive MPEG-TS packet flags so non-IDR broadcast streams
 * and LATM/ADTS audio access units lock cleanly.
 */
@OptIn(UnstableApi::class)
private fun mediaSourceFor(context: Context, channel: Channel): MediaSource? {
    // 1.1.17: a blank or schemeless URL used to reach Media3's factory, which
    // answers with an exception from inside the player setup. The caller shows
    // the error card for this instead of the app stopping.
    val target = channel.url.trim()
    if (target.isEmpty() || !target.contains("://")) return null

    val headers = HashMap<String, String>()
    if (channel.referrer.isNotBlank()) headers["Referer"] = channel.referrer
    // Playlists often publish the embed *page* as the origin. The Origin header
    // is a scheme+host+port tuple; sending a path makes the CDN reject a request
    // a browser makes successfully. Shared with the Mac app's originHeader().
    val origin = originHeaderValue(channel.origin)
    if (origin.isNotBlank()) headers["Origin"] = origin

    val isLive = !channel.id.startsWith("vod-")
    var http = DefaultHttpDataSource.Factory()
        .setAllowCrossProtocolRedirects(true)
        .setConnectTimeoutMs(if (isLive) 8_000 else 15_000)
        .setReadTimeoutMs(if (isLive) 12_000 else 30_000)
    if (headers.isNotEmpty()) http = http.setDefaultRequestProperties(headers)
    if (channel.userAgent.isNotBlank()) http = http.setUserAgent(channel.userAgent)

    val extractors = DefaultExtractorsFactory()
        .setTsExtractorFlags(
            DefaultTsPayloadReaderFactory.FLAG_ALLOW_NON_IDR_KEYFRAMES or
                DefaultTsPayloadReaderFactory.FLAG_DETECT_ACCESS_UNITS
        )

    val item = MediaItem.fromUri(target).buildUpon().apply {
        if (isLive) {
            setLiveConfiguration(
                MediaItem.LiveConfiguration.Builder()
                    .setTargetOffsetMs(4_000)
                    .setMinOffsetMs(2_000)
                    .setMaxOffsetMs(12_000)
                    .build()
            )
        }
    }.build()
    return try {
        DefaultMediaSourceFactory(DefaultDataSource.Factory(context, http), extractors)
            .createMediaSource(item)
    } catch (error: Exception) {
        Log.w(TAG, "Media3 refused this feed's media item", error)
        null
    }
}

/**
 * Reduces a published origin to the tuple an HTTP Origin header allows.
 *
 * `https://embed.example/watch/12?x=1` becomes `https://embed.example`; a value
 * that is not an http(s) URL yields an empty string so no header is sent at all.
 * Kept next to the media-source builder because that is its only caller, and
 * deliberately dependency-free so it is unit-testable on a plain JVM.
 */
internal fun originHeaderValue(raw: String): String {
    val value = raw.trim()
    if (value.isEmpty() || !(value.startsWith("http://") || value.startsWith("https://"))) return ""
    return try {
        // java.net.URI, not android.net.Uri: Uri is a stubbed no-op in JVM unit
        // tests, so this would silently return "" for every value there.
        val uri = java.net.URI(value)
        val scheme = uri.scheme?.lowercase() ?: return ""
        val host = uri.host ?: return ""
        if (uri.port == -1) "$scheme://$host" else "$scheme://$host:${uri.port}"
    } catch (error: Exception) {
        ""
    }
}
