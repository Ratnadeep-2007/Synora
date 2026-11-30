"""Validate model-designed vector artwork before embedding it in a canvas.

SVG geometry belongs to the agent; placement in the workspace belongs to the
compiler. No scripts, external resources, CSS or HTML enter the image asset.
"""
import base64
import hashlib
import math
import re
import xml.etree.ElementTree as ET

from app.services.translation_service import needs_translation


TAGS = set("svg g rect circle ellipse line polyline polygon path text tspan defs marker linearGradient radialGradient stop clipPath title desc".split())
ATTRS = set("xmlns viewBox width height x y x1 y1 x2 y2 cx cy r rx ry d points fill stroke stroke-width stroke-linecap stroke-linejoin stroke-dasharray opacity fill-opacity stroke-opacity transform font-family font-size font-weight text-anchor dominant-baseline id marker-end marker-start markerWidth markerHeight refX refY orient offset stop-color stop-opacity gradientUnits gradientTransform clip-path preserveAspectRatio".split())
ATTRS.update("markerUnits font-style letter-spacing fill-rule clip-rule dx dy text-decoration".split())


def vector_asset(source: str):
    """Return a self-contained, bounded SVG asset, or reject unsafe artwork."""
    if len(source) > 100000:
        raise ValueError("Unsupported SVG size")
    source = re.sub(r"<!--.*?-->", "", source, flags=re.S)
    source = re.sub(r"^\s*<\?xml\s+[^?]*\?>", "", source)
    if re.search(r"<!|<\?", source):
        raise ValueError("Unsupported SVG declaration or size")
    # Models occasionally leave a literal ampersand in a label. Escape only
    # bare ampersands; declarations/entities remain forbidden above.
    source = re.sub(r"&(?!amp;|lt;|gt;|quot;|apos;|#\d+;|#x[0-9a-fA-F]+;)", "&amp;", source)
    try:
        root = ET.fromstring(source)
    except ET.ParseError as exc:
        raise ValueError("Malformed SVG") from exc
    nodes = list(root.iter())
    if root.tag.split("}")[-1] != "svg" or len(nodes) > 1500:
        raise ValueError("Invalid SVG document")
    # Flatten a tiny presentation-only CSS subset into SVG attributes. CSS is
    # never shipped to the browser; selectors, imports and URL rules outside
    # local marker/gradient references are rejected.
    def declarations(text):
        result = {}
        for declaration in text.split(";"):
            if not declaration.strip():
                continue
            key, sep, value = declaration.partition(":")
            key, value = key.strip(), value.strip()
            if not sep or key not in ATTRS or key in {"id", "xmlns", "viewBox"}:
                raise ValueError("Unsupported SVG presentation style")
            result[key] = value
        return result
    classes = {}
    for parent in nodes:
        for child in list(parent):
            if child.tag.split("}")[-1] == "style":
                css = child.text or ""
                rules = list(re.finditer(r"\.([\w-]+)\s*\{([^{}]*)\}", css))
                if re.sub(r"\.([\w-]+)\s*\{([^{}]*)\}", "", css).strip():
                    raise ValueError("Unsupported SVG stylesheet")
                for rule in rules:
                    classes[rule.group(1)] = declarations(rule.group(2))
                parent.remove(child)
    nodes = list(root.iter())
    for node in nodes:
        inherited = {}
        for name in node.attrib.pop("class", "").split():
            inherited.update(classes.get(name, {}))
        inherited.update(declarations(node.attrib.pop("style", "")))
        for key, value in inherited.items():
            node.set(key, value)
        if node.tag.split("}")[-1] not in TAGS:
            raise ValueError("Unsupported SVG element")
        for key, value in node.attrib.items():
            if key not in ATTRS or re.search(r"(?:https?:|data:|javascript:|@import)", value, re.I):
                raise ValueError("Unsupported SVG attribute: " + key)
            if "url(" in value.lower() and not re.fullmatch(r"url\(#[A-Za-z_][\w.-]*\)", value):
                raise ValueError("External SVG reference")
        if node.tag.split("}")[-1] in {"text", "tspan"}:
            # A shape group's stroke must not turn its label into thick,
            # unreadable outlined lettering. Explicit text strokes survive.
            node.attrib.setdefault("stroke", "none")
            if node.tag.split("}")[-1] == "text":
                node.attrib.setdefault("fill", "#17212b")
            if needs_translation("".join(node.itertext())):
                raise ValueError("Visual notes must be English")
    bounds = [float(v) for v in re.split(r"[ ,]+", root.get("viewBox", "0 0 1200 800").strip())]
    if len(bounds) != 4 or not all(math.isfinite(v) for v in bounds) or not all(100 <= v <= 6000 for v in bounds[2:]):
        raise ValueError("Invalid SVG bounds")
    if not any(n.tag.split("}")[-1] == "text" for n in nodes):
        raise ValueError("Visual notebook needs readable labels")
    root.set("viewBox", " ".join(str(v) for v in bounds))
    root.set("width", str(bounds[2])); root.set("height", str(bounds[3]))
    data = ET.tostring(root, encoding="utf-8")
    asset_id = hashlib.sha256(data).hexdigest()[:32]
    return {"id": asset_id, "mimeType": "image/svg+xml", "dataURL": "data:image/svg+xml;base64," + base64.b64encode(data).decode("ascii"), "created": 1}, bounds[2], bounds[3]
