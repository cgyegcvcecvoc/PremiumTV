package com.premiumtv.app.ui

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotEquals
import org.junit.Assert.assertSame
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * The pure half of the 1.1.49 theme system: [resolveTheme], [THEME_CATALOG] and
 * the catalog rules. No Android Context is touched, so this runs as a plain JVM
 * unit test beside the XP policy tests.
 */
class ThemeStoreTest {

    private fun resolve(
        mode: String,
        systemDark: Boolean,
        themeId: String,
        unlocked: Set<String> = emptySet(),
    ): TvPalette = resolveTheme(mode, systemDark, themeId, unlocked)

    @Test
    fun `system mode follows the device dark setting`() {
        assertSame(DarkPalette, resolve("system", systemDark = true, themeId = "classic"))
        assertSame(LightPalette, resolve("system", systemDark = false, themeId = "classic"))
    }

    @Test
    fun `dark and light modes ignore the device setting`() {
        assertSame(DarkPalette, resolve("dark", systemDark = false, themeId = "classic"))
        assertSame(LightPalette, resolve("light", systemDark = true, themeId = "classic"))
    }

    @Test
    fun `an unknown mode behaves like system and bad labels normalise`() {
        assertSame(DarkPalette, resolve("sepia", systemDark = true, themeId = "classic"))
        assertSame(LightPalette, resolve("sepia", systemDark = false, themeId = "classic"))
        assertEquals("system", normalizeThemeMode("sepia"))
        assertEquals("system", normalizeThemeMode(null))
        assertEquals("dark", normalizeThemeMode("dark"))
        assertEquals("light", normalizeThemeMode("light"))
        assertEquals("System", themeModeLabel(null))
        assertEquals("Dark", themeModeLabel("dark"))
        assertEquals("Light", themeModeLabel("light"))
    }

    @Test
    fun `every catalog theme resolves both mode variants`() {
        val everything = THEME_CATALOG.map { it.id }.toSet()
        for (theme in THEME_CATALOG) {
            assertTrue("${theme.id} dark variant", theme.darkPalette.dark)
            assertFalse("${theme.id} light variant", theme.lightPalette.dark)
            assertSame(theme.darkPalette, resolve("dark", false, theme.id, everything))
            assertSame(theme.lightPalette, resolve("light", true, theme.id, everything))
            assertSame(theme.darkPalette, resolve("system", true, theme.id, everything))
            assertSame(theme.lightPalette, resolve("system", false, theme.id, everything))
        }
    }

    @Test
    fun `a locked paid theme falls back to classic in every mode`() {
        val locked = themeById("midnight_blue")
        assertFalse(locked.isFree)
        assertFalse(isThemeUnlocked(locked, emptySet()))

        assertSame(DarkPalette, resolve("dark", true, "midnight_blue"))
        assertSame(LightPalette, resolve("light", false, "midnight_blue"))
        assertSame(DarkPalette, resolve("system", true, "midnight_blue"))
        assertSame(LightPalette, resolve("system", false, "midnight_blue"))
        assertNotEquals(locked.darkPalette, resolve("dark", true, "midnight_blue"))

        // Unlocking one paid theme does not unlock the others.
        val onlyMidnight = setOf("midnight_blue")
        assertSame(MidnightBlueDarkPalette, resolve("dark", true, "midnight_blue", onlyMidnight))
        assertSame(DarkPalette, resolve("dark", true, "emerald", onlyMidnight))
        assertSame(LightPalette, resolve("light", false, "emerald", onlyMidnight))
    }

    @Test
    fun `an unknown theme id falls back to classic in every mode`() {
        assertSame(DarkPalette, resolve("dark", true, "not_a_theme"))
        assertSame(LightPalette, resolve("light", false, "not_a_theme"))
        assertSame(DarkPalette, resolve("system", true, "not_a_theme"))
        assertSame(LightPalette, resolve("system", false, "not_a_theme"))
        assertEquals("classic", themeById("not_a_theme").id)
        assertEquals("classic", themeById(null).id)
    }

    @Test
    fun `free themes need no unlock and paid themes carry the catalog costs`() {
        val free = THEME_CATALOG.filter { it.isFree }
        val paid = THEME_CATALOG.filterNot { it.isFree }

        assertEquals(listOf("classic", "daylight"), free.map { it.id })
        assertTrue(free.all { it.cost == 0 && isThemeUnlocked(it, emptySet()) })

        assertEquals(
            mapOf(
                "midnight_blue" to 300,
                "emerald" to 400,
                "sunset" to 500,
                "mono" to 600,
            ),
            paid.associate { it.id to it.cost },
        )
        assertEquals(listOf(300, 400, 500, 600), paid.map { it.cost })
        assertTrue(paid.all { it.cost > 0 && !isThemeUnlocked(it, emptySet()) })

        assertEquals(6, THEME_CATALOG.size)
        assertEquals(6, THEME_CATALOG.map { it.id }.toSet().size)
        assertEquals(6, THEME_CATALOG.map { it.name }.toSet().size)
        for (theme in paid) {
            assertNotEquals(DarkPalette, theme.darkPalette)
            assertNotEquals(LightPalette, theme.lightPalette)
        }
    }

    @Test
    fun `free themes resolve without unlocking and unlocked paid themes resolve to their own palettes`() {
        assertSame(DarkPalette, resolve("dark", true, "classic"))
        assertSame(LightPalette, resolve("light", false, "classic"))
        assertSame(DaylightDarkPalette, resolve("dark", true, "daylight"))
        assertSame(LightPalette, resolve("light", false, "daylight"))

        val unlocked = setOf("emerald")
        assertSame(EmeraldDarkPalette, resolve("system", true, "emerald", unlocked))
        assertSame(EmeraldLightPalette, resolve("system", false, "emerald", unlocked))
        assertSame(LightPalette, resolve("light", false, "sunset", unlocked))
    }
}
