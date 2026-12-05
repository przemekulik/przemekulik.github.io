/**
 * Rehype plugin: copies each GFM footnote next to its reference as
 * `span.sidenote`, so wide screens show sources in the margin. The original
 * footnotes section stays and is shown only on narrow screens (see CSS).
 */
export const rehypeSidenotes = () => tree => {
  const notes = new Map();
  const walk = (node, fn) => {
    fn(node);
    node.children?.forEach(c => walk(c, fn));
  };

  // 0. In each footnote, make the quoted title the link and drop the bare URL.
  const linkTitle = children => {
    const i = children.findIndex(
      c => c.tagName === "a" && c.children?.[0]?.value === c.properties?.href
    );
    if (i < 1) return children;
    // smartypants can split the text into several nodes: join those before the URL
    let start = i;
    while (start > 0 && children[start - 1].type === "text") start--;
    const text = children.slice(start, i).map(c => c.value).join("");
    const m = text.replace(/,\s*$/, "").match(/^(.*)(\u201c[^\u201d]+\u201d)(.*)$/s);
    if (!m) return children;
    const link = { type: "element", tagName: "a", properties: { href: children[i].properties.href }, children: [{ type: "text", value: m[2] }] };
    return [
      ...children.slice(0, start),
      { type: "text", value: m[1] },
      link,
      { type: "text", value: m[3] },
      ...children.slice(i + 1),
    ];
  };
  walk(tree, node => {
    if (node.tagName === "li" && String(node.properties?.id ?? "").includes("fn-")) {
      node.children.filter(c => c.tagName === "p").forEach(p => (p.children = linkTitle(p.children)));
    }
  });

  // 1. Collect footnote contents by id, without the "back" link.
  walk(tree, node => {
    if (node.tagName === "li" && String(node.properties?.id ?? "").includes("fn-")) {
      const strip = n => ({
        ...n,
        children: (n.children ?? [])
          .filter(c => !(c.tagName === "a" && "dataFootnoteBackref" in (c.properties ?? {})))
          .map(c => (c.children ? strip(c) : c)),
      });
      const paras = node.children.filter(c => c.tagName === "p").map(strip);
      notes.set(`#${node.properties.id}`, paras.flatMap(p => p.children));
    }
  });
  if (!notes.size) return;

  // 2. After each reference, insert the note as a sidenote.
  walk(tree, node => {
    if (!node.children) return;
    const out = [];
    for (const child of node.children) {
      const a = child.tagName === "sup" && child.children?.find(c => c.tagName === "a");
      const body = a && notes.get(a.properties?.href);
      if (!body) { out.push(child); continue; }
      const num = a.children.map(t => t.value).join("");
      const entry = [
        { type: "element", tagName: "sup", properties: {}, children: [{ type: "text", value: num }] },
        { type: "text", value: " " },
        ...body,
      ];
      // References right next to each other share one sidenote, so their notes don't overlap
      const last = out[out.length - 1];
      if (last?.properties?.className?.includes("sidenote")) {
        out.splice(out.length - 1, 0, { type: "element", tagName: "sup", properties: {}, children: [{ type: "text", value: "," }] }, child);
        last.children.push({ type: "element", tagName: "br", properties: {}, children: [] }, ...entry);
        continue;
      }
      out.push(child, { type: "element", tagName: "span", properties: { className: ["sidenote"] }, children: entry });
    }
    node.children = out;
  });
};
