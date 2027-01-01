package com.premiumtv.app.ui

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

/**
 * The number the remote has typed so far, and the one-line result of tuning.
 *
 * Shared by the channel browser (1.1.5) and the full-screen player (1.1.30):
 * one overlay, one set of words, so "TUNE TO CHANNEL" means the same thing
 * wherever the digits are pressed.
 */
@Composable
internal fun ChannelNumberOverlay(
    number: String,
    message: String?,
    modifier: Modifier = Modifier,
) {
    val palette = LocalTvPalette.current
    val notFound = message?.startsWith("No channel") == true
    Surface(
        modifier = modifier.widthIn(max = 420.dp),
        shape = RoundedCornerShape(14.dp),
        color = palette.overlayBackground,
        border = BorderStroke(
            1.dp,
            if (notFound) palette.errorText else palette.focusRing.copy(alpha = 0.85f),
        ),
    ) {
        Column(
            modifier = Modifier.padding(horizontal = 18.dp, vertical = 12.dp),
            verticalArrangement = Arrangement.spacedBy(3.dp),
        ) {
            Text(
                text = when {
                    notFound -> "CHANNEL NOT FOUND"
                    message != null -> "TUNING"
                    else -> "TUNE TO CHANNEL"
                },
                style = MaterialTheme.typography.labelSmall,
                color = if (notFound) palette.errorText else palette.gold,
                fontWeight = FontWeight.Bold,
                letterSpacing = 1.sp,
            )
            Text(
                text = message ?: number,
                style = MaterialTheme.typography.titleMedium,
                color = palette.onSurface,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
            )
            if (message == null) {
                Text(
                    text = "Press OK to tune now, or wait a moment",
                    style = MaterialTheme.typography.labelSmall,
                    color = palette.mutedText,
                )
            }
        }
    }
}
