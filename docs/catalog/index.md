---
title: "Depictio Tools Catalog"
icon: material/hammer-wrench
description: "Browse the live Depictio Tools Catalog — every bioinformatics tool Depictio integrates, the data collections it emits, and the dashboard renders they offer."
hide:
  - navigation
  - toc
---

<div class="catalog-hero">
  <img class="catalog-hero__logo" src="../images/logo/tools_catalog_logo.webp" alt="Depictio Tools Catalog">
  <h1 class="catalog-hero__title" id="depictio-tools-catalog">Depictio <span class="accent-t" role="img" aria-label="T"><svg class="accent-t-svg" viewBox="636.36 451.67 572.85 651.43" aria-hidden="true"><g transform="translate(0,1561) scale(0.1,-0.1)" fill="#9870FF"><path d="M10007 11087 c156 -4 173 -12 211 -95 27 -60 79 -142 90 -142 4 0 21 -12 37 -26 104 -92 346 -135 526 -95 79 18 165 77 239 166 65 78 73 84 122 94 29 6 89 9 133 7 44 -2 199 -7 345 -11 266 -7 293 -8 330 -20 27 -9 50 -56 52 -108 2 -55 -12 -588 -17 -652 -2 -27 -7 -201 -10 -385 -9 -537 -13 -616 -29 -654 -28 -67 -25 -66 -508 -64 -392 3 -436 5 -465 21 -38 20 -48 37 -58 94 -13 78 -90 163 -199 217 -79 41 -89 43 -196 52 -148 13 -312 -55 -428 -176 -43 -44 -142 -227 -142 -261 0 -9 -10 -48 -21 -85 -12 -38 -23 -96 -25 -129 -2 -33 -6 -87 -9 -120 -3 -33 -8 -94 -10 -135 -3 -41 -7 -102 -10 -135 -2 -33 -8 -112 -11 -175 -4 -63 -8 -128 -9 -145 -1 -16 -3 -67 -4 -113 0 -46 -4 -81 -8 -79 -5 3 -8 -20 -8 -51 -1 -136 -18 -481 -30 -612 -2 -19 -4 -67 -4 -107 -1 -65 -3 -72 -18 -66 -16 6 -16 4 -5 -9 13 -16 18 -154 8 -203 -3 -11 -5 -48 -5 -83 -1 -48 -4 -61 -13 -56 -9 5 -10 4 -2 -5 13 -15 6 -234 -9 -258 -4 -6 -4 -14 1 -17 4 -2 4 -51 1 -108 -4 -57 -10 -184 -13 -283 -4 -99 -9 -200 -11 -225 -2 -25 -7 -111 -10 -192 -3 -81 -8 -156 -10 -167 -2 -11 -6 -96 -9 -188 -10 -284 -24 -557 -32 -620 -4 -28 -16 -53 -36 -73 l-29 -31 -652 3 c-463 3 -660 7 -678 15 -15 6 -37 27 -50 45 -24 33 -24 34 -24 318 0 262 11 849 20 1065 2 50 6 207 10 350 3 143 7 294 10 335 2 41 7 185 10 320 3 135 8 281 10 325 2 44 7 154 10 245 4 91 8 203 10 250 2 47 6 166 10 265 4 99 8 209 10 245 22 436 24 650 5 744 -21 101 -80 217 -142 276 -87 83 -221 139 -346 144 -66 2 -181 -7 -232 -18 -101 -22 -132 -32 -189 -57 -35 -16 -69 -29 -76 -29 -11 0 -133 -62 -265 -135 -107 -59 -285 -190 -385 -286 -143 -136 -162 -156 -230 -239 -88 -108 -102 -120 -135 -120 -36 0 -39 16 -35 138 11 263 89 562 202 772 19 36 42 79 51 95 58 113 199 296 335 436 74 77 244 230 284 256 15 10 35 23 43 30 8 6 34 27 56 45 23 18 64 45 90 61 27 15 72 41 99 58 228 142 668 321 985 401 150 38 246 60 275 63 17 2 48 8 70 13 22 6 60 12 85 15 25 3 74 10 110 16 36 5 92 13 125 16 33 3 69 8 80 10 49 11 456 31 555 28 36 -1 124 -4 197 -6z"/></g></svg></span>ools Catalog</h1>
</div>

**The catalog turns a bioinformatics tool's outputs into ready-made dashboard
components.** Point Depictio at a pipeline run and every output it recognises
becomes a render — no manual wiring. Since v1.16.0, `depictio ingest` builds a
whole dashboard that way for a results directory no bundled template fits: see
[Composed dashboards](../usage/projects/composed-dashboards.md).

<div class="module-flow" markdown>

<div class="module-flow__step module-flow__step--file" markdown>
:material-tools:{ .lg } **Tool**

The upstream software — `ivar`, `qiime2`, `mosdepth`, `nextclade`, `metaphlan`, `pangolin`… and any tool not yet integrated (`freebayes`, `bakta`, `gtdb-tk`, `abricate`). One **Tool** = one catalog entry.
</div>

<div class="module-flow__step module-flow__step--module" markdown>
:material-database-outline:{ .lg } **Data Collection**

A file the tool emits — recognised and reshaped into a tidy, bindable table.
</div>

<div class="module-flow__step module-flow__step--component" markdown>
:material-view-dashboard-variant:{ .lg } **Render**

A dashboard component bound to that data — figure, card, table, interactive filter, advanced viz, or MultiQC section.
</div>

</div>

Search a tool, filter by component type or viz kind, preview each render on
real fixture data, and copy its **`use:`** snippet. The catalog is a site of
its own, one per release.

