"""Original expressive file symbols; whole-cell geometry, never scaled artwork.

The quiet folded sheet is behind the subject. Familiar object silhouettes may
cross its left and bottom edges. Small grids have independently drawn symbols.
"""
import re

INK = '#61666b'
PAPER = '#dedfd7'
BLUE = '#347ab9'
GREEN = '#389353'
RED = '#cc4c40'
GOLD = '#dfac38'
PURPLE = '#9260bd'
TEAL = '#27959a'


def shift(data, dx, dy):
    """Move original whole-cell paths; relative lengths are never rescaled."""
    def move(match):
        command, operands = match.groups()
        values = [int(v) for v in re.findall(r'-?\d+', operands)]
        if command == 'M':
            return f'M{values[0]+dx} {values[1]+dy}'
        if command == 'H':
            return f'H{values[0]+dx}'
        if command == 'V':
            return f'V{values[0]+dy}'
        return command + operands
    return re.sub(r'([MhvHVz])([^MhvHVz]*)', move, data)


def expressive(kind, name, legacy):
    template = any(s in name.lower() for s in ('template', 'addin', 'stencil'))
    parts = []
    def p(c, d): parts.append((c, d))
    def r(c, x, y, w, h): p(c, f'M{x} {y}h{w}v{h}h-{w}z')
    archive = kind in {'zip', 'compressed', 'rar', 'parcel', 'package'}
    paper = '#dcb66b' if archive else PAPER
    if template:
        p('#89949a', 'M10 4h11v1h1v1h1v1h1v1h1v1h1v17H10z')
        p('#c5d0d5', 'M11 5h10v5h4v15H11z')
        p(INK, 'M7 6h13v1h1v1h1v1h1v1h1v1h1v1h1v16H7z')
        p(paper, 'M8 7h12v6h5v14H8z')
        p('#b3b9b7', 'M20 7h1v1h1v1h1v1h1v1h1v1h-5z')
    else:
        p(INK, 'M7 4h13v1h1v1h1v1h1v1h1v1h1v1h1v18H7z')
        p(paper, 'M8 5h12v6h5v16H8z')
        p('#b79761' if archive else '#b3b9b7', 'M20 5h1v1h1v1h1v1h1v1h1v1h-5z')
    if kind == 'empty':
        # A blank file must remain blank.
        return parts
    # Writing visible above the subject makes even tool/project icons read as files.
    if not archive:
        r('#7e99a7', 10, 10 if not template else 12, 8, 1)
        r('#9cabb0', 17, 13 if not template else 15, 6, 1)

    if kind == 'android':
        # Android's antennae and robot body identify an installable APK.
        p('#3f7046','M7 13h2v2h2v1h7v-1h2v-2h2v2h-2v2h2v2h1v9h-4v2h-3v-2h-4v2H9v-2H5v-9h1v-2h2v-2H7z')
        p('#88b958','M9 17h10v1h2v3H7v-3h2z M7 23h14v4h-4v2h-1v-2h-5v2h-1v-2H7z')
        r('#e2e8c4',10,19,2,1);r('#e2e8c4',17,19,2,1)
        r('#73a14d',4,23,2,5);r('#73a14d',22,23,2,5)
    elif kind == 'blender':
        # Original stepped swirl and eye, with Blender's orange/blue identity.
        p('#bd702e','M5 13h5v2h4v2h7v1h3v2h2v6h-2v2h-3v1H10v-1H7v-2H5v-5h3v-1H4v-3h8v-1H8v-1H5z')
        p('#e6943d','M8 18h13v1h3v2h1v4h-2v2H10v-1H8v-2H6v-2h4v-2H8z')
        p('#dce6de','M13 19h6v1h3v5h-3v2h-6v-2h-2v-5h2z')
        r('#3c85b2',13,21,7,4);r('#72b7d5',14,21,3,1)
    elif kind == 'sheet':
        r('#296b43', 4, 16, 20, 13);r('#65ad75', 5, 17, 18, 11)
        r('#dce8d1', 5, 17, 18, 2)
        for y in (20, 24): r('#dce8d1', 5, y, 18, 1)
        for x in (10, 16): r('#dce8d1', x, 19, 1, 9)
        # A selected cell plus a small chart distinguish spreadsheets from calendars.
        r('#e4c858', 17, 25, 5, 2)
        r('#347ab9', 6, 25, 2, 2);r('#347ab9', 8, 23, 1, 4)
    elif kind == 'slide':
        r('#964b30', 4, 15, 22, 12);r('#f0dfc1', 5, 16, 20, 10)
        r('#dc8540', 7, 22, 3, 3);r('#bc5241', 11, 20, 3, 5);r('#e4b047', 15, 18, 3, 7)
        r('#a86941', 20, 18, 3, 1);r('#a86941', 20, 21, 3, 1)
        r('#665e59', 13, 27, 3, 2);r('#665e59', 9, 29, 11, 1)
    elif kind == 'database':
        p('#276b76', 'M8 14h12v1h3v2h1v10h-1v1h-3v1H8v-1H5v-1H4V17h1v-2h3z')
        p(TEAL, 'M5 18h18v8h-3v2H8v-1H5z')
        p('#8bd1c9', 'M8 15h12v1h2v2h-2v1H8v-1H6v-2h2z')
        p('#276b76', 'M5 21h3v1h12v-1h3v2h-3v1H8v-1H5z')
        r('#a3dad0', 7, 20, 2, 1);r('#a3dad0', 7, 25, 2, 1)
    elif kind in {'picture', 'layers', 'animation', 'camera'}:
        if kind == 'layers':
            r('#76518e', 6, 12, 20, 13);r('#c5b5db', 7, 13, 18, 11)
            r('#50845d', 5, 14, 20, 13);r('#a5c991', 6, 15, 18, 11)
        if kind == 'camera':
            r('#526777', 4, 19, 21, 10);r('#526777', 8, 16, 10, 3)
            r('#8daab9', 5, 20, 19, 8);r('#e9c65b', 6, 21, 3, 2)
            p('#405569', 'M13 20h5v1h2v5h-2v1h-5v-1h-2v-5h2z')
            r('#65b7d5', 13, 22, 5, 3);r('#c4e0e2', 14, 22, 2, 1)
        else:
            r('#4b6672', 4, 16, 23, 13);r('#e0e5df', 5, 17, 21, 11)
            r('#69b2d5', 6, 18, 19, 8);r('#edbc49', 8, 19, 3, 3)
            p('#639c57', 'M6 24h2v-2h2v-2h3v2h2v2h2v-2h2v-2h2v2h2v2h2v2H6z')
            p('#34765c', 'M6 25h5v-2h3v1h3v-2h3v2h5v2H6z')
            if kind == 'animation':
                p('#7656a0', 'M18 12h6v1h2v5h-2v1h-6v-1h-2v-5h2z')
                p('#f0d772', 'M20 13h1v1h2v1h1v1h-1v1h-3z')
    elif kind in {'video', 'subtitle'}:
        r('#3f5367', 4, 15, 23, 14);r('#679bc0', 7, 17, 17, 10)
        for y in (16, 20, 24):
            r('#d3d9d5', 5, y, 1, 2);r('#d3d9d5', 25, y, 1, 2)
        if kind == 'video':
            p('#f1c35a', 'M12 18h2v1h2v1h2v1h2v2h-2v1h-2v1h-2v1h-2z')
        else:
            r('#e4e9df', 9, 20, 13, 2);r('#e4e9df', 11, 24, 9, 2)
    elif kind == 'music':
        p('#59416f', 'M12 13h12v13h-2v2h-6v-1h-1v-4h5v-6h-5v9h-2v2H7v-1H5v-3h2v-1h5z')
        p(PURPLE, 'M13 14h10v11h-2v2h-5v-3h5v-9h-7v10h-2v2H7v-2h6z')
        r('#c198dc', 14, 14, 8, 2)
    elif kind == 'wave':
        r('#71919a', 4, 21, 23, 1)
        p('#267a81', 'M5 20h2v-3h2v8H7v-3H5z M10 15h3v13h-3z M14 12h3v17h-3z M18 17h3v9h-3z M22 19h3v5h-3z')
        r('#69c2b0', 15, 15, 1, 11);r('#69c2b0', 11, 18, 1, 7)
    elif kind == 'piano':
        r('#454d60', 4, 17, 23, 12)
        for x in (5, 9, 13, 17, 21): r('#eee9d6', x, 18, 3, 10)
        for x in (7, 11, 19, 23): r('#454d60', x, 18, 2, 6)
    elif kind == 'podcast':
        p('#64437c', 'M11 12h6v1h2v10h-2v1h-6v-1H9V13h2z')
        r(PURPLE, 10, 14, 8, 8);r('#c9a9e0', 12, 14, 2, 6)
        p('#3c779d', 'M6 19h2v5h3v2h6v-2h3v-5h2v6h-3v3h-4v1h-3v-1H9v-2H6z')
        r('#566778', 11, 29, 7, 1)
        p(GOLD, 'M23 14h2v2h2v6h-2v-5h-2z')
    elif kind in {'document', 'text', 'log', 'layout', 'news', 'form'}:
        for y, w in ((15, 12), (18, 10), (21, 12), (24, 8)): r(BLUE, 10, y, w, 1)
        if kind in {'layout', 'news'}:
            r('#569bc1', 4, 17, 11, 12);r('#9bcbdb', 5, 18, 9, 10)
            p(GREEN, 'M5 25h2v-2h2v-2h2v2h3v5H5z');r(GOLD, 6, 19, 3, 3)
        elif kind == 'form':
            r('#397650', 4, 20, 8, 9);r('#dce4cb', 5, 21, 6, 7)
            p(GREEN, 'M5 24h2v1h1v-3h2v5H7v-1H5z')
        elif kind == 'log':
            for y,c in ((17, GREEN), (21, GOLD), (25, RED)):
                r(c, 4, y, 4, 2);r(c, 9, y, 9, 2)
        else:
            # Original diagonal fountain pen, intentionally different from TXT's pencil.
            p('#365d7e', 'M20 13h4v3h-2v2h-2v2h-2v2h-2v2h-2v2h-3v-3h2v-2h2v-2h2v-2h2v-2h1z')
            p('#5d9bc3', 'M20 15h2v1h-2v2h-2v2h-2v2h-2v-2h2v-2h2v-2h2z')
            p('#a67d32', 'M9 24h5v2h-2v2H9v1H5v-2h2v-2h2z');r('#e6c768', 9, 25, 2, 2)
    elif kind in {'zip', 'compressed'}:
        r('#947246', 13, 8, 8, 19)
        for x,y in ((14,8),(17,10),(14,12),(17,21),(14,23),(17,25)): r('#ead394',x,y,2,2)
        r('#56616a', 13, 14, 8, 5);r('#aebfc5', 14, 15, 6, 3)
        p('#53616b', 'M12 17h5v3h-2v2h-2v2h-2v3H9v2H4v-5h2v-2h2v-2h2v-2h2z')
        p('#b3c5cb', 'M12 19h3v1h-2v2h-2v2H9v3H6v-2h2v-2h2v-2h2z')
        p('#53616b', 'M8 24h3v2H8z')
        if kind == 'compressed': r('#9f783b', 23, 13, 1, 12)
    elif kind in {'package', 'parcel', 'rar'}:
        if kind == 'rar':
            for c,y in ((PURPLE,16),(GREEN,20),(RED,24)):
                r('#5c565c',4,y,21,5);r(c,5,y+1,19,3)
            r('#94703b',12,16,4,13);r('#edcc7c',13,17,2,11)
            r('#596369',11,21,6,5);r('#dfb968',12,22,4,3)
        else:
            p('#876333', 'M9 15h11v1h3v1h3v10h-3v1h-3v1H9v-1H6v-1H4V17h2v-1h3z')
            p('#d5a14f', 'M5 19h9v9H9v-1H6v-1H5z')
            p('#e9bc68', 'M15 19h10v7h-3v1h-3v1h-4z')
            p('#f0d38f', 'M9 16h11v1h3v1h-8v1h-1v-1H6v-1h3z')
            r('#a9783b',13,19,3,9)
            if kind == 'package':r('#f1e2b7',18,22,5,3);r('#6d7971',19,23,3,1)
    elif kind in {'code','webcode','braces','terminal'}:
        if kind == 'terminal':
            r('#435767',4,17,22,12);r('#34454f',5,18,20,10)
            p('#b6dba5','M7 20h2v1h2v2H9v1H7v-2h1v-1H7z');r('#b6dba5',13,25,7,2)
        elif kind == 'braces':
            p('#a77928','M8 16h5v2h-3v3H8v3h2v3h3v2H8v-1H6v-4H4v-3h2v-4h2z M19 16h5v1h1v4h2v3h-2v4h-1v1h-5v-2h3v-3h2v-3h-2v-3h-3z')
            r(GOLD,14,21,3,4)
        else:
            p('#356f9e','M11 16h3v2h-2v2h-2v2H8v1h2v2h2v2h2v2h-3v-2H9v-2H7v-2H5v-2h2v-2h2v-2h2z M20 16h3v2h2v2h2v3h-2v2h-2v2h-3v-2h2v-2h2v-2h-2v-2h-2z')
            p(GREEN if kind=='webcode' else GOLD,'M17 17h2v3h-1v3h-1v3h-2v-3h1v-3h1z')
    elif kind in {'web','network','diagram'}:
        if kind == 'web':
            p('#376e99','M10 13h8v1h3v2h2v3h1v5h-1v2h-2v2h-3v1h-8v-1H7v-2H5v-2H4v-5h1v-3h2v-2h3z')
            p('#70b5d2','M10 15h8v1h2v2h2v6h-2v2h-2v1h-8v-1H8v-2H6v-6h2v-2h2z')
            r('#357da1',5,20,18,2);r('#357da1',12,14,3,14)
            r(GREEN,7,18,4,2);r(GREEN,16,23,4,3)
        else:
            r('#6a7a84',14,18,2,8);r('#6a7a84',7,24,17,2)
            r('#6a7a84',7,24,2,4);r('#6a7a84',22,24,2,4)
            for x,y,c in ((10,14,BLUE),(4,24,GREEN),(19,24,GOLD)):
                r('#526576',x,y,9,5);r(c,x+1,y+1,7,3)
            if kind=='network':
                for x,y in ((10,14),(4,24),(19,24)):
                    r('#add8e3',x+1,y+1,7,2)
    elif kind in {'paint','drawing','vector'}:
        if kind == 'paint':
            for c,x,y in ((RED,8,15),(GOLD,12,15),(GREEN,8,19)):
                r(c,x,y,3,3)
            p('#376e9b','M22 13h4v4h-2v2h-2v2h-2v2h-2v2h-4v-4h2v-2h2v-2h2v-2h2z')
            p('#6da5c5','M23 15h1v2h-2v2h-2v2h-2v-2h2v-2h2z')
            p('#bf8b49','M12 22h6v3h-2v2h-5v-3h1z')
            p('#455969','M9 25h7v2h-2v2H5v-2h4z')
        elif kind == 'drawing':
            r('#3b779f',4,15,6,14);r('#78b5c9',5,16,4,12)
            for y in (18,22,26):r('#d7e2d6',5,y,2,1)
            p('#a8782b','M22 13h4v4h-2v2h-2v2h-2v2h-2v2h-2v2h-4v-4h2v-2h2v-2h2v-2h2v-2h2z')
            p(GOLD,'M23 14h2v2h-2v2h-2v2h-2v2h-2v2h-2v-2h2v-2h2v-2h2v-2h2z')
            p('#506472','M11 25h4v2h-2v2H9v-2h2z')
        else:
            r(BLUE,5,26,21,1);r(BLUE,5,23,1,4);r(BLUE,25,23,1,4)
            r('#4d8fb8',4,25,3,3);r('#4d8fb8',24,25,3,3)
            p('#9a7132','M13 13h5v2h2v2h2v5h-2v2h-2v3h-5v-3h-2v-2H9v-5h2v-2h2z')
            p('#dfb44f','M14 15h3v2h2v5h-2v3h-3v-3h-2v-5h2z')
            r('#526472',14,18,3,3);r('#526472',15,21,1,5)
    elif kind in {'book','notebook','addressbook'}:
        r('#5a6c7a' if kind!='book' else '#785e40',4,15,21,14)
        r('#4687b1' if kind!='book' else '#b08249',5,16,4,12)
        r('#e2ddc8',9,16,15,12);r('#c3bea9',10,27,13,1)
        for y in (18,21,24):r('#87949b',12,y,9,1)
        r(RED,20,16,2,8)
        if kind=='addressbook':
            r(BLUE,12,18,4,4);r(BLUE,10,23,8,3);r(GOLD,24,18,2,4)
        elif kind=='notebook':
            for y in (17,21,25):r('#bcc6c2',4,y,3,1)
    elif kind in {'mail','calendar','contact','ticket'}:
        if kind=='mail':
            r('#52758e',4,17,23,12);r('#d6e2df',5,18,21,10)
            p(BLUE,'M5 18h3v2h3v2h3v1h3v-1h3v-2h3v-2h3v2h-2v2h-3v2h-3v1h-5v-1h-3v-2H7v-2H5z')
        elif kind=='calendar':
            r('#65767e',4,15,22,14);r('#e0e3d4',5,16,20,12);r(RED,5,16,20,4)
            for y in (22,25):
                for x in (7,12,17,22):r(BLUE,x,y,2,2)
            r(GOLD,12,25,2,2);r('#7f8d8c',8,13,2,5);r('#7f8d8c',20,13,2,5)
        elif kind=='contact':
            p('#326f9b','M11 14h7v1h2v6h-2v1h-7v-1H9v-6h2z M10 23h9v1h3v2h2v3H5v-3h2v-2h3z')
            r('#7fb6d2',11,16,3,4)
        else:
            p('#9e792e','M6 16h19v2h2v3h-2v3h2v3h-2v2H6v-2H4v-3h2v-3H4v-3h2z')
            r('#e4c878',7,17,17,11)
            for y in (18,22,26):r('#a57a39',18,y,1,2)
            p(BLUE,'M10 19h3v2h2v3h-2v2h-3v-2H8v-3h2z')
    elif kind in {'lock','shield','certificate','key'}:
        if kind=='lock':
            p('#536e80','M9 13h9v1h2v2h1v6h-3v-6h-2v-1h-5v1H9v6H6v-6h1v-2h2z')
            r('#a67832',4,21,20,8);r('#dfb653',5,22,18,6)
            r('#655938',12,23,4,3);r('#655938',13,26,2,2)
        elif kind=='key':
            p('#9c752c','M7 14h8v1h2v2h1v6h-2v2h-3v4H9v-4H7v-1H5v-2H4v-5h1v-2h2z')
            p('#e6bb4d','M8 16h6v1h2v4h-2v2h-2v5h-2v-5H8v-1H6v-5h2z')
            r('#737c75',9,18,4,3);r('#9c752c',12,25,8,2);r('#9c752c',17,27,3,2)
        elif kind=='shield':
            p('#38664b','M4 15h21v8h-1v2h-2v2h-3v1h-3v1h-3v-1h-3v-1H7v-2H5v-2H4z')
            p(GREEN,'M6 17h17v5h-1v2h-2v2h-4v1h-3v-1h-3v-2H8v-2H6z')
            p('#c4dda3','M9 20h3v2h2v-2h2v-2h3v3h-2v2h-2v2h-3v-2H9z')
        else:
            p('#a47d2f','M10 17h7v1h3v2h2v5h-2v2h-3v1h-7v-1H7v-2H5v-5h2v-2h3z')
            p('#eac466','M10 19h7v1h3v4h-3v2h-7v-2H7v-4h3z')
            r(RED,7,26,4,4);r(RED,17,26,4,4)
    elif kind in {'config','gear','binary','bug'}:
        if kind == 'binary':
            r('#4c626b',7,16,15,11);r('#6fa083',9,18,11,7)
            for y in (17,21,25):r('#677c82',4,y,3,2);r('#677c82',22,y,3,2)
            for x in (9,14,19):r('#677c82',x,14,2,2);r('#677c82',x,27,2,2)
            r('#b2cba0',11,20,7,3)
        elif kind == 'bug':
            for y in (18,22,26):r('#52626b',4,y,5,2);r('#52626b',21,y,5,2)
            r('#52626b',11,13,8,4)
            p('#9c443a','M10 16h10v2h3v8h-3v3H10v-3H7v-8h3z')
            p('#d95d49','M11 18h8v1h2v6h-2v2h-8v-2H9v-6h2z')
            r('#61494b',14,17,2,11);r('#61494b',10,20,2,2);r('#61494b',18,24,2,2)
        else:
            edge='#856b3d' if kind=='gear' else '#3d6591'
            fill='#c29b54' if kind=='gear' else '#6a9ec8'
            p(edge,'M11 13h7v3h4v4h3v7h-3v2h-4v1h-7v-1H7v-2H4v-7h3v-4h4z')
            p(fill,'M12 15h5v3h4v3h2v5h-3v2H9v-2H6v-5h3v-3h3z')
            r('#d7dfd8',10,20,9,6);r('#526574',12,21,5,4)
    elif kind in {'download','shortcut','feed'}:
        if kind=='download':
            p('#315f8d','M10 13h8v9h7v2h-3v2h-3v2h-3v1h-5v-1H8v-2H5v-2H4v-2h6z')
            p('#5799cd','M12 15h4v9h6v1h-4v2h-5v-2H9v-1h3z')
            r('#657985',5,29,20,1)
        elif kind=='shortcut':
            p('#3a6f9c','M12 15h12v12h-4v-5h-4v2h-3v2h-2v3H5v-7h3v-3h4z')
            p('#76aad0','M13 17h9v7h-1v-4h-6v2h-3v2h-3v3H7v-3h3v-3h3z')
        else:
            r('#cf7932',4,25,4,4)
            p('#cf7932','M4 18h7v2h4v3h2v6h-4v-5h-2v-2H4z M4 12h10v2h5v3h3v4h2v8h-4v-7h-2v-3h-3v-2h-4v-1H4z')
    elif kind in {'font','formula'}:
        if kind=='font':
            p('#74528d','M10 14h8v2h2v4h2v9h-4v-5h-8v5H6v-9h2v-4h2z')
            r('#a987c8',10,20,8,2);r(PAPER,12,17,4,5)
        else:
            p('#7c519e','M5 14h20v4H12v1h3v2h3v2h-3v2h-3v1h13v3H5v-4h3v-2h3v-1H8v-2H5z')
    elif kind in {'chart','timeline','money'}:
        r('#61757e',5,15,1,14);r('#61757e',5,28,21,1)
        if kind=='chart':
            r(BLUE,8,22,4,6);r(GREEN,14,18,4,10);r(GOLD,20,14,4,14)
        elif kind=='timeline':
            r(BLUE,7,16,10,3);r(GREEN,11,21,12,3);r(GOLD,17,26,8,2)
        else:
            r('#367750',4,15,15,13);r('#9dcb91',5,16,13,11)
            for y in (18,21,24):r('#4b9765',7,y,9,1)
            p('#a2792d','M17 20h7v1h2v6h-2v2h-7v-2h-2v-6h2z')
            r('#e8be4b',17,22,7,4);r('#ad852b',20,22,2,4)
    else:
        # Keep the already distinctive original subject, move it in front of
        # the paper, and keep every cell intact. No downsampling or auto-tracing.
        subject=legacy[3:]
        points=[]
        for _,data in subject:
            x=y=0
            for cmd,args in re.findall(r'([MhvHVz])([^MhvHVz]*)',data):
                v=[int(n) for n in re.findall(r'-?\d+',args)]
                if cmd=='M':x,y=v
                elif cmd=='h':x+=v[0]
                elif cmd=='v':y+=v[0]
                elif cmd=='H':x=v[0]
                elif cmd=='V':y=v[0]
                points.append((x,y))
        dx=5-min(x for x,y in points)
        dy=min(2,29-max(y for x,y in points))
        for colour,data in subject:p(colour,shift(data,dx,dy))
    return parts


