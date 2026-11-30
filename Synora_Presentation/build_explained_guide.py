"""Presentation study guide: explicit page flow, wrapped text, native diagrams."""
from pathlib import Path
import re
import pymupdf
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Flowable

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'output/pdf/Synora_NLP_Explained_Presentation_Guide.pdf'
PREVIEW = ROOT / 'tmp/pdfs/explained_guide'
OUT.parent.mkdir(parents=True, exist_ok=True)
PREVIEW.mkdir(parents=True, exist_ok=True)
for name, file in [('Arial', 'arial.ttf'), ('ArialBold', 'arialbd.ttf'), ('ArialItalic', 'ariali.ttf')]:
    pdfmetrics.registerFont(TTFont(name, 'C:/Windows/Fonts/' + file))
pdfmetrics.registerFontFamily('Arial', normal='Arial', bold='ArialBold', italic='ArialItalic', boldItalic='ArialBold')
INK = colors.HexColor('#192A31')
GREEN = colors.HexColor('#255C50')
MUTED = colors.HexColor('#52636B')
PALE = colors.HexColor('#EDF4F0')
LINE = colors.HexColor('#D5DFDB')
WIDTH = A4[0] - 88
styles = {
    'body': ParagraphStyle('body', fontName='Arial', fontSize=10.5, leading=15.1, textColor=INK, spaceAfter=8),
    'small': ParagraphStyle('small', fontName='Arial', fontSize=9.4, leading=13.1, textColor=MUTED, spaceAfter=6),
    'title': ParagraphStyle('title', fontName='ArialBold', fontSize=23, leading=27, textColor=INK, spaceAfter=9),
    'h': ParagraphStyle('h', fontName='ArialBold', fontSize=12.3, leading=16, textColor=GREEN, spaceBefore=9, spaceAfter=6),
    'kicker': ParagraphStyle('kicker', fontName='ArialBold', fontSize=9, leading=12, textColor=GREEN, spaceAfter=9),
    'cell': ParagraphStyle('cell', fontName='Arial', fontSize=9.5, leading=13, textColor=INK),
}
story = []


def p(value, style='body'):
    value = re.sub(r'&(?!amp;|lt;|gt;|quot;|apos;|#\d+;)', '&amp;', value)
    story.append(Paragraph(value, styles[style]))


def heading(value):
    p(value, 'h')


def page(number, title, intro):
    if number > 1:
        story.append(PageBreak())
    p(f'SYNORA / NLP PRESENTATION GUIDE / {number:02d}', 'kicker')
    p(title, 'title')
    p(intro, 'small')
    story.append(Spacer(1, 6))


def cue(value):
    table = Table([[Paragraph('<b>What to say</b><br/>' + value, styles['body'])]], colWidths=[WIDTH])
    table.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), PALE), ('LEFTPADDING', (0, 0), (-1, -1), 12), ('RIGHTPADDING', (0, 0), (-1, -1), 12), ('TOPPADDING', (0, 0), (-1, -1), 10), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]))
    story.append(Spacer(1, 7))
    story.append(table)


def table(rows, fractions):
    values = [[Paragraph(v, styles['cell']) for v in row] for row in rows]
    t = Table(values, colWidths=[WIDTH * f for f in fractions], hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), PALE), ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 8), ('TOPPADDING', (0, 0), (-1, -1), 7), ('BOTTOMPADDING', (0, 0), (-1, -1), 7), ('LINEBELOW', (0, 0), (-1, -1), .45, LINE)]))
    story.append(t)
    story.append(Spacer(1, 8))


class Process(Flowable):
    def __init__(self, labels):
        super().__init__()
        self.labels = labels
        self.width = WIDTH
        self.height = 65

    def draw(self):
        c = self.canv
        gap = 16
        width = (WIDTH - gap * (len(self.labels) - 1)) / len(self.labels)
        for i, label in enumerate(self.labels):
            x = i * (width + gap)
            c.setFillColor(PALE)
            c.setStrokeColor(GREEN)
            c.roundRect(x, 13, width, 43, 5, fill=1, stroke=1)
            lines = label.split('|')
            c.setFillColor(INK)
            c.setFont('ArialBold', 9)
            for j, line in enumerate(lines):
                c.drawCentredString(x + width / 2, 38 - j * 12, line)
            if i + 1 < len(self.labels):
                c.setStrokeColor(GREEN)
                start, end, y = x + width + 2, x + width + gap - 2, 34
                c.line(start, y, end, y)
                c.line(end - 3, y + 3, end, y)
                c.line(end - 3, y - 3, end, y)


