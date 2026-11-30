"""Source-grounded, editorial reference notes for the fixed-source test."""
import json
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output/pdf/ClearDesk_Expected_Notes_and_Canvas_Reference.pdf"
OUT.parent.mkdir(parents=True, exist_ok=True)
TMP = ROOT / "tmp/pdfs/cleardesk_reference"
TMP.mkdir(parents=True, exist_ok=True)
FIX = ROOT / "fixtures/fixed_sources"
SOURCES = json.loads((FIX / "sources.json").read_text(encoding="utf-8"))
REPORT = json.loads((ROOT / "artifacts/fixed_sources_test/latest/report.json").read_text(encoding="utf-8"))
pdfmetrics.registerFont(TTFont("Body", "C:/Windows/Fonts/arial.ttf"))
pdfmetrics.registerFont(TTFont("Bold", "C:/Windows/Fonts/arialbd.ttf"))
W, H = landscape(A4)
INK = "#172128"
MUTED = "#53616B"
LINE = "#DCE2E4"
GREEN = "#EAF5EF"
GREEN_INK = "#226346"
BLUE = "#EDF3F8"
AMBER = "#FFF3D9"
RED = "#FAEDEC"
PAPER = "#FCFCFA"
C = canvas.Canvas(str(OUT), pagesize=(W, H), pageCompression=1)
C.setTitle("ClearDesk - Expected notes and Excalidraw comparison reference")
C.setAuthor("Synora reference notebook")
C.setSubject("Editorial reference from fixed synthetic fixtures; not generated pipeline output")


def rect(x, top, w, h, fill="#FFFFFF", stroke=LINE, radius=9):
    C.setFillColor(colors.HexColor(fill))
    C.setStrokeColor(colors.HexColor(stroke))
    C.setLineWidth(0.8)
    C.roundRect(x, H - top - h, w, h, radius, fill=1, stroke=1)


def p(text, x, top, width, size=11.5, color=INK, bold=False, max_h=None, allow_footer=False):
    style = ParagraphStyle("p", fontName="Bold" if bold else "Body", fontSize=size,
                           leading=size * 1.35, textColor=colors.HexColor(color))
    para = Paragraph(text, style)
    _, height = para.wrap(width, 1000)
    if max_h is not None and height > max_h:
        raise ValueError(f"Text overflow ({height:.1f} > {max_h}): {text[:80]}")
    if not allow_footer and top + height > H - 34:
        raise ValueError(f"Text crosses footer: {text[:80]}")
    para.drawOn(C, x, H - top - height)
    return height


def label(text, x, top, color=MUTED, size=9):
    return p(escape(text), x, top, 750, size=size, color=color, bold=True)


def page(number, title, subtitle):
    C.setFillColor(colors.HexColor(PAPER))
    C.rect(0, 0, W, H, fill=1, stroke=0)
    label("SYNORA  /  CLEARDESK  /  EDITORIAL REFERENCE", 36, 22)
    p(title, 36, 46, W - 72, 29, bold=True)
    p(subtitle, 36, 89, W - 72, 11, MUTED)
    C.setStrokeColor(colors.HexColor(LINE))
    C.line(36, 35, W - 36, 35)
    p("Fixed synthetic sources | Fixture agreement is distinct from system memory approval", 36, H - 27, 650, 8.2, MUTED, allow_footer=True)
    p(f"{number} / 6", W - 72, H - 27, 36, 8.2, MUTED, allow_footer=True)


def card(title, body, x, top, width, height, fill="#FFFFFF", refs=None):
    rect(x, top, width, height, fill)
    p(title, x + 15, top + 12, width - 30, 13, bold=True)
    p(body, x + 15, top + 36, width - 30, 11, max_h=height - 51 - (17 if refs else 0))
    if refs:
        p(refs, x + 15, top + height - 23, width - 30, 9, MUTED)


def arrow(x1, top1, x2, top2, text=None, dashed=False, color=GREEN_INK):
    import math
    C.setStrokeColor(colors.HexColor(color))
    C.setFillColor(colors.HexColor(color))
    C.setLineWidth(1.6)
    C.setDash(4, 3) if dashed else C.setDash()
    C.line(x1, H - top1, x2, H - top2)
    C.setDash()
    a = math.atan2(-(top2 - top1), x2 - x1)
    tipx, tipy = x2, H - top2
    path = C.beginPath()
    path.moveTo(tipx, tipy)
    path.lineTo(tipx - 8 * math.cos(a - .4), tipy - 8 * math.sin(a - .4))
    path.lineTo(tipx - 8 * math.cos(a + .4), tipy - 8 * math.sin(a + .4))
    path.close()
    C.drawPath(path, fill=1, stroke=0)
    if text:
        width = max(46, abs(x2 - x1) - 8)
        p(text, min(x1, x2) + 4, min(top1, top2) - 22, width, 9, color)


