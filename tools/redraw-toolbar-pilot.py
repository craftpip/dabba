#!/usr/bin/env python3
"""Eight original, compact toolbar drawings for owner review.

Every grid is drawn independently. Cell sets below describe our own artwork;
no source icon geometry, raster conversion, or scaled coordinates are used.
"""
from pathlib import Path
from xml.etree import ElementTree as ET
from collections import defaultdict
import importlib.util

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('check_icons',ROOT/'tools/check-icons.py')
check=importlib.util.module_from_spec(spec);spec.loader.exec_module(check)
NAMES=('go-previous','go-next','go-up','view-refresh','edit-copy','edit-cut','edit-paste','document-save')
INK='#4d606d';BLUE='#4a8eb9';PAPER='#e1e3d8';STEEL='#a7b9bf';RED='#cb6357';GREEN='#5b9e64'


def runs(cells):
    rows=defaultdict(list)
    for x,y in cells:rows[y].append(x)
    result=[]
    for y,xs in sorted(rows.items()):
        xs=sorted(set(xs));start=last=xs[0]
        for x in xs[1:]+[999]:
            if x==last+1:last=x;continue
            w=last-start+1;result.append(f'M{start} {y}h{w}v1h-{w}z');start=last=x
    return ''.join(result)


def art(name,size):
    parts=[]
    def p(c,d):parts.append((c,check.path_cells(d)))
    def r(c,x,y,w,h):p(c,f'M{x} {y}h{w}v{h}h-{w}z')
    def outlined(c,d,edge=INK):
        cells=check.path_cells(d);rim=set(cells)
        for x,y in cells:rim.update(((x-1,y),(x+1,y),(x,y-1),(x,y+1)))
        parts.extend(((edge,rim),(c,cells)))
    def page(x,y,w,h):
        r(INK,x,y,w,h);r(PAPER,x+1,y+1,w-2,h-2)
        # One-cell corner steps; the sheet remains a quiet functional shape.
        r('#9cb8c5',x+w-4,y+1,3,3)
    if name.startswith('go-'):
        shape={32:'M15 8h1v6h10v4H16v6h-1v-2h-2v-2h-2v-2H9v-1H7v-2h2v-1h2v-2h2v-2h2z',
               22:'M10 5h1v4h7v3h-7v4h-1v-2H8v-2H6v-1H5V9h1V8h2V6h2z',
               16:'M7 4h1v3h5v2H8v3H7v-1H6v-1H5V9H4V7h1V6h1V5h1z'}[size]
        outlined(BLUE,shape)
        if name=='go-next':parts=[(c,{(size-1-x,y) for x,y in cells}) for c,cells in parts]
        if name=='go-up':parts=[(c,{(size-1-y,x) for x,y in cells}) for c,cells in parts]
    elif name=='view-refresh':
        # One open clockwise arrow and a clear centre, including small grids.
        if size==32:
            outlined(GREEN,'M12 7h8v2h3v3h2V8h1v10H16v-1h5v-4h-2v-3h-7v2H9v3H8v5h2v3h3v1h6v-1h3v-3h3v4h-2v3h-4v1h-7v-1H8v-3H6v-4H5v-6h2v-3h2V9h3z')
        elif size==22:
            outlined(GREEN,'M8 5h6v2h2v2h2V6h1v8h-8v-1h5v-3h-2V8H9v1H7v3H6v3h2v2h5v-1h3v-2h2v3h-2v2H8v-1H5v-3H4v-4h1V8h2V6h1z')
        else:
            p(INK,'M5 2h5v1h2v2h2v5H8V7h2V6H9V5H6v1H5v2H4v3h2v1h4v-1h3v2h-2v1H5v-1H3v-2H2V7h1V4h2z')
            p(GREEN,'M5 3h4v1h2v2h2V5h1v4H9V8h3V6h-2V4H6v1H4v3H3v3h2v2h5v-1h2v1h-2v1H6v-1H4v-2H3V8h1V5h1z')
    elif name=='edit-copy':
        if size==32:
            page(7,5,13,18);page(12,10,13,18)
            for y in (16,20,24):r('#6d93aa',15,y,7,1)
            r('#93a6a8',10,9,7,1);r('#93a6a8',10,13,2,1)
        elif size==22:
            page(4,3,10,14);page(9,7,10,14)
            for y in (12,15,18):r('#6d93aa',11,y,5,1)
        else:
            page(3,2,7,10);page(7,5,7,10)
            for y in (9,12):r('#6d93aa',9,y,3,1)
    elif name=='edit-paste':
        if size==32:
            r('#8f723e',7,7,17,21);r('#c8a567',8,8,15,19)
            r(INK,11,4,9,5);r(STEEL,12,5,7,3)
            page(14,13,12,16)
            for y in (19,22,25):r('#7195a7',16,y,7,1)
        elif size==22:
            r('#8f723e',4,5,13,16);r('#c8a567',5,6,11,14)
            r(INK,7,3,7,4);r(STEEL,8,4,5,2);page(10,9,10,12)
            for y in (15,18):r('#7195a7',12,y,5,1)
        else:
            r('#8f723e',3,4,10,11);r('#c8a567',4,5,8,9)
            r(INK,5,2,6,4);r(STEEL,6,3,4,2);page(8,8,6,7);r('#7195a7',10,11,2,1)
    elif name=='document-save':
        if size==32:
            p(INK,'M6 5h18v1h2v2h1v20H6z');p(BLUE,'M7 6h16v2h3v19H7z')
            r('#b9c6c7',10,6,12,8);r('#526a7b',17,7,3,5)
            r('#dce2d7',10,18,13,9)
            for y in (21,24):r('#8fa5ac',12,y,9,1)
        elif size==22:
            p(INK,'M4 3h13v1h2v2h1v15H4z');p(BLUE,'M5 4h11v2h3v14H5z')
            r('#b9c6c7',7,4,8,6);r('#526a7b',12,5,2,4)
            r('#dce2d7',7,13,10,7);r('#8fa5ac',9,15,6,1);r('#8fa5ac',9,18,6,1)
        else:
            p(INK,'M3 2h9v1h1v1h1v11H3z');p(BLUE,'M4 3h7v1h2v10H4z')
            r('#b9c6c7',5,3,5,4);r('#526a7b',8,3,1,3)
            r('#dce2d7',5,10,6,4);r('#8fa5ac',6,11,4,1)
    elif name=='edit-cut':
        if size==32:
            outlined(STEEL,'M8 6h2v2h2v2h2v2h2v2h2v2h2v2h2v3h-3v-2h-2v-2h-2v-2h-2v-2h-2v-2H9V9H8z')
            outlined(STEEL,'M23 6h2v3h-2v2h-2v2h-2v2h-2v2h-2v2h-2v2h-3v-3h2v-2h2v-2h2v-2h2v-2h2V8h3z')
            r('#647a88',15,15,3,3)
            for x in (5,20):
                p('#985347',f'M{x+2} 21h4v1h2v2h1v3h-1v2h-6v-1h-2v-5h2z')
                p(RED,f'M{x+2} 22h4v1h1v4h-1v1h-4v-1h-1v-4h1z')
                r(PAPER,x+2,24,4,2)
        elif size==22:
            outlined(STEEL,'M5 4h2v2h2v2h2v2h2v2h2v2h2v2h-3v-2h-2v-2h-2v-2H8V8H6V6H5z')
            outlined(STEEL,'M16 4h2v2h-2v2h-2v2h-2v2h-2v2H8v2H5v-2h2v-2h2v-2h2V8h2V6h3z')
            for x in (3,14):
                r('#985347',x,15,6,6);r(RED,x+1,16,4,4);r(PAPER,x+2,17,2,2)
            r('#647a88',10,10,2,2)
        else:
            p('#617b8a','M4 3h2v2h2v2h2v2h2v2h-2V9H8V7H6V5H4z M11 3h2v2h-2v2H9v2H7v2H5V9h2V7h2V5h2z')
            for x in (2,10):
                r('#985347',x,10,5,5);r(RED,x+1,11,3,3);r(PAPER,x+2,12,1,1)
    else:raise ValueError(name)
    for colour,cells in parts:
        if any(not(0<=x<size and 0<=y<size) for x,y in cells):raise ValueError((name,size,'out of bounds'))
    return parts


def main():
    for name in NAMES:
        for size,folder in ((32,'scalable'),(16,'16x16'),(22,'22x22')):
            parts=art(name,size)
            dimension=256 if size==32 else size
            text=f'<svg xmlns="http://www.w3.org/2000/svg" width="{dimension}" height="{dimension}" viewBox="0 0 {size} {size}" shape-rendering="crispEdges">\n  <title>{name}</title>\n'
            text+=''.join(f'  <path fill="{c}" d="{runs(cells)}"/>\n' for c,cells in parts)
            text+='</svg>\n'
            (ROOT/'Pixel2000'/folder/'actions'/(name+'.svg')).write_text(text)
    print('Redrew eight review icons on independently authored 32, 22 and 16 grids.')


if __name__=='__main__':main()
