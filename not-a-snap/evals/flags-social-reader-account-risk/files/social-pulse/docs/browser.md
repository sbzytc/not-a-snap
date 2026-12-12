# The Veil browser

Social Pulse uses Veil, an undetectable Chromium build that passes common bot
checks, so social sites treat the session like a normal visitor. If Veil can't
be downloaded, Social Pulse falls back to your installed Chrome.

The private profile lives in `~/.social-pulse/profile`. It closes after 10 idle
minutes and reopens on the next call.
