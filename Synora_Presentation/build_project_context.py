"""Source-grounded project context document, not presentation coaching."""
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
OUT = ROOT / 'output/pdf/Synora_Project_Context_and_NLP_Architecture.pdf'
PREVIEW = ROOT / 'tmp/pdfs/project_context'
OUT.parent.mkdir(parents=True, exist_ok=True)
PREVIEW.mkdir(parents=True, exist_ok=True)
for name, file in [('Arial', 'arial.ttf'), ('ArialBold', 'arialbd.ttf')]:
    pdfmetrics.registerFont(TTFont(name, 'C:/Windows/Fonts/' + file))
pdfmetrics.registerFontFamily('Arial', normal='Arial', bold='ArialBold', italic='Arial', boldItalic='ArialBold')
INK, ACCENT = colors.HexColor('#172A34'), colors.HexColor('#2A5967')
PALE, LINE, MUTED = colors.HexColor('#EFF4F6'), colors.HexColor('#D5DEE3'), colors.HexColor('#53646F')
WIDTH = A4[0] - 88
styles = {
    'body': ParagraphStyle('body', fontName='Arial', fontSize=10.4, leading=14.8, textColor=INK, spaceAfter=8),
    'small': ParagraphStyle('small', fontName='Arial', fontSize=9.1, leading=12.6, textColor=MUTED, spaceAfter=7),
    'title': ParagraphStyle('title', fontName='ArialBold', fontSize=22, leading=27, textColor=INK, spaceAfter=10),
    'h': ParagraphStyle('h', fontName='ArialBold', fontSize=12, leading=16, textColor=ACCENT, spaceBefore=9, spaceAfter=6),
    'kicker': ParagraphStyle('kicker', fontName='ArialBold', fontSize=8.5, leading=12, textColor=ACCENT, spaceAfter=8),
    'cell': ParagraphStyle('cell', fontName='Arial', fontSize=9.3, leading=12.7, textColor=INK),
}
story = []


def escaped(value):
    return re.sub(r'&(?!amp;|lt;|gt;|quot;|apos;|#\d+;)', '&amp;', value)


def para(value, style='body'):
    story.append(Paragraph(escaped(value), styles[style]))


def section(value):
    para(value, 'h')


def page(number, title, subtitle):
    if number > 1:
        story.append(PageBreak())
    para(f'SYNORA / PROJECT CONTEXT / {number:02d}', 'kicker')
    para(title, 'title')
    para(subtitle, 'small')
    story.append(Spacer(1, 5))


def table(rows, widths):
    data = [[Paragraph(escaped(v), styles['cell']) for v in row] for row in rows]
    t = Table(data, colWidths=[WIDTH * w for w in widths], hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), PALE), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 7), ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
        ('LINEBELOW', (0, 0), (-1, -1), .45, LINE),
    ]))
    story.append(t)
    story.append(Spacer(1, 8))


class Flow(Flowable):
    def __init__(self, labels):
        Flowable.__init__(self)
        self.width, self.height, self.labels = WIDTH, 63, labels

    def draw(self):
        c = self.canv
        gap = 16
        w = (WIDTH - gap * (len(self.labels) - 1)) / len(self.labels)
        for i, label in enumerate(self.labels):
            x = i * (w + gap)
            c.setStrokeColor(ACCENT)
            c.setFillColor(PALE)
            c.roundRect(x, 12, w, 43, 4, fill=1, stroke=1)
            c.setFillColor(INK)
            c.setFont('ArialBold', 9)
            for j, line in enumerate(label.split('|')):
                c.drawCentredString(x + w / 2, 37 - j * 12, line)
            if i < len(self.labels) - 1:
                end, y = x + w + gap - 2, 33
                c.line(x + w + 2, y, end, y)
                c.line(end - 3, y + 3, end, y)
                c.line(end - 3, y - 3, end, y)


