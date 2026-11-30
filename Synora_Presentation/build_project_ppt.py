"""Create an editable eight-slide project deck with installed PowerPoint.

Native Office fallback: Artifact Tool/runtime loader is unavailable here.
No python-pptx or extra dependencies are used.
"""
from pathlib import Path
import json
import shutil
import zipfile
import xml.etree.ElementTree as ET
import win32com.client

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / 'tmp/pptx/project_deck'
OUT = ROOT / 'output/pptx/Synora_Project_Context_NLP_8_Slides.pptx'
BUILD.mkdir(parents=True, exist_ok=True)
OUT.parent.mkdir(parents=True, exist_ok=True)
DRAFT = BUILD / 'draft.pptx'
FONT = 'Arial'
INK, MUTED, BLUE, PALE, LINE, WHITE, DARK = ('172A34', '52636F', '285A68', 'EDF3F5', 'D4DEE3', 'FFFFFF', '132933')
W, H = 960, 540


def rgb(value):
    return sum(int(value[i:i+2], 16) << (8 * (i//2)) for i in (0, 2, 4))


app = win32com.client.DispatchEx('PowerPoint.Application')
prior_count = app.Presentations.Count
pres = app.Presentations.Add(WithWindow=False)
pres.PageSetup.SlideWidth = W
pres.PageSetup.SlideHeight = H
created = []


def rect(slide, x, y, w, h, fill=PALE, stroke=None, radius=False):
    shape = slide.Shapes.AddShape(5 if radius else 1, x, y, w, h)
    shape.Fill.ForeColor.RGB = rgb(fill)
    shape.Line.Visible = -1 if stroke else 0
    if stroke:
        shape.Line.ForeColor.RGB = rgb(stroke)
        shape.Line.Weight = 1
    return shape


def text(slide, value, x, y, w, h, size=17, color=INK, bold=False, fill=None, align=1):
    shape = slide.Shapes.AddTextbox(1, x, y, w, h)
    shape.Name = 'Text_' + str(slide.Shapes.Count)
    if fill:
        shape.Fill.Visible = -1
        shape.Fill.ForeColor.RGB = rgb(fill)
    shape.Line.Visible = 0
    tf = shape.TextFrame
    tf.MarginLeft = tf.MarginRight = 0
    tf.MarginTop = tf.MarginBottom = 0
    tf.WordWrap = -1
    tf.AutoSize = 0
    tr = tf.TextRange
    tr.Text = value
    tr.Font.Name = FONT
    tr.Font.Size = size
    tr.Font.Bold = -1 if bold else 0
    tr.Font.Color.RGB = rgb(color)
    tr.ParagraphFormat.Alignment = align
    tr.ParagraphFormat.SpaceAfter = 0
    shape.Width = w
    shape.Height = h
    return shape


def line(slide, x1, y1, x2, y2, color=BLUE, arrow=False):
    shape = slide.Shapes.AddLine(x1, y1, x2, y2)
    shape.Line.ForeColor.RGB = rgb(color)
    shape.Line.Weight = 1.6
    if arrow:
        shape.Line.EndArrowheadStyle = 3
    return shape


def node(slide, title, detail, x, y, w=180, h=73, dark=False):
    rect(slide, x, y, w, h, '213E49' if dark else PALE, '577781' if dark else LINE)
    text(slide, title, x+12, y+12, w-24, 27, 17, WHITE if dark else INK, True)
    if detail:
        text(slide, detail, x+12, y+41, w-24, h-45, 12.5, 'C4D5DC' if dark else MUTED)


def base(title, subtitle=None, dark=False):
    slide = pres.Slides.Add(pres.Slides.Count+1, 12)
    slide.FollowMasterBackground = 0
    slide.Background.Fill.ForeColor.RGB = rgb(DARK if dark else WHITE)
    text(slide, 'Synora', 42, 22, 180, 23, 12.5, 'BCD1DA' if dark else BLUE, True)
    text(slide, f'{pres.Slides.Count:02d} / 08', 840, 22, 78, 22, 11, 'BCD1DA' if dark else MUTED, align=3)
    text(slide, title, 42, 66, 876, 77, 31, WHITE if dark else INK, True)
    if subtitle:
        text(slide, subtitle, 42, 143, 876, 43, 16, 'C4D5DC' if dark else MUTED)
    line(slide,42,510,918,510,'35505B' if dark else LINE)
    created.append(slide)
    return slide


def notes(slide, body, modules):
    source = ('Source: Synora_Project_Context_and_NLP_Architecture.pdf, local project context document, '
              '27 October 2026. Implementation references under E:/webstack/trikaal/Synora/backend/app/services/: ' + modules)
    for shape in slide.NotesPage.Shapes:
        try:
            if shape.PlaceholderFormat.Type == 2:
                shape.TextFrame.TextRange.Text = body + '\n\n' + source
                return
        except Exception:
            pass
    raise RuntimeError('Notes placeholder unavailable')


try:
    # 1. Product purpose with a source-to-output visual.
    s = base('Synora', 'Project knowledge from conversations and source material', True)
    text(s, 'Project information arrives in meetings, messages and uploads.', 42, 218, 385, 82, 23, WHITE, True)
    text(s, 'Synora connects each useful claim to its source and project, then maintains notes, knowledge and visual context.', 42, 326, 390, 118, 18, 'C4D5DC')
    node(s,'Sources','Audio, messages, documents',505,216,365,67,True)
    node(s,'Evidence and NLP','Translation, context and extraction',505,310,365,67,True)
    node(s,'Project knowledge','Memory, English notes and diagrams',505,404,365,67,True)
    line(s,687,283,687,310,'89ADB9',True)
    line(s,687,377,687,404,'89ADB9',True)
    notes(s,'Synora addresses scattered and evolving project information. A transcript alone does not identify project scope, decision status or contradictions. The system integrates pretrained models. Its application contribution is evidence handling, context resolution, structured validation, memory lifecycle, retrieval and visual compilation. No original foundation-model training is claimed. The local frontend uses Next.js and React, with a FastAPI backend and SQLAlchemy persistence.', 'pipeline_coordinator.py; ingestion_service.py; project_memory_service.py')

    # 2. Two scoped output branches.
    s = base('System architecture','Meeting notes and project memory use the same source evidence with different scopes')
    node(s,'Source events and evidence','Normalized content with provenance',245,203,470,66)
    line(s,480,269,480,287)
    line(s,251,287,709,287)
    line(s,251,287,251,306,arrow=True)
    line(s,709,287,709,306,arrow=True)
    node(s,'Meeting session intelligence','Full discussion, including unresolved topics',55,306,392,71)
    node(s,'Project context resolution','Resolved assignment or Unknown Context',513,306,392,71)
    line(s,251,377,251,405,arrow=True)
    line(s,709,377,709,405,arrow=True)
    node(s,'Meeting notes and canvas','Independent of project-memory approval',55,405,392,71)
    node(s,'Extraction and project memory','Lifecycle checks, versions and project canvas',513,405,392,71)
    notes(s,'Connectors normalize inputs into source events and evidence. Candidate knowledge stores derived interpretations and evidence references. Project state stores the maintained snapshot, while state and visual revisions record change history. Meeting session intelligence is a projection over the discussion and may include unknown-project topics. Routing, retrieval and updates enforce project and tenant scope. The diagram describes responsibilities rather than one mandatory call order for every ingestion path.', 'pipeline_coordinator.py; meeting_session_intelligence.py; context_resolution_service.py; visual_revision_service.py')

    # 3. Input and translation.
    s = base('Multilingual input processing','Original sources remain available while downstream notes use English')
    steps=[('01','Meeting capture','Vexa records the audio.'),('02','Speech recognition','Sarvam or configured Whisper paths create text.'),('03','English text view','Translation preserves names, dates and conditions.')]
    for i,(num,title,detail) in enumerate(steps):
        y=210+i*87
        text(s,num,42,y,40,29,18,BLUE,True)
        text(s,title,92,y,350,30,19,INK,True)
        text(s,detail,92,y+31,350,47,15,MUTED)
    rect(s,500,213,418,209,PALE)
    text(s,'Example source',520,231,378,22,13,BLUE,True)
    text(s,'“Har ticket update se pehle membership check hona chahiye.”',520,266,378,66,20,INK)
    text(s,'English meaning',520,343,378,22,13,BLUE,True)
    text(s,'Check membership before every ticket update.',520,372,378,44,17,INK,True)
    text(s,'Speaker labels remain generic. Diarization depends on the transcription path.',500,444,418,47,14,MUTED)
    notes(s,'ASR converts speech into word sequences and available timestamped segments. Vexa capture, transcription, speaker diarization and language understanding are separate functions. Translation uses Sarvam plus an independent configured language-model fallback. Language metadata, script checks and some Roman Indic patterns help identify translation needs, but Hindi/Marathi can share a script and Romanized speech is difficult. Translation must preserve negation, numbers and conditions. Unavailable translation remains visibly incomplete. Local Whisper fallback did not pass the tested three-speaker identification.', 'vexa_sarvam_service.py; whisper_transcription_service.py; translation_service.py')

    # 4. Project routing.
    s = base('NLP project context resolution','The resolver uses explicit context first, then evaluates project meaning and continuity')
    stages=[('Trusted context','Selected project or connector mapping'),('Project profiles','Business and technical concepts'),('Semantic assessment','Embeddings and configured LLM'),('Routing decision','Confidence and candidate separation')]
    for i,(title,detail) in enumerate(stages):
        node(s,title,detail,42+i*223,211,207,104)
        if i<3:line(s,249+i*223,263,265+i*223,263,arrow=True)
    text(s,'Resolved context',42,350,400,28,20,BLUE,True)
    text(s,'Route the statement to the matching project and retain its supporting evidence.',42,391,400,70,18,INK)
    text(s,'Unknown Context',515,350,403,28,20,BLUE,True)
    text(s,'Keep weak or ambiguous matches available for explicit review and assignment.',515,391,403,70,18,INK)
    text(s,'The lexical-hash embedding fallback captures word overlap. It has weaker semantic coverage.',42,476,876,25,13,MUTED)
    notes(s,'The current resolver checks deterministic signals and trusted selected context, then uses project profiles and conversation continuity for semantic assessment. For more than five projects, the inspected code shortlists up to five using embeddings. Gemini embeddings are configurable, with a deterministic lexical-hash fallback. Standard cosine similarity measures vector direction, but does not establish agreement or calibrated probability. “Use PostgreSQL” and “Do not use PostgreSQL” can share vocabulary while contradicting each other. Unknown Context preserves uncertainty. Authorization never depends on similarity alone.', 'context_intelligence.py; context_resolution_service.py; project_semantic_profile_service.py; embedding_service.py')

    # 5. Native editable extraction table.
    s = base('Structured knowledge extraction','The model returns evidence-linked candidates with a category and classification')
    text(s,'A statement’s role changes its meaning',42,212,308,60,23,INK,True)
    text(s,'“We considered spreadsheets.”\n\n“We rejected spreadsheets.”\n\n“We selected spreadsheets.”',42,294,308,164,18,INK)
    data=[('Category','Example'),('Decision','Retain PostgreSQL.'),('Requirement','Check membership before updates.'),('Constraint','No direct browser database access.'),('Action item','SPEAKER_02 implements API checks.'),('Question','Polling or server-sent events?'),('Proposal','Maybe replace the database.'),('Assumption','The pilot has few users.')]
    tbl=s.Shapes.AddTable(8,2,385,208,533,266).Table
    tbl.Columns.Item(1).Width=141
    tbl.Columns.Item(2).Width=392
    for r,row in enumerate(data,1):
        for col,value in enumerate(row,1):
            cell=tbl.Cell(r,col)
            cell.Shape.Fill.ForeColor.RGB=rgb(PALE if r==1 else WHITE)
            tf=cell.Shape.TextFrame
            tf.MarginLeft=tf.MarginRight=9
            tf.MarginTop=tf.MarginBottom=5
            tr=tf.TextRange
            tr.Text=value
            tr.Font.Name=FONT
            tr.Font.Size=14
            tr.Font.Bold=-1 if r==1 else 0
            tr.Font.Color.RGB=rgb(INK)
    text(s,'Schema validation checks structure. Evidence and lifecycle checks govern later use.',42,479,876,22,13,MUTED)
    notes(s,'The extraction DTO contains category, classification, title, content, confidence and evidence_ids. At least one evidence reference is required. Canonical downstream forms include decision_candidate and requirement_candidate. Classification can distinguish rejected or superseded items from current direction. Owners, project names, technologies and due dates are entity-like details extracted in context. A speaker mention alone does not establish task ownership. Schema-valid JSON can still contain a semantically wrong claim. Recent local tests used Groq-hosted openai/gpt-oss-20b, with configurable provider/model selection.', 'meeting_intelligence.py; llm.py; ../schemas/intelligence.py')

    # 6. Memory lifecycle and retrieval.
    s = base('Project memory and retrieval','Versioned state separates current knowledge from proposals and conflicting changes')
    for x,title,detail in [(42,'Candidate knowledge','Claim with evidence references'),(347,'Lifecycle checks','Scope, duplicates and replacements'),(652,'State version','Eligible update with history')]:
        node(s,title,detail,x,210,266,78)
    line(s,308,249,347,249,arrow=True)
    line(s,613,249,652,249,arrow=True)
    text(s,'Update handling',42,327,395,29,21,BLUE,True)
    text(s,'Routine supported additions can apply automatically.\n\nProposals and conflicting replacements follow separate review paths.',42,374,395,111,18,INK)
    line(s,480,329,480,479,LINE)
    text(s,'Relevant context',523,327,395,29,21,BLUE,True)
    text(s,'Scoped keyword and vector search return useful excerpts.\n\nCaching, fingerprints and background indexing reduce repeated work.',523,374,395,111,18,INK)
    notes(s,'ProjectMemoryService checks exact project ownership, candidate lifecycle/status and replacement conflicts. Some detailed items remain in the knowledge ledger rather than mapping to snapshot fields. Routine eligible additions can update state automatically. Unapproved proposals and conflicting replacements remain separate. ProjectState versions and supporting evidence provide an audit trail. Retrieval uses keyword terms, selected term expansions and available vector relevance with scoped queries. Character chunks can overlap, and offsets identify source excerpts. Memory updates change application records and retrieved context, not model weights. The optional Mem0 adapter is not evidence of mandatory hosted Mem0 use.', 'project_memory_service.py; memory_lifecycle.py; conflict_service.py; memory_index_service.py; memory_retrieval.py')

    # 7. Worked project example with native architecture shapes.
    s = base('ClearDesk project context','Illustrative output combines architecture, policy, tasks and unresolved choices')
    for x,title,detail in [(60,'React ticket page','Ticket list and user actions'),(365,'FastAPI ticket API','Backend policy and ticket access'),(670,'PostgreSQL','Selected ticket store')]:
        node(s,title,detail,x,213,230,80)
    line(s,290,253,365,253,arrow=True)
    line(s,595,253,670,253,arrow=True)
    text(s,'HTTPS',306,225,55,21,12,MUTED)
    text(s,'Read / write',602,225,72,21,11,MUTED)
    text(s,'Policy: membership check before updates; confirmation before deletion.',60,315,840,40,17,BLUE,True)
    line(s,42,371,918,371,LINE)
    cols=[(42,'Decision','Retain PostgreSQL.\nReject spreadsheet storage.'),(347,'Action','SPEAKER_02: API checks\nDue November 2, 2026'),(652,'Open question','Polling or server-sent events\nNeither option approved')]
    for x,title,body in cols:
        text(s,title,x,394,266,27,17,BLUE,True)
        text(s,body,x,435,266,56,16,INK)
    notes(s,'This is a teaching scenario, not a claim of a newly run live experiment. The architecture comes from the ClearDesk fixture discussion. A source-linked record should preserve the membership policy, explicit confirmation condition, PostgreSQL selection, spreadsheet rejection, assignment and uncertainty about updates. Meeting notes cover the discussion. Project memory contains only eligible scoped updates. The visual planner can choose a free composition, including SVG notebooks. The compiler creates native elements and persisted assets. Generated SVGs are image objects whose internal shapes are not automatically native editable nodes. Project columns remain workspace boundaries.', 'meeting_session_intelligence.py; visual_plan_service.py; agent_visual_service.py; excalidraw_compiler.py')

    # 8. Honest status, evaluation and next work.
    s = base('Implementation status and evaluation','Current evidence supports specific capabilities, with remaining NLP and rendering limits',True)
    text(s,'Local engineering evidence',42,216,400,31,22,WHITE,True)
    text(s,'53 focused regression tests passed.\n\nTypeScript checks passed.\n\nBrowser checks verified the image loaded on first navigation and reload.',42,271,400,151,18,'C4D5DC')
    text(s,'Remaining quality risks',515,216,403,31,22,WHITE,True)
    text(s,'Translation gaps and provider quotas\n\nSpeaker separation and semantic errors\n\nCanvas label fitting and source coverage',515,271,403,151,18,'C4D5DC')
    text(s,'Evaluation: routing and extraction precision/recall, translation fidelity, memory isolation and canvas legibility.',42,441,876,46,17,WHITE)
    notes(s,'These results refer to saved local checks, not a fresh test during deck creation or a comprehensive NLP benchmark. The fixed-source fixture has eleven cases and a saved eight-turn meeting. Earlier real Vexa capture and fallback transcription succeeded, but quota failures blocked semantic known-project routing and memory advancement in that test. Safe quarantine was not a successful end-to-end recognition result, and local Whisper did not pass diarization. No overall accuracy percentage is claimed. The earlier 1.07 percent aligned English-fixture WER is narrowly scoped and not a multilingual or end-to-end score. Priorities include multilingual benchmarks, contradiction/unknown routing evaluation, provider-aware backoff and canvas layout checks. Local changes do not establish identical Render behavior.', 'note_verification_service.py; whisper_transcription_service.py; saved artifacts/agent_notebook_comparison/COMPARISON.md and browser_results.json')

    assert pres.Slides.Count == 8
    pres.SaveAs(str(DRAFT),24)
    geometry=[]
    for i,slide in enumerate(created,1):
        slide.Export(str(BUILD/f'slide-{i:02d}.png'),'PNG',1600,900)
        for shape in slide.Shapes:
            if shape.Left < -1 or shape.Top < -1 or shape.Left+shape.Width > W+1 or shape.Top+shape.Height > H+1:
                raise RuntimeError(f'Off-slide geometry: slide {i}, shape {shape.Name}')
            if shape.HasTextFrame and shape.TextFrame.HasText:
                bound=shape.TextFrame2.TextRange.BoundHeight
                available=shape.Height-shape.TextFrame.MarginTop-shape.TextFrame.MarginBottom
                geometry.append({'slide':i,'shape':shape.Name,'height':round(float(bound),2),'available':round(float(available),2)})
                if bound > available+3:
                    raise RuntimeError(f'Text overflow: slide {i}, {shape.TextFrame.TextRange.Text[:60]!r}: {bound}>{available}')
    pres.Close()
    pres=None
    # Verify Office can reopen the actual PPTX package before final delivery.
    check=app.Presentations.Open(str(DRAFT),ReadOnly=True,Untitled=False,WithWindow=False)
    assert check.Slides.Count == 8
    check.Close()
    with zipfile.ZipFile(DRAFT) as z:
        names=z.namelist()
        slide_files=[n for n in names if n.startswith('ppt/slides/slide') and n.endswith('.xml') and '/_rels/' not in n]
        assert len(slide_files)==8
        for name in names:
            if name.endswith('.xml'):
                ET.fromstring(z.read(name))
        assert len([n for n in names if n.startswith('ppt/notesSlides/notesSlide') and n.endswith('.xml')])==8
    if OUT.exists():
        raise RuntimeError('Final output already exists; use a new filename')
    shutil.copy2(DRAFT,OUT)
    (BUILD/'validation.json').write_text(json.dumps({'slide_count':8,'native_powerpoint_reopen':True,'editable_shapes':True,'font_policy':{'basis':'design','families':[FONT]},'renderer':'Microsoft PowerPoint','text_geometry':geometry,'output':str(OUT)},indent=2),encoding='utf-8')
    print(str(OUT))
    print('8 slides, editable content, notes, native rendering and reopening verified.')
finally:
    if pres is not None:
        try: pres.Close()
        except Exception: pass
    if prior_count==0:
        try: app.Quit()
        except Exception: pass
