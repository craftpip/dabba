# Apps readability review

A subsequent [purpose and identity audit](APPS-CHOICES.md) corrects misleading subjects that passed the earlier readability review.

Reviewed all 502 Apps drawings and their existing alias relationships. Corrected 182 drawings; retained 320. No icon artwork outside `Pixel2000/scalable/apps/` was changed.

The owner explicitly requested this review after previously reserving visual testing. Inspected 24, 32 and 96 px on white, desktop blue `#3a6ea5` and black, using nearest-neighbour enlarged sheets. Also checked the corrected Adobe and JetBrains families in the existing live explorer at http://127.0.0.1:8765/.

Corrections cover displaced lettering, cramped M/N/W/Q strokes, disconnected rims, weak gear and star silhouettes, misleading shared subjects, and excess isolated colour details. Existing names and aliases are preserved. No icons were installed.

Validation: `tools/check-icons.py`, `tools/list-missing-apps.py`, `tools/build-site.py` and `tools/coverage.py`. Review artifacts are in `_preview/apps-review-00.png` through `_preview/apps-review-12.png`; every corrected drawing has a before/after sheet below.

The pre-existing MĒDU work remains uncommitted. Its only additional review change joins one isolated pale corner into the existing highlight; its waveform, name and alias are retained. The pre-existing `pe.boniface.medu` alias is also left uncommitted.