page(1, 'Start with the problem', 'Follow the current local pipeline in order: source input, language understanding, memory and visual output.')
heading('What is Synora?')
p('Synora is a workspace that turns conversations and source material into organized project knowledge. It accepts meeting transcripts, messages and uploads, then helps connect useful statements to the right project and show them as notes and diagrams.')
p('Imagine a team discussing two projects in one call. They select a database for one project, reject an alternative, assign a task and leave another question open. A transcript records everything, but a reader still has to determine which statement belongs where and what was actually agreed.')
heading('Why does this need NLP?')
p('<b>Natural Language Processing (NLP)</b> is the processing of human language by software. Here, the important work is interpreting project context, extracting useful facts and commitments, translating mixed-language speech, and summarizing without changing the meaning.')
story.append(Process(['Source|material', 'Interpret|language', 'Maintain|knowledge', 'Notes and|diagrams']))
heading('What the project contributes')
p('The contribution is the connection between language processing and a controlled knowledge workflow: source evidence, project routing, structured candidates, conflict handling, versioned memory and visual presentation. It is more than placing a chatbot next to a transcript.')
heading('What we built versus what we integrated')
p('Synora integrates <b>pretrained</b> speech, language and embedding models. We did not train a new foundation model. The application code handles orchestration, scope checks, structured validation, persistence, retrieval and canvas rendering.')
cue('“Our problem is not a lack of text. It is that project knowledge is scattered, repeated and sometimes contradictory. Synora helps turn that text into traceable project context.”')

page(2, 'From speech to usable English text', 'First understand the difference between recording audio, recognizing words, identifying speakers and interpreting meaning.')
heading('1. Capture is not transcription')
p('<b>Vexa</b> joins a meeting and captures audio. It is the capture component. Speech recognition is performed by configured services: Sarvam, hosted Whisper, or local faster-whisper fallback when enabled. Availability depends on configuration, credits and quotas.')
heading('2. Automatic Speech Recognition (ASR)')
p('ASR converts speech into text segments, often with timestamps. If a person says “Keep PostgreSQL,” ASR tries to recognize those words. It does not by itself decide whether this is a final decision, a quotation or a rejected suggestion.')
p('<b>Diarization</b> is a different task: separating “who spoke when.” A generic label such as SPEAKER_02 is not a verified real identity. Local Whisper fallback did not pass the earlier three-speaker identification test, so do not promise reliable speaker recognition on every path.')
heading('3. Translate the meaning, not just individual words')
p('The discussion may mix English, Hindi and Marathi. Synora keeps original material and derives English presentation text for downstream notes. Translation uses Sarvam and an independent configured LLM fallback. The code also uses language metadata, script checks and some Roman Indic patterns to decide when translation is needed.')
table([
    ['<b>Example input</b>', '<b>Intended English meaning</b>'],
    ['“Har ticket update se pehle membership check hona chahiye.”', 'Membership must be checked before every ticket update.'],
    ['“Confirmation shivay ticket delete karu naka.”', 'Do not delete a ticket without confirmation.'],
], [.52, .48])
p('The translated version must retain names, dates, negation and conditions. Hindi and Marathi can share a script, and Romanized speech is difficult; these checks are not perfect language identification. If translation fails, the original should remain available and processing should be shown as incomplete.')
cue('“Recording gives us audio. ASR gives us words. Translation gives us usable English text. Understanding decisions and requirements happens in the later NLP stages.”')

