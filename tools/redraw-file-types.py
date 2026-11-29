#!/usr/bin/env python3
"""Hand-authored Pixel2000 file drawings in the owner-approved standard style.

All geometry below is original whole-cell artwork, not converted source art.
The fourteen approved scalable drawings are immutable references. Native 16/24
versions use separately authored layouts, rather than scaled coordinates.
"""
from pathlib import Path
from xml.sax.saxutils import escape
import json
from file_type_art import expressive, miniature

ROOT = Path(__file__).resolve().parents[1]
THEME = ROOT / 'Pixel2000'
REFERENCES = {'text-x-generic', 'application-pdf', 'image-png', 'application-zip'}
# Approved references: keep their exact pixels during the wider rollout.
PILOT_REFERENCES = REFERENCES | {
    'text-x-markdown', 'application-msword', 'application-vnd.ms-word',
    'application-vnd.ms-word.document.macroEnabled.12',
    'application-vnd.openxmlformats-officedocument.wordprocessingml.document',
    'application-msword-template', 'application-vnd.ms-word.template.macroEnabled.12',
    'application-vnd.openxmlformats-officedocument.wordprocessingml.template',
    'application-rtf', 'text-rtf',
}
INK = '#61666b'
PAPER = '#dadcd9'
BLUE = '#577d9e'
GREEN = '#4f8960'
RED = '#c14943'
GOLD = '#d5ac58'
PURPLE = '#8865a0'
TEAL = '#418c8b'

# Clearer subject colours from the owner's follow-up review. Paper, outline,
# fold and the four approved scalable references keep their original colours.
SUBJECT_COLOURS = {
    '#577d9e': '#326fb5', '#4f8960': '#328c4e', '#c14943': '#cd493d',
    '#d5ac58': '#dfaa32', '#8865a0': '#8950ae', '#418c8b': '#208d91',
    '#c97d47': '#d87936', '#b08b3e': '#bd8b24', '#997448': '#a46b32',
    '#80a4bd': '#64a3ca', '#a4c581': '#a8cf65', '#a4cac1': '#8ecdc6',
    '#75b3a3': '#58b6a5', '#bd784b': '#cc7137', '#d99752': '#e5a143',
    '#b76d4f': '#bf583b', '#b5c482': '#b9cf66', '#ab8743': '#bf8b2e',
    '#a8c2d0': '#94c6df', '#b98753': '#c18a42', '#78a9c6': '#65a9d5',
    '#e1b74e': '#e6b333', '#91aabc': '#85b5d0', '#527a94': '#3f7fb0',
    '#b78943': '#c58a29', '#a7c7cf': '#a3d3df', '#8a7656': '#a87532',
    '#b25d79': '#bb3e67', '#d699a5': '#e292aa', '#a36d4d': '#aa653c',
    '#c19b74': '#d39a60', '#4e7fa5': '#347ab2', '#678b74': '#4a9866',
    '#bd8357': '#ce7d37', '#789eae': '#599ab7', '#a46a64': '#b65b51',
    '#6c8b75': '#4c9364', '#8774a3': '#8e5cbd', '#a77c43': '#b67e30',
    '#d6b16b': '#dfb250', '#5c8b79': '#338f75', '#a0baa4': '#79bea0',
    '#c4d0ad': '#c0d591', '#8c7258': '#9a693a', '#bba879': '#d0ad62',
    '#ae8a4d': '#bf8a32', '#b79143': '#c4942b', '#b58c43': '#c5942e',
    '#d9b86d': '#e2b64d', '#b8caa0': '#a9cf83', '#b38a42': '#c49429',
    '#e0bc63': '#e7b938', '#a7864f': '#b88a35', '#a9bfa0': '#94c387',
    '#75a9bc': '#4eadd3', '#88ab88': '#6fb06b', '#bd8045': '#d77b29',
}


