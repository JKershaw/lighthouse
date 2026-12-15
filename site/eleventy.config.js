// Eleventy builds the Lighthouse site from the repository's Markdown.
// Run from the repository root (the npm scripts do this): the input is the
// repository and the output is site/_site. Every Markdown file outside the
// ignored paths becomes a page at a URL mirroring its path; there is no list
// of pages to maintain.

import path from "node:path";
import { loadLineage } from "./lib/lineage.js";
import { loadKnowledgeMap } from "./lib/knowledge-map.js";
import fs from "node:fs";
import { fileURLToPath } from "node:url";
import { HtmlBasePlugin } from "@11ty/eleventy";
import { scanRepo, pageUrl, formatDate, IGNORED_DIRS, IGNORED_FILES } from "./lib/repo.js";
import { stripHeader } from "./lib/header.js";
import lighthousePlugin, { unresolved } from "./lib/markdown.js";
import { arrangePiece, markNotices } from "./lib/html.js";
import { atomFeed, relevantFeeds } from "./lib/feed.js";
import { writeOfflineFiles, versionedAsset } from "./lib/offline.js";
import sideNotes from "./lib/side-notes.js";
import { buildSchedule, withoutCode } from "./lib/schedule.js";
import { buildNow } from "./lib/clock.js";
import { homeContent, withoutTitle, takeInShort } from "./lib/front.js";
import { STATUS, statusOf } from "./lib/model.js";
import { investigationNow, onWatch, readsOf } from "./lib/investigation-now.js";
import { GENERATED, beforeFirstH2, noticeIndex, observationIndex, releaseIndex, revisionIndex } from "./lib/indexes.js";

const siteDir = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(siteDir, "..");

let repo = null;
const getRepo = () => {
  if (!repo) {
    repo = scanRepo(root);
    if (loadLineage(root)) for (const route of ["map/knowledge-lineage", "map/knowledge-lineage/trails", "map/knowledge-lineage/evidence"]) repo.siteDirs.add(route);
    // Frozen, so Eleventy's data cascade shares it with every page instead of
    // deep-copying its plain objects into each one: byPath alone held about
    // 38,000 entries, copied into all 1,612 pages, and the build outgrew a
    // 4 GB heap on 30 November 2026. The freeze is shallow; nothing assigns
    // to repo after scanRepo returns.
    Object.freeze(repo);
  }
  return repo;
};
const relPath = (inputPath) => path.relative(root, path.resolve(inputPath)).split(path.sep).join("/");
const docFor = (data) => (data.page && data.page.inputPath ? getRepo().byPath[relPath(data.page.inputPath)] : null) || null;