def table(headers, rows, x, top, widths, row_h=32, font=10):
    total = sum(widths)
    rect(x, top, total, 30, BLUE, BLUE, 0)
    offset = x
    for heading, width in zip(headers, widths):
        p(heading, offset + 9, top + 8, width - 18, 9, bold=True)
        offset += width
    for index, row in enumerate(rows):
        y = top + 30 + index * row_h
        C.setFillColor(colors.HexColor("#FFFFFF" if index % 2 == 0 else "#F4F6F5"))
        C.rect(x, H - y - row_h, total, row_h, fill=1, stroke=0)
        offset = x
        for cell, width in zip(row, widths):
            p(str(cell), offset + 9, y + 6, width - 18, font, max_h=row_h - 9)
            offset += width


# 1. Concise notebook: user should understand the result in one glance.
page(1, "ClearDesk, understood in 20 seconds", "27 Oct 2026 | 3 speakers (SPEAKER_00-02) | 8 turns | Fixture timeline: 4m 35s | 11 source cases")
rect(36, 116, W - 72, 74, BLUE)
p("ClearDesk is a support-ticket portal using React, FastAPI and PostgreSQL, with backend sign-in/workspace checks and an audit trail for every update. Spreadsheet storage was rejected; polling versus server-sent events remains open.", 52, 129, W - 104, 12, max_h=53)
for x, title, body, refs in [
    (36, "React ticket page", "Loading, retry and empty states", "M2, M7, S1, N1"),
    (306, "FastAPI ticket API", "Ticket access and backend checks", "M2, M3"),
    (576, "PostgreSQL", "Agreed ticket store for this release", "M2, M5")]:
    card(title, body, x, 212, 230, 91, refs=refs)
arrow(266, 252, 306, 252)
arrow(536, 252, 576, 252)
label("DECISIONS TO RETAIN", 36, 323, GREEN_INK)
p("1. React calls FastAPI over HTTPS. [M2]<br/>2. FastAPI reads and writes ticket data in PostgreSQL. [M2, M5]<br/>3. The browser never connects directly to the database. [M2]", 36, 347, 361, 11.5)
label("TWO ASSIGNED NEXT STEPS", 432, 323)
p("<b>SPEAKER_02</b> - ticket API and authorization checks<br/>Due November 2, 2026. [M6]<br/><br/><b>SPEAKER_01</b> - ticket list, loading state and retry<br/>Due November 3, 2026. [M7]", 432, 347, 374, 11.5)
rect(36, 468, 366, 66, RED)
p("REJECTED", 50, 480, 338, 10, "#9B3934", True)
p("Spreadsheet replacement for ticket storage. [M4, M5]", 50, 500, 338, 10.5)
rect(420, 468, 386, 66, AMBER)
p("STILL OPEN", 434, 480, 358, 10, "#76531B", True)
p("Polling or server-sent events for updates? [M8]", 434, 500, 358, 10.5)
p("Expected notes from test_all_sources.bat; independently authored as a comparison reference.", 36, 539, W - 72, 8.5, MUTED)
C.showPage()

# 2. Relationships are prominent; policy is not invented infrastructure.
page(2, "The architecture and its boundaries", "A readable project canvas starts with three components and two explicit connections.")
label("STATED DATA FLOW", 36, 127, GREEN_INK)
card("React ticket page", "Support-ticket interface<br/>Loading and retry behavior<br/>Empty state when no tickets exist", 36, 166, 210, 137, refs="M1, M2, M7, S1, N1")
card("FastAPI ticket API", "HTTPS interface<br/>Reads and writes ticket data<br/>Backend access enforcement", 316, 166, 210, 137, fill=GREEN, refs="M2, M3")
card("PostgreSQL", "Ticket storage<br/>Retained for this release<br/>Spreadsheet replacement rejected", 596, 166, 210, 137, refs="M2, M5")
arrow(246, 232, 316, 232, "HTTPS")
arrow(526, 232, 596, 232, "Read / write")
card("Browser boundary", "A frontend route guard alone is insufficient. No direct browser-to-database connection.", 36, 345, 250, 119, fill=BLUE, refs="M2, M3")
card("Required update checks", "Sign-in + workspace membership.<br/>These are backend policies, not a separately specified authentication service.", 306, 345, 250, 119, fill=GREEN, refs="M3, D1, V1")
card("Audit requirement", "Every ticket update records old status, new status and actor. The audit storage schema is unspecified.", 576, 345, 230, 119, fill=BLUE, refs="W1, D1, I1, V1")
p("Presentation rule: show requirements beside the component they constrain. Do not turn a requirement, task or unresolved option into an invented deployed service.", 36, 492, W - 72, 11, MUTED)
C.showPage()

