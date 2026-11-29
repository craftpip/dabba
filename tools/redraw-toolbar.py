#!/usr/bin/env python3
"""Apply the approved toolbar treatment to the existing original pixel art.

Rework familiar controls with independently authored native-grid layouts.
For specialised actions, retain their meaningful geometry and edit their
existing pixels: flatten rectangular bevels and harmonise colour roles. Never
scale, trace, or substitute a generic badge for a specialised action.
"""
from pathlib import Path
from collections import Counter, defaultdict
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape
import importlib.util
import json
import argparse
import io
import subprocess
import tarfile

ROOT=Path(__file__).resolve().parents[1]
def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
pilot=module('toolbar_pilot',ROOT/'tools/redraw-toolbar-pilot.py')
check=pilot.check
INK=pilot.INK;BLUE=pilot.BLUE;PAPER=pilot.PAPER;STEEL=pilot.STEEL
GREEN=pilot.GREEN;RED=pilot.RED;GOLD='#c8a567';DARKGOLD='#8f723e'
PROTECTED=set(pilot.NAMES)
# Colours carry roles, rather than top/left highlights and bottom/right shadows.
PALETTE={
 '#202633':INK,'#253244':INK,'#171b22':INK,'#141a26':INK,
 '#2d3a4c':'#526a7b','#16324f':'#526a7b','#385e88':'#526a7b',
 '#293e53':'#526a7b','#373d45':'#526a7b','#386385':'#526a7b',
 '#43516a':'#657b8a','#6d7b88':'#8fa5ac','#697582':'#8fa5ac',
 '#95a7ad':STEEL,'#8e9eaa':STEEL,'#899ca5':STEEL,'#a5afb9':STEEL,
 '#b0bdc3':'#b9c6c7','#d8e0e4':'#d0d9d4','#d6e0e0':'#d0d9d4',
 '#cfd8dc':'#d0d9d4','#dbe6e1':PAPER,'#d4dfdd':PAPER,
 '#ffffff':PAPER,'#faf2dc':PAPER,'#faf4e2':PAPER,'#f7faf3':PAPER,
 '#fff8e9':PAPER,'#fffaf0':PAPER,'#f4f5e5':PAPER,
 '#428bb8':BLUE,'#2a5ca8':BLUE,'#3a6ea5':BLUE,
 '#6e9ee0':'#82b6cf','#a5d2e8':'#a9cbd7','#81b9df':'#82b6cf',
 '#a6b6c4':'#9cb8c5','#cfdef0':'#c0d4d8','#c5e4f6':'#c0d4d8',
 '#4c9a3c':GREEN,'#51885c':GREEN,'#7cc46a':'#a6c38e',
 '#a7d391':'#a6c38e','#daeed6':'#c4d7b4',
 '#d8443e':RED,'#aa424a':RED,'#e68a82':'#df9c8c','#f4a29e':'#df9c8c',
 '#8a2b2b':'#985347','#722c3e':'#985347','#ffb5a4':'#df9c8c',
 '#e8c33a':'#d5b655','#eed28a':'#dfc68d','#e2bf86':'#dfc68d',
 '#b9804e':GOLD,'#a4793f':DARKGOLD,'#b8902a':'#b8974e',
 '#fff1b0':'#dfc68d','#c9922e':'#c4a05b','#e07b2a':'#d38b50',
 '#e9c480':'#dfc68d','#ede0b9':'#dfd4b1','#f4c1a9':'#ddb798',
 '#d08b4d':'#c89b65','#866a9f':'#9476b0','#9c55ab':'#9476b0',
 '#c78ad3':'#b29bc8','#c5b3db':'#c1b4d1','#bea7cd':'#c1b4d1',
 '#3fa7a0':'#539f9b','#86d1c9':'#a1cac2',
}
DARK={'#202633','#253244','#171b22','#141a26'}
LIGHT={'#faf2dc','#f7faf3','#ffffff','#faf4e2','#fff8e9','#fffaf0'}
SHADOW={'#385e88','#6d7b88','#697582','#b9804e','#a4793f','#2d3a4c','#16324f'}


