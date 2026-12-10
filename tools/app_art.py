"""Hand-authored dabba application artwork, on the 32-cell grid.

Coordinates describe original drawings, never conversions of source artwork.
Large steps and quiet one-cell rims accompany two-cell structural symbols.
"""
from html import escape

INK='#252633'; PAPER='#f2f1e8'; BLUE='#378fd0'; GREEN='#54a366'; GOLD='#e8b44d'; RED='#d75b50'; PURPLE='#8a62bf'

def p(color,d): return f'<path fill="{color}" d="{d}"/>'
def r(color,x,y,w,h): return p(color,f'M{x} {y}h{w}v{h}H{x}z')
def disc(body=BLUE,shade='#23618d',edge=INK):
 return [p(edge,'M10 2h12v2h4v2h2v4h2v12h-2v4h-2v2h-4v2H10v-2H6v-2H4v-4H2V10h2V6h2V4h4z'),p(body,'M11 3h10v1H11zM10 4h12v1H10zM7 5h18v1H7zM6 6h20v1H6zM5 7h22v3H5zM4 10h24v1H4zM3 11h26v10H3zM4 21h24v1H4zM5 22h22v3H5zM6 25h20v1H6zM7 26h18v1H7zM10 27h12v1H10zM11 28h10v1H11z'),p(shade,'M27 18h2v3h-1v1h-1v3h-1v1h-1v1h-3v1h-1v1H11v-1h-1v-1h11v-2h3v-3h3z')]
def tile(body=BLUE,shade='#23618d',edge=INK):
 return [p(edge,'M7 3h18v2h3v3h2v16h-2v3h-3v2H7v-2H4v-3H2V8h2V5h3z'),p(body,'M7 4h18v2h2v3h2v15h-2v2h-2v2H7v-2H5v-3H3V9h2V6h2z'),p(shade,'M27 18h2v6h-2v2h-2v2H7v-2h17v-2h3z')]
def screen(body='#455361',accent=BLUE):
 return [r(INK,2,5,28,20),r('#bbc4ce',3,6,26,18),r(body,5,8,22,14),r(INK,12,25,8,3),r(INK,8,28,16,2),r(accent,25,23,2,1)]
def paper(color=BLUE):
 return [p(INK,'M7 2h14v2h2v2h2v2h2v22H5V4h2z'),p(PAPER,'M7 3h13v6h6v20H6V5h1z'),p(color,'M20 3h1v2h2v2h2v2h-5z'),r(color,8,25,15,2)]
def folder(color='#e1b95f'):
 return [p(INK,'M3 6h10v2h15v3h2v16H2V8h1z'),p(color,'M4 7h8v2h15v3H5v13H3V9h1z'),p('#f2d68a','M6 12h23v14H4V14h2z'),r('#bd8c42',4,24,25,2)]
# All lettering is a separate two-cell-stroke grid drawing.
FONT={
'A':'M0 2h2v8H0zM2 0h2v2H2zM4 2h2v8H4zM2 4h2v2H2z',
'B':'M0 0h2v10H0zM2 0h2v2H2zM2 4h2v2H2zM2 8h2v2H2zM4 2h2v2H4zM4 6h2v2H4z',
'C':'M0 2h2v6H0zM2 0h4v2H2zM2 8h4v2H2z',
'D':'M0 0h2v10H0zM2 0h2v2H2zM2 8h2v2H2zM4 2h2v6H4z',
'E':'M0 0h2v10H0zM2 0h4v2H2zM2 4h3v2H2zM2 8h4v2H2z',
'F':'M0 0h2v10H0zM2 0h4v2H2zM2 4h3v2H2z',
'G':'M0 2h2v6H0zM2 0h4v2H2zM2 8h4v2H2zM4 4h2v4H4zM2 4h2v2H2z',
'H':'M0 0h2v10H0zM4 0h2v10H4zM2 4h2v2H2z',
'I':'M0 0h6v2H0zM2 2h2v6H2zM0 8h6v2H0z',
'J':'M0 0h6v2H0zM4 2h2v6H4zM0 6h2v2H0zM2 8h2v2H2z',
'K':'M0 0h2v10H0zM4 0h2v2H4zM2 2h2v2H2zM2 4h2v2H2zM4 6h2v4H4z',
'L':'M0 0h2v10H0zM2 8h4v2H2z',
'M':'M0 0h2v10H0zM6 0h2v10H6zM2 2h2v2H2zM4 2h2v2H4zM3 4h2v2H3z',
'N':'M0 0h2v10H0zM6 0h2v10H6zM2 2h2v3H2zM4 5h2v3H4z',
'O':'M0 2h2v6H0zM2 0h2v2H2zM4 2h2v6H4zM2 8h2v2H2z',
'P':'M0 0h2v10H0zM2 0h2v2H2zM4 2h2v2H4zM2 4h2v2H2z',
'Q':'M0 2h2v6H0zM2 0h2v2H2zM4 2h2v6H4zM2 8h2v2H2zM4 6h2v2H4zM6 8h2v2H6z',
'R':'M0 0h2v10H0zM2 0h2v2H2zM4 2h2v2H4zM2 4h2v2H2zM4 6h2v4H4z',
'S':'M2 0h4v2H2zM0 2h2v2H0zM2 4h2v2H2zM4 6h2v2H4zM0 8h4v2H0z',
'T':'M0 0h6v2H0zM2 2h2v8H2z',
'U':'M0 0h2v8H0zM4 0h2v8H4zM2 8h2v2H2z',
'V':'M0 0h2v6H0zM4 0h2v6H4zM2 6h2v4H2z',
'W':'M0 0h2v8H0zM6 0h2v8H6zM3 4h2v4H3zM1 8h2v2H1zM5 8h2v2H5z',
'X':'M0 0h2v4H0zM4 0h2v4H4zM2 4h2v2H2zM0 6h2v4H0zM4 6h2v4H4z',
'Y':'M0 0h2v4H0zM4 0h2v4H4zM2 4h2v6H2z',
'Z':'M0 0h6v2H0zM4 2h2v2H4zM2 4h2v2H2zM0 6h2v2H0zM0 8h6v2H0z',
'1':'M0 2h2v2H0zM2 0h2v8H2zM0 8h6v2H0z',
'2':'M0 0h4v2H0zM4 2h2v2H4zM2 4h2v2H2zM0 6h2v2H0zM0 8h6v2H0z',
'3':'M0 0h4v2H0zM4 2h2v2H4zM2 4h2v2H2zM4 6h2v2H4zM0 8h4v2H0z',
'4':'M0 0h2v6H0zM4 0h2v10H4zM2 4h2v2H2z',
'5':'M0 0h6v2H0zM0 2h2v2H0zM0 4h4v2H0zM4 6h2v2H4zM0 8h4v2H0z',
'6':'M2 0h4v2H2zM0 2h2v6H0zM2 4h2v2H2zM4 6h2v2H4zM2 8h2v2H2z',
'7':'M0 0h6v2H0zM4 2h2v4H4zM2 6h2v4H2z',
'8':'M2 0h2v2H2zM0 2h2v2H0zM4 2h2v2H4zM2 4h2v2H2zM0 6h2v2H0zM4 6h2v2H4zM2 8h2v2H2z',
'9':'M2 0h2v2H2zM0 2h2v2H0zM4 2h2v6H4zM2 4h2v2H2zM0 8h4v2H0z',
'0':'M0 2h2v6H0zM2 0h2v2H2zM4 2h2v6H4zM2 8h2v2H2z',
}
def lettering(text,color=PAPER,x=None,y=10):
 import re
 widths=[8 if ch in 'MNWQ' else 6 for ch in text.upper()]
 if x is None:x=(32-(sum(widths)+len(text)-1))//2
 elif len(widths)==1 and widths[0]==8 and x==13:x=12
 out=[]
 for i,ch in enumerate(text.upper()):
  offset_x=x+sum(widths[:i])+i
  def move(m):
   if m[1] is not None:
    return 'M'+str(int(m[1])+offset_x)+' '+str(int(m[2])+y)
   axis=m[3]
   return axis+str(int(m[4])+(offset_x if axis=='H' else y))
  # Move every absolute coordinate, including the closing horizontal runs.
  # Relative h/v commands already follow the moved origin.
  out.append(p(color,re.sub(r'M(-?\d+) (-?\d+)|([HV])(-?\d+)',move,FONT[ch])))
 return out

def mark(kind,color=PAPER):
 d={
 'play':'M12 8h3v2h3v2h3v2h3v4h-3v2h-3v2h-3v2h-3z',
 'pause':'M10 9h4v14h-4zM18 9h4v14h-4z',
 'check':'M6 15h4v4h3v-3h3v-3h3v-3h3V7h4v5h-3v3h-3v3h-3v3h-3v4h-4v-3H8v-3H6z',
 'cross':'M8 7h3v3h3v3h4v-3h3V7h3v4h-3v3h-3v4h3v3h3v4h-3v-3h-3v-3h-4v3h-3v3H8v-4h3v-3h3v-4h-3v-3H8z',
 'plus':'M14 7h4v7h7v4h-7v7h-4v-7H7v-4h7z',
 'minus':'M7 14h18v4H7z',
 'download':'M14 6h4v11h5v3h-3v3h-3v3h-2v-3h-3v-3H9v-3h5z',
 'upload':'M15 6h2v3h3v3h3v3h-5v11h-4V15H9v-3h3V9h3z',
 'arrow':'M6 14h12V8h3v3h3v3h3v4h-3v3h-3v3h-3v-6H6z',
 'bolt':'M16 5h6v5h-3v5h5v3h-4v4h-4v5h-4v-8H8v-4h4v-5h4z',
 'info':'M14 7h4v4h-4zM12 14h6v9h3v2h-9v-2h2v-7h-2z',
 'warning':'M14 5h4v3h2v4h2v4h2v4h2v5H6v-5h2v-4h2v-4h2V8h2z',
 'question':'M10 7h12v2h2v6h-3v3h-3v3h-4v-5h3v-3h3V10h-8v3H8V9h2zM14 23h4v3h-4z',
 'star':'M14 5h4v7h8v4h-4v3h2v6h-4v-3h-8v3H8v-6h2v-3H6v-4h8z',
 'heart':'M7 9h6v3h6V9h6v3h2v6h-3v3h-3v3h-3v3h-4v-3h-3v-3H8v-3H5v-6h2z',
 'lock':'M11 7h10v3h2v6h3v11H6V16h3v-6h2zM13 10v6h6v-6z',
 'key':'M18 5h8v3h3v8h-3v3h-7v3h-3v3h-4v3H5v-6h4v-3h3v-3h3V8h3zM21 9v5h4V9z',
 'note':'M13 6h13v4H17v12h-2v3H7v-2H5v-6h2v-2h6z',
 'wave':'M5 14h2v4H5zM9 10h2v12H9zM13 6h2v20h-2zM17 10h2v12h-2zM21 8h2v16h-2zM25 13h2v6h-2z',
 'speaker':'M6 12h5V9h3V6h4v20h-4v-3h-3v-3H6zM22 9h2v3h2v8h-2v3h-2v-4h2v-6h-2z',
 'chat':'M5 7h22v16H15v3h-3v3H9v-6H5z',
 'code':'M10 8h3v3h-3v3H7v4h3v3h3v3h-3v-3H7v-3H4v-4h3v-3h3zM19 8h3v3h3v3h3v4h-3v3h-3v3h-3v-3h3v-3h3v-4h-3v-3h-3z',
 'terminal':'M7 9h3v3h3v3h3v2h-3v3h-3v3H7v-4h3v-3H7zM17 21h9v2h-9z',
 'envelope':'M5 9h22v15H5zM7 11v2h3v3h3v2h6v-2h3v-3h3v-2H7z',
 'rss':'M6 7h8v2h5v3h4v4h2v9h-4v-8h-2v-3h-3v-2H6zM6 15h7v2h4v4h2v4h-4v-4h-3v-2H6zM6 22h3v3H6z',
 'house':'M14 5h4v3h3v3h3v3h4v4h-4v9h-7v-8h-4v8H6v-9H3v-4h4v-3h3V8h4z',
 'person':'M12 5h8v2h2v7h-2v2h-8v-2h-2V7h2zM10 18h12v2h3v7H7v-7h3z',
 'people':'M7 7h6v7H7zM19 7h6v7h-6zM4 17h12v9H4zM18 17h10v9H18z',
 'calendar':'M7 6h18v2h3v19H4V8h3zM9 4h2v6H9zM21 4h2v6h-2z',
 'clock':'M10 5h12v2h4v4h2v10h-2v4h-4v2H10v-2H6v-4H4V11h2V7h4z',
 'gear':'M12 4h8v4h4v4h4v8h-4v4h-4v4h-8v-4H8v-4H4v-8h4V8h4zM12 12v8h8v-8z',
 'globe':'M10 4h12v2h4v4h2v12h-2v4h-4v2H10v-2H6v-4H4V10h2V6h4z',
 'brush':'M21 4h5v5h-3v3h-3v3h-3v3h-4v-4h3v-3h3V8h2zM9 17h5v4h-2v3H9v3H4v-3h3v-4h2z',
 'pencil':'M23 4h4v4h-2v3h-3v3h-3v3h-3v3h-3v3h-3v3H5v-5h3v-3h3v-3h3v-3h3V9h3V6h3z',
 'picture':'M5 7h22v18H5zM8 10v12h3v-4h3v-3h3v3h3v4h4V10z',
 'film':'M5 5h22v22H5zM7 8v3h3V8zM7 14v3h3v-3zM7 20v3h3v-3zM22 8v3h3V8zM22 14v3h3v-3zM22 20v3h3v-3zM12 8v15h8V8z',
 'camera':'M11 7h10v3h7v16H4V10h7zM11 14v8h10v-8z',
 'magnify':'M9 4h11v2h4v4h2v8h-2v3h-3v3h-9v-2H8v-3H5V9h2V6h2zM10 8v3H8v6h3v3h7v-2h3v-8h-3V8zM22 22h4v3h3v5h-4v-3h-3z',
 'book':'M5 5h20v2h2v21H5V5zM8 8v17h15V8z',
 'flask':'M11 4h10v3h-2v8h2v3h3v4h2v5H6v-5h2v-4h3v-3h2V7h-2z',
 'shield':'M15 4h2v2h10v12h-2v4h-3v3h-3v3h-6v-3h-3v-3H7v-4H5V6h10z',
 'bell':'M13 5h6v3h3v3h2v10h3v3H5v-3h3V11h2V8h3zM13 26h6v3h-6z',
 'flag':'M7 4h2v24H7zM10 5h14v4h3v10H14v-3h-4z',
 'network':'M12 4h8v8h-3v5h9v3h2v8H18v-8h-4v8H4v-8h2v-3h9v-5h-3z',
 'chip':'M9 7h14v2h2v14h-2v2H9v-2H7V9h2zM11 3h2v4h-2zM19 3h2v4h-2zM11 25h2v4h-2zM19 25h2v4h-2zM3 11h4v2H3zM3 19h4v2H3zM25 11h4v2h-4zM25 19h4v2h-4z',
 'gamepad':'M8 9h16v2h3v4h2v10h-6v-4H9v4H3V15h2v-4h3z',
 'cube':'M14 3h4v2h4v2h4v2h3v14h-3v2h-4v2h-4v2h-4v-2h-4v-2H6v-2H3V9h3V7h4V5h4z',
 'cloud':'M12 7h8v2h4v5h4v3h2v7H2v-7h2v-3h6V9h2z',
 'mic':'M12 4h8v2h2v13h-2v2h-8v-2h-2V6h2zM6 13h2v8h3v2h10v-2h3v-8h2v9h-3v3h-6v3h5v2H10v-2h5v-3H9v-3H6z',
 'bolt2':'M20 4h6v4h-4v4h-4v4h-4v4h-4v4H6v4H2v-6h4v-4h4v-4h4v-4h4V6h2z',
 }
 return [p(color,d[kind])]

def svg(name,art):return '<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 32 32" shape-rendering="crispEdges">\n  <title>'+escape(name)+'</title>\n  '+'\n  '.join(art)+'\n</svg>\n'

ART={};WHY={}
def add(names,art,why):
 for name in names.split():ART[name]=art;WHY[name]=why

def branded_letters(key,label,body,shade,accent=PAPER):
 add(key,tile(body,shade)+lettering(label,accent)+[r(accent,8,24,8,2)],'Original brand-colour tile with separately drawn two-cell lettering')

# Adobe families retain their distinct application colours and abbreviations.
for key,label,body,shade,fg in [
 ('AdobeAfterEffect','AE','#292054','#19153b','#bca5ff'),('AdobeAnimate','AN','#37205e','#261441','#ca9cff'),
 ('AdobeAudition','AU','#123c40','#08292d','#83e6d3'),('AdobeBridge','BR','#423016','#2c200d','#edc477'),
 ('AdobeCharacterAnimator','CH','#301e50','#201236','#c9a4f1'),('AdobeDreamweaver','DW','#21421d','#142e13','#9ae273'),
 ('AdobeFlash','FL','#4c171c','#301015','#ff8a7c'),('AdobeIllustrator','AI','#482814','#30190a','#ffb14e'),
 ('AdobeIncopy','IC','#421e38','#2b1224','#ef98ce'),('AdobeIndesign','ID','#471c2d','#30101e','#f591b7'),
 ('AdobeLightroom','LR','#162f43','#0d2031','#91c9f5'),('AdobeLightroomClassic','LC','#162c40','#0c1d2d','#acd9ff'),
 ('AdobeMediaEncoder','ME','#29204c','#1d1437','#bea4ef'),('AdobePhotoshop','PS','#14344c','#0b2237','#75c5fa'),
 ('AdobePremierePro','PR','#302052','#1c1237','#c7a4ff'),('AdobePremiereRush','RU','#34204c','#211234','#d6a5f6'),
 ('AdobeXD','XD','#471d3e','#2d1027','#ff98dc')]:branded_letters(key,label,body,shade,fg)
for key,label,color in [
 ('jetbrains-aqua','AQ','#3da0b8'),('jetbrains-clion','CL','#58b27f'),('jetbrains-datagrip','DG','#4fb7af'),
 ('jetbrains-dataspell','DS','#80bb55'),('jetbrains-fleet','FL','#8e7cdb'),('jetbrains-gateway','GW','#6c87d6'),
 ('jetbrains-goland','GO','#3baac4'),('jetbrains-idea','IJ','#d96083'),('jetbrains-mps','MP','#4ea5d1'),
 ('jetbrains-phpstorm','PS','#a579db'),('jetbrains-pycharm','PC','#83be52'),('jetbrains-rider','RD','#d75b75'),
 ('jetbrains-rubymine','RM','#d86659'),('jetbrains-rustrover','RR','#cf9553'),('jetbrains-webstorm','WS','#54b9dc'),
 ('jetbrains-writerside','WR','#b778c7')]:
 add(key,[p(INK,'M3 3h26v26H3z'),p(color,'M4 4h24v9H17v7H4z'),p('#343545','M17 13h11v15H4v-8h13z'),r('#171923',6,6,20,20)]+lettering(label,PAPER)+[r(PAPER,9,23,8,2)],'Hand-drawn stepped brand-colour field, black IDE face and two-cell product lettering')

# Logo drawings below use deliberate broad runs, never per-row tracing.
add('firefox',disc('#e96a37','#bd3d56')+[
 p('#7e4cbd','M12 7h10v3h3v10h-3v4H11v-3H8V11h4z'),
 p('#b178db','M13 8h7v3h-5v3h-4v-4h2z'),
 p('#ffbf4f','M22 3h3v4h2v5h-4v-2h-4V7h3z'),
 p('#ff9c3c','M5 8h3v4h5v3h4v3h-6v3h3v3h8v-3h4v-5h2v7h-3v4H12v-2H8v-3H5v-5H4v-5h1z'),
 p('#ffe08b','M7 13h5v2h4v2h-6v-2H7z')], 'Simplified orange fox curl around a purple globe, with broad flame steps')
add('chromium',disc('#759bc3','#456b9a')+[
 p('#b3d6f4','M10 4h12v2h4v4H12v5H8v-3H6v-2H5V8h2V6h3z'),
 p('#4975ac','M17 10h11v12h-2v4h-4v2h-7v-4h2v-4h2v-7h-2z'),
 p(PAPER,'M12 9h8v2h2v3h1v5h-2v3h-3v1h-5v-1h-3v-3H9v-6h1v-2h2z'),
 p('#3579bb','M13 11h6v2h2v6h-2v2h-6v-2h-2v-6h2z')], 'Three blue Chromium segments around a clear blue hub')
add('com.discordapp.Discord',tile('#6269cc','#454b9f')+[
 p(PAPER,'M9 9h5v2h4V9h5v3h2v4h2v7h-5v-2H10v2H5v-7h2v-4h2z'),
 p('#6269cc','M10 14h3v5h-3zM19 14h3v5h-3zM11 22h10v2H11z')], 'Chunky Discord controller face with two clear eyes and separated feet')
add('org.telegram.desktop',disc('#359aca','#246993')+[
 p(PAPER,'M25 7h2v3h-1v5h-1v5h-1v6h-3v-2h-3v-3h-4v-2H8v-2H5v-3h5v-2h5v-2h5V8h5z'),
 p('#b7d7e5','M20 12h3v2h-3v3h-3v3h-3v4h-2v-6h3v-3h3v-3h2z')], 'White folded paper plane with a broad stepped diagonal')
add('signal-desktop',disc('#527fcb','#365c9a')+[
 p(PAPER,'M10 7h12v2h3v3h2v8h-3v3h-9v3H9v-5H6V11h4z'),
 p('#527fcb','M11 10h10v2h3v7h-3v2H11v-2H9v-7h2z')], 'Open white speech outline on Signal blue')
add('slack',[
 p(INK,'M11 2h5v7h6V7h6v5h2v5h-7v5h2v6h-5v2h-5v-7H9v2H3v-5H1v-5h7V9H6V3h5z'),
 p('#51bfba','M11 3h4v12h-4zM3 11h4v4H3z'),p('#55af69','M17 11h12v4H17zM17 3h4v4h-4z'),
 p('#e9ba48','M17 17h4v12h-4zM25 17h4v4h-4z'),p('#d55c78','M3 17h12v4H3zM11 25h4v4h-4z')], 'Four separated Slack colour arms, each built from broad rectangular cells')
add('Zoom',tile('#4595e0','#3066ad')+[p(PAPER,'M7 10h13v12H7zM21 13h2v-2h3v10h-3v-2h-2z')], 'White camera silhouette on blue')
add('com.skype.Client',disc('#36a5d4','#26789f')+lettering('S',PAPER,x=13), 'Skype blue bubble and strong S')
add('com.github.IsmaelMartinez.teams_for_linux',tile('#7773b5','#55528b')+[
 r('#a7a1dd',18,8,6,5),r('#9890cd',18,15,9,10),r('#535797',5,12,14,14),r(PAPER,8,15,8,2),r(PAPER,11,17,2,7)], 'Purple Teams card with a bold T and a separate participant')
