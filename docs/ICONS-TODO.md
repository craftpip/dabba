# Phase 3 icon shortlist

150 ranked entries for places, file types, devices and emblems. File types rank by on-disk file count, then MIME references. Other icons rank by total references. File counts come from local filename extensions and reflect this machine's projects. Use the ranking as a guide and include common office, archive, audio and video formats even when they rank low. The folder colour set groups variants of one folder design.

The rest of the inventory is in the [CSV](icons-todo.csv).

To regenerate from the pinned release, use `python3 tools/list-missing-icons.py --dolphin-source /path/to/dolphin`.

Dolphin references come from [KDE Dolphin `v25.12.3`](https://invent.kde.org/system/dolphin/-/tree/v25.12.3).

## Brief for every icon

- Look at Breeze's reference for the subject and silhouette. Draw new art by
  hand on the pixel grid and follow [DESIGN.md](DESIGN.md).
- Use a 32 × 32 grid and integer horizontal and vertical edges. Use flat fills
  and a dark outline. Draw lettering separately and check it at 24 and 32 px.
- Keep recognizable folder, file, device, action, emblem and category motifs.
  Use the flat white treatment only for right-side tray indicators.
- Add the listed aliases as relative symlinks beside their drawing.

| Name | Context | Aliases or variants | Files / MIME / Dolphin / launchers | Breeze reference |
|---|---|---|---:|---|
| `image-png` | mimetypes | `video-x-mng` | 17854 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/image-png.svg` |
| `text-x-python` | mimetypes | `text-x-python2`, `text-x-python3` | 2347 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-x-python.svg` |
| `text-x-markdown` | mimetypes | `text-markdown` | 1864 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-x-markdown.svg` |
| `text-html` | mimetypes | `application-relaxng`, `application-x-mimearchive`, `application-x-mswinurl`, `application-x-qet-element`, `application-x-qet-project`, `viewhtml` | 1236 / 14 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-html.svg` |
| `image-jpeg` | mimetypes | `image-jpeg2000` | 1221 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/image-jpeg.svg` |
| `application-x-javascript` | mimetypes | `application-javascript`, `text-javascript`, `text-x-javascript` | 931 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-javascript.svg` |
| `application-json` | mimetypes | — | 660 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-json.svg` |
| `application-x-xliff` | mimetypes | `text-vnd.trolltech.linguist`, `text-x-gettext-translation` | 574 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-xliff.svg` |
| `text-x-generic` | mimetypes | `text-plain`, `text-x-katefilelist`, `text-x-lilypond`, `text-x-log`, `text-x-plain` | 335 / 55 / 2 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-x-generic.svg` |
| `application-pdf` | mimetypes | `viewpdf` | 142 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-pdf.svg` |
| `text-x-chdr` | mimetypes | `text-x-objchdr` | 140 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-x-chdr.svg` |
| `text-x-kotlin` | mimetypes | — | 112 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-x-kotlin.svg` |
| `text-css` | mimetypes | — | 74 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-css.svg` |
| `text-x-script` | mimetypes | `application-x-awk`, `application-x-executable-script`, `application-x-shellscript` | 72 / 30 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-x-script.svg` |
| `text-rust` | mimetypes | `text-x-rust` | 39 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-rust.svg` |
| `text-xml` | mimetypes | `application-vnd.google-earth.kml+xml`, `application-xml`, `application-xsd`, `application-xslt+xml`, `text-rdf+xml`, `text-sgml`, `text-vnd.wap.wml`, `text-x-dtd`, `text-x-xslfo` | 37 / 9 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-xml.svg` |
| `text-x-sass` | mimetypes | `text-x-scss` | 21 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/64/text-x-sass.svg` |
| `application-x-krita` | mimetypes | `image-x-krita` | 16 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-krita.svg` |
| `video-mp4` | mimetypes | — | 16 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/video-mp4.svg` |
| `application-toml` | mimetypes | — | 15 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-toml.svg` |
| `application-x-desktop` | mimetypes | — | 14 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-desktop.svg` |
| `application-x-msdownload` | mimetypes | — | 14 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-msdownload.svg` |
| `application-x-deb` | mimetypes | `application-vnd.debian.binary-package` | 13 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-deb.svg` |
| `image-x-ico` | mimetypes | `image-ico`, `image-vnd.microsoft.icon`, `image-x-icon` | 13 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/image-x-ico.svg` |
| `application-vnd.flatpak.ref` | mimetypes | — | 11 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-vnd.flatpak.ref.svg` |
| `application-x-font-ttf` | mimetypes | `font-ttf`, `fonts-package` | 7 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-font-ttf.svg` |
| `image-gif` | mimetypes | — | 7 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/image-gif.svg` |
| `application-x-compressed-tar` | mimetypes | `application-x-lha`, `application-x-xz-compressed-tar` | 6 / 3 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-compressed-tar.svg` |
| `application-x-trash` | mimetypes | — | 6 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-trash.svg` |
| `text-x-lua` | mimetypes | — | 3 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-x-lua.svg` |
| `video-x-generic` | mimetypes | `application-vnd.rn-realmedia`, `application-x-mplayer2`, `audio-vn.rn-realmedia`, `audio-vnd.rn-realvideo`, `uri-mms`, `uri-mmst`, `uri-pnm`, `uri-rtspt`, `uri-rtspu`, `video-mp2t`, `video-vivo`, `video-vnd.rn-realvideo`, `video-wavelet`, `video-x-anim`, `video-x-flic`, `video-x-google-vlc-plugin`, `video-x-javafx` | 2 / 19 / 1 / 0 | `/usr/share/icons/breeze/mimetypes/32/video-x-generic.svg` |
| `text-x-csrc` | mimetypes | `text-x-objcsrc` | 2 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-x-csrc.svg` |
| `application-x-font-otf` | mimetypes | `font-otf` | 2 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-font-otf.svg` |
| `application-x-php` | mimetypes | — | 2 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-php.svg` |
| `text-x-patch` | mimetypes | — | 2 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-x-patch.svg` |
| `application-x-cd-image` | mimetypes | `application-vnd.efi.iso`, `application-vnd.squashfs`, `application-x-compressed-iso`, `application-x-cue`, `application-x-iso`, `application-x-k3b`, `application-x-ms-wim`, `application-x-qemu-disk`, `application-x-raw-disk-image` | 1 / 6 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-cd-image.svg` |
| `application-certificate` | mimetypes | `application-pkcs12`, `application-pkix-cerl`, `application-pkix-cert`, `application-vnd.kde.kleopatra.keygroup`, `application-x-pkcs12`, `application-x-pkcs7-certificates`, `application-x-x509-ca-cert`, `application-x-x509-user-cert` | 1 / 5 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-certificate.svg` |
| `application-vnd.iccprofile` | mimetypes | `application-x-it87`, `application-x-kcsrc` | 1 / 3 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-vnd.iccprofile.svg` |
| `application-vnd.appimage` | mimetypes | `application-x-iso9660-appimage` | 1 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-vnd.appimage.svg` |
| `application-x-bittorrent` | mimetypes | `application-x-kgetlist` | 1 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-bittorrent.svg` |
| `application-x-partial-download` | mimetypes | — | 1 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-partial-download.svg` |
| `application-x-theme` | mimetypes | — | 1 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-theme.svg` |
| `text-x-c++src` | mimetypes | — | 1 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-x-c++src.svg` |
| `video-webm` | mimetypes | `video-mlt-playlist` | 1 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/video-webm.svg` |
| `video-x-matroska` | mimetypes | — | 1 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/video-x-matroska.svg` |
| `package-x-generic` | mimetypes | `application-x-7z-compressed`, `application-x-archive`, `application-x-compress`, `application-x-pak`, `application-x-rdata`, `application-x-xz-pkg`, `application-x-zoo` | 0 / 81 / 1 / 0 | `/usr/share/icons/breeze/mimetypes/32/package-x-generic.svg` |
| `image-x-generic` | mimetypes | `application-vnd.oasis.opendocument.image`, `application-x-egon` | 0 / 35 / 1 / 0 | `/usr/share/icons/breeze/mimetypes/32/image-x-generic.svg` |
| Folder colour set | places | `folder-blue`, `folder-brown`, `folder-cyan`, `folder-green`, `folder-grey`, `folder-magenta`, `folder-orange`, `folder-red`, `folder-violet`, `folder-yellow` | 0 / 0 / 9 / 0 | `/usr/share/icons/breeze/places/48/folder-blue.svg` |
| `application-x-apple-diskimage` | mimetypes | `application-vnd.nintendo.snes.rom`, `application-x-gameboy-rom`, `application-x-gamecube-rom`, `application-x-gba-rom`, `application-x-n64-rom`, `application-x-nes-rom`, `application-x-nintendo-ds-rom` | 0 / 8 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-apple-diskimage.svg` |
| `application-x-srt` | mimetypes | `application-x-sami`, `application-x-srtrip`, `application-x-subrip`, `text-vtt`, `text-x-microdvd`, `text-x-mpsub`, `text-x-ssa`, `text-x-subviewer` | 0 / 7 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-srt.svg` |
| `audio-x-generic` | mimetypes | `audio-ac3`, `audio-x-aiff`, `audio-x-monkey` | 0 / 5 / 1 / 0 | `/usr/share/icons/breeze/mimetypes/32/audio-x-generic.svg` |
| `application-ogg` | mimetypes | `audio-ogg`, `audio-x-flac+ogg`, `audio-x-speex+ogg`, `audio-x-vorbis+ogg` | 0 / 5 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-ogg.svg` |
| `application-x-font-bdf` | mimetypes | `application-x-font-pcf`, `application-x-font-snf`, `application-x-font-ttx` | 0 / 4 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-font-bdf.svg` |
| `media-optical` | devices | `drive-optical` | 0 / 4 / 0 / 0 | `/usr/share/icons/breeze/devices/64/media-optical.svg` |
| `application-atom+xml` | mimetypes | `application-rss+xml`, `text-x-opml`, `text-x-opml+xml` | 0 / 3 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-atom+xml.svg` |
| `application-x-arj` | mimetypes | `application-x-cpio`, `application-x-gzdvi` | 0 / 3 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-arj.svg` |
| `application-x-java` | mimetypes | `application-x-java-applet`, `text-x-java`, `text-x-java-source` | 0 / 3 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-java.svg` |
| `application-x-pem-key` | mimetypes | `application-pgp-keys`, `application-pkcs7-mime` | 0 / 3 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-pem-key.svg` |
| `image-bmp` | mimetypes | `image-x-portable-bitmap`, `image-x-win-bitmap`, `image-x-win-bmp` | 0 / 3 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/image-bmp.svg` |
| `message-rfc822` | mimetypes | `application-vnd.stardivision.mail`, `message`, `message-x-gnu-rmail` | 0 / 3 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/message-rfc822.svg` |
| `text-x-authors` | mimetypes | `text-x-copying`, `text-x-credits` | 0 / 3 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-x-authors.svg` |
| `emblem-warning` | emblems | — | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/emblems/24/emblem-warning.svg` |
| `application-octet-stream` | mimetypes | `application-x-object` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-octet-stream.svg` |
| `application-pgp-signature` | mimetypes | `application-pgp`, `application-pkcs7-signature` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-pgp-signature.svg` |
| `application-postscript` | mimetypes | `image-x-eps`, `viewps` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-postscript.svg` |
| `application-vnd.oasis.opendocument.formula-template` | mimetypes | `application-vnd.oasis.opendocument.draw.template`, `application-vnd.oasis.opendocument.drawing.template`, `application-vnd.sun.xml.draw.template`, `libreoffice-drawing-template`, `libreoffice-oasis-drawing-template` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-vnd.oasis.opendocument.formula-template.svg` |
| `application-x-cda` | mimetypes | `text-xmcd` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-cda.svg` |
| `application-x-fictionbook+xml` | mimetypes | `application-x-zip-compressed-fb2` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-fictionbook+xml.svg` |
| `application-x-m4` | mimetypes | `text-x-makefile` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-m4.svg` |
| `application-x-macbinary` | mimetypes | `application-mac-binhex40` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-macbinary.svg` |
| `application-x-openvpn-profile` | mimetypes | `application-x-cisco-vpn-settings` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-openvpn-profile.svg` |
| `application-x-rpm` | mimetypes | `application-x-source-rpm` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-rpm.svg` |
| `application-x-smb-workgroup` | mimetypes | `virtualbox-vhd` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-smb-workgroup.svg` |
| `audio-midi` | mimetypes | `audio-prs.sid` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/audio-midi.svg` |
| `audio-x-wav` | mimetypes | `audio-vnd.wave`, `audio-x-adpcm` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/audio-x-wav.svg` |
| `emblem-symbolic-link` | emblems | — | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/emblems/24/emblem-symbolic-link.svg` |
| `image-x-xcf` | mimetypes | `image-x-compressed-xcf` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/image-x-xcf.svg` |
| `input-keyboard-virtual` | devices | — | 0 / 0 / 0 / 2 | `/usr/share/icons/breeze/devices/24/input-keyboard-virtual.svg` |
| `text-x-apport` | mimetypes | `application-x-core`, `text-vnd.kde.kcrash-report` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-x-apport.svg` |
| `text-x-tex` | mimetypes | `text-x-bibtex`, `viewbib` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/text-x-tex.svg` |
| `video-x-theora+ogg` | mimetypes | `video-x-ogm+ogg` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/video-x-theora+ogg.svg` |
| `video-x-wmv` | mimetypes | `video-x-ms-wmp`, `video-x-ms-wmv`, `video-x-msvideo` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/video-x-wmv.svg` |
| `virtualbox-vdi` | mimetypes | `application-x-vdi-disk` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/virtualbox-vdi.svg` |
| `x-kde-nsplugin-generated` | mimetypes | `application-vnd.openofficeorg.extension`, `application-x-xpinstall`, `libreoffice-extension` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/x-kde-nsplugin-generated.svg` |
| `x-office-contact` | mimetypes | `application-x-nzb`, `text-directory`, `text-x-ldif`, `text-x-vcard`, `x-mail-distribution-list` | 0 / 2 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/x-office-contact.svg` |
| `application-x-zerosize` | mimetypes | `none`, `unknown` | 0 / 1 / 3 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-zerosize.svg` |
| `emblem-important` | emblems | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/emblems/24/emblem-important.svg` |
| `emblem-readonly` | emblems | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/emblems/24/emblem-readonly.svg` |
| `folder-bookmark` | places | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/places/48/folder-bookmark.svg` |
| `folder-cloud` | places | `folder-dropbox`, `folder-onedrive`, `folder-owncloud` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/places/48/folder-cloud.svg` |
| `folder-development` | places | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/places/48/folder-development.svg` |
| `folder-games` | places | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/places/48/folder-games.svg` |
| `folder-important` | places | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/places/48/folder-important.svg` |
| `folder-mail` | places | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/places/48/folder-mail.svg` |
| `folder-open` | places | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/places/48/folder-open.svg` |
| `folder-print` | places | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/places/48/folder-print.svg` |
| `folder-tar` | places | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/places/48/folder-tar.svg` |
| `folder-temp` | places | `folder-recent` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/places/48/folder-temp.svg` |
| `application-dicom` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-dicom.svg` |
| `application-illustrator` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-illustrator.svg` |
| `application-pgp-encrypted` | mimetypes | `encrypted` | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-pgp-encrypted.svg` |
| `application-vnd.apple.pkpass` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-vnd.apple.pkpass.svg` |
| `application-vnd.oasis.opendocument.chart` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-vnd.oasis.opendocument.chart.svg` |
| `application-vnd.snap` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-vnd.snap.svg` |
| `application-x-ace` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-ace.svg` |
| `application-x-arc` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-arc.svg` |
| `application-x-blender` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-blender.svg` |
| `application-x-bzdvi` | mimetypes | `viewdvi` | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-bzdvi.svg` |
| `application-x-designer` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-designer.svg` |
| `application-x-font-afm` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-font-afm.svg` |
| `application-x-font-type1` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-font-type1.svg` |
| `application-x-gdscript` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-gdscript.svg` |
| `application-x-gettext-translation` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-gettext-translation.svg` |
| `application-x-godot-project` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-godot-project.svg` |
| `application-x-godot-resource` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-godot-resource.svg` |
| `application-x-godot-scene` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-godot-scene.svg` |
| `application-x-godot-shader` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-godot-shader.svg` |
| `application-x-gzip` | mimetypes | `application-gzip` | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-gzip.svg` |
| `application-x-gzpostscript` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-gzpostscript.svg` |
| `application-x-kexi-connectiondata` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-kexi-connectiondata.svg` |
| `application-x-kexiproject-shortcut` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-kexiproject-shortcut.svg` |
| `application-x-kvtml` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-kvtml.svg` |
| `application-x-lyx` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-lyx.svg` |
| `application-x-lzma-compressed-tar` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-lzma-compressed-tar.svg` |
| `application-x-lzop` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-lzop.svg` |
| `application-x-ms-shortcut` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-ms-shortcut.svg` |
| `application-x-perl` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-perl.svg` |
| `application-x-plasma` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-plasma.svg` |
| `application-x-python-bytecode` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-python-bytecode.svg` |
| `application-x-rar` | mimetypes | `application-vnd.rar` | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-rar.svg` |
| `application-x-ruby` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-ruby.svg` |
| `application-x-sharedlib` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-sharedlib.svg` |
| `application-x-shockwave-flash` | mimetypes | `application-x-flash-video`, `video-x-flv` | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-shockwave-flash.svg` |
| `application-x-tar` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-tar.svg` |
| `application-x-tarz` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-tarz.svg` |
| `application-x-tzo` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-x-tzo.svg` |
| `application-xhtml+xml` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/application-xhtml+xml.svg` |
| `audio-x-flac` | mimetypes | `audio-flac` | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/audio-x-flac.svg` |
| `battery` | devices | — | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/devices/64/battery.svg` |
| `camera-photo` | devices | — | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/devices/64/camera-photo.svg` |
| `image-svg+xml-compressed` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/image-svg+xml-compressed.svg` |
| `image-tiff` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/image-tiff.svg` |
| `image-vnd.djvu` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/image-vnd.djvu.svg` |
| `image-vnd.dwg` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/image-vnd.dwg.svg` |
| `image-x-adobe-dng` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/image-x-adobe-dng.svg` |
| `image-x-tga` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/image-x-tga.svg` |
| `input-mouse` | devices | — | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/devices/64/input-mouse.svg` |
| `input-tablet` | devices | — | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/devices/64/input-tablet.svg` |
| `media-optical-audio` | devices | — | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/devices/64/media-optical-audio.svg` |
| `message-news` | mimetypes | — | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/mimetypes/32/message-news.svg` |

## Appendix · symbolic names

Remaining symbolic names are deferred pending a style decision.

| Context | Missing symbolic names |
|---|---:|
| places | 117 |
| mimetypes | 1 |
| devices | 66 |
| actions | 2169 |
| emblems | 11 |
| categories | 18 |
