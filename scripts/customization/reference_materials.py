"""Shared narrow updates for the native menu and standalone guide pages."""
import re

PDF_ROOT='/resources/docs/uard/'
LABELS={
 'en':{
  'workflows':'Interactive instructions','pdf':'PDF instructions','reference':'Reference materials',
  'orcidPdf':'ORCID registration','datasetPdf':'Creating and publishing a dataset',
  'metadataPdf':'Additional metadata fields','fairPdf':'Research data management and FAIR',
 },
 'uk':{
  'workflows':'Інтерактивні інструкції','pdf':'Інструкції у PDF','reference':'Довідкові матеріали',
  'orcidPdf':'Реєстрація через ORCID','datasetPdf':'Створення та публікація набору даних',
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
 entries=[heading('workflows'),item('/researcher-guide/','researcher'),item('/curator-guide/','curator'),'<li role="separator" class="divider"></li>',heading('pdf'),item(PDF_ROOT+'orcid-registration.pdf','orcidPdf'),item(PDF_ROOT+'dataset-creation-publication.pdf','datasetPdf'),item(PDF_ROOT+'dataset-additional-metadata.pdf','metadataPdf'),'<li role="separator" class="divider"></li>',heading('reference'),item(PDF_ROOT+'fair-data-management.pdf','fairPdf'),item('/curator-guide/uard-curator-role.pdf','curatorRole'),written[0],videos[0]]
 inner='\n'+'\n'.join('                                '+entry for entry in entries)+'\n                            '
 text=text[:match.start()]+match[1]+inner+match[3]+text[match.end():]
 text=text.replace("#{bundle['header.guides.user']}","#{bundle['org.header.guides.help']}")
 style='<h:outputStylesheet library="css" name="uard/reference-menu.css"/>'
 if style not in text:
  anchor='<o:resourceInclude path="/CustomizationFilesServlet?customFileType=header"'
  assert text.count(anchor)==1
  text=text.replace(anchor,style+'\n    '+anchor,1)
 return text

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
