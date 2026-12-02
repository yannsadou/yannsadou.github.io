from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urlsplit,unquote
from collections import Counter
import tinycss2,sys,xml.etree.ElementTree as ET
from PIL import Image,ImageStat
root=Path(__file__).resolve().parents[1]
pages=list(root.glob('*.html'));problems=[];external=set();checked=0;referenced=set();ids={}
for p in pages:
 soup=BeautifulSoup(p.read_text(),'html.parser'); ids[p.name]={e['id'] for e in soup.select('[id]')}
 dup=[k for k,v in Counter(e['id'] for e in soup.select('[id]')).items() if v>1]
 if dup:problems.append((p.name,'Duplicate IDs',dup))
 if len(soup.find_all('h1'))!=1:problems.append((p.name,'h1 count',len(soup.find_all('h1'))))
 if not soup.select_one('meta[name=description]'):problems.append((p.name,'no description'))
 if not soup.select_one('link[rel=canonical]'):problems.append((p.name,'no canonical'))
 for i in soup.select('img'):
  if not i.has_attr('alt'):problems.append((p.name,'Missing image alt',i.get('src')))
 for e in soup.select('[aria-controls], [aria-labelledby]'):
  for attr in ['aria-controls','aria-labelledby']:
   if e.has_attr(attr):
    for id in e[attr].split():
     if id not in ids[p.name]:problems.append((p.name,'Unknown ARIA target',id))
 for attr in ['href','src','data-lightbox']:
  for e in soup.select(f'[{attr}]'):
   value=e[attr]; url=urlsplit(value); 
   if url.scheme in ['http','https','mailto']:
    external.add(value);continue
   if value.startswith('data:'):continue
   path=root/unquote(url.path) if url.path else p
   if url.path:referenced.add(path.relative_to(root).as_posix())
   if not path.exists():problems.append((p.name,'Missing local',value))
   checked+=1
 for e in soup.select('[srcset]'):
  for item in e['srcset'].split(','):
   value,sz=item.strip().split()
   path=root/value
   if not path.exists():problems.append((p.name,'Missing srcset',value))
   else:
    referenced.add(value);w=Image.open(path).width
    if sz.endswith('w') and int(sz[:-1])!=w:problems.append((p.name,'Incorrect srcset width',value,sz,w))
 for s in soup.select('[src]'):
  if s['src'].lower().endswith('.heic'):problems.append((p.name,'HEIC in website'))
for p in pages:
 soup=BeautifulSoup(p.read_text(),'html.parser')
 for e in soup.select('a[href]'):
  url=urlsplit(e['href'])
  if url.scheme or not url.fragment:continue
  name=unquote(url.path) if url.path else p.name
  if name in ids and url.fragment not in ids[name]:problems.append((p.name,'Broken anchor',e['href']))
rules=[]
for css in sorted((root/'assets').glob('*.css')):
 rules.extend(tinycss2.parse_stylesheet(css.read_text(),skip_comments=True,skip_whitespace=True))
def parse_rules(rules):
 for r in rules:
  if r.type=='error':problems.append(('CSS parse error',r))
  if r.type=='at-rule' and r.content and r.lower_at_keyword in ['media','supports','keyframes']:
   parse_rules(tinycss2.parse_rule_list(r.content,skip_comments=True,skip_whitespace=True))
  if r.type=='qualified-rule':
   for d in tinycss2.parse_declaration_list(r.content,skip_comments=True,skip_whitespace=True):
    if d.type=='error':problems.append(('CSS declaration parse error',d))
parse_rules(rules)
for f in root.glob('assets/media/*.webp'):
 try:
  with Image.open(f) as im: im.verify()
  with Image.open(f) as im:
   rgb=im.convert('RGB');rgb.thumbnail((100,100))
   means=ImageStat.Stat(rgb).mean
   if max(means)<3:problems.append((str(f),'Corrupt/black image',means))
 except Exception as e:problems.append((f,e))
ET.parse(root/'sitemap.xml')
print(f'{len(pages)} pages; {checked} local href/src/lightbox references; {len(referenced)} distinct targets; {len(external)} external URLs; {len(rules)} top-level CSS rules.')
print(f'{len(list(root.glob("assets/media/*.webp")))} optimized WebP images.')
print('External URLs retained:',len(external))
print('Problems:',len(problems))
for e in problems:print(e)
sys.exit(bool(problems))
