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
    node.children = node.children.flatMap(child => {
      const a = child.tagName === "sup" && child.children?.find(c => c.tagName === "a");
      const body = a && notes.get(a.properties?.href);
      if (!body) return [child];
      const num = a.children.map(t => t.value).join("");
      return [
        child,
        {
          type: "element",
          tagName: "span",
          properties: { className: ["sidenote"] },
          children: [
            { type: "element", tagName: "sup", properties: {}, children: [{ type: "text", value: num }] },
            { type: "text", value: " " },
            ...body,
          ],
        },
      ];
    });
  });
};
