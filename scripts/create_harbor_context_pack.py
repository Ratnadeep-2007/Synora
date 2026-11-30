"""Create local sample context uploads; never writes to Synora project memory."""
from pathlib import Path
import csv
import json
import textwrap
import zipfile

import fitz
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image as PDFImage

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "artifacts" / "harbor_context_pack"
QA = ROOT / "tmp" / "pdfs" / "harbor_context_pack"
OUT.mkdir(parents=True,exist_ok=True)
QA.mkdir(parents=True,exist_ok=True)
PROJECT = "Harbor Inventory Demo"
INK = "#151719"
MUTED = "#58616B"
GREEN = "#09664B"
AMBER = "#8A5400"
FONT = "C:/Windows/Fonts/segoeui.ttf"
BOLD = "C:/Windows/Fonts/segoeuib.ttf"


def image_text(draw, box, text, size=28, bold=False, color=INK, center=False):
    font=ImageFont.truetype(BOLD if bold else FONT,size)
    x,y,w,h=box
    lines=[]
    for paragraph in text.split("\n"):
        line=""
        for word in paragraph.split():
            candidate=(line+" "+word).strip()
            if draw.textlength(candidate,font=font)>w and line:
                lines.append(line);line=word
            else:line=candidate
        lines.append(line)
    leading=int(size*1.35)
    if len(lines)*leading>h:
        raise ValueError("Image text does not fit: "+text)
    for i,line in enumerate(lines):
        px=x+(w-draw.textlength(line,font=font))/2 if center else x
        draw.text((px,y+i*leading),line,font=font,fill=color)


def create_workflow():
    image=Image.new("RGB",(1800,1160),"#FFFFFF")
    draw=ImageDraw.Draw(image)
    image_text(draw,(80,55,1640,70),PROJECT,52,True)
    image_text(draw,(82,125,1600,50),"SUPPLIER DELIVERY TO SHIPMENT  /  SAMPLE WORKFLOW FOR REVIEW",24,color=MUTED)

    def node(x,y,w,h,title,body,tone="#F4F5F6"):
        draw.rounded_rectangle((x,y,x+w,y+h),radius=20,fill=tone,outline="#CFD4D9",width=2)
        image_text(draw,(x+21,y+20,w-42,55),title,29,True)
        image_text(draw,(x+21,y+74,w-42,h-86),body,23,color=MUTED)

    def arrow(points,color="#4B5259"):
        draw.line(points,fill=color,width=5,joint="curve")
        x,y=points[-1];px,py=points[-2]
        if abs(x-px)>=abs(y-py):
            direction=1 if x>px else -1
            draw.polygon([(x,y),(x-direction*15,y-9),(x-direction*15,y+9)],fill=color)
        else:
            direction=1 if y>py else -1
            draw.polygon([(x,y),(x-9,y-direction*15),(x+9,y-direction*15)],fill=color)

    top=[(80,"1  Upload CSV","Supplier delivery\nSample file format"),(410,"2  Validate","Required fields, SKUs\nDuplicates and quantity"),(740,"3  Preview","Show stock changes\nNo stock writes yet"),(1070,"4  Approval","Manager reviews\nProposed control"),(1400,"5  Commit","Stock + audit together\nProposed transaction")]
    for x,title,body in top:node(x,240,300,170,title,body)
    for x in [380,710,1040,1370]:arrow([(x,325),(x+30,325)])
    arrow([(560,410),(560,465)],AMBER)
    node(375,465,370,160,"Validation fails","Show errors; keep stock unchanged.","#FFF7E9")
    arrow([(1220,410),(1220,465)],AMBER)
    node(1035,465,370,160,"Not approved","Hold adjustment; no stock write.","#FFF7E9")

    image_text(draw,(82,685,1600,50),"RELEASE GATE  /  BASELINE: BLOCK SHIPPING UNTIL RECONCILIATION PASSES",24,True,color=GREEN)
    node(80,765,450,160,"Physical stock count","Compare actual count with the recorded balance.")
    node(675,765,450,160,"Reconciliation","Show mismatch and investigate; record the result.")
    node(1270,765,430,160,"Shipping gate","FAIL: keep blocked.\nPASS: check other release controls.","#EDF8F3")
    arrow([(530,845),(675,845)])
    arrow([(1125,845),(1270,845)],GREEN)
    draw.line((80,1000,1700,1000),fill="#D9DDE1",width=2)
    image_text(draw,(82,1030,1620,85),"Source note: CSV preview and the reconciliation shipping gate come from a saved baseline. Other controls are sample proposals. This image is not evidence of implementation or approval.",24,color=MUTED)
    image.save(OUT/"Harbor_Inventory_Demo_Workflow.png")


