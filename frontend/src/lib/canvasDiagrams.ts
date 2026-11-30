"use client";

// Mermaid is bundled locally. No hosted renderer, API key, or paid MCP.
// The backend compiler emits lightweight diagram descriptors (the Mermaid
// source plus a readable text fallback). This module converts each
// descriptor into editable Excalidraw elements in the browser. When
// conversion fails for any reason, the caller keeps the server-rendered
// fallback element, so the canvas never ends up blank.

const parsedCache = new Map<string, Promise<any>>();
let renderQueue: Promise<unknown> = Promise.resolve();

function parseDiagram(source: string): Promise<any> {
  const cached = parsedCache.get(source);
  if (cached) return cached;
  const task = renderQueue.catch(() => undefined).then(async () => {
    // Keep model output within strict, non-interactive bounds: no Mermaid
    // config directives, no click handlers, no raw HTML, no scripts.
    if (
      source.length > 12000 ||
      /%%\s*\{|^\s*---|javascript:|<[a-z][\s\S]*?>|\bclick\s/im.test(source)
    ) {
      throw new Error("Unsupported diagram directives or content");
    }
    const { parseMermaidToExcalidraw } = await import(
      "@excalidraw/mermaid-to-excalidraw"
    );
    return parseMermaidToExcalidraw(source, {
      maxTextSize: 12000,
      maxEdges: 100,
      themeVariables: { fontSize: "22px" },
      flowchart: { curve: "linear" },
    });
  });
  renderQueue = task;
  parsedCache.set(source, task);
  if (parsedCache.size > 24) {
    const oldest = parsedCache.keys().next().value;
    if (oldest !== undefined) parsedCache.delete(oldest);
  }
  task.catch(() => parsedCache.delete(source));
  return task;
}

export function collectCanvasFiles(scene: any[]): any[] {
  const files = new Map<string, any>();
  for (const element of scene) {
    const asset = element.customData?.diagramAsset;
    if (!element.isDeleted && element.type === "image" && asset?.dataURL && element.fileId === asset.id) {
      files.set(asset.id, asset);
    }
  }
  return Array.from(files.values());
}

export async function renderCanvasDiagrams(
  scene: any[]
): Promise<{ elements: any[]; files: any[]; failures: number }> {
  const result: any[] = [];
  const assets = new Map<string, any>();
  let failures = 0;
  for (const element of scene) {
    const savedAsset = element.customData?.diagramAsset;
    if (savedAsset?.id && savedAsset?.dataURL) {
      assets.set(savedAsset.id, savedAsset);
    }
    const spec = element.customData?.visual?.mermaid;
    if (!spec || element.isDeleted) {
      result.push(element);
      continue;
    }
    try {
      const parsed: any = await parseDiagram(String(spec));
      const { convertToExcalidrawElements } = await import(
        "@excalidraw/excalidraw"
      );
      const converted: any[] = convertToExcalidrawElements(
        parsed.elements
      ) as any[];
      if (!converted.length) throw new Error("Empty diagram");
      const minX = Math.min(...converted.map((e) => e.x));
      const minY = Math.min(...converted.map((e) => e.y));
      const width =
        Math.max(...converted.map((e) => e.x + e.width)) - minX;
      const height =
        Math.max(...converted.map((e) => e.y + e.height)) - minY;
      const scale = Math.min(
        (element.width - 32) / Math.max(1, width),
        (element.height - 32) / Math.max(1, height),
        1
      );
      const prefix = element.id + "_diagram_";
      const ids = new Map(converted.map((e, i) => [e.id, prefix + i]));
      const remap = (id: any) =>
        id == null ? id : ids.get(id) || id;
      // Converted elements keep provenance but not the Mermaid source, so
      // a saved scene is never re-converted on the next load. The first
      // element carries diagram_source for traceability.
      const { mermaid: _source, ...provenance } = element.customData.visual;
      const diagramElements: any[] = [];
      for (let index = 0; index < converted.length; index++) {
        const original = converted[index];
        const e: any = {
          ...original,
          id: ids.get(original.id),
          x: element.x + 16 + (original.x - minX) * scale,
          y: element.y + 16 + (original.y - minY) * scale,
          width: original.width * scale,
          height: original.height * scale,
          groupIds: [
            prefix + "group",
            ...(original.groupIds || []).map(
              (id: string) => prefix + id
            ),
          ],
          containerId: remap(original.containerId),
          frameId: remap(original.frameId),
          link: null,
          customData: {
            ...element.customData,
            visual: {
              ...provenance,
              type: "rendered_diagram",
              diagram_source: index === 0 ? spec : undefined,
            },
          },
        };
        if (original.fontSize) {
          e.fontSize = original.fontSize * scale;
          e.autoResize = false;
        }
        if (original.points) {
          e.points = original.points.map((p: number[]) => [
            p[0] * scale,
            p[1] * scale,
          ]);
        }
        for (const key of ["startBinding", "endBinding"]) {
          if (original[key]) {
            e[key] = {
              ...original[key],
              elementId: remap(original[key].elementId),
              gap: (original[key].gap || 0) * scale,
            };
          }
        }
        if (original.boundElements) {
          e.boundElements = original.boundElements.map((b: any) => ({
            ...b,
            id: remap(b.id),
          }));
        }
        if (original.fileId) {
          const asset = parsed.files?.[original.fileId];
          if (!asset?.dataURL) {
            throw new Error("Diagram image asset is missing");
          }
          const fileId = prefix + original.fileId;
          const stored = { ...asset, id: fileId };
          assets.set(fileId, stored);
          e.fileId = fileId;
          // Persist alongside the image element through the existing
          // scene save path so the image survives reloads.
          e.customData.diagramAsset = stored;
        }
        diagramElements.push(e);
      }
      result.push(...diagramElements);
    } catch {
      failures++;
      // The server's wrapped summary remains readable when parsing or
      // conversion fails.
      result.push(element);
    }
  }
  const files: any[] = [];
  assets.forEach((value) => files.push(value));
  return { elements: result, files, failures };
}
