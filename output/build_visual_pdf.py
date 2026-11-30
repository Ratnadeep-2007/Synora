#!/usr/bin/env python3
"""Visual presentation PDF for Synora NLP section. Diagrams first, minimal text."""
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.colors import HexColor, white, Color
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
import textwrap, os

W, H = landscape(A4)  # 842 x 595
OUT = os.path.join(os.path.dirname(__file__), "pdf", "Synora_NLP_Presentation_Visual.pdf")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

# Palette
NAVY = HexColor("#0F2340"); NAVY2 = HexColor("#162E52"); TEAL = HexColor("#0FB5A8")
TEAL_D = HexColor("#0A8F84"); AMBER = HexColor("#F5A623"); CORAL = HexColor("#FF6B6B")
PURPLE = HexColor("#7C6CE6"); BLUE = HexColor("#3A9AD9"); GREEN = HexColor("#3DBE6C")
GREY = HexColor("#6B7A90"); LGREY = HexColor("#E8EDF3"); BG = HexColor("#F4F7FB")
DARKTXT = HexColor("#1A2A44")

c = canvas.Canvas(OUT, pagesize=landscape(A4))

def bg(col=BG):
    c.setFillColor(col); c.rect(0,0,W,H,stroke=0,fill=1)

def rr(x,y,w,h,r,col, stroke=None):
    c.setFillColor(col)
    if stroke: c.setStrokeColor(stroke); c.setLineWidth(1)
    c.roundRect(x,y,w,h,r,stroke=1 if stroke else 0,fill=1)

def txt(x,y,s,size=11,col=DARKTXT,font="Helvetica-Bold",align="left"):
    c.setFillColor(col); c.setFont(font,size)
    if align=="center": c.drawCentredString(x,y,s)
    elif align=="right": c.drawRightString(x,y,s)
    else: c.drawString(x,y,s)

def wrap(x,y,s,size=8,col=GREY,font="Helvetica",width=42,leading=11,align="left"):
    c.setFillColor(col); c.setFont(font,size)
    for i,line in enumerate(textwrap.wrap(s,width)):
        yy=y-i*leading
        if align=="center": c.drawCentredString(x,yy,line)
        else: c.drawString(x,yy,line)
    return y - len(textwrap.wrap(s,width))*leading

def arrow(x1,y1,x2,y2,col=TEAL,lw=2.2):
    c.setStrokeColor(col); c.setLineWidth(lw); c.line(x1,y1,x2,y2)
    # head
    import math
    ang=math.atan2(y2-y1,x2-x1); s=8
    c.setFillColor(col); p=c.beginPath()
    p.moveTo(x2,y2); p.lineTo(x2-s*math.cos(ang-0.45), y2-s*math.sin(ang-0.45)); p.lineTo(x2-s*math.cos(ang+0.45), y2-s*math.sin(ang+0.45)); p.close()
    c.drawPath(p,stroke=0,fill=1)

def circle_num(x,y,n,col=TEAL,r=13):
    c.setFillColor(col); c.circle(x,y,r,stroke=0,fill=1)
    txt(x,y-4,str(n),11,white,"Helvetica-Bold","center")

def header(kicker,title,sub=""):
    bg()
    c.setFillColor(NAVY); c.rect(0,H-78,W,78,stroke=0,fill=1)
    txt(36,H-38,kicker,8,TEAL,"Helvetica-Bold")
    txt(36,H-62,title,22,white,"Helvetica-Bold")
    if sub: txt(W-36,H-52,sub,8,HexColor("#C7D2E4"),"Helvetica","right")
    txt(W-36,22,"SYNORA  •  NLP PRESENTATION",7,GREY,"Helvetica-Bold","right")

def footer_note(s):
    txt(36,22,s,7,GREY,"Helvetica")

def chip(x,y,w,label,col,txtcol=white,size=7.5):
    rr(x,y,w,20,10,col); txt(x+w/2,y+7,label,size,txtcol,"Helvetica-Bold","center")

def box_icon(x,y,w,h,title,body,col,icon=""):
    rr(x,y,w,h,12,white,LGREY)
    c.setFillColor(col); c.roundRect(x,y+h-34,w,34,6,stroke=0,fill=1)
    c.rect(x,y+h-40,w,8,stroke=0,fill=1)
    txt(x+w/2,y+h-22,(icon+"  "+title).strip(),9,white,"Helvetica-Bold","center")
    c.setFillColor(DARKTXT); c.setFont("Helvetica",7.5)
    yy=y+h-52
    for line in body:
        c.drawCentredString(x+w/2,yy,line); yy-=11