def create_text_and_csv():
    decisions="""# Harbor Inventory Demo - decisions and open questions

Document ID: HBR-CTX-02
Prepared: 2026-10-17
Status: SYNTHETIC SAMPLE CONTEXT - USER REVIEW REQUIRED
Project: Harbor Inventory Demo
Project ID: proj_154a8ec4

## Source and authority

This context pack is a sample upload, not a signed stakeholder specification or a fresh production database export. It combines two facts from the saved project-state v4 snapshot with clearly identified draft details and synthetic discussion. Uploading a sample must not be interpreted as approving every proposal in it.

## Saved baseline facts

- B01: Block shipping until inventory reconciliation passes.
- B02: Supplier delivery CSV import requires a preview before stock adjustments are committed.

Source: saved local baseline.json for project proj_154a8ec4, project-state version 4, last updated 2026-10-15. These are the only items in this document described as saved authoritative baseline facts.

## Synthetic discussion outcomes - require user confirmation

- S01: Retain PostgreSQL for the current release. A MongoDB migration was discussed and rejected in the generated sample conversation. This is NOT verified as an approved production technology decision.
- S02: Manager approval should precede a stock adjustment. This is a proposed acceptance criterion consistent with the sample conversation, not a newly approved rule.
- S03: Store an audit reference for each accepted import and adjustment. Exact retention, permissions, and audit schema need review.

## Proposed acceptance checks

- D01: Uploading a CSV displays validation and preview information without changing stock.
- D02: Missing required fields, unknown SKU, invalid quantity, and duplicate import lines produce clear row-specific errors.
- D03: Retrying the same accepted supplier delivery must not apply the stock change twice. A candidate idempotency key is supplier_code + delivery_reference + line_number; its uniqueness policy is unapproved.
- D04: Each committed stock movement and its audit entry should succeed together or roll back together.
- D05: An unapproved adjustment should leave the recorded balance unchanged.
- D06: Failed reconciliation must leave shipping blocked. The mismatch and resolution reason should remain inspectable.

## Open questions - do not convert these into approved decisions

1. Should a file with one invalid row be rejected as a whole, or may valid rows be imported separately?
2. Who may approve an adjustment, and may a person approve their own request?
3. Does reconciliation require exact equality, or an explicitly authorized tolerance?
4. How long should audit history be retained? No retention period is approved here.
5. Which supplier identifiers and delivery-number rules are authoritative?
6. What low-stock thresholds and notification channels are needed?
7. Is the initial release limited to one warehouse? No warehouse-count commitment is approved here.

## Scope boundary

This document describes warehouse inventory and supplier delivery processing only. Language-learning lessons, pronunciation recordings, clinic transport booking, and vehicle accessibility are outside this project's scope. No new project is created by this file.

## Sample data boundary

The accompanying CSV contains invented deliveries, suppliers, and product identifiers. It illustrates a proposed format. It is not a real shipment, purchase order, stock ledger, or instruction to update quantities.
"""
    (OUT/"Harbor_Inventory_Demo_Decisions.md").write_text(decisions,encoding="utf-8")
    rows=[
        [PROJECT,"HBR-DEMO-DEL-001",1,"SUP-DEMO-A","HBR-BOLT-M8",80,"pcs","2026-10-19T09:30:00Z"],
        [PROJECT,"HBR-DEMO-DEL-001",2,"SUP-DEMO-A","HBR-PACK-S",24,"pcs","2026-10-19T09:30:00Z"],
        [PROJECT,"HBR-DEMO-DEL-002",1,"SUP-DEMO-B","HBR-LABEL-01",120,"pcs","2026-10-19T10:15:00Z"],
        [PROJECT,"HBR-DEMO-DEL-002",2,"SUP-DEMO-B","HBR-TAPE-48",12,"rolls","2026-10-19T10:15:00Z"],
        [PROJECT,"HBR-DEMO-DEL-003",1,"SUP-DEMO-C","HBR-BOX-M",40,"pcs","2026-10-19T11:00:00Z"],
        [PROJECT,"HBR-DEMO-DEL-003",2,"SUP-DEMO-C","HBR-WRAP-01",6,"rolls","2026-10-19T11:00:00Z"],
    ]
    with (OUT/"Harbor_Inventory_Demo_Sample_Deliveries.csv").open("w",encoding="utf-8",newline="") as output:
        writer=csv.writer(output)
        writer.writerow(["project_name","delivery_reference","line_number","supplier_code","sku","quantity_received","unit","received_at"])
        writer.writerows(rows)