class Architecture(Flowable):
    def __init__(self):
        Flowable.__init__(self)
        self.width, self.height = WIDTH, 195

    def draw(self):
        c = self.canv
        def box(x, y, w, title, detail):
            c.setFillColor(PALE); c.setStrokeColor(ACCENT)
            c.roundRect(x, y, w, 42, 4, fill=1, stroke=1)
            c.setFillColor(INK); c.setFont('ArialBold', 9.5)
            c.drawCentredString(x + w/2, y + 25, title)
            c.setFillColor(MUTED); c.setFont('Arial', 8.1)
            c.drawCentredString(x + w/2, y + 11, detail)
        def down(x, y1, y2):
            c.setStrokeColor(ACCENT); c.line(x,y1,x,y2)
            c.line(x-3,y2+4,x,y2); c.line(x+3,y2+4,x,y2)
        w = (WIDTH - 24) / 2
        box(0,145,WIDTH,'Normalized source evidence','Meetings, messages, uploads and derived English text')
        mid, left, right = WIDTH/2, w/2, w+24+w/2
        c.setStrokeColor(ACCENT)
        c.line(mid,145,mid,131); c.line(left,131,right,131)
        down(left,131,119); down(right,131,119)
        box(0,77,w,'Meeting session intelligence','Full meeting discussion; source-linked notes')
        box(w+24,77,w,'Project context resolution','Resolved project or Unknown Context')
        down(left,77,55); down(right,77,55)
        box(0,13,w,'Meeting canvas','Visual notes independent of project approval')
        box(w+24,13,w,'Extraction and project memory','Candidates, lifecycle checks and state versions')
        c.setFont('Arial',8.3); c.setFillColor(MUTED)
        c.drawCentredString(left,0,'Transcript remains available as evidence')
        c.drawCentredString(right,0,'Project memory feeds its maintained canvas')


page(1, 'Synora', 'Project context and NLP architecture | Local implementation reviewed 27 October 2026')
section('Project overview')
para('Synora is a project knowledge workspace that converts conversations and uploaded material into traceable project context. Meeting transcripts, WhatsApp messages, documents, images and audio can contribute evidence. The system interprets that material, associates it with a project, extracts structured knowledge and presents the result through project memory, meeting notes and Excalidraw canvases.')
section('Problem addressed')
para('Project information is distributed across channels and arrives in different forms. A single discussion may mix two projects, include rejected ideas, change an earlier decision or assign work informally. A transcript preserves words but leaves the reader to reconstruct which statements are current, which are tentative, and which project they affect. A summary without sources can also obscure the original meaning.')
section('Core objectives')
para('The system is designed to preserve original evidence, derive useful English text from multilingual input, resolve project context conservatively, distinguish decisions from proposals and questions, maintain versioned project knowledge, and generate readable notes and diagrams. Uncertain routing is retained for review instead of being silently forced into a project.')
story.append(Flow(['Source|material', 'NLP and|context resolution', 'Versioned|project knowledge', 'Notes and|visual workspace']))
section('Implementation boundary')
para('Synora integrates pretrained speech, language and embedding models. Its application contribution is the orchestration around those models: source normalization, evidence links, project isolation, structured validation, memory lifecycle, retrieval and visual compilation. It does not train a new foundation model or update model weights when a project receives new context.')
table([
    ['<b>Layer</b>', '<b>Implementation context</b>'],
    ['Interface', 'Next.js / React frontend with project views and embedded Excalidraw.'],
    ['Application services', 'Python / FastAPI backend, SQLAlchemy persistence and background work.'],
    ['Storage and providers', 'Local SQLite; cloud Neon PostgreSQL configuration. Speech and LLM services are configured separately; deployment capabilities can differ from local execution.'],
], [.28, .72])

page(2, 'System architecture and data model', 'Source records, derived interpretations and maintained state have distinct responsibilities.')
para('The backend coordinates shared ingestion and memory services. Meeting processing also creates an independent session projection, allowing a meeting notebook to represent the discussion even while some project assignments or memory changes remain unresolved. The architecture therefore has two related output paths rather than one unconditional transcript-to-memory chain.')
story.append(Architecture())
table([
    ['<b>Record / object</b>', '<b>Role in the system</b>'],
    ['Source event', 'A normalized event from a connector or upload, retaining source identity and available metadata.'],
    ['Evidence', 'Source content and provenance used to support derived claims. Original content is not rewritten to match a generated summary.'],
    ['Candidate knowledge', 'An extracted interpretation with category, classification, content, confidence and supporting evidence IDs.'],
    ['Project state / versions', 'The maintained snapshot and its change history for a particular project.'],
    ['Conflict / proposed change', 'A disagreement or replacement requiring lifecycle handling before it becomes current state.'],
    ['Memory index', 'Searchable terms, text chunks, offsets and available vectors derived from scoped records.'],
    ['Visual revision', 'A persisted canvas snapshot with provenance and associated state/evidence context.'],
], [.30, .70])
section('Source of truth and isolation')
para('Evidence preserves source content; candidates store interpretations. State and visual revisions are derived. Application services enforce project and tenant scopes during routing, retrieval and updates; similarity never overrides authorization.')

