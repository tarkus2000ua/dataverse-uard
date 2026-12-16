from pathlib import Path
import argparse,copy,hashlib,json,re,shutil,subprocess,xml.etree.ElementTree as ET,zipfile
R=Path(__file__).resolve().parents[2]

def build(base,out,readme,repo):
 manifest=json.loads((base/'manifest.json').read_text());commit=manifest['source_commit'];assert re.fullmatch('[a-f0-9]{40}',commit)
 date=manifest['date'];name='uard-instructions-manual-'+date;P=out/name;archive=out/(name+'.zip');assert not P.exists() and not archive.exists();P.mkdir(parents=True)
 def sha(data):return hashlib.sha256(data).hexdigest()
 for e in manifest['files']:
  src=base/'payload/application'/e['path'];assert sha(src.read_bytes())==e['sha256'];dst=P/'01-copy-to-application'/e['path'];dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
 D=P/'02-edit-existing';D.mkdir()
 def git(path,rev=commit):return subprocess.check_output(['git','-C',str(repo),'show',rev+':'+path])
 X='http://www.w3.org/1999/xhtml';H='http://java.sun.com/jsf/html';ET.register_namespace('',X);ET.register_namespace('h',H)
 header=git('src/main/webapp/dataverse_header.xhtml').decode();tree=ET.fromstring(header)
 menu=next(el for el in tree.iter('{'+X+'}li') if any(child.tag=='{'+X+'}a' and child.attrib.get('id')=='uard-guides-menu' for child in el))
 menu=copy.deepcopy(menu);menu.tail=None
 menu_text=ET.tostring(menu,encoding='unicode');(D/'01-header-menu.fragment.xhtml').write_text(menu_text+'\n')
 link=next(el for el in tree.iter('{'+X+'}link') if 'reference-menu.css' in el.attrib.get('href',''));link=copy.deepcopy(link);link.tail=None
 link_text=ET.tostring(link,encoding='unicode');(D/'02-header-stylesheet.fragment.xhtml').write_text(link_text+'\n')
 used=[]
 for el in menu.iter():
  match=re.fullmatch(r"#\{bundle\['([^']+)'\]\}",el.attrib.get('value',''))
  if match:used.append(match[1])
 assert len(used)==len(set(used));menu_count=len(used)-1;pdf_count=sum(1 for el in menu.iter() if el.attrib.get('class')=='uard-guides__format')
 values=json.loads((base/'merge/labels.json').read_text())
 for lang,file in [('en','04-Bundle.en.fragment.properties'),('uk','05-Bundle.uk.fragment.properties')]:
  content=f'# Merge these {len(used)} entries into the existing bundle; do not replace the whole file.\n'
  content+=''.join(key+'='+values[lang][key]+'\n' for key in used)
  (D/file).write_text(content,encoding='utf-8')
 PP='http://ocpsoft.com/prettyfaces/3.3.0';ET.register_namespace('',PP)
 pretty=ET.fromstring(git('src/main/webapp/WEB-INF/pretty-config.xml'))
 maps=[el for el in pretty if el.attrib.get('id') in ['uard-curator-guide','uard-researcher-guide']];assert len(maps)==2
 pretty_text='\n\n'.join(ET.tostring(el,encoding='unicode').strip() for el in maps)
 (D/'03-pretty-config.fragment.xml').write_text(pretty_text+'\n')
 footer='<a href="/documents.xhtml" data-footer-text="documents">Документи</a>'
 (D/'06-footer-documents.fragment.html').write_text(footer+'\n',encoding='utf-8')
 (D/'07-footer-source-links.fragment.json').write_text('{"documents": "/documents.xhtml"}\n')
 shutil.copyfile(readme,P/'README.md');shutil.copyfile(base/'PDF-PROVENANCE.json',P/'PDF-PROVENANCE.json')
 # Exercise the exact pasted fragments against the production-like baseline.
 before=git('src/main/webapp/dataverse_header.xhtml','e04336f7ff').decode()
 marker=before.index('id="uard-guides-menu"');start=before.rfind('<li',0,marker);end=marker+re.search(r'</ul>\s*</li>',before[marker:]).end()
 old_menu=before[start:end]
 merged=before[:start]+menu_text+before[end:]
 opening=re.search(r'<ui:composition\b[^>]*>',merged).end();merged=merged[:opening]+'\n'+link_text+merged[opening:]
 merged_root=ET.fromstring(merged)
 def controls(root):return [(el.tag,key,value) for el in root.iter() for key,value in el.attrib.items() if key in ['rendered','action','actionListener','onclick','oncomplete'] or key.endswith('}rendered')]
 assert controls(ET.fromstring(before))==controls(merged_root)
 old_written=next(el.attrib['href'] for el in ET.fromstring('<div xmlns="'+X+'" xmlns:h="'+H+'">'+old_menu+'</div>').iter('{'+X+'}a') if 'NavbarGuidesUrl' in el.attrib.get('href',''))
 new_written=next(el.attrib['href'] for el in menu.iter('{'+X+'}a') if 'NavbarGuidesUrl' in el.attrib.get('href',''));assert old_written==new_written
 assert len([el for el in menu.iter('{'+X+'}a') if el.attrib.get('target')=='_blank'])==menu_count
 assert len([el for el in menu.iter() if el.attrib.get('class')=='uard-guides__format'])==pdf_count
 old_pretty=git('src/main/webapp/WEB-INF/pretty-config.xml','e04336f7ff').decode();merged_pretty=old_pretty.replace('</pretty-config>',pretty_text+'\n</pretty-config>');ET.fromstring(merged_pretty)
 old_footer=git('customization/branding/custom-footer.html','e04336f7ff').decode();old_span='<span class="uard-footer__pending" data-footer-text="documents">Документи</span>';assert old_footer.count(old_span)==1
 new_footer=old_footer.replace(old_span,footer);assert '/institution-registration-email.xhtml' in new_footer
 for e in manifest['files']:
  p=P/'01-copy-to-application'/e['path'];assert sha(p.read_bytes())==e['sha256']
  if p.suffix in ['.html','.xhtml','.css']:assert b'uard2.dntb.gov.ua' not in p.read_bytes()
  if p.suffix=='.xhtml':ET.parse(p)
 for lang,file in [('en','04-Bundle.en.fragment.properties'),('uk','05-Bundle.uk.fragment.properties')]:
  lines=[s for s in (D/file).read_text().splitlines() if s and not s.startswith('#')];assert len(lines)==len(used) and len(set(s.split('=',1)[0] for s in lines))==len(used)
 assert sha((P/'01-copy-to-application/resources/css/uard/reference-menu.css').read_bytes())[:12] in link_text
 new_manifest={'schema':1,'installation':'manual-copy-and-edit','date':date,'dataverse_version':'6.12','source_commit':commit,'files':manifest['files'],'retained_prerequisites':manifest['retained_prerequisites']}
 (P/'manifest.json').write_text(json.dumps(new_manifest,ensure_ascii=False,indent=2)+'\n')
 listing='ACTION\tPACKAGE PATH\tTARGET\n'+''.join('COPY\t01-copy-to-application/'+e['path']+'\tAPP/'+e['path']+'\n' for e in manifest['files'])
 listing+='EDIT\t02-edit-existing/01-header-menu.fragment.xhtml\tAPP/dataverse_header.xhtml: only the Help menu li\nEDIT\t02-edit-existing/02-header-stylesheet.fragment.xhtml\tAPP/dataverse_header.xhtml: stylesheet link\nEDIT\t02-edit-existing/03-pretty-config.fragment.xml\tAPP/WEB-INF/pretty-config.xml: inside the root\nEDIT\t02-edit-existing/04-Bundle.en.fragment.properties\tPackaged fallback + existing external EN bundle\nEDIT\t02-edit-existing/05-Bundle.uk.fragment.properties\tExisting external UK/UA bundles\nEDIT\t02-edit-existing/06-footer-documents.fragment.html\tFOOTER: only Documents marker\nOPTIONAL SOURCE EDIT\t02-edit-existing/07-footer-source-links.fragment.json\tSource links.json: only documents field\n'
 (P/'FILES.tsv').write_text(listing)
 validation='''# Перевірки ручного пакета

- Усі 16 файлів збігаються за SHA-256 із перевіреним пакетом коміту c5793285bf.
- На копії продуктивного базового header e04336f7ff вставлено саме надані фрагменти; XHTML коректний, збережені rendered/action/actionListener/onclick/oncomplete та вихідний вираз NavbarGuidesUrl.
- Меню містить 9 посилань і 5 позначок PDF; усі 10 ключів є у двох фрагментах перекладів без дублікатів.
- Обидва маршрути коректно вставляються всередину PrettyFaces XML.
- Заміна лише елемента Документи зберігає продуктивне посилання institution-registration-email.xhtml.
- URL CSS відповідає хешу включеного файла; публічний payload не містить адрес UaRD2.
- В архіві немає Python, shell або інших установчих скриптів; вбудований JavaScript інтерактивних HTML-інструкцій збережений.

Це перевірка файлів і модель ручного внесення змін. Продуктивне встановлення та перевірку після нього виконує адміністратор за README.md.
'''
 validation=validation.replace('Усі 16 файлів',f'Усі {len(manifest["files"])} файлів').replace('9 посилань і 5 позначок PDF',f'{menu_count} посилань і {pdf_count} позначок PDF').replace('усі 10 ключів',f'усі {len(used)} ключів').replace('коміту c5793285bf','коміту '+commit[:10])
 (P/'VALIDATION.md').write_text(validation,encoding='utf-8')
 sums=[]
 for path in sorted(P.rglob('*')):
  if path.is_file():
   assert path.suffix.lower() not in ['.py','.sh','.ps1','.cmd','.bat','.exe']
   sums.append(sha(path.read_bytes())+'  '+path.relative_to(P).as_posix())
 (P/'SHA256SUMS').write_text('\n'.join(sums)+'\n')
 with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for path in sorted(P.rglob('*')):
   if path.is_file():
    entry=zipfile.ZipInfo(name+'/'+path.relative_to(P).as_posix(),tuple(int(v) for v in date.split('-'))+(0,0,0));entry.create_system=3;entry.external_attr=0o100644<<16;z.writestr(entry,path.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
 with zipfile.ZipFile(archive) as z:assert z.testzip() is None
 digest=sha(archive.read_bytes());(out/(archive.name+'.sha256')).write_text(digest+'  '+archive.name+'\n')
 print(json.dumps({'archive':str(archive),'bytes':archive.stat().st_size,'sha256':digest,'files_to_copy':len(manifest['files']),'manual_fragments':7,'installer_scripts':0,'validation':'passed'},indent=2))

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--base-package',required=True);parser.add_argument('--output-dir',required=True);parser.add_argument('--repo',required=True);parser.add_argument('--readme',required=True);a=parser.parse_args();build(Path(a.base_package),Path(a.output_dir),Path(a.readme),Path(a.repo))