# ============ PAGE 1 COVER ============
bg(NAVY)
c.setFillColor(HexColor("#132B4D")); c.circle(700,470,260,stroke=0,fill=1)
c.setFillColor(HexColor("#1A365E")); c.circle(740,440,170,stroke=0,fill=1)
for (x,y,col) in [(640,390,TEAL),(700,430,AMBER),(665,320,PURPLE),(730,350,BLUE)]:
    c.setFillColor(col); c.circle(x,y,7,stroke=0,fill=1)
c.setStrokeColor(HexColor("#2A4A73")); c.setLineWidth(1)
c.line(640,390,700,430); c.line(700,430,730,350); c.line(640,390,665,320); c.line(665,320,730,350)
txt(48,470,"SYNORA",52,white,"Helvetica-Bold")
txt(48,438,"Autonomous Project Intelligence",16,TEAL,"Helvetica")
txt(48,408,"From messy conversations  ->  trusted project memory  ->  living visual workspace",10,HexColor("#C7D2E4"),"Helvetica")
steps=[("CAPTURE","Meet / WhatsApp"),("TRANSCRIBE","Sarvam / Whisper"),("TRANSLATE","Hindi -> English"),("ROUTE","Which project?"),("EXTRACT","Decisions / Tasks"),("REMEMBER","Versioned memory"),("DRAW","Excalidraw Atlas")]
x=48
for i,(a,b) in enumerate(steps):
    col=[TEAL,BLUE,PURPLE,AMBER,CORAL,GREEN,TEAL_D][i]
    rr(x,300,96,62,10,col)
    txt(x+48,338,a,8,white,"Helvetica-Bold","center"); txt(x+48,322,b,6.5,white,"Helvetica","center")
    if i<6: arrow(x+98,331,x+112,331,white,1.5)
    x+=106
txt(48,250,"NLP = the middle layer that makes it trustworthy",13,white,"Helvetica-Bold")
bullets=["Not a chatbot: evidence-backed extraction, not free chat","Every AI claim must cite a real Evidence ID  •  otherwise it is dropped","Deterministic code guards every place the LLM must not be trusted"]
y=225
for b in bullets:
    c.setFillColor(TEAL); c.circle(56,y+3,4,stroke=0,fill=1); txt(68,y,b,9,HexColor("#DCE6F2"),"Helvetica"); y-=22
chip(48,120,150,"PRESENT: NLP IN SEQUENCE",TEAL); chip(208,120,150,"DEMO AT THE END",AMBER,DARKTXT); chip(368,120,150,"NUMBERS ON PAGE 11",PURPLE)
txt(48,60,"Say:  \"Decisions happen in meetings and chats. Nobody updates docs. Synora listens, understands, files, and draws it - with proof.\"",8,HexColor("#8FA3BF"),"Helvetica-Oblique")
c.showPage()

# ============ PAGE 2 PROBLEM -> SOLUTION ============
header("01  •  WHY SYNORA EXISTS","The problem is scattered knowledge","Start here - 30 seconds")
# left scattered
txt(200,475,"BEFORE: SCATTERED",10,CORAL,"Helvetica-Bold","center")
rr(50,300,300,160,14,white,LGREY)
for (x,y,t,col) in [(80,410,"Meet: 'we decided...'",BLUE),(170,380,"WhatsApp: 'add QR...'",GREEN),(90,340,"PDF / file upload",PURPLE),(200,320,"Who owns it? When?",CORAL)]:
    chip(x,y,130,t,col,size=7)
txt(200,275,"Result: nobody knows what was decided, by whom, or why.",8,CORAL,"Helvetica-Bold","center")
arrow(365,380,475,380,CORAL,3)
circle_num(420,380,"?",CORAL,16)
# right organised
txt(640,475,"AFTER: SYNORA",10,TEAL_D,"Helvetica-Bold","center")
rr(490,300,300,160,14,NAVY)
for (x,y,t) in [(515,420,"DECISION  - cited"),(515,392,"REQUIREMENT - cited"),(515,364,"ACTION ITEM - owner + due"),(515,336,"All on one living canvas")]:
    c.setFillColor(TEAL); c.circle(x,y+3,4,stroke=0,fill=1); txt(x+12,y,t,8,white,"Helvetica-Bold")