| Icon | Result | Correction | Sheet |
| --- | --- | --- | --- |
| `apps/1password` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. 1Password’s white keyhole ring on blue | `_preview/fix-readability-1password.png` |
| `apps/AdobeAfterEffect` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/AdobeAnimate` | Corrected | Give M, N, W and Q enough grid space for distinct two-cell strokes and readable counters | `_preview/fix-readability-AdobeAnimate.png` |
| `apps/AdobeAudition` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/AdobeBridge` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/AdobeCharacterAnimator` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/AdobeDreamweaver` | Corrected | Give M, N, W and Q enough grid space for distinct two-cell strokes and readable counters | `_preview/fix-readability-AdobeDreamweaver.png` |
| `apps/AdobeFlash` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/AdobeIllustrator` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/AdobeIncopy` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/AdobeIndesign` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/AdobeLightroom` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/AdobeLightroomClassic` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/AdobeMediaEncoder` | Corrected | Give M, N, W and Q enough grid space for distinct two-cell strokes and readable counters | `_preview/fix-readability-AdobeMediaEncoder.png` |
| `apps/AdobePhotoshop` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/AdobePremierePro` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/AdobePremiereRush` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/AdobeReader` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/AdobeXD` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/Alacritty` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/DV_Resolve` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Resolve’s three separated coloured lobes on a dark disc | `_preview/fix-readability-DV_Resolve.png` |
| `apps/Nextcloud` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/Zoom` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/accessories-calculator` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/accessories-character-map` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/accessories-text-editor` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/activity-log-manager` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Redrawn clock silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-activity-log-manager.png` |
| `apps/akregator` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/alligator` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/amarok` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Amarok’s pale wolf silhouette on its blue disc | `_preview/fix-readability-amarok.png` |
| `apps/android-studio` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Android Studio’s green robot and broad pale drafting compass | `_preview/fix-readability-android-studio.png` |
| `apps/apper` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/application-x-executable` | Corrected | Executable gear with a separate blue play centre | `_preview/fix-readability-application-x-executable.png` |
| `apps/applications-all` | Corrected | Remove the generic backplate; separate the four application blocks | `_preview/fix-readability-applications-all.png` |
| `apps/applications-development` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/applications-education-language` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/applications-education-mathematics` | Corrected | Replace the ambiguous generic graph with a broad mathematical sigma | `_preview/fix-readability-applications-education-mathematics.png` |
| `apps/applications-education-science` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/applications-education` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/applications-engineering` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/applications-games` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/applications-graphics` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/applications-internet` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Original globe category or utility drawing on the coarse house grid | `_preview/fix-readability-applications-internet.png` |
| `apps/applications-multimedia` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/applications-office` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/applications-science` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/applications-system` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/applications-utilities` | Corrected | Original gear category or utility drawing on the coarse house grid | `_preview/fix-readability-applications-utilities.png` |
| `apps/ardour` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/artikulate` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-artikulate.png` |
| `apps/aseprite` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/audacity` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/audio-input-microphone` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/balena-etcher` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/baloo` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/bitwarden` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/blender` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/blinken` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-blinken.png` |
| `apps/blogilo` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Redrawn globe silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-blogilo.png` |
| `apps/bomber` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/bovo` | Corrected | Replace unrelated chess squares with recognizable noughts-and-crosses cells | `_preview/fix-readability-bovo.png` |
| `apps/brave-browser` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/breeze-settings` | Corrected | Redrawn gear silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-breeze-settings.png` |
| `apps/buho` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/calamares` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/calindori` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/call-incoming` | Corrected | Merge the handset’s isolated corner into a connected two-cell stroke | `_preview/fix-readability-call-incoming.png` |
| `apps/call-missed` | Corrected | Merge the handset’s isolated corner into a connected two-cell stroke | `_preview/fix-readability-call-missed.png` |
| `apps/call-outgoing` | Corrected | Merge the handset’s isolated corner into a connected two-cell stroke | `_preview/fix-readability-call-outgoing.png` |
| `apps/calligrakarbon` | Corrected | Strengthen the wooden handle and keep a broad, recognizable brush tip | `_preview/fix-readability-calligrakarbon.png` |
| `apps/calligrakexi` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/calligraplanwork` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/calligrawords` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/cantor` | Corrected | Readable square-root chalk mark on the app’s actual chalkboard | `_preview/fix-readability-cantor.png` |
| `apps/cc.arduino.IDE2` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/cervisia` | Corrected | Separate the red source-control masonry blocks instead of framing them as a tile | `_preview/fix-readability-cervisia.png` |
| `apps/chat.rocket.RocketChat` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/chatgpt` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/choqok` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/chromium` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-chromium.png` |
| `apps/claude-desktop` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/cockos-reaper` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. REAPER’s curved sickle rebuilt from broad angled steps | `_preview/fix-readability-cockos-reaper.png` |
| `apps/com.anydesk.Anydesk` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.axosoft.GitKraken` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.bitwig.BitwigStudio` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.calibre_ebook.calibre` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-com.calibre_ebook.calibre.png` |
| `apps/com.discordapp.Discord` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.dropbox.Client` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.getmailspring.Mailspring` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.getpostman.Postman` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Postman’s diagonal pale tool mark on orange | `_preview/fix-readability-com.getpostman.Postman.png` |
| `apps/com.gexperts.Tilix` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-com.gexperts.Tilix.png` |
| `apps/com.github.IsmaelMartinez.teams_for_linux` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-com.github.IsmaelMartinez.teams_for_linux.png` |
| `apps/com.github.Murmele.Gittyup` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Gittyup’s three gold source-control nodes on a blue disc | `_preview/fix-readability-com.github.Murmele.Gittyup.png` |
| `apps/com.github.PintaProject.Pinta` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-com.github.PintaProject.Pinta.png` |
| `apps/com.github.jeromerobert.pdfarranger` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.github.xournalpp.xournalpp` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.heroicgameslauncher.hgl` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.libretro.RetroArch` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.logseq.Logseq` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.mattermost.Desktop` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Mattermost power-shaped white ring and upright stem | `_preview/fix-readability-com.mattermost.Desktop.png` |
| `apps/com.mitchellh.ghostty` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.nextcloud.desktopclient.nextcloud` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.obsproject.Studio` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Three broad OBS swirl arms around an open centre | `_preview/fix-readability-com.obsproject.Studio.png` |
| `apps/com.orama_interactive.Pixelorama` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.penpot.Penpot` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.protonvpn.www` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.rafaelmardojai.Blanket` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-com.rafaelmardojai.Blanket.png` |
| `apps/com.rawtherapee.RawTherapee` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.rustdesk.RustDesk` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.skype.Client` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-com.skype.Client.png` |
| `apps/com.sublimemerge.App` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.teamviewer.TeamViewer` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.usebottles.bottles` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.usebruno.Bruno` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.vivaldi.Vivaldi` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.vscodium.codium` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/com.zettlr.Zettlr` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-com.zettlr.Zettlr.png` |
| `apps/crash-report` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/crow-translate` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-crow-translate.png` |
| `apps/cs2` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/cursor` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/cuttlefish` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/data-error` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Muted red error roundel with a clear two-cell cross | `_preview/fix-readability-data-error.png` |
| `apps/data-success` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Green success roundel with an open stepped check | `_preview/fix-readability-data-success.png` |
| `apps/data-warning` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/dbeaver` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/dev.warp.Warp` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/dev.zed.Zed` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-dev.zed.Zed.png` |
| `apps/dialog-error` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Muted red error roundel with a clear two-cell cross | `_preview/fix-readability-dialog-error.png` |
| `apps/dialog-information` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Blue information disc with clearly separated dot and stem | `_preview/fix-readability-dialog-information.png` |
| `apps/dialog-password` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/dialog-positive` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Green success roundel with an open stepped check | `_preview/fix-readability-dialog-positive.png` |
| `apps/dialog-question` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Question disc with readable two-cell hook and separated dot | `_preview/fix-readability-dialog-question.png` |
| `apps/dialog-warning` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/digikam` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-digikam.png` |
| `apps/display-im7.q16` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/docker-desktop` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/dragonplayer` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/driver-manager` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/dsnote` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/elisa` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/emacs` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Emacs’ pale flowing E simplified into strong stepped strokes | `_preview/fix-readability-emacs.png` |
| `apps/eu.betterbird.Betterbird` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-eu.betterbird.Betterbird.png` |
| `apps/eu.opencloud.desktop.opencloud` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/falkon` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Falkon’s pale bird head and gold hooked beak | `_preview/fix-readability-falkon.png` |
| `apps/fifteenpuzzle` | Corrected | Sliding puzzle with eight separate raised blocks and a clearly empty slot | `_preview/fix-readability-fifteenpuzzle.png` |
| `apps/filelight` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Redrawn cd silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-filelight.png` |
| `apps/fingerprint-gui` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Fingerprint’s nested ridges with spaced two-cell turns | `_preview/fix-readability-fingerprint-gui.png` |
| `apps/firefox` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-firefox.png` |
| `apps/firewall-config` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/fr.free.Homebank` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/fr.handbrake.ghb` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-fr.handbrake.ghb.png` |
| `apps/fr.natron.Natron` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/gcompris-qt` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. GCompris’s pale G and separate large blue game block | `_preview/fix-readability-gcompris-qt.png` |
| `apps/gimp` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/git-cola` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/google-chrome` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/granatier` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/gvim` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/gwenview` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/haruna` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Haruna’s yellow playback mark on a blue disc | `_preview/fix-readability-haruna.png` |
| `apps/help-browser` | Corrected | Use the familiar help lifebuoy, with separate red bands and an open centre | `_preview/fix-readability-help-browser.png` |
| `apps/homerun` | Corrected | Remove the generic backplate; separate the four application blocks | `_preview/fix-readability-homerun.png` |
| `apps/htop` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/hwinfo` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/ibus-setup` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/im.riot.Riot` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Interlocking Element loops reduced to clear offset steps | `_preview/fix-readability-im.riot.Riot.png` |
| `apps/image-missing` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-image-missing.png` |
| `apps/image-viewer` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/internet-mail` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/internet-telephony` | Corrected | Restore a clear phone handset rather than an audio cabinet | `_preview/fix-readability-internet-telephony.png` |
| `apps/internet-web-browser` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Redrawn globe silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-internet-web-browser.png` |
| `apps/io.anytype.anytype` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/io.appflowy.AppFlowy` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/io.beekeeperstudio.Studio` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/io.github.Figma_Linux.figma_linux` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/io.github.peazip.PeaZip` | Corrected | Restore PeaZip’s green archive and prominent pea symbol instead of reusing a cardboard package | `_preview/fix-readability-io.github.peazip.PeaZip.png` |
| `apps/io.github.shiftey.Desktop` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/io.hoppscotch.Hoppscotch` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/io.lmms.LMMS` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/io.mrarm.mcpelauncher` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-io.mrarm.mcpelauncher.png` |
| `apps/io.podman_desktop.PodmanDesktop` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/io.qt.QtCreator` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-io.qt.QtCreator.png` |
| `apps/it.mijorus.gearlever` | Corrected | Redrawn gear silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-it.mijorus.gearlever.png` |
| `apps/jetbrains-aqua` | Corrected | Give M, N, W and Q enough grid space for distinct two-cell strokes and readable counters | `_preview/fix-readability-jetbrains-aqua.png` |
| `apps/jetbrains-clion` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/jetbrains-datagrip` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/jetbrains-dataspell` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/jetbrains-fleet` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/jetbrains-gateway` | Corrected | Give M, N, W and Q enough grid space for distinct two-cell strokes and readable counters | `_preview/fix-readability-jetbrains-gateway.png` |
| `apps/jetbrains-goland` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/jetbrains-idea` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/jetbrains-mps` | Corrected | Give M, N, W and Q enough grid space for distinct two-cell strokes and readable counters | `_preview/fix-readability-jetbrains-mps.png` |
| `apps/jetbrains-phpstorm` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/jetbrains-pycharm` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/jetbrains-rider` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/jetbrains-rubymine` | Corrected | Give M, N, W and Q enough grid space for distinct two-cell strokes and readable counters | `_preview/fix-readability-jetbrains-rubymine.png` |
| `apps/jetbrains-rustrover` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/jetbrains-toolbox` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/jetbrains-webstorm` | Corrected | Give M, N, W and Q enough grid space for distinct two-cell strokes and readable counters | `_preview/fix-readability-jetbrains-webstorm.png` |
| `apps/jetbrains-writerside` | Corrected | Give M, N, W and Q enough grid space for distinct two-cell strokes and readable counters | `_preview/fix-readability-jetbrains-writerside.png` |
| `apps/juk` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-juk.png` |
| `apps/juliabackend` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/k3b` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-k3b.png` |
| `apps/kaddressbook` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kaffeine` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kajongg` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kalarm` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kalgebra` | Corrected | Replace the ambiguous generic graph with a broad mathematical sigma | `_preview/fix-readability-kalgebra.png` |
| `apps/kalgebrabackend` | Corrected | Replace the ambiguous generic graph with a broad mathematical sigma | `_preview/fix-readability-kalgebrabackend.png` |
| `apps/kalzium` | Corrected | Redrawn atom silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-kalzium.png` |
| `apps/kamoso` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-kamoso.png` |
| `apps/kanagram` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kapman` | Corrected | Restore Kapman’s open-mouthed yellow character instead of a generic gamepad | `_preview/fix-readability-kapman.png` |
| `apps/kapptemplate` | Corrected | Original gear category or utility drawing on the coarse house grid | `_preview/fix-readability-kapptemplate.png` |
| `apps/kate` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/katomic` | Corrected | Redrawn atom silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-katomic.png` |
| `apps/kblackbox` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kblocks` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kblogger` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kbreakout` | Corrected | Reduce the brick palette while keeping the ball, paddle and bricks separate | `_preview/fix-readability-kbreakout.png` |
| `apps/kbruch` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kcachegrind` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kcolorchooser` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kde-frameworks` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-kde-frameworks.png` |
| `apps/kde-im-log-viewer` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kde` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-kde.png` |
| `apps/kdeapp` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-kdeapp.png` |
| `apps/kdeconnect` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kdenlive` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kdesrc-build` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kdesvn` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kdevelop` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. KDevelop’s green play-arrow gear hub with broad facets | `_preview/fix-readability-kdevelop.png` |
| `apps/kdf` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kdiamond` | Corrected | Use four broad stepped diamonds with clear gaps, rather than small cross-shaped marks | `_preview/fix-readability-kdiamond.png` |
| `apps/keepassxc` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/keyboard-input-method` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kfind` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kfloppy` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kfontview` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kfourinline` | Corrected | Distinct red and yellow Connect Four counters in a blue rack | `_preview/fix-readability-kfourinline.png` |
| `apps/kgeography` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Redrawn globe silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-kgeography.png` |
| `apps/kget` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Redrawn download silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-kget.png` |
| `apps/khangman` | Corrected | Widen the pencil body so its coloured core stays connected at 24 px | `_preview/fix-readability-khangman.png` |
| `apps/kig` | Corrected | Geometry graph with a clearly emphasized drafting angle and point | `_preview/fix-readability-kig.png` |
| `apps/kile` | Corrected | Widen the pencil body so its coloured core stays connected at 24 px | `_preview/fix-readability-kile.png` |
| `apps/kimagemapeditor` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-kimagemapeditor.png` |
| `apps/kipi-dngconverter` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kipi-expoblending` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-kipi-expoblending.png` |
| `apps/kipi-panorama` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kirigami-gallery` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kiriki` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kirogi` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kiten` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kitty` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kjumpingcube` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kleopatra` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/klines` | Corrected | Distinct coloured balls arranged along a diagonal on the game board | `_preview/fix-readability-klines.png` |
| `apps/klipper` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kmag` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kmahjongg` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kmail` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kmenuedit` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-kmenuedit.png` |
| `apps/kmines` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kmix` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kmouth` | Corrected | White speaking glyph in a green speech bubble instead of a loudspeaker cabinet | `_preview/fix-readability-kmouth.png` |
| `apps/kmplayer` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kmplot` | Corrected | Redrawn chartline silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-kmplot.png` |
| `apps/kmymoney` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/knetattach` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/knights` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/knotes` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kolf` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kompare` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/konqueror` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Blue browser dragon with a pale stepped muzzle | `_preview/fix-readability-konqueror.png` |
| `apps/kontact` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/konversation` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kopete` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/korg-todo` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/korgac` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kpat` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kphotoalbum` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/krdc` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/krename` | Corrected | Widen the pencil body so its coloured core stays connected at 24 px | `_preview/fix-readability-krename.png` |
| `apps/krita` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Merge the isolated background corner into the adjoining gold paint face | `_preview/fix-readability-krita.png` |
| `apps/kronometer` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kruler` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/krusader_root` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/krusader_user` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kshisen` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/ksirk` | Corrected | Restore KSirk’s cannon silhouette, separating it from the golf flag | `_preview/fix-readability-ksirk.png` |
| `apps/kstars` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/ksudoku` | Corrected | Sudoku grid with separated, sparse number-like clues rather than a chessboard | `_preview/fix-readability-ksudoku.png` |
| `apps/kteatime` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/ktimer` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/ktimetracker` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Redrawn clock silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-ktimetracker.png` |
| `apps/ktip` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Restore the familiar tip lightbulb; remove the unrelated clock | `_preview/fix-readability-ktip.png` |
| `apps/ktnef` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/ktorrent` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/ktrip` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kube-mail` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kubuntu-manage-software` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kubuntu-web-link` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Redrawn globe silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-kubuntu-web-link.png` |
| `apps/kuiviewer` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kuser` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kwalletmanager` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kwave` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kwikdisk` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kwin` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kwrite` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/kxstitch` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-kxstitch.png` |
| `apps/labplot` | Corrected | Redrawn chartline silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-labplot.png` |
| `apps/latte-dock` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Latte Dock’s pale coffee cup on warm gold | `_preview/fix-readability-latte-dock.png` |
| `apps/libreoffice-base` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/libreoffice-calc` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/libreoffice-draw` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/libreoffice-impress` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/libreoffice-math` | Corrected | Keep the document silhouette and replace the generic plot with a readable radical | `_preview/fix-readability-libreoffice-math.png` |
| `apps/libreoffice-startcenter` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/libreoffice-writer` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/lokalize` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-lokalize.png` |
| `apps/lutris` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/mainline` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/me.iepure.devtoolbox` | Corrected | Original gear category or utility drawing on the coarse house grid | `_preview/fix-readability-me.iepure.devtoolbox.png` |
| `apps/medu-waveform-outlined` | Corrected | Join the isolated pale corner to the existing highlight without changing the waveform | `_preview/fix-readability-medu-waveform-outlined.png` |
| `apps/meeting-organizer` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/microsoft-edge` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Edge’s blue-green curled wave with a large open centre | `_preview/fix-readability-microsoft-edge.png` |
| `apps/mini.xterm` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/minuet` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/mpv` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Purple mpv disc with a broad pale play triangle | `_preview/fix-readability-mpv.png` |
| `apps/multimedia-volume-control` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/muon` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/mysql-workbench` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/net.codeindustry.MasterPDFEditor` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/net.cozic.joplin_desktop` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-net.cozic.joplin_desktop.png` |
| `apps/net.pcsx2.PCSX2` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-net.pcsx2.PCSX2.png` |
| `apps/net.scribus.Scribus` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/non-starred` | Corrected | Redraw the favourite as a five-point star, keeping the selected half explicit | `_preview/fix-readability-non-starred.png` |
| `apps/nota` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/ntfs-config` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/nvim` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/nvtop` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/obsidian` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/octave` | Corrected | Restore Octave’s blue open ring and two orange attachment blocks | `_preview/fix-readability-octave.png` |
| `apps/octavebackend` | Corrected | Restore Octave’s blue open ring and two orange attachment blocks | `_preview/fix-readability-octavebackend.png` |
| `apps/okteta` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/okular` | Corrected | Join the folded-page corner to the blue reading mark | `_preview/fix-readability-okular.png` |
| `apps/oneko_cat` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/opera` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.apache.netbeans` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.darktable.Darktable` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-org.darktable.Darktable.png` |
| `apps/org.eclipse.Java` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Eclipse’s striped pale crescent and gold left rim | `_preview/fix-readability-org.eclipse.Java.png` |
| `apps/org.filezillaproject.Filezilla` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-org.filezillaproject.Filezilla.png` |
| `apps/org.freecad.FreeCAD` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.freedesktop.Piper` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.gnome.Boxes` | Corrected | Use two offset open virtual-machine boxes instead of an ambiguous round cube | `_preview/fix-readability-org.gnome.Boxes.png` |
| `apps/org.gnome.Builder` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.gnome.Calculator` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.gnome.Evolution` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.gnome.meld` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.gnucash.GnuCash` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.godotengine.Godot` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.inkscape.Inkscape` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.jeffvli.feishin` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.kde.ark` | Corrected | Add a clear central zipper to distinguish the archive manager from a software package | `_preview/fix-readability-org.kde.ark.png` |
| `apps/org.kde.dolphin` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.kde.filelight` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Redrawn cd silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-org.kde.filelight.png` |
| `apps/org.kde.kclock` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.kde.kolourpaint` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.kde.kongress` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.kde.kontrast` | Corrected | Restore the high-contrast split A that explains the colour-contrast tool | `_preview/fix-readability-org.kde.kontrast.png` |
| `apps/org.kde.ktouch` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.kde.merkuro.calendar` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.kde.neochat` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.kde.neochat.tray` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.kde.qrca` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-org.kde.qrca.png` |
| `apps/org.kde.yakuake` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.librecad.librecad` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.mypaint.MyPaint` | Corrected | Strengthen the wooden handle and keep a broad, recognizable brush tip | `_preview/fix-readability-org.mypaint.MyPaint.png` |
| `apps/org.nongnu.lingot` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.onlyoffice.desktopeditors` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.openscad.OpenSCAD` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.openshot.OpenShot` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Blue OpenShot ring and a strong play arrow | `_preview/fix-readability-org.openshot.OpenShot.png` |
| `apps/org.pgadmin.pgadmin4` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.ppsspp.PPSSPP` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.remmina.Remmina` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.shotcut.Shotcut` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.synfig.SynfigStudio` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Synfig’s teal angular animation figure on a pale disc | `_preview/fix-readability-org.synfig.SynfigStudio.png` |
| `apps/org.telegram.desktop` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. White folded paper plane with a broad stepped diagonal | `_preview/fix-readability-org.telegram.desktop.png` |
| `apps/org.upscayl.Upscayl` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.videolan.VLC` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.vinegarhq.Sober` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.vinegarhq.Vinegar` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.wezfurlong.wezterm` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.wireshark.Wireshark` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.xfce.appfinder` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/org.zotero.Zotero` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-org.zotero.Zotero.png` |
| `apps/parley` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-parley.png` |
| `apps/partitionmanager` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/phonon-gstreamer` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/photolayoutseditor` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/planetkde` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-planetkde.png` |
| `apps/plank` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/plasma-browser-integration` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-plasma-browser-integration.png` |
| `apps/plasma-media-center` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/plasma-mobile-phone` | Corrected | Recognizable upright phone with a clear screen and bottom button | `_preview/fix-readability-plasma-mobile-phone.png` |
| `apps/plasma-nano` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/plasmadiscover` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/plasmavault` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/preferences-desktop-emoticons` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Gold emoticon with separated eyes and an open stepped smile | `_preview/fix-readability-preferences-desktop-emoticons.png` |
| `apps/preferences-desktop-font-installer` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/preferences-desktop-screensaver` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/preferences-desktop-tablet` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-preferences-desktop-tablet.png` |
| `apps/preferences-desktop` | Corrected | Redrawn gear silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-preferences-desktop.png` |
| `apps/preferences-system-network` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/preferences-system` | Corrected | Redrawn gear silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-preferences-system.png` |
| `apps/puremaps` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/pwsp` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/qbittorrent` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-qbittorrent.png` |
| `apps/rekonq` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Blue browser dragon with a pale stepped muzzle | `_preview/fix-readability-rekonq.png` |
| `apps/rest.insomnia.Insomnia` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Insomnia’s pale crescent with a broad open right side | `_preview/fix-readability-rest.insomnia.Insomnia.png` |
| `apps/rocs` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/saxon` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-saxon.png` |
| `apps/security-high` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/security-low` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/security-medium` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/semi-starred-rtl` | Corrected | Redraw the favourite as a five-point star, keeping the selected half explicit | `_preview/fix-readability-semi-starred-rtl.png` |
| `apps/semi-starred` | Corrected | Redraw the favourite as a five-point star, keeping the selected half explicit | `_preview/fix-readability-semi-starred.png` |
| `apps/sharedlib` | Corrected | Original gear category or utility drawing on the coarse house grid | `_preview/fix-readability-sharedlib.png` |
| `apps/showfoto` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-showfoto.png` |
| `apps/showinfo` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/signal-desktop` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Open white speech outline on Signal blue | `_preview/fix-readability-signal-desktop.png` |
| `apps/skanpage` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/skladnik` | Corrected | Redrawn gem silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-skladnik.png` |
| `apps/skrooge-black` | Corrected | Keep the distinct grey Skrooge coin variant recognizable | `_preview/fix-readability-skrooge-black.png` |
| `apps/skrooge-initial` | Corrected | Restore Skrooge’s gold coin and pale mascot centre | `_preview/fix-readability-skrooge-initial.png` |
| `apps/skrooge` | Corrected | Restore Skrooge’s gold coin and pale mascot centre | `_preview/fix-readability-skrooge.png` |
| `apps/slack` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/smb4k` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/software-updater` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-software-updater.png` |
| `apps/spectacle` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-spectacle.png` |
| `apps/spotify-client` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Green Spotify disc and three separate dark sound arcs | `_preview/fix-readability-spotify-client.png` |
| `apps/starred` | Corrected | Redraw the favourite as a five-point star, keeping the selected half explicit | `_preview/fix-readability-starred.png` |
| `apps/start-here-kde` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/state-download` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Redrawn download silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-state-download.png` |
| `apps/state-error` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Muted red error roundel with a clear two-cell cross | `_preview/fix-readability-state-error.png` |
| `apps/state-information` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Blue information disc with clearly separated dot and stem | `_preview/fix-readability-state-information.png` |
| `apps/state-offline` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Offline state uses a clear horizontal bar on grey | `_preview/fix-readability-state-offline.png` |
| `apps/state-ok` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Green success roundel with an open stepped check | `_preview/fix-readability-state-ok.png` |
| `apps/state-pause` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Pause state uses two well-separated vertical bars | `_preview/fix-readability-state-pause.png` |
| `apps/state-sync` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Sync state uses two broad opposing stepped arrows | `_preview/fix-readability-state-sync.png` |
| `apps/state-warning` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/steam` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Separate Steam’s two ring hubs and strengthen their diagonal connector | `_preview/fix-readability-steam.png` |
| `apps/steam_icon_1422450` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/steam_icon_1938090` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/steam_icon_252490` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/steam_icon_3393110` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/steam_icon_3419430` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/steam_icon_4262460` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-steam_icon_4262460.png` |
| `apps/steam_icon_431960` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-steam_icon_431960.png` |
| `apps/steam_icon_440` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Team Fortress 2’s four-part crosshair on a warm brown roundel | `_preview/fix-readability-steam_icon_440.png` |
| `apps/steam_icon_570` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/steam_icon_578080` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-steam_icon_578080.png` |
| `apps/step` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/sublime-text` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/subtitlecomposer` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/sweeper` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/symboleditor` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-symboleditor.png` |
| `apps/synaptic` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/syncthing` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Syncthing’s paired white nodes and clear linking bar | `_preview/fix-readability-syncthing.png` |
| `apps/system-file-manager` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/system-software-install` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/task-complete` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Green success roundel with an open stepped check | `_preview/fix-readability-task-complete.png` |
| `apps/task-process-0` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/task-process-1` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/task-process-2` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/task-process-3` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/task-process-4` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/telepathy-kde` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/thunderbird` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Thunderbird’s blue bird wrapping a pale envelope | `_preview/fix-readability-thunderbird.png` |
| `apps/tools-report-bug` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/transmission` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/ubiquity-kde` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/umbrello` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/uninstall` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-uninstall.png` |
| `apps/unityhub` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/usb-creator-kde` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/utilities-energy-monitor` | Corrected | Redrawn chartline silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-utilities-energy-monitor.png` |
| `apps/utilities-log-viewer` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/utilities-system-monitor` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/utilities-terminal` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/virt-manager` | Corrected | Merge excess shades into clearer, larger flat faces | `_preview/fix-readability-virt-manager.png` |
| `apps/virtualbox` | Corrected | VirtualBox’s blue three-face cube and pale V identify the application at small sizes | `_preview/fix-readability-virtualbox.png` |
| `apps/vscode` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/vvave` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/wayland` | Corrected | Correct displaced letter coordinates; keep the letter strokes and counters inside the icon | `_preview/fix-readability-wayland.png` |
| `apps/web-links` | Corrected | Close gaps in the one-cell round silhouette rim; preserve the symbol and large stepped faces. Redrawn globe silhouette with broad steps, quiet rim and purposeful contrast | `_preview/fix-readability-web-links.png` |
| `apps/win2k-handy` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/wps-office2019-kprometheus` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/xorg` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/yakuake` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
| `apps/zanshin` | Retained | Reviewed at 24, 32 and 96 px on white, desktop blue and black; retained | — |
