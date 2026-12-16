"""Shared narrow updates for the native menu and standalone guide pages."""
import re

PDF_ROOT='/resources/docs/uard/'
LABELS={
 'en':{
  'workflows':'Interactive instructions','pdf':'PDF instructions','reference':'Reference materials',
  'orcidPdf':'ORCID registration','datasetPdf':'Creating and publishing a dataset',
  'recommendationsShort':'Methodological recommendations: abridged version',
  'metadataPdf':'Additional metadata fields','fairPdf':'Research data management and FAIR',
 },
 'uk':{
  'workflows':'Інтерактивні інструкції','pdf':'Інструкції у PDF','reference':'Довідкові матеріали',
  'orcidPdf':'Реєстрація через ORCID','datasetPdf':'Створення та публікація набору даних',
  'recommendationsShort':'Методичні рекомендації: скорочена версія',
  'metadataPdf':'Допоміжні поля метаданих','fairPdf':'Управління даними: рекомендації FAIR',
 }
}

def merge_bundle(text,lang,all_labels=None):
 values=dict(all_labels or {})
 values.update({'org.header.guides.'+key:value for key,value in LABELS[lang].items()})
 newline='\r\n' if '\r\n' in text else '\n'
 lines=text.splitlines(keepends=True)
 for key,value in values.items():
  found=[i for i,line in enumerate(lines) if line.startswith(key+'=')]
  assert len(found)<=1,key
  if found:lines[found[0]]=key+'='+value+newline
  else:
   if lines and not lines[-1].endswith(('\n','\r')):lines[-1]+=newline
   lines.append(key+'='+value+newline)
 return ''.join(lines)

def update_header(text):
 pattern=r'(<ul class="dropdown-menu" aria-labelledby="uard-guides-menu">)(.*?)(</ul>)'
 match=re.search(pattern,text,re.S);assert match,'Expected native guide dropdown'
 items=re.findall(r'<li>.*?</li>',match[2],re.S)
 written=[li for li in items if 'org.header.guides.written' in li]
 videos=[li for li in items if 'org.header.guides.videos' in li]
 assert len(written)==len(videos)==1
 def item(path,key,uk=True):
  return '<li><a href="#{request.contextPath}'+path+'" target="_blank" rel="noopener"'+(' hreflang="uk"' if uk else '')+'><h:outputText value="#{bundle[\'org.header.guides.'+key+'\']}"/></a></li>'
 def heading(key):return '<li class="dropdown-header"><h:outputText value="#{bundle[\'org.header.guides.'+key+'\']}"/></li>'
 entries=[heading('workflows'),item('/researcher-guide/','researcher'),item('/curator-guide/','curator'),'<li role="separator" class="divider"></li>',heading('pdf'),item(PDF_ROOT+'orcid-registration.pdf','orcidPdf'),item(PDF_ROOT+'dataset-creation-publication.pdf','datasetPdf'),item(PDF_ROOT+'dataset-additional-metadata.pdf','metadataPdf'),'<li role="separator" class="divider"></li>',heading('reference'),item(PDF_ROOT+'methodological-recommendations-short.pdf','recommendationsShort'),item(PDF_ROOT+'fair-data-management.pdf','fairPdf'),item('/curator-guide/uard-curator-role.pdf','curatorRole'),written[0],videos[0]]
 inner='\n'+'\n'.join('                                '+entry for entry in entries)+'\n                            '
 text=text[:match.start()]+match[1]+inner+match[3]+text[match.end():]
 text=text.replace("#{bundle['header.guides.user']}","#{bundle['org.header.guides.help']}")
 style='<link rel="stylesheet" href="#{request.contextPath}/resources/css/uard/reference-menu.css" />'
 text=text.replace('<h:outputStylesheet library="css" name="uard/reference-menu.css"/>',style)
 if '/resources/css/uard/reference-menu.css' not in text:
  anchor='<o:resourceInclude path="/CustomizationFilesServlet?customFileType=header"'
  assert text.count(anchor)==1
  text=text.replace(anchor,style+'\n    '+anchor,1)
 return decorate_menu(text)

