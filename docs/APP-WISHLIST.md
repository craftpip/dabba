# App icons to draw next

Pixel2000 has 13 app icons so far. Below are the most common apps without
one, in priority order. The icon key is the `Icon=` name KDE looks up; save the
drawing as `Pixel2000/scalable/apps/<key>.svg`. Keys can differ by package
(Flatpak uses the app ID), so check with
`grep ^Icon= /usr/share/applications/<app>.desktop`.

★ = installed on the author's PC, so it can be checked in place.

## 1. KDE Plasma 6 core: on almost every Plasma desktop

| App | Icon key | |
|---|---|---|
| Dolphin (files) | `org.kde.dolphin` | ★ |
| Kate | `kate` | ★ |
| KWrite | `kwrite` | ★ |
| Okular (documents) | `okular` | ★ |
| Gwenview (images) | `gwenview` | ★ |
| Spectacle (screenshots) | `spectacle` | ★ |
| Ark (archives) | `org.kde.ark` | ★ |
| Discover (software) | `plasmadiscover` | ★ |
| System Monitor | `utilities-system-monitor` | ★ |
| Info Center | `hwinfo` | ★ |
| KCalc (calculator) | `accessories-calculator` | ★ |
| KDE Connect | `kdeconnect` | ★ |
| Partition Manager | `partitionmanager` | ★ |
| Filelight (disk usage) | `org.kde.filelight` | ★ |
| KWallet Manager | `kwalletmanager` | ★ |
| Welcome Center | `start-here-kde-plasma` | ★ |
| Help Center | `help-browser` | ★ |
| Elisa (music) | `elisa` | |
| Plasma app launcher | `start-here-kde` | |

## 2. Everyday apps on most computers

| App | Icon key | |
|---|---|---|
| Firefox | `firefox` | ★ |
| Google Chrome | `google-chrome` | |
| Chromium | `chromium` | |
| Visual Studio Code | `code` | ★ |
| LibreOffice start center | `libreoffice-startcenter` | ★ |
| LibreOffice Writer | `libreoffice-writer` | ★ |
| LibreOffice Calc | `libreoffice-calc` | ★ |
| LibreOffice Impress | `libreoffice-impress` | ★ |
| LibreOffice Draw | `libreoffice-draw` | ★ |
| LibreOffice Math | `libreoffice-math` | ★ |
| Thunderbird | `thunderbird` | ★ |
| VLC | `vlc` | ★ |
| mpv | `mpv` | ★ |
| Spotify | `spotify-client` | |
| Discord | `discord` | ★ |
| Telegram | `org.telegram.desktop` | ★ |
| Zoom | `Zoom` | |
| Slack | `slack` | |
| OBS Studio | `com.obsproject.Studio` | ★ |
| GIMP | `gimp` | |
| Krita | `krita` | ★ |
| Inkscape | `org.inkscape.Inkscape` | |
| qBittorrent | `qbittorrent` | ★ |
| KeePassXC | `keepassxc` | |
| Yakuake | `org.kde.yakuake` | ★ |

## 3. Generic fallbacks: cover many apps at once

Apps without their own icon fall back to these names, so each one improves
dozens of entries.

| Icon | Icon key |
|---|---|
| Generic application | `application-x-executable` |
| Web browser | `internet-web-browser` |
| Text editor | `accessories-text-editor` |
| Mail client | `internet-mail` |
| Image viewer | `image-viewer` |
| Media player | `applications-multimedia` |
| Games | `applications-games` |
| Office | `applications-office` |
| Development | `applications-development` |
| Utilities | `applications-utilities` |