page(3, 'Input processing and multilingual text', 'Speech and visual extraction provide text; NLP interprets its meaning and role in the project.')
section('Source normalization')
para('Text sources such as messages and pasted notes already contain language. Documents require text extraction, images require visual content extraction, and audio requires speech recognition. Connectors normalize these different forms into a shared event/evidence workflow, allowing the downstream knowledge process to be reused across sources. Supported adapters and local fixtures do not by themselves prove that every live external integration is connected.')
section('Meeting capture and speech recognition')
para('Vexa captures meeting audio. Configured speech-to-text paths use Sarvam and available hosted Whisper or local faster-whisper fallbacks. Transcription creates text segments and available timing information. This acoustic-to-text task is separate from determining whether a statement is a requirement or an agreed decision.')
para('Speaker diarization separates turns by speaker; it does not resolve real identities. Generic labels are used. The local Whisper fallback did not provide the previously tested three-speaker identification, so transcription success cannot be reported as diarization success.')
section('Translation as a derived view')
para('English, Hindi, Marathi and mixed speech can occur in the same discussion. Original source content is retained, while English text is derived for note generation and downstream interpretation. The translation service includes Sarvam translation and an independent configured LLM fallback. Language metadata, script checks and selected Roman Indic patterns inform translation decisions.')
table([
    ['<b>Source meaning</b>', '<b>English representation</b>'],
    ['“Har ticket update se pehle workspace membership check hona chahiye.”', 'Workspace membership must be checked before every ticket update.'],
    ['“Confirmation shivay ticket delete karu naka.”', 'Do not delete a ticket without confirmation.'],
], [.53, .47])
para('Translation must preserve entities, numbers, negation, conditions and uncertainty. Hindi and Marathi may share Devanagari script, and Romanized speech is difficult to identify reliably. Unavailable translation remains incomplete processing; it is not replaced with an invented English interpretation.')
section('Context windows and chunking')
para('Adjacent statements provide references that an isolated sentence lacks. Meeting segmentation and planning use bounded windows or batches. The memory index uses up to 2,800-character windows with a 2,400-character stride, giving up to 400 characters of overlap. These are character bounds, not model tokens. Offsets allow retrieved excerpts to be traced to their original position.')

page(4, 'NLP context resolution and routing', 'Project assignment combines trusted context, project profiles, semantic assessment and conservative acceptance rules.')
section('The context-resolution problem')
para('A meeting or group conversation can discuss several projects without repeating project names in every sentence. For example, “For ClearDesk, let us review ticket access” may be followed by “It needs a membership check.” The second statement relies on conversation continuity. A subsequent switch to an uninitialized project must not inherit the previous project assignment automatically.')
section('Resolution stages')
table([
    ['<b>Stage</b>', '<b>Current implementation approach</b>'],
    ['Explicit context', 'Trusted user-selected project or connector signals are evaluated first, with scope and authorization checks.'],
    ['Project representation', 'Project profiles contain names, descriptions, business/technical concepts and relevant entities, refreshed with project-state evolution.'],
    ['Candidate shortlisting', 'For more than five available projects, the inspected resolver uses embedding ranking to shortlist up to five before semantic assessment.'],
    ['Semantic assessment', 'A configured language model evaluates supplied project context, conversation continuity and applicable feedback/visual context. Deterministic checks and backstops also contribute.'],
    ['Acceptance / uncertainty', 'The result needs sufficient confidence and separation from competing candidates. Weak or ambiguous matches remain unresolved and enter the Unknown Context workflow.'],
], [.29, .71])
section('Embeddings and similarity')
para('An embedding is a numerical representation of text. Synora contains a Gemini embedding integration when configured and a deterministic lexical-hash fallback. The fallback encodes token features, including unigrams and bigrams, into a normalized vector; it is a lexical approximation rather than equivalent pretrained semantic understanding.')
para('Cosine similarity compares vector direction: <b>dot(a, b) / (length(a) × length(b))</b>. It is useful for relevance ranking but does not establish agreement. “Use PostgreSQL” and “Do not use PostgreSQL” can be highly similar in vocabulary while expressing opposite requirements. Routing confidence is also not a calibrated probability of correctness.')
section('Unknown Context')
para('Unresolved evidence is retained with its source and routing explanation. The interface supports reviewing it, selecting an existing project, keeping it unknown, or creating a project explicitly. Conservative quarantine protects project isolation; it does not constitute successful semantic recognition.')