export default function (eleventyConfig) {
  for (const dir of IGNORED_DIRS) eleventyConfig.ignores.add(`${dir}/**`);
  for (const file of IGNORED_FILES) eleventyConfig.ignores.add(file);
  eleventyConfig.ignores.add("**/node_modules/**");

  // Rescan at the start of every build, so serve mode sees new files.
  eleventyConfig.on("eleventy.before", () => {
    repo = null;
    getRepo();
    unresolved.length = 0;
  });
  eleventyConfig.on("eleventy.after", () => {
    writeOfflineFiles(path.join(siteDir, "_site"), process.env.PATH_PREFIX || "/", fs.readFileSync(path.join(siteDir, "service-worker.js"), "utf8"));
    const seen = new Set();
    for (const { from, target } of unresolved) {
      const key = `${from} -> ${target}`;
      if (seen.has(key)) continue;
      seen.add(key);
      console.warn(`[lighthouse] link does not resolve, shown as text: ${key}`);
    }
    for (const warning of getRepo().warnings) console.warn(`[lighthouse] ${warning}`);
  });

  // Images and illustrations beside the Markdown, and the site's own assets.
  for (const image of getRepo().images) eleventyConfig.addPassthroughCopy(image);
  eleventyConfig.addPassthroughCopy({ "site/assets": "assets" });

  // Working files: one footer link to everything a reader does not need.
  eleventyConfig.addTemplate("_lighthouse/this-week.njk", "", { layout: "index-this-week.njk", permalink: "/this-week/", title: "This week", section: "this-week" });
  eleventyConfig.addTemplate("_lighthouse/working.njk", "", { layout: "index-working.njk", permalink: "/working/", title: "Working files", section: "working", noindex: true });

  // A bounded, explicitly unreviewed view of retained evidence. No release/feed entry.
  eleventyConfig.addGlobalData("lineage", () => loadLineage(root));
  eleventyConfig.addGlobalData("knowledgeMap", () => loadKnowledgeMap(root));
  if (loadLineage(root)) {
    eleventyConfig.addTemplate("_lighthouse/knowledge-lineage.njk", "", {
      layout: "knowledge-overview.njk", permalink: "/map/knowledge-lineage/",
      title: "A map of what we know", section: "map",
    });
    eleventyConfig.addTemplate("_lighthouse/knowledge-record.njk", "", {
      // Record pages and study pages stay public but unindexed until records
      // carry a release state the site can read (the keeper, 12 December 2026).
      layout: "knowledge-record.njk", section: "map", noindex: true, pagination: {data:"knowledgeMap.recordPages",size:1,alias:"record"},
      permalink: data => data.record.mapUrl,
      eleventyComputed: {title:data=>data.record.title},
    });
    eleventyConfig.addTemplate("_lighthouse/knowledge-trails.njk", "", {
      layout: "knowledge-lineage.njk", permalink: "/map/knowledge-lineage/trails/", title: "Follow a thread", section: "map",
    });
    eleventyConfig.addTemplate("_lighthouse/knowledge-evidence.njk", "", {
      layout: "knowledge-evidence.njk", permalink: "/map/knowledge-lineage/evidence/", title: "Check the evidence", section: "map",
    });
    eleventyConfig.addPassthroughCopy({ "site/.generated/knowledge-map.json": "map/knowledge-lineage/overview.json" });
    eleventyConfig.addPassthroughCopy({ "notes/knowledge-lineage/graph.json": "map/knowledge-lineage/data.json" });
  }

  // Markdown: no raw HTML (the records quote angle brackets as text), bare
  // URLs linked as GitHub does, and the repository-aware plugin.
  let md = null;
  eleventyConfig.amendLibrary("md", (lib) => {
    md = lib;
    lib.set({ html: false, linkify: true, typographer: false });
    lib.linkify.set({ fuzzyLink: false, fuzzyEmail: false });
    lib.use(lighthousePlugin, { getRepo });
    lib.use(sideNotes);
  });

  // Study records and notes open with a header block; it is shown as metadata.
  eleventyConfig.addPreprocessor("lighthouse-header", "md", (data, content) => stripHeader(content));

  eleventyConfig.addGlobalData("repo", () => getRepo());
  eleventyConfig.addGlobalData("statuses", STATUS);
  eleventyConfig.addGlobalData("schedule", () => buildSchedule(root, buildNow()));
  eleventyConfig.addGlobalData("layout", "page.njk");
  eleventyConfig.addGlobalData("permalink", () => (data) => pageUrl(relPath(data.page.inputPath)));
  eleventyConfig.addGlobalData("eleventyComputed", {
    doc: (data) => docFor(data),
    pageTitle: (data) => {
      const doc = docFor(data);
      if (doc && doc.retainedFor) return `Retained evidence (${doc.retainedFor}): ${doc.listTitle}`;
      return (doc ? doc.listTitle : data.title) || "Lighthouse";
    },
    navSection: (data) => {
      const doc = docFor(data);
      return doc ? doc.section : data.section || "";
    },
  });

  eleventyConfig.addFilter("sourceMarkdown", (value, sourcePath, scope = "excerpt") => {
    if (!md) return value;
    const prefix = `note-${sourcePath}-${scope}`.replace(/[^A-Za-z0-9_-]/g, "-");
    const html = md.render(String(value || ""), { page: { inputPath: path.join(root, sourcePath) }, sideNotePrefix: prefix });
    const url = getRepo().byPath[sourcePath]?.url || "";
    return html.replace(/href="#([^"]*)"/g, `href="${url}#$1"`);
  });
  eleventyConfig.addFilter("relevantFeeds", (repo, doc, section) => relevantFeeds(repo, doc, section));
  eleventyConfig.addFilter("mdInline", (value, page) => (md ? md.renderInline(String(value || ""), { page }) : value));

  eleventyConfig.addFilter("homeContent", homeContent);
  eleventyConfig.addFilter("takeInShort", takeInShort);
  eleventyConfig.addFilter("versioned", (url) => versionedAsset(url, path.join(siteDir, "assets")));
  eleventyConfig.addFilter("investigationNow", investigationNow);
  eleventyConfig.addFilter("onWatch", onWatch);
  // A study's newest completed read, from the schedule: the same unit the
  // investigation pages and the Now box use (investigation-now.js readsOf).
  eleventyConfig.addFilter("latestRead", (schedule, repo, id) => {
    const r = readsOf(schedule && schedule.rows, repo, new Set([id]))[0];
    if (!r) return null;
    const study = (repo.studies || []).find((s) => s.id === id);
    const note = study && study.checkpoints.find((c) => c.url === r.url);
    const day = new Date(`${r.iso}T00:00:00Z`);
    return { ...r, date: formatDate(day), recent: buildNow().getTime() - day.getTime() <= 7 * 86400000, inShort: note ? note.inShort : "" };
  });
  eleventyConfig.addFilter("statusOf", statusOf);
  eleventyConfig.addFilter("noticeIndex", noticeIndex);
  eleventyConfig.addFilter("revisionIndex", revisionIndex);
  eleventyConfig.addFilter("releaseIndex", releaseIndex);
  eleventyConfig.addFilter("observationIndex", observationIndex);
  eleventyConfig.addFilter("generatedPart", (rel) => GENERATED[rel] || "");
  eleventyConfig.addFilter("beforeFirstH2", beforeFirstH2);
  // A reader meets a study's plain title; its code stays in the kicker, the URL and a title attribute.
  eleventyConfig.addFilter("withoutCode", withoutCode);
  // "working note (study LH039)" reads "Working note (study LH039)": the first letter only.
  eleventyConfig.addFilter("firstUpper", (value) => { const t = String(value || ""); return t.charAt(0).toUpperCase() + t.slice(1); });
  eleventyConfig.addFilter("withoutTitle", withoutTitle);
  eleventyConfig.addFilter("sectionById", (sections, id) => sections.find((section) => section.id === id));

  // Illustrations become figures with their italic captions, each linked to
  // its file so that a phone reader can open it at full size; tables scroll.
  const linked = (img) => {
    const src = (img.match(/\ssrc="([^"]+)"/) || [])[1];
    return src ? `<a class="figure-link" href="${src}">${img}</a>` : img;
  };
  eleventyConfig.addTransform("lighthouse-html", function (content) {
    if (!(this.page.outputPath || "").endsWith(".html")) return content;
    // In a piece or an essay, the paragraphs before the italic date line are
    // its opening; notices and the layout's context block are placed around it.
    if (/^\.?\/?(articles|essays)\//.test(this.page.inputPath || "")) content = arrangePiece(content);
    else content = markNotices(content);
    return content
      .replace(/<p>(<img [^>]*>)<\/p>(\s*<p><em>((?:(?!<\/p>)[\s\S])*?)<\/em><\/p>)?/g, (all, img, capBlock, caption) => {
        if (caption !== undefined && !caption.includes("</em>")) {
          return `<figure>${linked(img)}<figcaption>${caption}</figcaption></figure>`;
        }
        return `<figure>${linked(img)}</figure>${capBlock || ""}`;
      })
      .replace(/<table>([\s\S]*?)<\/table>/g, (all, inner) => {
        // A table of six or more columns may use more of a wide screen.
        const firstRow = (inner.match(/<tr>([\s\S]*?)<\/tr>/) || ["", ""])[1];
        const columns = (firstRow.match(/<t[hd][\s>]/g) || []).length;
        return `<div class="table-scroll${columns >= 6 ? " table-wide" : ""}"><table>${inner}</table></div>`;
      });
  });

  // Section indexes and study pages, built from the scan rather than listed.
  const indexes = [
    ["short", { permalink: "/articles/short/", title: "Short forms", section: "articles" }],
    ["studies", { permalink: "/studies/", title: "Studies", section: "studies", noindex: true }],
    ["notes", { permalink: "/notes/", title: "Notes", section: "notes", noindex: true }],
    // Only when investigations/ exists and has no index.md of its own.
    [
      "investigations",
      {
        title: "Investigations",
        section: "investigations",
        permalink: (data) =>
          data.repo.hasInvestigations && !data.repo.byPath["investigations/index.md"] ? "/investigations/" : false,
      },
    ],
    ["schedule", { permalink: "/schedule/", title: "Schedule", section: "schedule", noindex: true }],
    ["notfound", { permalink: "/404.html", title: "Not found", section: "", noindex: true }],
    ["offline", { permalink: "/offline/", title: "Offline reading", section: "", noindex: true }],
  ];
  for (const [name, data] of indexes) {
    eleventyConfig.addTemplate(`_lighthouse/${name}.njk`, "", { ...data, layout: `index-${name}.njk` });
  }
  for (const section of getRepo().front.sections) {
    eleventyConfig.addTemplate(`_lighthouse/section-${section.id}.njk`, "", {
      layout: "index-section.njk", permalink: section.url, title: section.title,
      section: section.id === "findings" ? "articles" : section.id, sectionId: section.id,
    });
  }
  // The Atom feed of released pieces and essays.
  eleventyConfig.addFilter("atomFeed", (repo, options) => atomFeed(repo, options));
  eleventyConfig.addTemplate("_lighthouse/feed.njk", "{{ repo | atomFeed | safe }}", {
    permalink: "/feed.xml",
    layout: false,
    eleventyExcludeFromCollections: true,
  });
  eleventyConfig.addTemplate("_lighthouse/topic-feeds.njk", "{{ repo | atomFeed(feed) | safe }}", {
    pagination: { data: "repo.feeds", size: 1, alias: "feed", before: (feeds) => feeds.filter(feed => feed.id !== "all") },
    permalink: (data) => data.feed.feedPath, layout: false, eleventyExcludeFromCollections: true,
  });
  eleventyConfig.addTemplate("_lighthouse/follow.njk", "", {
    permalink: "/follow/", layout: "index-follow.njk", title: "Follow Lighthouse", section: "follow",
  });
  eleventyConfig.addTemplate("_lighthouse/study.njk", "", {
    layout: "index-study.njk",
    section: "studies",
    noindex: true,
    pagination: { data: "repo.studies", size: 1, alias: "study" },
    eleventyComputed: { title: (data) => (data.study ? `${data.study.id}: ${withoutCode(data.study.lead.title)}` : "Study") },
    permalink: (data) => `/studies/${data.study.id}/`,
  });

  eleventyConfig.addPlugin(HtmlBasePlugin);

  return {
    dir: {
      input: ".",
      output: "site/_site",
      includes: "site/_includes",
      data: "site/_data",
    },
    templateFormats: ["md", "njk"],
    markdownTemplateEngine: false,
    htmlTemplateEngine: "njk",
    // GitHub Pages without a custom domain serves the site under /<repository>/.
    pathPrefix: process.env.PATH_PREFIX || "/",
  };
}
