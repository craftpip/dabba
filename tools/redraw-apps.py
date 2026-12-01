#!/usr/bin/env python3
"""Apply the original app drawings in app_art, preserving approved references.

This writes artwork only. The owner has authorized a readability review of Apps.
"""
from pathlib import Path
import json
import xml.etree.ElementTree as ET
import app_art
ROOT=Path(__file__).resolve().parents[1]
APPS=ROOT/'Pixel2000/scalable/apps'
REFERENCES={'claude-desktop','google-chrome','medu-waveform-outlined','cs2','obsidian','start-here-kde','org.kde.neochat.tray'}

def main():
 backup=ROOT/'_preview/apps-redo-before';backup.mkdir(parents=True,exist_ok=True)
 report=[]
 for file in sorted(APPS.glob('*.svg')):
  if file.is_symlink():continue
  key=file.stem
  if key in REFERENCES:status='preserved reference'
  elif key not in app_art.ART:status='pending'
  else:
   old=backup/file.name
   if not old.exists():old.write_bytes(file.read_bytes())
   title=ET.fromstring(old.read_text()).findtext('{http://www.w3.org/2000/svg}title') or key
   file.write_text(app_art.svg(title,app_art.ART[key]));status='redrawn'
  report.append({'key':'apps/'+key,'status':status,'change':app_art.WHY.get(key,'')})
 (ROOT/'_preview/apps-redo-progress.json').write_text(json.dumps(report,indent=2)+'\n')
 lines=['# Apps redraw','',
  'Owner requested all Apps drawings in the chunky style of Claude, Chrome, MĒDU and CS2. Obsidian is an additional established reference.',
  '', 'Use broad stair steps, quiet one-cell outlines, purposeful two-cell inner marks, compact shading and recognizable app-specific silhouettes. Larger steps do not mean globally thickening all shapes.',
  '', 'Preserve existing names and aliases. Preserve approved references, Ubuntu Start and the NeoChat panel indicator. Leave the installed theme unchanged until installation is requested. The owner subsequently authorized a full visual and structural review of Apps only; run the normal icon checks for those fixes.',
  '', 'Original drawings are stored in `tools/app_art.py`; `python3 tools/redraw-apps.py` writes them. Before drawings and the complete scope are retained under `_preview/apps-redo-before/` and `_preview/apps-redo-scope.json`.',
  '', f'{sum(r["status"]=="redrawn" for r in report)} redrawn; {sum(r["status"]=="pending" for r in report)} remaining; {len(REFERENCES)} preserved.','', '| Icon | Status |','| --- | --- |']
 lines += [f'| `{r["key"]}` | {r["status"]} |' for r in report]
 (ROOT/'docs/APPS-REDRAW.md').write_text('\n'.join(lines)+'\n')
 print(lines[10] if len(lines)>10 else '')
 print(f'Wrote {sum(r["status"]=="redrawn" for r in report)} original drawings; {sum(r["status"]=="pending" for r in report)} remain.')
if __name__=='__main__':main()
