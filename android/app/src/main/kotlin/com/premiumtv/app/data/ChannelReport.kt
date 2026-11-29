package com.premiumtv.app.data

import java.net.HttpURLConnection
import java.net.URL
import java.util.Locale

/**
 * Sends a channel report to the PremiumTV report service, which files the
 * GitHub issue with the repository's own token. The viewer never signs in to
 * GitHub, never leaves the app, and never presses Submit.
 *
 * The service deduplicates by channel and feed, so a repeated report adds a
 * sighting to the one open issue; after the fix closes it, the same feed is not
 * filed again. macOS and web use the same payload shape from report.js.
 */
object ChannelReport {
    const val REPORT_ENDPOINT = "https://premiumtv-reports-ceecjc.freebuff.site/report"
    private const val MAX_URL = 1200

    /** What the service answered, plus the line the button shows. */
    data class ReportResult(val status: String, val message: String)

    private fun text(value: String?, limit: Int): String {
        val cleaned = (value ?: "")
            .replace(Regex("[\\u0000-\\u0008\\u000B\\u000C\\u000E-\\u001F\\u007F]"), "")
            .trim()
        return if (cleaned.length > limit) cleaned.take(limit - 1) + "…" else cleaned
    }

    private fun jsonString(value: String): String {
        val out = StringBuilder("\"")
        for (ch in value) {
            when (ch) {
                '\\' -> out.append("\\\\")
                '"' -> out.append("\\\"")
                '\n' -> out.append("\\n")
                '\r' -> out.append("\\r")
                '\t' -> out.append("\\t")
                else ->
                    if (ch < ' ') out.append(String.format(Locale.US, "\\u%04x", ch.code))
                    else out.append(ch)
            }
        }
        return out.append('"').toString()
    }

    /** The JSON body the report service expects. */
    fun payload(
        channelName: String,
        group: String = "",
        streamUrl: String = "",
        serverIndex: Int = 0,
        serverCount: Int = 1,
        error: String = "",
        appVersion: String = "unknown build",
        platform: String = "Android",
    ): String {
        val fields = listOf(
            "channel" to text(channelName, 120),
            "group" to text(group, 80),
            "url" to text(streamUrl, MAX_URL),
            "error" to text(error, 1000),
            "appVersion" to text(appVersion, 100),
            "platform" to text(platform, 250),
        )
        val entries = fields.map { (key, value) -> jsonString(key) + ":" + jsonString(value) }
        val body = entries.joinToString(",") +
            ",\"serverIndex\":" + serverIndex.coerceAtLeast(0) +
            ",\"serverCount\":" + serverCount.coerceAtLeast(1)
        return "{$body}"
    }

    private fun jsonField(body: String, name: String): String {
        val match = Regex("\"$name\"\\s*:\\s*\"((?:[^\"\\\\]|\\\\.)*)\"").find(body) ?: return ""
        return match.groupValues[1]
            .replace("\\n", "\n")
            .replace("\\r", "\r")
            .replace("\\t", "\t")
            .replace("\\\"", "\"")
            .replace("\\\\", "\\")
    }

    /** Turn the service's answer into the one line the player shows. */
    fun parseResult(code: Int, body: String): ReportResult {
        if (code !in 200..299) {
            val message = when (code) {
                503 -> "Reporting is not set up yet."
                429 -> "Too many reports — try again later."
                else -> "Could not send the report."
            }
            return ReportResult("error", message)
        }
        return when (jsonField(body, "status")) {
            "created" -> ReportResult("created", "Report sent — thank you.")
            "duplicate" -> ReportResult("duplicate", "Already reported; your sighting was added.")
            "resolved" -> ReportResult("resolved", "This one is already fixed.")
            else -> ReportResult("error", "Could not send the report.")
        }
    }

    /**
     * Blocking call; call it from a background thread. Never throws: a network
     * failure becomes a ReportResult the UI can show.
     */
    fun submit(
        channelName: String,
        group: String = "",
        streamUrl: String = "",
        serverIndex: Int = 0,
        serverCount: Int = 1,
        error: String = "",
        appVersion: String = "unknown build",
        platform: String = "Android",
        timeoutMs: Int = 15000,
    ): ReportResult {
        val body = payload(
            channelName = channelName,
            group = group,
            streamUrl = streamUrl,
            serverIndex = serverIndex,
            serverCount = serverCount,
            error = error,
            appVersion = appVersion,
            platform = platform,
        )
        val connection = try {
            URL(REPORT_ENDPOINT).openConnection() as HttpURLConnection
        } catch (_: Exception) {
            return ReportResult("error", "Could not send the report. Check your connection.")
        }
        return try {
            connection.requestMethod = "POST"
            connection.connectTimeout = timeoutMs
            connection.readTimeout = timeoutMs
            connection.doOutput = true
            connection.setRequestProperty("Content-Type", "application/json")
            connection.setRequestProperty("Accept", "application/json")
            connection.outputStream.use { it.write(body.toByteArray(Charsets.UTF_8)) }
            val code = connection.responseCode
            val stream = if (code in 200..299) connection.inputStream else connection.errorStream
            val text = stream?.bufferedReader()?.use { it.readText() }.orEmpty()
            parseResult(code, text)
        } catch (_: Exception) {
            ReportResult("error", "Could not send the report. Check your connection.")
        } finally {
            connection.disconnect()
        }
    }
}
