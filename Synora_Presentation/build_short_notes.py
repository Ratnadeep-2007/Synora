from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import pymupdf

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'output/pdf/Synora_NLP_Presentation_Short_Notes.pdf'
OUT.parent.mkdir(parents=True, exist_ok=True)
PREVIEW = ROOT / 'tmp/pdfs/short_notes'
PREVIEW.mkdir(parents=True, exist_ok=True)
pdfmetrics.registerFont(TTFont('Arial', 'C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('ArialBold', 'C:/Windows/Fonts/arialbd.ttf'))
pdfmetrics.registerFontFamily('Arial', normal='Arial', bold='ArialBold', italic='Arial', boldItalic='ArialBold')
INK = HexColor('#18232B')
MUTED = HexColor('#53616A')
ACCENT = HexColor('#24594C')
LINE = HexColor('#D8E0DF')
PALE = HexColor('#EEF4F1')
W, H = A4
M = 42
BODY = W - 2 * M
c = canvas.Canvas(str(OUT), pagesize=A4)
c.setTitle('Synora - NLP presentation short notes')
c.setAuthor('Synora project notes')
styles = {
    'body': ParagraphStyle('body', fontName='Arial', fontSize=10.5, leading=14.2, textColor=INK),
    'small': ParagraphStyle('small', fontName='Arial', fontSize=9.2, leading=12.5, textColor=MUTED),
    'table': ParagraphStyle('table', fontName='Arial', fontSize=9.5, leading=13, textColor=INK),
}


def text(value, x, top, width=BODY, style='body'):
    p = Paragraph(value, styles[style])
    _, height = p.wrap(width, H)
    p.drawOn(c, x, top - height)
    return top - height


def header(kicker, title, subtitle, page):
    c.setFillColor(ACCENT)
    c.setFont('ArialBold', 9)
    c.drawString(M, H - 39, kicker)
    c.setFillColor(INK)
    c.setFont('ArialBold', 24)
    c.drawString(M, H - 73, title)
    text(subtitle, M, H - 86, style='small')
    c.setStrokeColor(LINE)
    c.line(M, 35, W - M, 35)
    c.setFont('Arial', 8)
    c.setFillColor(MUTED)
    c.drawString(M, 22, 'Synora | Short presentation notes | Current local implementation')
    c.drawRightString(W - M, 22, str(page) + ' / 2')


def box(value, top, color=PALE):
    p = Paragraph(value, styles['body'])
    _, ph = p.wrap(BODY - 24, H)
    height = ph + 21
    c.setFillColor(color)
    c.roundRect(M, top - height, BODY, height, 6, fill=1, stroke=0)
    p.drawOn(c, M + 12, top - 10 - ph)
    return top - height


header('UNDERSTAND FIRST', 'Synora: the NLP story', 'A simple sequence to understand and present the project.', 1)
y = box('<b>What it does:</b> Synora turns meetings, messages and uploaded material into evidence-linked project knowledge, English notes and diagrams.', H - 121)
y -= 20
c.setFont('ArialBold', 10)
c.setFillColor(ACCENT)
c.drawString(M, y, 'CAPTURE  >  INTERPRET  >  REMEMBER  >  PRESENT')
y -= 19
stages = [
    ('Capture and extract text',
     '<b>Audio:</b> Vexa captures; Sarvam or configured Whisper paths transcribe. Documents, messages and images enter through their own extraction paths.'),
    ('Derive English text; keep the original',
     'Hindi/Marathi meaning is translated for English notes. Preserve names, numbers, negation and conditions. Missing translation must remain visibly incomplete.'),
    ('Resolve the project context',
     'Use explicit project context, project profiles, nearby discussion and semantic matching. Weak or ambiguous matches go to <b>Unknown Context</b>; do not guess.'),
    ('Extract structured knowledge',
     'A pretrained language model identifies <b>decisions, requirements, actions, questions, assumptions and proposals</b>. Schema checks validate the output; evidence IDs link it to sources.'),
    ('Check and maintain memory',
     'Check project scope, duplicates and conflicting replacements. Eligible routine updates can be automatic; proposals/conflicts need separate handling. Memory changes are <b>versioned</b>.'),
    ('Retrieve relevant context and present it',
     'Retrieve bounded project context rather than every transcript. Generate readable notes and visual plans for Excalidraw. <b>Meeting notes</b> cover the discussion; <b>project memory</b> has a project scope.'),
]
for i, (title, body) in enumerate(stages, 1):
    c.setFillColor(PALE)
    c.circle(M + 11, y - 10, 11, fill=1, stroke=0)
    c.setFillColor(ACCENT)
    c.setFont('ArialBold', 10)
    c.drawCentredString(M + 11, y - 13.5, str(i))
    c.setFillColor(INK)
    c.setFont('ArialBold', 12)
    c.drawString(M + 34, y - 13, title)
    y = text(body, M + 34, y - 22, BODY - 34) - 17
y -= 1
y = box('<b>Three terms to remember</b><br/><b>Evidence:</b> original support for a claim. <b>Embedding:</b> a numeric text representation used for relevance matching. <b>Memory:</b> stored project knowledge, not model retraining.', y)
assert y > 45, y
c.showPage()

header('PRESENT IN THIS ORDER', 'One example. One clear story.', 'Use ClearDesk to explain the pipeline, then finish with honest limitations.', 2)
y = H - 124
c.setFont('ArialBold', 12)
c.setFillColor(INK)
c.drawString(M, y, '1. Explain this illustrative discussion')
y -= 14
rows = [
    [Paragraph('<b>What was said</b>', styles['table']), Paragraph('<b>What to extract</b>', styles['table'])],
    [Paragraph('“Keep PostgreSQL; reject spreadsheet storage.”', styles['table']), Paragraph('Decision + rejected alternative', styles['table'])],
    [Paragraph('“Check workspace membership before every ticket update.”', styles['table']), Paragraph('Requirement', styles['table'])],
    [Paragraph('“SPEAKER_02 will implement API checks by Nov 2, 2026.”', styles['table']), Paragraph('Action + explicit owner + deadline', styles['table'])],
    [Paragraph('“Polling or server-sent events is still undecided.”', styles['table']), Paragraph('Open question; neither option is approved', styles['table'])],
]
table = Table(rows, colWidths=[BODY * .64, BODY * .36])
table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), PALE),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('LEFTPADDING', (0, 0), (-1, -1), 9), ('RIGHTPADDING', (0, 0), (-1, -1), 9),
    ('TOPPADDING', (0, 0), (-1, -1), 8), ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ('LINEBELOW', (0, 0), (-1, -1), .5, LINE),
]))
_, th = table.wrap(BODY, H)
table.drawOn(c, M, y - th)
y -= th + 15
y = text('<b>Show the output:</b> source-linked notes, preserved uncertainty, and a simple architecture diagram. Keep the full transcript available as evidence.', M, y)
y -= 13
node_w = 142
gap = (BODY - node_w * 3) / 2
for i, label in enumerate(['React ticket page', 'FastAPI ticket API', 'PostgreSQL']):
    x = M + i * (node_w + gap)
    c.setFillColor(PALE)
    c.setStrokeColor(ACCENT)
    c.roundRect(x, y - 35, node_w, 35, 5, fill=1, stroke=1)
    c.setFillColor(INK)
    c.setFont('ArialBold', 9.5)
    c.drawCentredString(x + node_w / 2, y - 21, label)
    if i < 2:
        start, end, mid = x + node_w + 2, x + node_w + gap - 2, y - 17.5
        c.setStrokeColor(ACCENT)
        c.line(start, mid, end, mid)
        c.line(end - 4, mid + 3, end, mid)
        c.line(end - 4, mid - 3, end, mid)
