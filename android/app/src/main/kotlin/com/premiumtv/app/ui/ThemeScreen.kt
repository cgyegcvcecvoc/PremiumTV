package com.premiumtv.app.ui

import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.focusGroup
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.GridItemSpan
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.focus.onFocusChanged
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.premiumtv.app.data.WatchXpState
import com.premiumtv.app.data.XP_DAILY_CAP
import kotlinx.coroutines.delay

/**
 * Settings → Themes (1.1.49).
 *
 * One screen for the three modes (System / Dark / Light), the XP total and
 * progress bar, and the theme grid. Each card draws a live swatch in the mode
 * that is active right now; locked cards show "🔒 <cost> XP" with the price
 * from THEME_CATALOG — never a number written into a screen. Pressing OK on a
 * locked card unlocks it when there is enough XP, selects it immediately, or
 * refuses with "Need N more XP" and a short shake.
 */
@Composable
internal fun ThemeScreen(
    mode: String,
    themeId: String,
    xpState: WatchXpState,
    onModeChange: (String) -> Unit,
    onChooseTheme: (TvTheme) -> Boolean,
    onBack: () -> Unit,
    modifier: Modifier = Modifier,
) {
    val palette = LocalTvPalette.current
    // The D-pad needs a target the moment this screen replaces Settings; Back
    // is the predictable first stop, and Settings re-focuses Themes on return.
    val backFocus = remember { FocusRequester() }
    LaunchedEffect(Unit) {
        repeat(5) {
            if (backFocus.requestFocusSafely()) return@LaunchedEffect
            delay(50L)
        }
    }
    val currentTheme = themeById(themeId)
    val darkPreview = palette.dark
    val nextLocked = THEME_CATALOG
        .filter { it.cost > 0 && it.id !in xpState.unlockedThemes }
        .minByOrNull { it.cost }
    val progress = if (nextLocked == null) {
        1f
    } else {
        (xpState.xp.toFloat() / nextLocked.cost.toFloat()).coerceIn(0f, 1f)
    }
    LazyVerticalGrid(
        columns = GridCells.Adaptive(220.dp),
        modifier = modifier
            .fillMaxSize()
            .focusGroup(),
        contentPadding = PaddingValues(
            start = SCREEN_GUTTER,
            end = SCREEN_GUTTER,
            bottom = 48.dp,
        ),
        horizontalArrangement = Arrangement.spacedBy(CARD_GAP),
        verticalArrangement = Arrangement.spacedBy(CARD_GAP),
    ) {
        item(span = { GridItemSpan(maxLineSpan) }) {
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(top = 6.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                FocusButton("◀ Back", modifier = Modifier.focusRequester(backFocus)) { onBack() }
                Spacer(modifier = Modifier.width(14.dp))
                Column(modifier = Modifier.weight(1f)) {
                    Text(
                        text = "Themes",
                        style = MaterialTheme.typography.headlineSmall,
                        color = palette.onBackground,
                        fontWeight = FontWeight.Bold,
                    )
                    Text(
                        text = "Watch 15 s = 1 XP · ${xpState.earnedToday.coerceIn(0, XP_DAILY_CAP)}/$XP_DAILY_CAP today",
                        style = MaterialTheme.typography.labelSmall,
                        color = palette.mutedText,
                    )
                }
                Column(horizontalAlignment = Alignment.End) {
                    Text(
                        text = "${xpState.xp} XP",
                        style = MaterialTheme.typography.titleLarge,
                        color = palette.gold,
                        fontWeight = FontWeight.Bold,
                    )
                    Text(
                        text = if (nextLocked == null) {
                            "All themes unlocked"
                        } else {
                            "${(nextLocked.cost - xpState.xp).coerceAtLeast(0)} XP to ${nextLocked.name}"
                        },
                        style = MaterialTheme.typography.labelSmall,
                        color = palette.mutedText,
                    )
                }
            }
        }
        item(span = { GridItemSpan(maxLineSpan) }) {
            LinearProgressIndicator(
                progress = { progress },
                modifier = Modifier
                    .fillMaxWidth()
                    .height(6.dp),
                color = palette.gold,
                trackColor = palette.track,
            )
        }
        item(span = { GridItemSpan(maxLineSpan) }) {
            Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                Text(
                    text = "MODE",
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.mutedText,
                    fontWeight = FontWeight.Bold,
                    letterSpacing = 1.2.sp,
                )
                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    TabChip("System", mode == THEME_MODE_SYSTEM) { onModeChange(THEME_MODE_SYSTEM) }
                    TabChip("Dark", mode == THEME_MODE_DARK) { onModeChange(THEME_MODE_DARK) }
                    TabChip("Light", mode == THEME_MODE_LIGHT) { onModeChange(THEME_MODE_LIGHT) }
                }
                Text(
                    text = "System follows this device's dark setting. ${currentTheme.name} is selected.",
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.mutedText,
                )
            }
        }
        item(span = { GridItemSpan(maxLineSpan) }) {
            Text(
                text = "THEMES",
                style = MaterialTheme.typography.labelSmall,
                color = palette.mutedText,
                fontWeight = FontWeight.Bold,
                letterSpacing = 1.2.sp,
                modifier = Modifier.padding(top = 4.dp),
            )
        }
        items(items = THEME_CATALOG, key = { it.id }) { theme ->
            ThemeCard(
                theme = theme,
                selected = theme.id == themeId,
                xpState = xpState,
                darkPreview = darkPreview,
                onChooseTheme = onChooseTheme,
            )
        }
    }
}