# 3. Necessary conditions remain necessary conditions.
page(3, "Ticket updates and conditional deletion", "Illustrative flows derived from the fixture rules. Exact API paths and transaction ordering are not specified.")
label("A. UPDATE A TICKET", 36, 126, GREEN_INK)
card("Submit ticket update", "React sends a request<br/>to the backend.", 36, 154, 185, 104, refs="M2")
card("Backend checks", "Signed in?<br/>Workspace membership valid?", 286, 154, 240, 104, fill=GREEN, refs="M3, D1")
card("Authorized update", "Ticket data can be updated<br/>through the API.", 591, 154, 215, 104, refs="M2, M3")
arrow(221, 199, 286, 199, "Request")
arrow(526, 199, 591, 199, "Checks pass")
arrow(406, 258, 406, 269, dashed=True)
rect(286, 269, 240, 51, RED)
p("Failed checks: do not allow the update.", 300, 281, 212, 10.5)
p("For every actual update:<br/><b>old status + new status + actor</b><br/>must be retained in the audit log. [W1, D1, V1]", 591, 264, 215, 10.5)
label("B. DELETE A TICKET", 36, 347)
card("Deletion requested", "A deletion request needs<br/>explicit confirmation.", 36, 377, 185, 104, refs="M8, D1")
diamond = C.beginPath()
diamond.moveTo(406, H - 366)
diamond.lineTo(516, H - 414)
diamond.lineTo(406, H - 462)
diamond.lineTo(296, H - 414)
diamond.close()
C.setFillColor(colors.HexColor(AMBER)); C.setStrokeColor(colors.HexColor("#D8B86C")); C.drawPath(diamond, fill=1, stroke=1)
p("Explicit<br/><b>confirmation?</b>", 350, 397, 140, 11)
arrow(221, 414, 296, 414)
card("Deletion may proceed*", "Confirmation is present.<br/>Authorization still applies.", 591, 377, 215, 104, fill=GREEN, refs="M3 + M8")
arrow(516, 414, 591, 414, "Yes")
arrow(406, 462, 406, 489, dashed=True, color="#9B3934")
rect(286, 489, 240, 43, RED)
p("No confirmation: no deletion. [M8]", 300, 501, 212, 10.5)
p("*Confirmation is necessary; it does not replace backend sign-in and workspace checks. The paths illustrate policy, not a tested API contract.", 36, 539, W - 72, 8.6, MUTED)
C.showPage()

# 4. Separate certainty, ownership and memory approval.
page(4, "Decisions, delivery and unresolved choices", "A good note keeps each statement's status visible and assigns owners only when the source does.")
table(["TYPE", "EXPECTED NOTE", "STATUS / SOURCE"], [
    ["Architecture", "React ticket page calls FastAPI over HTTPS.", "Agreed in fixture / M2"],
    ["Storage decision", "Retain PostgreSQL for this release.", "Agreed in fixture / M5"],
    ["Access requirement", "Check sign-in and workspace membership in the backend.", "Required / M3, D1, V1"],
    ["Audit requirement", "Retain old status, new status and actor for every update.", "Required / W1, D1, I1, V1"],
    ["Delete condition", "No deletion without explicit confirmation.", "Conditional / M8, D1"],
    ["Rejected proposal", "Replace PostgreSQL with a spreadsheet.", "Rejected / M4 -> M5"],
    ["Open question", "Polling or server-sent events for ticket updates?", "Undecided / M8"],
], 36, 122, [125, 440, W - 72 - 565], row_h=30, font=10)
card("A1 / SPEAKER_02", "Implement the ticket API and authorization checks.<br/><b>Due: November 2, 2026</b><br/>Assigned; completion is not reported.", 36, 389, 374, 132, fill=AMBER, refs="M6 / 02:55")
card("A2 / SPEAKER_01", "Implement ticket list, loading state and retry button.<br/><b>Due: November 3, 2026</b><br/>Assigned; completion is not reported.", 432, 389, 374, 132, fill=AMBER, refs="M7 / 03:30")
p("Memory boundary: agreement in the discussion does not automatically prove a candidate is approved in Synora's authoritative project memory.", 36, 533, W - 72, 9, MUTED)
C.showPage()

