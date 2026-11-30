"""Render the source-policy replacement lessons; requires PyMuPDF."""
import json
from html import escape
from pathlib import Path
import fitz

ROOT = Path(__file__).resolve().parents[1]
LESSONS = json.loads((ROOT / 'scripts/lesson-replacements.json').read_text())
CSS = '''
body {font-family: sans-serif; font-size: 12pt; line-height: 1.45; color: #253c38;}
h1 {font-size: 25pt; line-height: 1.15; color: #165c50; margin: 0 0 22pt;}
h2 {font-size: 14pt; color: #165c50; margin: 15pt 0 5pt;}
p {margin: 0 0 12pt;}
.citation {font-size: 10pt; line-height: 1.4;}
'''

def render(lesson):
    doc = fitz.open()
    pages = lesson['pages'] + [{
        'heading': 'References',
        'sections': [('Original research', lesson['citation']),
                     ('Read the source', lesson['readingUrl']),
                     ('Attribution and changes', lesson['license'])]
    }]
    for number, content in enumerate(pages, 1):
        page = doc.new_page(width=612, height=792)
        page.draw_rect(fitz.Rect(0, 0, 612, 12), color=None, fill=(0.09, 0.36, 0.31))
        page.insert_text((44, 38), 'IRISTEM  /  RESEARCH EXPLAINED', fontsize=9, color=(0.1, 0.36, 0.31))
        page.insert_text((44, 764), f'Page {number} of {len(pages)}', fontsize=9)
        heading = lesson['title'] if number == 1 else content['heading']
        body = '<h1>' + escape(heading) + '</h1>'
        for heading, text in content['sections']:
            body += '<h2>' + escape(heading) + '</h2><p>' + escape(text).replace('\n', '<br>') + '</p>'
        spare, scale = page.insert_htmlbox(fitz.Rect(44, 65, 568, 735), body, css=CSS, scale_low=1)
        if spare < 0:
            raise ValueError(f'Content exceeds page: {lesson["slug"]}, {number}')
        if number == len(pages):
            for rect in page.search_for(lesson['readingUrl']):
                page.insert_link({'kind': fitz.LINK_URI, 'from': rect, 'uri': lesson['readingUrl']})
    doc.set_metadata({'title': lesson['title'], 'author': 'IRISTEM',
                      'subject': lesson["citation"]})
    path = ROOT / 'main/pdfs/curriculums' / (lesson['slug'] + '.pdf')
    doc.save(path, garbage=4, deflate=True)
    doc.close()
    print(f'Built {path.name}: {len(pages)} pages')

if __name__ == '__main__':
    for lesson in LESSONS:
        render(lesson)