add('com.mattermost.Desktop',disc('#286da3','#1b4b76')+[
 p(PAPER,'M9 9h4v3H9v9h3v3h8v-3h3V10h-3V7h5v4h2v11h-3v4H10v-3H6V12h3z'),r(PAPER,16,5,3,12)], 'Mattermost power-shaped white ring and upright stem')
add('chat.rocket.RocketChat',tile('#d95552','#9f353d')+[
 p(PAPER,'M7 8h18v3h2v10h-3v3H14v3H9v-4H5V11h2z'),
 r('#d95552',10,14,3,3),r('#d95552',16,14,3,3),r('#d95552',22,14,2,3)], 'Red chat balloon with three spaced white-face dots')
add('im.riot.Riot',disc('#61b395','#3c806b')+[
 p(PAPER,'M8 8h6V5h3v3h5v4h5v3h-5v5h-4v6h-4v-6H9v-4H5v-3h3z'),
 p('#61b395','M12 11h7v8h-7z')], 'Interlocking Element loops reduced to clear offset steps')
add('org.kde.neochat',[
 p(INK,'M3 4h26v22H17v3H9v-3H3z'),r('#54bbbf',4,5,24,20),
 p('#2b8b94','M25 18h3v7H17v3h-6v-3H8v-3h17z'),r(PAPER,8,9,16,2),r(PAPER,8,14,13,2),r(PAPER,8,19,9,2)], 'Turquoise chat balloon with three strong text bars')
add('com.obsproject.Studio',disc('#3c3d43','#26272e')+[
 p(PAPER,'M14 6h7v2h4v4h-2v-2h-6v3h2v5h-3v-6h-3V8h1zM22 14h4v7h-3v4h-6v-3h5v-6h-3v-3h3zM14 20h3v6h-7v-3H6v-7h3v6h5z')], 'Three broad OBS swirl arms around an open centre')
add('spotify-client',disc('#5cba66','#39864a')+[
 p(INK,'M7 10h15v2h4v3h-3v-2H9v2H6v-3h1zM8 16h13v2h4v3h-3v-2H10v2H7v-3h1zM9 22h11v2h3v2h-4v-2H9z')], 'Green Spotify disc and three separate dark sound arcs')
add('org.videolan.VLC',[
 p('#513620','M13 2h6v4h2v6h2v6h2v5h4v7H3v-7h4v-5h2v-6h2V6h2z'),
 p('#ec913a','M14 3h4v5h2v6h2v6h2v4H8v-4h2v-6h2V8h2z'),
 p(PAPER,'M12 9h8v4h-8zM10 17h12v4H10z'),r('#efab56',4,24,24,3),r('#ba642b',4,27,24,2)], 'Traffic cone with broad stepped sides and two clear white bands')
add('mpv',disc('#67447e','#462b5c')+[p('#d8c6e3','M12 8h4v3h4v3h4v4h-4v3h-4v3h-4z')], 'Purple mpv disc with a broad pale play triangle')
add('haruna',disc('#3a667c','#243f54')+mark('play','#e7c75b'), 'Haruna’s yellow playback mark on a blue disc')
add('org.shotcut.Shotcut',[
 r(INK,3,3,26,26),r('#3d7aa6',4,4,24,24),r('#79afd1',4,4,12,24),r('#b9d6e7',6,6,8,20),r('#26547c',18,6,8,20)], 'Shotcut’s two offset blue panels')
add('org.openshot.OpenShot',disc('#3b8cc2','#28618e')+mark('play',PAPER), 'Blue OpenShot ring and a strong play arrow')
add('kdenlive',[
 r(INK,3,5,26,23),r('#3b454f',4,6,24,21),r('#c2c9d0',6,9,2,3),r('#c2c9d0',6,15,2,3),r('#c2c9d0',6,21,2,3),
 r('#579ac7',10,10,10,3),r('#579ac7',10,16,14,3),r('#579ac7',10,22,7,3),p('#d67267','M18 3h10v3h-3v4h-4V6h-3z')], 'Kdenlive film timeline with separate blue clips and a red playhead')
add('steam',disc('#284461','#172b43')+[
 p(PAPER,'M21 6h5v2h3v8h-3v3h-6v-2h-3v3h-3v4h-4v-2H6v-3H3v-4h3v3h6v-3h3v-3h3V9h3z'),
 p('#284461','M22 9h4v6h-5v-4h1zM9 19h3v3H9z')], 'Steam linkage with a broad diagonal arm and separate circular hubs')
add('vscode',[
 p(INK,'M22 2h4v2h4v24h-4v2h-5v-5h-3v-3h-4v-3h-3v2H7v2H3v-3H1v-4h3v-3H2V9h4v2h4v2h3v-3h4V7h4V4h1z'),
 p('#258bc5','M22 4h3v2h3v20h-3v2h-3V4z'),
 p('#4aafe3','M21 6h3v4h-3v3h-4v3h-4v-3h4v-3h4zM5 10h3v3h4v3h4v3h4v3h3v4h-4v-3h-4v-3h-4v-3H7v-3H4z'),
 p('#176a9e','M7 17h4v3H7v2H4v-3h3z')], 'Open blue VS Code ribbon with broad stepped diagonals')
add('com.vscodium.codium',[
 p(INK,'M6 3h19v3h3v5h-3v4h-4v4h-3v4h-4v5H8v-3H5v-4H2v-8h2V6h2z'),
 p('#469bc5','M7 4h17v3h3v3h-3v4h-4v4h-4v4h-4v5H9v-3H6v-4H3v-6h2V7h2z'),
 p('#91cee5','M8 6h5v8h4v3h-5v6H9v-4H6v-7h2z')], 'VSCodium’s blue stepped coral silhouette, with large open branches')
add('cursor',tile('#44454d','#282a32')+[
 p(PAPER,'M9 6h3v3h3v3h3v3h3v3h4v3h-9v7h-3v-5h-3v-5H7V8h2z'),p('#aeb4bd','M9 9h2v10h3v3h-3v-3H9z')], 'Light pointer with a clear square stepped diagonal')
add('dev.zed.Zed',tile('#ecece6','#b6babe')+lettering('Z',INK,x=13), 'Dark stepped Z on a pale compact tile')
add('sublime-text',tile('#42474d','#292f36')+[
 p('#e9a348','M8 9h13V7h4v5H12v3h9v3h4v5H12v2H7v-5h14v-3H11v-3H7v-4h1z')], 'Gold angular Sublime S with broad flat runs')
add('com.sublimemerge.App',tile('#42474d','#292f36')+[
 p('#60b8a4','M8 8h6v4h4V8h6v16h-4V14h-4v6h-4v-6h-2v10H8z')], 'Teal interlocking Sublime Merge branches')
add('gvim nvim',[
 p(INK,'M3 4h8v3h4v7h3V7h4V4h7v8h-3v7h-3v6h-4v5h-7v-5H8v-7H5v-7H3z'),
 p('#4b9b62','M5 5h5v4h3v8h3v6h2v-6h3V9h3V5h4v6h-3v7h-3v6h-4v5h-5v-5h-3v-7H7v-7H5z'),
 p('#8acb83','M5 5h4v5h3v8h3v6h-3v-6H9v-7H5z')], 'Green V with broad diagonal runs and distinct light and dark faces')
add('emacs',disc('#7964a8','#514275')+[
 p('#e2d8f2','M11 7h13v3H12v3h9v3h-8v3h10v3h-7v3H8v-4h3v-4H8v-5h3z')], 'Emacs’ pale flowing E simplified into strong stepped strokes')
add('Alacritty',tile('#333c4a','#202733')+[
 p('#dd905d','M14 5h4v4h2v5h2v5h2v7h-4v-5h-8v5H8v-7h2v-5h2V9h2z'),r('#333c4a',14,13,4,5)], 'Alacritty’s orange angular A, with a closed open counter')
add('kitty',tile('#e0bd6a','#af8b44')+[
 p('#55453c','M7 8h4v3h10V8h4v13h-3v4H10v-4H7z'),r('#d4dc91',10,14,4,3),r('#d4dc91',18,14,4,3),r('#f0bd9d',14,19,4,2)], 'Cat face with square ears and readable eyes')
add('com.mitchellh.ghostty',tile('#476ca4','#304c79')+[
 p(PAPER,'M11 7h10v2h3v17h-4v-3h-3v3h-3v-3h-3v3H8V10h3z'),r('#476ca4',12,12,3,4),r('#476ca4',18,12,3,4)], 'White Ghostty ghost with two eyes and a stepped hem')
add('org.wezfurlong.wezterm',tile('#4a416a','#302944')+[
 p('#d49ae1','M6 10h4v8h3v-5h5v5h3v-8h4v12h-6v-4h-3v4h-6v-4H6z')], 'Purple terminal W with two-cell structural weight')
add('dev.warp.Warp',tile('#396d9e','#274e78')+[
 p('#a2d7ec','M6 10h4v10h4v-6h4v6h4V10h4v13h-8v-5h-4v5H6z')], 'Pale Warp W on a stepped blue tile')
add('com.gexperts.Tilix',screen('#263e48')+[
 r('#60998b',6,9,9,5),r('#60998b',17,9,9,5),r('#447668',6,16,9,5),r('#447668',17,16,9,5),r(PAPER,8,11,4,2),r(PAPER,19,18,4,2)], 'Four visibly separated Tilix terminal panes')
add('org.godotengine.Godot',[
 p(INK,'M6 5h5v4h10V5h5v4h3v14h-3v5H6v-5H3V9h3z'),
 p('#5f9bc2','M7 6h3v4h12V6h3v4h3v12h-3v5H7v-5H4V10h3z'),
 r(PAPER,7,12,7,6),r(PAPER,18,12,7,6),r(INK,10,13,3,4),r(INK,19,13,3,4),
 p(PAPER,'M6 21h4v2h4v-2h4v2h4v-2h4v4H6z')], 'Godot’s blue robot head with two clear eyes and a square-toothed smile')
add('docker-desktop',[
 p(INK,'M3 13h3V7h5V3h7v5h6v5h2v-3h4v7h-3v6h-3v3h-5v3H8v-3H4v-4H2v-7h1z'),
 r('#62b4dc',7,8,4,4),r('#62b4dc',12,8,4,4),r('#62b4dc',12,4,4,3),r('#62b4dc',17,9,5,3),
 p('#3a8cbb','M3 14h23v-3h3v5h-3v6h-3v3h-5v3H9v-3H5v-4H3z'),r('#90d0e5',5,15,18,2),r(INK,22,18,2,2)], 'Docker whale, stacked container blocks and a separate tail')
add('com.dropbox.Client',[
 p(INK,'M8 3h5v3h6V3h5v4h4v6h-4v4h4v6h-4v3h-5v4h-6v-4H8v-3H4v-6h4v-4H4V7h4z'),
 p('#4a95d6','M9 4h3v3h3v4h-3v3H8v-3H5V8h4zM21 4h2v4h4v3h-4v3h-4v-3h-3V7h5zM9 16h3v3h3v4h-3v3H9v-3H5v-4h4zM21 16h2v3h4v4h-4v3h-4v-3h-3v-4h5z'),
 p('#8bb9e4','M13 25h6v4h-6z')], 'Four separated blue Dropbox diamonds and a lower box flap')
add('Nextcloud com.nextcloud.desktopclient.nextcloud',tile('#3a8bc2','#28628f')+[
 p(PAPER,'M12 9h8v2h3v3h5v5h-5v3h-3v2h-8v-2H9v-3H4v-5h5v-3h3z'),
 p('#3a8bc2','M13 12h6v2h2v5h-2v2h-6v-2h-2v-5h2z')], 'Nextcloud’s large centre ring joined to two side circles')
add('com.protonvpn.www',tile('#deddea','#b4abc9')+[
 p('#8a69c9','M6 8h20v4h-3v4h-3v4h-3v6h-4v-6h-3v-4H8v-4H6z'),
 p('#b1a1e9','M8 9h16v3H10z'),p('#6450a4','M17 14h6v3h-3v4h-3v4h-3v-5h3z')], 'Proton’s folded triangular purple ribbon')
add('com.anydesk.Anydesk',tile('#d95d51','#a13c3c')+[
 p(PAPER,'M10 9h3v3h3v3h3v2h-3v3h-3v3h-3v-3H7v-3H4v-2h3v-3h3zM21 9h3v3h3v3h2v2h-2v3h-3v3h-3v-3h3v-3h2v-2h-2v-3h-3z')], 'AnyDesk’s two offset white diamonds')
add('com.teamviewer.TeamViewer',tile('#478dce','#2d619c')+[
 r(PAPER,6,8,20,16),p('#478dce','M11 12h3v3h4v-3h3v2h3v4h-3v2h-3v-3h-4v3h-3v-2H8v-4h3z')], 'Blue opposing arrows inside a white TeamViewer panel')
add('com.rustdesk.RustDesk',tile('#4a91ce','#2b659c')+[
 p(PAPER,'M8 7h16v4h3v10h-3v4h-6v-5h5v-8H9v8h5v5H8v-4H5V11h3z'),r(PAPER,14,14,4,4)], 'RustDesk remote-control frame with a clear centre link')
add('org.filezillaproject.Filezilla',tile('#b84948','#843336')+lettering('FZ',PAPER), 'FileZilla red tile and independently drawn FZ')
add('io.github.Figma_Linux.figma_linux',[
 p(INK,'M10 2h12v2h4v9h-3v3h3v9h-8v4h-4v2H7V5h3z'),
 p('#e56d56','M10 3h6v9h-6v-2H8V5h2z'),p('#eb9a7b','M17 3h5v2h3v5h-3v2h-5z'),
 p('#a47bc9','M10 13h6v9h-6v-2H8v-5h2z'),p('#62b9d7','M19 13h3v2h3v5h-3v2h-3v-2h-2v-5h2z'),
 p('#70b78f','M10 23h6v4h-2v3H8v-5h2z')], 'Figma’s five distinct rounded blocks rebuilt as large stepped cells')
# Creative application silhouettes.
add('blender',[
 p(INK,'M6 3h6v4h7v2h7v3h3v10h-3v4h-5v3H10v-3H6v-7H2v-5h7v-3H5V7H3V4h3z'),
 p('#e39145','M7 4h4v4h8v2h6v3h3v8h-3v4h-5v3H11v-3H7v-7H3v-3h9v-4H6V8H4V5h3z'),
 p(PAPER,'M13 12h8v2h3v7h-3v3h-8v-2h-3v-7h3z'),p('#438ac1','M14 14h6v2h2v4h-2v2h-6v-2h-2v-4h2z')], 'Blender’s orange three-arm eye, with a clear blue pupil')
add('gimp',[
 p(INK,'M5 8h5v3h8V9h5v-3h4v7h3v9h-3v4h-8v3h-9v-3H5v-5H2v-8h3z'),
 p('#8d8476','M6 9h3v4h10v-3h5V8h2v6h3v7h-3v4h-8v3h-7v-3H6v-5H3v-6h3z'),
 p(PAPER,'M8 13h5v5H8zM18 12h5v6h-5z'),r(INK,10,14,2,3),r(INK,19,14,2,3),
 p('#554d49','M4 19h7v4H6v-2H4z'),p('#c6b8a2','M15 21h9v2h-9z'),
 p('#bc8952','M23 19h4v3h-3v3h-3v3h-3v-3h3v-3h2z')], 'Wilber’s asymmetric head, big eyes, muzzle and a short paintbrush')
add('krita',disc('#c893c6','#8c619c')+[
 p('#7fc8dd','M5 17h9v-4h9v5h-4v7H9v-3H5z'),p('#e5ba61','M14 20h10v3h-3v3H11v-3h3z'),
 p(INK,'M5 4h4v3h3v3h3v3h3v3h3v3h-4v-2h-3v-3h-3v-3H8V8H5z'),p('#ddd3df','M20 16h4v4h-4z')], 'Krita’s colourful paint disc crossed by a dark stepped brush')
add('org.inkscape.Inkscape',[
 p(INK,'M14 2h4v3h3v4h3v4h3v5h3v6h-5v4h-5v2H10v-2H5v-4H2v-6h3v-5h3V9h3V5h3z'),
 p('#555965','M14 5h4v3h3v5h3v5h3v4h-7v4H10v-4H5v-4h3v-5h3V8h3z'),
 p(PAPER,'M14 7h4v4h3v4h-4v-3h-3v3h-4v-4h4z'),
 p('#b9bdc4','M8 20h4v2h8v-2h5v3h-5v3H10v-3H7z')], 'Inkscape’s mountain-and-ink silhouette with a pale summit')
add('org.freecad.FreeCAD',[
 p(INK,'M3 3h16v6h-8v4h8v4h5v-3h5v14h-5v2H13v-3H9v-6H3z'),
 p('#cf6455','M4 4h14v4H9v6h7v4H9v10H4z'),
 p('#477fbc','M20 13h4v3h4v10h-4v3H14v-3h-4v-7h4v-3h6z'),p('#aac8e0','M17 19h6v5h-6z')], 'Red FreeCAD F and a separate blue mechanical ring')
add('org.librecad.librecad',[
 r(INK,3,4,26,25),r('#3f667b',4,5,24,23),
 p('#d8e2e4','M8 7h3v15h14v3H8z'),p('#5fb5d4','M14 9h4v3h3v3h3v4h-4v-3h-3v-3h-3z'),r('#d6aa58',6,25,20,2)], 'LibreCAD drafting angle with a blue diagonal and a ruled baseline')
add('org.openscad.OpenSCAD',[
 p(INK,'M9 3h14v3h4v8h3v10h-4v4H8v-4H3V13h3V7h3z'),
 p('#e3bd59','M10 4h12v3h4v7h3v9h-4v4H9v-4H4v-9h3V8h3z'),
 p('#f5dc8d','M10 6h10v3h-5v5H7V9h3z'),p('#b48237','M18 14h10v9h-4v3h-6z'),
 p('#c57b42','M6 16h10v10H9v-4H5v-6z')], 'OpenSCAD’s intersecting solid forms with large contrasting faces')
add('fr.natron.Natron',tile('#dfc45c','#ab8f37')+[
 p('#4a4e59','M7 8h5v4h3v4h3v4h3V8h4v17h-5v-4h-3v-4h-3v-4h-3v12H7z')], 'Natron’s angular N, built with broad stepped diagonals')
add('org.synfig.SynfigStudio',disc('#d3d8df','#a1aebc')+[
 p('#337d9d','M12 4h8v6h5v6h-5v5h-8v7H7V17h5v-5H7V7h5z'),p('#68bdd1','M14 7h4v6h5v2h-9z')], 'Synfig’s teal angular animation figure on a pale disc')
add('aseprite',[
 p(INK,'M6 3h20v3h3v20h-3v3H6v-3H3V6h3z'),r('#c7c6cf',5,5,22,21),
 p('#f5eade','M8 8h16v3h2v11h-3v3H9v-3H6V11h2z'),r(INK,10,13,3,5),r(INK,19,13,3,5),
 p('#9c9ba7','M5 25h22v2H8v1H5z')], 'Aseprite’s pale sprite face, squared eyes and compact grey frame')
add('com.orama_interactive.Pixelorama',[
 p(INK,'M8 3h16v3h4v7h2v12h-4v4H6v-4H2V13h3V6h3z'),
 p('#609bb1','M9 4h14v3h4v7h2v10h-4v4H7v-4H3V14h3V7h3z'),
 p('#b4d9df','M9 8h14v4h3v11h-4v3H10v-3H6V12h3z'),r(INK,11,14,3,4),r(INK,19,14,3,4),r('#e2a0aa',13,21,7,2)], 'Pixelorama’s blue pixel mascot, with a broad pale face and separated eyes')
add('com.github.PintaProject.Pinta',[
 p(INK,'M7 4h17v3h4v5h2v11h-4v5H8v-3H4v-5H2v-9h3V7h2z'),
 p('#c1af8d','M8 5h15v3h4v5h2v9h-4v5H9v-3H5v-5H3v-7h3V8h2z'),
 r('#d66b63',9,9,4,4),r('#e7be61',17,8,4,4),r('#659cc3',7,17,4,4),r('#6da76f',14,19,4,4),
 p('#775a44','M25 10h3v5h-3v4h-3v4h-3v4h-3v-4h3v-4h3v-4h3z')], 'Pinta’s paint palette with four broad paint dabs and a brush')
add('org.mypaint.MyPaint',[
 p(INK,'M22 2h6v7h-3v5h-4v5h-4v4h-4v5H3v-6h4v-5h4v-4h4V9h4V5h3z'),
 p('#a8794b','M23 3h4v5h-3v5h-4v4h-3v4h-4v-5h3v-4h4V8h3z'),
 p('#bbc4cd','M11 17h5v5h-5z'),p('#4f86b4','M7 20h6v4h-3v3H4v-4h3z')], 'MyPaint’s diagonal paintbrush with a wooden handle and broad blue bristles')
add('com.penpot.Penpot',[
 p(INK,'M9 2h14v4h4v22H5V6h4z'),r('#dddcd2',6,7,20,20),r('#4b555b',10,3,12,4),
 p('#587d8b','M9 10h4v11H9zM17 8h4v13h-4z'),p('#d0a866','M22 11h3v10h-3z'),r('#aeb4af',7,24,18,3)], 'Penpot’s cup with three distinct drawing implements')
add('org.upscayl.Upscayl',tile('#a484c7','#75569a')+[
 p(PAPER,'M13 6h6v3h3v3h3v4h-6v9h-6v-9H7v-4h3V9h3z'),r('#d2c1e6',8,24,4,2),r('#d2c1e6',22,21,4,4)], 'Upscayl’s strong upward arrow and a separate large pixel accent')
add('org.darktable.Darktable',disc('#444851','#282c35')+[
 p('#c4c5c9','M7 8h9v7H4v-3h3z'),p('#9a9ea7','M17 5h5v3h4v7H17z'),p('#767d89','M17 17h11v5h-3v4h-8z'),
 p('#d5d7db','M5 17h10v11h-5v-3H7v-3H5z')], 'Darktable’s four broad shutter segments in quiet greys')
add('com.rawtherapee.RawTherapee',tile('#56656c','#35464e')+[
 p('#ddd9c7','M7 8h7v4h4v-4h7v5h-4v4h4v6h-7v-4h-4v4H7v-6h4v-4H7z'),r('#88b895',13,13,6,5)], 'RawTherapee’s paired pale leaves and a green centre')
add('digikam showfoto',disc('#3a779e','#264c70')+[
 p('#bec5ce','M10 6h12v3h3v3h2v9h-4v4H10v-3H6V12h4z'),
 p('#263947','M12 9h8v3h3v8h-3v3h-8v-3H9v-8h3z'),p('#5ba4d0','M13 11h6v2h2v6h-2v2h-6v-2h-2v-6h2z'),r('#b9e2ec',13,12,3,3)], 'Camera-lens family with broad concentric facets and a small functional glint')