# 5. Concrete source ledger with duplicate-media caveat.
page(5, "Trace every note back to its source", "11 test cases use eight source types. Repeated evidence should strengthen one claim, not create duplicate claims.")
rows = [
    ["Meet transcript", "M1-M8 / sources.json", "8 turns; scope, architecture, rules, tasks and open choice."],
    ["Slack message", "S1 / sources.json", "A retry button is required when the ticket API fails."],
    ["WhatsApp text", "W1 / sources.json", "Audit old status, new status and actor."],
    ["WhatsApp voice", "V1 / voice_note.wav", "Audit each update; backend workspace checks."],
    ["WhatsApp image", "I1 / shared_whiteboard.png", "React -> FastAPI -> PostgreSQL; audit note."],
    ["Manual text", "N1 / sources.json", "An empty state is required when no tickets exist."],
    ["Markdown document", "D1 / requirements.md", "Workspace checks, delete confirmation, audit fields."],
    ["CSV document", "C1 / sample_tickets.csv", "Two example tickets; not a complete status specification."],
    ["Uploaded image", "I1 / shared_whiteboard.png", "Same actual image bytes as the WhatsApp image case."],
    ["Uploaded audio", "V1 / voice_note.wav", "Same actual audio bytes as the WhatsApp voice case."],
    ["Excalidraw input", "X1 / sources.json:scene", "Names three components; M2 supplies the explicit data flow."],
]
table(["TEST CASE", "REFERENCE / FIXED INPUT", "WHAT IT SUPPORTS"], rows, 36, 122, [140, 235, W - 72 - 375], row_h=30, font=9.7)
p("M1 00:00 | M2 00:35 | M3 01:10 | M4 01:45 | M5 02:20 | M6 02:55 | M7 03:30 | M8 04:05", 36, 499, W - 72, 9.3, MUTED)
p("V1 uses the fixture speech script as expected content; extraction success must be checked in audio_result.json. I1 is the actual fixed whiteboard. Shared media is one underlying source reused across two test cases.", 36, 519, W - 72, 9.5, MUTED)
C.showPage()

# 6. Comparison sheet: no fabricated grade for the generated scene.
page(6, "Use this as your Excalidraw review sheet", "Compare meaning, provenance and readability. A different layout or element count can still be correct.")
checks = [
    ("01", "Main flow", "React -> FastAPI -> PostgreSQL, with no direct browser-to-database link."),
    ("02", "Authorization", "Backend sign-in and workspace checks remain explicit requirements."),
    ("03", "Conditional rule", "Deletion requires confirmation; it is not an unconditional delete ban."),
    ("04", "Rejected proposal", "Spreadsheet replacement is visibly rejected, not implemented."),
    ("05", "Open question", "Polling and SSE remain alternatives; neither is silently selected."),
    ("06", "Ownership", "SPEAKER_02: API/auth, Nov 2. SPEAKER_01: UI/retry, Nov 3, 2026."),
    ("07", "Completeness", "Audit fields, API retry behavior and the empty-ticket state are retained."),
    ("08", "Grounding", "Claims open the right source; duplicate source mentions do not duplicate facts."),
    ("09", "Readable layout", "Legible labels; no crossed boxes, overlapping text or oversized empty cards."),
]
for index, (number, title, text) in enumerate(checks):
    y = 122 + index * 34
    C.setStrokeColor(colors.HexColor(LINE)); C.rect(36, H - y - 13, 12, 12, fill=0, stroke=1)
    p(number + "  " + title, 59, y, 150, 10.5, bold=True)
    p(text, 218, y, 588, 10.3, max_h=29)
rect(36, 443, W - 72, 102, AMBER)
project = REPORT.get("project_canvas", {})
meeting = REPORT.get("meeting_canvas", {})
passing = sum(c.get("status") == "PASS" for c in REPORT.get("cases", []))
label("OBSERVED SAVED RUN / " + str(REPORT.get("started_at", "unknown time"))[:19] + " UTC", 51, 454, "#76531B", 9)
p(f"Runner status: <b>{escape(REPORT.get('status', 'UNKNOWN'))}</b>. Source-case checks: {passing}/{len(REPORT.get('cases', []))}. "
  f"Project scene: {project.get('elements', '?')} elements / {project.get('arrows', '?')} native arrows. "
  f"Meeting scene: {meeting.get('elements', '?')} elements / {meeting.get('arrows', '?')} native arrows.", 51, 477, W - 102, 10.7, max_h=31)
p("Saved runner message: " + escape(str(REPORT.get("error") or "No runner error recorded")) + ". Counts are diagnostics; this reference is not proof that the generated scene is semantically correct.", 51, 514, W - 102, 9.5, max_h=27)
C.showPage()
C.save()

# Text and visual verification artifacts, kept out of the final PDF folder.
import pymupdf as fitz
doc = fitz.open(OUT)
assert len(doc) == 6
extracted = "\n".join(page.get_text() for page in doc)
for phrase in ("November 2, 2026", "November 3, 2026", "Spreadsheet", "workspace", "PostgreSQL"):
    assert phrase in extracted, phrase
for index, page in enumerate(doc):
    page.get_pixmap(matrix=fitz.Matrix(1.65, 1.65), alpha=False).save(TMP / f"page-{index+1}.png")
(TMP / "extracted_text.txt").write_text(extracted, encoding="utf-8")
print(json.dumps({"pdf": str(OUT), "pages": len(doc), "preview_folder": str(TMP)}))