def classify(name):
    n = name.lower()
    exact = {
        'application-pdf': 'pdf', 'text-x-generic': 'text',
        'android-package-archive': 'android',
        'application-vnd.android.package-archive': 'android',
        'application-zip': 'zip', 'application-x-zip-compressed': 'zip',
        'application-json': 'braces', 'application-toml': 'config',
        'application-atom+xml': 'feed', 'application-certificate': 'certificate',
        'application-dicom': 'medical', 'application-illustrator': 'vector',
        'application-msonenote': 'notebook', 'application-msoutlook': 'mail',
        'application-octet-stream': 'binary', 'application-pgp-encrypted': 'lock',
        'application-pgp-signature': 'signature', 'application-postscript': 'document',
        'application-vnd.iccprofile': 'palette', 'application-vnd.ms-infopath': 'form',
        'application-vnd.ms-publisher': 'layout', 'application-vnd.ms-works': 'document',
        'application-vnd.nokia.xml.qt.resource': 'resource',
        'application-vnd.oasis.opendocument.web-template': 'web',
        'application-x-audacity-project': 'wave', 'application-x-bittorrent': 'download',
        'application-x-blender': 'blender', 'application-x-designer': 'layout',
        'application-x-desktop': 'shortcut', 'application-x-godot-project': 'cube',
        'application-x-godot-resource': 'resource', 'application-x-godot-scene': 'scene',
        'application-x-godot-shader': 'shader', 'application-x-java': 'java',
        'application-x-kdenlive': 'video', 'application-x-kdenlivetitle': 'subtitle',
        'application-x-kexi-connectiondata': 'database',
        'application-x-kexiproject-shortcut': 'database',
        'application-x-kmymoney': 'money', 'application-x-kplato': 'timeline',
        'application-x-krita': 'paint', 'application-x-kvtml': 'translation',
        'application-x-labplot2': 'chart', 'application-x-lmdb': 'database',
        'application-x-lyx': 'document', 'application-x-marble': 'map',
        'application-x-ms-dos-executable': 'gear', 'application-x-msdownload': 'gear',
        'application-x-ms-shortcut': 'shortcut', 'application-x-openvpn-profile': 'shield',
        'application-x-partial-download': 'download', 'application-x-pem-key': 'key',
        'application-x-plasma': 'config', 'application-x-python-bytecode': 'python',
        'application-x-root': 'chart', 'application-x-sharedlib': 'binary',
        'application-x-skg': 'money', 'application-x-skgc': 'money',
        'application-x-smb-workgroup': 'network', 'application-x-srt': 'subtitle',
        'application-x-theme': 'palette', 'application-x-trash': 'trash',
        'application-x-zerosize': 'empty', 'application-xmind': 'network',
        'image-vnd.djvu': 'book', 'image-x-ico': 'palette',
        'text-calendar': 'calendar', 'text-dockerfile': 'docker',
        'text-html': 'web', 'text-css': 'webcode', 'text-x-sass': 'webcode',
        'text-rust': 'gear', 'text-x-apport': 'bug', 'text-x-authors': 'contact',
        'text-x-changelog': 'log', 'text-x-cmake': 'tools',
        'text-x-generic': 'text', 'text-x-hex': 'binary',
        'text-x-install': 'package', 'text-x-markdown': 'markdown',
        'text-x-nfo': 'text', 'text-x-patch': 'patch', 'text-x-python': 'python',
        'text-x-r': 'chart', 'text-x-rpm-spec': 'package', 'text-x-script': 'terminal',
        'text-x-tex': 'formula', 'text-x-texinfo': 'book', 'text-x-typst': 'document',
        'text-troff': 'document', 'text-wiki': 'markdown', 'text-xml': 'code',
        'text-vnd.abc': 'music', 'x-content-audio-player': 'music',
        'x-kde-nsplugin-generated': 'resource', 'x-media-podcast': 'podcast',
        'x-office-address-book': 'addressbook', 'x-office-calendar': 'calendar',
        'x-office-contact': 'contact', 'x-office-document': 'document',
        'x-office-drawing': 'drawing', 'x-office-presentation': 'slide',
        'x-office-spreadsheet': 'sheet',
    }
    if n in exact:
        return exact[n]
    if n.startswith('audio-') or n == 'application-ogg':
        return 'piano' if 'midi' in n else 'wave' if any(s in n for s in ('flac', 'wav')) else 'music'
    if n.startswith('video-') or 'shockwave-flash' in n:
        return 'video'
    if n.startswith('message-'):
        return 'news' if n.endswith('news') else 'mail'
    if n.startswith('image-'):
        if any(s in n for s in ('svg', 'dgn', 'dwg', 'qpicture')): return 'vector'
        if 'adobe-dng' in n: return 'camera'
        if any(s in n for s in ('psd', 'xcf')): return 'layers'
        if 'gif' in n: return 'animation'
        return 'picture'
    if 'pkpass' in n: return 'ticket'
    if 'font-' in n: return 'font'
    if any(s in n for s in ('cd-image', 'apple-diskimage', 'macbinary', '-cda')) or n in {'virtualbox-hdd','virtualbox-vdi','virtualbox-vmdk'}: return 'disc'
    if any(s in n for s in ('epub', 'fictionbook', '-chm', '-bzdvi', 'troff-man')): return 'book'
    if 'java-archive' in n: return 'java'
    if any(s in n for s in ('7z-compressed', '-bzip', '-gzip', '-lzma', '-lzop', '-tarz', '-tzo', '-ace', '-arj', '-arc', '-compressed-tar', '-gzpostscript')): return 'compressed'
    if n == 'application-x-rar': return 'rar'
    if n in {'application-x-tar', 'application-x-ar'}: return 'parcel'
    if any(s in n for s in ('package-archive', 'flatpak', 'appimage', 'vnd.snap')) or n in {'package-x-generic', 'application-x-deb', 'application-x-rpm', 'virtualbox-ova', 'virtualbox-ovf', 'virtualbox-vbox-extpack'}: return 'package'
    if 'sql' in n or any(s in n for s in ('database', 'ms-access', 'sun.xml.base')): return 'database'
    if any(s in n for s in ('ms-excel', 'spreadsheet', 'sun.xml.calc', 'apple.numbers')) or n in {'text-csv','text-tab-separated-values'}: return 'sheet'
    if any(s in n for s in ('ms-powerpoint', 'presentation', 'sun.xml.impress', 'apple.keynote')): return 'slide'
    if any(s in n for s in ('ms-visio', 'vnd.visio')): return 'diagram'
    if 'opendocument.chart' in n: return 'chart'
    if any(s in n for s in ('opendocument.formula', 'sun.xml.math')): return 'formula'
    if any(s in n for s in ('opendocument.graphics', 'sun.xml.draw', '-wmf')): return 'drawing'
    if any(s in n for s in ('msword', 'ms-word', 'wordprocessingml', 'opendocument.text', 'sun.xml.writer', 'apple.pages')) or n in {'application-rtf','text-rtf'}: return 'document'
    if any(s in n for s in ('gettext', '-xliff')) or n == 'text-x-po': return 'translation'
    if n == 'application-x-ruby': return 'ruby'
    if n in {'virtualbox-vbox'}: return 'config'
    if n.startswith('text-') or n in {'application-x-gdscript','application-x-java','application-x-javascript','application-x-m4','application-x-perl','application-x-php','application-xhtml+xml'}: return 'code'
    raise ValueError('Unclassified MIME drawing: '+name)


