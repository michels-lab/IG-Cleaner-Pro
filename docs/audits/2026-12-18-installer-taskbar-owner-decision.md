## 2026-12-18 — Windows taskbar installer owner correction

- Removed the instructional Finish-page taskbar checkbox, Notepad launch and new guide payload from native Setup; preserved normal desktop/Start-menu shortcut choices and user data. The supported Windows pin request belongs to an eligible running app, not the installer. Updated source rules and regression coverage. No automatic pin, physical Windows acceptance or new release is claimed by this source change.

Local targeted source regression passed. Hosted Windows installer validation remains a separate gate. No release intent changed.

## 2026-12-23 — Closed-instance upgrade contract

Owner reports v120.86 still visible while installing v120.87. Keep identical AppId and directory, reject all four existing launcher mutexes in Setup and recheck before installation; disable Restart Manager auto-close, preserve app/browser data and require the user to close windows. The in-app updater tells the owner to close windows without asserting success. Added real Windows mutex fixtures that check failure and unchanged installed bytes/marker, alongside the existing published-artifact migration. Orphaned Chrome windows with no live launcher and the exact physical upgrade remain separate acceptance risks. No real taskbar pin implementation or release authorization is claimed.