add('audacity',[
 p(INK,'M10 2h12v3h4v5h3v17h-8V16h2v-5h-3V8h-8v3H9v5h2v11H3V10h3V5h4z'),
 p('#4c88c4','M10 3h12v3h3v5h3v15h-6v-9h2v-6h-3V7H11v4H8v6h2v9H4V11h3V6h3z'),
 p('#edb94f','M10 14h2v7h-2zM14 10h2v15h-2zM18 12h2v11h-2zM22 16h2v3h-2z')], 'Blue Audacity headphones and a clear gold sound waveform')
add('ardour',[
 p(INK,'M2 11h7V4h5v15h4V7h5v11h3v-7h4v13h-8v-4h-4v9h-8V15H7v9H2z'),
 p('#c75b59','M3 12h5v-7h5v15h6V8h3v11h5v-7h2v11h-6v-4h-6v9h-6V14H6v9H3z')], 'Ardour’s red stepped audio trace, with clear peaks and valleys')
add('io.lmms.LMMS',tile('#53695a','#354a3c')+[
 p('#9bc66e','M7 7h4v14h7v4H7zM15 7h4v10h4V7h4v14H15z'),r('#d0e1a5',7,7,4,3)], 'LMMS’s broad green musical monogram')
add('com.bitwig.BitwigStudio',tile('#4a4641','#302d2b')+[
 p('#e49447','M7 7h6v6H7zM17 7h8v6h-8zM7 17h8v8H7zM19 17h6v8h-6z')], 'Four separated orange Bitwig blocks')
add('cockos-reaper',disc('#b9c3c9','#7c939f')+[
 p('#566871','M17 4h7v3h4v4h-8v4h-4v5h-4v7H7v-8h4v-6h4V7h2z'),
 p('#a1c389','M20 8h7v3h-8v4h-3v5h-4v7H9v-8h4v-5h4v-4h3z')], 'REAPER’s curved sickle rebuilt from broad angled steps')
add('DV_Resolve',disc('#384755','#26323f')+[
 p('#6ba6d1','M12 5h8v3h2v6h-4v4h-4v-4h-4V8h2z'),
 p('#dfc36c','M6 18h7v4h4v4H9v-2H5v-4h1z'),p('#d76b66','M20 18h6v2h2v4h-4v2h-7v-4h3z')], 'Resolve’s three separated coloured lobes on a dark disc')
add('fr.handbrake.ghb',[
 p(INK,'M4 3h9v4h5V4h10v7h-3v17H9v-5H4z'),r('#b8d27a',5,4,7,18),r('#75974d',6,7,2,13),r('#75974d',9,7,2,13),
 p('#e6b96a','M17 8h10v3h-2v16H12V13h3v-3h2z'),r('#f2d78e',14,15,9,8),r('#b77845',14,23,9,3),
 p('#dce4d6','M18 4h2v12h-2z')], 'HandBrake’s cactus and drink glass, simplified into two distinct subjects')
add('org.nongnu.lingot',[
 r(INK,3,5,26,23),r('#e5d9b3',4,6,24,21),p('#9eb278','M6 16v-4h3V9h14v3h3v4z'),
 p(INK,'M14 23h4v-6h2v-5h-2v5h-2v4h-2z'),r('#967347',6,24,20,2)], 'Lingot’s analogue tuning gauge with a strong stepped needle')
add('com.rafaelmardojai.Blanket',[
 p(INK,'M6 3h20v3h3v23H3V6h3z'),r('#7098c8',4,6,24,21),
 r('#a6c2dc',4,6,8,7),r('#4475ae',12,6,8,7),r('#7da6d0',20,6,8,7),
 r('#4475ae',4,13,8,7),r('#7da6d0',12,13,8,7),r('#b9d0df',20,13,8,7),r('#315a8a',4,20,24,7),
 p('#b7c8da','M6 27h2v3H6zM12 27h2v3h-2zM18 27h2v3h-2zM24 27h2v3h-2z')], 'Blanket’s folded blue checked fabric with a chunky fringe')
add('org.jeffvli.feishin',tile('#e8e5d9','#bcbfb9')+[
 p('#273a43','M15 5h3v3h3v3h4v3h3v4h-4v-3h-4v3h-3v4h-4v4H9v-5h3v-4h3v-3h-4v3H7v3H4v-5h4v-4h4V8h3z')], 'Feishin’s branching dark music mark with broad open gaps')
add('com.calibre_ebook.calibre',[
 r(INK,3,5,7,24),r('#b25b4c',4,6,5,22),r(INK,11,2,8,27),r('#6f9b65',12,3,6,25),
 p(INK,'M22 5h6v5h2v19H20V10h2z'),p('#b49159','M23 6h4v5h2v17h-8V11h2z'),
 r('#e5cb9c',5,9,3,2),r('#d2e0b2',13,6,4,2),r('#f1deae',23,14,4,2)], 'Calibre’s three distinct upright coloured books')
add('net.scribus.Scribus',paper('#4886b4')+[
 p('#5f9cc3','M9 8h9v2h4v3h-4v3h-4v3h-3v4H8v-6h3v-4H9z'),r('#394c63',16,20,7,2)], 'Scribus document and a stepped blue quill')
add('org.onlyoffice.desktopeditors',[
 p(INK,'M7 3h18v3h4v6h-4v3h4v6h-4v3h-4v5H7v-3H3v-7h4v-3H3V9h4z'),
 p('#d98e55','M8 4h16v3h4v4h-4v3H8v-3H4v-1h4z'),
 p('#66ad80','M8 13h16v3h4v4h-4v3H8v-3H4v-4h4z'),
 p('#5c95c4','M8 22h16v4h-4v2H8v-3H4v-3h4z')], 'ONLYOFFICE’s three overlapping orange, green and blue sheets')
add('wps-office2019-kprometheus',tile('#d35c54','#9d3c3b')+[
 p(PAPER,'M6 9h4v10h3v-7h6v7h3V9h4v15h-7v-6h-3v6H9v-5H6z')], 'WPS’s white angular W on its red tile')
add('org.zotero.Zotero',tile('#e4e2db','#b3b5b5')+lettering('Z','#a84a48',x=13), 'Zotero’s strong red Z on a pale tile')
add('net.cozic.joplin_desktop',tile('#4e86ba','#335c8c')+lettering('J',PAPER,x=13), 'Joplin’s pale J on a blue notebook-like tile')
add('com.logseq.Logseq',tile('#293e48','#1b2b35')+[
 r('#9bd4d5',7,9,5,5),r('#9bd4d5',7,19,5,5),r('#9bd4d5',16,9,10,3),r('#9bd4d5',16,19,10,3)], 'Logseq’s two cyan outline bullets with paired broad text bars')
add('com.zettlr.Zettlr',tile('#629b8e','#417267')+lettering('Z',PAPER,x=13), 'Zettlr’s strong pale Z on its green field')
add('io.anytype.anytype',tile('#e7e4da','#b6b7b1')+[
 r(INK,7,7,8,8),p(INK,'M21 7h3v3h3v5H17v-5h4z'),p(INK,'M10 19h4v3h3v5H7v-5h3z'),r(INK,20,20,7,7)], 'Anytype’s four contrasting geometric forms')
add('io.appflowy.AppFlowy',tile('#e8e5de','#b8b9b4')+[
 p('#6bb6a3','M7 7h6v7H7zM14 14h5v6h-5zM20 7h6v7h-6zM8 21h6v6H8zM20 21h6v6h-6z')], 'AppFlowy’s five separated green brand blocks')
add('rest.insomnia.Insomnia',disc('#7965c0','#51458e')+[
 p(PAPER,'M12 6h9v3h-7v4h-3v7h3v3h9v3H11v-3H7V12h2V8h3z')], 'Insomnia’s pale crescent with a broad open right side')
add('com.getpostman.Postman',disc('#df8b59','#b6603f')+[
 p(PAPER,'M22 5h4v4h-3v3h-3v3h-3v3h-3v3h-4v4H6v-5h4v-3h3v-3h3v-3h3V8h3z'),
 p('#e8b98e','M8 22h4v3H8z')], 'Postman’s diagonal pale tool mark on orange')
add('com.usebruno.Bruno',tile('#967957','#6c533c')+[
 p('#ddc59d','M8 10h4V7h9v3h4v12h-4v4H11v-4H7V12h1z'),p('#544337','M6 9h5v9H6zM21 9h5v9h-5z'),r(INK,12,14,2,3),r(INK,19,14,2,3),r(INK,14,20,5,3)], 'Bruno’s tan dog face with broad dark ears')
add('io.hoppscotch.Hoppscotch',tile('#72b6a3','#4b8a78')+[
 p('#dce8b8','M5 11h7v-4h8v4h7v12h-6v3H11v-3H5z'),r(INK,9,14,3,3),r(INK,20,14,3,3),r('#72b6a3',13,21,7,2)], 'Hoppscotch’s green frog face with widely separated eyes')
# Familiar object drawings for desktop utilities and KDE's subject-based apps.
# Related apps share a visual family only when they represent the same object.
def object_art(kind,c=BLUE):
 if kind=='terminal':return screen('#28363e',c)+mark('terminal',PAPER)
 if kind=='calculator':return [r(INK,5,2,22,28),r('#bfc6cc',6,3,20,26),r('#779477',8,5,16,6),r('#263d33',17,7,5,2)]+[r(c if x==20 else '#59616b',x,y,4,4) for x,y in [(8,14),(14,14),(20,14),(8,20),(14,20),(20,20)]]
 if kind=='clipboard':return [p(INK,'M8 3h5V1h6v2h5v3h4v24H4V6h4z'),r('#b69766',5,7,22,22),r(PAPER,7,9,18,18),r('#7b6a54',9,3,14,6),r('#d5d3c7',13,3,6,3),r(c,10,13,12,2),r(c,10,18,9,2),r(c,10,23,11,2)]
 if kind=='text':return paper(c)+[r(c,9,10,12,2),r(c,9,15,14,2),r(c,9,20,9,2)]
 if kind=='notebook':return [r(INK,5,3,23,26),r(c,6,4,21,24),r('#e7dcc1',9,6,16,20),r('#9c977f',7,4,2,24),r(INK,3,7,5,2),r(INK,3,14,5,2),r(INK,3,21,5,2),r(c,12,11,10,2),r(c,12,16,8,2),r(c,12,21,9,2)]
 if kind=='mail':return [p(INK,'M2 7h28v22H2z'),r('#e5e2d7',3,8,26,20),p(c,'M4 9h24v3h-4v3h-4v3h-8v-3H8v-3H4z'),p('#faf5e8','M4 14h4v3h4v3h8v-3h4v-3h4v13H4z'),r('#bac1c5',4,26,24,1)]
 if kind=='calendar':return [r(INK,3,5,26,25),r('#ecece2',4,6,24,23),r(c,4,6,24,7),r(INK,9,2,2,7),r(INK,21,2,2,7)]+[r('#7e929a',x,y,4,4) for x,y in [(7,16),(14,16),(21,16),(7,23),(14,23)]]+[r(c,21,23,4,4)]
 if kind=='address':return [r(INK,5,2,23,28),r('#caa165',6,3,21,26),r('#e8d5b3',9,5,15,22),r('#806847',7,3,2,26),r(c,25,7,3,4),r(c,25,16,3,4),r(c,13,8,7,6),p(c,'M12 17h9v3h2v4H10v-4h2z')]
 if kind=='wallet':return [p(INK,'M5 5h20v4h4v19H3V8h2z'),r('#b6854f',5,6,19,4),r('#c9975e',4,10,24,17),r('#986b40',5,24,22,2),r(INK,19,14,10,9),r('#d9b471',20,15,8,7),r('#e5d9a2',22,17,3,3)]
 if kind=='database':return [p(INK,'M7 3h18v2h4v22h-4v3H7v-3H3V5h4z'),r(c,4,6,24,20),r('#cfdbdf',8,4,16,4),r('#a4c0c8',5,6,22,4),p('#284d66','M4 12h4v2h16v-2h4v4h-4v2H8v-2H4zM4 22h4v2h16v-2h4v4h-4v3H8v-3H4z')]
 if kind=='spreadsheet':return paper(c)+[r(c,9,10,14,13),r('#cfe1c5',11,12,4,3),r('#cfe1c5',17,12,4,3),r('#cfe1c5',11,17,4,4),r('#cfe1c5',17,17,4,4)]
 if kind=='slides':return paper(c)+[r(c,8,10,16,13),r('#f7d8a6',10,12,12,9),r(c,11,17,2,3),r(c,15,15,2,5),r(c,19,13,2,7)]
 if kind=='chart':return [r(INK,4,3,2,26),r(INK,4,27,25,2),r(c,9,17,4,9),r(c,16,11,4,15),r(c,23,5,4,21),r('#abc9d2',10,18,2,8),r('#abc9d2',17,12,2,14)]
 if kind=='folder':return folder(c)
 if kind=='package':return [p(INK,'M6 4h20v4h3v20H3V8h3z'),p('#d3ac73','M7 5h18v4h3v18H4V9h3z'),r('#edcc91',5,9,22,15),r('#aa814e',14,5,4,23),r('#f1dbab',15,6,2,16),r('#7b6048',7,21,5,3)]
 if kind=='drive':return [p(INK,'M7 4h18v5h3v5h2v15H2V14h2V9h3z'),p('#b5c0ca','M8 5h16v5h3v5h2v13H3V15h2v-5h3z'),r('#dee3e3',5,17,22,8),r('#657785',5,25,22,2),r(c,7,20,3,3),r('#455361',23,20,3,3)]
 if kind=='chip':return [p(INK,'M9 6h14v3h3v14h-3v3H9v-3H6V9h3z'),r('#8fa2ad',8,8,16,16),r('#485b63',10,10,12,12)]+[r('#667780',x,y,w,h) for x,y,w,h in [(11,2,2,5),(19,2,2,5),(11,25,2,5),(19,25,2,5),(2,11,5,2),(2,19,5,2),(25,11,5,2),(25,19,5,2)]]+[r(c,12,12,8,8)]
 if kind=='keyboard':return [r(INK,2,9,28,18),r('#bfc4c8',3,10,26,16)]+[r('#56616b',x,y,3,3) for x,y in [(5,12),(10,12),(15,12),(20,12),(25,12),(5,17),(10,17),(15,17),(20,17),(25,17)]]+[r(c,9,22,14,2)]
 if kind=='mouse':return [p(INK,'M11 3h10v3h4v17h-3v5H10v-5H7V6h4z'),p('#c3cbd0','M12 4h8v3h4v16h-3v4H11v-4H8V7h4z'),r(INK,15,4,2,11),r(INK,8,14,16,2),r(c,17,6,5,7)]
 if kind=='speaker':return [r(INK,5,3,22,27),r('#46535e',6,4,20,25),p('#aebcc8','M11 8h10v3h3v11h-3v4H11v-4H8V11h3z'),p('#293b4a','M12 11h8v2h2v8h-2v3h-8v-3h-2v-8h2z'),r(c,13,14,6,7)]
 if kind=='mic':return mark('mic',INK)+[r('#a9bac8',11,6,10,12),r(c,13,7,6,9),r('#93a4b4',12,27,8,2)]
 if kind=='headphones':return [p(INK,'M10 3h12v3h4v5h3v17h-8V16h2v-5h-3V8h-8v3H9v5h2v12H3V11h3V6h4z'),p(c,'M10 4h12v3h3v5h3v15h-6v-9h2v-7h-3V7H11v4H8v7h2v9H4V12h3V7h3z')]
 if kind=='cd':return disc('#c7cdd5','#94a6b5')+[p('#e8e9df','M10 5h7v8H8v-3h2z'),p('#a7bfd3','M20 17h7v5h-3v3h-4z'),r(INK,12,12,8,8),r('#eef0eb',14,14,4,4)]
 if kind=='camera':return [p(INK,'M10 4h12v5h7v20H3V9h7z'),r('#566672',4,10,24,18),r('#9aaab5',11,5,10,5),r('#d2dadd',24,12,3,2),p('#a4bac7','M12 12h8v3h3v7h-3v3h-8v-3H9v-7h3z'),r('#2d526d',12,15,8,7),r(c,13,16,3,3)]
 if kind=='picture':return [r(INK,2,4,28,25),r('#d8caa7',3,5,26,23),r('#8bc6dd',5,7,22,18),r('#ebca61',20,9,4,4),p(c,'M5 21h3v-4h4v-4h4v5h4v3h7v4H5z'),r('#a78755',3,26,26,2)]
 if kind=='palette':return [p(INK,'M8 3h16v3h4v6h2v11h-4v5h-9v-5h-5v5H7v-3H3V9h3V6h2z'),p('#d6b985','M9 4h14v3h4v6h2v9h-4v5h-7v-5h-7v5H8v-3H4V10h3V7h2z'),r('#cf655d',9,8,4,4),r('#67a0c2',6,16,4,4),r('#6da576',20,9,4,4),r('#e6c25e',20,19,4,4)]
 if kind=='paintbrush':return mark('brush',INK)+[p('#aa754b','M22 5h3v3h-3v4h-4v4h-3v-3h3V9h4z'),r('#a8bbc4',11,16,5,4),p(c,'M9 19h5v3h-3v3H6v-2h3z')]
 if kind=='pencil':return mark('pencil',INK)+[p('#e6bd54','M22 6h3v2h-3v3h-3v3h-3v3h-3v3h-3v3H7v-2h3v-3h3v-3h3v-3h3V9h3z'),r('#d98f86',23,5,3,3)]
 if kind=='magnifier':return mark('magnify',INK)+[p('#9ecbdc','M10 7h8v2h4v9h-3v3h-8v-3H7v-8h3z'),r(PAPER,11,9,6,2),p(c,'M23 23h3v3h2v3h-3v-3h-2z')]
 if kind=='binoculars':return [p(INK,'M7 4h7v9h4V4h7v9h3v15H4V13h3z'),r('#5e666e',8,5,5,13),r('#5e666e',19,5,5,13),r('#768894',5,15,10,12),r('#768894',17,15,10,12),r('#293946',7,19,6,6),r('#293946',19,19,6,6),r(c,8,20,3,3),r(c,20,20,3,3)]
 if kind=='flask':return mark('flask',INK)+[p('#c4d9de','M14 6h4v10h3v4h3v6H8v-6h3v-4h3z'),p(c,'M11 20h10v3h3v3H8v-3h3z'),r('#e6efdf',14,17,3,3)]
 if kind=='atom':return [
  p('#52636f','M8 10h3v4h5v-4h3v6h-3v5h-4v-3H8zM20 12h4v9h-4z'),
  p(INK,'M4 4h7v2h3v7h-3v3H4v-3H1V6h3zM22 3h6v3h3v6h-3v3h-6v-3h-3V6h3zM13 20h8v3h3v6h-3v2h-8v-2h-3v-6h3z'),
  p(c,'M5 5h5v2h3v5h-3v3H5v-3H2V7h3z'),
  p('#93ad82','M23 4h4v3h3v4h-3v3h-4v-3h-3V7h3z'),
  p('#c18b73','M14 21h6v3h3v4h-3v2h-6v-2h-3v-4h3z')]

 if kind=='globe':return disc('#6cafd3','#4381ad')+[p('#8dbb75','M10 5h8v3h-4v4h-4v4H5v-5h2V7h3zM20 15h7v6h-3v5h-5v-5h-3v-4h4z'),r('#b9dce2',14,4,5,2)]
 if kind=='network':return [r(INK,11,2,10,10),r('#8fb3c3',12,3,8,8),r(INK,15,12,2,7),r(INK,7,17,18,2),r(INK,7,18,2,5),r(INK,23,18,2,5),r(INK,2,22,13,8),r(INK,18,22,12,8),r(c,3,23,11,6),r(c,19,23,10,6)]
 if kind=='clock':return disc('#e8e8df','#bdc2bf')+[p(INK,'M15 7h2v9h7v2h-9z'),r(c,15,4,2,2),r(c,5,15,2,2),r(c,25,15,2,2),r(c,15,25,2,2)]
 if kind=='stopwatch':return [r(INK,12,1,8,4),r(INK,15,5,2,3)]+[p(INK,'M10 7h12v3h4v4h2v10h-3v4h-5v3h-8v-3H7v-4H4V14h2v-4h4z'),p('#a9bdc6','M11 8h10v3h4v4h2v8h-3v4h-5v3h-6v-3H8v-4H5v-8h2v-4h4z'),r('#304c5e',10,13,12,12),r(c,15,14,2,7),r(c,17,19,4,2)]
 if kind=='bell':return mark('bell',INK)+[p('#e9bb59','M14 6h4v3h3v3h2v10h3v1H6v-1h3V12h2V9h3z'),r('#ba863d',10,20,13,2),r('#ebc76f',14,27,4,1)]
 if kind=='gear':return [
  p(INK,'M11 5h10v3h3v3h3v10h-3v3h-3v3H11v-3H8v-3H5V11h3V8h3zM12 2h8v3h-8zM12 27h8v3h-8zM2 12h3v8H2zM27 12h3v8h-3zM5 5h5v5H5zM22 5h5v5h-5zM5 22h5v5H5zM22 22h5v5h-5z'),
  p('#a7b4bd','M12 6h8v3h3v3h3v8h-3v3h-3v3h-8v-3H9v-3H6v-8h3V9h3zM13 3h6v3h-6zM13 26h6v3h-6zM3 13h3v6H3zM26 13h3v6h-3zM6 6h3v3H6zM23 6h3v3h-3zM6 23h3v3H6zM23 23h3v3h-3z'),
  r(INK,11,11,10,10),r(c,13,13,6,6)]
 if kind=='shield':return mark('shield',INK)+[p(c,'M15 6h2v2h8v9h-2v4h-3v3h-3v3h-2v-3h-3v-3H9v-4H7V8h8z'),p('#b6d4da','M15 8h2v15h-2v-3h-3v-3h-2v-7h5z')]
 if kind=='lock':return [p(INK,'M11 3h10v3h3v9h4v15H4V15h4V6h3z'),p('#a7b9c6','M12 4h8v3h3v8h-4V8h-6v7H9V7h3z'),r(c,5,16,22,13),r('#e9d09c',14,20,4,3),r('#e9d09c',15,23,2,3)]
 if kind=='key':return mark('key',INK)+[p('#e4bc59','M19 6h6v3h3v6h-3v3h-7v3h-3v3h-4v3H6v-4h4v-3h3v-3h3V9h3zM20 8v7h6V8z')]
 if kind=='ruler':return [r(INK,2,8,28,16),r('#e7bf65',3,9,26,14)]+[r('#876535',x,10,2,h) for x,h in [(5,7),(10,4),(15,7),(20,4),(25,7)]]
 if kind=='flag':return mark('flag',INK)+[r('#a4b2bb',8,5,1,22),p(c,'M10 6h13v4h3v8H15v-3h-5z')]
 if kind=='gamepad':return mark('gamepad',INK)+[p('#b7c0c6','M9 10h14v2h3v4h2v8h-4v-4H8v4H4v-8h2v-4h3z'),r(INK,8,14,8,2),r(INK,11,11,2,8),r(c,21,13,3,3),r(c,18,17,3,3)]
 if kind=='chess':return [p(INK,'M12 2h9v4h4v9h-4v7h4v4h3v4H4v-4h3v-4h4v-6H5v-6h3V6h4z'),p(c,'M13 3h7v4h4v7h-4v9h4v4h3v2H5v-2h3v-4h4v-8H6v-4h3V7h4z'),r(PAPER,15,7,3,3)]
 if kind=='dice':return [r(INK,4,3,24,26),r('#e5e4d8',5,4,22,24),r('#bfc3c1',5,25,22,3)]+[r(c,x,y,4,4) for x,y in [(8,7),(20,7),(14,14),(8,21),(20,21)]]
 if kind=='cards':return [p(INK,'M2 5h18v4h4v3h5v17H9v-3H5V14H2z'),r('#547c9d',3,6,16,20),r('#c5cfce',6,10,17,18),r(PAPER,10,13,18,15),p(INK,'M17 15h4v3h3v4h-3v3h-2v-3h-5v-4h3z')]
 if kind=='bomb':return [p(INK,'M19 2h6v4h-3v4h4v4h3v11h-4v4H9v-4H5V14h3v-4h9V6h2z'),p('#52666c','M10 11h12v4h5v9h-3v4H10v-4H6v-9h4z'),r('#c0d3d4',10,13,4,3),p('#df9c4d','M20 3h4v2h-3v4h-3V6h2z')]
 if kind=='gem':return [
 p(INK,'M9 3h14v3h4v4h3v5h-3v4h-4v4h-4v5h-6v-5H9v-4H5v-4H2v-5h3V6h4z'),
 p(c,'M10 4h12v3h4v4h3v3h-3v4h-4v4h-4v5h-4v-5h-4v-4H6v-4H3v-3h3V7h4z'),
 p('#e5c8d4','M10 5h10v3h-7v4H5v-2h2V8h3z'),
 p('#87576e','M17 13h10v2h-3v4h-4v4h-3z')]

 if kind=='tetris':return [r(INK,2,3,28,26)]+[r(col,x,y,7,7) for x,y,col in [(3,4,BLUE),(12,4,RED),(21,4,GOLD),(3,13,BLUE),(12,13,GOLD),(21,13,GOLD),(3,22,GREEN),(12,22,GREEN),(21,22,PURPLE)]]
 if kind=='gridgame':return [r(INK,3,3,26,26),r('#e4d9bc',4,4,24,24)]+[r('#b69c70',x,y,6,6) for x,y in [(4,4),(16,4),(10,10),(22,10),(4,16),(16,16),(10,22),(22,22)]]+[r(c,11,11,4,4),r(c,23,23,4,4)]
 if kind=='mahjong':return [r(INK,5,2,22,28),r('#e7dcc2',6,3,20,26),r('#b8a37d',7,26,18,2),p(c,'M15 6h2v5h7v3h-7v9h-2v-9H8v-3h7z'),r(c,10,18,3,6),r(c,20,18,3,6)]
 if kind=='recycle':return [p(INK,'M11 2h10v5h5v7h4v8h-5v7H14v-4H4v-8H1V9h7V5h3z'),p(c,'M12 3h8v5h5v5h4v8h-5v7h-9v-5h6v-4h-9v5H5v-8H2v-6h7V6h3z'),r('#c0d2b4',12,11,8,8)]
 if kind=='brushgrid':return object_art('picture',c)+[p('#b36555','M22 15h4v3h-3v3h-3v3h-3v3h-4v-4h3v-3h3v-3h3z')]
 if kind=='film':return mark('film',INK)+[r('#566e82',11,7,10,18),p(c,'M13 10h3v3h3v4h-3v3h-3z'),r('#c2cdd3',7,8,2,3),r('#c2cdd3',7,15,2,3),r('#c2cdd3',23,8,2,3),r('#c2cdd3',23,15,2,3)]
 if kind=='chartline':return [r('#a8b8c0',7,5,1,21),r('#a8b8c0',7,23,22,1),r(INK,5,3,2,25),r(INK,5,26,24,2),p(c,'M8 21h4v-4h4v-7h4V6h3v8h3v7h3v3h-5v-7h-3v-5h-2v8h-4v4H8z')]

 if kind=='map':return [p(INK,'M2 5h9v3h10V4h9v24h-9v3H11v-3H2z'),r('#c8d5a8',3,6,7,21),r('#94bc95',11,9,9,21),r('#c8d5a8',21,5,8,22),p('#76b5d1','M3 15h8v3h9v-5h9v4h-6v5H10v-3H3z'),p('#e8d88b','M8 6h2v21H8zM18 9h2v21h-2z')]
 if kind=='train':return [p(INK,'M8 2h16v3h4v21h-3v4h-5v-3h-8v3H7v-4H4V5h4z'),r('#c5d0d6',5,6,22,19),r('#457b9e',7,8,18,10),r('#a5d2df',9,10,6,5),r('#a5d2df',17,10,6,5),r(c,6,21,20,3),r('#e8d190',8,19,3,2),r('#e8d190',21,19,3,2)]
 if kind=='plane':return [p(INK,'M13 2h6v10h4v3h6v7H19v8h-6v-8H3v-7h6v-3h4z'),p('#b3c9d4','M14 3h4v11h5v3h5v4H18v8h-4v-8H4v-4h5v-3h5z'),r(c,14,5,4,16)]
 if kind=='boat':return [p(INK,'M5 17h8V3h5v14h12v6h-4v4h-5v3H9v-3H5v-4H2v-6h3z'),p('#d1dbe0','M14 5h3v12h-3zM11 7h2v10H5v-3h3v-4h3zM18 7h3v4h3v6h-6z'),p(c,'M3 18h26v4h-4v4h-5v3H10v-3H6v-4H3z')]
 raise KeyError(kind)