y -= 59
c.setFont('ArialBold', 12)
c.setFillColor(INK)
c.drawString(M, y, '2. Follow this eight-minute presentation flow')
y -= 16
agenda = [
    ('0:00–0:45', 'Problem: useful knowledge is scattered across conversations.'),
    ('0:45–1:30', 'Pipeline: source text becomes project knowledge and visual notes.'),
    ('1:30–2:30', 'Speech + translation: original source retained; English notes derived.'),
    ('2:30–3:45', 'Routing: identify the project; hold ambiguous context for review.'),
    ('3:45–5:15', 'Extraction: use the ClearDesk example above.'),
    ('5:15–6:45', 'Memory: duplicates, proposals, conflicts, versions and retrieval.'),
    ('6:45–8:00', 'Output + limits: show notes/diagram; explain what is not guaranteed.'),
]
for timing, line in agenda:
    y = text('<b>' + timing + '</b> &nbsp; ' + line, M, y, style='small') - 6
y -= 9
c.setFont('ArialBold', 12)
c.setFillColor(INK)
c.drawString(M, y, '3. Be ready for these questions')
y -= 14
for q, a in [
    ('Did you train the model?', 'No. We integrate pretrained models with routing, validation and memory logic.'),
    ('Why not keywords alone?', 'Similar wording can express opposite meanings; context and negation matter.'),
    ('Is it always correct?', 'No. Quotas, translation, speaker separation and extraction can fail. No validated overall NLP accuracy score is claimed.'),
]:
    y = text('<b>' + q + '</b> ' + a, M, y, style='small') - 7
y -= 5
y = box('<b>Closing line:</b> “Our contribution is connecting language understanding to traceable, project-specific knowledge and useful visual notes.”', y)
assert y > 45, y
c.save()
doc = pymupdf.open(OUT)
assert len(doc) == 2
for i, page in enumerate(doc):
    page.get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5)).save(PREVIEW / f'page-{i+1}.png')
    assert 'Synora' in page.get_text()
print(str(OUT))
print('Verified 2 pages; previews rendered.')