txt(640,275,"Result: every item is filed, versioned, and traceable to the exact sentence.",8,TEAL_D,"Helvetica-Bold","center")
rr(50,205,740,48,10,white,LGREY); txt(420,235,"ONE LINE TO MEMORISE",7,GREY,"Helvetica-Bold","center")
txt(420,218,"Capture  ->  Transcribe  ->  Translate  ->  Route  ->  Extract  ->  Check  ->  Remember  ->  Draw",11,NAVY,"Helvetica-Bold","center")
footer_note("Analogy: Synora is a project librarian who attends every meeting and chat, takes cited notes, and files them in the right folder.")
c.showPage()

# ============ PAGE 3 SYSTEM AT A GLANCE ============
header("02  •  SYSTEM AT A GLANCE","3 inputs only  •  1 shared brain  •  1 canvas out","Excalidraw is OUTPUT only")
labels=[("GOOGLE MEET","Native transcript\nor Vexa bot recording",BLUE,"[ MIC ]"),("WHATSAPP","Baileys bridge\n+ chat export",GREEN,"[ CHAT ]"),("MANUAL","Text / PDF / DOCX\nImage (vision)",PURPLE,"[ FILE ]")]
x=50
for t,b,col,ic in labels:
    box_icon(x,390,150,95,t,b.split("\n"),col,ic); x+=165
arrow(275,385,275,350,NAVY,2.5); arrow(440,385,275,350,NAVY,1.2)
rr(130,285,290,55,12,AMBER); txt(275,322,"EVIDENCE  (immutable ground truth)",9,DARKTXT,"Helvetica-Bold","center"); txt(275,305,"speaker  •  timestamp  •  raw text  •  source ID  -  never edited by AI",7,DARKTXT,"Helvetica","center")
arrow(275,285,275,250,NAVY,2.5)
rr(80,150,390,90,14,NAVY); txt(275,222,"SHARED INTELLIGENCE  (same for every source)",9,TEAL,"Helvetica-Bold","center")
txt(275,200,"Context Routing  +  Knowledge Extraction  (run in parallel)",8,white,"Helvetica","center"); txt(275,182,"Conflict check  ->  Project Memory (versioned, per-project)",8,white,"Helvetica","center"); txt(275,164,"Unknown Context quarantine when unsure - never force-guess",7,AMBER,"Helvetica-Bold","center")
# right side atlas
rr(520,150,270,190,14,white,LGREY); txt(655,318,"PROJECT ATLAS (Excalidraw)",9,NAVY,"Helvetica-Bold","center")
for i,(proj,col) in enumerate([("Project A",TEAL),("Project B",BLUE),("UNKNOWN",AMBER)]):
    xx=540+i*82; rr(xx,200,72,95,8,col); txt(xx+36,278,proj,6,white,"Helvetica-Bold","center")
    rr(xx+8,240,56,28,4,white); rr(xx+8,212,56,20,4,white)
txt(655,180,"One column per project  •  knowledge cards linked to evidence",7,GREY,"Helvetica","center")
arrow(470,195,515,195,TEAL,2.5)
rr(50,70,740,52,10,white,LGREY); txt(420,102,"KEY SENTENCE",7,GREY,"Helvetica-Bold","center"); txt(420,84,"\"WhatsApp and Meet do NOT have separate brains. One pipeline, one memory engine, project is a strict boundary.\"",9,NAVY,"Helvetica-Bold","center")
c.showPage()

# ============ PAGE 4 NLP PIPELINE RIVER ============
header("03  •  THE NLP PIPELINE","Follow the data - this is your main section","Say each step in order")
steps=[("0","NORMALISE","Evidence row created",GREY),("1","SPEECH TO TEXT","Sarvam > Whisper",BLUE),("2","TRANSLATE","Script detect -> English",PURPLE),("3","SEGMENT","12 entries / 45 sec gap",TEAL),("4","FILTER","Casual chat deleted",CORAL),("5","ROUTE","Which project?",AMBER),("6","EXTRACT","Decisions Requirements",GREEN),("7","REMEMBER+DRAW","Memory > Canvas",NAVY)]
x=38
for n,t,b,col in steps:
    circle_num(x+42,430,n,col,15)
    rr(x,300,84,105,10,col); wrap(x+42,382,t,6.5,white,"Helvetica-Bold",13,9,"center"); wrap(x+42,345,b,6.5,white,"Helvetica",13,9,"center")
    if x<700: arrow(x+86,352,x+98,352,NAVY,1.8)
    x+=96