page(3, 'Keep evidence and enough context', 'Before asking a model what a statement means, preserve its source and the nearby discussion that explains it.')
heading('What is an evidence record?')
p('Different connectors normalize their inputs into source events and evidence. An evidence record contains source content and available links to its meeting, speaker, time and project context. A generated claim can then cite evidence IDs rather than becoming an unsupported standalone sentence.')
table([
    ['<b>Layer</b>', '<b>Example</b>'],
    ['Original evidence', 'A timestamped meeting statement: “The browser must not access the database directly.”'],
    ['Derived interpretation', 'A constraint: database access must go through the backend.'],
    ['Provenance link', 'The derived constraint points back to the supporting statement.'],
], [.28, .72])
heading('Why preserve the original?')
p('A model can shorten a condition incorrectly or misunderstand a technical term. The user needs a way to inspect the original support. <b>Provenance</b> means this traceability. Generated summaries are interpretations; they must not replace source content or rewrite it to agree with the model.')
heading('Why not process every sentence independently?')
p('Consider two consecutive statements: “For ClearDesk, let us discuss the ticket API.” Then: “It needs a retry button.” The second statement depends on the first. Nearby conversation helps resolve what “it” refers to and which project is being discussed.')
heading('Chunking and context windows')
p('Long inputs exceed practical model limits. Synora processes bounded windows or batches, and its memory index uses overlapping text chunks. The current index takes up to <b>2,800 characters</b> with a <b>2,400-character stride</b>, giving up to 400 characters of overlap. These are characters, not model tokens.')
p('Overlap reduces the chance of losing a relationship at a chunk boundary. It does not guarantee perfect topic segmentation. Source offsets help connect an excerpt back to its original location.')
cue('“We keep both the original evidence and the derived interpretation. Context windows help connect related statements; evidence links let us check whether the interpretation is justified.”')

page(4, 'Route information to the right project', 'This is a context-classification problem: deciding what an incoming statement is about without mixing projects.')
heading('Why a single meeting can have several destinations')
p('A team may discuss ClearDesk, then switch to an uninitialized delivery project. Assigning the entire meeting to ClearDesk would pollute its memory. Routing needs to consider smaller pieces of evidence and their surrounding conversation.')
heading('The layered routing approach')
p('<b>First:</b> use trustworthy explicit context, such as a valid selected project or connector mapping. <b>Next:</b> compare project profiles containing names, business concepts, technical concepts and relevant entities. Where applicable, embedding similarity helps shortlist candidates; the language model assesses meaning and application checks decide whether the result is usable.')
p('The top match must be strong enough and sufficiently separated from competing projects. Otherwise the information remains in <b>Unknown Context</b>. Access permissions are enforced by code; semantic similarity cannot override them.')
heading('Embeddings, explained simply')
p('An embedding is a numerical representation of text. A pretrained semantic model can place related meanings close together, even when they use different words. Similar vector directions can indicate relevance. Standard cosine similarity compares the dot product of two vectors with the product of their lengths.')
table([
    ['<b>Question</b>', '<b>Explanation</b>'],
    ['Does Synora have embeddings?', 'It has a Gemini embedding integration when configured, plus a deterministic lexical-hash fallback.'],
    ['Are the two equivalent?', 'No. The fallback captures token overlap features, not the same semantic understanding as a pretrained model.'],
    ['Does high similarity mean agreement?', 'No. “Use PostgreSQL” and “Do not use PostgreSQL” share vocabulary but contradict each other.'],
], [.35, .65])
p('A routing confidence score is a decision signal, not a proven probability that the assignment is correct. The unknown bucket is a deliberate outcome, not evidence of successful recognition.')
cue('“We combine explicit context with semantic matching, but we do not force an assignment. An unresolved statement is safer than a requirement silently attached to the wrong project.”')

page(5, 'Extract the role of each statement', 'The model must identify what a sentence is doing: deciding, requesting, proposing, committing or asking.')
heading('Structured extraction instead of unrestricted chat')
p('The language model receives evidence-linked text and a category guide. Recent local tests used Groq-hosted openai/gpt-oss-20b; model/provider selection is configurable. It returns structured output, which schema validation and application checks examine before it is stored as candidate knowledge. <b>Schema validity checks format and required fields; it does not prove factual correctness.</b>')
table([
    ['<b>Category</b>', '<b>What it means</b>', '<b>ClearDesk example</b>'],
    ['Decision candidate', 'A direction treated as settled', 'Retain PostgreSQL for this release.'],
    ['Requirement candidate', 'A system capability or rule', 'Check membership before ticket updates.'],
    ['Constraint', 'A limit on the design', 'No direct browser-to-database access.'],
    ['Action item', 'A supported commitment', 'SPEAKER_02 implements API checks by Nov 2.'],
    ['Question', 'An unresolved choice', 'Polling or server-sent events?'],
    ['Proposal', 'An idea not yet agreed', 'Maybe use a spreadsheet instead.'],
    ['Assumption', 'An unconfirmed premise', 'We expect a small pilot user base.'],
], [.25, .34, .41])
heading('Extract entities without inventing them')
p('Project names, technology names, owners and dates are entity-like details extracted in context. A sentence mentioning SPEAKER_02 is not necessarily assigning a task to that speaker. Ownership and deadlines must be explicitly supported. Do not describe this as a separately trained named-entity recognition model.')
heading('Negation, proposals and later corrections matter')
p('“We considered spreadsheets,” “we rejected spreadsheets” and “we selected spreadsheets” refer to the same technology but have different meanings. Rejected ideas should stay visible as history, not appear as the chosen architecture. Likewise, “delete only after confirmation” must not become an unconditional delete instruction.')
cue('“The difficult part is not extracting the word PostgreSQL. It is deciding whether the team selected it, rejected it, proposed it, or is still discussing it.”')

