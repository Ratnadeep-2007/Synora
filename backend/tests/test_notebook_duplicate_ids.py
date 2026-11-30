from app.schemas.visual_plan import VisualPlan, NotesDocument, NoteSection, NoteBlock
from app.services.excalidraw_compiler import ExcalidrawCompiler


def test_repeated_planner_note_ids_compile_without_losing_content():
    plan = VisualPlan(notes_document=NotesDocument(sections=[
        NoteSection(id="same", title="Requirements", blocks=[
            NoteBlock(id="same", text="First requirement", evidence_ids=["e1"]),
            NoteBlock(id="same", text="Second requirement", evidence_ids=["e2"])]),
        NoteSection(id="same", title="Actions", blocks=[
            NoteBlock(id="same", text="Third requirement", evidence_ids=["e3"])])]))
    scene = ExcalidrawCompiler().compile(plan)
    ids = [e["id"] for e in scene]
    assert len(ids) == len(set(ids))
    blocks = [e for e in scene if e.get("customData", {}).get("visual", {}).get("type") == "note_block"]
    assert len(blocks) == 3
    assert {e["text"] for e in blocks} == {"First requirement", "Second requirement", "Third requirement"}
    assert len({e["customData"]["visual"]["section_id"] for e in blocks}) == 2
    assert ExcalidrawCompiler().compile(plan) == scene