rr(38,220,764,52,10,white,LGREY); txt(420,252,"PARALLEL TRICK (say it - examiners love it)",8,CORAL,"Helvetica-Bold","center"); txt(420,232,"Step 5 ROUTE and Step 6 EXTRACT run at the SAME TIME on one snapshot. Extraction does not wait for routing.",9,NAVY,"Helvetica-Bold","center")
# two parallel boxes
rr(90,110,300,85,12,AMBER); txt(240,172,"ROUTE = classification",10,DARKTXT,"Helvetica-Bold","center"); txt(240,150,"\"Which project is this about?\"",8,DARKTXT,"Helvetica","center"); txt(240,132,"confidence + margin -> resolved / unknown",7,DARKTXT,"Helvetica","center")
rr(450,110,300,85,12,GREEN); txt(600,172,"EXTRACT = information extraction",10,white,"Helvetica-Bold","center"); txt(600,150,"\"What was decided / required / to-do?\"",8,white,"Helvetica","center"); txt(600,132,"every item must cite Evidence ID",7,white,"Helvetica","center")
txt(420,150,"||",16,NAVY,"Helvetica-Bold","center")
footer_note("If asked 'what happens before the LLM?' - Steps 0-4. 'After the LLM?' - grounding check, conflict check, memory, canvas (Pages 8-10).")
c.showPage()

# ============ PAGE 5 STT + TRANSLATION ============
header("04  •  NLP STEP 1-2","Speech -> text -> English","Hindi-first by design")
# STT chain
txt(36,480,"SPEECH-TO-TEXT  (only for Vexa bot recordings)",9,NAVY,"Helvetica-Bold")
chain=[("VEXA BOT","records Meet",NAVY),("SARVAM SAARAS v4","PRIMARY\ncodemix + diarization",BLUE),("GROQ WHISPER","FALLBACK 1\nwhisper-large-v3-turbo",PURPLE),("LOCAL WHISPER","FALLBACK 2\nfaster-whisper, offline",TEAL_D)]
x=36
for t,b,col in chain:
    rr(x,385,175,62,10,col); txt(x+87,425,t,7.5,white,"Helvetica-Bold","center"); wrap(x+87,408,b,6.5,white,"Helvetica",24,9,"center")
    if x<560: arrow(x+177,416,x+192,416,NAVY,1.8)
    x+=192
rr(36,330,764,38,8,white,LGREY); txt(420,355,"WHY SARVAM FIRST?",7,GREY,"Helvetica-Bold","center"); txt(420,338,"Indian meetings mix Hindi + English in one sentence (codemix). Sarvam gives WHO spoke (SPEAKER_00...) + timestamps. Whisper does not diarize.",8,NAVY,"Helvetica","center")
# translation
txt(36,300,"LANGUAGE DETECTION + TRANSLATION",9,NAVY,"Helvetica-Bold")
rr(36,180,240,95,12,white,LGREY); txt(156,252,"DETECT BY SCRIPT",8,PURPLE,"Helvetica-Bold","center")
wrap(156,232,"Devanagari -> Hindi  •  Bengali / Tamil / Telugu... ranges  •  Roman Hindi: 'preview mein dikhaayega' caught phonetically",7,DARKTXT,"Helvetica",32,10,"center")
arrow(280,227,310,227,PURPLE,2)
rr(315,180,240,95,12,PURPLE); txt(435,252,"TRANSLATE",9,white,"Helvetica-Bold","center"); wrap(435,232,"Sarvam Translate first (numbered chunks ~1900 chars) -> Groq LLM fallback with neighbour context",7,white,"Helvetica",32,10,"center")
arrow(560,227,590,227,PURPLE,2)
rr(595,180,205,95,12,TEAL_D); txt(697,252,"ENGLISH + ORIGINAL",8,white,"Helvetica-Bold","center"); wrap(697,232,"Original NEVER overwritten. Stored as text_en alongside. Failed = no note, not fake English.",7,white,"Helvetica",28,10,"center")
rr(36,110,764,48,10,HexColor("#FFF3D6"),AMBER); txt(420,140,"EXAM TRAP",7,CORAL,"Helvetica-Bold","center"); txt(420,122,"\"A proposed budget must never become an approved budget in translation. Negation and uncertainty are preserved.\"",9,DARKTXT,"Helvetica-Bold","center")
c.showPage()