def flatten_panels(pixels,size):
    """Edit the actual bevel cells of rectangular objects, not their content."""
    result=dict(pixels);count=0
    for y in range(size-5):
        x=0
        while x<size:
            if pixels.get((x,y)) not in DARK:x+=1;continue
            left=x
            while x<size and pixels.get((x,y)) in DARK:x+=1
            right=x-1
            if right-left<5:continue
            for bottom in range(y+5,size):
                if any(pixels.get((edge,yy)) not in DARK for edge in (left,right) for yy in range(y,bottom+1)):break
                if any(pixels.get((xx,bottom)) not in DARK for xx in range(left,right+1)):continue
                top=[(xx,y+1) for xx in range(left+1,right)]
                side=[(left+1,yy) for yy in range(y+2,bottom)]
                highlights=[q for q in top+side if pixels.get(q) in LIGHT]
                # Require a real highlight band. Paper, graph and letter pixels
                # inside other rectangles are never inferred to be decoration.
                if len(highlights)<max(3,(len(top)+len(side))*2//3):continue
                body=Counter(pixels.get((xx,yy)) for yy in range(y+2,bottom-1) for xx in range(left+2,right-1))
                body.pop(None,None)
                for c in DARK|LIGHT:body.pop(c,None)
                if not body:continue
                colour,n=body.most_common(1)[0]
                # A light paper interior with coloured text is semantic paper.
                interior=[pixels.get((xx,yy)) for yy in range(y+2,bottom-1) for xx in range(left+2,right-1)]
                if sum(c in LIGHT for c in interior)>len(interior)//3:continue
                if n<len(interior)//3:continue
                for q in highlights:result[q]=colour
                for q in ([(right-1,yy) for yy in range(y+1,bottom)]+[(xx,bottom-1) for xx in range(left+1,right)]):
                    if pixels.get(q) in SHADOW:result[q]=colour
                count+=1
                break
    return result,count


# Explicit names avoid turning app-specific or directional variants into the
# wrong generic control. All other actions retain their particular geometry.
CONTROLS={
 'go-down':'down','go-first':'first','go-last':'last','go-home':'home',
 'go-previous-rtl':'right','go-next-rtl':'left','go-top':'top','go-bottom':'bottom',
 'edit-undo':'undo','edit-redo':'redo','edit-reset':'undo',
 'edit-find':'find','system-search':'find','zoom-in':'zoom-in','zoom-out':'zoom-out',
 'list-add':'plus','list-remove':'minus','value-decrease':'minus',
 'window-close':'cross','dialog-cancel':'cross','paint-none':'cross',
 'document-new':'new','document-open':'open','document-open-folder':'open',
 'document-save-as':'save-as','document-close':'close-document',
 'document-properties':'properties','folder-new':'folder-new','folder-add':'folder-new',
 'edit-delete':'trash','trash-empty':'trash','edit-rename':'rename',
 'view-list-icons':'icons','view-list-details':'compact-view','view-list-tree':'tree',
 'view-list-text':'details','view-list-text-rtl':'details-rtl',
 'view-split-left-right':'split-lr','view-split-top-bottom':'split-tb',
 'view-preview':'preview','application-menu':'menu','configure':'configure',
 'media-playback-start':'play','media-playback-pause':'pause','media-playback-stop':'stop',
 'media-skip-forward':'skip-forward','media-skip-backward':'skip-backward',
 'media-seek-forward':'seek-forward','media-seek-backward':'seek-backward',
 'media-record':'record','media-playback-record':'record',
 'document-print':'print','document-print-preview':'print-preview',
 'system-lock-screen':'lock','system-shutdown':'power','system-reboot':'reboot',
}


def control(kind,size):
    """Independently specified component positions for all three native grids."""
    parts=[]
    def p(c,d):parts.append((c,check.path_cells(d)))
    def r(c,x,y,w,h):
        if w>0 and h>0:p(c,f'M{x} {y}h{w}v{h}h-{w}z')
    def stroke(c,a,b,width=1):
        x,y=a;xe,ye=b;dx=abs(xe-x);sx=1 if x<xe else -1;dy=-abs(ye-y);sy=1 if y<ye else -1;err=dx+dy
        while True:
            r(c,x,y,width,width)
            if (x,y)==(xe,ye):break
            e=2*err
            if e>=dy:err+=dy;x+=sx
            if e<=dx:err+=dx;y+=sy
    # These are layout choices, not scale factors for an existing image.
    l,t,w,h,th={32:(6,6,21,22,2),22:(4,4,15,15,2),16:(3,3,11,11,1)}[size]
    m=size//2
    def cross(c,x,y,d):
        stroke(c,(x,y),(x+d-th,y+d-th),th);stroke(c,(x+d-th,y),(x,y+d-th),th)
    def plus(c,x,y,d,minus=False):
        r(c,x,y+(d-th)//2,d,th)
        if not minus:r(c,x+(d-th)//2,y,th,d)
    def page():
        x,y,pw,ph={32:(9,5,15,23),22:(6,3,11,17),16:(4,2,9,12)}[size]
        r(INK,x,y,pw,ph);r(PAPER,x+1,y+1,pw-2,ph-2)
        fold={32:4,22:3,16:2}[size];r('#9cb8c5',x+pw-fold-1,y+1,fold,fold)
        for yy in ({32:(13,17,21),22:(9,12,15),16:(7,10)}[size]):r('#7195a7',x+2,yy,pw-5,1)
        return x,y,pw,ph
    def folder():
        x,y,fw,fh={32:(5,11,23,16),22:(3,8,17,12),16:(2,6,12,8)}[size]
        r(DARKGOLD,x,y-3,fw//2,4);r('#dfc68d',x+1,y-2,fw//2-2,3)
        r(DARKGOLD,x,y,fw,fh);r(GOLD,x+1,y+1,fw-2,fh-2)
        r('#dfc68d',x+2,y+4,fw-4,fh-6)
        return x,y,fw,fh
    def disk(x,y,d,outer,inner):
        # Three independently authored stepped-circle contours.
        insets={16:(3,1,1,0,0,0,1,1,3),22:(4,2,1,1,0,0,0,0,1,1,2,4),32:(5,3,2,1,1,0,0,0,0,0,0,1,1,2,3,5)}[size]
        assert len(insets)==d
        cells={(x+xx,y+yy) for yy,inset in enumerate(insets) for xx in range(inset,d-inset)}
        rim={q for q in cells if any((q[0]+dx,q[1]+dy) not in cells for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)))}
        parts.extend(((outer,cells),(inner,cells-rim)))
    if kind in {'left','right','down','first','last','top','bottom'}:
        base='go-next' if kind in {'right','last'} else 'go-up' if kind in {'top','bottom','down'} else 'go-previous'
        parts=pilot.art(base,size)
        if kind in {'down','bottom'}:parts=[(c,{(x,size-1-y) for x,y in cells}) for c,cells in parts]
        if kind in {'first','last'}:
            x=2 if kind=='first' else size-3
            r(INK,x,{32:8,22:5,16:4}[size],1,{32:16,22:11,16:8}[size])
        if kind in {'top','bottom'}:
            y=2 if kind=='top' else size-3;r(INK,{32:8,22:5,16:4}[size],y,{32:16,22:11,16:8}[size],1)
    elif kind in {'plus','minus','cross'}:
        d={32:16,22:12,16:8}[size];x=(size-d)//2;y=x
        if kind=='cross':cross(RED,x,y,d)
        else:plus(GREEN if kind=='plus' else RED,x,y,d,kind=='minus')
    elif kind in {'undo','redo','reboot'}:
        if size==32:
            p(INK,'M8 7h2v4h11v1h3v3h2v8h-2v3h-8v-3h6v-7h-3v-1H10v4H8v-2H6v-2H4v-2h2v-2h2z')
            p(GREEN if kind=='reboot' else BLUE,'M9 9h1v3h10v1h3v3h2v6h-2v3h-6v-1h6v-9h-3v-1H9v3H8v-2H6v-1h2v-2h1z')
        elif size==22:
            p(INK,'M6 5h1v3h8v1h3v3h1v6h-2v2h-6v-3h5v-5h-2v-1H7v3H6v-2H4v-2H3V9h2V7h1z')
            p(GREEN if kind=='reboot' else BLUE,'M6 8h1v1h7v1h3v2h1v5h-2v2h-4v-1h5v-7h-3v-1H6v2H5v-2H4v-1h2z')
        else:
            p(INK,'M4 3h1v3h6v1h2v2h1v4h-2v1H8v-2h4V9h-2V8H5v3H4V9H2V7h1V5h1z')
            p(GREEN if kind=='reboot' else BLUE,'M4 6h1v1h5v1h2v1h1v3h-1v1H9v-1h3V8h-2V7H4v2H3V7h1z')
        if kind=='redo':parts=[(c,{(size-1-x,y) for x,y in cells}) for c,cells in parts]
    elif kind in {'find','zoom-in','zoom-out'}:
        x,y,d={32:(6,5,16),22:(4,3,12),16:(3,2,9)}[size]
        stroke(INK,(x+d-3,y+d-3),({32:26,22:19,16:14}[size],{32:26,22:19,16:14}[size]),th+1)
        stroke('#8fa5ac',(x+d-2,y+d-2),({32:25,22:18,16:13}[size],{32:25,22:18,16:13}[size]),th)
        disk(x,y,d,INK,'#c0d4d8')
        if kind!='find':plus(BLUE,x+3,y+3,d-6,kind=='zoom-out')
    elif kind in {'new','close-document','properties','rename'}:
        x,y,pw,ph=page()
        if kind=='new':plus('#bd9747',x-4,y+ph-8,{32:10,22:8,16:6}[size])
        elif kind=='close-document':cross(RED,x-3,y+ph-{32:10,22:8,16:6}[size],{32:10,22:8,16:6}[size])
        elif kind=='properties':
            q={32:9,22:7,16:5}[size];r(BLUE,x-3,y+ph-q,q,q);r(PAPER,x-1,y+ph-q+1,th,1);r(PAPER,x-1,y+ph-q+3,th,max(1,q-4))
        else:
            stroke(DARKGOLD,(x-3,y+ph-2),(x+pw-2,y+5),th+1);stroke('#dfc68d',(x-2,y+ph-3),(x+pw-2,y+6),th)
    elif kind in {'open','folder-new'}:
        x,y,fw,fh=folder()
        if kind=='folder-new':plus(GREEN,x+fw-{32:11,22:8,16:6}[size],y+fh-{32:11,22:8,16:6}[size],{32:10,22:8,16:6}[size])
        else:
            px=x+fw//2;py=y-4;pw=fw//2-2;ph=fh-1
            r(INK,px,py,pw,ph);r(PAPER,px+1,py+1,pw-2,ph-2)
            r('#7195a7',px+2,py+3,max(1,pw-4),1)
            r(DARKGOLD,x+1,y+fh//2,fw-2,fh//2);r('#dfc68d',x+2,y+fh//2+1,fw-4,fh//2-2)
    elif kind=='save-as':
        parts=pilot.art('document-save',size)
        stroke(DARKGOLD,({32:17,22:12,16:9}[size],size-3),(size-3,{32:17,22:12,16:9}[size]),th+1)
        stroke('#dfc68d',({32:18,22:13,16:10}[size],size-4),(size-3,{32:18,22:13,16:10}[size]),th)
    elif kind in {'icons','compact-view','details','details-rtl','tree','split-lr','split-tb','preview','menu','configure'}:
        if kind=='menu':
            for y in ({32:(9,15,21),22:(6,10,14),16:(5,8,11)}[size]):r('#526a7b',l,y,w,th)
        elif kind=='configure':
            for xx,yy in zip(({32:(9,16,23),22:(6,11,16),16:(4,8,12)}[size]),({32:(12,20,9),22:(8,14,6),16:(6,10,4)}[size])):
                r('#8fa5ac',xx,t,th,h-1);r(INK,xx-2,yy,th+4,th+2);r(BLUE,xx-1,yy+1,th+2,th)
        elif kind in {'icons','compact-view','details','details-rtl'}:
            d={32:7,22:5,16:3}[size];gap={32:4,22:3,16:2}[size]
            if kind in {'icons','compact-view'}:gap={32:4,22:4,16:2}[size]
            for yy in (t,t+d+gap):
                r(INK,l,yy,d,d);r(BLUE,l+1,yy+1,d-2,d-2)
                if kind=='icons':r(INK,l+d+gap,yy,d,d);r('#9cb8c5',l+d+gap+1,yy+1,d-2,d-2)
                else:
                    length=w-d-gap-(1 if kind=='compact-view' else 0)
                    r('#7195a7',l+d+gap,yy+1,length,th);r('#8fa5ac',l+d+gap,yy+d-2,length-2,1)
            if kind=='details-rtl':parts=[(c,{(size-1-x,y) for x,y in cells}) for c,cells in parts]
        elif kind=='tree':
            tail={32:3,22:2,16:2}[size];node_width={32:7,22:4,16:4}[size]
            r('#8fa5ac',l+1,t+1,1,h-tail)
            for yy in (t+1,t+h//2,t+h-tail):
                r('#8fa5ac',l+1,yy,w//2,1);r(BLUE,l+w//2,yy-1,node_width,2)
        else:
            r(INK,l,t,w,h-2);r(PAPER,l+1,t+1,w-2,h-4)
            if kind=='split-lr':r('#7195a7',m,t+1,1,h-4)
            elif kind=='split-tb':r('#7195a7',l+1,m,w-2,1)
            else:
                r('#82b6cf',l+2,t+3,w-4,h-7);r('#d5b655',l+3,t+4,th+1,th+1)
                stroke(GREEN,(l+3,t+h-6),(m,t+h//2),th+1);stroke(GREEN,(m,t+h//2),(l+w-3,t+h-6),th+1)
    elif kind in {'play','pause','stop','skip-forward','skip-backward','seek-forward','seek-backward','record'}:
        d={32:17,22:12,16:9}[size];x=(size-d)//2;y=x
        def triangle(xx,yy,span):
            for row in range(span):
                width=1+min(row,span-1-row)*2;r(GREEN,xx,yy+row,width,1)
        if kind=='pause':
            bar={32:5,22:4,16:3}[size];r('#b8974e',x,y,bar,d);r('#b8974e',x+d-bar,y,bar,d)
        elif kind=='stop':r(RED,x,y,d,d)
        elif kind=='record':
            dd={32:16,22:12,16:9}[size];disk((size-dd)//2,(size-dd)//2,dd,'#985347',RED)
        elif kind=='play':triangle(x,y,d)
        elif kind.startswith('skip'):
            triangle(x,y,d-2);r('#526a7b',x+d-1,y,th,d-2)
        else:
            span={32:11,22:9,16:7}[size];triangle(l,t+2,span);triangle(m,t+2,span)
        if kind.endswith('backward'):parts=[(c,{(size-1-x,y) for x,y in cells}) for c,cells in parts]
    elif kind in {'print','print-preview'}:
        r(INK,l+3,t-2,w-6,h//2);r(PAPER,l+4,t-1,w-8,h//2-2)
        r(INK,l,t+h//3,w,h//2);r(STEEL,l+1,t+h//3+1,w-2,h//2-2)
        r(GREEN,l+2,t+h//3+2,th,th)
        r(INK,l+3,m,w-6,h//2);r(PAPER,l+4,m+1,w-8,h//2-2)
        r('#7195a7',l+5,m+3,max(1,w-10),1)
        if kind=='print-preview':r(BLUE,l+w-4,t+h//3+2,2,2)
    elif kind=='trash':
        x,y,bw,bh={32:(9,10,14,17),22:(6,7,10,13),16:(4,6,8,9)}[size]
        r(INK,x,y,bw,bh);r(STEEL,x+1,y+1,bw-2,bh-2)
        r(INK,x-1,y-2,bw+2,th);r(INK,x+bw//2-2,y-4,4,2)
        for xx in (x+2,x+bw-3):r(PAPER,xx,y+3,1,bh-5)
    elif kind=='lock':
        r(INK,l+4,t,w-8,h//2+2);r(STEEL,l+5,t+1,w-10,h//2)
        r(PAPER,l+7,t+3,max(1,w-14),h//2)
        r(DARKGOLD,l+1,m,w-2,h//2);r(GOLD,l+2,m+1,w-4,h//2-2)
        r(INK,m-1,m+2,2,th+2)
    elif kind=='power':
        x,y,d={32:(8,8,16),22:(5,5,12),16:(3,3,9)}[size];disk(x,y,d,'#985347',RED)
        # Open centre and break at the top leave an unambiguous power stem.
        r(PAPER,x+3,y+3,d-6,d-6);r(PAPER,m-2,y-1,4,d//2);r(RED,m-1,y-2,2,d//2+1)
    elif kind=='home':
        roof={32:'M15 5h2v2h3v3h3v3h3v3h-5v11H10V16H6v-2h3v-3h3V8h3z',22:'M10 4h2v2h3v3h3v3h-3v8H7v-8H4V9h3V6h3z',16:'M7 3h2v2h2v2h2v2h-2v5H5V9H3V7h2V5h2z'}[size]
        p(DARKGOLD,roof);r('#dfc68d',l+4,m,w-8,h//2-1);r('#7195a7',m-1,m+2,3,max(2,h//2-3))
    else:raise ValueError(kind)
    pixels={q:c for c,cells in parts for q in cells}
    if kind in {'icons','compact-view','tree'}:
        # Equal transparent margins require even extents on an even canvas.
        # The layouts above reserve whole cells for this, without scaling or
        # fractional positioning. Centre each mode independently of its ink.
        xs,ys=zip(*pixels)
        dx=(size-1-min(xs)-max(xs))//2;dy=(size-1-min(ys)-max(ys))//2
        pixels={(x+dx,y+dy):colour for (x,y),colour in pixels.items()}
    if any(not(0<=x<size and 0<=y<size) for x,y in pixels):raise ValueError((kind,size,'out of bounds'))
    return pixels


def svg(pixels,size,title,adaptive=False):
    bycolour=defaultdict(set)
    for xy,c in pixels.items():bycolour[c].add(xy)
    d=256 if size==32 else size
    rows=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{d}" height="{d}" viewBox="0 0 {size} {size}" shape-rendering="crispEdges">',f'  <title>{escape(title)}</title>']
    # All one-colour action glyphs follow panel text, including coloured
    # letter/format glyphs that were previously fixed to a dark colour.
    if adaptive:
        colour=next(iter(pixels.values()))
        role={RED:'ColorScheme-NegativeText',GREEN:'ColorScheme-PositiveText'}.get(colour,'ColorScheme-Text')
        rows.append('  <style id="current-color-scheme" type="text/css">.ColorScheme-Text { color: #ffffff; } .ColorScheme-NegativeText { color: #da4453; } .ColorScheme-PositiveText { color: #27ae60; }</style>')
        cells=set(pixels);rows.append(f'  <path class="{role}" fill="currentColor" d="{pilot.runs(cells)}"/>')
    else:
        rows.extend(f'  <path fill="{c}" d="{pilot.runs(cells)}"/>' for c,cells in bycolour.items())
    return '\n'.join(rows)+'\n</svg>\n'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-revision', help='Reapply edits to original Pixel2000 artwork at this Git revision')
    args=parser.parse_args()
    source={}
    if args.source_revision:
        data=subprocess.check_output(['git','archive','--format=tar',args.source_revision,
            'Pixel2000/scalable/actions','Pixel2000/16x16/actions','Pixel2000/22x22/actions'],cwd=ROOT)
        with tarfile.open(fileobj=io.BytesIO(data)) as archive:
            source={p.name:archive.extractfile(p).read().decode() for p in archive
                    if p.isfile() and p.name.endswith('.svg')}
    files=[p for p in sorted((ROOT/'Pixel2000').glob('*/actions/*.svg')) if not p.is_symlink()]
    plan=[]
    for path in files:
        old=source.get(str(path.relative_to(ROOT)),path.read_text());root=ET.fromstring(old)
        size=int(root.get('viewBox').split()[-1]);title=root.find(check.SVG+'title')
        keep=path.stem in PROTECTED
        if keep or root.find(check.SVG+'style') is not None:
            plan.append((path,old,{'treatment':'approved reference' if keep else 'adaptive glyph already flat','preserved':True}));continue
        if path.stem in CONTROLS:
            pixels=control(CONTROLS[path.stem],size);bevels=0;method='compact '+CONTROLS[path.stem]+' drawing'
        else:
            pixels=check.colour_cells(old);pixels,bevels=flatten_panels(pixels,size)
            pixels={xy:PALETTE.get(c,c) for xy,c in pixels.items()};method='flat colour roles; specialised subject pixels retained'
            if path.stem in {'align-horizontal-top-out','align-horizontal-bottom-out'}:
                # The earlier alignment renderer gave both axes a horizontal
                # guide. Transpose our own cells so horizontal alignment uses
                # a vertical guide; vertical alignment keeps its own drawing.
                pixels={(y,x):colour for (x,y),colour in pixels.items()}
                method='correct horizontal outside alignment guide and object direction'
        adaptive=len(set(pixels.values()))==1
        new=svg(pixels,size,title.text if title is not None else path.stem,adaptive)
        plan.append((path,new,{'treatment':method,'flattened_panels':bevels,'adaptive':adaptive,'preserved':False,
                               'changed_from_source':old != new}))
    report=[]
    for path,new,entry in plan:
        changed=path.read_text()!=new
        if changed:path.write_text(new)
        report.append({'file':str(path.relative_to(ROOT)),'changed':entry.get('changed_from_source',False),
                       'written':changed,**entry})
    (ROOT/'_preview/toolbar-redo-results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(f'{len(files)} drawings reviewed; {sum(r["changed"] for r in report)} updated; {sum(r["preserved"] for r in report)} approved/adaptive drawings preserved.')
    print(f'{sum(r.get("flattened_panels",0) for r in report)} bevelled panels flattened; {sum(r.get("adaptive",False) for r in report)} one-colour glyphs made adaptive.')


if __name__=='__main__':main()