# Per-key assignments are explicit. There is no generic fallback drawing.
for names,kind,c in [
 ('accessories-calculator org.gnome.Calculator','calculator','#4e8db9'),
 ('accessories-text-editor kwrite','text','#4d85b2'),('kate','text','#477fa6'),
 ('nota','notebook','#6e8a9a'),('buho','notebook','#d29a55'),('knotes','notebook','#d4b052'),
 ('org.kde.yakuake yakuake','terminal','#478fbd'),('utilities-terminal mini.xterm','terminal','#809ea7'),
 ('klipper','clipboard','#698c9e'),('calligraplanwork korgac','clipboard','#70936b'),
 ('calligrawords','text','#7197a9'),('libreoffice-writer','text','#428ab8'),
 ('libreoffice-calc','spreadsheet','#609b63'),('libreoffice-impress','slides','#d07f4a'),
 ('libreoffice-draw','picture','#c69e4c'),('libreoffice-base','database','#a475b5'),
 ('libreoffice-math','chartline','#be618b'),('libreoffice-startcenter','text','#8d9598'),
 ('calligrakexi','database','#56a090'),('calligrakarbon','paintbrush','#6f9b9e'),
 ('kaddressbook','address','#c59d64'),('kmail internet-mail','mail','#4a9dcc'),
 ('org.gnome.Evolution','mail','#648eab'),('com.getmailspring.Mailspring','mail','#73a5b4'),
 ('kube-mail','mail','#649e9d'),('kalarm','bell','#e3b257'),
 ('calindori org.kde.merkuro.calendar','calendar','#c76c73'),('meeting-organizer kontact','calendar','#5998a9'),
 ('korg-todo zanshin','clipboard','#6c9f7b'),('org.kde.kongress','address','#d5ae5b'),
 ('org.kde.kclock ktimer kronometer','stopwatch','#4c9cab'),('ktimetracker','clock','#6ea28a'),
 ('ktip','clock','#6299bd'),('activity-log-manager','clock','#bda15d'),
 ('org.kde.dolphin system-file-manager','folder','#6ba0ca'),('knetattach','network','#649cc6'),
 ('smb4k','network','#7faab8'),('kwalletmanager plasmavault','wallet','#b78b56'),
 ('org.kde.ark io.github.peazip.PeaZip','package','#bd9c65'),
 ('apper muon synaptic system-software-install','package','#b2966d'),
 ('kubuntu-manage-software plasmadiscover','package','#62a0c5'),
 ('driver-manager','chip','#6f9d8c'),('hwinfo','chip','#5d9bc3'),('ibus-setup keyboard-input-method','keyboard','#5997b5'),
 ('org.kde.ktouch','keyboard','#739a75'),('org.freedesktop.Piper','mouse','#dcab65'),
 ('multimedia-volume-control kmix','speaker','#5a8d9b'),('audio-input-microphone dsnote','mic','#5696b5'),
 ('internet-telephony plasma-mobile-phone','speaker','#779ba5'),
 ('kamoso','camera','#6796ad'),('image-viewer gwenview','picture','#809fb2'),
 ('org.kde.kolourpaint','palette','#7aa8b4'),('kcolorchooser','palette','#77a5bb'),
 ('photolayoutseditor','picture','#a87aa8'),('kphotoalbum','picture','#d2ab67'),
 ('kfind','binoculars','#7e9cae'),('kmag','magnifier','#66a6bf'),('org.xfce.appfinder','magnifier','#4a91bd'),
 ('utilities-log-viewer','clipboard','#667f91'),('skanpage','text','#5f9b9e'),
 ('okteta','text','#67a678'),('kdf kwikdisk','drive','#68b4a4'),('ntfs-config','drive','#71a2bd'),
 ('partitionmanager','drive','#83a97a'),('kfloppy','drive','#c3a15d'),('usb-creator-kde','drive','#69aa9e'),
 ('balena-etcher','drive','#69b585'),('k3b','cd','#d6795a'),('juk','cd','#d98b64'),
 ('kaffeine dragonplayer kmplayer','film','#5e9abb'),('phonon-gstreamer','speaker','#6cba9b'),
 ('kmouth','speaker','#7cac70'),('sweeper','recycle','#b16d62'),
 ('krename','pencil','#d3a555'),('kimagemapeditor','brushgrid','#6d9bba'),
 ('khangman','pencil','#6b97b4'),('kile','pencil','#b188b4'),('kxstitch','brushgrid','#b96f70'),
 ('symboleditor','brushgrid','#89aa9a'),('kwave','speaker','#62a993'),('minuet','keyboard','#8a74ae'),
 ('kanagram','clipboard','#699494'),('kiten','book','#c26a64'),
 ('labplot kmplot','chartline','#538caf'),('cantor','chartline','#9c835b'),
 ('kalzium katomic','atom','#699fbe'),('kdesrc-build','flask','#82ad74'),
 ('kgeography','globe','#72b390'),('internet-web-browser kubuntu-web-link web-links','globe','#67a2c8'),
 ('marble','globe','#5aa5ce'),('puremaps','map','#7aa26a'),('ktrip','train','#6094b3'),('kirogi','plane','#71b1b9'),
 ('kuser','address','#69a0be'),('kde-im-log-viewer','text','#5ca2c0'),
 ('krdc org.remmina.Remmina','network','#689faf'),('kwin','terminal','#9daeb5'),
 ('utilities-system-monitor htop nvtop','chart','#75aa72'),('utilities-energy-monitor','chartline','#6faa80'),
 ('preferences-system-network','network','#64a6b4'),('preferences-system preferences-desktop','gear','#749bb3'),
 ('breeze-settings','gear','#7ca6b8'),('firewall-config','shield','#c77965'),
 ('kalgebra kalgebrabackend','chartline','#a38e6d'),('octave octavebackend','chartline','#57a4c2'),
 ('kblackbox','cube','#588377'),('kblocks','tetris','#6d95ae'),('bovo','gridgame','#6991ae'),
 ('fifteenpuzzle ksudoku','gridgame','#74a6ac'),('kiriki kjumpingcube','dice','#bc7367'),
 ('knights','chess','#b69777'),('kpat','cards','#617f9d'),('kmahjongg kajongg kshisen','mahjong','#b8685c'),
 ('bomber granatier kmines','bomb','#a3b4bc'),('kdiamond klines skladnik','gem','#c6798c'),
 ('applications-games','gamepad','#7b8bb2'),('kapman','gamepad','#d0ad59'),
 ('ksirk','flag','#b56c63'),('kolf','flag','#6aa66d'),('kfourinline','gridgame','#c66b61'),
 ('kmymoney skrooge skrooge-initial skrooge-black fr.free.Homebank','wallet','#c8a05b'),
 ('org.gnucash.GnuCash','spreadsheet','#9ca67a'),('org.pgadmin.pgadmin4','database','#699abb'),
 ('io.beekeeperstudio.Studio','database','#d0a85e'),('mysql-workbench','database','#5197b1'),
 ('dbeaver','database','#a48b6c'),('akregator kblogger','rss','#df965b'),
 ('blogilo','globe','#9b83ba'),('kget state-download','download','#5e9fc7'),
 ('org.kde.qrca','camera','#7ba5ad'),('showinfo','text','#77a0b0'),
 ('preferences-desktop-font-installer kfontview','text','#859295'),
 ('help-browser','shield','#d38b7d'),('org.gnome.Boxes virt-manager','cube','#6ba5bd'),
 ('virtualbox','cube','#7eabc1'),('org.kde.kontrast','pencil','#68b393'),
 ('org.kde.filelight filelight','cd','#57b6ad'),('it.mijorus.gearlever','gear','#9caeb6'),
 ('accessories-character-map','keyboard','#888b9d'),('plank','boat','#729ac6'),
 ]:
 # Dedicated book and download families follow below; others are direct objects.
 if kind=='book':art=paper(c)+[r(c,8,8,3,15),r(c,14,10,9,2),r(c,14,15,7,2)]
 elif kind=='rss':art=tile('#df965b','#b06939')+mark('rss',PAPER)
 elif kind=='download':art=disc('#c9d9de','#9bb5c3')+mark('download',c)
 elif kind=='cube':art=mark('cube',INK)+[p(c,'M14 4h4v2h4v2h4v2h2v12h-4v3h-6v3h-4v-3H8v-3H4V10h2V8h4V6h4z'),p('#aed4dd','M14 5h4v2h4v2h4v2H16v4h-2v-4H6V9h4V7h4z'),r('#3e6783',15,15,2,12)]
 else:art=object_art(kind,c)
 add(names,art,'Redrawn '+kind+' silhouette with broad steps, quiet rim and purposeful contrast')
# Password managers, browsers, source-control and engineering identities.
add('1password',disc('#5b98c8','#3b6896')+[
 p(PAPER,'M11 6h10v3h3v14h-3v3H11v-3H8V9h3z'),r('#38658d',14,11,4,7),r('#38658d',15,18,2,5)], '1Password’s white keyhole ring on blue')
add('bitwarden',tile('#4689c6','#2e5f95')+[
 p(PAPER,'M6 7h20v11h-3v4h-4v4h-6v-4H9v-4H6z'),p('#4689c6','M16 9h8v8h-3v4h-5z')], 'Bitwarden’s split white shield, with a clear blue half')
add('keepassxc',tile('#6c9d65','#4a7045')+mark('key',PAPER), 'KeePassXC’s pale key on green with open square counter')
add('fingerprint-gui',disc('#b65b91','#823c6b')+[
 p(PAPER,'M11 6h10v2h4v4h2v11h-2V12h-3V9H10v3H7v10H5V12h3V8h3zM12 11h8v2h3v10h-2V14H11v11H9V14h3zM14 16h4v11h-2v-9h-2v8h-2V16z')], 'Fingerprint’s nested ridges with spaced two-cell turns')
add('opera',[
 p(INK,'M10 2h12v3h4v4h3v14h-3v4h-4v3H10v-3H6v-4H3V9h3V5h4z'),
 p('#ca4b55','M10 3h12v3h4v4h2v12h-2v4h-4v3H10v-3H6v-4H4V10h2V6h4z'),
 p('#f07a7d','M10 4h8v3h-7v4H8v10h2v5h-3v-4H5V10h2V7h3z'),
 p(PAPER,'M12 7h8v3h3v12h-3v3h-8v-3H9V10h3z')], 'Opera’s red open O, with broad side pillars and a large counter')
add('com.vivaldi.Vivaldi',tile('#c95d64','#943e4d')+[
 p(PAPER,'M7 9h4v5h3v5h4v-5h3V9h4v7h-3v5h-3v4h-6v-4h-3v-5H7z')], 'Vivaldi’s white broad V and separated dot-like right arm')
add('brave-browser',[
 p(INK,'M8 2h16v3h5v6h-2v12h-4v4h-4v4h-6v-4H9v-4H5V11H3V5h5z'),
 p('#dc8b43','M9 3h14v3h5v4h-2v12h-4v4h-4v4h-4v-4h-4v-4H6V10H4V6h5z'),
 p('#f7d6a1','M10 8h12v3h3v8h-4v4h-3v4h-4v-4h-3v-4H7v-8h3z'),
 p('#9e5c35','M10 12h4v3h-4zM18 12h4v3h-4zM14 18h4v5h-4z')], 'Brave’s orange lion shield with a pale angular face')
add('microsoft-edge',disc('#3d9ab8','#2d6d97')+[
 p('#78c9be','M10 4h12v2h4v5h-4V9H12v3H9v7H5v-8h2V7h3z'),
 p('#4389c9','M12 11h9v3h5v7h-6v-3H10v5h12v4H10v-3H6v-7h3v-4h3z'),
 p('#c2e2dd','M13 14h7v2h3v3H12v-3h1z')], 'Edge’s blue-green curled wave with a large open centre')
add('thunderbird',disc('#4086bd','#2a588e')+[
 p('#80bde1','M8 5h12v3h6v5h-4v-3H12v3H8v7h4v4h10v3H11v-3H6v-5H4V11h4z'),
 p(PAPER,'M10 13h16v12H10z'),p('#b8d3df','M11 14h14v3h-3v3h-8v-3h-3z'),
 p('#315b8a','M20 7h5v3h3v3h-7z'),r(PAPER,22,8,2,2)], 'Thunderbird’s blue bird wrapping a pale envelope')
add('eu.betterbird.Betterbird',disc('#8e7db8','#62538e')+[
 p(PAPER,'M10 13h16v12H10z'),p('#d8cce7','M11 14h14v3h-3v3h-8v-3h-3z'),
 p('#d5cfed','M8 6h13v3h5v4h-5v-3h-9v3H8v7h4v4H9v-3H5V11h3z'),p('#b19a61','M23 9h4v4h-4z')], 'Betterbird’s pale bird and envelope in its lavender palette')
add('falkon',disc('#b6a3ce','#85709d')+[
 p(PAPER,'M9 7h11v3h5v3h3v3H15v3h-4v5H7v-8h3v-4h-3V9h2z'),p('#e0b44d','M21 11h5v3h-5z'),r('#464351',17,9,3,2)], 'Falkon’s pale bird head and gold hooked beak')
add('konqueror rekonq',disc('#67a8c8','#42799d')+[
 p('#d7e2df','M7 9h7V6h10v3h4v5h-8v3h-5v4H9v5H5v-8h5v-4H6V9h1z'),r('#317d99',19,9,3,2)], 'Blue browser dragon with a pale stepped muzzle')
add('amarok',disc('#4b99c2','#2b6894')+[
 p('#c5e3e7','M6 7h4v3h10v-3h6v7h-3v5h-3v5h-8v-3H8v-6H5v-4h1z'),
 p('#528fba','M11 15h8v4h-3v3h-5z'),r(INK,19,10,3,2)], 'Amarok’s pale wolf silhouette on its blue disc')
add('alligator',tile('#dd9853','#ab6c36')+[
 p('#65a585','M7 7h4v7h14v3h3v5H15v4H8v-4H5V12h2z'),r('#c9dcac',9,10,3,3),r(INK,10,10,2,2),r(PAPER,18,18,3,2),r(PAPER,23,18,3,2)], 'Green alligator with a long stepped muzzle and square teeth')
add('choqok',tile('#80ac54','#5d7c3c')+[
 p('#cee2ad','M7 5h6v7h-3v3H5V8h2zM20 5h6v10h-5v-3h-3V8h2z'),r(INK,9,8,3,3),r(INK,21,8,3,3),
 p('#e9bd57','M12 16h11v3h-5v4h-5v-3H9v-2h3z')], 'Choqok’s green bird face with large eyes and a gold beak')
add('chatgpt',tile('#5d9d88','#3d705f')+[
 p(PAPER,'M12 5h9v3h4v4h3v8h-4v5h-6v3h-8v-4H6v-5H3v-9h4V7h5z'),
 p('#5d9d88','M13 8h7v3h4v7h-3v5h-6v2h-4v-4H8v-4H6v-5h4V9h3z'),
 p(PAPER,'M12 10h2v7h8v2H12zM17 7h2v8h-9v-2h7zM8 18h2v3h7v-3h2v5H8z'),
 p(PAPER,'M21 10h2v10h-2z')], 'Six-part ChatGPT knot rebuilt as a compact stepped interlock with open gaps')
add('cc.arduino.IDE2',tile('#429d9f','#2c7279')+[
 p(PAPER,'M6 10h7v3h6v-3h7v3h3v7h-3v3h-7v-3h-6v3H6v-3H3v-7h3z'),
 p('#429d9f','M7 13h5v7H7zM20 13h5v7h-5z'),r(PAPER,8,16,3,2),r(PAPER,21,16,3,2),r(PAPER,22,15,1,4)], 'Arduino infinity loops with clear minus and plus marks')
add('android-studio',disc('#729b73','#4f7554')+[
 p('#b9d1a1','M11 6h10v3h3v6H8V9h3zM9 4h2v3H9zM21 4h2v3h-2z'),r(INK,11,10,2,2),r(INK,19,10,2,2),
 p('#dce3d4','M14 13h4v5h3v4h3v5h-4v-4h-3v-4h-2v4h-3v4H8v-5h3v-4h3z')], 'Android Studio’s green robot and broad pale drafting compass')
add('io.qt.QtCreator',tile('#6ca35d','#4b7442')+lettering('QT',PAPER), 'Qt Creator’s pale QT in the green brand field')
add('org.eclipse.Java',disc('#57557f','#383858')+[
 p('#dc9b54','M6 10h7v3H5zM4 15h14v3H3zM6 21h7v2H6z'),
 p('#d7d4df','M13 8h10v2h3v3H13zM11 15h17v3H11zM13 20h13v3h-3v2H13z')], 'Eclipse’s striped pale crescent and gold left rim')