def create_pdf():
    pdfmetrics.registerFont(TTFont("Segoe",FONT))
    pdfmetrics.registerFont(TTFont("SegoeBold",BOLD))
    pdfmetrics.registerFontFamily("Segoe",normal="Segoe",bold="SegoeBold",italic="Segoe",boldItalic="SegoeBold")
    styles=getSampleStyleSheet()
    styles.add(ParagraphStyle(name="HBRTitle",fontName="SegoeBold",fontSize=26,leading=31,textColor=colors.HexColor(INK),spaceAfter=12))
    styles.add(ParagraphStyle(name="HBRH",fontName="SegoeBold",fontSize=14,leading=19,textColor=colors.HexColor(INK),spaceBefore=17,spaceAfter=8))
    styles.add(ParagraphStyle(name="HBRBody",fontName="Segoe",fontSize=10,leading=15,textColor=colors.HexColor(INK),spaceAfter=8))
    styles.add(ParagraphStyle(name="HBRSmall",fontName="Segoe",fontSize=8.5,leading=12,textColor=colors.HexColor(MUTED),spaceAfter=7))
    styles.add(ParagraphStyle(name="HBRTable",fontName="Segoe",fontSize=9,leading=13,textColor=colors.HexColor(INK)))
    def p(text,style="HBRBody"):return Paragraph(text,styles[style])
    def table(headers,rows,widths):
        data=[[p(value,"HBRTable") for value in headers]]+[[p(str(value),"HBRTable") for value in row] for row in rows]
        block=Table(data,colWidths=widths,hAlign="LEFT",repeatRows=1)
        block.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#ECEFF1")),("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),10),("RIGHTPADDING",(0,0),(-1,-1),10),("TOPPADDING",(0,0),(-1,-1),9),("BOTTOMPADDING",(0,0),(-1,-1),9),("LINEBELOW",(0,0),(-1,0),0.7,colors.HexColor("#C9D0D6")),("LINEBELOW",(0,1),(-1,-1),0.4,colors.HexColor("#DCE1E5"))]))
        return block
    story=[]
    story.extend([p("PROJECT CONTEXT / HBR-CTX-01 / 17 OCT 2026","HBRSmall"),p(PROJECT,"HBRTitle"),p("Warehouse inventory, supplier delivery intake, and stock reconciliation.")])
    story.append(table(["DOCUMENT STATUS","PROJECT REFERENCE"],[["Synthetic sample context.<br/><b>User review required.</b>","proj_154a8ec4<br/>Prepared for context upload, not deployment."]],[250,249]))
    story.extend([p("1. Purpose and scope","HBRH"),p("Help a warehouse team understand recorded stock, inspect delivery imports before committing changes, and keep shipping blocked while reconciliation fails. This brief supplies reviewable project context; it does not certify an implemented system.")])
    story.extend([p("2. Saved baseline facts","HBRH"),table(["ID","BASELINE REQUIREMENT"],[["B01","Shipping must remain blocked until inventory reconciliation passes."],["B02","Supplier delivery CSV import requires a preview before committing stock adjustments."]],[54,445])])
    story.append(p("Source: saved project-state v4 snapshot, last updated 15 Oct 2026. This is a prior local snapshot, not a fresh database export.","HBRSmall"))
    story.extend([p("3. Working roles - proposed","HBRH"),p("<b>Warehouse operator:</b> uploads deliveries and inspects validation.<br/><b>Warehouse manager:</b> proposed reviewer for adjustments.<br/><b>Auditor:</b> proposed read-only reviewer of movement history. Exact access rules require confirmation.")])
    story.extend([p("4. Out of scope","HBRH"),p("Language learning, speech practice, clinic transport booking, and vehicle scheduling. The pack does not approve a launch date, budget, warehouse count, or storage-retention period.")])
    story.append(PageBreak())
    story.extend([p("PROPOSED BEHAVIOR / USER REVIEW REQUIRED","HBRSmall"),p("Acceptance criteria","HBRTitle"),p("The checks below extend the saved baseline as sample proposals. They must not be mistaken for approved project memory.")])
    story.append(table(["ID","PROPOSED CHECK","EXPECTED RESULT"],[
        ["D01","Upload a delivery CSV and open the preview.","Show row validation and stock deltas; stock remains unchanged."],
        ["D02","Provide a missing field, unknown SKU, or invalid quantity.","Show an actionable row-specific error; do not silently repair source data."],
        ["D03","Retry a previously accepted delivery.","Do not apply the same stock movement twice. Exact idempotency policy is open."],
        ["D04","Fail an audit write during a stock transaction.","Proposed: roll back the associated stock movement with the failed audit write."],
        ["D05","Attempt an adjustment without required approval.","Proposed: keep the recorded stock balance unchanged."],
        ["D06","Reconciliation reports a mismatch.","Baseline B01: keep shipping blocked; proposed UI shows the mismatch and reason."],
    ],[45,228,226]))
    story.extend([p("CSV example - demonstration data only","HBRH"),p("The supplied CSV illustrates a proposed delivery-line format: project_name, delivery_reference, line_number, supplier_code, sku, quantity_received, unit, received_at. All six example lines are invented and must not be posted to a real stock ledger.")])
    story.append(p("Candidate duplicate key: supplier_code + delivery_reference + line_number. This is a proposal, not an approved supplier numbering contract. Partial-file versus whole-file rejection remains undecided.","HBRSmall"))
    story.append(PageBreak())
    story.extend([p("VISUAL CONTEXT / DRAFT WORKFLOW","HBRSmall"),p("Workflow and decisions","HBRTitle"),PDFImage(str(OUT/"Harbor_Inventory_Demo_Workflow.png"),width=499,height=499*1160/1800)])
    story.extend([p("Technology discussion - not a verified decision","HBRH"),p("The synthetic discussion retained PostgreSQL and rejected a MongoDB migration for its sample release. The saved state has no confirmed architecture entry. Treat this technology direction as discussion context awaiting user confirmation.")])
    story.extend([p("Open questions","HBRH"),p("Who may approve an adjustment? Can a requester self-approve? What counts as successful reconciliation? How long should audit history be retained? Should valid CSV rows be accepted if another row fails? Supplier numbering, low-stock thresholds, and initial warehouse count remain open.")])
    story.append(p("Companion source: Harbor_Inventory_Demo_Decisions.md. Neither this document nor its image proves human approval. Preserve source status when extracting requirements, proposals, and decisions.","HBRSmall"))
    def page(canvas,doc):
        canvas.setFont("Segoe",8)
        canvas.setFillColor(colors.HexColor(MUTED))
        canvas.drawString(48,819,PROJECT+" | SAMPLE CONTEXT")
        canvas.setStrokeColor(colors.HexColor("#D9DDE1"));canvas.line(48,808,547,808)
        canvas.drawString(48,27,"HBR-CTX-01  |  USER REVIEW REQUIRED")
        canvas.drawRightString(547,27,f"{doc.page}")
    document=SimpleDocTemplate(str(OUT/"Harbor_Inventory_Demo_Context.pdf"),pagesize=A4,rightMargin=48,leftMargin=48,topMargin=57,bottomMargin=45,title=PROJECT+" - Sample Context",author="Synora sample context")
    document.build(story,onFirstPage=page,onLaterPages=page)


