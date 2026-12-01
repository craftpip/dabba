#!/usr/bin/env python3
"""Create owner-review artifacts for the Apps redraw; does not run tests.

Requires the system Python's Rsvg, Cairo and Pillow packages.
"""
import io
import json
from pathlib import Path
import cairo
import gi
from PIL import Image, ImageDraw
gi.require_version('Rsvg','2.0')
from gi.repository import Rsvg
ROOT=Path(__file__).resolve().parents[1]
PREVIEW=ROOT/'_preview'

def drawing(path):
 surface=cairo.ImageSurface(cairo.FORMAT_ARGB32,32,32)
 rect=Rsvg.Rectangle();rect.x=rect.y=0;rect.width=rect.height=32
 Rsvg.Handle.new_from_file(str(path)).render_document(cairo.Context(surface),rect)
 stream=io.BytesIO();surface.write_to_png(stream)
 return Image.open(stream).convert('RGBA')

def main():
 progress=json.loads((PREVIEW/'apps-redo-progress.json').read_text())
 report=['Icon\tChange\tBefore and after']
 for entry in progress:
  if entry['status']!='redrawn':continue
  key=entry['key'];name=key.split('/',1)[1]
  old=drawing(PREVIEW/'apps-redo-before'/f'{name}.svg')
  new=drawing(ROOT/'Pixel2000/scalable'/f'{key}.svg')
  out=Image.new('RGB',(630,510));text=ImageDraw.Draw(out)
  for row,bg in enumerate(['#ffffff','#3a6ea5','#000000']):
   for col,(label,art) in enumerate([('Before',old),('After',new)]):
    x=col*315;y=row*170;fg='black' if row==0 else 'white'
    text.rectangle((x,y,x+314,y+169),fill=bg);text.text((x+10,y+7),label,fill=fg)
    for size,dx in [(24,12),(32,66),(96,145)]:
     tile=art.resize((size,size),Image.Resampling.NEAREST)
     out.paste(tile,(x+dx,y+40),tile);text.text((x+dx,y+142),str(size)+' px',fill=fg)
  target=PREVIEW/f'fix-redo-{name}.png';out.save(target)
  report.append(f'{key}\t{entry["change"]}\t{target.relative_to(ROOT)}')
 (PREVIEW/'apps-redo-report.tsv').write_text('\n'.join(report)+'\n')
 print(f'Created {len(report)-1} before/after sheets for owner review.')
if __name__=='__main__':main()