def miniature(kind, name, size):
    """Independent 16/24-cell drawings; never shrink the 32-cell artwork."""
    parts=[]
    def p(c,d):parts.append((c,d))
    def r(c,x,y,w,h):p(c,f'M{x} {y}h{w}v{h}h-{w}z')
    archive=kind=='zip';paper='#dcb66b' if archive else PAPER
    template=any(s in name.lower() for s in ('template','addin','stencil'))
    word=any(s in name.lower() for s in ('msword','ms-word','wordprocessingml')) or name in {'application-rtf','text-rtf'}
    if size==16:
        if template:r('#8e9aa0',6,2,7,11)
        p(INK,'M4 2h6v1h1v1h1v1h1v9H4z');p(paper,'M5 3h5v3h2v7H5z');p('#b3b9b7','M10 3h1v1h1v1h-2z')
        if kind=='sheet':
            r('#34764b',2,8,11,6);r('#c9dfb8',3,9,9,1);r('#c9dfb8',3,12,9,1);r('#c9dfb8',6,10,1,4);r('#c9dfb8',10,10,1,4)
        elif kind=='slide':
            r('#a85e37',2,8,11,6);r('#e8dfc7',3,9,9,4);r(RED,4,11,2,2);r(GOLD,7,10,2,3);r(INK,6,14,3,1)
        elif kind=='database':
            p('#286b72','M4 8h6v1h2v5h-2v1H4v-1H2V9h2z');r(TEAL,3,10,8,3);r('#91cec1',4,9,6,1);r('#286b72',3,12,8,1)
        elif kind=='zip':
            r('#947246',7,6,3,7)
            for x,y in ((7,6),(9,7),(7,8),(9,12)):r('#ead394',x,y,1,1)
            p('#53616b','M6 9h3v2H7v2H5v2H2v-3h2v-2h2z');r('#b3c5cb',3,13,2,1);r('#b3c5cb',5,11,2,1)
        elif kind=='document':
            r('#7e99a7',6,7,5,1)
            if word:
                rows=['11000000011','11000000011','11000100011','11001110011','11011111011','11111011111','01110001110']
                for yy,row in enumerate(rows):
                    for xx,pixel in enumerate(row):
                        if pixel=='1':r('#3179b6',2+xx,8+yy,1,1)
            else:
                r(BLUE,6,9,5,1);p('#a77b2e','M10 8h3v2h-2v2H9v2H6v-2h2v-2h2z');r('#526473',4,14,3,1)
        elif kind in {'drawing','diagram'}:
            if kind=='drawing':
                r(BLUE,2,9,3,6);p(GOLD,'M11 8h2v2h-2v2H9v2H6v-2h2v-2h3z')
            else:
                r(INK,4,10,7,1);r(INK,7,9,1,4);r(BLUE,5,8,5,2);r(GREEN,2,12,4,3);r(GOLD,9,12,4,3)
        elif kind=='formula':
            p(PURPLE,'M3 8h10v2H7v1h2v1H7v1h6v2H3v-2h2v-1H4v-1H3z')
        elif kind=='layout':
            r(BLUE,2,9,5,6);r('#7dbbd0',3,10,3,4);r(GREEN,3,13,3,1);r(BLUE,9,10,3,1);r(BLUE,9,12,3,1)
        else:raise ValueError(('native16',kind))
    elif size==24:
        if template:r('#8e9aa0',8,3,11,17)
        p(INK,'M5 3h10v1h1v1h1v1h1v1h1v14H5z');p(paper,'M6 4h9v4h3v12H6z');p('#b3b9b7','M15 4h1v1h1v1h1v1h-3z')
        if kind=='sheet':
            r('#34764b',3,11,16,11);r('#6cad76',4,12,14,9)
            for y in (12,15,18):r('#d8e4c9',4,y,14,1)
            for x in (8,13):r('#d8e4c9',x,13,1,8)
            r(GOLD,14,19,3,2)
        elif kind=='slide':
            r('#a85e37',3,11,17,10);r('#e8dfc7',4,12,15,8)
            r(GOLD,6,16,2,3);r(RED,10,14,2,5);r('#d48d43',14,13,2,6);r(INK,10,21,3,1);r(INK,7,22,9,1)
        elif kind=='database':
            p('#286b72','M6 10h9v1h3v2h1v7h-1v1h-3v1H6v-1H3v-1H2v-7h1v-2h3z')
            r(TEAL,3,13,15,7);r('#8fcdc1',5,11,11,2);r('#286b72',3,15,15,1);r('#286b72',3,19,15,1)
        elif kind=='zip':
            r('#947246',10,7,5,13)
            for x,y in ((10,7),(13,9),(10,11),(13,17),(10,19)):r('#ead394',x,y,2,1)
            p('#53616b','M9 12h5v3h-2v2h-2v2H8v3H3v-4h2v-2h2v-2h2z')
            p('#b3c5cb','M10 14h2v1h-2v2H8v2H6v1H5v-2h2v-2h2v-1h1z')
        elif kind=='document':
            r('#7e99a7',8,10,8,1);r('#7e99a7',10,13,7,1)
            if word:
                rows=['1110000000111','1110000000111','1110001000111','1110011100111','1110111110111','1110110110111','0111110111110','0111100011110','0011100011100']
                for yy,row in enumerate(rows):
                    for xx,pixel in enumerate(row):
                        if pixel=='1':r('#3179b6',3+xx,14+yy,1,1)
            else:
                r(BLUE,9,16,8,1);p('#a77b2e','M16 11h3v3h-2v2h-2v2h-2v2H9v-3h2v-2h2v-2h3z');r('#e2bb56',16,12,2,2);r('#526473',6,21,4,1)
        elif kind=='drawing':
            r('#3d7ca0',3,11,4,11)
            for y in (13,17,20):r('#c9dfd5',4,y,2,1)
            p(GOLD,'M17 10h3v3h-2v2h-2v2h-2v2h-2v2H8v-3h2v-2h2v-2h2v-2h3z');r('#526473',7,21,3,2)
        elif kind=='diagram':
            r(INK,10,13,2,7);r(INK,5,18,12,1);r(BLUE,7,11,8,4);r(GREEN,2,19,7,3);r(GOLD,14,19,7,3)
        elif kind=='formula':
            p(PURPLE,'M4 11h15v3H10v1h2v2h-2v2h9v3H4v-3h2v-2h2v-1H6v-2H4z')
        elif kind=='layout':
            r(BLUE,3,12,9,10);r('#7dbbd0',4,13,7,8);r(GREEN,4,18,7,3);r(GOLD,5,14,2,2)
            for y in (13,16,19):r(BLUE,14,y,4,1)
        else:raise ValueError(('native24',kind))
    else:raise ValueError(size)
    return parts