page(6, 'Manage changes without rewriting history', 'Understand the distinction between an extracted candidate, an eligible memory update and a conflicting replacement.')
heading('A candidate is an interpretation, not automatic truth')
p('The model produces candidate knowledge with supporting evidence. The memory layer checks that it belongs to the correct project and considers its status, duplicates and replacement behavior. A candidate is not authoritative merely because the model generated it.')
heading('What can happen to a candidate?')
table([
    ['<b>Situation</b>', '<b>Expected handling</b>'],
    ['A supported, routine addition', 'An eligible update can be applied automatically and versioned.'],
    ['An unapproved idea or proposal', 'Keep it in the proposal lifecycle rather than treating it as approved memory.'],
    ['A repeated fact', 'Avoid blindly appending duplicates; preserve useful support.'],
    ['A conflicting replacement', 'Create or retain a conflict for reconciliation rather than silently overwriting the current decision.'],
    ['Wrong or uncertain project', 'Do not write it into another project’s memory.'],
], [.36, .64])
heading('Use a database-choice example')
p('Suppose current memory says “PostgreSQL is the approved store.” A later statement says “Maybe switch to MongoDB.” That is a suggestion, not an automatic replacement. By contrast, adding “the ticket page needs a retry button” is an ordinary requirement and does not inherently contradict the database choice.')
heading('Why version memory?')
p('Versioning lets us inspect what changed, when it changed and which evidence supported the update. Current knowledge and historical discussion have different roles: rejected and superseded items should not silently become the default active context.')
p('Conflict detection includes application rules and lifecycle/replacement checks. It is not a complete general-purpose logical reasoning engine. Some contradictions can still be missed, especially when the language is indirect.')
cue('“Memory is controlled project knowledge, not a transcript dump. We can accept routine supported additions while keeping proposals and conflicting replacements separate.”')

page(7, 'Retrieve what is relevant, not everything', 'Retrieval is how the system supplies useful saved context to later processing without resending the entire project history.')
heading('The problem with sending all history')
p('A project may accumulate hours of meetings and many uploads. Passing everything to a model increases cost, latency and noise. Repeated, outdated or rejected statements can distract the model from the current question.')
heading('How retrieval works here')
p('Synora builds persisted keyword and vector indexes. Retrieval uses project and tenant scope, keyword matching, small inspectable term expansions and vector relevance where available. It ranks useful records and can return an excerpt with offsets into the original source.')
story.append(Process(['Question or|processing task', 'Scoped search|and ranking', 'Relevant|excerpts', 'Model uses|this context']))
p('For “What are the authorization requirements?”, useful context includes the membership-check requirement and supporting evidence. An unrelated delivery discussion should not appear just because it is recent. Searching by relevance is different from returning the newest records.')
heading('What makes memory more efficient?')
p('<b>Deduplication:</b> avoid storing or processing the same meaning repeatedly where the lifecycle can detect it. <b>Fingerprints:</b> skip unchanged indexed content. <b>Cached embeddings:</b> reuse repeated computations. <b>Bounded excerpts:</b> supply useful text windows instead of entire documents. <b>Background jobs:</b> index work without forcing bursts of provider calls.')
heading('Is this RAG?')
p('This is retrieval-augmented processing: stored knowledge is retrieved and supplied as context to a model. It is reasonable to explain the RAG idea, but do not claim every feature is a complete conversational RAG system. Retrieval itself does not establish that a claim is true.')
heading('Memory is not model training')
p('Saving a new requirement changes application records and future retrieved context. It does <b>not</b> change the neural weights of the hosted language model. A relevance score is also not the same thing as factual confidence.')
cue('“The system becomes better informed by retrieving relevant project knowledge, not by retraining its language model every time someone uploads a document.”')

