import type { APIRoute } from "astro";
import { renderOgCard } from "@/utils/ogCard";
import config from "@/config";

export const GET: APIRoute = async ({ url }) =>
  renderOgCard(url, { title: config.site.title, subtitle: config.site.description });