@Composable
private fun ThemeCard(
    theme: TvTheme,
    selected: Boolean,
    xpState: WatchXpState,
    darkPreview: Boolean,
    onChooseTheme: (TvTheme) -> Boolean,
) {
    val palette = LocalTvPalette.current
    val preview = theme.palette(darkPreview)
    val unlocked = isThemeUnlocked(theme, xpState.unlockedThemes)
    var focused by remember { mutableStateOf(false) }
    var notice by remember { mutableStateOf<String?>(null) }
    var shaking by remember { mutableStateOf(false) }
    var shakePhase by remember { mutableIntStateOf(0) }
    val scale = animateFloatAsState(
        targetValue = if (focused) 1.03f else 1f,
        animationSpec = tween(durationMillis = 110, easing = FastOutSlowInEasing),
        label = "themeCardScale",
    )
    // A short four-step shake when the viewer tries a theme without the XP.
    LaunchedEffect(shaking) {
        if (!shaking) return@LaunchedEffect
        repeat(4) {
            shakePhase += 1
            delay(60L)
        }
        shakePhase = 0
        shaking = false
    }
    val shakeOffset = if (shaking) (if (shakePhase % 2 == 0) 6.dp else (-6).dp) else 0.dp
    Surface(
        modifier = Modifier
            .fillMaxWidth()
            .height(148.dp)
            .offset(x = shakeOffset)
            .graphicsLayer {
                scaleX = scale.value
                scaleY = scale.value
            }
            .onFocusChanged { focused = it.isFocused }
            .tvClickable {
                val shortfall = (theme.cost - xpState.xp).coerceAtLeast(0)
                if (onChooseTheme(theme)) {
                    notice = null
                } else {
                    notice = "Need $shortfall more XP"
                    shaking = true
                }
            }
            .focusOutline(
                focused,
                RoundedCornerShape(12.dp),
                restColor = if (selected) palette.focusRing.copy(alpha = 0.7f) else palette.panelStroke,
            ),
        shape = RoundedCornerShape(12.dp),
        color = if (focused) palette.cardBackgroundFocused else palette.cardBackground,
        border = BorderStroke(1.dp, if (selected) palette.focusRing else palette.panelStroke),
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(12.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            // The live swatch: this theme's palette, right now, in the mode
            // currently applied (dark or light).
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .height(44.dp)
                    .background(preview.background, RoundedCornerShape(8.dp))
                    .padding(6.dp),
                horizontalArrangement = Arrangement.spacedBy(6.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Box(
                    modifier = Modifier
                        .weight(1f)
                        .fillMaxHeight()
                        .background(preview.cardBackground, RoundedCornerShape(6.dp))
                        .padding(6.dp),
                ) {
                    Box(
                        modifier = Modifier
                            .fillMaxWidth(0.55f)
                            .height(6.dp)
                            .background(preview.gold, RoundedCornerShape(3.dp)),
                    )
                }
                Box(
                    modifier = Modifier
                        .size(18.dp)
                        .background(preview.gold, RoundedCornerShape(9.dp)),
                )
                Box(
                    modifier = Modifier
                        .size(18.dp)
                        .background(preview.liveRed, RoundedCornerShape(9.dp)),
                )
            }
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(
                    text = theme.name,
                    style = MaterialTheme.typography.titleSmall,
                    color = palette.onSurface,
                    fontWeight = FontWeight.Bold,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                    modifier = Modifier.weight(1f),
                )
                if (selected) {
                    Text(
                        text = "✓ Selected",
                        style = MaterialTheme.typography.labelSmall,
                        color = palette.gold,
                        fontWeight = FontWeight.Bold,
                    )
                }
            }
            Text(
                text = when {
                    notice != null -> notice.orEmpty()
                    theme.isFree -> "Free"
                    unlocked -> "Unlocked"
                    else -> "🔒 ${theme.cost} XP"
                },
                style = MaterialTheme.typography.labelSmall,
                color = when {
                    notice != null -> palette.errorText
                    unlocked -> palette.gold
                    else -> palette.mutedText
                },
                fontWeight = FontWeight.SemiBold,
                maxLines = 1,
            )
        }
    }
}
