"""Sort every icon into a group for the icon explorer, like Explorer's
"Show in Groups". Used by build-site.py.

Apps get their group from tools/app-groups.tsv (made by tools/app-groups.py
from the software catalogs, then checked by hand). Every other folder uses
the name rules below: the first pattern that matches wins, and anything left
over goes in "Other".
"""
import re
from pathlib import Path

APP_GROUPS_FILE = Path(__file__).resolve().parent / 'app-groups.tsv'

# Display order of the app groups.
APP_GROUPS = [
    'Internet & chat', 'Office & notes', 'Development', 'Graphics & photo',
    'Audio & video', 'Education & science', 'Games', 'System & utilities',
    'KDE & Plasma', 'Generic app icons',
]

# folder -> [(group, regex on the icon name)], in display order.
RULES = {
    'places': [
        ('Folders', r'folder.*|inode-directory'),
        ('Home & user', r'user-.*|.*home.*|.*desktop.*'),
        ('Network & cloud', r'network.*|.*cloud.*|.*server.*|.*share.*|.*remote.*|.*smb.*|.*nfs.*|.*ftp.*|.*sftp.*'),
        ('Mail & bookmarks', r'mail.*|.*bookmark.*|.*favorite.*'),
        ('Trash', r'.*trash.*'),
    ],
    'mimetypes': [
        ('Text documents', r'.*(msword|wordprocessing|opendocument\.text|writer|rtf|pages|word\.|-word$|x-office-document|lyx|epub|fictionbook|chm|pdf|postscript|djvu|dvi|tex$|texinfo|works|publisher|onenote|abiword|xps).*'),
        ('Spreadsheets & data', r'.*(excel|spreadsheet|calc|numbers|csv|tab-separated|gnumeric|database|access|\bbase\b|sun\.xml\.base|kexi|sql|lmdb|labplot|root$|kmymoney|skg|json|toml|xml$|yaml).*'),
        ('Presentations & drawings', r'.*(powerpoint|presentation|impress|keynote|slideshow|visio|drawing|draw|graphics|chart|formula|math|xmind|kplato|illustrator|designer|plasma|theme).*'),
        ('Archives & packages', r'.*(zip|tar|rar|7z|bzip|gzip|lzma|lzop|arj|arc$|ace$|tzo|tarz|compressed|deb$|rpm$|package|snap|flatpak|appimage|apk|java-archive|ar$|macbinary|diskimage|cd-image|msdownload|ms-dos-executable|sharedlib|executable|octet-stream|partial-download|zerosize|bittorrent).*'),
        ('Code & scripts', r'text-x-(?!generic|authors|changelog|install|nfo|markdown).*|text-(css|html|xml|rust|fortran|dockerfile|troff|wiki|vnd).*|.*(javascript|python|ruby|perl|php|java$|gdscript|godot|m4|desktop|qml|gettext|xliff|shader|troff|xhtml|atom).*'),
        ('Images', r'image-.*|.*(wmf|iccprofile|dicom|qpicture|krita|xcf|blender|marble).*'),
        ('Audio', r'audio-.*|.*(ogg|cda|audacity|audio|midi).*'),
        ('Video', r'video-.*|.*(kdenlive|shockwave|srt|podcast).*'),
        ('Fonts', r'.*font.*'),
        ('Virtual machines', r'virtualbox-.*'),
        ('Mail, contacts & calendar', r'message-.*|.*(calendar|contact|address-book|msoutlook|vcard).*'),
        ('Keys & certificates', r'.*(certificate|pgp|pem|key|openvpn|pkpass).*'),
        ('Plain text', r'text-.*'),
    ],
    'devices': [
        ('Drives & storage', r'drive-.*|media-.*|.*(disk|floppy|cdrom|dvd|memory|usb|storage|raid).*'),
        ('Input devices', r'input-.*|.*(keyboard|mouse|tablet|touchpad|gaming|joystick|pen).*'),
        ('Audio & video', r'audio-.*|video-.*|camera.*|.*(speaker|headset|headphone|microphone|webcam|tv|projector|display|monitor|scanner).*'),
        ('Network', r'network-.*|.*(modem|wifi|bluetooth|router).*'),
        ('Computers & phones', r'computer.*|.*(laptop|phone|smartphone|pda|tablet|watch|server).*'),
        ('Printers & power', r'printer.*|.*(battery|ac-adapter|ups).*'),
    ],
    'actions': [
        ('Edit & clipboard', r'edit-.*|.*(copy|cut|paste|undo|redo|clear|delete|remove|rename|select).*'),
        ('Files & documents', r'document-.*|file.*|folder.*|filename-.*|.*(open|save|print|export|import|new|archive|bookmark).*'),
        ('Navigation', r'go-.*|arrow-.*|.*(back|forward|next|previous|first|last|jump|home).*'),
        ('View & windows', r'view-.*|zoom-.*|window.*|show-.*|.*(fullscreen|sidebar|panel|split|refresh|reload|fit).*'),
        ('Text & formatting', r'format-.*|text-.*|insert-.*|align-.*|.*(font|character|paragraph|indent|spell|tools-check|list-|table|bold|italic|underline).*'),
        ('Drawing & objects', r'draw-.*|object-.*|path-.*|transform-.*|distribute-.*|snap.*|stroke-.*|layer-.*|selection-.*|color-.*|tool[-_].*|shape.*|node-.*|.*(brush|pencil|eraser|fill|gradient|crop|rotate|flip|mirror|resize|scale).*'),
        ('Media & timeline', r'media-.*|timeline-.*|keyframe-.*|kdenlive-.*|.*(audio|video|track|clip|playlist|music|record).*'),
        ('Mail & chat', r'mail-.*|im-.*|.*(message|call|chat|contact|meeting|user|person|group|send|reply).*'),
        ('Development', r'vcs-.*|debug-.*|run-.*|.*(code|git|build|compile|breakpoint|step|merge|branch|commit|diff|terminal|script).*'),
        ('Office & science', r'gnumeric-.*|office-.*|labplot-.*|kstars-.*|kt-.*|.*(chart|plot|formula|calendar|sum|math|function|statistic|sort).*'),
        ('Photo effects', r'adjust.*|colors?-.*|.*(blur|contrast|curves|levels|grain|noise|vignett|lens|emboss|charcoal|oilpaint|pixelate|hotpixel|inpaint|exposure|tonal|channelmixer|colorfx|colorneg|colormanagement|depth\d|distortion|perspective|freerotation|bitmap-trace).*'),
        ('Science & maps', r'kstars.*|map-.*|kruler-.*|.*(grid|measure|coordinate|atmosphere|earthquake|planet).*'),
        ('Games', r'games-.*'),
        ('Diagrams & databases', r'.*(constraint|database|entity|class|association|dependency|datatype|enum|activity|junction|fork|join|node|port|choice-|history|precondition|exception|state|category|generalise|aggregation|containment|composition|object).*'),
        ('Finance', r'financial-.*|.*(budget|account|institution|percent).*'),
        ('Network & presence', r'irc-.*|presence.*|online|offline.*|.*(channel|voice|operator).*'),
        ('Help & system', r'help-.*|system-.*|dialog-.*|application.*|configure.*|settings.*|.*(lock|unlock|password|security|preferences|setup|install|update|download|upload|network|connect|search|find|filter|info|about|bug).*'),
    ],
    'emblems': [
        ('Status', r'emblem-(added|checked|error|important|information|pause|question|remove|unavailable|warning|synchronizing).*'),
        ('Locks & sharing', r'emblem-(encrypted|locked|unlocked|readonly|shared|symbolic-link|mounted|unmounted).*'),
        ('Places', r'emblem-.*'),
        ('Version control', r'vcs-.*|.*(git|svn).*'),
        ('Packages', r'package-.*'),
        ('Ratings', r'rating.*|.*star.*'),
    ],
    'settings': [],  # filled from 'preferences' below
    'preferences': [
        ('YaST', r'yast.*'),
        ('Appearance', r'.*(theme|color|font|wallpaper|icon|cursor|desktop-effects|splash|plasma|style|decoration|emoticon|screensaver|display|look).*'),
        ('Hardware', r'.*(hardware|device|keyboard|mouse|touchpad|tablet|joystick|gaming|printer|sound|audio|disk|power|energy|battery|bluetooth|camera|monitor|screen|thunderbolt|pen).*'),
        ('Network & sharing', r'.*(network|proxy|web|internet|share|sharing|remote|vpn|wifi|firewall|online|connect).*'),
        ('Input & navigation', r'.*(gesture|navigation|scroll|tabs|search|filter|text-to-speech|feedback|animations).*'),
        ('People & privacy', r'.*(user|people|account|personal|privacy|security|password|login|locale|language|region|time|clock|notification|accessibility|activities).*'),
        ('System', r'.*(system|kernel|boot|service|software|update|backup|file|kwin|session|launch|window|virtual|startup).*'),
    ],
    'status': [
        ('Network & Wi-Fi', r'network-.*|.*(wireless|wifi|wired|vpn|modem|mobile|airplane|flightmode|signal|kdeconnect).*'),
        ('Battery & power', r'battery.*|.*(power|energy|ac-adapter|brightness|charging).*'),
        ('Sound & microphone', r'audio-.*|microphone.*|mic-.*|media-.*|.*(volume|speaker|headphone).*'),
        ('Keyboard & input', r'ime-.*|input-.*|fcitx.*|keyboard.*|.*(caps|num-lock|touchpad|ibus|mouse).*'),
        ('Notifications & clock', r'notification.*|.*(clock|alarm|appointment|calendar|task-|reminder).*'),
        ('Weather & night light', r'weather-.*|redshift.*|.*(night|temperature).*'),
        ('Devices', r'printer.*|drive-.*|disk.*|camera.*|.*(device|rotation|bluetooth|usb|webcam|display|monitor).*'),
        ('App tray icons', r'.*(discord|telegram|handy|steam|dropbox|claude|vlc|remmina|toolbox|haguichi|kpackagekit|klipper|plasmavault|yakuake|nextcloud|tray|panel).*'),
        ('System & updates', r'system-.*|update.*|firewall.*|security.*|.*(software|update|lock|user|dialog|state|checkbox|mail|im-|object|data|starred|rating).*'),
    ],
    'applets': [
        ('Weather', r'weather.*'),
        ('Plasma widgets', r'org\.kde\..*|plasma.*|.*applet.*'),
        ('Settings pages', r'preferences.*'),
        ('On-screen displays', r'osd.*'),
        ('People', r'user.*'),
    ],
    'emotes': [
        ('Faces', r'face-.*'),
    ],
    'symbolic': [
        ('App categories', r'applications-.*'),
        ('States & tasks', r'state-.*|task-.*|security-.*|.*(starred|data-).*'),
        ('Calls & chat', r'call-.*|.*(chat|mail|im-).*'),
        ('Settings', r'preferences-.*'),
        ('Navigation & view', r'(pan|view|builder|drag)-.*|.*(loading|working|missing).*'),
        ('Apps', r'.*-symbolic'),
    ],
}
COMPILED = {f: [(g, re.compile(p)) for g, p in rules] for f, rules in RULES.items()}


def app_groups():
    """name -> group, from tools/app-groups.tsv."""
    groups = {}
    if APP_GROUPS_FILE.is_file():
        for line in APP_GROUPS_FILE.read_text().splitlines():
            if line and not line.startswith('#'):
                name, _, group = line.partition('\t')
                groups[name] = group
    return groups


def group_order(folder):
    """The groups of a folder in display order, 'Other' last."""
    if folder == 'apps':
        return APP_GROUPS + ['Other']
    return [g for g, _ in RULES.get(folder, [])] + ['Other']


def group_of(folder, name, apps=None):
    if folder == 'apps':
        return (apps or {}).get(name, 'Other')
    for group, rx in COMPILED.get(folder, []):
        if rx.fullmatch(name.lower()):
            return group
    return 'Other'
