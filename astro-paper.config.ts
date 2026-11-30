import { defineAstroPaperConfig } from "./src/types/config";

export default defineAstroPaperConfig({
  site: {
    url: "https://przemekulik.com/",
    title: "Przemek Kulik",
    description: "Writing about my experience as a product manager, my views and analyses of developments in iPaaS and API management and how they’re being redefined by AI",
    author: "Przemek Kulik",
    profile: "https://przemekulik.com/about",
    ogImage: "default-og.jpg",
    lang: "en",
    timezone: "Europe/Warsaw",
    dir: "ltr",
  },
  posts: {
    perPage: 100, // one page, so the Writing filter sees every piece
    perIndex: 5,
  },
  features: {
    lightAndDarkMode: true,
    dynamicOgImage: true,
    showArchives: false,
    showBackButton: false,
    editPost: { enabled: false },
    search: false,
    toc: false,
  },
  socials: [
    { name: "linkedin", url: "https://www.linkedin.com/in/przemekulik/" },
    { name: "github", url: "https://github.com/przemekulik" },
    { name: "x", url: "https://x.com/przemekulik" },
  ],
  shareLinks: [],
});