# ============ PAGE 6 SEGMENT + FILTER ============
header("05  •  NLP STEP 3-4","Cut it up, throw away the noise","Before any AI routing")
# timeline
txt(36,480,"SEGMENTATION: a 60-min meeting can discuss 3 projects",9,NAVY,"Helvetica-Bold")
rr(36,390,764,58,10,white,LGREY)
cols=[TEAL,TEAL,BLUE,BLUE,BLUE,PURPLE,PURPLE]
for i,col in enumerate(cols):
    rr(55+i*100,405,88,28,6,col); txt(99+i*100,418,f"seg {i+1}",7,white,"Helvetica-Bold","center")
txt(420,392+6,"Window = max 12 entries  OR  45-sec silence  OR  switch phrase:  'next project'  /  'agla project'  /  'moving on'",7,GREY,"Helvetica","center")
rr(36,330,764,38,8,HexColor("#E6F7F4"),TEAL); txt(420,342,"Windows are ONLY for routing. Intelligence later runs on the FULL evidence per project - long-range context is kept.",8,TEAL_D,"Helvetica-Bold","center")
# funnel
txt(36,300,"CASUAL-CHATTER GATE: deleted BEFORE storage (no DB row, no Unknown item)",9,NAVY,"Helvetica-Bold")
rr(90,180,280,90,12,CORAL); txt(230,245,"DROP",12,white,"Helvetica-Bold","center"); wrap(230,225,"'ok thanks'  •  greetings  •  lunch / coffee  •  'send the meet link'  •  running late",7,white,"Helvetica",34,10,"center")
rr(470,180,280,90,12,TEAL_D); txt(610,245,"KEEP  (even if unsure)",10,white,"Helvetica-Bold","center"); wrap(610,225,"Any technical anchor: api, database, deploy, bug, feature, decision... -> route or Unknown Context",7,white,"Helvetica",34,10,"center")
txt(420,225,"vs",12,NAVY,"Helvetica-Bold","center")
footer_note("Rule: deterministic regex/word-lists first + LLM is_casual flag second. Uncertain project talk is NEVER dropped.")
txt(420,130,"45-min continuity window for chat: 'yes, add that too' still routes correctly in the same group / channel",8,GREY,"Helvetica","center")
rr(150,70,540,38,8,white,LGREY); txt(420,92,"SAY:  \"We optimise for a clean workspace - banter must not contaminate project memory.\"",8,NAVY,"Helvetica-Bold","center")
c.showPage()

# ============ PAGE 7 ROUTING CORE ============
header("06  •  NLP STEP 5  -  CORE #1","Routing: which project is this about?","Cheapest + most certain first")
layers=[("1  DETERMINISTIC","proj_ ID in text  •  #tag / [tag]  •  trusted group->project binding","confidence = 1.0   •   NO model call   •   short-circuit",NAVY),("2  EMBEDDING PRE-FILTER",">5 projects? cosine-rank profiles, keep TOP 5 only","Gemini Embedding 2  •  scalability trick - don't LLM everything",BLUE),("3  SEMANTIC LLM RANKING","Model reads project corpus (vision, reqs, arch, last evidence, canvas labels)","returns ranked candidates + confidence + written reasons",PURPLE),("4  LEXICAL BACKSTOP","Model weak / empty? token-overlap: 0.35 + 0.10 x overlap (cap 0.88)","deterministic  •  honest word overlap, not TF-IDF",TEAL_D)]
y=395
for t,b,s,col in layers:
    rr(36,y,560,62,10,col); txt(52,y+40,t,9,white,"Helvetica-Bold"); txt(52,y+24,b,7,white,"Helvetica"); txt(52,y+9,s,6.5,HexColor("#DCE6F2"),"Helvetica-Oblique")
    if y>180: arrow(316,y-2,316,y-14,NAVY,1.6)
    y-=78
# decision gauge right
rr(620,180,182,277,12,white,LGREY); txt(711,435,"DECISION RULE",9,NAVY,"Helvetica-Bold","center")
txt(711,405,"TOP >= 0.72",16,TEAL_D,"Helvetica-Bold","center"); txt(711,388,"and",7,GREY,"Helvetica","center"); txt(711,365,"MARGIN >= 0.08",13,NAVY,"Helvetica-Bold","center"); txt(711,348,"(top - runner-up)",7,GREY,"Helvetica","center")
rr(635,285,152,42,8,GREEN); txt(711,312,"RESOLVED",10,white,"Helvetica-Bold","center"); txt(711,297,"auto-file to project",6.5,white,"Helvetica","center")
rr(635,235,152,42,8,AMBER); txt(711,262,"AMBIGUOUS / UNKNOWN",7.5,DARKTXT,"Helvetica-Bold","center"); txt(711,247,"-> Unknown Context (human)",6.5,DARKTXT,"Helvetica","center")
txt(711,210,"Retry semantic pass x1",7,CORAL,"Helvetica-Bold","center"); txt(711,195,"before giving up",7,GREY,"Helvetica","center")
rr(36,95,764,58,10,HexColor("#FFF3D6"),AMBER); txt(420,132,"EXAMPLE (say it)",7,CORAL,"Helvetica-Bold","center"); txt(420,114,"\"Add table QR ordering with POS sync\"  -  no project named  ->  routes to Restaurant project via concepts (QR, KOT, POS)",9,DARKTXT,"Helvetica-Bold","center")
footer_note("Hard rule: semantic similarity suggests, authorisation decides. Model can never invent a project ID or enter an unauthorised project.")
c.showPage()

