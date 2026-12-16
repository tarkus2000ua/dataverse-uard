from pathlib import Path
import ast,contextlib,hashlib,importlib.util,io,json,os,re,stat,subprocess,sys,tempfile,types,xml.etree.ElementTree as ET,zipfile
import argparse
parser=argparse.ArgumentParser(description='Exercise an instructions package against an isolated production-like fixture')
parser.add_argument('--package',required=True)
parser.add_argument('--report',required=True)
options=parser.parse_args()
P=Path(options.package).resolve();R=Path(__file__).resolve().parents[2]
sys.dont_write_bytecode=True;sys.path.insert(0,str(P))
spec=importlib.util.spec_from_file_location('installer',P/'admin.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
for name in ['admin.py','reference_materials.py']:ast.parse((P/name).read_text(encoding='utf-8-sig'),feature_version=(3,9))
def git(path):return subprocess.check_output(['git','-C',str(R),'show','e04336f7ff:'+path])
def write(p,data,mode=0o640):p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data);p.chmod(mode)
def fixture(root,aliases=True):
 app=root/'app';lang=root/'lang';footer=root/'design/custom-footer.html'
 write(app/'WEB-INF/web.xml',b'<web-app></web-app>')
 for dest,src in [('dataverse_header.xhtml','src/main/webapp/dataverse_header.xhtml'),('WEB-INF/pretty-config.xml','src/main/webapp/WEB-INF/pretty-config.xml'),('WEB-INF/classes/propertyFiles/Bundle.properties','customization/lang/Bundle.properties')]:write(app/dest,git(src))
 p=app/'dataverse_header.xhtml';p.write_bytes(p.read_bytes().replace(b'</ui:composition>',b'<!-- production-header-sentinel --></ui:composition>'))
 p=app/'WEB-INF/pretty-config.xml';p.write_bytes(p.read_bytes().replace(b'</pretty-config>',b'<url-mapping id="production-sentinel"><pattern value="/production-only/"/><view-id value="/production-only.xhtml"/></url-mapping></pretty-config>'))
 for name,source in [('Bundle.properties','Bundle.properties'),('Bundle_ua.properties','Bundle_ua.properties'),('Bundle_uk.properties','Bundle_ua.properties')]:write(lang/name,git('customization/lang/'+source)+b'\nproduction.sentinel='+name.encode()+b'\n')
 write(footer,git('customization/branding/custom-footer.html'))
 write(app/'production-only.txt',b'Keep unrelated application bytes.')
 cfg={'dataverse_version':'6.12','app_dir':str(app),'language_dir':str(lang),'footer_file':str(footer),'alias_dirs':{}}
 if aliases:
  for role in ['curator','researcher']:
   d=root/'www'/role;d.mkdir(parents=True)
   cfg['alias_dirs'][role+'-guide']=str(d)
 path=root/'config.json';path.write_text(json.dumps(cfg));return cfg,path

def snapshot(root):
 out={}
 for part in ['app','lang','design','www']:
  for p in (root/part).rglob('*'):
   if p.is_file():out[str(p.relative_to(root))]=(hashlib.sha256(p.read_bytes()).hexdigest(),stat.S_IMODE(p.stat().st_mode),p.stat().st_uid,p.stat().st_gid)
 return out

def cli(*args,success=True):
 r=subprocess.run(['python3',str(P/'admin.py'),*args],capture_output=True,text=True)
 if success and r.returncode:raise AssertionError(r.stderr+r.stdout)
 if not success:assert r.returncode!=0,r.stdout
 return r

results=[]
cli('check-package');results.append('Package and Python 3.9 syntax checks passed')
manifest=json.loads((P/'manifest.json').read_text())
for e in manifest['files']:
 p=P/'payload/application'/e['path']
 if p.suffix in ['.xhtml','.html','.css']:assert b'uard2.dntb.gov.ua' not in p.read_bytes()
 if p.suffix=='.xhtml':ET.parse(p)
provenance=json.loads((P/'PDF-PROVENANCE.json').read_text())
for name,m in provenance.items():
 rel=('curator-guide/' if name=='uard-curator-role.pdf' else 'resources/docs/uard/')+name
 assert hashlib.sha256((P/'payload/application'/rel).read_bytes()).hexdigest()==m['sha256']