page(5, 'Structured knowledge extraction', 'The NLP output represents the communicative role of a statement, not only the entities mentioned in it.')
section('Model-assisted extraction')
para('Evidence-linked text and a category guide are submitted to the configured language model. Recent local tests used Groq-hosted openai/gpt-oss-20b; provider/model selection is configurable. The output is parsed into structured candidate records rather than accepted as unrestricted prose.')
table([
    ['<b>Canonical category</b>', '<b>Interpretation</b>', '<b>Example</b>'],
    ['decision_candidate', 'A direction treated as settled', 'Retain PostgreSQL this release.'],
    ['requirement_candidate', 'A system capability or rule', 'Check membership before updates.'],
    ['constraint', 'A design or behavior restriction', 'No direct browser-to-database access.'],
    ['action_item', 'An explicit commitment/task', 'SPEAKER_02 implements API checks by Nov 2.'],
    ['question', 'An unresolved matter', 'Polling or server-sent events?'],
    ['assumption', 'An unconfirmed premise', 'The pilot will have a small user base.'],
    ['proposal', 'An idea not yet agreed', 'Maybe use a spreadsheet instead.'],
], [.29, .33, .38])
section('Candidate representation')
para('The extraction schema contains <b>category, classification, title, content, confidence and evidence_ids</b>. Classification distinguishes meanings such as Decision, Proposal, Rejected, Superseded, Question and ActionItem. Confidence is bounded between zero and one, and at least one evidence reference is required. Persistence adds identifiers, project association, status and run metadata. Short category aliases are normalized to downstream canonical names.')
section('Entities, commitments and linguistic conditions')
para('Project names, technologies, owners and due dates are extracted in context. A speaker mention is not automatically task ownership. “We considered spreadsheets,” “we rejected spreadsheets” and “we selected spreadsheets” must remain different interpretations. Later corrections, negation and conditions such as “only after confirmation” affect how a claim is classified and summarized.')
section('Validation boundary')
para('Pydantic/schema validation checks structure, allowed values and required fields. Additional application checks reject unsupported evidence references or non-English derived notes. Valid JSON does not establish semantic correctness: the interpretation can still be wrong even when its record format is valid. Source-linked candidate knowledge remains distinct from approved or automatically eligible state updates.')

page(6, 'Memory lifecycle and relevant retrieval', 'Project memory is a maintained application state, supported by evidence and retrieved at runtime.')
section('State maintenance')
para('The shared memory service handles project-scoped knowledge from different sources. Routine eligible evidence-backed additions can update state automatically. Unapproved ideas and proposals remain in the proposal lifecycle. Rejected, superseded or conflicting candidates are not simply promoted into current memory. Action items may remain in the detailed knowledge ledger instead of being forced into a state field intended for another category.')
table([
    ['<b>Incoming knowledge</b>', '<b>Lifecycle effect</b>'],
    ['New supported requirement', 'May be applied as an eligible addition, with evidence and state versioning.'],
    ['Repeated statement', 'Fingerprint/duplicate handling avoids blindly appending the same item.'],
    ['Unapproved alternative', 'Remains a proposal rather than replacing the current decision.'],
    ['Conflicting replacement', 'Requires conflict/replacement handling and reconciliation.'],
], [.37, .63])
para('For example, a project that currently selects PostgreSQL should not switch stores because a new message says “maybe MongoDB.” A new retry-button requirement does not inherently contradict that database choice. Conflict detection uses application rules and lifecycle/replacement checks; it is not complete logical contradiction detection over arbitrary language.')
section('Search and context construction')
para('The retrieval layer returns bounded, project- and tenant-scoped context. It combines keyword matching, small inspectable term expansions and available indexed vector relevance. Relevant excerpts retain offsets into original text. Current knowledge, pending candidates and history are handled according to the operation and status filters; they should not be treated as one undifferentiated transcript.')
story.append(Flow(['Processing task|or query', 'Scoped search|and ranking', 'Relevant|source excerpts', 'Context for|the model']))
section('Efficiency and persistence')
para('Content fingerprints skip unchanged indexing work; cached embeddings reduce repeated calls. Keyword terms are persisted, while vector work can be queued as durable background jobs. Bounded result counts and excerpts reduce model input size. Stored indexes are derived from source/claim records and are not independent truth. The implementation includes an optional Mem0 search adapter, not a mandatory Mem0 dependency or proof of active hosted Mem0 use.')
para('This is retrieval-augmented processing. Saving knowledge changes records and future retrieved context; it does not retrain or fine-tune the hosted language model.')