# ============ PAGE 8 PROFILE + EXTRACTION ============
header("07  •  NLP STEP 6  -  CORE #2","Extraction: what was decided / required / to-do?","Every claim must cite evidence")
# left profile card
rr(36,270,240,180,12,white,LGREY); txt(156,428,"PROJECT PROFILE",8,BLUE,"Helvetica-Bold","center"); txt(156,410,"what text is matched against",7,GREY,"Helvetica","center")
for i,t in enumerate(["Domain + aliases","Business concepts (30)","Technical concepts (25)","Entities + architecture","Requirements / decisions","Canvas labels + last evidence"]):
    c.setFillColor(BLUE); c.circle(56,385-i*18+3,3,stroke=0,fill=1); txt(66,385-i*18,t,7.5,DARKTXT,"Helvetica")
txt(156,282,"-> 1 composite text -> 1 embedding vector",6.5,PURPLE,"Helvetica-Bold","center")
arrow(280,360,330,360,NAVY,2)
rr(335,270,200,180,12,NAVY); txt(435,428,"MESSAGE IN",8,TEAL,"Helvetica-Bold","center"); wrap(435,405,"'We decided to add table QR ordering. Rahul will build POS sync by Friday.'",8,white,"Helvetica",26,11,"center"); txt(435,340,"speaker  •  time  •  Evidence ID",7,AMBER,"Helvetica-Bold","center"); txt(435,300,"LLM structured JSON (Pydantic)",7,white,"Helvetica","center"); txt(435,282,"temperature 0.1-0.2 (extraction, not poetry)",6.5,HexColor("#C7D2E4"),"Helvetica","center")
arrow(540,360,590,360,NAVY,2)
# output classes
rr(595,270,207,180,12,white,LGREY); txt(698,428,"CANDIDATES OUT",8,GREEN,"Helvetica-Bold","center")
for i,(t,col) in enumerate([("DECISION",GREEN),("REQUIREMENT",BLUE),("ACTION ITEM + due",TEAL_D),("PROPOSAL (not decision!)",AMBER),("QUESTION / ASSUMPTION",PURPLE)]):
    chip(610,398-i*26,177,t,col,size=6.5)
# bottom shields
shields=[("EVIDENCE GROUNDING","No citation or fake ID\n= item DROPPED",CORAL),("PROPOSAL vs DECISION","'we should' = proposal\n'we decided' = decision",AMBER),("MESSY JSON FIXED","{requirements:[...]} or\n{items:[...]} both accepted",PURPLE),("RULE FALLBACK","LLM fails -> regex rules\nlabelled 'deterministic'",TEAL_D)]
x=36
for t,b,col in shields:
    rr(x,150,182,90,10,col); txt(x+91,218,t,7,white,"Helvetica-Bold","center"); wrap(x+91,198,b,7,white,"Helvetica",24,10,"center"); x+=194
rr(36,80,764,48,10,white,LGREY); txt(420,108,"IF NO PROVIDER CONFIGURED:",7,CORAL,"Helvetica-Bold","center"); txt(420,90,"ai_unavailable  •  zero candidates  •  recorded in audit (AgentRun)  •  NEVER faked as AI output",9,NAVY,"Helvetica-Bold","center")
c.showPage()

# ============ PAGE 9 LLM + EMBEDDINGS ============
header("08  •  UNDER THE HOOD","Models are replaceable. Guards are not.","No fine-tuning - prompt + schema + validation")
txt(36,480,"LLM FAILOVER CHAIN  (one interface: generate_structured(prompt, schema))",9,NAVY,"Helvetica-Bold")
chain=[("META","Muse Spark",PURPLE),("GROQ","gpt-oss-120b",CORAL),("GEMINI","3.8 Flash",BLUE),("NVIDIA NIM","DeepSeek",TEAL_D),("RULES","Deterministic",GREY)]
x=36
for t,b,col in chain:
    rr(x,400,140,58,10,col); txt(x+70,435,t,8,white,"Helvetica-Bold","center"); txt(x+70,418,b,7,white,"Helvetica","center")
    if x<600: arrow(x+142,429,x+158,429,NAVY,1.8)
    x+=156
