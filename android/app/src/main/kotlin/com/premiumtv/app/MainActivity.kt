package com.premiumtv.app

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.core.view.WindowCompat
import com.premiumtv.app.ui.AppRoot

class MainActivity : ComponentActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        // Compose draws the whole screen, including behind the system bars.
        WindowCompat.setDecorFitsSystemWindows(window, false)
        setContent {
            // AppRoot owns the PremiumTvTheme call now: the palette comes from
            // the saved mode/theme (1.1.49), so a change repaints instantly.
            AppRoot()
        }
    }
}