def finish_guide(text):
 text=re.sub(r'<div class="eyebrow">[^<]*(?:Прототип|ПРОТОТИП)[^<]*</div>','',text)
 text=re.sub(r'(?i)\s*·\s*про(?:то){0,2}тип\s*[0-9.]+','',text)
 text=text.replace('Пропозиція редакційної політики UaRD','Перевірка готовності').replace('Пропозиція редакційного мінімуму UaRD','Перевірка готовності')
 text=text.replace('Пропозиція політики · коментар автору','Коментар автору').replace('Зразок відповіді куратору · пропозиція','Зразок відповіді куратору')
 text=text.replace('Таблиця — пропозиція редакційного мінімуму UaRD.','Таблиця містить основні перевірки перед поданням.')
 text=re.sub(r'Пропозиція політики:\s*([а-яіїєґ])',lambda m:m[1].upper(),text)
 for old in ['проєкт політики','пропозиція порядку роботи','Пропозиція редакційної політики','Пропозиція комунікації']:
  text=text.replace(old,'порядок роботи UaRD')
 text=text.replace('пропозиція узгодження з куратором','узгодження з куратором').replace('пропозиція робочого порядку','робочий порядок').replace('пропозиція комунікації','порядок комунікації')
 text=re.sub(r'<span[^>]*>Проєкт для обговорення</span>','',text)
 text=text.replace('uard-curator-role-draft-20261212.pdf','uard-curator-role.pdf').replace('PDF · 30 с.','PDF · 31 с.')
 text=text.replace('Пам’ятка куратора · Dataverse','Інструкція куратора · Dataverse').replace('UaRD · Пам’ятка куратора','UaRD · Інструкція куратора')
 text=re.sub(r'(?i)\s*·\s*для обговорення','',text)
 text=text.replace('Прототип не передбачає єдиної обов’язкової ліцензії.','').replace('Цей прототип не встановлює єдиної обов’язкової ліцензії.','')
 text=re.sub(r'<p class="print-footer">.*?</p>','<p class="print-footer">UaRD · Інструкція дослідника</p>',text,flags=re.S) if 'Інструкція дослідника' in text else text
 text=text.replace('[П]','')
 return text

def update_footer(text):
 old='<span class="uard-footer__pending" data-footer-text="documents">Документи</span>'
 new='<a href="/documents.xhtml" data-footer-text="documents">Документи</a>'
 if old in text:assert text.count(old)==1;return text.replace(old,new,1)
 assert new in text
 return text


MENU_ICONS={
 'researcher':'glyphicon glyphicon-education',
 'curator':'glyphicon glyphicon-check',
 'orcidPdf':'icon-document','datasetPdf':'icon-document',
 'recommendationsShort':'icon-document',
 'metadataPdf':'icon-document','fairPdf':'glyphicon glyphicon-leaf',
 'curatorRole':'icon-document','written':'glyphicon glyphicon-book',
 'videos':'glyphicon glyphicon-facetime-video',
}

def decorate_menu(text):
 pattern=r'(<ul class="dropdown-menu" aria-labelledby="uard-guides-menu">)(.*?)(</ul>)'
 match=re.search(pattern,text,re.S);assert match
 body=re.sub(r'<li class="dropdown-header">.*?</li>\s*','',match[2],flags=re.S)
 seen=[]
 def decorate(item):
  markup=item[0]
  label=re.search(r'<h:outputText\b[^>]*org\.header\.guides\.(\w+)[^>]*/>',markup)
  if label is None:return markup
  key=label[1];assert key in MENU_ICONS,key;seen.append(key)
  if 'uard-guides__icon' in markup:return markup
  icon='<span class="uard-guides__icon" aria-hidden="true"><i class="'+MENU_ICONS[key]+'"></i></span>'
  markup=markup.replace('<a ','<a class="uard-guides__link" ',1)
  markup=re.sub(r'(<a\b[^>]*>)',lambda m:m[1]+icon,markup,count=1)
  markup=markup.replace(label[0],'<span class="uard-guides__label">'+label[0]+'</span>',1)
  href=re.search(r'href="([^"]*)"',markup);assert href
  if href[1].endswith('.pdf'):markup=markup.replace('</a>','<span class="uard-guides__format">PDF</span></a>',1)
  return markup
 body=re.sub(r'<li>.*?</li>',decorate,body,flags=re.S)
 assert sorted(seen)==sorted(MENU_ICONS),seen
 return text[:match.start()]+match[1]+body+match[3]+text[match.end():]
