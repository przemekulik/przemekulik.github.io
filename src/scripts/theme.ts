// Dark mode follows the device only (prefers-color-scheme), live.
const media = window.matchMedia("(prefers-color-scheme: dark)");

function reflect(): void {
  const theme = media.matches ? "dark" : "light";
  const root = document.firstElementChild;
  root?.setAttribute("data-theme", theme);
  root?.classList.toggle("dark", theme === "dark");

  // Fill <meta name="theme-color"> with the computed background colour so
  // Android's browser chrome matches the page background.
  const bg = window.getComputedStyle(document.body).backgroundColor;
  document.querySelector("meta[name='theme-color']")?.setAttribute("content", bg);
}

// Clear the value the old light/dark switch saved, so nobody stays stuck.
localStorage.removeItem("theme");

reflect();
document.addEventListener("astro:after-swap", reflect);
media.addEventListener("change", reflect);