def artwork(kind, size=32, template=False):
    parts=[]
    def path(c,d): parts.append((c,d))
    def rect(c,x,y,w,h): path(c,f'M{x} {y}h{w}v{h}h-{w}z')
    accent = {'sheet': GREEN, 'database': TEAL, 'slide':'#c97d47','drawing':'#b08b3e','formula':PURPLE,
              'music':PURPLE,'wave':TEAL,'video':BLUE,'font':PURPLE,'book':'#997448','document':BLUE}.get(kind,BLUE)
    paper = '#d8b46d' if kind in {'zip','compressed','rar','parcel','package'} else PAPER
    if size == 32:
        path(INK,'M7 4h13v1h1v1h1v1h1v1h1v1h1v1h1v18H7z')
        path(paper,'M8 5h12v6h5v16H8z')
        path('#b39562' if paper != PAPER else '#aeb1b0','M20 5h1v1h1v1h1v1h1v1h1v1h-5z')
        if kind == 'empty': pass
        elif kind == 'pdf':
            path(RED,'M17 8h3v1h1v4h-1v3h-1v2h2v-1h3v1h1v2h-1v1h-4v-1h-2v-1h-2v2h-1v2h-2v1h-2v-1H9v-2h1v-2h2v-1h2v-2h1v-3h1V9h1z')
            path(paper,'M18 10h1v3h-1z M11 21h2v1h-1v1h-1z M21 19h2v1h-2z')
        elif kind in {'download','shortcut'}:
            if kind == 'download':
                path(BLUE,'M14 11h5v8h4v2h-2v2h-2v2h-5v-2h-2v-2h-2v-2h4z')
                rect(INK,10,26,13,1)
            else:
                path(BLUE,'M14 12h9v9h-3v-4h-4v2h-2v4h-4v-6h2v-2h2z')
        elif kind == 'markdown':
            rect(BLUE,10,10,10,2)
            for y,w in [(15,10),(19,8),(23,10)]:
                rect(BLUE,10,y,2,2);rect('#668a9d',14,y,w-2,1)
            rect('#3c6c4d',14,24,7,1)
        elif kind == 'form':
            rect(BLUE,10,10,9,2)
            for y in [15,20]:
                rect('#7a919c',10,y,4,4);rect(paper,11,y+1,2,2)
                rect(BLUE,16,y+1,7,1)
            path(GREEN,'M10 16h2v1h1v-3h2v4h-2v1h-2v-1h-1z')
        elif kind in {'layout','news'}:
            rect(BLUE,10,10,10,2);rect('#69a9cd',10,14,6,6)
            path(GREEN,'M10 18h2v-2h2v2h2v2h-6z')
            for y in [14,17,20]:rect(BLUE,18,y,5,1)
            for y in [23,25]:rect(BLUE,10,y,13,1)
        elif kind in {'text','document','log'}:
            rect(accent,10,10,8,2 if kind=='document' else 1)
            for y,w in [(14,12),(17,10),(20,12),(23,9)]: rect(accent,10,y,w,1)
            if kind=='log': rect(GOLD,10,14,2,1);rect(RED,10,20,2,1)
        elif kind=='sheet':
            rect(GREEN,10,12,13,13)
            for y in [15,19,23]:
                for x,w in [(11,3),(15,3),(19,3)]:rect('#d3e2c7',x,y,w,1)
            for y in [16,20]:
                for x in [14,18]:rect('#d3e2c7',x,y,1,3)
            rect('#a4c581',11,13,11,1)
        elif kind=='slide':
            rect('#bd784b',10,12,13,10);rect('#ece2cd',11,13,11,8)
            rect('#d99752',12,18,2,2);rect('#b76d4f',15,16,2,4);rect('#d99752',18,14,2,6)
            rect(INK,16,22,2,3);rect(INK,12,25,10,1)
        elif kind=='database':
            path(TEAL,'M12 11h9v1h2v11h-2v2h-9v-1h-2V12h2z')
            rect('#a4cac1',12,12,9,2);rect('#256a6b',11,16,11,1);rect('#256a6b',11,21,11,1)
            rect('#75b3a3',12,23,9,1)
        elif kind in {'chart','money','timeline'}:
            rect(INK,10,12,1,13);rect(INK,10,24,13,1)
            if kind=='chart':
                rect(BLUE,12,19,2,5);rect(GREEN,16,15,2,9);rect(GOLD,20,12,2,12)
            elif kind=='money':
                rect('#287a49',10,12,9,13);rect('#a5c99a',11,14,7,10)
                for y in [16,19,22]:rect('#43865b',12,y,5,1)
                path('#9b7927','M18 17h4v1h2v7h-2v1h-4v-1h-2v-7h2z')
                path('#e2b745','M18 19h4v4h-4z');rect('#a47b23',19,19,2,4)
            else:
                rect(BLUE,12,14,6,2);rect(GREEN,15,18,7,2);rect(GOLD,18,22,4,2)
        elif kind in {'drawing','paint','vector','diagram','scene','network','resource'}:
            if kind == 'network':
                rect(INK,15,15,2,7);rect(INK,11,21,11,1)
                for x,y in [(13,11),(9,20),(19,20)]:
                    rect('#506f89',x,y,6,5);rect('#84bfd9',x+1,y+1,4,2);rect(INK,x+2,y+5,2,1)
            elif kind == 'diagram':
                rect(GREEN,13,11,8,3);rect(INK,16,14,1,4)
                path(BLUE,'M15 16h3v1h2v3h-2v1h-3v-1h-2v-3h2z')
                rect(INK,10,19,3,1);rect(INK,20,19,3,1)
                rect(INK,10,19,1,5);rect(INK,22,19,1,5)
                rect('#cf8b3d',9,23,6,3);rect('#cf8b3d',19,23,6,3)
            elif kind == 'scene':
                rect('#8cb7cd',10,12,13,12);rect('#548c59',10,22,13,3)
                path('#bd8650','M13 18h2v-2h2v2h2v5h-6z')
                rect('#e4b64b',20,14,2,2);rect('#c7d8b6',15,20,2,3)
            elif kind=='resource':
                rect(BLUE,10,12,5,5);rect(GOLD,18,12,5,5);rect(GREEN,14,20,5,5)
            elif kind=='vector':
                rect(BLUE,10,23,13,1);rect(BLUE,10,21,1,3);rect(BLUE,22,21,1,3)
                rect('#407fac',9,22,3,3);rect('#407fac',21,22,3,3)
                path('#b7832c','M17 11h3v2h2v2h2v3h-2v2h-2v2h-3v-2h-2v-2h-2v-3h2v-2h2z')
                rect(paper,17,15,3,3);rect(INK,18,18,1,4)
            elif kind == 'paint':
                for c,x,y in [(RED,10,12),(GOLD,13,12),(GREEN,10,15)]:rect(c,x,y,2,2)
                path('#3f7bb0','M21 11h3v3h-2v2h-2v2h-2v2h-3v-3h2v-2h2v-2h2z')
                path('#c29b55','M14 18h4v3h-2v2h-3v-3h1z')
                path('#4e5862','M12 21h4v3h-1v2h-5v-2h2z')
            else:
                rect('#5f9dbd',10,13,4,12)
                for y in [15,18,21]:rect(paper,10,y,2,1)
                path('#d7a235','M21 11h3v3h-2v2h-2v2h-2v2h-2v2h-3v-3h2v-2h2v-2h2v-2h2z')
                rect('#b5614d',21,11,3,2);rect('#515b61',12,22,3,2)
        elif kind in {'picture','animation','layers','camera','palette','shader'}:
            if kind == 'shader':
                path('#70529a','M14 12h6v1h2v2h2v7h-2v2h-2v1h-6v-1h-2v-2h-2v-7h2v-2h2z')
                path('#4a8cbb','M12 15h5v8h-3v-1h-2z')
                path('#d08a45','M17 13h3v2h2v3h-5z')
                path('#ab60a7','M18 18h5v4h-3v2h-2z')
            elif kind=='palette':
                for c,x,y in [(BLUE,10,12),(RED,17,12),(GREEN,10,19),(GOLD,17,19)]:rect(c,x,y,6,6)
            elif kind=='camera':
                rect(INK,10,14,13,9);rect(INK,13,12,6,2);rect('#91aabc',14,16,5,5);rect('#527a94',15,17,3,3)
            elif kind == 'animation':
                rect('#60829e',9,12,11,10);rect('#9bc4d2',10,13,9,8)
                rect('#5d7194',12,15,12,11);rect('#a6cad4',13,16,10,9)
                path('#d1a33b','M16 17h2v1h2v1h2v2h-2v1h-2v1h-2z')
            elif kind == 'layers':
                rect('#8a5ca3',10,19,14,7);rect('#d4d8d2',11,20,12,5)
                rect('#56946c',9,15,14,7);rect('#b8d0a0',10,16,12,5)
                rect('#527fa7',10,11,13,7);rect('#9bc7db',11,12,11,5)
                path(GREEN,'M11 16h2v-2h2v2h2v-1h2v2h-8z')
            else:
                rect('#78a9c6',10,12,13,11)
                rect('#e1b74e',12,14,3,3)
                path(GREEN,'M10 21h2v-2h2v-2h2v2h2v2h2v-2h2v2h1v3H10z')
        elif kind in {'code','braces','webcode','web','config','gear','bug','ruby','java','python','docker','tools','terminal','patch','binary'}:
            if kind in {'code','webcode'}:
                path(BLUE,'M13 12h2v2h-2v2h-2v2h2v2h2v2h-2v-2h-2v-2H9v-2h2v-2h2z M19 12h2v2h2v2h2v2h-2v2h-2v2h-2v-2h2v-2h2v-2h-2v-2h-2z')
                rect(GOLD if kind=='code' else GREEN,16,23,5,2)
            elif kind=='braces':
                path('#b78943','M12 12h3v2h-2v3h-2v2h2v3h2v2h-3v-1h-1v-3H9v-3h2v-4h1z M19 12h3v1h1v4h2v3h-2v3h-1v1h-3v-2h2v-3h2v-2h-2v-3h-2z')
                rect(GOLD,16,17,2,3)
            elif kind=='web':
                path(BLUE,'M13 12h7v1h2v2h1v7h-2v2h-2v1h-6v-1h-2v-2h-1v-7h1v-2h2z')
                rect('#a7c7cf',11,17,11,2);rect('#a7c7cf',15,13,2,11)
                rect(GREEN,18,14,3,3);rect(GREEN,12,20,3,3)
            elif kind == 'tools':
                path('#6a8c9a','M19 11h4v2h-2v2h2v-2h2v4h-2v2h-3v2h-2v2h-2v2h-3v-3h2v-2h2v-2h2v-3h-1v-3h1z')
                path('#cd8736','M10 12h2v2h2v2h2v2h2v2h2v4h-3v-2h-2v-2h-2v-2h-2v-2H9v-3h1z')
            elif kind == 'bug':
                for y in [15,19,23]:rect(INK,9,y,4,1);rect(INK,20,y,4,1)
                rect(INK,14,11,5,4)
                path('#bd4e43','M13 14h7v2h2v7h-2v2h-7v-2h-2v-7h2z')
                rect(INK,16,14,1,11)
                for x,y in [(13,16),(18,17),(13,21),(18,22)]:rect('#6d423e',x,y,2,2)
            elif kind in {'config','gear'}:
                path('#8a7656' if kind=='gear' else BLUE,'M14 12h5v2h3v3h2v5h-2v3h-3v2h-5v-2h-3v-3H9v-5h2v-3h3z')
                rect(paper,14,17,5,5);rect(INK,15,18,3,3)
                if kind=='bug':rect(RED,15,18,3,3)
            elif kind=='ruby':
                path('#b25d79','M12 13h9v2h2v4h-2v2h-2v2h-2v2h-2v-2h-2v-2h-2v-2h-1v-4h2z')
                path('#d699a5','M13 14h5v2h-2v3h-3z')
            elif kind=='java':
                rect('#a36d4d',11,17,9,7);rect('#a36d4d',20,18,3,4);rect(paper,20,19,2,2)
                rect('#c19b74',11,17,9,2);rect(INK,10,25,13,1)
                path(RED,'M14 10h2v3h-1v2h-2v-3h1z M18 11h2v3h-1v2h-2v-3h1z')
            elif kind=='python':
                path('#4e7fa5','M13 11h7v2h2v5h-7v3h-4v-2H9v-5h4z')
                path('#d5ac58','M15 16h7v-2h2v7h-3v4h-7v-2h-2v-4h3z')
                rect(paper,16,12,1,1);rect(paper,18,23,1,1)
            elif kind=='docker':
                rect(BLUE,10,18,13,5);rect(BLUE,12,23,8,2);rect(BLUE,23,16,2,3)
                for x,y in [(11,15),(15,15),(19,15),(15,12)]:rect('#78a9c6',x,y,3,2)
                rect(paper,20,19,1,1)
            elif kind=='terminal':
                rect('#515c65',10,13,13,11)
                path('#d2d9cf','M12 15h2v1h2v2h-2v1h-2v-2h1v-1h-1z M17 20h4v2h-4z')
            elif kind=='patch':
                rect(GREEN,12,12,2,6);rect(GREEN,10,14,6,2);rect(RED,17,21,6,2)
                rect(INK,10,23,6,1)
            else:
                rect(INK,12,14,9,10);rect('#678b74',14,16,5,6)
                for y in [15,19,23]:rect(INK,10,y,2,1);rect(INK,21,y,2,1)
                rect(INK,14,12,1,2);rect(INK,18,12,1,2)
        elif kind in {'music','wave','piano','podcast','video','subtitle'}:
            if kind == 'podcast':
                path('#8d5caf','M15 11h4v1h1v9h-1v1h-4v-1h-1v-9h1z')
                rect('#b6a0cc',16,13,2,5)
                path('#537c9e','M11 17h2v5h2v1h4v-1h2v-5h2v6h-2v2h-3v1h-2v-1h-3v-2h-2z')
                rect(INK,16,25,2,2);rect(INK,13,26,8,1)
            elif kind=='music':
                path(PURPLE,'M14 12h9v3h-2v8h-2v2h-4v-2h-1v-2h5v-6h-3v8h-2v2h-4v-2H9v-2h5z')
                rect('#bd8357',16,12,5,2)
            elif kind=='wave':
                path(TEAL,'M10 17h2v-3h2v6h2V11h2v12h2v-7h2v3h2v2h-4v4h-4v-3h-4v-3h-2z')
            elif kind=='piano':
                rect(INK,10,13,13,11)
                for x in [11,14,17,20]:rect('#e2dfd2',x,14,2,9)
                for x in [12,15,21]:rect(INK,x,14,2,5)
            else:
                rect(INK,9,12,15,13);rect('#789eae',11,14,11,9)
                for y in [13,17,21]:rect('#ccd3cd',9,y,1,2);rect('#ccd3cd',23,y,1,2)
                if kind=='subtitle':rect('#e2dfd2',12,17,8,1);rect('#e2dfd2',12,20,8,1)
                else:path('#e1b74e','M14 15h2v1h2v1h2v2h-2v1h-2v1h-2z')
        elif kind in {'zip','compressed','rar','parcel','package'}:
            if kind in {'zip','compressed'}:
                rect('#967545',13,8,7,18)
                for x,y in [(14,8),(17,10),(14,12),(17,20),(14,22),(17,24)]:rect('#e6ce91',x,y,2,2)
                path('#5b5d5d','M15 12h3v1h1v2h1v6h-7v-6h1v-2h1z')
                path('#b6bfc1','M15 14h3v1h1v5h-5v-5h1z');rect('#64635b',15,16,3,2)
                if kind=='compressed':rect('#ae894e',10,12,2,12)
            elif kind=='rar':
                rect('#a46a64',10,12,13,4);rect('#6c8b75',10,17,13,4);rect('#8774a3',10,22,13,4)
                rect('#b99a5b',15,12,3,14);rect(INK,14,17,5,5);rect('#b99a5b',15,18,3,3)
            else:
                path('#a77c43','M10 14h13v11H10z');rect('#d6b16b',11,15,11,9)
                rect('#947047',15,14,3,11);rect('#947047',10,18,13,2)
                if kind=='package':rect('#e1cea3',19,21,3,2)
        elif kind in {'disc','cube'}:
            if kind=='disc':
                path('#8996a4','M13 12h7v1h2v2h2v7h-2v2h-2v1h-7v-1h-2v-2H9v-7h2v-2h2z')
                path('#bac2c4','M13 14h7v1h2v6h-2v2h-7v-2h-2v-6h2z');rect(BLUE,15,17,4,4);rect(paper,16,18,2,2)
            else:
                path('#476b7e','M15 11h3v1h3v2h3v10h-3v2h-3v1h-3v-1h-3v-2H9V14h3v-2h3z')
                path('#56b49b','M10 15h2v1h3v2h1v7h-1v-1h-3v-2h-2z')
                path('#528db7','M17 18h2v-2h3v-1h1v8h-3v2h-3z')
                path('#9bcebb','M15 12h3v2h3v1h-3v2h-3v-1h-3v-2h3z')
        elif kind in {'book','notebook','addressbook'}:
            rect('#8c7258' if kind=='book' else BLUE,10,11,13,15)
            rect('#d6d4c5',13,12,9,13);rect('#bba879',11,12,2,13)
            if kind=='addressbook':rect(RED,21,12,2,5)
            else:rect(RED,19,12,2,7)
            for y in [16,19,22]:rect('#8b8f89',15,y,5,1)
        elif kind in {'mail','contact','calendar','ticket'}:
            if kind=='mail':
                rect(BLUE,10,14,13,10);rect('#b6c6c6',11,15,11,8)
                path(BLUE,'M11 15h2v2h2v2h3v-2h2v-2h2v2h-2v2h-2v2h-3v-2h-2v-2h-2z')
            elif kind=='contact':
                rect(BLUE,14,11,5,6);rect(BLUE,12,18,9,7);rect(BLUE,10,21,13,4)
            elif kind=='calendar':
                rect(INK,10,12,13,13);rect(RED,11,13,11,3);rect('#e4ddcc',11,16,11,8)
                for y in [18,21]:
                    for x in [12,16,20]:rect(BLUE,x,y,2,2)
                rect(GOLD,16,21,2,2)
            else:
                rect('#ae8a4d',10,13,13,12);rect('#d8c99f',11,14,11,10)
                rect(BLUE,12,16,4,5);rect('#a77c43',18,16,3,1);rect('#a77c43',18,19,3,1)
        elif kind in {'certificate','signature','key','lock','shield'}:
            if kind=='key':
                path('#b79143','M11 12h6v2h2v5h-2v2h-2v4h-3v-6h-1v-2H9v-3h2z')
                rect(paper,12,14,3,3);rect('#b79143',15,22,4,2)
            elif kind=='lock':
                path('#6e7f8d','M13 11h7v1h2v7h-3v-6h-5v6h-3v-7h2z')
                rect('#b58c43',10,17,13,9);rect('#d9b86d',12,19,9,5);rect(INK,15,20,3,4)
            elif kind=='shield':
                path(GREEN,'M11 12h11v8h-1v2h-2v2h-2v2h-1v-1h-2v-2h-2v-2h-1z')
                rect('#b8caa0',15,14,3,8)
            elif kind=='certificate':
                for y,w in [(11,9),(14,11)]:rect(BLUE,10,y,w,1)
                path('#b38a42','M14 17h6v1h2v5h-2v2h-6v-2h-2v-5h2z')
                rect('#e0bc63',15,19,4,4);rect(RED,14,24,2,3);rect(RED,19,24,2,3)
            else:
                path(BLUE,'M10 19h2v-2h2v-3h2v7h2v-3h2v3h3v2h-5v-1h-3v-3h-1v3h-2v1h-2z')
                rect('#a7864f',10,25,13,1)
        elif kind=='font':
            path(PURPLE,'M14 12h5v2h2v3h1v7h-3v-4h-5v4h-3v-7h1v-3h2z')
            rect(paper,15,15,3,3)
        elif kind=='formula':
            path(PURPLE,'M11 12h12v3h-7v1h2v2h2v2h-2v2h-2v1h7v3H11v-3h2v-2h2v-2h-2v-2h-2z')
        elif kind=='medical':
            rect(RED,14,12,5,13);rect(RED,10,16,13,5)
        elif kind=='map':
            rect('#a9bfa0',10,12,13,13)
            path('#75a9bc','M16 12h3v3h-2v3h3v3h-2v4h-3v-5h2v-1h-3v-5h2z')
        elif kind=='translation':
            rect(BLUE,10,12,9,7);rect(BLUE,11,19,2,2);rect('#88ab88',15,18,9,7);rect('#88ab88',21,25,2,1)
            rect('#d4d9c9',12,14,5,1);rect('#d4d9c9',17,21,5,1)
        elif kind=='feed':
            rect('#bd8045',10,22,3,3)
            path('#bd8045','M10 16h6v2h2v7h-3v-5h-2v-1h-3z M10 11h8v2h3v3h2v9h-3v-8h-1v-2h-3v-1h-6z')
        elif kind=='trash':
            rect('#8c9395',12,14,10,11);rect(INK,11,12,12,2);rect(INK,14,10,6,2)
            for x in [14,18]:rect('#c5c8bd',x,16,2,7)
        else: raise ValueError(kind)
        if template:
            rect('#b29459',21,24,3,3)
    else:
        # Native-size file silhouettes and symbols, authored for each grid.
        if size==16:
            path(INK,'M4 2h6v1h1v1h1v1h1v9H4z');path(paper,'M5 3h5v3h2v7H5z');path('#aeb1b0','M10 3h1v1h1v1h-2z')
            x,y,w,h=6,7,5,5
        elif size==24:
            path(INK,'M5 3h10v1h1v1h1v1h1v1h1v14H5z');path(paper,'M6 4h9v4h3v12H6z');path('#aeb1b0','M15 4h1v1h1v1h1v1h-3z')
            x,y,w,h=8,10,8,8
        else: raise ValueError(size)
        # These miniature symbols deliberately omit details from the 32 grid.
        if kind in {'sheet','calendar','form'}:
            rect(GREEN if kind=='sheet' else RED,x,y,w,h)
            if size==16:rect('#d5dec9',x+1,y+1,1,3);rect('#d5dec9',x+3,y+1,1,3);rect('#d5dec9',x+1,y+2,3,1)
            else:
                for yy in [y+2,y+5]:rect('#d5dec9',x+1,yy,w-2,1)
                for xx in [x+2,x+5]:rect('#d5dec9',xx,y+1,1,h-2)
        elif kind=='database':
            rect(TEAL,x,y,w,h);rect('#8eb9ac',x+1,y+1,w-2,1);rect('#286663',x,y+h//2,w,1)
        elif kind=='slide':
            rect('#bd784b',x,y,w,h-1);rect('#e4d9bc',x+1,y+1,w-2,h-3);rect(INK,x+w//2,y+h-1,1,1)
        elif kind in {'drawing','paint','vector'}:
            rect(BLUE,x,y,2,h)
            path('#d7a235','M10 7h2v2h-1v1h-1v1H8v-2h1V8h1z' if size==16 else 'M14 10h3v2h-1v2h-2v2h-2v2h-2v-3h2v-2h2z')
            rect(INK,x+2,y+h-1,2,1)
        elif kind == 'diagram':
            if size==16:
                rect(INK,8,8,1,4);rect(INK,6,10,5,1)
                rect(BLUE,7,7,3,2);rect(GREEN,6,11,2,2);rect(GOLD,10,11,2,2)
            else:
                rect(INK,11,12,1,6);rect(INK,8,15,9,1)
                rect(BLUE,10,10,4,3);rect(GREEN,8,16,3,3);rect(GOLD,14,16,3,3)
        elif kind in {'chart','timeline','money'}:
            rect(accent,x,y+2,2,h-2);rect(GOLD,x+3,y,2,h)
            if size==24:rect(GREEN,x+6,y+3,2,h-3)
        elif kind in {'zip','compressed'}:
            rect('#967545',x+1,y-1,w-2,h+2)
            if size==16:
                rect('#dfc486',x+2,y-1,1,1);rect('#dfc486',x+1,y,1,1);rect('#565b5b',x+1,y+1,3,3);rect('#b6bfc1',x+2,y+2,1,1);rect('#dfc486',x+2,y+4,1,1)
            else:
                rect('#dfc486',x+2,y-1,2,2);rect('#dfc486',x+4,y+1,2,2);rect('#565b5b',x+1,y+2,6,5);rect('#b6bfc1',x+2,y+3,4,3);rect('#565b5b',x+3,y+4,2,1);rect('#dfc486',x+2,y+7,2,2)
        elif kind in {'layout','news'}:
            rect(BLUE,x,y,w,1);rect('#69a9cd',x,y+2,2 if size==16 else 3,h-2)
            for yy in range(y+2,y+h,2):rect(BLUE,x+(3 if size==16 else 5),yy,2 if size==16 else 3,1)
        elif kind in {'document','text','markdown','log','empty'}:
            if kind!='empty':
                for yy in range(y,y+h,2):rect(accent,x,yy,w-(1 if yy==y else 0),1)
        elif kind in {'disc','cube'}:
            rect('#8b9daa',x,y,w,h);rect(paper,x+2,y+2,1 if size==16 else 3,1 if size==16 else 3)
        elif kind in {'font','formula'}:
            path(PURPLE, 'M6 7h5v1H8v1h2v1H8v1h3v1H6v-2h1V9H6z' if size==16 else 'M8 10h8v2h-4v1h2v2h-2v1h4v2H8v-2h2v-2H8z')
        elif kind in {'book','notebook','addressbook'}:
            rect('#96754e',x,y,w,h);rect('#ddd8c5',x+2,y,w-2,h);rect(RED,x+w-2,y,1,3)
        elif kind=='pdf':
            path(RED,'M8 6h2v3h2v2H9v-1H8v2H6v-2h1V8h1z' if size==16 else 'M12 8h2v5h2v1h2v2h-4v-1h-2v2h-2v1H8v-2h2v-2h1v-3h1z')
        elif kind in {'picture','animation','layers','camera'}:
            rect('#78a9c6',x,y,w,h);rect('#e1b74e',x+1,y+1,1 if size==16 else 2,1 if size==16 else 2)
            path(GREEN,'M6 11h1V9h2v1h2v2H6z' if size==16 else 'M8 16h2v-3h2v2h2v-1h2v4H8z')
        else:
            # No current native-size file uses an unimplemented miniature.
            raise ValueError(f'Native {size} symbol not authored: {kind}')
    return [(SUBJECT_COLOURS.get(colour, colour), data) for colour, data in parts]


def svg(name, kind, size=32):
    template = any(s in name.lower() for s in ('template', 'addin', 'stencil'))
    # Dedicated application cues do not use the earlier generic subjects.
    legacy_kind = {'android': 'package', 'blender': 'cube'}.get(kind, kind)
    parts = (expressive(kind, name, artwork(legacy_kind, 32, False)) if size == 32
             else miniature(kind, name, size))
    dimensions=256 if size==32 else size
    rows=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{dimensions}" height="{dimensions}" viewBox="0 0 {size} {size}" shape-rendering="crispEdges">',f'  <title>{escape(name)}</title>']
    rows += [f'  <path fill="{c}" d="{d}"/>' for c,d in parts]
    return '\n'.join(rows)+'\n</svg>\n'


def main():
    files=[p for p in sorted(THEME.glob('*/mimetypes/*.svg')) if not p.is_symlink()]
    plan=[]
    for path in files:
        size=32 if path.parts[-3]=='scalable' else int(path.parts[-3].split('x')[0])
        kind=classify(path.stem)
        plan.append((path,kind,size))
        if not (size==32 and path.stem in PILOT_REFERENCES):
            svg(path.stem,kind,size)  # Validate every layout before touching any drawing.
    report=[]
    for path,kind,size in plan:
        keep=size==32 and path.stem in PILOT_REFERENCES
        if not keep:path.write_text(svg(path.stem,kind,size))
        report.append({'file':str(path.relative_to(ROOT)),'symbol':kind,'grid':size,
                       'protected_reference':keep, 'pilot_under_review':False,
                       'approved_reference':keep})
    (ROOT/'_preview/approved-file-type-redo-symbols.json').write_text(json.dumps(report,indent=2)+'\n')
    protected=sum(size==32 and path.stem in PILOT_REFERENCES for path,kind,size in plan)
    print(f'{len(plan)} drawings: {protected} approved references protected; {len(plan)-protected} redrawn.')


if __name__=='__main__':main()