def finish():
    (OUT/"README_UPLOAD_FIRST.md").write_text("""# Harbor Inventory Demo - context upload pack

Select **Harbor Inventory Demo** in Synora, open **Project Context**, and upload the individual files below. The ZIP is only a convenient download bundle; extract it first.

1. Harbor_Inventory_Demo_Context.pdf - project brief and proposed acceptance checks.
2. Harbor_Inventory_Demo_Decisions.md - source authority, synthetic discussion outcomes, open questions, and scope boundaries.
3. Harbor_Inventory_Demo_Workflow.png - readable workflow image for visual context.
4. Harbor_Inventory_Demo_Sample_Deliveries.csv - invented delivery-line data illustrating a proposed schema.

The saved baseline says shipping stays blocked until reconciliation passes, and supplier CSV import needs a preview before stock changes. Additional controls are clearly marked as proposals. PostgreSQL/MongoDB discussion comes from a synthetic conversation, not a verified production approval.

All sample supplier codes, delivery references, product IDs, quantities, and dates are fictional. Upload the CSV as context; do not import it into a live stock ledger. No new project is created by these files.

Start with the PDF and decisions document. Add the image to exercise visual understanding and the CSV to provide structured source context. Related sources intentionally overlap; matching facts should retain provenance without becoming duplicate memory items.

Generation created files locally only; nothing was uploaded to Synora or written to its database.
""",encoding="utf-8")
    with fitz.open(OUT/"Harbor_Inventory_Demo_Context.pdf") as document:
        for index,page in enumerate(document):
            page.get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save(QA/f"page_{index+1}.png")
        pages=len(document)
    with zipfile.ZipFile(OUT/"Harbor_Inventory_Demo_Context_Pack.zip","w",zipfile.ZIP_DEFLATED) as archive:
        for file in sorted(OUT.iterdir()):
            if file.suffix in {".pdf",".png",".md",".csv"}:
                archive.write(file,file.name)
    print(json.dumps({"pdf_pages":pages,"upload_files":4,"output_directory":str(OUT)}))


create_workflow()
create_text_and_csv()
create_pdf()
finish()
