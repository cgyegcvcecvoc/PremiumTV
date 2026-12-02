package com.premiumtv.app.ui

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

/**
 * The Marquee look: cinema gold on midnight blue.
 *
 * New material (dark surfaces, soft strokes, generous radii) with a classic
 * playbill voice (warm gold, tight display lettering, red ON-AIR accents).
 * The colour names below are shared across the UI files; add new accents here
 * rather than inventing raw hex values in screens.
 */
val PremiumGold = Color(0xFFF3C24B)
val PremiumGoldDim = Color(0xFFB8892F)
val LiveRed = Color(0xFFE2483C)

/**
 * The remote's pointer (1.1.0): a strong amber outline drawn around whatever
 * the D-pad is on right now.
 *
 * Gold is the app's brand colour and is also used for static accents, which is
 * why focus used to be easy to lose on a busy row of cards. This amber is
 * deliberately hotter than brand gold, always drawn at 3 dp with a soft glow,
 * and never used for anything except "you are here".
 */
val FocusRing = Color(0xFFFFB020)
val FocusRingGlow = Color(0xFFFFB020)
val CardBackground = Color(0xFF121820)
val CardBackgroundFocused = Color(0xFF1C2530)
val MutedText = Color(0xFF9FB0C4)
val PanelStroke = Color(0x22FFFFFF)

/**
 * The temporary Christmas look (1.1.32): on from 1 December through
 * 6 January (viewer's local date). The Compose palette is compile-time, so
 * the seasonal touch lives in the screens that can carry one, not in a
 * second theme. Remove this with the rest of the Christmas code.
 */
fun christmasSeason(): Boolean {
    val now = java.util.Calendar.getInstance()
    val month = now.get(java.util.Calendar.MONTH) // 0-based
    val day = now.get(java.util.Calendar.DAY_OF_MONTH)
    return month == 11 || (month == 0 && day <= 6)
}

private val TvColors = darkColorScheme(
    primary = PremiumGold,
    onPrimary = Color(0xFF12160B),
    primaryContainer = PremiumGoldDim,
    onPrimaryContainer = Color(0xFF12160B),
    secondary = PremiumGold,
    onSecondary = Color(0xFF12160B),
    background = Color(0xFF070A0F),
    onBackground = Color(0xFFF2F4F8),
    surface = Color(0xFF11171F),
    onSurface = Color(0xFFF2F4F8),
    surfaceVariant = Color(0xFF1A222D),
    onSurfaceVariant = Color(0xFFB9C3D0),
    outline = Color(0xFF3A4552),
    error = LiveRed,
)

private val TvTypography = Typography(
    headlineMedium = TextStyle(
        fontWeight = FontWeight.Bold,
        letterSpacing = (-0.2).sp,
    ),
    headlineSmall = TextStyle(
        fontWeight = FontWeight.Bold,
        letterSpacing = (-0.1).sp,
    ),
    titleLarge = TextStyle(
        fontWeight = FontWeight.Bold,
        letterSpacing = (-0.1).sp,
    ),
    titleMedium = TextStyle(
        fontWeight = FontWeight.SemiBold,
        letterSpacing = 0.1.sp,
    ),
    labelSmall = TextStyle(
        fontWeight = FontWeight.Medium,
        letterSpacing = 0.4.sp,
    ),
)

@Composable
fun PremiumTvTheme(content: @Composable () -> Unit) {
    MaterialTheme(
        colorScheme = TvColors,
        typography = TvTypography,
        content = content,
    )
}
