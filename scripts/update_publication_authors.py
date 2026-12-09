"""Apply the curated author lists to both static publication views. Run from any folder."""
from pathlib import Path
from html import escape,unescape
import re,json
root=Path(__file__).resolve().parents[1]
records=json.loads((root/'data/publication-authors.json').read_text())
def plain(s):return unescape(re.sub('<[^>]+>','',s)).strip()
def authors_html(record):
 names=[]
 for name in record['authors']:
  value=escape(name)
  if name=='Rongduo Han':value='<strong class="self-author">'+value+'</strong>'
  names.append(value)
 return '<p class="paper-authors">'+', '.join(names)+'</p>'
def update_item(match):
 item=match.group()
 title=plain(re.search(r'<h3>(.*?)</h3>',item,re.S).group(1))
 selected=[r for r in records if title.startswith(r['key'])]
 assert len(selected)==1,title
 record=selected[0]
 item=re.sub(r'<p class="paper-authors">.*?</p>','',item,flags=re.S)
 if record.get('role_en'):
  replacement='<span><span lang="en">'+record['role_en']+'</span><span lang="zh-CN">'+record['role_zh']+'</span></span>'
  item=re.sub(r'(<span class="venue">.*?</span>)(?:<span>.*?</span></span>|<strong class="authorship">.*?</strong>)',lambda m:m[1]+replacement,item,count=1,flags=re.S)
 if not record.get('contributor'):
  item=item.replace('</h3>','</h3>'+authors_html(record),1)
 return item
def update_list(match):return re.sub(r'<li\b[^>]*>.*?</li>',update_item,match.group(),flags=re.S)
for filename in ['index.html','publications.html']:
 path=root/filename;html=path.read_text()
 if filename=='index.html' and 'JoyAI-LLM Flash:' not in html:
  section_start=html.index('<div class="publication-group" aria-labelledby="papers-llm">')
  end=html.index('</ol>',section_start)
  joy='<li><div class="paper-meta"><span class="venue">JD.com · LLM Tech Report</span><span><span lang="en">Contributor</span><span lang="zh-CN">贡献者</span></span></div><h3><a href="https://arxiv.org/abs/2604.03044" target="_blank" rel="noopener noreferrer">JoyAI-LLM Flash: Advancing Mid-Scale LLMs with Token Efficiency.</a></h3></li>'
  html=html[:end]+joy+html[end:]
 html=re.sub(r'<ol class="publications">.*?</ol>',update_list,html,flags=re.S)
 html=html.replace('<strong>Bold</strong> indicates first or co-first authorship.','<strong>Rongduo Han</strong> is highlighted in each author list; bold titles indicate first or co-first authorship.').replace('<strong>加粗</strong>表示本人为第一作者或共同第一作者。','作者列表中加粗本人姓名 <strong>Rongduo Han</strong>；标题加粗表示第一作者或共同第一作者。')
 html=re.sub(r'href="styles.css\?[^\"]+"','href="styles.css?v=20261209-authors"',html)
 path.write_text(html)
 print(filename,'updated')