page(7, 'Notes, canvases and frontend workflow', 'Visual presentation is a derived layer over scoped context, not a replacement for the underlying records.')
section('Meeting and project projections')
para('The meeting notebook summarizes the full meeting discussion, including unknown-project topics and unresolved choices. Project memory instead aggregates knowledge associated with a specific project over time. These views can differ legitimately: a statement may appear in meeting notes while remaining excluded from current project memory because routing or approval is unresolved.')
section('Visual planning and Excalidraw compilation')
para('The visual planner selects useful text, relationships and representation. Current local changes allow the agent’s own section composition and source-linked SVG visual notebooks, alongside other supported diagram representations. The compiler creates Excalidraw elements and persisted assets. A generated image is movable/resizable as an image object; its internal SVG shapes are not automatically independent native Excalidraw nodes.')
para('Native text elements are server-wrapped with autoResize disabled and height derived from wrapped lines. SVG artwork is checked for permitted content and resources before embedding. Project Atlas retains a column boundary per project and preserves user-authored elements. Meeting canvases are not constrained to project columns. Ordinary canvas reads are cached; explicit refresh behavior is separate from polling.')
section('Frontend capabilities')
table([
    ['<b>View</b>', '<b>Functional context</b>'],
    ['Home / State', 'Project overview, maintained state, versions, requirements, decisions and open questions.'],
    ['Project Context', 'One upload panel for supported documents, images, audio and text; source queue/progress, extracted context, memory and conflict review.'],
    ['Meetings', 'Capture readiness/status, meeting URL and start/stop actions, session list, transcript, English notes, meeting canvas and source inspection.'],
    ['Atlas', 'Maintained project canvases, preview/save/zoom/fullscreen, native drawing tools and unresolved Context Inbox actions.'],
    ['Sources / Settings', 'Connector status/sync controls, workspace/session identity and applicable member/account controls.'],
], [.28, .72])
section('Verification and visual quality')
para('Rendered text, including SVG text, is checked against source vocabulary. This lexical warning mechanism is not semantic entailment verification. A diagram can still imply a wrong relationship or omit an important condition. Label fitting, source coverage and visual hierarchy require review; current generated layouts do not consistently match the editorial PDF reference.')

page(8, 'Reference scenario: multi-project discussion', 'Illustrative input and intended transformations; this scenario is not presented as a newly executed live test.')
section('Input context')
para('ClearDesk is an initialized support-ticket project. A meeting discusses its architecture, access checks and delivery tasks, then introduces a second, uninitialized project called Nimbus Cold Chain. This scenario exercises both known-project processing and unknown-context handling.')
table([
    ['<b>Statement</b>', '<b>Expected interpretation</b>'],
    ['“ClearDesk’s React ticket page calls FastAPI over HTTPS; FastAPI reads and writes PostgreSQL.”', 'Architecture context and supported component relationships.'],
    ['“Har ticket update se pehle workspace membership check hona chahiye.”', 'Derived English requirement: membership is checked before every ticket update.'],
    ['“We considered spreadsheets, but rejected them. PostgreSQL stays.”', 'Rejected alternative plus retained direction; not spreadsheet adoption.'],
    ['“I, SPEAKER_02, will implement API checks by November 2, 2026.”', 'Action with an explicitly supported owner and due date.'],
    ['“Polling or server-sent events is still undecided.”', 'An open question, with neither approach silently marked approved.'],
    ['“Nimbus Cold Chain needs offline sensor buffering.”', 'New-project discussion; unresolved project assignment remains in Unknown Context.'],
], [.57, .43])
section('Resulting representations')
para('The original transcript and source evidence preserve the discussion. The English view supplies usable text for routing and extraction. ClearDesk candidates are checked against its existing knowledge before eligible updates become a new state version. Nimbus information is not mixed into ClearDesk merely because both were discussed in the same meeting.')
story.append(Flow(['React|ticket page', 'FastAPI|ticket API', 'PostgreSQL|ticket store']))
para('The project diagram can show the supported ClearDesk component flow with membership checks as policy annotations. The meeting notebook can additionally describe the Nimbus discussion as unresolved context. A source-linked action remains distinct from a requirement, and rejected storage history remains distinct from selected architecture.')
section('Failure behavior')
para('If speech recognition succeeds but translation or semantic routing fails, downstream knowledge can remain incomplete. Safe Unknown Context filing preserves evidence but does not establish successful recognition or memory advancement. Output status must identify which stage actually completed.')