results.append('Payload XML, production-neutral links and original PDF hashes passed')
with tempfile.TemporaryDirectory(prefix='uard-instructions-package-test-') as temp:
 root=Path(temp);cfg,config=fixture(root);before=snapshot(root);work=root/'work'
 cli('plan','--config',str(config),'--work-dir',str(work));assert snapshot(root)==before
 plan=json.loads((work/'plan.json').read_text());assert len(plan['entries'])==len(manifest['files'])+14,len(plan['entries'])
 # 16 payload files + header + routes + four bundles + footer + seven alias files.
 assert 'institution-registration-email.xhtml' in (work/'changes.diff').read_text()
 results.append('Plan is read-only; ADD/REPLACE/merge/alias inventory generated')
 cli('apply','--work-dir',str(work))
 for e in manifest['files']:assert (Path(cfg['app_dir'])/e['path']).read_bytes()==(P/'payload/application'/e['path']).read_bytes()
 header=(root/'app/dataverse_header.xhtml').read_text();assert 'production-header-sentinel' in header and header.count('uard-guides__icon')==len(__import__('reference_materials').MENU_ICONS)
 assert 'production-sentinel' in (root/'app/WEB-INF/pretty-config.xml').read_text()
 assert '/institution-registration-email.xhtml' in Path(cfg['footer_file']).read_text()
 assert 'href="/documents.xhtml"' in Path(cfg['footer_file']).read_text()
 for name in ['Bundle.properties','Bundle_uk.properties','Bundle_ua.properties']:assert 'production.sentinel='+name in (root/'lang'/name).read_text()
 for role in ['curator','researcher']:assert (Path(cfg['alias_dirs'][role+'-guide'])/'index.html').read_bytes()==(P/'payload/application'/f'{role}-guide/index.html').read_bytes()
 for rel,meta in before.items():
  p=root/rel;assert stat.S_IMODE(p.stat().st_mode)==meta[1] and p.stat().st_uid==meta[2] and p.stat().st_gid==meta[3]
 results.append('Apply preserves production-only code, email registration, routes, labels and file metadata; aliases match')
 war=root/'updated.war';cli('build-war','--work-dir',str(work),'--output',str(war))
 with zipfile.ZipFile(war) as z:assert z.testzip() is None and z.read('production-only.txt')==b'Keep unrelated application bytes.' and z.read('curator-guide/index.html')==(P/'payload/application/curator-guide/index.html').read_bytes()
 results.append('Updated production-based WAR builds and passes CRC/content checks')
 cli('rollback','--work-dir',str(work));assert snapshot(root)==before
 results.append('Rollback restores every original file and removes only additions')
with tempfile.TemporaryDirectory(prefix='uard-instructions-package-stale-') as temp:
 root=Path(temp);cfg,config=fixture(root,False);work=root/'work';cli('plan','--config',str(config),'--work-dir',str(work))
 p=Path(cfg['footer_file']);p.write_bytes(p.read_bytes()+b'\n<!-- later operator edit -->');after_edit=snapshot(root)
 cli('apply','--work-dir',str(work),success=False);assert snapshot(root)==after_edit and not (work/'originals').exists()
 results.append('A stale preimage stops the whole installation before any target write')
with tempfile.TemporaryDirectory(prefix='uard-instructions-package-failure-') as temp:
 root=Path(temp);cfg,config=fixture(root,False);work=root/'work';before=snapshot(root)
 cli('plan','--config',str(config),'--work-dir',str(work))
 original=mod.atomic;count=[0]
 def fail_once(*args):
  count[0]+=1
  if count[0]==3:raise OSError('Simulated interrupted disk write')
  return original(*args)
 mod.atomic=fail_once
 try:
  try:
   with contextlib.redirect_stdout(io.StringIO()):mod.apply(types.SimpleNamespace(work_dir=str(work)))
  except OSError:pass
  else:raise AssertionError('Failure injection did not run')
 finally:mod.atomic=original
 assert snapshot(root)==before
 cli('rollback','--work-dir',str(work));assert snapshot(root)==before
 results.append('Injected write failure automatically restores all targets; recovery rollback remains valid')
with tempfile.TemporaryDirectory(prefix='uard-instructions-package-drift-') as temp:
 root=Path(temp);cfg,config=fixture(root,False);p=root/'app/dataverse_header.xhtml';p.write_bytes(p.read_bytes().replace(b'uard-guides-menu',b'unsupported-menu'));before=snapshot(root)
 cli('plan','--config',str(config),'--work-dir',str(root/'work'),success=False);assert snapshot(root)==before and not (root/'work').exists()
 results.append('An unsupported header stops preparation without mutation')
Path(options.report).write_text(json.dumps({'status':'passed','checks':results},indent=2))
print(json.dumps({'status':'passed','checks':results},indent=2))
