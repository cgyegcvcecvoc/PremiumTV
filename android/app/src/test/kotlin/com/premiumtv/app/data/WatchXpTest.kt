package com.premiumtv.app.data

import java.util.TimeZone
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** The 1.1.49 XP policy, independent of Android. */
class WatchXpTest {

    private val utc: TimeZone = TimeZone.getTimeZone("UTC")
    private val day1 = 1_798_000_000_000L // 2026-12-22T…Z, a fixed instant in day 1
    private val day2 = day1 + 24L * 60L * 60L * 1000L

    @Test
    fun `15 seconds of watching awards 1 XP`() {
        val result = XpPolicy.award(WatchXpState(), seconds = 15, nowMillis = day1, timeZone = utc)
        assertEquals(1, result.gained)
        assertEquals(1, result.state.xp)
        assertEquals(1, result.state.earnedToday)
        assertEquals(0, result.state.remainderSeconds)
    }

    @Test
    fun `14 seconds of watching awards no XP yet`() {
        val result = XpPolicy.award(WatchXpState(), seconds = 14, nowMillis = day1, timeZone = utc)
        assertEquals(0, result.gained)
        assertEquals(0, result.state.xp)
        assertEquals(14, result.state.remainderSeconds)
    }

    @Test
    fun `pause and resume keep the remainder seconds`() {
        val first = XpPolicy.award(WatchXpState(), seconds = 10, nowMillis = day1, timeZone = utc)
        assertEquals(0, first.gained)
        assertEquals(10, first.state.remainderSeconds)
        val second = XpPolicy.award(first.state, seconds = 5, nowMillis = day1 + 30_000L, timeZone = utc)
        assertEquals(1, second.gained)
        assertEquals(1, second.state.xp)
        assertEquals(0, second.state.remainderSeconds)
    }

    @Test
    fun `the daily cap stops XP at 240 and the next local day resets it`() {
        var state = WatchXpState()
        var total = 0
        repeat(240) {
            val result = XpPolicy.award(state, seconds = 15, nowMillis = day1, timeZone = utc)
            state = result.state
            total += result.gained
        }
        assertEquals(240, total)
        assertEquals(240, state.xp)
        assertEquals(240, state.earnedToday)
        val capped = XpPolicy.award(state, seconds = 15, nowMillis = day1, timeZone = utc)
        assertEquals(0, capped.gained)
        assertEquals(240, capped.state.xp)

        val tomorrow = XpPolicy.award(capped.state, seconds = 15, nowMillis = day2, timeZone = utc)
        assertEquals(1, tomorrow.gained)
        assertEquals(241, tomorrow.state.xp)
        assertEquals(1, tomorrow.state.earnedToday)
    }

    @Test
    fun `unlock deducts the cost exactly once`() {
        val start = WatchXpState(xp = 500)
        val first = XpPolicy.unlock(start, "emerald", 400)
        assertTrue(first.unlocked)
        assertFalse(first.alreadyOwned)
        assertEquals(100, first.state.xp)
        assertTrue("emerald" in first.state.unlockedThemes)

        val again = XpPolicy.unlock(first.state, "emerald", 400)
        assertTrue(again.unlocked)
        assertTrue(again.alreadyOwned)
        assertEquals(100, again.state.xp)
        assertEquals(setOf("emerald"), again.state.unlockedThemes)
    }

    @Test
    fun `insufficient XP refuses without deducting`() {
        val start = WatchXpState(xp = 100)
        val result = XpPolicy.unlock(start, "emerald", 400)
        assertFalse(result.unlocked)
        assertEquals(100, result.state.xp)
        assertEquals(300, result.shortfall)
        assertTrue(result.state.unlockedThemes.isEmpty())
    }

    @Test
    fun `free themes unlock without a deduction`() {
        val start = WatchXpState(xp = 25)
        val result = XpPolicy.unlock(start, "classic", 0)
        assertTrue(result.unlocked)
        assertEquals(25, result.state.xp)
    }
}