add('org.apache.netbeans',mark('cube',INK)+[
 p('#79a4cb','M14 4h4v2h4v2h4v2h2v12h-4v3h-6v3h-4v-3H8v-3H4V10h2V8h4V6h4z'),
 p('#d3c9dc','M14 5h4v2h4v2h4v2H16v4h-2v-4H6V9h4V7h4z'),r('#729263',5,14,8,9),r('#b25d69',18,14,9,9)], 'NetBeans’ multi-colour cube with three large faces')
add('org.gnome.Builder',[
 p(INK,'M8 3h17v5h4v7h-5v15h-8V19H3v-9h5z'),p('#c3cbd0','M9 4h15v5h4v5h-6v14h-5V17H4v-6h5z'),
 p('#688b9c','M18 14h4v14h-4z'),r('#e0d3b0',5,11,8,4)], 'GNOME Builder’s large hammer and square head')
add('kdevelop',disc('#a6b6c2','#748b9c')+[
 p('#74b395','M13 6h8v3h4v9h-4v5h-8v-3H9V10h4z'),p(PAPER,'M14 10h3v3h3v4h-3v3h-3z')], 'KDevelop’s green play-arrow gear hub with broad facets')
add('io.github.shiftey.Desktop',tile('#795a9b','#533c72')+[
 p(PAPER,'M8 7h4v5h8V7h4v4h3v10h-4v3h-4v4h-6v-4H9v-3H6V11h2z'),
 r('#795a9b',12,14,3,4),r('#795a9b',19,14,3,4),r('#795a9b',14,22,5,3)], 'GitHub Desktop’s pale cat head with strong square ears')
add('com.axosoft.GitKraken',tile('#536f68','#354e48')+[
 p('#93c0aa','M12 5h8v3h4v8h-4v5h-3v6h-3v-6h-3v-5H8V8h4zM5 15h3v8h3v4H6v-3H3v-6h2zM24 15h3v3h2v6h-3v3h-5v-4h3z'),r(INK,12,10,3,3),r(INK,18,10,3,3)], 'GitKraken’s green octopus with readable face and separated tentacles')
add('com.github.Murmele.Gittyup',disc('#427697','#2e526d')+[
 p('#e4ba60','M14 5h4v9h5v4h-7v6h-4v-9H7v-4h7z'),r('#f2d58a',12,4,7,5),r('#f2d58a',20,14,6,5),r('#f2d58a',10,22,7,5)], 'Gittyup’s three gold source-control nodes on a blue disc')
add('git-cola',[
 p(INK,'M9 2h14v4h3v5h2v18H4V11h2V6h3z'),r('#c76454',5,12,22,16),r('#d4d7cb',7,6,18,6),r('#8c3d35',6,25,20,3),
 p(PAPER,'M12 14h8v3h-5v5h5v3h-8v-3h-2v-5h2z')], 'Git Cola’s red drink bottle with a pale label')
add('cervisia',[
 r(INK,3,3,26,26),r('#d56859',4,4,11,10),r('#b84a45',17,4,11,10),r('#c15a4f',4,16,7,12),r('#e08a6b',13,16,15,12)], 'Cervisia’s four offset red masonry blocks')
add('kdesvn',object_art('network','#719cb4')+[
 p('#d9bb76','M13 8h6v7h-6z'),r('#d9bb76',6,24,5,2),r('#d9bb76',21,24,5,2)], 'KDESvn’s connected source-control nodes and distinct gold hubs')
add('org.gnome.meld kompare',[
 r(INK,2,3,12,26),r(INK,18,3,12,26),r('#e3e6df',3,4,10,24),r('#e3e6df',19,4,10,24),
 r('#6ea56c',4,7,8,3),r('#6ea56c',20,7,8,3),r('#6ea56c',4,21,8,3),r('#6ea56c',20,21,8,3),
 p('#d5a75a','M5 14h8v-2h6v2h8v4h-8v2h-6v-2H5z')], 'Two separate comparison sheets with shared green lines and a gold difference connector')
add('jetbrains-toolbox',[
 p(INK,'M14 2h4v2h5v3h6v17h-5v3h-6v3h-4v-3H8v-3H3V7h6V4h5z'),
 p('#d75a9e','M14 3h4v2h5v3h5v3H17v4h-3v-4H4V8h5V5h5z'),
 p('#e99c43','M4 12h10v4h2v12h-2v-2H9v-3H4z'),p('#32333d','M17 16h3v-3h8v10h-5v3h-5v2h-1z'),
 p(PAPER,'M20 23h6v2h-6z')], 'Toolbox’s three-face magenta, orange and dark cube')
add('io.podman_desktop.PodmanDesktop',tile('#7a68a2','#514575')+[
 p('#dcd5e8','M5 11h5V8h12v3h5v12h-5v3H10v-3H5z'),r('#7a68a2',8,14,4,4),r('#7a68a2',20,14,4,4),
 p('#b4a6cd','M13 17h6v6h-2v4h-2v-4h-2z')], 'Podman’s pale seal face and paired wide eyes')
add('eu.opencloud.desktop.opencloud',tile('#433b5c','#2b263d')+[
 p('#bfa3da','M7 9h4V6h10v3h4v4h-4v-3H11v3H7zM7 19h4v3h10v-3h4v4h-4v3H11v-3H7zM14 13h4v7h-4z'),r('#d6c7e8',11,13,10,2)], 'OpenCloud’s paired pale-purple brackets and central stem')
add('com.usebottles.bottles',[
 p(INK,'M4 3h6v5h3v9h3V7h3V3h7v5h3v22H3V8h1z'),r('#d3ae58',4,10,9,19),r('#66a7c0',15,13,7,16),r('#ca6862',23,9,5,20),
 r('#d8dce0',5,4,4,4),r('#d8dce0',18,8,3,4),r('#d8dce0',23,4,3,4),r('#eee2ba',6,15,4,8)], 'Bottles’ three differently shaped coloured bottles')
add('unityhub',tile('#606670','#3c434d')+[
 p(PAPER,'M15 5h4v5h4v3h4v8h-5v5h-7v-5H8v-4H4v-5h5v-5h6z'),p('#606670','M14 12h5v4h3v3h-6v-3h-5z')], 'Unity’s white three-pronged cube mark with a clear central opening')
add('io.mrarm.mcpelauncher',[
 p(INK,'M3 4h26v25H3z'),r('#689a4d',4,5,24,9),r('#9ac16a',4,5,24,3),p('#4d7940','M4 12h5v4h5v-3h5v4h4v-4h5v6H4z'),
 r('#746657',4,19,24,9),r('#9b8870',6,20,5,4),r('#4e4b43',19,22,7,5)], 'Minecraft’s grass block with broad green turf and large earth facets')
add('org.libretro.RetroArch',[
 p(INK,'M5 4h6v4h10V4h6v5h3v16h-5v-4H7v4H2V9h3z'),
 p('#c1c6c3','M6 5h4v4h12V5h4v5h3v14h-3v-4H6v4H3V10h3z'),
 r(INK,8,12,5,4),r(INK,19,12,5,4),r(INK,11,19,10,3)], 'RetroArch’s pale invader/controller with two open square eyes')
add('com.heroicgameslauncher.hgl',tile('#79569f','#523970')+[
 p('#e3c76a','M6 8h4v5h4V6h4v7h4V8h4v15H6z'),r('#f1dc9a',9,25,14,2)], 'Heroic’s gold crown with broad separated points')
add('lutris',[
 p('#49372f','M11 2h10v1h5v2h2v3h2v2h1v4h-2v10h-2v3h-3v2h-5v1H10v-2H6v-3H3v-5H2V12h2V8h3V5h4z'),
 p('#83583f','M11 3h10v1h5v2h1v3h2v2h1v2h-2v11h-2v2h-3v2h-4v1h-8v-2H7v-3H4v-5H3v-6h2V9h3V6h3z'),
 p('#b5845c','M11 3h10v1h4v2h-5V5h-9v2H8v3H6v3H4v-2h1V8h3V5h3z'),
 p('#f0dfbe','M14 7h9v1h3v2h3v1h1v2h-2v2h-5v-1h-7v-1h-4v-2h-1V9h3z'),
 p('#f2ad31','M17 13h6v1h3v2h2v3h1v5h-2v3h-4v1h-8v-2h-3v-3h-1v-5h2v-3h4z'),
 p('#e78a24','M27 21h2v3h-2v3h-4v1h-8v-2h8v-2h4z'),
 p('#f0dfbe','M7 15h3v3H9v5h2v3h4v2h8v-1h3v-2h2v-2h1v2h-2v3h-4v1H12v-2H8v-3H6v-5h1z'),
 p('#83583f','M10 13h3v2h2v3h-1v2h-3v-2H9v-3h1z'),
 r('#f0dfbe',23,28,1,1),r('#49372f',25,7,2,2),r('#49372f',29,10,2,2)
 ], 'Lutris’s curled brown otter with a cream muzzle and belly embracing a bright orange circle')
add('net.pcsx2.PCSX2',tile('#536d9d','#374b75')+lettering('P2',PAPER), 'PCSX2’s blue identity and strong two-cell P2 lettering')
add('org.ppsspp.PPSSPP',[
 p(INK,'M13 2h6v7h4V5h6v9h-6v4h6v9h-6v-4h-4v7h-6v-7H9v4H3v-9h6v-4H3V5h6v4h4z'),
 p('#8cbdd0','M14 3h4v9h-4zM4 7h4v3h4v4H4zM20 10h4V7h4v7h-8zM4 19h8v4H8v3H4zM20 19h8v7h-4v-3h-4zM14 20h4v9h-4z')], 'PPSSPP’s six separated pale-blue D-pad arms')
add('org.vinegarhq.Vinegar',tile('#963e4b','#682c3c')+[
 p('#e5dbcc','M9 5h14v6h3v12h-7v4h-7v-4H8V12h3V9H9z'),p('#963e4b','M17 12h9v4h-6v5h-4v-5h-5v-3h6z')], 'Vinegar’s pale bottle and broad open pouring silhouette')
add('org.vinegarhq.Sober',tile('#72b968','#4d8848')+[
 p(PAPER,'M12 8h8v4h7v8h-7v4h-8v-4H5v-8h7z'),r('#b4d9a7',8,14,16,4)], 'Sober’s pale horizontal bottle on green')
add('org.wireshark.Wireshark',tile('#82b1ca','#5689a8')+[
 p('#d6e7ea','M6 24h5v-5h3v-5h3V9h4V5h3v13h-2v6h5v3H5v-3h1z'),
 p('#3d7095','M6 25h21v2H6z')], 'Wireshark’s pale shark fin with a broad stepped rising edge')
# Generic category drawings have a distinct subject, rather than a common badge.
for names,kind,color in [
 ('applications-development','terminal','#6193ae'),('applications-education','book','#78a18a'),
 ('applications-education-language','address','#d1a765'),('applications-education-mathematics','chartline','#a98b62'),
 ('applications-education-science applications-science','flask','#6baf9c'),('applications-engineering','ruler','#d5ac55'),
 ('applications-graphics','palette','#b185b4'),('applications-internet','globe','#62a8c4'),
 ('applications-multimedia','film','#7c99b5'),('applications-office','clipboard','#7ba1a8'),
 ('applications-system','chip','#7398ad'),('applications-utilities','gear','#799da6'),
 ('kruler','ruler','#dfb35b'),('mainline','chip','#85a99a'),('me.iepure.devtoolbox','gear','#689ba7'),
 ('sharedlib','gear','#9b8cba'),('kapptemplate','gear','#6296b4'),('crash-report tools-report-bug','chip','#bf766c'),
 ('plasma-media-center','film','#5598ba'),('preferences-desktop-screensaver','picture','#8c85ba'),
 ('preferences-desktop-tablet','brushgrid','#6ca9b1'),('kipi-dngconverter','picture','#b36977'),
 ('kipi-expoblending','brushgrid','#a3a363'),('kipi-panorama','picture','#5f9dbd'),
 ('kuiviewer','magnifier','#60a1c1'),('kcachegrind','chip','#8da8af'),
 ]:
 if kind=='book':art=paper(color)+[r(color,8,8,3,15),r(color,14,10,9,2),r(color,14,15,7,2)]
 else:art=object_art(kind,color)
 add(names,art,'Original '+kind+' category or utility drawing on the coarse house grid')
add('applications-all homerun',[
 r(INK,3,3,26,26),r('#e5e6df',4,4,24,24),r('#6d9cbe',7,7,7,7),r('#6da788',18,7,7,7),
 r('#d5ab62',7,18,7,7),r('#b280ae',18,18,7,7)], 'Four distinct application blocks with large transparent divisions')
add('application-x-executable',object_art('gear','#8b9caa')+[
 p('#6c9cba','M14 11h3v3h3v4h-3v3h-3z')], 'Executable gear with a separate blue play centre')
add('data-error dialog-error state-error',disc('#bd6b65','#8f4849')+[
 p(PAPER,'M9 8h3v3h3v3h2v-3h3V8h3v4h-3v3h-2v2h2v3h3v4h-3v-3h-3v-3h-2v3h-3v3H9v-4h3v-3h2v-2h-2v-3H9z')], 'Muted red error roundel with a clear two-cell cross')
add('data-success dialog-positive state-ok task-complete',disc('#75a274','#4d7750')+mark('check',PAPER), 'Green success roundel with an open stepped check')
add('data-warning dialog-warning state-warning',[
 p(INK,'M14 2h4v4h3v5h3v5h3v5h3v9H2v-9h3v-5h3v-5h3V6h3z'),
 p('#dfbc67','M15 3h2v4h3v5h3v5h3v5h3v7H3v-7h3v-5h3v-5h3V7h3z'),r(INK,14,11,4,10),r(INK,14,24,4,3)], 'Large gold warning triangle with a distinct exclamation and coarse side steps')
add('dialog-information state-information',disc('#6199bd','#416d94')+mark('info',PAPER), 'Blue information disc with clearly separated dot and stem')
add('dialog-question',disc('#8392b1','#596985')+mark('question',PAPER), 'Question disc with readable two-cell hook and separated dot')
add('dialog-password',object_art('lock','#c7a660'), 'Password padlock with a pale shackle and clear keyhole')
add('state-offline',disc('#a5adb2','#747e89')+[r('#e1e5e2',7,14,18,4)], 'Offline state uses a clear horizontal bar on grey')
add('state-pause',disc('#d8b466','#a78943')+mark('pause',PAPER), 'Pause state uses two well-separated vertical bars')
add('state-sync',disc('#70a1bb','#4a708b')+[
 p(PAPER,'M10 7h12v3h3v4h3v4h-9v-3h3v-4H10v4H7v-5h3zM5 17h8v3h-3v3h12v-4h3v6h-3v3H10v-3H7v-4H5z')], 'Sync state uses two broad opposing stepped arrows')
add('security-high',object_art('shield','#6f9f75')+mark('check','#e8eadc'), 'Security shield with a positive check')
add('security-medium',object_art('shield','#c5ab60')+[r(INK,14,11,4,9),r(INK,14,23,4,2)], 'Gold security shield with a clear exclamation')
add('security-low',object_art('shield','#bb736c')+[r(INK,10,14,12,3)], 'Muted red security shield with an open horizontal warning bar')
add('starred',mark('star',INK)+[
 p('#e1ba58','M15 6h2v7h8v2h-4v4h2v5h-2v-3H11v3H9v-5h2v-4H7v-2h8z')], 'Gold favourite star with broad flat arms')
add('non-starred',mark('star',INK)+[
 p('#c0c8cb','M15 6h2v7h8v2h-4v4h2v5h-2v-3H11v3H9v-5h2v-4H7v-2h8z')], 'Unselected star in quiet grey')
add('semi-starred',mark('star',INK)+[
 p('#c0c8cb','M15 6h2v7h8v2h-4v4h2v5h-2v-3H11v3H9v-5h2v-4H7v-2h8z'),p('#e1ba58','M15 6h1v15h-5v3H9v-5h2v-4H7v-2h8z')], 'Half-selected star with a gold left half')
add('semi-starred-rtl',mark('star',INK)+[
 p('#c0c8cb','M15 6h2v7h8v2h-4v4h2v5h-2v-3H11v3H9v-5h2v-4H7v-2h8z'),p('#e1ba58','M16 6h1v7h8v2h-4v4h2v5h-2v-3h-5z')], 'Half-selected star with a gold right half')
for n,bars in enumerate([[],[(8,22,4,4)],[(8,22,4,4),(14,18,4,8)],[(8,22,4,4),(14,18,4,8),(20,14,4,12)],[(8,22,4,4),(14,18,4,8),(20,10,4,16)]]):
 add('task-process-'+str(n),paper('#638fac')+[r('#b6c4c9',8,10,15,2),r('#b6c4c9',8,14,10,2)]+[r('#68a47b',*bar) for bar in bars], 'Task progress represented by explicit increasing bars')
add('call-incoming',tile('#6a9f7b','#487553')+[
 p(PAPER,'M7 7h5v7h-2v4h4v-2h8v6h-7v-2h-4v-3H8v-4H6V9h1z'),p('#cde0b7','M18 6h3v5h5v3H16V9h2z')], 'Incoming call has a handset and inward stepped arrow')
add('call-outgoing',tile('#6395b8','#426d91')+[
 p(PAPER,'M7 7h5v7h-2v4h4v-2h8v6h-7v-2h-4v-3H8v-4H6V9h1z'),p('#d0e1e4','M17 6h10v10h-3v-5h-5V9h-2z')], 'Outgoing call has a handset and outward stepped arrow')
add('call-missed',tile('#bd756e','#914f50')+[
 p(PAPER,'M7 7h5v7h-2v4h4v-2h8v6h-7v-2h-4v-3H8v-4H6V9h1z'),r('#efc6b2',18,7,9,3)], 'Missed call has a handset and a separate red-family missed bar')
add('software-updater uninstall',object_art('package')+[
 p('#6f9e73','M20 15h6v4h4v8h-4v3h-7v-3h-4v-8h5z'),r(PAPER,18,22,10,2)], 'Software package with a separate large action indicator')
# Removal must remain unambiguous and distinct from software updates.
ART['uninstall']=object_art('package')+[p('#bd6b65','M20 15h6v4h4v8h-4v3h-7v-3h-4v-8h5z'),r(PAPER,18,22,10,2)]
ART['software-updater']=object_art('package')+[p('#6f9e73','M20 15h6v4h4v8h-4v3h-7v-3h-4v-8h5z'),p(PAPER,'M22 18h2v3h3v3h-3v3h-2v-3h-3v-3h3z')]
# Remaining KDE and specialist identities.
add('kde kdeapp kde-frameworks',tile('#469bc9','#2f6e9d')+lettering('K',PAPER,x=13)+[
 p(PAPER,'M7 9h3v4H7zM5 15h4v3H5zM7 21h3v3H7z')], 'KDE’s pale K and three broad gear teeth on blue')
add('planetkde',object_art('globe')+lettering('K',PAPER,x=13), 'KDE’s K over a blue-green world')
add('kdeconnect',[
 r(INK,3,6,19,18),r('#86b6ce',4,7,17,16),r('#2f566b',6,9,13,10),r(INK,18,2,11,28),r('#b7cbd4',19,3,9,26),r('#437ca0',21,6,5,17),r('#e4ece4',22,25,3,2)], 'KDE Connect’s paired computer and phone, with distinct silhouettes')
add('kirigami-gallery',tile('#c3c4c3','#959b9f')+[
 p(PAPER,'M8 7h4v18H8zM22 7h4v4h-4v4h-4v3h4v3h4v4h-4v-4h-4v-3h-4v-4h4v-3h4z')], 'Kirigami’s pale angular folded K')
add('kleopatra',object_art('text','#c7a75f')+[
 p('#8f7145','M9 7h14v3h-3v3h3v2H9v-2h3v-3H9z'),r('#dfb553',9,19,14,5),r('#96713e',13,19,6,5)], 'Kleopatra’s parchment certificate and gold seal')
add('kmenuedit',[
 r(INK,3,3,26,26),r('#d7dcd9',4,4,24,24),r('#608eaa',6,7,4,4),r('#79a37c',6,14,4,4),r('#c59b62',6,21,4,4),
 r('#5c6f7c',13,8,12,2),r('#5c6f7c',13,15,9,2),p('#d7a957','M23 16h4v4h-3v3h-3v3h-4v-4h3v-3h3z')], 'Menu editor’s three application rows and a separate gold pencil')
add('konversation telepathy-kde',[
 p(INK,'M3 5h26v20H15v4H8v-4H3z'),r('#5796bd',4,6,24,18),p('#3a7098','M25 18h3v6H15v4h-5v-4H7v-3h18z'),r(PAPER,9,11,3,3),r(PAPER,15,11,3,3),r(PAPER,21,11,3,3)], 'Blue conversation balloon with three large separated dots')
add('kopete',tile('#5595ba','#386b92')+[
 p(PAPER,'M9 8h4v4H9zM20 8h4v4h-4zM8 17h3v3h10v-3h3v5h-3v3H11v-3H8z')], 'Kopete’s familiar pale smile on blue')
for key,c in [('krusader_root','#be7076'),('krusader_user','#6598be')]:
 add(key,[r(INK,2,4,28,25),r('#dee3de',3,5,26,23),r('#5b6c79',3,5,26,4),r('#a7bac5',15,9,2,19),r(c,5,12,8,3),r(c,5,18,8,3),r(c,19,12,8,3),r(c,19,24,8,2),r('#7292a4',19,18,8,3)],'Two-pane Krusader file manager, with role-specific red or blue entries')
add('kstars',[
 p(INK,'M10 3h12v3h4v5h3v16H3V11h3V6h4z'),p('#344f79','M11 4h10v3h4v5h3v14H4V12h3V7h4z'),
 p('#dbdfbc','M15 5h3v5h5v3h-5v5h-3v-5h-5v-3h5z'),p('#9bbace','M7 19h4v3h10v-3h4v5H7z'),r('#a6c7df',21,7,2,2)], 'KStars’ pale star above a stepped telescope horizon')
add('kteatime',[
 p(INK,'M4 8h21v2h5v12h-5v5H4v-5H2V8h2z'),r('#e8e4d5',3,9,21,13),r('#cfb68f',5,10,17,4),r('#c2c6bf',6,23,17,3),
 p('#a67c4b','M6 11h15v3H6z'),p('#e7e4d8','M25 12h3v7h-3v-2h1v-3h-1z'),r(INK,3,28,25,2)], 'Tea timer’s pale cup, visible tea and separate handle')
add('ktnef',object_art('mail')+[p('#628fb7','M17 13h6v3h-3v7h4v-5h3v7h-4v3h-7V16h1z')], 'TNEF mail envelope with a large blue attachment clip')
add('ktorrent',[
 p(INK,'M11 2h10v12h8v5h-4v4h-4v4h-4v4h-2v-4h-4v-4H7v-4H3v-5h8z'),
 p('#579bc5','M12 3h8v12h8v3h-4v4h-4v4h-4v3h-1v-3h-3v-4H8v-4H4v-3h8z'),
 p('#9fd1df','M12 3h4v15h-6v-3h2z')], 'KTorrent’s broad blue download arrow with a stepped point')