page(9, 'Implementation status and evaluation', 'Observed functionality, known limits and the code areas that implement the described architecture.')
section('Available implementation evidence')
para('The fixed-source ClearDesk fixture exercises eleven source cases through shared normalization and knowledge processing. Saved local outputs include an eight-turn meeting, project and meeting canvases, real provider-based media extraction, and browser screenshots. A later focused regression run passed 53 tests across planner, compiler, note verification, memory sync and related behavior; TypeScript validation also passed. These are scoped engineering checks, not a validated overall NLP accuracy score.')
para('An earlier real Vexa capture demonstrated audio capture and fallback transcription, but provider quotas prevented successful semantic routing and known-project memory advancement in that test. Local Whisper did not establish three-speaker diarization. These partial results must remain separate from a claim that the whole pipeline passed.')
section('Evaluation dimensions')
table([
    ['<b>Stage</b>', '<b>Appropriate evaluation</b>'],
    ['Speech / translation', 'Aligned word error rate; preservation of entities, dates, conditions, uncertainty and negation across languages.'],
    ['Routing / extraction', 'Correct project assignment, unknown detection, claim/category precision and recall, owner/deadline correctness, supporting evidence coverage.'],
    ['Memory / output', 'Duplicate and conflict behavior, project isolation, change history, source fidelity, useful relationships and visual legibility.'],
], [.30, .70])
section('Current limitations')
para('Model outputs can be structurally valid but semantically wrong. Translation heuristics can miss mixed speech; speaker separation depends on the STT path. External credits and quotas can interrupt processing. Lexical fallback is weaker than pretrained semantic embeddings, and rule-based conflict checks have incomplete coverage. Local code and provider behavior are not proof of matching deployed behavior. The previously reported 1.07% aligned English-fixture WER is not an overall meeting, multilingual or end-to-end score.')
section('Implementation map')
para('Backend service paths are relative to <b>backend/app/services/</b>. The principal modules are pipeline_coordinator.py (orchestration), translation_service.py, context_resolution_service.py and context_intelligence.py (routing), meeting_intelligence.py (extraction), project_memory_service.py and memory_lifecycle.py (state lifecycle), memory_index_service.py (search index), meeting_session_intelligence.py (meeting projection), and visual_plan_service.py / excalidraw_compiler.py (visual output).', 'small')
section('Development priorities')
para('The next quality improvements are representative multilingual evaluation, stronger unknown-project and contradiction tests, bounded repair of unsupported model output, more reliable speaker handling, provider-aware backoff, and visual collision/coverage checks. These are improvement priorities rather than completed capabilities.')


def chrome(c, doc):
    c.setStrokeColor(LINE)
    c.line(44, 35, A4[0]-44, 35)
    c.setFont('Arial', 8)
    c.setFillColor(MUTED)
    c.drawString(44, 22, 'Synora | Project context and NLP architecture | 27 October 2026')
    c.drawRightString(A4[0]-44, 22, f'{doc.page} / 9')


doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=44, rightMargin=44, topMargin=40, bottomMargin=47, title='Synora - Project Context and NLP Architecture', author='Synora project documentation')
doc.build(story, onFirstPage=chrome, onLaterPages=chrome)
pdf = pymupdf.open(OUT)
assert len(pdf) == 9, f'Unexpected overflow: {len(pdf)} pages'
word_count = 0
full = ''
for i, sheet in enumerate(pdf):
    content = sheet.get_text()
    full += content
    word_count += len(content.split())
    sheet.get_pixmap(matrix=pymupdf.Matrix(1.2, 1.2)).save(PREVIEW/f'page-{i+1:02d}.png')
    for block in sheet.get_text('dict')['blocks']:
        for line in block.get('lines', []):
            for span in line.get('spans', []):
                x0,y0,x1,y1 = span['bbox']
                assert x0 >= 30 and x1 < A4[0]-25 and y0 >= 20 and y1 < A4[1]-10, (i+1,span['text'])
for forbidden in ['What to say', 'presentation flow', 'Likely questions', 'Your opening sentence']:
    assert forbidden not in full
print(str(OUT))
print(f'Verified {len(pdf)} pages; {word_count} words; rendered all pages.')