page(8, 'Turn understanding into useful output', 'Explain why the transcript, meeting notebook, project memory and canvas are related but not identical.')
table([
    ['<b>Output</b>', '<b>Purpose</b>', '<b>Scope</b>'],
    ['Transcript', 'Preserve what was said', 'Original discussion and available timestamps'],
    ['English meeting notes', 'Help a person understand the discussion quickly', 'The meeting, including unresolved and unknown-project topics'],
    ['Project memory', 'Maintain useful project knowledge over time', 'One project, with lifecycle/status handling'],
    ['Canvas', 'Explain relationships and provide visual notes', 'Meeting canvas or project canvas, according to the view'],
], [.25, .36, .39])
heading('Two branches that you should explain clearly')
p('<b>Meeting branch:</b> meeting evidence feeds session intelligence and the meeting notebook. It can describe the full discussion without waiting for every statement to enter project memory. <b>Project branch:</b> routed and checked knowledge contributes to the project’s maintained state and visual workspace.')
heading('How diagrams are produced')
p('The visual planner chooses meaningful content and a representation. The current local code supports free-form SVG visual notebooks and other supported diagram representations. The compiler produces Excalidraw elements and image assets, retaining source links. Project columns define boundaries; meeting canvases are not forced into project columns.')
story.append(Process(['Evidence and|scoped context', 'Visual plan|from the model', 'Compile and|persist assets', 'Excalidraw|notes / graph']))
heading('What the checks can and cannot prove')
p('Rendered text, including SVG text, participates in lexical support checks. Those checks can flag unusual unsupported wording, but word overlap is not semantic entailment. A clean diagram can still contain a wrong relationship. Label fitting, spacing and coverage also need visual review; current generated designs do not consistently match the editorial reference PDF.')
cue('“The transcript is the source record, notes are the reading layer, memory is the maintained knowledge layer, and the canvas is a visual explanation. A beautiful canvas is not proof of perfect NLP.”')

page(9, 'Walk through one discussion end to end', 'This is an illustrative teaching example, not a claim that a new live meeting was run for this guide.')
heading('The source discussion')
p('<b>A.</b> “ClearDesk uses a React ticket page, FastAPI and PostgreSQL.”<br/><b>B.</b> “Har ticket update se pehle workspace membership check hona chahiye.”<br/><b>C.</b> “We considered spreadsheets, but rejected them.”<br/><b>D.</b> “I, SPEAKER_02, will implement API checks by November 2, 2026.”<br/><b>E.</b> “Polling or server-sent events is still undecided.”')
heading('Explain the transformation in order')
table([
    ['<b>Step</b>', '<b>What happens to this example?</b>'],
    ['1. Recognize / translate', 'If the source is audio, recognize the words. Derive “membership must be checked before every ticket update” from statement B; preserve the original.'],
    ['2. Preserve evidence', 'Keep A–E as source-linked material. These labels are teaching labels, not real database evidence IDs.'],
    ['3. Resolve context', 'Explicit ClearDesk context and the surrounding discussion support the project assignment.'],
    ['4. Extract meaning', 'A supplies architecture context; B a requirement; C a rejected alternative; D an explicit action/owner/deadline; E an open question.'],
    ['5. Maintain knowledge', 'Check existing state and lifecycle before applying eligible updates. Do not turn E into a decision or C into a selected store.'],
    ['6. Present', 'Show source-linked notes and a React → FastAPI → PostgreSQL relationship. Keep membership checks as policy unless evidence defines a separate service.'],
], [.25, .75])
heading('What if the team switches projects?')
p('If the next statement introduces an uninitialized project, it must not automatically become a ClearDesk requirement. Use the Unknown Context path and review/assignment workflow. The meeting notebook can still describe that topic as part of the discussion.')
heading('What if a provider fails?')
p('A transcript might succeed while translation or semantic routing fails. Available fallback paths may help, but safe quarantine does not mean successful project recognition. Report the actual stage result instead of calling the entire pipeline successful.')
cue('“This example shows the whole contribution: interpret meaning, attach sources, preserve the difference between decisions and uncertainty, and update only the correct project.”')

