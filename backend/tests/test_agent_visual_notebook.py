import pytest

from app.schemas.visual_plan import VisualPlan
from app.services.agent_visual_service import vector_asset
from app.services.excalidraw_compiler import ExcalidrawCompiler
from app.services.meeting_note_document import assemble_meeting_notes


SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 800"><rect x="10" y="10" width="500" height="100" fill="#ffffff"/><text x="30" y="60" font-size="24">API checks membership [e1]</text><path d="M100 120 L400 120" stroke="#111111"/></svg>'


def test_vector_image_persists_artwork_and_source_links():
    plan = VisualPlan.model_validate({"visualizations": [{"id": "board", "evidence_ids": ["e1"], "content": {"svg": SVG}}]})
    scene = ExcalidrawCompiler().compile(plan)
    images = [e for e in scene if e["type"] == "image"]
    assert len(images) == 1
    image = images[0]
    assert image["fileId"] == image["customData"]["diagramAsset"]["id"]
    assert image["customData"]["diagramAsset"]["dataURL"].startswith("data:image/svg+xml;base64,")
    assert image["customData"]["visual"]["evidence_ids"] == ["e1"]
    assert image["height"] / image["width"] == pytest.approx(2 / 3)


@pytest.mark.parametrize("source", [
    SVG.replace("<rect", '<script>alert(1)</script><rect'),
    SVG.replace('fill="#ffffff"', 'fill="url(https://evil.test/a)"'),
    SVG.replace('font-size="24"', 'onload="alert(1)"'),
    SVG.replace('1200 800', 'NaN 800'),
    '<!DOCTYPE svg><svg/>', '<svg><invalid>',
])
def test_rejects_unsafe_or_invalid_artwork(source):
    with pytest.raises(ValueError):
        vector_asset(source)


def test_agent_keeps_composition_instead_of_fixed_categories():
    plan = VisualPlan.model_validate({"notes_document": {"title": "Board", "sections": [
        {"id": "custom", "title": "Access boundary", "order": 1, "blocks": [
            {"id": "b", "block_type": "callout", "text": "API checks membership", "evidence_ids": ["e1"]}]}]},
        "visualizations": [{"id": "art", "evidence_ids": ["e1"], "content": {"svg": SVG}}]})
    result = assemble_meeting_notes({"note_design_mode": "agent"}, [{"id": "e1", "text": "API checks membership"}], plan)
    assert [s.title for s in result.notes_document.sections] == ["Access boundary"]
    assert result.visualizations[0].content["svg"] == SVG
    assert not result.notes


def test_image_claims_are_included_in_faithfulness_verification():
    from app.services.note_verification_service import verify_scene
    scene = [{"id": "visual_image", "type": "image", "customData": {"visual": {
        "type": "agent_visual_notebook", "svg_source": SVG}}}]
    verified = verify_scene(scene, ["API checks membership"])
    assert verified["checked"] == 1 and verified["verified"] == 1
    rejected = verify_scene(scene, ["Unrelated warehouse shipment"])
    assert rejected["unverified_total"] == 1
    assert rejected["unverified"][0]["element_id"] == "visual_image"


def test_safe_presentation_css_is_flattened_and_bare_ampersand_escaped():
    import base64
    source = SVG.replace('<rect', '<style>.card{fill:#eeeeee;stroke:#222222;}</style><rect class="card"', 1).replace('API checks membership', 'Sign-in & membership')
    asset, _, _ = vector_asset(source)
    rendered = base64.b64decode(asset["dataURL"].split(",", 1)[1]).decode()
    assert '<style' not in rendered and 'class=' not in rendered
    assert '&amp;' in rendered and '#eeeeee' in rendered
