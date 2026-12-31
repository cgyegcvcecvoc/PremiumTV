package com.premiumtv.app.data

import android.content.Context
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.TimeZone

/**
 * XP for watching (1.1.49): a local-only reward that unlocks Android themes.
 *
 * One policy, pure and unit-testable on a plain JVM: 1 XP for every 15 seconds
 * of continuous playback, remainder seconds carried across pauses, and a cap
 * of 240 XP per local calendar day. Unlocking a theme deducts its cost exactly
 * once; insufficient XP refuses without changing anything. There is no
 * purchase, no network and no ads — everything stays in SharedPreferences
 * "premiumtv_xp" on the device.
 */

internal const val XP_PREFS = "premiumtv_xp"
internal const val XP_PER_STEP = 1
internal const val XP_STEP_SECONDS = 15
internal const val XP_DAILY_CAP = 240

data class WatchXpState(
    val xp: Int = 0,
    val unlockedThemes: Set<String> = emptySet(),
    val earnedToday: Int = 0,
    val day: String = "",
    val remainderSeconds: Int = 0,
)

data class XpTickResult(val state: WatchXpState, val gained: Int)

data class UnlockResult(
    val state: WatchXpState,
    val unlocked: Boolean,
    val alreadyOwned: Boolean,
    val shortfall: Int,
)

object XpPolicy {

    /** Local calendar day as yyyy-MM-dd, used for the midnight reset. */
    fun dayKey(nowMillis: Long, timeZone: TimeZone = TimeZone.getDefault()): String {
        val format = SimpleDateFormat("yyyy-MM-dd", Locale.US)
        format.timeZone = timeZone
        return format.format(Date(nowMillis))
    }

    /** Resets the daily counter when the local date has moved on. */
    fun withCurrentDay(
        state: WatchXpState,
        nowMillis: Long,
        timeZone: TimeZone = TimeZone.getDefault(),
    ): WatchXpState {
        val today = dayKey(nowMillis, timeZone)
        return if (state.day == today) state else state.copy(day = today, earnedToday = 0)
    }

    /**
     * Feeds [seconds] of continuous playback into the policy. Returns the new
     * state and the XP gained by this step (0 unless a 15-second block was
     * completed under the daily cap).
     */
    fun award(
        state: WatchXpState,
        seconds: Int,
        nowMillis: Long,
        timeZone: TimeZone = TimeZone.getDefault(),
    ): XpTickResult {
        if (seconds <= 0) return XpTickResult(state, 0)
        val current = withCurrentDay(state, nowMillis, timeZone)
        val total = current.remainderSeconds + seconds
        val potential = total / XP_STEP_SECONDS
        val room = (XP_DAILY_CAP - current.earnedToday).coerceAtLeast(0)
        val steps = minOf(potential, room)
        val gained = steps * XP_PER_STEP
        val next = current.copy(
            xp = current.xp + gained,
            earnedToday = (current.earnedToday + gained).coerceAtMost(XP_DAILY_CAP),
            // Seconds beyond the cap are not banked for tomorrow; a partial
            // block stays so pause/resume keeps its remainder.
            remainderSeconds = if (potential > room) 0 else total % XP_STEP_SECONDS,
        )
        return XpTickResult(next, gained)
    }

    /**
     * Tries to unlock [themeId] for [cost]. Already-owned or free themes never
     * deduct again; too little XP leaves the state untouched and reports the
     * shortfall so the card can say "Need N more XP".
     */
    fun unlock(state: WatchXpState, themeId: String, cost: Int): UnlockResult {
        if (themeId.isBlank()) return UnlockResult(state, unlocked = false, alreadyOwned = false, shortfall = 0)
        if (cost <= 0 || themeId in state.unlockedThemes) {
            return UnlockResult(state, unlocked = true, alreadyOwned = true, shortfall = 0)
        }
        if (state.xp < cost) {
            return UnlockResult(state, unlocked = false, alreadyOwned = false, shortfall = cost - state.xp)
        }
        val next = state.copy(
            xp = state.xp - cost,
            unlockedThemes = state.unlockedThemes + themeId,
        )
        return UnlockResult(next, unlocked = true, alreadyOwned = false, shortfall = 0)
    }
}

/**
 * Live session around [XpPolicy]: keeps the per-second remainder off Compose
 * state, so watching TV does not recompose the home screen every second. Only
 * durable changes (XP awarded, local day rolled over, a theme unlocked) are
 * saved and handed back to the caller.
 */
class WatchXpSession(private val store: WatchXpStore) {
    var state: WatchXpState = store.load()
        private set

    /**
     * Feeds one second of live playback. Returns the gained XP and the new
     * state only when the change is durable (XP awarded or a new local day).
     */
    fun awardSecond(nowMillis: Long = System.currentTimeMillis()): Pair<Int, WatchXpState?> {
        val current = state
        val result = XpPolicy.award(current, 1, nowMillis)
        state = result.state
        val durable = result.gained > 0 || result.state.day != current.day
        if (durable) store.save(result.state)
        return result.gained to if (durable) result.state else null
    }

    /** Unlocks [themeId] for [cost]; already-owned and free themes never deduct again. */
    fun unlock(themeId: String, cost: Int): UnlockResult {
        val result = if (cost <= 0 || themeId in state.unlockedThemes) {
            UnlockResult(state, unlocked = true, alreadyOwned = true, shortfall = 0)
        } else {
            XpPolicy.unlock(state, themeId, cost)
        }
        if (result.unlocked && !result.alreadyOwned) {
            state = result.state
            store.save(result.state)
        }
        return result
    }
}

/** Thin SharedPreferences store for [WatchXpState]. */
class WatchXpStore(context: Context) {
    private val prefs = context.getSharedPreferences(XP_PREFS, Context.MODE_PRIVATE)

    fun load(): WatchXpState = WatchXpState(
        xp = prefs.getInt(KEY_XP, 0).coerceAtLeast(0),
        unlockedThemes = prefs.getStringSet(KEY_UNLOCKED, emptySet())?.toSet().orEmpty(),
        earnedToday = prefs.getInt(KEY_EARNED_TODAY, 0).coerceAtLeast(0),
        day = prefs.getString(KEY_DAY, "") ?: "",
        remainderSeconds = prefs.getInt(KEY_REMAINDER, 0).coerceAtLeast(0),
    )

    fun save(state: WatchXpState) {
        prefs.edit()
            .putInt(KEY_XP, state.xp)
            .putStringSet(KEY_UNLOCKED, state.unlockedThemes.toSet())
            .putInt(KEY_EARNED_TODAY, state.earnedToday)
            .putString(KEY_DAY, state.day)
            .putInt(KEY_REMAINDER, state.remainderSeconds)
            .apply()
    }

    private companion object {
        const val KEY_XP = "xp"
        const val KEY_UNLOCKED = "unlocked_themes"
        const val KEY_EARNED_TODAY = "earned_today"
        const val KEY_DAY = "day"
        const val KEY_REMAINDER = "remainder_seconds"
    }
}