txt(420,382,"Groq 429? rotate API keys (quota is per-org) -> next tier -> rules.  System degrades, never dies.",7.5,GREY,"Helvetica","center")
# embeddings visual
txt(36,345,"EMBEDDINGS: meaning as numbers (cosine similarity)",9,NAVY,"Helvetica-Bold")
rr(36,210,360,110,12,white,LGREY); txt(216,298,"GEMINI EMBEDDING 2",8,BLUE,"Helvetica-Bold","center")
wrap(216,278,"Text (max 3000 chars) -> vector  •  LRU cache 256  •  cosine clamped [0,1]  •  rank_candidates top-K",7,DARKTXT,"Helvetica",44,10,"center")
# vector bars
for i,h in enumerate([38,22,30,12,26,18]):
    c.setFillColor(BLUE); c.rect(90+i*28,225,16,h,stroke=0,fill=1)
txt(300,240,"\"QR ordering\"\n~ \"restaurant menu\"\n= HIGH score",7,TEAL_D,"Helvetica-Bold","center")
rr(430,210,370,110,12,HexColor("#E6F7F4"),TEAL); txt(615,298,"OFFLINE FALLBACK: LEXICAL HASH VECTOR",8,TEAL_D,"Helvetica-Bold","center")
wrap(615,278,"384-dim  •  unigrams + bigrams (x1.5)  •  stop-words removed  •  unit-normalised  •  same text = same vector, tests run offline",7,DARKTXT,"Helvetica",46,10,"center")
rr(36,120,764,62,10,NAVY); txt(420,162,"HONEST LINE FOR EXAMINER",7,TEAL,"Helvetica-Bold","center"); txt(420,138,"\"We did NOT train or fine-tune any model. Intelligence = prompting + strict JSON schemas + deterministic validation around provider models.\"",9,white,"Helvetica-Bold","center")
c.showPage()

# ============ PAGE 10 MEMORY + CANVAS ============
header("09  •  AFTER THE LLM","Check -> remember -> draw","Where trust is enforced")
steps=[("CANDIDATE","extracted item\n(not memory yet)",PURPLE),("CONFLICT?","contradicts state?\nheld, not overwritten",CORAL),("MEMORY","ProjectState\n+ version history",TEAL_D),("VISUAL PLAN","LLM proposes\nnodes/edges/groups",BLUE),("COMPILER","deterministic\nlayout + colours",NAVY),("ATLAS","immutable revision\nrev_1, rev_2...",GREEN)]
x=36
for t,b,col in steps:
    rr(x,360,118,78,10,col); txt(x+59,415,t,7,white,"Helvetica-Bold","center"); wrap(x+59,395,b,6.5,white,"Helvetica",16,9,"center")
    if x<650: arrow(x+120,399,x+132,399,NAVY,1.6)
    x+=128
rr(36,260,764,70,10,white,LGREY); txt(420,310,"TRACEABILITY CHAIN - recite it",7,GREY,"Helvetica-Bold","center"); txt(420,288,"Canvas card  ->  Project State  ->  Candidate  ->  Evidence ID  ->  Original sentence (speaker + timestamp)",10,NAVY,"Helvetica-Bold","center"); txt(420,272,"Any card can be traced back to the exact sentence someone said. Project delete / meeting delete never deletes Evidence rows.",7,GREY,"Helvetica","center")
# meeting projection
rr(36,150,370,85,12,AMBER); txt(221,212,"MEETING PROJECTION",8,DARKTXT,"Helvetica-Bold","center"); wrap(221,192,"Topics  •  Decisions / Requirements  •  Action items + owner & due hints  •  per-project memory delta",7,DARKTXT,"Helvetica",46,10,"center"); txt(221,162,"Same candidates - NOT a second memory store",7,CORAL,"Helvetica-Bold","center")
rr(430,150,370,85,12,white,LGREY); txt(615,212,"RETRIEVAL (finding it again)",8,NAVY,"Helvetica-Bold","center"); wrap(615,192,"Lexical: stemming + synonyms (auth=login, deadline=due) scored by coverage, best excerpt + offsets",7,DARKTXT,"Helvetica",46,10,"center"); txt(615,162,"Embeddings route. Lexical retrieves precisely.",7,TEAL_D,"Helvetica-Bold","center")
footer_note("Canvas rule: LLM never emits raw Excalidraw JSON. It proposes a VisualPlan; deterministic compiler guarantees a valid drawing.")
c.showPage()