add('qbittorrent',disc('#679bc9','#446b9c')+lettering('QB',PAPER), 'qBittorrent’s pale QB letterforms on blue')
add('transmission',[
 r(INK,3,11,26,18),r('#c2c8cd',4,12,24,16),r('#8798a3',5,25,22,3),
 p('#b95750','M9 4h4v12h4v4H5v-4h4z'),p('#71a5b6','M20 4h4v4h4v4h-4v10h-4V12h-4V8h4z'),r('#e4ddd0',9,23,3,2)], 'Transmission’s grey unit with separate red down and blue up levers')
add('syncthing',disc('#87b6c8','#5b889e')+[
 p(PAPER,'M7 6h6v4H9v9h4v3H7zM19 10h6v16h-6v-4h4v-9h-4zM12 14h8v4h-8z')], 'Syncthing’s paired white nodes and clear linking bar')
add('latte-dock',disc('#c4a16c','#987b4e')+[
 p(PAPER,'M8 8h17v11h-4v5H10v-3H7V8h1z'),r('#ac8051',10,10,12,3),r('#9b774d',11,24,12,2),r(PAPER,24,12,3,5)], 'Latte Dock’s pale coffee cup on warm gold')
add('elisa',[
 p(INK,'M5 3h22v3h3v21h-3v3H5v-3H2V6h3z'),r('#77bba5',3,6,26,21),r('#31413f',5,10,22,12),
 r('#d4d4b8',8,13,5,5),r('#d4d4b8',19,13,5,5),r('#8b7157',13,14,6,3),r('#bed7c7',6,25,20,2)], 'Elisa’s mint cassette, two pale reels and clear tape window')
add('vvave',tile('#c47c8e','#965468')+mark('wave',PAPER), 'Vvave’s pale audio bars on muted pink')
add('pwsp',object_art('chip','#bb8051')+[
 p('#d1a16a','M10 12h3v8h-3zM16 10h3v12h-3zM22 14h2v5h-2z')], 'Audio workstation processor with three warm sound bars')
add('wayland',disc('#e4b85b','#b98d3f')+lettering('W',PAPER,x=13), 'Wayland’s broad pale W on gold')
add('xorg',[
 p(INK,'M5 3h5v4h4v5h4V7h4V3h5v7h-4v5h-3v3h3v5h4v7h-5v-4h-4v-5h-4v5h-4v4H5v-7h4v-5h3v-3H9v-5H5z'),
 p('#a7b4ba','M6 4h3v4h4v5h6V8h4V4h3v5h-4v6h-4v4h4v5h4v5h-3v-4h-4v-5h-6v5H9v4H6v-5h4v-5h4v-4h-4V9H6z'),
 p('#cf9754','M3 14h4v-3h3v-3h13v3h4v4h2v7h-4v3H11v-2H7v-3H3zM5 15v4h4v3h15v-2h3v-4h-3v-5H11v2H8v2z')], 'X.Org’s crossed X and broad orange orbital ring')
add('plasma-nano',[
 p(INK,'M10 3h5v8h7v4h7v8h-7v7h-7v-7H8v-4H2v-8h8z'),
 r('#d38874',11,4,4,7),r('#6babc1',3,12,7,7),r('#91b777',16,12,6,7),r('#6b9ec0',16,23,6,6),r('#4c6473',23,16,5,6)], 'Plasma’s separated coloured diamond blocks with large grid steps')
add('plasma-browser-integration',object_art('globe')+[
 p('#414b58','M18 3h5v5h6v5h-6v6h-5v-6h-5V8h5z'),r('#c9d5d6',20,5,2,11)], 'Browser globe with a separate Plasma integration connector')
add('spectacle',screen('#62879b')+[
 r('#e9d5c1',8,10,14,10),r('#40596e',11,12,8,6),r('#d8858e',23,8,3,3),r('#d2dde1',5,20,20,2)], 'Spectacle’s monitor and prominent camera frame')
add('com.github.jeromerobert.pdfarranger',[
 p(INK,'M3 3h18v4h4v4h4v18H11v-4H3z'),r('#d7dcd8',4,4,16,20),r('#f4eee0',12,12,16,16),r('#c26c63',6,7,11,3),r('#c26c63',15,16,10,3),r('#7f98a8',15,22,9,2)], 'PDF Arranger’s overlapping pages and distinct red content bars')
add('com.github.xournalpp.xournalpp',object_art('notebook','#9c6d61')+[
 p('#e2b358','M24 10h4v4h-3v4h-3v4h-3v4h-4v-4h3v-4h3v-4h3z')], 'Xournal++ notebook with a separate broad gold pencil')
add('AdobeReader net.codeindustry.MasterPDFEditor',paper('#bd5c55')+[
 p('#c75852','M15 8h3v8h3v3h3v3h-4v-2h-4v2h-4v3H8v-5h4v-4h3z'),
 p(PAPER,'M16 18h2v2h-2z')], 'PDF application document with a clear red stepped ribbon')
add('okular',paper('#4d90b9')+[
 p('#85b9d0','M20 6h4v8h-3v4h-5v3h-5v-3h5v-4h3V9h1z'),
 p('#4d7590','M8 22h15v2H8z')], 'Okular’s pale page and blue reading swoosh with broad steps')
add('artikulate',object_art('globe')+[
 p('#7969a2','M2 3h11v9H8v4H4v-4H2z'),r(PAPER,5,6,5,2),p('#d2a96a','M20 18h10v10h-4v3h-3v-3h-3z')], 'Artikulate’s world and two distinct language speech panels')
for key,color in [('crow-translate','#6f95ae'),('lokalize','#bba377'),('parley','#6d95b7')]:
 add(key,[r(INK,2,4,18,20),r('#e6e5dc',3,5,16,18),r(INK,13,11,17,19),r('#d5e0dd',14,12,15,17)]+lettering('A',color,x=7,y=8)+[p(color,'M17 16h10v2h-4v4h3v3h-3v-2h-3v3h-3v-3h3v-5h-3z')], 'Two overlapping language pages with separate, readable script marks')
add('baloo',object_art('magnifier','#4c9bc2')+[
 p('#d9ded4','M11 10h3v4h-3zM17 10h3v4h-3zM12 16h7v4h-7z')], 'Baloo’s search lens with a distinct paw centre')
add('cuttlefish',[
 p(INK,'M9 3h14v3h4v14h3v5h-4v4h-6v-4h-7v4H6v-4H2v-5h3V6h4z'),
 p('#d5a967','M10 4h12v3h4v13h3v4h-4v4h-4v-5h-9v5H7v-4H3v-4h3V7h4z'),r(PURPLE,10,8,5,5),r(PURPLE,18,7,4,5),r(INK,9,15,3,3),r(INK,21,15,3,3)], 'Cuttlefish’s gold tentacled mascot with broad purple patches')
add('gcompris-qt',disc('#d99255','#a96a3b')+[
 p(PAPER,'M12 6h10v3H12v3H9v8h4v3h9v-4h-7v-3h10v8h-3v3H12v-3H7V10h5z'),r('#679abf',22,22,7,7)], 'GCompris’s pale G and separate large blue game block')
add('display-im7.q16',[
 p(INK,'M9 3h13v3h4v9h3v12h-7v-4h-6v5H6v-4H3V12h3V6h3z'),
 p('#d4d6ce','M10 4h11v3h4v9h3v10h-5v-4h-8v5H7v-4H4V13h3V7h3z'),
 p('#5b7992','M15 9h8v3h-5v5h5v3h-9v-4h-3v-4h4z'),p('#d6af64','M7 6h7v3H7z')], 'ImageMagick’s pale wizard silhouette, broad blue hat and gold accent')
add('image-missing',object_art('picture','#829ca1')+[
 p('#b56b65','M19 16h3v3h3v-3h3v4h-3v3h3v4h-3v-3h-3v3h-3v-4h3v-3h-3z')], 'Missing-image frame with a separate clear muted red cross')
add('juliabackend',[
 p(INK,'M13 2h8v3h3v7h-3v3h7v3h2v9h-4v3h-9v-3h-3v3H5v-3H2v-9h3v-3h8v-3h-3V5h3z'),
 p('#68a66e','M14 3h6v3h3v5h-3v3h-6v-3h-3V6h3z'),p('#bd6964','M6 16h6v3h3v7h-3v3H6v-3H3v-7h3z'),p('#8e78ac','M20 16h6v3h3v7h-3v3h-6v-3h-3v-7h3z')], 'Julia’s three separate green, red and purple discs')
add('kig',object_art('chartline','#c39c58')+[
 p('#5c8ba2','M10 7h3v13h10v3H10z'),r('#c67965',20,6,4,4)], 'Geometry graph with a clearly emphasized drafting angle and point')
add('rocs',[
 p(INK,'M7 3h6v5h7V4h8v8h-6v7h6v8h-8v-6h-7v8H4v-8h5V11H4V3h3z'),
 r('#548fc0',5,4,7,6),r('#79af6f',21,5,6,6),r('#c9aa5c',5,22,7,6),r('#659ebc',21,20,6,6),r('#84929a',12,7,9,2),r('#84929a',10,10,2,12),r('#84929a',12,20,9,2)], 'Rocs’ four coloured graph nodes with strong distinct connections')
add('saxon',tile('#33343b','#202229')+lettering('S',PAPER,x=13), 'Saxon’s pale S on its dark brand tile')
add('blinken',disc('#c0b67b','#8d8656')+[
 r('#669b73',6,6,9,9),r('#c36c62',17,6,9,9),r('#caa65b',6,17,9,9),r('#6097b4',17,17,9,9),r(INK,13,13,6,6)], 'Blinken’s four broad coloured memory-game quadrants')
add('kbreakout',screen('#405a68')+[
 r('#c56c61',6,9,6,3),r('#72a978',14,9,6,3),r('#d4b368',22,9,4,3),r('#739ebc',6,14,6,3),r('#c48aab',14,14,6,3),
 r('#cdd9dc',13,20,9,2),r('#f0d37f',21,17,2,2)], 'Breakout’s coloured bricks, separate ball and horizontal paddle')
add('kbruch',[
 r(INK,3,3,26,26),r('#6a6a60',4,4,24,24),p('#e5e0c5','M10 7h7v2h-5v3h5v2h-7zM9 16h14v2H9zM12 20h3v3h4v-3h3v6H12z')], 'KBruch’s chalkboard fraction with a strong horizontal fraction bar')
add('step',[
 r(INK,4,3,24,3),r('#839dab',5,6,2,20),r('#839dab',25,6,2,20),r('#b4c4c9',10,6,1,14),r('#b4c4c9',17,6,1,14),r('#b4c4c9',23,6,1,14),
 r('#789bad',8,20,5,5),r('#789bad',15,20,5,5),r('#789bad',21,20,5,5),r('#bca06b',3,27,26,3)], 'Step’s Newton cradle with three large separate balls and functional suspension lines')
add('subtitlecomposer',object_art('film','#6294b2')+[
 r('#e7e6d6',11,16,10,3),r('#e7e6d6',11,21,8,2)], 'Subtitle Composer’s film frame with two prominent pale subtitle lines')
add('umbrello',[
 r(INK,3,3,10,10),r('#d6b57b',4,4,8,8),r(INK,19,3,10,10),r('#d6b57b',20,4,8,8),r(INK,11,20,12,10),r('#d6b57b',12,21,10,8),
 p('#bb6f65','M7 13h2v3h8v4h-2v-2H7zM23 13h2v5h-6v2h-2v-4h6z')], 'Umbrello’s three UML boxes linked with clear red step connections')
add('calamares ubiquity-kde',[
 r(INK,3,5,26,22),r('#7ea6b2',4,6,24,20),r('#364a59',6,8,20,12),
 p('#b99dcb','M13 3h6v9h5v3h-3v3h-3v3h-4v-3h-3v-3H8v-3h5z'),r('#b5d0cf',6,23,20,2)], 'Installer’s monitor with a prominent broad downward arrow')
add('preferences-desktop-emoticons',disc('#e1ba61','#b28b43')+[
 r(INK,9,10,3,4),r(INK,20,10,3,4),p(INK,'M8 18h3v3h10v-3h3v5h-3v3H11v-3H8z')], 'Gold emoticon with separated eyes and an open stepped smile')
add('oneko_cat',[
 p(INK,'M6 3h5v5h10V3h5v8h3v12h-4v5H7v-5H3V11h3z'),
 p('#e6e3d7','M7 4h3v5h12V4h3v8h3v10h-4v5H8v-5H4V12h3z'),
 r(INK,9,13,3,3),r(INK,20,13,3,3),r('#bd8b86',14,18,4,2),r(INK,12,22,8,2)], 'Oneko’s white cat head with coarse ears and clear face')
add('win2k-handy',tile('#c784a4','#995c7e')+[
 p(PAPER,'M13 6h4v8h2V9h3v7h2v-4h3v10h-3v5H11v-4H8v-4H5v-4h4v3h4z')], 'Handy’s approved pink-and-white identity, redrawn with a simpler stepped hand and no facial features')
ART['com.libretro.RetroArch']=ART.pop('org.libretro.RetroArch');WHY['com.libretro.RetroArch']=WHY.pop('org.libretro.RetroArch')
# Game drawings retain the actual game-specific emblem or character silhouette.
add('steam_icon_1422450',tile('#b49a69','#846f49')+[
 p('#272b32','M10 6h12v3h3v4h3v9h-6v4H10v-4H4v-9h3V9h3z'),
 p('#dcc998','M10 12h12v3h3v4h-4v3H11v-3H7v-4h3z'),r('#272b32',13,13,6,7)], 'Deadlock’s dark eye emblem and central pupil on its warm gold field')
add('steam_icon_1938090',tile('#535a56','#353d3a')+[
 p('#8b9a88','M10 5h13v3h4v11h-4v8H10v-8H6V9h4z'),p('#2e3733','M9 12h16v5H9z'),
 p('#c4c7ad','M12 18h10v6h-3v3h-4v-3h-3z'),r('#2e3733',13,18,3,3),r('#2e3733',19,18,3,3),r('#2e3733',15,24,4,2)], 'Call of Duty’s helmet and skull-like mask with strong square features')
add('steam_icon_252490',tile('#bc684f','#8d493d')+[
 p('#24292b','M11 6h10v4h-3v4h-4v-4h-3zM5 18h6v-3h4v4h-3v4H5zM18 15h4v3h5v5h-7v-4h-2z'),
 r('#24292b',13,14,6,6)], 'Rust’s black radiation-like emblem on its rust-red field')
add('steam_icon_3393110',[
 p(INK,'M2 4h6v4h4v3h8V8h4V4h6v13h-4v5h-5v4h-3v4h-4v-4h-3v-4H6v-5H2z'),
 p('#569ab6','M3 5h4v4h4v3h10V9h4V5h4v11h-4v5h-5v4h-3v4h-2v-4h-3v-4H7v-5H3z'),
 p('#b5dce5','M4 7h3v3h4v6H7v-3H4zM25 7h3v6h-3v3h-4v-6h4z'),
 p('#2e6b95','M14 10h4v5h3v5h-3v7h-4v-7h-3v-5h3z'),r('#84cee0',14,12,3,6)], 'AION 2’s blue winged crystal with larger feather steps and a clear centre shard')
add('steam_icon_3419430',tile('#c88d95','#a16875')+[
 p(INK,'M7 6h5v5h8V6h5v8h3v11H4V14h3z'),p('#f2e9d8','M8 7h3v5h10V7h3v8h3v9H5v-9h3z'),
 r(INK,10,15,2,3),r(INK,20,15,2,3),r('#c5968e',14,19,4,2),p('#e4ccb2','M5 24h8v3H5zM19 24h8v3h-8z')], 'Bongo Cat’s pale cat, strong pointed ears and two separate tapping paws')
add('steam_icon_4262460',tile('#5e9ba9','#3e7080')+[
 p('#c9b689','M4 21h24v6H4z'),p(INK,'M12 5h9v3h3v10h4v10H6V18h4V8h2z'),
 p('#8f6b51','M13 6h7v3h3v8h-3v4h-7v-4h-2V9h2z'),p('#58483d','M8 20h6v3h5v-3h7v7H8z'),
 r('#292d32',12,11,10,5),r('#d5c39a',14,12,6,2),r('#292d32',14,19,5,3)], 'ROB RUN’s masked character with a clear eye slit and broad brown clothing')
add('steam_icon_431960',tile('#4280c4','#2d5590')+[
 r('#d4e3e9',6,8,20,16),r('#497d9c',8,10,16,11),r('#88bdd1',10,12,12,7),
 p('#d5e2e3','M14 10h4v3h4v4h-4v3h-4v-3h-4v-4h4z'),r('#497d9c',14,13,4,4)], 'Wallpaper Engine’s blue monitor and large central gear motif')
add('steam_icon_440',disc('#c19264','#8b633f')+[
 p('#f1dfb4','M10 6h12v3h4v4h-6v6h6v4h-4v3H10v-3H6v-4h6v-6H6V9h4z'),r('#594332',14,7,4,6),r('#594332',14,19,4,7),r('#594332',7,14,6,4),r('#594332',19,14,7,4)], 'Team Fortress 2’s four-part crosshair on a warm brown roundel')
add('steam_icon_570',tile('#b55a4e','#803d37')+[
 p('#e0b393','M8 7h4v4h4v4h4v4h5v6h-4v-4h-4v-4h-4v-4H8z'),
 p('#e0b393','M19 7h6v7h-3v-3h-3zM7 19h3v3h3v3H7z')], 'Dota 2’s pale diagonal slash and two separate corner cut-outs')
add('steam_icon_578080',tile('#c4aa66','#947c43')+[
 p(INK,'M10 5h13v3h4v9h-3v10H8v-7H5V10h5z'),p('#858675','M11 6h11v3h4v7H8v-5h3z'),
 p('#b4b198','M10 18h13v8H10z'),r('#343a36',8,15,18,4),r('#444940',16,19,7,7),r('#dad1ad',11,20,4,4)], 'PUBG’s recognisable combat helmet, dark visor and exposed lower face')
# Apps readability review: repair small-size silhouettes and restore distinct purposes.
# These are original whole-cell edits; approved reference artwork remains untouched.
add('applications-all homerun',[
 p(INK,'M3 3h11v11H3zM18 3h11v11H18zM3 18h11v11H3zM18 18h11v11H18z'),
 r('#6d9cbe',4,4,9,9),r('#6da788',19,4,9,9),r('#d5ab62',4,19,9,9),r('#b280ae',19,19,9,9)], 'Remove the generic backplate; separate the four application blocks')
add('cervisia',[
 r(INK,3,3,12,12),r(INK,17,3,12,12),r(INK,3,17,9,12),r(INK,14,17,15,12),
 r('#d56859',4,4,10,10),r('#b84a45',18,4,10,10),r('#b84a45',4,18,7,10),r('#d56859',15,18,13,10)], 'Separate the red source-control masonry blocks instead of framing them as a tile')
add('cantor',[
 p(INK,'M4 5h24v22H4z'),r('#a88d60',5,6,22,20),r('#4b5758',7,8,18,15),
 p('#e4ddc8','M8 15h3v3h2v-7h2V9h8v2h-6v10h-6v-3H8z'),r('#d7d2bc',18,19,5,2)], 'Readable square-root chalk mark on the app’s actual chalkboard')
add('kalgebra kalgebrabackend applications-education-mathematics',[
 p(INK,'M6 3h21v4H10v18h17v4H6z'),
 p('#bba477','M7 4h19v2H9v20h17v2H7z'),
 p('#526b7b','M12 8h13v3h-8v3h3v3h-3v4h8v3H12v-4h3v-4h-3v-3h3v-2h-3z')], 'Replace the ambiguous generic graph with a broad mathematical sigma')
add('octave octavebackend',[
 p(INK,'M11 3h12v3h4v5h2v11h-4v5H13v-4H7v-5H3V9h4V5h4z'),
 p('#61a7c9','M12 4h10v3h4v5h2v9h-4v5H14v-4H8v-5H4v-7h4V6h4z'),
 p('#d78957','M4 13h7v8H4zM22 20h6v6h-6z'),
 p('#e3e7df','M13 8h8v3h3v8h-3v3h-8v-3h-3v-8h3z')], 'Restore Octave’s blue open ring and two orange attachment blocks')
add('libreoffice-math',paper('#ba648b')+[
 p('#ba648b','M9 16h3v3h2v-8h2V9h8v3h-6v11h-6v-3H9z')], 'Keep the document silhouette and replace the generic plot with a readable radical')
add('ktip',[
 p(INK,'M11 2h10v3h5v13h-3v5h-3v6h-8v-6H9v-5H6V5h5z'),
 p('#e7c66e','M12 3h8v3h5v11h-3v5H10v-5H7V6h5z'),
 p('#f3e0a3','M12 5h6v3h-5v7h-3V8h2z'),r('#758995',12,23,8,4),r(INK,13,28,6,2),
 p('#a88a49','M13 13h2v6h2v-6h2v8h-6z')], 'Restore the familiar tip lightbulb; remove the unrelated clock')
add('help-browser',disc('#d8ddd8','#acb6ba')+[
 p('#c86e66','M10 4h12v5H10zM23 11h5v10h-5zM10 23h12v5H10zM4 11h5v10H4z'),
 p(INK,'M12 10h8v3h3v7h-3v3h-8v-3H9v-7h3z'),p('#dce4e1','M13 12h6v2h2v5h-2v2h-6v-2h-2v-5h2z')], 'Use the familiar help lifebuoy, with separate red bands and an open centre')
add('kapman',[
 p(INK,'M10 3h12v3h5v5h-6v4h-5v3h5v4h6v5h-5v3H10v-3H5v-5H2V11h3V6h5z'),
 p('#e5bb56','M11 4h10v3h5v3h-6v4h-5v5h5v4h6v3h-5v3H11v-3H6v-5H3V12h3V7h5z'),r(INK,15,7,3,3)], 'Restore Kapman’s open-mouthed yellow character instead of a generic gamepad')
add('kfourinline',[
 r(INK,3,3,26,26),r('#5a97b9',4,4,24,24),
 r('#e8ce86',7,7,5,5),r('#d16b60',20,7,5,5),r('#d16b60',7,15,5,5),r('#e8ce86',20,15,5,5),
 r('#e8ce86',7,23,5,4),r('#d16b60',20,23,5,4),r('#e8ce86',14,7,4,5),r('#d16b60',14,15,4,5)], 'Distinct red and yellow Connect Four counters in a blue rack')
