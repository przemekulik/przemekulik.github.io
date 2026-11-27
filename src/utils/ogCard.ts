import { fontData, experimental_getFontFileURL } from "astro:assets";
import satori from "satori";
import sharp from "sharp";
import themeCss from "@/styles/theme.css?raw";
import { getFontPathByWeight } from "./getFontPathByWeight";

// Same accent as the site: whichever colour theme.css's light block points --accent at.
const light = themeCss.split('[data-theme="dark"]')[0];
const pick = light.match(/--accent: var\(--(\w+)\)/)?.[1] ?? "ink";
const ACCENT = light.match(new RegExp(`--${pick}: (#[0-9a-fA-F]{6})`))?.[1] ?? "#1c1b19";
const PAPER = "#f8f5ee";
const TEXT = "#1c1b19";
const MUTED = "#5f5b54";

type Card = { eyebrow?: string; title: string; subtitle?: string };

const el = (type: string, style: Record<string, unknown>, children?: unknown) => ({
  type,
  key: null,
  props: { style, children },
});

/** Link-preview image (1200x630) in the site's look. */
export async function renderOgCard(url: URL, { eyebrow, title, subtitle }: Card) {
  const fonts = fontData["--font-serif"];
  const paths = [400, 600].map(w => getFontPathByWeight(fonts, w));
  if (paths.some(p => !p)) throw new Error("Cannot find the font path.");
  const [regular, semibold] = await Promise.all(
    paths.map(p => fetch(experimental_getFontFileURL(p!, url)).then(r => r.arrayBuffer()))
  );

  const svg = await satori(
    el(
      "div",
      {
        width: 1200,
        height: 630,
        boxSizing: "border-box",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
        background: PAPER,
        color: TEXT,
        padding: "72px 80px",
        borderTop: `14px solid ${ACCENT}`,
        fontFamily: "Source Serif 4",
      },
      [
        el("div", { display: "flex", flexDirection: "column", width: 1040 }, [
          eyebrow && el("div", { fontSize: 26, color: ACCENT, letterSpacing: 2, marginBottom: 24 }, eyebrow),
          el("div", { fontSize: 68, fontWeight: 600, lineHeight: 1.12, maxHeight: 400, overflow: "hidden" }, title),
          subtitle && el("div", { fontSize: 32, color: MUTED, marginTop: 24 }, subtitle),
        ].filter(Boolean)),
        el("div", { display: "flex", fontSize: 28, color: MUTED }, "Przemek Kulik · przemekulik.com"),
      ]
    ) as never,
    {
      width: 1200,
      height: 630,
      embedFont: true,
      fonts: [
        { name: "Source Serif 4", data: regular, weight: 400, style: "normal" },
        { name: "Source Serif 4", data: semibold, weight: 600, style: "normal" },
      ],
    }
  );

  const png = await sharp(Buffer.from(svg)).png().toBuffer();
  return new Response(new Uint8Array(png), { headers: { "Content-Type": "image/png" } });
}