# ============ PAGE 11 DEMO + NUMBERS ============
header("10  •  DEMO + CHEAT SHEET","Show, don't tell (3 min)  •  numbers on one page","Keep this page open")
demo=[("1","SEND (no project named)","\"We decided to add table QR ordering with POS sync\"","routes semantically -> Decision -> memory -> canvas updates",TEAL),("2","SEND BANTER","\"ok thanks, lunch tomorrow?\"","VANISHES - casual gate, nothing stored. Prove it: refresh.",CORAL),("3","SEND ALIEN TOPIC","\"Plan a shoe-store CRM\"","lands in UNKNOWN CONTEXT with ranked reasons. Assign manually.",AMBER),("4","CLICK THE CARD","Open decision -> Evidence","exact source sentence, speaker + timestamp. Traceability live.",BLUE)]
y=390
for n,t,b,s,col in demo:
    circle_num(58,y+22,n,col,14); rr(82,y,718,48,10,white,LGREY)
    txt(98,y+30,t,8,col,"Helvetica-Bold"); txt(98,y+14,b,8,DARKTXT,"Helvetica-Oblique"); txt(790,y+14,s,7,GREY,"Helvetica","right")
    y-=60
nums=[("0.72","min confidence\nto auto-route"),("0.08","min margin\nover runner-up"),("12 / 45s","segment window\nentries / silence"),("384","embedding dims\n(offline vector)"),("TOP 5","candidates to LLM\n(embedding pre-filter)"),("1900","chars per\ntranslation chunk")]
x=36
for v,l in nums:
    rr(x,95,118,70,10,NAVY); txt(x+59,140,v,15,TEAL,"Helvetica-Bold","center"); wrap(x+59,122,l,6.5,white,"Helvetica",18,9,"center"); x+=128
footer_note("Limits to say BEFORE they ask: speakers are generic IDs (no name guessing)  •  Groq quota (~8k tok/min) is the bottleneck  •  ambiguous -> human, by design.")
c.showPage()

# ============ PAGE 12 Q&A + CLOSE ============
bg(NAVY)
txt(36,H-55,"11  •  IF THEY ASK...",8,TEAL,"Helvetica-Bold"); txt(36,H-85,"Questions - one-line answers",20,white,"Helvetica-Bold")
qa=[("\"Is it just LLM API calls?\"","No. Deterministic routing first, embeddings pre-filter, schema-validated extraction, grounding + conflict guards. LLM is replaceable."),("\"How stop hallucination?\"","No evidence citation = dropped. Invented project IDs dropped. Untranslated = no note. ai_unavailable reported, never faked."),("\"Why not fine-tune?\"","Swappable providers + offline reproducibility. Fine-tuning locks vendor and needs labelled data we don't have yet."),("\"Multilingual?\"","Sarvam Saaras codemix + diarization is primary. Whisper (no diarization) is fallback only - that's why."),("\"Accuracy / testing?\"","Deterministic rule engine = reproducible on fixtures. Context-eval, golden scenario, 30-case enterprise suites in backend/tests."),("\"Biggest weakness?\"","Quota (429s -> fallbacks), Roman-Hindi translation quality, and genuinely ambiguous routing still needs a human. By design.")]
y=H-130
for q,a in qa:
    rr(36,y-42,764,52,8,HexColor("#162E52"),HexColor("#2A4A73")); txt(52,y,q,9,AMBER,"Helvetica-Bold"); wrap(52,y-16,a,7.5,HexColor("#DCE6F2"),"Helvetica",105,10)
    y-=62
rr(36,32,764,68,10,TEAL); txt(420,86,"CLOSING LINE - MEMORISE",7,DARKTXT,"Helvetica-Bold","center")
wrap(420,68,"\"Small, checkable decisions: transcribe, translate, segment, filter, route with thresholds, extract only what evidence supports. LLM where language is ambiguous; deterministic code where it must not be trusted.\"",7.5,DARKTXT,"Helvetica-Bold",105,10,"center")
txt(W-36,14,"SYNORA  -  NLP PRESENTATION  -  END",7,HexColor("#8FA3BF"),"Helvetica-Bold","right")
c.showPage()
c.save()
print("WROTE", OUT)



