package com.premiumtv.app.ui

import android.content.Context

/**
 * The 1.1.49 Android theme system: mode (System/Dark/Light), the chosen theme
 * family, and the catalog of free + XP-unlockable themes.
 *
 * Pure functions first, so [resolveTheme] is unit-testable on a plain JVM; the
 * SharedPreferences wrapper is the thin [ThemeStore] at the bottom. Costs live
 * only in [THEME_CATALOG] — no screen hard-codes a price.
 */

internal const val THEME_PREFS = "premiumtv_theme"
internal const val THEME_KEY_MODE = "mode"
internal const val THEME_KEY_ID = "theme_id"

internal const val THEME_MODE_SYSTEM = "system"
internal const val THEME_MODE_DARK = "dark"
internal const val THEME_MODE_LIGHT = "light"

internal const val DEFAULT_THEME_ID = "classic"

/** What the viewer chose: how the mode resolves and which theme family. */
data class ThemePreferences(
    val mode: String = THEME_MODE_SYSTEM,
    val themeId: String = DEFAULT_THEME_ID,
)

/** One catalog entry: a free or XP-unlocked theme with both mode variants. */
data class TvTheme(
    val id: String,
    val name: String,
    val cost: Int,
    val darkPalette: TvPalette,
    val lightPalette: TvPalette,
) {
    val isFree: Boolean get() = cost <= 0

    fun palette(dark: Boolean): TvPalette = if (dark) darkPalette else lightPalette
}

/**
 * The one list of themes and their unlock prices. Classic and Daylight are
 * free; the four unlockable families each cost XP earned by watching.
 */
internal val THEME_CATALOG: List<TvTheme> = listOf(
    TvTheme("classic", "Classic", 0, DarkPalette, LightPalette),
    TvTheme("daylight", "Daylight", 0, DaylightDarkPalette, LightPalette),
    TvTheme("midnight_blue", "Midnight Blue", 300, MidnightBlueDarkPalette, MidnightBlueLightPalette),
    TvTheme("emerald", "Emerald", 400, EmeraldDarkPalette, EmeraldLightPalette),
    TvTheme("sunset", "Sunset", 500, SunsetDarkPalette, SunsetLightPalette),
    TvTheme("mono", "Mono", 600, MonoDarkPalette, MonoLightPalette),
)

internal fun themeById(id: String?): TvTheme =
    THEME_CATALOG.firstOrNull { it.id == id } ?: THEME_CATALOG.first()

internal fun normalizeThemeMode(mode: String?): String = when (mode) {
    THEME_MODE_DARK, THEME_MODE_LIGHT -> mode
    else -> THEME_MODE_SYSTEM
}

internal fun themeModeLabel(mode: String?): String = when (normalizeThemeMode(mode)) {
    THEME_MODE_DARK -> "Dark"
    THEME_MODE_LIGHT -> "Light"
    else -> "System"
}

internal fun isThemeUnlocked(theme: TvTheme, unlockedIds: Set<String>): Boolean =
    theme.isFree || theme.id in unlockedIds

/**
 * Resolves the palette to draw right now. [mode] decides dark vs light (System
 * follows [systemDark]); a theme id that is unknown or still locked falls back
 * to Classic, so a stale preference can never expose a locked theme.
 */
internal fun resolveTheme(
    mode: String,
    systemDark: Boolean,
    themeId: String,
    unlockedIds: Set<String>,
): TvPalette {
    val dark = when (normalizeThemeMode(mode)) {
        THEME_MODE_DARK -> true
        THEME_MODE_LIGHT -> false
        else -> systemDark
    }
    val requested = themeById(themeId)
    val chosen = if (isThemeUnlocked(requested, unlockedIds)) requested else themeById(DEFAULT_THEME_ID)
    return chosen.palette(dark)
}

/** Thin persistence wrapper: SharedPreferences "premiumtv_theme". */
internal class ThemeStore(context: Context) {
    private val prefs = context.getSharedPreferences(THEME_PREFS, Context.MODE_PRIVATE)

    fun load(): ThemePreferences = ThemePreferences(
        mode = normalizeThemeMode(prefs.getString(THEME_KEY_MODE, THEME_MODE_SYSTEM)),
        themeId = prefs.getString(THEME_KEY_ID, DEFAULT_THEME_ID) ?: DEFAULT_THEME_ID,
    )

    fun saveMode(mode: String) {
        prefs.edit().putString(THEME_KEY_MODE, normalizeThemeMode(mode)).apply()
    }

    fun saveThemeId(themeId: String) {
        prefs.edit().putString(THEME_KEY_ID, themeId).apply()
    }
}