add('bovo',[
 r(INK,3,3,26,26),r('#d9d5c1',4,4,24,24),r('#8193a0',12,4,2,24),r('#8193a0',20,4,2,24),r('#8193a0',4,12,24,2),r('#8193a0',4,20,24,2),
 p('#578eac','M6 6h2v2h2v2H8V8H6zM23 15h2v2h2v2h-2v-2h-2z'),
 p('#bf6b64','M15 15h3v3h-3zM6 23h4v3H6z')], 'Replace unrelated chess squares with recognizable noughts-and-crosses cells')
add('fifteenpuzzle',[
 r(INK,3,3,26,26),r('#5b7b88',4,4,24,24),
 r('#8cb9c3',5,5,6,6),r('#8cb9c3',13,5,6,6),r('#8cb9c3',21,5,6,6),
 r('#8cb9c3',5,13,6,6),r('#8cb9c3',13,13,6,6),r('#8cb9c3',21,13,6,6),
 r('#8cb9c3',5,21,6,6),r('#8cb9c3',13,21,6,6)], 'Sliding puzzle with eight separate raised blocks and a clearly empty slot')
add('ksudoku',[
 r(INK,3,3,26,26),r('#e7e6da',4,4,24,24),r('#7b8a91',11,4,2,24),r('#7b8a91',20,4,2,24),r('#7b8a91',4,11,24,2),r('#7b8a91',4,20,24,2),
 p('#4f7f98','M6 6h2v4H6zM15 5h4v2h-2v2h2v2h-4V9h1V7h-1zM23 15h3v2h-1v2h-2zM15 23h4v3h-4z')], 'Sudoku grid with separated, sparse number-like clues rather than a chessboard')
add('klines',[
 r(INK,3,3,26,26),r('#d4d9ce',4,4,24,24),r('#bf6f6c',6,6,6,6),r('#bf6f6c',14,14,6,6),r('#bf6f6c',22,22,5,5),r('#6c9daf',22,6,5,6),r('#7b9f70',6,22,6,5)], 'Distinct coloured balls arranged along a diagonal on the game board')
add('kdiamond',[
 p(INK,'M8 2h4v3h3v4h-3v3H8V9H5V5h3zM21 2h4v3h3v4h-3v3h-4V9h-3V5h3zM8 18h4v3h3v4h-3v3H8v-3H5v-4h3zM21 18h4v3h3v4h-3v3h-4v-3h-3v-4h3z'),
 r('#c77977',8,4,4,6),r('#d4b464',21,4,4,6),r('#76a98c',8,20,4,6),r('#6da1bd',21,20,4,6)], 'Four separated coloured gems instead of one generic pink cross')
add('kmouth',[
 p(INK,'M3 5h26v20H14v4H8v-4H3z'),r('#77aa72',4,6,24,18),
 p(PAPER,'M8 13h4v-3h3V8h3v14h-3v-2h-3v-3H8zM22 10h2v3h2v5h-2v3h-2v-4h2v-3h-2z')], 'White speaking glyph in a green speech bubble instead of a loudspeaker cabinet')
add('plasma-mobile-phone',[
 r(INK,8,2,16,28),r('#b6cbd3',9,3,14,26),r('#3c788f',11,7,10,16),r('#75b7c7',12,8,4,11),r(INK,13,4,6,2),r(INK,14,25,4,2)], 'Recognizable upright phone with a clear screen and bottom button')
add('internet-telephony',tile('#709aa9','#4d7486')+[
 p(PAPER,'M8 7h5v7h-3v4h4v3h5v-3h6v7h-8v-3h-5v-3H8v-4H5v-5h3z')], 'Restore a clear phone handset rather than an audio cabinet')
add('skrooge skrooge-initial',disc('#d9af62','#a98544')+[
 p(PAPER,'M11 7h10v3h3v10h-3v4h-3v3h-4v-3h-3v-4H8V10h3z'),r('#d9af62',14,10,4,11)], 'Restore Skrooge’s gold coin and pale mascot centre')
add('skrooge-black',disc('#747e86','#4d5965')+[
 p(PAPER,'M11 7h10v3h3v10h-3v4h-3v3h-4v-3h-3v-4H8V10h3z'),r('#747e86',14,10,4,11)], 'Keep the distinct grey Skrooge coin variant recognizable')
# Merge decorative shades where they diluted the small-size silhouettes.
def replace_colours(key,mapping):
 ART[key]=[part for part in ART[key]]
 for old,new in mapping.items():ART[key]=[part.replace(old,new) for part in ART[key]]
 WHY[key]='Merge excess shades into clearer, larger flat faces'
replace_colours('com.calibre_ebook.calibre',{'#e5cb9c':PAPER,'#d2e0b2':PAPER,'#f1deae':PAPER})
replace_colours('com.gexperts.Tilix',{'#447668':'#60998b'})
replace_colours('com.github.IsmaelMartinez.teams_for_linux',{'#9890cd':'#a7a1dd'})
replace_colours('preferences-desktop-tablet',{'#a78755':'#d8caa7'})
replace_colours('steam_icon_4262460',{'#8f6b51':'#58483d','#d5c39a':PAPER,'#c9b689':PAPER,'#292d32':INK})
replace_colours('steam_icon_578080',{'#858675':'#b4b198','#343a36':INK,'#444940':INK,'#dad1ad':PAPER})
replace_colours('uninstall',{'#c9975e':'#edcc91','#b6854f':'#edcc91','#986b40':'#edcc91','#e5d9a2':PAPER})
add('steam',disc('#284461','#172b43')+[
 p(PAPER,'M20 6h6v2h3v7h-3v3h-7v-3h-3V9h4zM21 9v5h5V9z'),
 p(PAPER,'M15 13h4v5h-4v4h-4v-4h4zM8 18h6v3h2v5h-3v2H7v-3H4v-5h4zM8 21v4h5v-4z')], 'Separate Steam’s two ring hubs and strengthen their diagonal connector')
# The favourite symbol needs five points; the earlier mark read as a cross.
star_outline=p(INK,'M14 3h4v5h2v4h9v3h-3v3h-4v4h2v6h-4v-2h-4v-2h-4v2H8v2H4v-6h2v-4H3v-3H1v-3h11V8h2z')
star_inside='M15 5h2v4h2v4h8v1h-3v3h-4v5h2v4h-1v-2h-4v-2h-2v2h-5v2H6v-4h2v-5H5v-3H3v-1h10V9h2z'
for key,color in [('starred','#e1ba58'),('non-starred','#c0c8cb'),('semi-starred','#c0c8cb'),('semi-starred-rtl','#c0c8cb')]:
 art=[star_outline,p(color,star_inside)]
 if key=='semi-starred':art += [p('#e1ba58','M15 5h1v17h-1v2h-5v2H6v-4h2v-5H5v-3H3v-1h10V9h2z')]
 if key=='semi-starred-rtl':art += [p('#e1ba58','M16 5h1v4h2v4h8v1h-3v3h-4v5h2v4h-1v-2h-4v-2h-1z')]
 add(key,art,'Redraw the favourite as a five-point star, keeping the selected half explicit')
# Broader tool bodies keep functional pencil/brush strokes intact at 24 px.
pencil_outline=p(INK,'M23 3h4v2h2v4h-2v3h-3v3h-3v3h-3v3h-3v3h-3v3H4v-7h3v-3h3v-3h3v-3h3V8h3V5h4z')
pencil_body=p('#e6bd54','M22 6h4v3h-3v3h-3v3h-3v3h-3v3h-3v3H7v-3h3v-3h3v-3h3v-3h3V9h3z')
for key in ['krename','khangman','kile','org.kde.kontrast']:
 add(key,[pencil_outline,pencil_body,r('#d98f86',24,4,3,3)],'Widen the pencil body so its coloured core stays connected at 24 px')
for key in ['calligrakarbon','org.mypaint.MyPaint']:
 add(key,[pencil_outline,p('#aa754b','M22 6h4v3h-3v3h-3v3h-3v3h-3v3h-3v3H7v-3h3v-3h3v-3h3v-3h3V9h3z'),r('#b6c5cc',10,17,6,5),p('#4f86b4','M7 20h6v4h-3v3H4v-4h3z')], 'Strengthen the wooden handle and keep a broad, recognizable brush tip')
# Keep the app palette at six meaningful flat faces, without reducing contrast.
for key,mapping in [
 ('artikulate',{'#4381ad':'#6cafd3','#b9dce2':PAPER}),
 ('blinken',{'#c0b67b':'#8d8656'}),('chromium',{'#3579bb':'#4975ac'}),
 ('com.github.PintaProject.Pinta',{'#775a44':INK}),
 ('com.rafaelmardojai.Blanket',{'#b7c8da':'#b9d0df'}),
 ('digikam',{'#263947':INK}),('showfoto',{'#263947':INK}),
 ('eu.betterbird.Betterbird',{'#b19a61':'#d8cce7'}),
 ('firefox',{'#ff9c3c':'#ffbf4f','#b178db':'#7e4cbd'}),
 ('fr.handbrake.ghb',{'#dce4d6':'#f2d78e'}),('image-missing',{'#a78755':'#d8caa7'}),
 ('io.mrarm.mcpelauncher',{'#9b8870':'#746657'}),('kamoso',{'#6796ad':'#d2dadd'}),
 ('org.kde.qrca',{'#7ba5ad':'#d2dadd'}),
 ('kimagemapeditor',{'#a78755':'#d8caa7'}),('kipi-expoblending',{'#a78755':'#d8caa7'}),
 ('kxstitch',{'#a78755':'#d8caa7'}),('symboleditor',{'#a78755':'#d8caa7'}),
 ('kmenuedit',{'#d7a957':'#c59b62'}),('org.darktable.Darktable',{'#9a9ea7':'#767d89'}),
 ('plasma-browser-integration',{'#414b58':INK}),
 ('software-updater',{'#f1dbab':'#edcc91','#7b6048':INK}),
 ('uninstall',{'#f1dbab':'#edcc91','#7b6048':INK}),
 ('steam_icon_431960',{'#d4e3e9':'#d5e2e3'}),
 ('spectacle',{'#d8858e':'#e9d5c1','#d2dde1':'#bbc4ce'}),
]:replace_colours(key,mapping)
add('kbreakout',[
 r(INK,2,5,28,20),r(PAPER,3,6,26,18),r('#405a68',5,8,22,14),r(INK,12,25,8,3),r(INK,8,28,16,2),
 r('#c56c61',6,9,6,3),r('#739ebc',14,9,6,3),r('#d4b368',22,9,4,3),
 r('#739ebc',6,14,6,3),r('#d4b368',14,14,6,3),r(PAPER,13,20,9,2),r('#d4b368',21,17,2,2)], 'Reduce the brick palette while keeping the ball, paddle and bricks separate')
for key in ['call-incoming','call-outgoing','call-missed']:
 ART[key]=[part.replace('M7 7h5v7h-2v4h4v-2h8v6h-7v-2h-4v-3H8v-4H6V9h1z','M7 7h5v7h-2v3h4v-1h8v6h-7v-2h-4v-3H8v-4H6V9h1z') for part in ART[key]]
 WHY[key]='Merge the handset’s isolated corner into a connected two-cell stroke'
ART['help-browser']=[part.replace('M23 11h5v10h-5z','M23 11h5v11h-5z') for part in ART['help-browser']]
# Join tiny leftover corners to existing faces without adding decorative dots.
ART['steam'] += [r(PAPER,26,7,1,1),r(PAPER,6,25,1,1)]
ART['krita'] += [r('#e5ba61',19,19,1,1)]
ART['okular'] += [r('#85b9d0',24,6,1,1)]
WHY['krita']='Merge the isolated background corner into the adjoining gold paint face'
WHY['okular']='Join the folded-page corner to the blue reading mark'
ART['firefox'] += [r('#ffbf4f',25,6,1,1)]
ART['software-updater'] += [r('#6f9e73',18,27,1,1)]
ART['uninstall'] += [r('#bd6b65',18,27,1,1)]
# Four recognisable stepped diamonds, each with an open gap to its neighbours.
def small_gem(x,y,color):
 return [p(INK,f'M{x+4} {y}h4v2h2v2h2v4h-2v2h-2v2h-4v-2h-2v-2h-2v-4h2v-2h2z'),
 p(color,f'M{x+4} {y+1}h4v2h2v2h1v2h-1v2h-2v2h-4v-2h-2v-2h-1v-2h1v-2h2z')]
add('kdiamond',small_gem(2,2,'#c77977')+small_gem(18,2,'#d4b464')+small_gem(2,18,'#76a98c')+small_gem(18,18,'#6da1bd'),'Use four broad stepped diamonds with clear gaps, rather than small cross-shaped marks')
# Final purpose-specific corrections from the contact-sheet review.
add('org.kde.ark',object_art('package')+[
 r(INK,14,7,4,16),r('#edcc91',14,8,2,3),r('#edcc91',16,13,2,3),r('#edcc91',14,18,2,3)], 'Add a clear central zipper to distinguish the archive manager from a software package')
add('io.github.peazip.PeaZip',[
 p(INK,'M6 3h16v3h5v5h2v17H3V8h3z'),p('#83ae62','M7 4h14v3h5v5h2v15H4V9h3z'),
 r('#afca87',6,8,7,17),p('#d9dfaa','M17 11h6v3h3v7h-3v3h-6v-3h-3v-7h3z'),r('#648b4a',18,15,4,5)], 'Restore PeaZip’s green archive and prominent pea symbol instead of reusing a cardboard package')
add('org.kde.kontrast',disc('#73af99','#4c826f')+[
 p(PAPER,'M13 6h6v3h3v5h3v12h-4v-6H11v6H7V14h3V9h3zM14 12v4h4v-4z'),
 p(INK,'M16 6h3v3h3v5h3v12h-4v-6h-5v-4h2v-4h-2z')], 'Restore the high-contrast split A that explains the colour-contrast tool')
add('ksirk',[
 p(INK,'M20 3h8v6h-3v3h-5v4h-5v4H5v-6h5v-4h5V6h5z'),
 p('#62757a','M21 4h6v4h-3v3h-5v4h-5v4H6v-4h5v-4h5V7h5z'),
 r(INK,5,24,23,5),p(INK,'M8 18h10v3h3v7h-3v3H8v-3H5v-7h3z'),r('#a99676',8,21,10,7),r(INK,12,22,3,5)], 'Restore KSirk’s cannon silhouette, separating it from the golf flag')
add('org.gnome.Boxes',[
 p(INK,'M4 6h10v3h4V3h10v23H18v3H4z'),r('#9cc7d3',5,7,8,21),r('#4c7f9e',14,10,4,15),r('#b8d5dc',19,4,8,21),
 r('#d5e5e4',7,9,4,10),r('#72a7b8',20,6,5,12)], 'Use two offset open virtual-machine boxes instead of an ambiguous round cube')
add('virt-manager',screen('#35586c')+[
 r('#c0d8dc',7,10,8,8),r('#7fa8bd',17,13,8,8),r('#6e96af',7,19,8,2)], 'Virtual Machine Manager’s monitor and clearly separate guest display panes')
add('virtualbox',[
 p(INK,'M13 2h6v3h6v3h4v17h-6v3h-6v3h-6v-3H5v-3H2V8h5V5h6z'),
 p('#75a6c7','M14 3h4v3h6v3h4v15h-6v3h-6v3h-4v-3H6v-3H3V9h5V6h6z'),
 p('#c2d9e2','M14 4h4v3h6v3h3v2H16v3h-2v-3H4v-2h5V7h5z'),
 p('#3a6d9c','M16 16h4v-3h7v11h-5v3h-6z'),p(PAPER,'M6 14h3v8h4v-8h2v11h-6v-3H6z')], 'VirtualBox’s blue three-face cube and pale V identify the application at small sizes')
add('juk',object_art('cd')+[
 p('#b87054','M19 7h7v4h-3v10h-2v3h-6v-5h4z')], 'Add a clear music note to distinguish the music library from a generic disc')
add('k3b',object_art('cd')+[
 p('#ce864b','M22 6h3v4h3v9h-3v4h-5v-4h-3v-5h3V9h2z'),p('#efc56f','M22 14h3v6h-3z')], 'Add a broad burning flame to distinguish disc burning from music playback')
ART['software-updater']=[part.replace('M22 18h2v3h3v3h-3v3h-2v-3h-3v-3h3z','M22 18h2v2h2v2h-2v5h-2v-5h-2v-2h2z') for part in ART['software-updater']]
for key in ['juk','k3b']:
 replace_colours(key,{'#e8e9df':'#eef0eb','#a7bfd3':'#94a6b5'})
replace_colours('virt-manager',{'#6e96af':'#7fa8bd','#378fd0':'#c0d8dc'})
# The demo's Display shortcut uses this public desktop-preferences key.
# A monitor explains Display; the generic system gear belongs to preferences-system.
add('preferences-desktop',[
 p(INK,'M3 3h26v21h-9v3h5v3H7v-3h5v-3H3z'),
 r('#c4c9c9',4,4,24,19),r('#82949f',4,21,24,2),
 r(INK,5,5,22,16),r('#3a6ea5',6,6,20,14),
 p('#76b5d2','M6 6h12v2h-4v2h-4v3H6z'),
 p('#80a276','M6 17h4v-3h4v-3h4v4h4v2h4v3H6z'),
 r('#c4c9c9',13,24,6,3),r('#82949f',8,28,16,1)], 'Replace the generic gear with a clear CRT monitor, blue desktop screen and sturdy stand')
# Semantic audit: app subjects must explain their actual purpose and identity.
add('accessories-character-map',paper('#5f869d')+lettering('A',INK,x=8,y=10)+[
 r('#5f869d',18,10,5,2),r('#5f869d',18,15,5,2),r('#5f869d',18,20,5,2)], 'Replace the keyboard with a character sheet and a prominent grid-drawn A')
add('applications-education-language',[
 p(INK,'M2 4h19v14h-7v4H8v-4H2zM14 13h16v15h-6v3h-4v-3h-6z'),
 r('#6f9b91',3,5,17,12),r('#d9c18c',15,14,14,13)]+lettering('A',PAPER,x=8,y=6)+[
 p(INK,'M18 17h9v2h-3v4h3v2h-4v-2h-3v2h-3v-2h3v-4h-2z')], 'Use two language speech panels instead of an address book')
add('balena-etcher',[
 p(INK,'M13 2h6v3h6v3h4v16h-5v3h-6v3h-5v-3H7v-3H2V8h5V5h6z'),
 p('#91bb69','M14 3h4v3h6v3h4v14h-5v3h-6v3h-3v-3H8v-3H3V9h5V6h6z'),
 p('#b7d38d','M14 4h4v3h6v3H17v3h-3v-3H4V9h5V7h5z'),
 p('#4c8050','M17 14h5v-3h5v12h-5v3h-5z'),
 p(PAPER,'M14 8h5v6h4v3h-5v7h-4v-7h-4v-3h4z')], 'Restore Etcher’s green cube and prominent flashing cue instead of a generic hard disk')
add('usb-creator-kde',[
 p(INK,'M11 2h12v9h4v18H7V11h4z'),r('#cbd3d5',12,3,10,10),r('#7c96a6',13,5,3,4),r('#7c96a6',18,5,3,4),
 r('#6d99ad',8,12,18,16),r('#a4c7d0',10,14,6,12),
 p('#7aad76','M21 16h6v3h3v8h-3v3h-7v-3h-3v-8h4z'),p(PAPER,'M23 19h2v3h3v2h-3v3h-2v-3h-3v-2h3z')], 'Use a USB stick with a create badge, matching the USB installer’s purpose')
add('bomber',[
 p(INK,'M4 9h8V4h7v5h4v3h6v3h2v5h-8v3h-4v6h-7v-6H8v-3H2v-7h2z'),
 p('#bac8cd','M5 10h8V5h5v5h4v3h6v3h2v3h-8v3h-4v6h-5v-6H9v-3H3v-5h2z'),
 p('#7a96a5','M14 6h3v8h6v3h-6v9h-3v-9H7v-3h7z'),
 p('#ce795d','M2 12h4v7H2z')], 'Restore Bomber’s aircraft silhouette; leave the bomb metaphor to the bomb games')
add('kmines',[
 p(INK,'M11 6h10v3h3v3h3v9h-3v3h-3v3H11v-3H8v-3H5v-9h3V9h3zM14 2h4v4h-4zM14 27h4v3h-4zM1 14h4v4H1zM27 14h4v4h-4zM4 4h4v4H4zM24 4h4v4h-4zM4 24h4v4H4zM24 24h4v4h-4z'),
 p('#798e96','M12 7h8v3h3v3h3v7h-3v3h-3v3h-8v-3H9v-3H6v-7h3v-3h3z'),
 r('#b8d0d4',11,11,5,4),r('#425d68',16,16,5,5)], 'Use a spiked naval mine, not a fused cartoon bomb')
add('kblackbox',[
 p(INK,'M12 3h8v3h6v3h3v16h-6v3h-6v2h-7v-3H4V9h4V6h4z'),
 p('#526c70','M13 4h6v3h6v3h3v14h-6v3h-6v2h-5v-3H5V10h4V7h4z'),
 p('#8ea5a5','M13 5h6v3h6v3h-9v4h-3v-4H6V10h4V8h3z'),
 p('#283f47','M17 16h4v-3h6v11h-6v3h-4z'),
 p(PAPER,'M7 13h7v2h2v4h-3v3h-3v-4h3v-3H9v2H7zM10 24h3v3h-3z')], 'Restore the dark puzzle box and readable question mark')
add('kfontview',[
 p('#bacbd3','M4 2h22v7h-8v17h-7V9H4z'),p(INK,'M5 3h20v5h-8v17h-5V8H5z'),
 p(INK,'M20 13h6v3h3v8h-4v3h-8v-3h-3v-7h3v-4h3z'),
 p('#a6cbd7','M20 14h5v3h3v6h-4v3h-6v-3h-3v-5h3v-4h2z'),
 p('#7796a5','M25 25h3v3h3v3h-4v-3h-2z')], 'Use a prominent type glyph and magnifying glass instead of an ordinary text document')
add('preferences-desktop-font-installer',object_art('package')+lettering('A',INK,x=13,y=12), 'Put a large typeface A on the font package rather than drawing a generic page')
add('plasmavault',[
 p(INK,'M3 6h10v2h15v4h2v16H2V8h1z'),p('#91a2aa','M4 7h8v2h15v4H5v13H3V9h1z'),r('#637785',5,13,24,14),
 p(PAPER,'M13 10h8v3h2v6h3v8H10v-8h2v-6h1zM15 13v6h5v-6z'),r(INK,17,21,2,4)], 'Use an encrypted folder with a padlock; retain the wallet only for Wallet Manager')
add('knetattach smb4k',[
 p(INK,'M3 4h10v2h15v4h2v13H2V6h1z'),p('#649ac1','M4 5h8v2h15v4H5v11H3V7h1z'),r('#8fb7cf',5,11,24,11),
 r(INK,14,22,3,4),r(INK,6,26,20,2),r(INK,6,25,3,5),r(INK,23,25,3,5)], 'Use a network folder and connection bar rather than an abstract network tree')