page(10, 'Use this presentation flow and Q&A', 'Prepare a 10–12 minute explanation. Use the earlier pages for study, not as text to read aloud line by line.')
table([
    ['<b>Time</b>', '<b>What to explain</b>'],
    ['0:00–1:00', 'The scattered-knowledge problem and Synora’s purpose.'],
    ['1:00–2:30', 'Recording, ASR, translation and original evidence.'],
    ['2:30–4:00', 'Context windows, project routing, embeddings and Unknown Context.'],
    ['4:00–6:00', 'Structured extraction: use the ClearDesk example and explain negation.'],
    ['6:00–8:00', 'Candidates, conflicts, versioned memory and relevant retrieval.'],
    ['8:00–9:30', 'Meeting versus project outputs; notes and diagram generation.'],
    ['9:30–11:00', 'Evaluation, limitations and the contribution; leave time for questions.'],
], [.23, .77])
heading('Likely questions: short, accurate answers')
p('<b>Did you train a model?</b> No. We integrate pretrained models and implement the evidence, routing, validation, memory and rendering workflow.<br/><b>Why not keywords only?</b> Similar words can express opposite meanings; different words can describe the same concept.<br/><b>Is memory fine-tuning?</b> No. It is stored knowledge retrieved at runtime.<br/><b>Does it hallucinate?</b> It can. Evidence links and checks expose or reduce some errors, but do not guarantee factual correctness.<br/><b>Are all changes manually approved?</b> No. Routine eligible changes can be automatic; proposals, conflicts and uncertain routing need different handling.')
heading('How should NLP quality be evaluated?')
p('<b>ASR:</b> word error rate on representative aligned audio. <b>Translation:</b> preservation of meaning, conditions and numbers. <b>Routing:</b> correct project assignment and unknown detection. <b>Extraction:</b> correct categories, claims, owners and deadlines. <b>Memory:</b> duplicates, conflicts and isolation. <b>Output:</b> source fidelity, useful relationships and legibility.')
p('Do not quote a single overall accuracy percentage. The earlier 1.07% aligned WER was a narrow English-fixture result, not a multilingual or end-to-end NLP score. Provider credits/quotas, translation gaps, speaker separation and model mistakes remain real limitations.', 'small')
cue('“Synora connects language understanding to traceable, project-specific knowledge and useful visual notes. Its strength is the complete workflow; its outputs still need honest evaluation.”')


def chrome(c, doc):
    c.setStrokeColor(LINE)
    c.line(44, 35, A4[0] - 44, 35)
    c.setFont('Arial', 8)
    c.setFillColor(MUTED)
    c.drawString(44, 22, 'Synora | Explainable NLP guide | Local code reviewed 27 Oct 2026')
    c.drawRightString(A4[0] - 44, 22, f'{doc.page} / 10')


doc = SimpleDocTemplate(str(OUT), pagesize=A4, rightMargin=44, leftMargin=44, topMargin=40, bottomMargin=47, title='Synora - Explained NLP Presentation Guide', author='Synora project notes')
doc.build(story, onFirstPage=chrome, onLaterPages=chrome)
pdf = pymupdf.open(OUT)
assert len(pdf) == 10, f'Unexpected overflow: {len(pdf)} pages'
word_count = 0
for i, sheet in enumerate(pdf):
    word_count += len(sheet.get_text().split())
    sheet.get_pixmap(matrix=pymupdf.Matrix(1.2, 1.2)).save(PREVIEW / f'page-{i+1:02d}.png')
    for block in sheet.get_text('dict')['blocks']:
        for line in block.get('lines', []):
            for span in line.get('spans', []):
                x0, y0, x1, y1 = span['bbox']
                assert x0 >= 30 and x1 < A4[0] - 25, (i+1, span['text'])
                assert y0 >= 20 and y1 < A4[1] - 10, (i+1, span['text'])
print(str(OUT))
print(f'Verified {len(pdf)} pages, {word_count} words; all pages rendered for visual review.')
