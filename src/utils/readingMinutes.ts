// shortcut: ~230 words per minute on the plain Markdown body; fine for prose pieces.
export const readingMinutes = (body?: string) =>
  Math.max(1, Math.ceil((body ?? "").split(/\s+/).length / 230));