add('krdc',screen('#4e7c91')+[
 p('#b4d7d8','M8 10h15v2H10v2H7v-2h1zM11 14h9v2h-9zM14 18h3v3h-3z')], 'Restore the remote desktop monitor and wireless connection cue')
add('org.remmina.Remmina',disc('#7aa8bc','#527e98')+[
 p(PAPER,'M10 5h12v3h4v4h2v10h-4v4H10v-3H6V11h4zM11 9v3H9v8h4v3h8v-3h3v-8h-3V9z'),
 p('#4d9f80','M12 10h3v3h4v3h-4v3h-3v-3H9v-3h3z'),
 p('#4e8cba','M20 17h3v3h3v3h-3v3h-3v-3h-4v-3h4z')], 'Restore Remmina’s blue and green opposing connection arrows inside its pale ring')
add('filelight org.kde.filelight',disc('#59ad9b','#397d79')+[
 p('#556674','M11 3h5v8h-5V8H7V6h4zM23 17h6v5h-3v4h-4v3h-6v-7h7z'),
 p('#bcd5c1','M12 10h8v3h3v7h-3v3h-8v-3H9v-7h3z')], 'Restore the segmented disk-usage ring; remove the misleading shiny CD and hub')
add('org.kde.kclock',disc('#519ac4','#34749f')+[
 p(PAPER,'M15 7h2v8h6v2h-8z'),r('#df8c73',14,17,2,8)], 'Use the clock app’s blue clock face and hands rather than a stopwatch')
add('org.kde.kongress',[
 p(INK,'M12 2h8v3h3v6h-3v3h-8v-3H9V5h3zM8 15h16v4h4v5h-5v6H9v-6H4v-5h4z'),
 p('#bad5df','M13 3h6v3h3v4h-3v3h-6v-3h-3V6h3z'),r('#bad5df',9,16,14,6),
 r('#d7b373',5,20,22,4),r('#b88d50',10,24,12,5),r(INK,7,14,2,6),r(INK,8,13,5,2)], 'Use a conference speaker behind a lectern instead of an address book')
add('org.kde.qrca',[
 r(INK,3,3,9,9),r(PAPER,4,4,7,7),r(INK,6,6,3,3),
 r(INK,20,3,9,9),r(PAPER,21,4,7,7),r(INK,23,6,3,3),
 r(INK,3,20,9,9),r(PAPER,4,21,7,7),r(INK,6,23,3,3),
 r(INK,15,4,2,5),r(INK,14,13,5,3),r(INK,4,15,6,2),r(INK,15,20,3,8),
 r(INK,21,15,7,3),r(INK,22,22,6,6),r('#5ba6bc',19,18,3,3),r('#5ba6bc',25,19,3,2)], 'Make the QR scanner recognizable through three finder squares and clear code modules')
add('org.pgadmin.pgadmin4',[
 p(INK,'M9 2h15v3h5v17h-6v-6h-2v11h-3v4h-7v-5h4V16h-3v7H5V9H2V5h7z'),
 p('#9fc0d0','M10 3h13v3h5v15h-4v-7h-4v12h-3v4h-5v-3h4V14h-5v8H6V8H3V6h7z'),
 p('#4e83a6','M11 5h11v3h4v11h-2v-7h-6v13h-2V12H9v8H7V8h4z'),
 r(PAPER,11,8,3,3),r(PAPER,20,8,3,3)], 'Restore pgAdmin’s blue elephant with broad ears and a distinct curled trunk')
add('org.ppsspp.PPSSPP',[
 p(INK,'M11 2h10v3h2v5h-3v3h-8v-3H9V5h2zM22 11h5v3h3v7h-3v2h-5v-3h-3v-7h3zM12 20h8v3h3v5h-3v3h-8v-3H9v-5h3zM4 11h6v3h3v7h-3v2H4v-3H1v-6h3z'),
 p('#9ec5d5','M12 3h8v3h2v3h-3v3h-6V9h-3V6h2zM23 12h3v3h3v5h-3v2h-3v-3h-3v-5h3zM13 21h6v3h3v3h-3v3h-6v-3h-3v-3h3zM5 12h4v3h3v5H9v2H5v-3H2v-4h3z')], 'Use PPSSPP’s four distinct controller petals rather than six generic cross arms')
add('plank',[
 p(INK,'M12 2h8v8h-2v4h8v4h-8v6h5v-3h6v5h-4v3h-6v2h-6v-2H7v-3H3v-5h6v3h5v-6H6v-4h8v-4h-2zM15 5v3h2V5z'),
 p('#9dbfd2','M13 3h6v6h-2v6h8v2h-8v8h7v-3h4v3h-4v3h-6v2h-4v-2H8v-3H4v-3h4v3h7v-8H7v-2h8V9h-2zM14 4v5h4V4z')], 'Restore Plank’s anchor identity; remove the invented sailing boat')
add('plasma-media-center',screen('#3e83aa')+[
 p(PAPER,'M13 10h3v2h3v2h3v3h-3v2h-3v2h-3z'),r('#d7b46b',6,23,18,1)], 'Use a playback screen for the media centre instead of a film-editor strip')
add('preferences-desktop-screensaver',screen('#263c58',GOLD)+[
 p(PAPER,'M13 8h5v3h-4v5h4v3h-6v-3H9v-5h4z'),r('#e3c477',22,10,3,3),r('#e3c477',6,17,3,3)], 'Use a monitor with a night-sky screensaver rather than a generic photo frame')
add('preferences-desktop-tablet',[
 r(INK,2,9,28,19),r('#8799a5',3,10,26,17),r('#354d60',6,12,18,12),r(PAPER,26,13,2,3),r(PAPER,26,20,2,3),
 p(INK,'M23 2h5v5h-3v4h-3v4h-3v4h-5v-5h3v-4h3V6h3z'),
 p('#dab064','M24 3h3v3h-3v4h-3v4h-3v4h-3v-3h3v-4h3V7h3z')], 'Restore a drawing tablet with a prominent stylus instead of a painting on a framed picture')
add('kphotoalbum',[
 r(INK,3,3,22,22),r('#9bb5c2',4,4,20,20),r(INK,7,7,22,22),r('#e8dbc0',8,8,20,20),r('#6eadd0',10,10,16,15),
 r('#e2bf65',21,11,3,3),p('#76a679','M10 22h3v-4h4v-3h4v5h5v5H10z')], 'Use stacked photographs to distinguish the photo album from a single image viewer')
add('photolayoutseditor',[
 r(INK,2,4,28,25),r(PAPER,3,5,26,23),r('#6d9dbd',5,7,13,18),r('#8db5c8',20,7,7,8),r('#78a283',20,17,7,8),
 p('#78a283','M5 21h3v-4h4v-3h3v6h3v5H5z')], 'Show an actual multi-photo layout instead of an ordinary photograph')
add('kimagemapeditor',[
 r(INK,2,4,28,25),r('#6eadd0',3,5,26,23),p('#75a779','M4 23h4v-5h5v-4h5v6h6v4h4v3H4z'),
 p('#e7c56d','M9 9h14v2H11v9h12v-9h2v11H9z'),r(PAPER,7,7,5,5),r(PAPER,21,7,5,5),r(PAPER,21,19,5,5),r(PAPER,7,19,5,5)], 'Use a picture with a connected editable hotspot polygon instead of a paintbrush')
add('kipi-dngconverter',[
 r(INK,2,3,16,23),r('#e8e5d7',3,4,14,21),r('#639fc0',5,7,10,12),r(INK,17,8,13,22),r('#c47b70',18,9,11,20),
 p('#e3bb65','M11 22h9v-4h3v3h3v4h-3v3h-3v-3h-9z')], 'Show a source image, converted output and direction arrow instead of an ordinary image viewer')
add('kipi-expoblending',[
 r(INK,2,5,16,21),r('#54748a',3,6,14,19),r(INK,8,3,16,23),r('#89a8b2',9,4,14,21),
 r(INK,15,7,15,23),r('#d5cdad',16,8,13,21),
 p('#8d9e77','M17 23h3v-5h3v3h5v7H17z')], 'Show three overlapping exposures with distinct flat brightness levels instead of a paintbrush')
add('kipi-panorama',[
 r(INK,1,8,30,19),r('#6b9fc0',2,9,28,17),r('#c7d7d8',10,9,2,17),r('#c7d7d8',20,9,2,17),
 p('#c7ad6c','M2 23h4v-4h4v3h4v-4h5v3h4v-4h4v3h3v6H2z'),r('#e4cc8c',24,11,3,3)], 'Use a wide three-panel panoramic landscape instead of a standard photo frame')
add('krename',[
 r(INK,2,5,13,23),r(PAPER,3,6,11,21),r(INK,18,2,13,23),r(PAPER,19,3,11,21)]+lettering('A','#5f8fac',x=5,y=9)+lettering('B','#9b7960',x=22,y=6)+[
 p('#d2aa5e','M10 24h13v-4h3v3h3v4h-3v3h-3v-4H10z')], 'Use A-to-B document naming to explain batch renaming instead of a pencil alone')
add('partitionmanager',[
 p(INK,'M7 2h18v4h3v20h2v4H2v-4h2V6h3z'),r('#b5c0ca',5,7,22,19),r('#dee3e3',3,26,26,3),
 p(INK,'M11 5h10v3h4v12h-4v3H11v-3H7V8h4z'),r('#d1b367',9,8,7,12),r('#75a778',16,8,7,6),r('#6c9fbf',16,14,7,6)], 'Use a disk divided into coloured partitions instead of an undifferentiated hard drive')
add('skanpage',[
 p(INK,'M3 16h26v14H3zM8 2h15v4h3v17H6V4h2z'),r('#cad5d6',4,17,24,12),
 p(PAPER,'M8 3h14v5h3v14H7V5h1z'),r('#6095b1',10,9,10,2),r('#6095b1',10,14,12,2),r('#6095b1',10,19,8,2),
 r('#91a7b4',4,24,24,4),r('#78ac80',23,25,3,2)], 'Show a page entering a scanner rather than a text document alone')
add('dragonplayer',[
 p(INK,'M18 2h7v4h3v5h-3v5h-5v4h-7v3H5v-5h6v-3h4v-4h4V8h-4V5h3z'),
 p('#468fc0','M19 3h5v4h3v3h-3v5h-5v4h-7v3H6v-3h6v-3h4v-4h4V7h-4V6h3z'),
 p('#87bad3','M12 9h9v3h-7v3H8v-3h4z'),r(INK,2,25,28,5),r('#468fc0',3,26,26,3),
 r('#c4d6dc',5,26,4,3),r('#c4d6dc',13,26,4,3),r('#c4d6dc',21,26,4,3)], 'Restore Dragon Player’s blue dragon and film base rather than a generic film strip')
add('kaffeine',[
 p(INK,'M3 6h22v3h6v12h-6v5H6v-4H3z'),r(PAPER,4,7,20,14),r('#c5c7bd',7,22,17,3),
 p('#bfa584','M6 8h16v3h-3v3H9v-3H6z'),r('#8a603c',8,10,12,8),
 p(PAPER,'M25 11h4v7h-4v-2h2v-3h-2z'),p(PAPER,'M12 11h3v2h3v3h-3v2h-3z'),r(INK,2,28,28,2)], 'Restore Kaffeine’s coffee cup with a clear play symbol')
add('kmplayer',[
 r(INK,4,3,24,27),r('#3a4b5c',5,4,22,25),
 r('#cad6d9',6,6,3,4),r('#cad6d9',6,14,3,4),r('#cad6d9',6,22,3,4),r('#cad6d9',23,6,3,4),r('#cad6d9',23,14,3,4),r('#cad6d9',23,22,3,4),
 p('#d1a35d','M14 8h4v5h5v3h-4v4h2v5h-3v-3h-4v3h-3v-5h2v-4H9v-3h5z')], 'Restore KMPlayer’s prominent star within its perforated film frame')
add('kmymoney',disc('#c8cbd1','#9aa7ad')+[
 p('#d5ac58','M11 5h10v3h4v4h2v8h-3v4h-4v3h-8v-3H8v-4H5v-8h3V8h3z')]+lettering('K',PAPER,x=13), 'Restore KMyMoney’s gold K coin rather than reusing a wallet')
add('fr.free.Homebank',[
 p(INK,'M13 2h6v4h5v4h5v5h-3v15H6V15H3v-5h5V6h5z'),
 p('#c8aa6b','M14 3h4v4h5v4h5v3h-3v15H7V14H4v-3h5V7h5z'),
 p('#e3d8b5','M10 14h12v12H10z'),r('#709d8c',14,15,4,11),r(INK,7,27,18,2)], 'Use a recognizable home-bank building rather than the shared wallet silhouette')
add('org.gnucash.GnuCash',[
 p(INK,'M2 4h21v5h7v21H7v-4H2z'),r('#a5b9c0',3,5,19,20),r('#e8e5d7',8,10,21,19),
 r('#668e9c',10,13,13,2),r('#668e9c',10,18,8,2),r('#668e9c',10,24,16,2),
 p('#d6b46b','M23 15h5v3h3v8h-3v3h-5v-3h-3v-8h3z'),r('#8b7446',24,19,3,6)], 'Use the accounting application’s check register and coin instead of a spreadsheet grid')
add('kontact',object_art('calendar','#c2925f')+[
 r(INK,9,17,21,13),r(PAPER,10,18,19,11),p('#5c97b7','M11 19h17v3h-4v3h-8v-3h-5z')], 'Show calendar and mail together to explain the Kontact personal-information suite')
for key,c in [('korg-todo','#6c9f7b'),('zanshin','#6b9ba8')]:
 add(key,object_art('clipboard',c)+[
 p(c,'M10 12h2v3h3v-3h3V9h3v5h-3v3h-3v3h-3v-2h-2z'),r(c,10,23,12,2)], 'Make the task checklist explicit with a large check instead of ordinary text lines')
add('korgac',object_art('calendar','#c2925f')+[
 p('#d8b764','M20 14h5v3h3v6h2v3H16v-3h2v-6h2z'),r(INK,21,28,4,2)], 'Use an appointment calendar with a reminder bell instead of a plain clipboard')
add('kstars',[
 p(INK,'M7 2h8v3h4v3h4v3h5v8h-5v3h-7v-3h-4v-3H8v-3H3V6h4z'),
 p('#aebfc9','M8 3h6v3h4v3h4v3h5v6h-5v3h-5v-3h-4v-3H9v-3H4V7h4z'),
 p('#526e87','M12 8h5v3h4v3h5v4h-5v2h-3v-3h-4v-3h-3z'),r('#d1e3e3',5,7,5,4),
 p(INK,'M16 19h3v4h4v7h-3v-6h-4v6h-3v-6h-3v6H7v-7h6v-3h3z')], 'Restore the astronomy telescope rather than a generic star on a screen')
add('ktimetracker',disc('#c8d4d8','#879fae')+[
 p('#6caf7b','M16 4h6v3h4v5h2v5H16z'),p(INK,'M15 8h2v8h7v2h-9z')], 'Use an elapsed-time sector and clock hands to distinguish time tracking from a generic clock')
add('kwave',[
 p(INK,'M3 14h5v-4h4v9h3V6h4v18h3V12h4v5h4v5h-7v6h-7V14h-1v10H8v-7H3z'),
 p('#78af83','M4 15h5v-4h2v9h5V7h2v18h5V13h2v5h4v3h-7v6h-5V13h-3v10H9v-7H4z')], 'Use the audio editor’s green sound wave instead of a loudspeaker cabinet')
add('kxstitch',[
 r(INK,3,3,26,26),r('#ddd9cc',4,4,24,24),r('#acb6b4',11,4,2,24),r('#acb6b4',20,4,2,24),r('#acb6b4',4,11,24,2),r('#acb6b4',4,20,24,2),
 p('#b76965','M8 7h3v3h3v3h-3v3H8v-3H5v-3h3zM20 18h3v3h3v3h-3v3h-3v-3h-3v-3h3z'),
 p(INK,'M23 2h3v8h-3v5h-3v5h-3v-5h3v-5h3z')], 'Use stitched crosses on fabric and a needle rather than a painted landscape')
add('symboleditor',[
 r(INK,3,3,26,26),r('#4b5b62',4,4,24,24),r(PAPER,7,7,7,7),r('#4b5b62',9,9,3,3),
 p(PAPER,'M20 6h2v3h3v2h-3v3h-2v-3h-3V9h3z'),r(PAPER,7,20,7,2),r(PAPER,10,17,2,8),
 p(PAPER,'M19 18h5v2h2v4h-2v2h-5v-2h-2v-4h2zM20 20v4h3v-4z')], 'Restore the embroidery-symbol editor’s four clear symbols instead of a paintbrush picture')
add('net.pcsx2.PCSX2',tile('#536d9d','#374b75')+lettering('PS2',PAPER), 'Use the recognizable PS2 identity rather than the ambiguous P2 abbreviation')
add('sweeper',[
 p(INK,'M12 2h9v4h4v4h4v7H17v-5h3V9h-5v4H8V7h4zM25 18h5v7h-5v5H14V18h5v5h5v-5zM2 12h11v5H8v6h5v7H5v-5H2z'),
 p('#bd6d63','M13 3h7v4h4v4h4v5H18v-3h3V8h-7v4H9V8h4zM26 19h3v5h-5v5h-9V19h3v5h7v-5zM3 13h9v3H7v8h5v5H6v-5H3z')], 'Restore three separated recycling arrows rather than a generic cross-like block')
# The report-bug symbol is an actual insect, not a processor chip.
def bug_art(c):
 return [p(INK,'M11 3h10v4h3v5h5v3h-5v5h5v3h-5v5h-4v3h-8v-3H8v-5H3v-3h5v-5H3v-3h5V7h3z'),
 p(c,'M12 4h8v4h3v18h-4v4h-6v-4H9V8h3z'),r(INK,15,12,2,16),r(PAPER,12,7,2,3),r(PAPER,18,7,2,3)]
add('tools-report-bug',bug_art('#b86b62'), 'Use an unmistakable bug with legs, head and wing split instead of a chip')
add('crash-report',paper('#ad6b65')+[
 p('#ad6b65','M17 7h3v5h-3v4h4v3h-4v7h-3v-9h-3v-4h4V9h2z')], 'Use a visibly fractured report page to convey a crash instead of a generic chip')
add('utilities-energy-monitor',disc('#579c83','#37735f')+[
 p('#97bd7b','M4 18h7v-3h5v4h4v3h8v3h-8v-3h-5v-3h-4v3H4z'),
 p(PAPER,'M17 5h5v7h4v3h-5v8h-4v-8h-4v-3h4z')], 'Restore the energy monitor’s power bolt and usage wave rather than a generic plot')
add('utilities-log-viewer',[
 r(INK,2,3,28,27),r('#738b99',3,4,26,25),r('#304551',5,8,22,19),r('#c0d1d3',4,5,23,2),
 r('#b96c66',7,10,4,4),r('#72a6bf',7,17,4,4),r('#86ae7b',7,24,4,2),
 r('#c0d1d3',14,11,10,2),r('#c0d1d3',14,18,8,2),r('#c0d1d3',14,24,11,2)], 'Restore a log window with distinct severity entries instead of a clipboard')
add('org.kde.dolphin',[
 p(INK,'M3 5h10v3h15v4h2v16H2V7h1z'),p('#3d83b7','M4 6h8v3h15v4H5v13H3V8h1z'),
 r('#6fa8d0',5,13,24,14),r('#c5dce3',6,11,22,2),
 p('#a7ccdf','M11 20h3v-3h9v2h4v3h-6v2h-4v2h-5v-3H8v-3h3z')], 'Restore Dolphin’s blue folder and dolphin motif; leave the generic file-manager folder manila')
# Keep the revised symbols readable and directional at small sizes.
replace_colours('usb-creator-kde',{'#a4c7d0':'#cbd3d5'})
replace_colours('utilities-log-viewer',{'#738b99':'#c0d1d3'})
ART['kimagemapeditor'] += [r('#6eadd0',8,18,1,1)]
for key,c in [('korg-todo','#6c9f7b'),('zanshin','#6b9ba8')]:
 add(key,object_art('clipboard',c)[:5]+[
 p(c,'M9 15h3v3h3v-3h3v-3h3V9h3v5h-3v3h-3v3h-3v3h-3v-3H9z')], 'Put an unambiguous stepped check on a clear checklist canvas')
for key in ['knetattach','smb4k']:
 ART[key] += [r(INK,3,24,8,7),r(INK,22,24,8,7),r('#8fb7cf',4,25,6,5),r('#8fb7cf',23,25,6,5)]
add('org.remmina.Remmina',disc('#7aa8bc','#527e98')+[
 p(PAPER,'M11 5h10v3h4v4h2v9h-4v4H11v-3H7V11h4z'),
 p('#4d9f80','M10 9h5V6h3v3h3v3h3v3h-9v-3h-5z'),
 p('#4e8cba','M22 18h-5v-3h-3v3h-3v3H8v3h9v-3h5z')], 'Restore clear blue and green arrows pointing in opposite directions on a pale connection field')
for key in ['balena-etcher','utilities-energy-monitor']:
 ART[key]=[part for part in ART[key] if not part.startswith('<path fill="'+PAPER+'"')]
 ART[key] += [p(PAPER,'M17 7h5v4h-3v4h4v3h-4v4h-3v4h-3v-7h-3v-3h3v-4h4z')]
add('plank',[
 p(INK,'M12 2h8v8h-2v4h6v4h-6v8h4v-3h2v-5h5v8h-4v3h-7v2h-4v-2H7v-3H3v-8h5v5h2v3h4v-8H8v-4h6v-4h-2z'),
 p('#9dbfd2','M13 3h6v6h-2v6h6v2h-6v11h5v-3h3v-6h3v6h-4v3h-7v2h-2v-2H8v-3H4v-6h3v6h3v3h5V17H9v-2h6V9h-2z'),r(INK,15,5,2,2)], 'Restore Plank’s anchor with a visible ring, crossbar and two upturned flukes')
# QR modules need the code's light quiet-zone field to stay readable on black.
ART['org.kde.qrca']=[r(INK,1,1,30,30),r(PAPER,2,2,28,28)]+ART['org.kde.qrca']
WHY['org.kde.qrca']='Draw a QR code card with three clear finder squares and its meaningful light quiet-zone field, not a camera'
# Keep the insect's three pairs of legs visible against dark backgrounds.
ART['tools-report-bug'] += [r('#b86b62',4,11,7,2),r('#b86b62',4,18,7,2),r('#b86b62',4,25,7,2),r('#b86b62',21,11,7,2),r('#b86b62',21,18,7,2),r('#b86b62',21,25,7,2)]
WHY['usb-creator-kde']='Replace the generic hard disk with a USB stick and a clear create badge'
WHY['utilities-log-viewer']='Replace the clipboard with a log window containing distinct severity entries'