<div class="catalog-window">
  <div class="catalog-window__bar">
    <div class="catalog-window__title">
      <img class="catalog-window__logo" src="../images/logo/tools_catalog_logo.webp" alt="">
      <div>
        <div class="catalog-window__name">Tools Catalog <span class="catalog-window__ver" data-catalog-version-label>{{ catalog_site.version }}</span></div>
        <div class="catalog-window__sub"><span class="catalog-window__live"></span>Live preview of the catalog site</div>
      </div>
    </div>
    <div class="catalog-window__actions">
      <a class="catalog-window__btn catalog-window__btn--ghost" href="../developer/tool-studio/">Add a tool</a>
      <a class="catalog-window__btn" data-catalog-site="{{ catalog_site.base }}" data-catalog-version="{{ catalog_site.version }}" href="{{ catalog_site.base }}{{ catalog_site.version }}/" target="_blank" rel="noopener">Open the full catalog <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path fill="currentColor" d="M14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7zm5 16H5V5h7V3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7h-2v7z"/></svg></a>
    </div>
  </div>
  <iframe data-catalog-site="{{ catalog_site.base }}" data-catalog-version="{{ catalog_site.version }}" title="Depictio Tools Catalog" loading="lazy"></iframe>
</div>

## :material-sitemap: How a render is defined

Every render follows the same path — from a raw file on disk to a live dashboard
component:

<div class="module-flow" markdown>

<div class="module-flow__step module-flow__step--detect" markdown>
:material-file-search:{ .lg } **Detect** — `find`

Recognise which file in a run is this tool's output, by filename or path pattern.
</div>

<div class="module-flow__step module-flow__step--reshape" markdown>
:material-cog-transfer:{ .lg } **Reshape** — `recipe` <span class="module-flow__opt">optional</span>

Transform the raw file into tidy, bindable columns → the **Data Collection**. Already-tidy files skip this.
</div>

<div class="module-flow__step module-flow__step--render" markdown>
:material-view-dashboard-variant:{ .lg } **Render** — `renders`

Bind those columns to a dashboard component — figure, card, table, interactive filter, advanced viz, or MultiQC section.
</div>

</div>

!!! info "Validated bindings"
    Each Data Collection's column schema lives in exactly one place (the recipe),
    and CI validates every render binding against the real reshaped columns — so a
    tool that ships green is wired correctly, with no manual review.

For the configuration reference of each component type, see the
[:material-puzzle: Dashboard Components](../features/components.md) guide.

## :material-hammer-wrench: Contribute a tool

Adding a tool is a **single-folder pull request** under `depictio/catalog/<tool>/`.
One question decides who writes it: is the tool's output already a table with a
header row?

<div class="module-flow module-flow--parallel" markdown>

<div class="module-flow__step module-flow__step--file" markdown>
:material-table-check:{ .lg } **Already a table** <span class="module-flow__opt">no recipe</span>

Use [**Tool Studio**](../developer/tool-studio.md). Drop the file in the browser, bind its columns in Depictio's own component builder, and it opens the pull request for you.
</div>

<div class="module-flow__step module-flow__step--module" markdown>
:material-cog-transfer:{ .lg } **Needs reshaping** <span class="module-flow__opt">recipe</span>

The entry needs a `recipe` to tidy the file first. From v1.23.0, [**Tool Studio**](../developer/tool-studio.md#recipes-raw-sample-recipe-fixture) writes it and runs it on a sample in your browser; the [contributing guide](../developer/contributing-a-tool.md) covers writing it by hand. Half the committed outputs are in this case.
</div>

</div>

Either route produces the same three co-located files:

<div class="module-flow" markdown>

<div class="module-flow__step module-flow__step--file" markdown>
:material-identifier:{ .lg } **`module.yaml`**

The tool's identity: `id`, display `name`, the `description` and `homepage` its catalog card shows, its `biotools_url` (`null` when bio.tools has no entry), and a pointer to an upstream source (an nf-core module today; other catalogs later). The identity is declared here, copied from the upstream metadata, never derived from it at runtime.
</div>

<div class="module-flow__step module-flow__step--module" markdown>
:material-file-cog-outline:{ .lg } **`<output>.yaml`** <span class="module-flow__opt">one per file</span>

**`find`** the raw file, optionally **`recipe`** it into tidy columns, and list the **`renders_as`** it offers — figure, card, table, interactive filter, advanced viz, or MultiQC section.
</div>

<div class="module-flow__step module-flow__step--component" markdown>
:material-table-check:{ .lg } **`<output>.tsv`** <span class="module-flow__opt">fixture</span>

A small sample of that file, right beside its YAML, so `depictio catalog validate` previews and checks every render in CI before it ships.
</div>

</div>

<div class="catalog-cta-wrap" markdown>
[Use the catalog in a dashboard :material-arrow-right:](../usage/guides/catalog-picker.md){ .catalog-cta }
[Compose a dashboard from a run :material-arrow-right:](../usage/projects/composed-dashboards.md){ .catalog-cta }
[Read the contributing guide :material-arrow-right:](../developer/contributing-a-tool.md){ .catalog-cta }
[Open Tool Studio :material-arrow-right:](https://depictio.github.io/depictio-tool-studio/){ .catalog-cta .catalog-cta--studio target=_blank }
</div>

!!! note "One catalog per release"

    The catalog is its own site,
    [depictio.github.io/depictio-catalog]({{ catalog_site.base }}), built from
    the depictio source of each release: this page shows the catalog of
    Depictio {{ catalog_site.version }}. It opens on the list of tools and
    downloads an output's previews only when you open it. The catalog site
    keeps the ten most recent releases: for an older one, and for a beta,
    this page shows the current catalog instead, under `latest`.
