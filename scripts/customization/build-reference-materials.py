#!/usr/bin/env python3
"""Copy the maintained reference assets to the application's public resources."""
from pathlib import Path
import argparse,hashlib,json,shutil,re
ROOT=Path(__file__).resolve().parents[2]
def assets():
 entries=json.loads((ROOT/'customization/reference-materials/assets.json').read_text(encoding='utf-8'))
 for item in entries:
  source=ROOT/item['source'];destination=ROOT/'src/main/webapp'/item['destination']
  assert source.is_file(),source
  yield source,destination
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--check',action='store_true');args=parser.parse_args()
 css=ROOT/'src/main/webapp/resources/css/uard/documents.css'
 page=ROOT/'src/main/webapp/documents.xhtml'
 digest=hashlib.sha256(css.read_bytes()).hexdigest()[:12]
 text=page.read_text(encoding='utf-8')
 pattern=r'/resources/css/uard/documents\.css(?:\?v=[a-f0-9]+)?'
 expected='/resources/css/uard/documents.css?v='+digest
 assert len(re.findall(pattern,text))==1
 updated=re.sub(pattern,expected,text)
 if args.check:assert updated==text,'Rebuild reference materials to refresh the catalog stylesheet URL'
 elif updated!=text:page.write_text(updated,encoding='utf-8')
 count=0
 for source,destination in assets():
  if args.check:
   assert destination.is_file() and hashlib.sha256(source.read_bytes()).digest()==hashlib.sha256(destination.read_bytes()).digest(),destination
  else:destination.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,destination)
  count+=1
 print(('Verified' if args.check else 'Built')+f' {count} public reference assets.')
