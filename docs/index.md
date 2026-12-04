---
title: "Home"
icon: material/home
description: "Depictio is a modern, interactive platform that enables dashboards creation from bioinformatics workflows outputs."
hide:
  - navigation
  - toc
  - path
---


#


<style>
  .md-typeset h1 {
    /* display: none; */
    font-size: 0.01rem;
    padding: 0;
    margin: 0;
  }
</style>

<!-- Hero Section -->
<section class="hero-section">
  <div class="container text-center">
    <div class="hero-logo">
      <img src="./images/logo/logo_hd.svg" alt="Depictio logo" width="460" class="logo-dark">
      <img src="./images/logo/logo_hd_white.svg" alt="Depictio logo" width="460" class="logo-light">
    </div>

    <p class="hero-description">
      A modern open-source platform that transforms bioinformatics workflow outputs into interactive dashboards.<br>
      <span class="hero-subtext">Build, share, and explore data visualizations with or without writing code.</span>
    </p>

  </div>

<!-- One frame; javascripts/theme-video.js gives it the light or the dark take and swaps them on a palette toggle. -->
<div class="hero-video">
  <iframe
    data-src-light="https://player.vimeo.com/video/1234757675?badge=0&amp;autopause=0&amp;player_id=0&amp;app_id=58479&amp;autoplay=1&amp;muted=1&amp;loop=1&amp;title=0&amp;byline=0&amp;portrait=0"
    data-src-dark="https://player.vimeo.com/video/1234757674?badge=0&amp;autopause=0&amp;player_id=0&amp;app_id=58479&amp;autoplay=1&amp;muted=1&amp;loop=1&amp;title=0&amp;byline=0&amp;portrait=0"
    frameborder="0"
    allow="autoplay; fullscreen; picture-in-picture; clipboard-write; encrypted-media; web-share"
    referrerpolicy="strict-origin-when-cross-origin"
    title="Depictio, from pipeline output to dashboard"
  ></iframe>
</div>

</section>

<section class="lead-section">
  <p class="lead-text">
    Bioinformatics pipelines produce more output than anyone reads. Depictio turns that output
    into dashboards you can hand to a collaborator, from any execution engine: Nextflow,
    Snakemake, Galaxy or a shell script.
  </p>
</section>

<!-- Workflow Integration Section -->
<section class="workflow-section">
  <div class="workflow-content">
    <h2 class="section-heading workflow-title">
      <span class="section-heading-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M13,14C9.64,14 8.54,15.35 8.18,16.24C9.25,16.7 10,17.76 10,19A3,3 0 0,1 7,22A3,3 0 0,1 4,19C4,17.69 4.83,16.58 6,16.17V7.83C4.83,7.42 4,6.31 4,5A3,3 0 0,1 7,2A3,3 0 0,1 10,5C10,6.31 9.17,7.42 8,7.83V13.12C8.88,12.47 10.16,12 12,12C14.67,12 15.56,10.66 15.85,9.77C14.77,9.32 14,8.25 14,7A3,3 0 0,1 17,4A3,3 0 0,1 20,7C20,8.34 19.12,9.5 17.91,9.86C17.65,11.29 16.68,14 13,14M7,18A1,1 0 0,0 6,19A1,1 0 0,0 7,20A1,1 0 0,0 8,19A1,1 0 0,0 7,18M7,4A1,1 0 0,0 6,5A1,1 0 0,0 7,6A1,1 0 0,0 8,5A1,1 0 0,0 7,4M17,6A1,1 0 0,0 16,7A1,1 0 0,0 17,8A1,1 0 0,0 18,7A1,1 0 0,0 17,6Z"/></svg></span>
      <span>Workflow Ecosystem</span>
    </h2>
    <p class="workflow-description">
      Connect with standardized bioinformatics workflows from various platforms.
    </p>
    <div class="workflow-logos">
      <div class="workflow-card">
        <a href="https://nf-co.re/" target="_blank" rel="noopener">
          <img src="https://raw.githubusercontent.com/nf-core/logos/refs/heads/master/nf-core-logos/nf-core-logo.png" alt="nf-core logo" class="workflow-logo nf-core-logo nf-core-light">
          <img src="https://raw.githubusercontent.com/nf-core/logos/refs/heads/master/nf-core-logos/nf-core-logo-darkbg.png" alt="nf-core logo" class="workflow-logo nf-core-logo nf-core-dark">
        </a>
      </div>
      <div class="workflow-card">
        <a href="https://workflowhub.eu/" target="_blank" rel="noopener">
          <img src="https://about.workflowhub.eu/assets/img/workflowhub-square.svg" alt="WorkflowHub logo" class="workflow-logo">
        </a>
      </div>
      <div class="workflow-card">
        <a href="https://snakemake.readthedocs.io/en/stable/snakefiles/deployment.html#catalog" target="_blank" rel="noopener" class="snakemake-catalog-link">
          <img src="https://avatars.githubusercontent.com/u/33450111?v=4" alt="Snakemake logo" class="workflow-logo">
          <span class="workflow-label">Snakemake Workflow Catalog</span>
        </a>
      </div>
    </div>
  </div>
</section>

<!-- Depictio in numbers. Every figure is a {{ stats.* }} placeholder that
     hooks/landing_stats.py fills from docs/data/landing_stats.json; rebuild that
     file with dev/landing_stats.py, never edit a number here. -->
<section class="kpi-section">
  <div class="kpi-content">
    <h2 class="section-heading kpi-title">
      <span class="section-heading-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M3,22V8H7V22H3M10,22V2H14V22H10M17,22V14H21V22H17Z"/></svg></span>
      <span>Depictio in numbers</span>
    </h2>
    <div class="kpi-grid">
      <article class="kpi-tile" style="--kpi-accent: var(--depictio-green);">
        <p class="kpi-figure"><span class="kpi-num">{{ stats.templates }}</span></p>
        <h3 class="kpi-label">nf-core pipeline templates</h3>
        <div class="kpi-example kpi-templates">{{ stats.pipeline_marquee }}</div>
        <a class="kpi-link" href="pipeline-templates/">All templates &rarr;</a>
      </article>
      <article class="kpi-tile" style="--kpi-accent: var(--depictio-purple);">
        <p class="kpi-figure"><span class="kpi-num">{{ stats.tools }}</span><span class="kpi-figure-sub">tools &middot; <span class="kpi-num">{{ stats.outputs }}</span> outputs</span></p>
        <h3 class="kpi-label">in the Tools Catalog</h3>
        <div class="kpi-example kpi-tools">{{ stats.tool_marquee }}</div>
        <a class="kpi-link" href="catalog/">Open the catalog &rarr;</a>
      </article>
      <article class="kpi-tile" style="--kpi-accent: var(--depictio-teal);">
        <p class="kpi-figure"><span class="kpi-num">{{ stats.renders }}</span></p>
        <h3 class="kpi-label">ready-made renders</h3>
        <div class="kpi-example">
          <div class="kpi-bar" role="img" aria-label="Renders by component type">{{ stats.renders_bar }}</div>
          <ul class="kpi-legend">{{ stats.renders_legend }}</ul>
        </div>
        <a class="kpi-link" href="catalog/">See the renders &rarr;</a>
      </article>
      <article class="kpi-tile" style="--kpi-accent: #d6336c;">
        <p class="kpi-figure"><span class="kpi-num">{{ stats.viz }}</span></p>
        <h3 class="kpi-label">advanced visualizations</h3>
        <p class="kpi-sub">Each with its own controls and views</p>
        <div class="kpi-example kpi-viz">{{ stats.viz_marquee }}</div>
        <a class="kpi-link" href="features/advanced-visualizations/">See them all &rarr;</a>
      </article>
    </div>
    <p class="kpi-stamp">As of v{{ stats.version }}</p>
  </div>
</section>

<!-- Dashboard Components: one tab per component, each with a few examples
     captured from the public showcases (dev/capture_components.py). Only the
     selected example's image is shown, so only it is fetched at first; the
     script then fetches the other tabs' first images when idle, in the
     current theme. Without JS every panel is shown, stacked. -->
<section class="components-section">
  <div class="components-content">
    <h2 class="section-heading components-title">
      <span class="section-heading-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M13,3V11H21V3M13,21H21V13H13M3,21H11V13H3M3,11H11V3H3V11Z"/></svg></span>
      <span>Dashboard Components</span>
    </h2>
    <p class="components-description">
      Pick a component to see a few examples from real dashboards. Most are live: hover, zoom and use their controls.
    </p>
    <div class="cshow">
      <div class="cshow-tabs" role="tablist" aria-label="Dashboard components" aria-orientation="vertical">
        <button class="cshow-tab" type="button" role="tab" id="cshow-tab-figure" aria-controls="cshow-figure" aria-selected="true" tabindex="0" style="--c-accent: var(--depictio-purple);"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.45,15.18L22,7.31V19L22,21H2V3H4V15.54L9.5,6L16,9.78L20.24,2.45L21.97,3.45L16.74,12.5L10.23,8.75L4.31,19H6.57L10.96,11.44L17.45,15.18Z"/></svg></span><span class="cshow-tab-text"><b>Figure</b><small>Plotly charts, any kind</small></span></button>
        <button class="cshow-tab" type="button" role="tab" id="cshow-tab-advanced_viz" aria-controls="cshow-advanced_viz" aria-selected="false" tabindex="-1" style="--c-accent: #d6336c;"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 2h2v18h18v2H2zm12 12.5L12 18H7.94l-2.02-3.5L7.94 11H12zm.08-8L12.06 10H8L6 6.5L8 3h4.06zm7.17 4L19.23 14h-4.04l-2.02-3.5L15.19 7h4.04z"/></svg></span><span class="cshow-tab-text"><b>Advanced viz</b><small>Omics plots with controls</small></span></button>
        <button class="cshow-tab" type="button" role="tab" id="cshow-tab-card" aria-controls="cshow-card" aria-selected="false" tabindex="-1" style="--c-accent: var(--depictio-teal);"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M5,3A2,2 0 0,0 3,5V19A2,2 0 0,0 5,21H19A2,2 0 0,0 21,19V5A2,2 0 0,0 19,3H5M7,7H17V9H7V7M7,11H14V13H7V11M7,15H17V17H7V15Z"/></svg></span><span class="cshow-tab-text"><b>Card</b><small>Metrics at a glance</small></span></button>
        <button class="cshow-tab" type="button" role="tab" id="cshow-tab-table" aria-controls="cshow-table" aria-selected="false" tabindex="-1" style="--c-accent: var(--depictio-blue);"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M5,4H19A2,2 0 0,1 21,6V18A2,2 0 0,1 19,20H5A2,2 0 0,1 3,18V6A2,2 0 0,1 5,4M5,8V12H11V8H5M13,8V12H19V8H13M5,14V18H11V14H5M13,14V18H19V14H13Z"/></svg></span><span class="cshow-tab-text"><b>Table</b><small>Sort, filter, export</small></span></button>
        <button class="cshow-tab" type="button" role="tab" id="cshow-tab-interactive" aria-controls="cshow-interactive" aria-selected="false" tabindex="-1" style="--c-accent: var(--depictio-green);"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7,5H21V7H7V5M7,13V11H21V13H7M4,4.5A1.5,1.5 0 0,1 5.5,6A1.5,1.5 0 0,1 4,7.5A1.5,1.5 0 0,1 2.5,6A1.5,1.5 0 0,1 4,4.5M4,10.5A1.5,1.5 0 0,1 5.5,12A1.5,1.5 0 0,1 4,13.5A1.5,1.5 0 0,1 2.5,12A1.5,1.5 0 0,1 4,10.5M7,19V17H21V19H7M4,16.5A1.5,1.5 0 0,1 5.5,18A1.5,1.5 0 0,1 4,19.5A1.5,1.5 0 0,1 2.5,18A1.5,1.5 0 0,1 4,16.5Z"/></svg></span><span class="cshow-tab-text"><b>Interactive</b><small>Filters for every tile</small></span></button>
        <button class="cshow-tab" type="button" role="tab" id="cshow-tab-multiqc" aria-controls="cshow-multiqc" aria-selected="false" tabindex="-1" style="--c-accent: var(--mqc-ink);"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.46,11.53A7.53,7.53 0 0,1 11.52,4.5V0.09A11.98,11.98 0 0,0 0.06,11.53ZM11.5,19.6A7.53,7.53 0 0,1 4.46,12.54H0.06A11.98,11.98 0 0,0 11.5,24ZM12.53,4.5A7.53,7.53 0 0,1 19.57,11.56H24A11.98,11.98 0 0,0 12.53,0.09ZM24,19.6A7.53,7.53 0 0,1 16.93,12.54H12.53A11.98,11.98 0 0,0 24,24Z"/></svg></span><span class="cshow-tab-text"><b>MultiQC</b><small>Your QC report, live</small></span></button>
        <button class="cshow-tab" type="button" role="tab" id="cshow-tab-map" aria-controls="cshow-map" aria-selected="false" tabindex="-1" style="--c-accent: var(--depictio-violet);"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12,11.5A2.5,2.5 0 0,1 9.5,9A2.5,2.5 0 0,1 12,6.5A2.5,2.5 0 0,1 14.5,9A2.5,2.5 0 0,1 12,11.5M12,2A7,7 0 0,0 5,9C5,14.25 12,22 12,22C12,22 19,14.25 19,9A7,7 0 0,0 12,2Z"/></svg></span><span class="cshow-tab-text"><b>Map</b><small>Samples on a map</small></span></button>
        <button class="cshow-tab" type="button" role="tab" id="cshow-tab-genome" aria-controls="cshow-genome" aria-selected="false" tabindex="-1" style="--c-accent: #0b7285;"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4 2h2v2c0 1.44.68 2.61 1.88 3.78.86.83 2.01 1.63 3.21 2.42l-1.83 1.19C8.27 10.72 7.31 10 6.5 9.21 5.07 7.82 4 6.1 4 4zm14 0h2v2c0 2.1-1.07 3.82-2.5 5.21-1.41 1.38-3.21 2.52-4.96 3.63-1.75 1.12-3.45 2.21-4.66 3.38C6.68 17.39 6 18.56 6 20v2H4v-2c0-2.1 1.07-3.82 2.5-5.21 1.41-1.38 3.21-2.52 4.96-3.63 1.75-1.12 3.45-2.21 4.66-3.38C17.32 6.61 18 5.44 18 4zm-3.26 10.61c.99.67 1.95 1.39 2.76 2.18C18.93 16.18 20 17.9 20 20v2h-2v-2c0-1.44-.68-2.61-1.88-3.78-.86-.83-2.01-1.63-3.21-2.42zM7 3h10v1l-.06.5H7.06L7 4zm.68 3h8.64c-.24.34-.52.69-.9 1.06l-.51.44H9.07l-.49-.44c-.38-.37-.66-.72-.9-1.06m1.41 10.5h5.84l.49.44c.38.37.66.72.9 1.06H7.68c.24-.34.52-.69.9-1.06zm-2.03 3h9.88l.06.5v1H7v-1z"/></svg></span><span class="cshow-tab-text"><b>Genome browser</b><small>Tracks next to the dashboard</small></span></button>
        <button class="cshow-tab" type="button" role="tab" id="cshow-tab-text" aria-controls="cshow-text" aria-selected="false" tabindex="-1" style="--c-accent: #e91e63;"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M10 19.11L12.11 17H7v-2h7v.12L16.12 13H7v-2h10v1.12l1.24-1.23c.48-.48 1.11-.75 1.8-.75c.33 0 .66.07.96.19V5a2 2 0 0 0-2-2H5c-1.11 0-2 .89-2 2v14a2 2 0 0 0 2 2h5zM7 7h10v2H7zm14.7 7.35l-1 1l-2.05-2.05l1-1a.55.55 0 0 1 .77 0l1.28 1.28c.21.21.21.56 0 .77M12 19.94l6.06-6.06l2.05 2.05L14.06 22H12z"/></svg></span><span class="cshow-tab-text"><b>Text</b><small>Notes for the reader</small></span></button>
        <button class="cshow-tab" type="button" role="tab" id="cshow-tab-image" aria-controls="cshow-image" aria-selected="false" tabindex="-1" style="--c-accent: var(--depictio-pink);"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M22,16V4A2,2 0 0,0 20,2H8A2,2 0 0,0 6,4V16A2,2 0 0,0 8,18H20A2,2 0 0,0 22,16M11,12L13.03,14.71L16,11L20,16H8M2,6V20A2,2 0 0,0 4,22H18V20H4V6"/></svg></span><span class="cshow-tab-text"><b>Image</b><small>Galleries from S3</small></span></button>
      </div>
      <div class="cshow-panel" role="tabpanel" id="cshow-figure" aria-labelledby="cshow-tab-figure" tabindex="0" style="--c-accent: var(--depictio-purple);">
        <h3 class="cshow-heading"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.45,15.18L22,7.31V19L22,21H2V3H4V15.54L9.5,6L16,9.78L20.24,2.45L21.97,3.45L16.74,12.5L10.23,8.75L4.31,19H6.57L10.96,11.44L17.45,15.18Z"/></svg></span>Figure</h3>
        <div class="cshow-examples" role="group" aria-label="Figure examples">
          <span class="cshow-exgroup"><b>Distribution</b><button class="cshow-ex" type="button" aria-pressed="true" data-ex="0">Scatter + marginals</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="1">Violin</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="2">Box</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="3">Dots + thresholds</button></span>
          <span class="cshow-exgroup"><b>Lines &amp; points</b><button class="cshow-ex" type="button" aria-pressed="false" data-ex="4">Annotated lines</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="5">Profile</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="6">Shaded bands</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="7">MA scatter</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="8">Genome scatter</button></span>
          <span class="cshow-exgroup"><b>Matrix</b><button class="cshow-ex" type="button" aria-pressed="false" data-ex="9">Heatmap</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="10">Annotated grid</button></span>
          <span class="cshow-exgroup"><b>Composition</b><button class="cshow-ex" type="button" aria-pressed="false" data-ex="11">Stacked bars</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="12">Grouped bars</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="13">Score breakdown</button></span>
          <span class="cshow-exgroup"><b>Layout</b><button class="cshow-ex" type="button" aria-pressed="false" data-ex="14">Shared axis</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="15">Facets</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="16">Genome-wide</button></span>
        </div>
        <div class="cshow-stage">
          <figure class="cshow-shot" data-ex="0" data-live-src="images/landing/live/fig_scatter">
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_scatter_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Body mass against flipper length, with marginal distributions" aria-label="Body mass against flipper length, with marginal distributions, open full size"><img src="images/landing/live/poster/fig_scatter_light.webp" alt="A penguin scatter of body mass against flipper length with box and violin marginals" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_scatter_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Body mass against flipper length, with marginal distributions" aria-label="Body mass against flipper length, with marginal distributions, open full size"><img src="images/landing/live/poster/fig_scatter_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="1" data-live-src="images/landing/live/fig_violin" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_violin_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Body mass distribution by species" aria-label="Body mass distribution by species, open full size"><img src="images/landing/live/poster/fig_violin_light.webp" alt="Violin plots of penguin body mass by species" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_violin_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Body mass distribution by species" aria-label="Body mass distribution by species, open full size"><img src="images/landing/live/poster/fig_violin_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="2" data-live-src="images/landing/live/fig_box" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_box_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Bill length by species and sex" aria-label="Bill length by species and sex, open full size"><img src="images/landing/live/poster/fig_box_light.webp" alt="Box plots of penguin bill length by species and sex" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_box_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Bill length by species and sex" aria-label="Bill length by species and sex, open full size"><img src="images/landing/live/poster/fig_box_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="3" data-live-src="images/landing/live/fig_dot_bands" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_dot_bands_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Unique mapping and duplication per sample, nf-core/rnavar" aria-label="Unique mapping and duplication per sample, nf-core/rnavar, open full size"><img src="images/landing/live/poster/fig_dot_bands_light.webp" alt="Two dot panels per sample, unique mapping and duplication, with warning bands shaded" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_dot_bands_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Unique mapping and duplication per sample, nf-core/rnavar" aria-label="Unique mapping and duplication per sample, nf-core/rnavar, open full size"><img src="images/landing/live/poster/fig_dot_bands_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="4" data-live-src="images/landing/live/fig_annotated" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_annotated_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Fragment length distribution with nucleosome bands, nf-core/atacseq" aria-label="Fragment length distribution with nucleosome bands, nf-core/atacseq, open full size"><img src="images/landing/live/poster/fig_annotated_light.webp" alt="Fragment length curves per library with shaded nucleosome-free and mono-nucleosome bands" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_annotated_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Fragment length distribution with nucleosome bands, nf-core/atacseq" aria-label="Fragment length distribution with nucleosome bands, nf-core/atacseq, open full size"><img src="images/landing/live/poster/fig_annotated_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="5" data-live-src="images/landing/live/fig_tss" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_tss_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Coverage around transcription start sites, nf-core/atacseq" aria-label="Coverage around transcription start sites, nf-core/atacseq, open full size"><img src="images/landing/live/poster/fig_tss_light.webp" alt="Aggregate coverage profiles per library centred on transcription start sites" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_tss_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Coverage around transcription start sites, nf-core/atacseq" aria-label="Coverage around transcription start sites, nf-core/atacseq, open full size"><img src="images/landing/live/poster/fig_tss_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="6" data-live-src="images/landing/live/fig_bands" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_bands_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Allele fraction per caller, nf-core/sarek" aria-label="Allele fraction per caller, nf-core/sarek, open full size"><img src="images/landing/live/poster/fig_bands_light.webp" alt="Allele fraction density per caller with the heterozygous and homozygous bands shaded" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_bands_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Allele fraction per caller, nf-core/sarek" aria-label="Allele fraction per caller, nf-core/sarek, open full size"><img src="images/landing/live/poster/fig_bands_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="7" data-live-src="images/landing/live/fig_ma" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_ma_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Run against run, difference over mean, nf-core/quantms" aria-label="Run against run, difference over mean, nf-core/quantms, open full size"><img src="images/landing/live/poster/fig_ma_light.webp" alt="A scatter of the difference between two runs against their mean, with a twofold band" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_ma_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Run against run, difference over mean, nf-core/quantms" aria-label="Run against run, difference over mean, nf-core/quantms, open full size"><img src="images/landing/live/poster/fig_ma_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="8" data-live-src="images/landing/live/fig_loh" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_loh_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Tumour allele fraction at the normal&#x27;s heterozygous sites, nf-core/sarek" aria-label="Tumour allele fraction at the normal&#x27;s heterozygous sites, nf-core/sarek, open full size"><img src="images/landing/live/poster/fig_loh_light.webp" alt="Allele fraction along the genome, coloured as balanced, imbalanced or LOH-like" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_loh_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Tumour allele fraction at the normal&#x27;s heterozygous sites, nf-core/sarek" aria-label="Tumour allele fraction at the normal&#x27;s heterozygous sites, nf-core/sarek, open full size"><img src="images/landing/live/poster/fig_loh_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="9" data-live-src="images/landing/live/fig_heatmap" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_heatmap_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Share of the signal per chromosome over time, nf-core/nascent" aria-label="Share of the signal per chromosome over time, nf-core/nascent, open full size"><img src="images/landing/live/poster/fig_heatmap_light.webp" alt="A diverging heatmap of the log2 share of signal per chromosome at each time point" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_heatmap_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Share of the signal per chromosome over time, nf-core/nascent" aria-label="Share of the signal per chromosome over time, nf-core/nascent, open full size"><img src="images/landing/live/poster/fig_heatmap_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="10" data-live-src="images/landing/live/fig_matrix" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_matrix_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Structural variant types by size class, nf-core/sarek" aria-label="Structural variant types by size class, nf-core/sarek, open full size"><img src="images/landing/live/poster/fig_matrix_light.webp" alt="A heatmap of structural variant types by size class with counts in the cells" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_matrix_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Structural variant types by size class, nf-core/sarek" aria-label="Structural variant types by size class, nf-core/sarek, open full size"><img src="images/landing/live/poster/fig_matrix_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="11" data-live-src="images/landing/live/fig_stacked" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_stacked_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Phylum composition per habitat, nf-core/ampliseq" aria-label="Phylum composition per habitat, nf-core/ampliseq, open full size"><img src="images/landing/live/poster/fig_stacked_light.webp" alt="Stacked bars of phylum composition per habitat" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_stacked_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Phylum composition per habitat, nf-core/ampliseq" aria-label="Phylum composition per habitat, nf-core/ampliseq, open full size"><img src="images/landing/live/poster/fig_stacked_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="12" data-live-src="images/landing/live/fig_grouped" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_grouped_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Substitution spectrum per caller, nf-core/sarek" aria-label="Substitution spectrum per caller, nf-core/sarek, open full size"><img src="images/landing/live/poster/fig_grouped_light.webp" alt="Grouped bars of the six substitution classes for each variant caller" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_grouped_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Substitution spectrum per caller, nf-core/sarek" aria-label="Substitution spectrum per caller, nf-core/sarek, open full size"><img src="images/landing/live/poster/fig_grouped_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="13" data-live-src="images/landing/live/fig_score_parts" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_score_parts_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Rank score parts of the 20 best variants, nf-core/raredisease" aria-label="Rank score parts of the 20 best variants, nf-core/raredisease, open full size"><img src="images/landing/live/poster/fig_score_parts_light.webp" alt="Horizontal stacked bars splitting each variant&#x27;s rank score into its parts" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_score_parts_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Rank score parts of the 20 best variants, nf-core/raredisease" aria-label="Rank score parts of the 20 best variants, nf-core/raredisease, open full size"><img src="images/landing/live/poster/fig_score_parts_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="14" data-live-src="images/landing/live/fig_subplots" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_subplots_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Differences and missing bases per consensus genome, nf-core/viralrecon" aria-label="Differences and missing bases per consensus genome, nf-core/viralrecon, open full size"><img src="images/landing/live/poster/fig_subplots_light.webp" alt="Two stacked panels sharing the sample axis: Nextclade differences and missing bases" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_subplots_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Differences and missing bases per consensus genome, nf-core/viralrecon" aria-label="Differences and missing bases per consensus genome, nf-core/viralrecon, open full size"><img src="images/landing/live/poster/fig_subplots_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="15" data-live-src="images/landing/live/fig_facets" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_facets_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Transcript usage per library for chosen genes, nf-core/nanoseq" aria-label="Transcript usage per library for chosen genes, nf-core/nanoseq, open full size"><img src="images/landing/live/poster/fig_facets_light.webp" alt="A grid of stacked bar panels, one per gene, of transcript usage per library" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_facets_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Transcript usage per library for chosen genes, nf-core/nanoseq" aria-label="Transcript usage per library for chosen genes, nf-core/nanoseq, open full size"><img src="images/landing/live/poster/fig_facets_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="16" data-live-src="images/landing/live/fig_genome" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/fig_genome_light.webp" data-type="image" data-gallery="cshow-figure-light" data-title="Gains and losses along the genome, nf-core/sarek" aria-label="Gains and losses along the genome, nf-core/sarek, open full size"><img src="images/landing/live/poster/fig_genome_light.webp" alt="Copy-number log ratios along the genome, one panel per sample, chromosomes shaded" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/fig_genome_dark.webp" data-type="image" data-gallery="cshow-figure-dark" data-title="Gains and losses along the genome, nf-core/sarek" aria-label="Gains and losses along the genome, nf-core/sarek, open full size"><img src="images/landing/live/poster/fig_genome_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
        </div>
        <ul class="cshow-points"><li>Scatter, bar, line, histogram, box and ComplexHeatmap from the editor</li><li>Code mode takes any Plotly Express call</li><li>A click or a lasso on a scatter filters the dashboard</li></ul>
        <a class="cshow-docs" href="features/components/#figure-components">Figure docs &rarr;</a>
      </div>
      <div class="cshow-panel" role="tabpanel" id="cshow-advanced_viz" aria-labelledby="cshow-tab-advanced_viz" tabindex="0" style="--c-accent: #d6336c;">
        <h3 class="cshow-heading"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 2h2v18h18v2H2zm12 12.5L12 18H7.94l-2.02-3.5L7.94 11H12zm.08-8L12.06 10H8L6 6.5L8 3h4.06zm7.17 4L19.23 14h-4.04l-2.02-3.5L15.19 7h4.04z"/></svg></span>Advanced viz</h3>
        <div class="cshow-examples" role="group" aria-label="Advanced viz examples">
          <span class="cshow-exgroup"><b>Matrix</b><button class="cshow-ex" type="button" aria-pressed="true" data-ex="0">Annotated heatmap</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="1">UpSet</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="2">Oncoplot</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="3">Signal matrix</button></span>
          <span class="cshow-exgroup"><b>Genome</b><button class="cshow-ex" type="button" aria-pressed="false" data-ex="4">Coverage + annotation</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="5">Copy number</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="6">Chord</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="7">Ideogram</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="8">Sashimi</button></span>
          <span class="cshow-exgroup"><b>Protein</b><button class="cshow-ex" type="button" aria-pressed="false" data-ex="9">Lollipop</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="10">Fusion structure</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="11">HMM logo</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="12">Alignment</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="13">3D structure</button></span>
          <span class="cshow-exgroup"><b>Statistics</b><button class="cshow-ex" type="button" aria-pressed="false" data-ex="14">Volcano</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="15">Manhattan</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="16">Ranked</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="17">Dot plot</button></span>
          <span class="cshow-exgroup"><b>Hierarchy &amp; flow</b><button class="cshow-ex" type="button" aria-pressed="false" data-ex="18">Sunburst</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="19">Sankey</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="20">Stacked bar</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="21">Rarefaction</button></span>
        </div>
        <div class="cshow-stage">
          <figure class="cshow-shot" data-ex="0" data-live-src="images/landing/live/viz_heatmap">
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_heatmap_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Phylum abundance, clustered, with taxon and sample annotations, nf-core/ampliseq" aria-label="Phylum abundance, clustered, with taxon and sample annotations, nf-core/ampliseq, open full size"><img src="images/landing/live/poster/viz_heatmap_light.webp" alt="A clustered heatmap of phylum abundance with a kingdom annotation on the rows and sample metadata on the columns" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_heatmap_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Phylum abundance, clustered, with taxon and sample annotations, nf-core/ampliseq" aria-label="Phylum abundance, clustered, with taxon and sample annotations, nf-core/ampliseq, open full size"><img src="images/landing/live/poster/viz_heatmap_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="1" data-live-src="images/landing/live/viz_upset" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_upset_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Taxa shared between habitats, nf-core/ampliseq" aria-label="Taxa shared between habitats, nf-core/ampliseq, open full size"><img src="images/landing/live/poster/viz_upset_light.webp" alt="An UpSet plot of taxa shared between habitats, set bars coloured by habitat, with a kingdom annotation on top" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_upset_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Taxa shared between habitats, nf-core/ampliseq" aria-label="Taxa shared between habitats, nf-core/ampliseq, open full size"><img src="images/landing/live/poster/viz_upset_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="2" hidden data-live-src="images/landing/live/viz_oncoplot" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_oncoplot_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Mutations per sample and gene, nf-core/viralrecon" aria-label="Mutations per sample and gene, nf-core/viralrecon, open full size"><img src="images/landing/live/poster/viz_oncoplot_light.webp" alt="An oncoplot of samples by genes with marginal bar charts" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_oncoplot_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Mutations per sample and gene, nf-core/viralrecon" aria-label="Mutations per sample and gene, nf-core/viralrecon, open full size"><img src="images/landing/live/poster/viz_oncoplot_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="3" hidden data-live-src="images/landing/live/viz_signal" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_signal_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Fragment pile-up around SEACR summits, nf-core/cutandrun" aria-label="Fragment pile-up around SEACR summits, nf-core/cutandrun, open full size"><img src="images/landing/live/poster/viz_signal_light.webp" alt="Heatmaps of fragment pile-up per library with a summary profile on top" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_signal_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Fragment pile-up around SEACR summits, nf-core/cutandrun" aria-label="Fragment pile-up around SEACR summits, nf-core/cutandrun, open full size"><img src="images/landing/live/poster/viz_signal_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="4" hidden data-live-src="images/landing/live/viz_coverage" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_coverage_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Depth per amplicon over the SARS-CoV-2 genes, nf-core/viralrecon" aria-label="Depth per amplicon over the SARS-CoV-2 genes, nf-core/viralrecon, open full size"><img src="images/landing/live/poster/viz_coverage_light.webp" alt="Sequencing depth along the viral genome with a gene annotation track" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_coverage_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Depth per amplicon over the SARS-CoV-2 genes, nf-core/viralrecon" aria-label="Depth per amplicon over the SARS-CoV-2 genes, nf-core/viralrecon, open full size"><img src="images/landing/live/poster/viz_coverage_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="5" hidden data-live-src="images/landing/live/viz_cnv" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_cnv_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Copy-number profile of one sample, nf-core/sarek" aria-label="Copy-number profile of one sample, nf-core/sarek, open full size"><img src="images/landing/live/poster/viz_cnv_light.webp" alt="Log ratios along the genome with segments coloured as gain, loss or neutral" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_cnv_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Copy-number profile of one sample, nf-core/sarek" aria-label="Copy-number profile of one sample, nf-core/sarek, open full size"><img src="images/landing/live/poster/viz_cnv_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="6" hidden data-live-src="images/landing/live/viz_chord" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_chord_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Structural variants across the genome, nf-core/oncoanalyser" aria-label="Structural variants across the genome, nf-core/oncoanalyser, open full size"><img src="images/landing/live/poster/viz_chord_light.webp" alt="A circular genome with chords joining the two ends of each structural variant" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_chord_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Structural variants across the genome, nf-core/oncoanalyser" aria-label="Structural variants across the genome, nf-core/oncoanalyser, open full size"><img src="images/landing/live/poster/viz_chord_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="7" hidden data-live-src="images/landing/live/viz_ideogram" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_ideogram_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Structural variants on the karyotype, nf-core/sarek" aria-label="Structural variants on the karyotype, nf-core/sarek, open full size"><img src="images/landing/live/poster/viz_ideogram_light.webp" alt="Chromosome ideograms with structural variants marked along them" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_ideogram_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Structural variants on the karyotype, nf-core/sarek" aria-label="Structural variants on the karyotype, nf-core/sarek, open full size"><img src="images/landing/live/poster/viz_ideogram_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="8" hidden>
            <a class="glightbox cshow-light" href="images/guides/advanced-visualizations/sashimi_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Splice junctions over a gene, GenomeSpy sashimi view" aria-label="Splice junctions over a gene, GenomeSpy sashimi view, open full size"><img src="images/guides/advanced-visualizations/sashimi_light.webp" alt="Read coverage with arcs for splice junctions over a gene model" width="1450" height="836" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/guides/advanced-visualizations/sashimi_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Splice junctions over a gene, GenomeSpy sashimi view" aria-label="Splice junctions over a gene, GenomeSpy sashimi view, open full size"><img src="images/guides/advanced-visualizations/sashimi_dark.webp" alt="" width="1450" height="836" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="9" hidden data-live-src="images/landing/live/viz_lollipop" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_lollipop_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Coding variants along the protein, nf-core/sarek" aria-label="Coding variants along the protein, nf-core/sarek, open full size"><img src="images/landing/live/poster/viz_lollipop_light.webp" alt="Lollipop plot of coding variants along the protein, coloured by impact" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_lollipop_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Coding variants along the protein, nf-core/sarek" aria-label="Coding variants along the protein, nf-core/sarek, open full size"><img src="images/landing/live/poster/viz_lollipop_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="10" hidden data-live-src="images/landing/live/viz_fusion" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_fusion_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Kept and lost exons per fusion, nf-core/oncoanalyser" aria-label="Kept and lost exons per fusion, nf-core/oncoanalyser, open full size"><img src="images/landing/live/poster/viz_fusion_light.webp" alt="Exon maps of each fusion partner, kept exons highlighted" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_fusion_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Kept and lost exons per fusion, nf-core/oncoanalyser" aria-label="Kept and lost exons per fusion, nf-core/oncoanalyser, open full size"><img src="images/landing/live/poster/viz_fusion_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="11" hidden data-live-src="images/landing/live/viz_hmm_logo" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_hmm_logo_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Profile HMM logo of a protein family, nf-core/proteinfamilies" aria-label="Profile HMM logo of a protein family, nf-core/proteinfamilies, open full size"><img src="images/landing/live/poster/viz_hmm_logo_light.webp" alt="A sequence logo of a profile HMM, letter height by conservation" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_hmm_logo_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Profile HMM logo of a protein family, nf-core/proteinfamilies" aria-label="Profile HMM logo of a protein family, nf-core/proteinfamilies, open full size"><img src="images/landing/live/poster/viz_hmm_logo_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="12" hidden data-live-src="images/landing/live/viz_msa" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_msa_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Family alignment, nf-core/proteinfamilies" aria-label="Family alignment, nf-core/proteinfamilies, open full size"><img src="images/landing/live/poster/viz_msa_light.webp" alt="A multiple sequence alignment of a protein family, residues coloured" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_msa_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Family alignment, nf-core/proteinfamilies" aria-label="Family alignment, nf-core/proteinfamilies, open full size"><img src="images/landing/live/poster/viz_msa_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="13" hidden>
            <a class="glightbox cshow-light" href="images/landing/components/viz_structure_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Coding variants on the predicted protein structure, nf-core/sarek" aria-label="Coding variants on the predicted protein structure, nf-core/sarek, open full size"><img src="images/landing/components/viz_structure_light.webp" alt="Coding variants mapped onto a predicted 3D protein structure" width="1184" height="1242" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/components/viz_structure_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Coding variants on the predicted protein structure, nf-core/sarek" aria-label="Coding variants on the predicted protein structure, nf-core/sarek, open full size"><img src="images/landing/components/viz_structure_dark.webp" alt="" width="1184" height="1242" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="14" hidden data-live-src="images/landing/live/viz_volcano" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_volcano_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Translation effect against significance, nf-core/riboseq" aria-label="Translation effect against significance, nf-core/riboseq, open full size"><img src="images/landing/live/poster/viz_volcano_light.webp" alt="A volcano plot of translation effects with labelled genes" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_volcano_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Translation effect against significance, nf-core/riboseq" aria-label="Translation effect against significance, nf-core/riboseq, open full size"><img src="images/landing/live/poster/viz_volcano_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="15" hidden data-live-src="images/landing/live/viz_manhattan" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_manhattan_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="MACS2 peak significance along the genome, nf-core/cutandrun" aria-label="MACS2 peak significance along the genome, nf-core/cutandrun, open full size"><img src="images/landing/live/poster/viz_manhattan_light.webp" alt="A Manhattan plot of peak significance coloured by chromosome" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_manhattan_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="MACS2 peak significance along the genome, nf-core/cutandrun" aria-label="MACS2 peak significance along the genome, nf-core/cutandrun, open full size"><img src="images/landing/live/poster/viz_manhattan_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="16" data-live-src="images/landing/live/viz_ranked" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_ranked_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Top candidate variants with their details, nf-core/raredisease" aria-label="Top candidate variants with their details, nf-core/raredisease, open full size"><img src="images/landing/live/poster/viz_ranked_light.webp" alt="A ranked table of candidate variants with model, impact and score bars; each row opens its annotation details" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_ranked_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Top candidate variants with their details, nf-core/raredisease" aria-label="Top candidate variants with their details, nf-core/raredisease, open full size"><img src="images/landing/live/poster/viz_ranked_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="17" hidden data-live-src="images/landing/live/viz_dotplot" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_dotplot_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Read support per fusion and caller, nf-core/rnafusion" aria-label="Read support per fusion and caller, nf-core/rnafusion, open full size"><img src="images/landing/live/poster/viz_dotplot_light.webp" alt="A dot plot of fusions by caller, dot size and colour by read support" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_dotplot_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Read support per fusion and caller, nf-core/rnafusion" aria-label="Read support per fusion and caller, nf-core/rnafusion, open full size"><img src="images/landing/live/poster/viz_dotplot_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="18" data-live-src="images/landing/live/viz_sunburst" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_sunburst_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Taxonomic hierarchy, TREC 2024 marine metabarcoding (nf-core/ampliseq)" aria-label="Taxonomic hierarchy, TREC 2024 marine metabarcoding (nf-core/ampliseq), open full size"><img src="images/landing/live/poster/viz_sunburst_light.webp" alt="A sunburst of relative abundance from kingdom to phylum to class" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_sunburst_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Taxonomic hierarchy, TREC 2024 marine metabarcoding (nf-core/ampliseq)" aria-label="Taxonomic hierarchy, TREC 2024 marine metabarcoding (nf-core/ampliseq), open full size"><img src="images/landing/live/poster/viz_sunburst_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="19" data-live-src="images/landing/live/viz_sankey" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_sankey_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Taxonomic flow, TREC 2024 marine metabarcoding (nf-core/ampliseq)" aria-label="Taxonomic flow, TREC 2024 marine metabarcoding (nf-core/ampliseq), open full size"><img src="images/landing/live/poster/viz_sankey_light.webp" alt="A Sankey diagram of relative abundance flowing from kingdom to phylum to class" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_sankey_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Taxonomic flow, TREC 2024 marine metabarcoding (nf-core/ampliseq)" aria-label="Taxonomic flow, TREC 2024 marine metabarcoding (nf-core/ampliseq), open full size"><img src="images/landing/live/poster/viz_sankey_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="20" data-live-src="images/landing/live/viz_stacked" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_stacked_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Composition per sample, with a locality strip, TREC 2024 marine metabarcoding (nf-core/ampliseq)" aria-label="Composition per sample, with a locality strip, TREC 2024 marine metabarcoding (nf-core/ampliseq), open full size"><img src="images/landing/live/poster/viz_stacked_light.webp" alt="Stacked relative abundance of the top phyla in 85 samples, with a locality strip on top" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_stacked_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Composition per sample, with a locality strip, TREC 2024 marine metabarcoding (nf-core/ampliseq)" aria-label="Composition per sample, with a locality strip, TREC 2024 marine metabarcoding (nf-core/ampliseq), open full size"><img src="images/landing/live/poster/viz_stacked_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="21" data-live-src="images/landing/live/viz_rarefaction" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/viz_rarefaction_light.webp" data-type="image" data-gallery="cshow-advanced_viz-light" data-title="Rarefaction curves per habitat, nf-core/ampliseq" aria-label="Rarefaction curves per habitat, nf-core/ampliseq, open full size"><img src="images/landing/live/poster/viz_rarefaction_light.webp" alt="Alpha rarefaction curves per habitat" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/viz_rarefaction_dark.webp" data-type="image" data-gallery="cshow-advanced_viz-dark" data-title="Rarefaction curves per habitat, nf-core/ampliseq" aria-label="Rarefaction curves per habitat, nf-core/ampliseq, open full size"><img src="images/landing/live/poster/viz_rarefaction_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
        </div>
        <ul class="cshow-points"><li>{{ stats.viz }} visualizations: volcano, oncoplot, sunburst, genome tracks, 3D structures and more</li><li>Each comes with its own controls; some switch between views</li></ul>
        <a class="cshow-docs" href="features/advanced-visualizations/">Advanced viz docs &rarr;</a>
      </div>
      <div class="cshow-panel" role="tabpanel" id="cshow-card" aria-labelledby="cshow-tab-card" tabindex="0" style="--c-accent: var(--depictio-teal);">
        <h3 class="cshow-heading"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M5,3A2,2 0 0,0 3,5V19A2,2 0 0,0 5,21H19A2,2 0 0,0 21,19V5A2,2 0 0,0 19,3H5M7,7H17V9H7V7M7,11H14V13H7V11M7,15H17V17H7V15Z"/></svg></span>Card</h3>
        <div class="cshow-examples" role="group" aria-label="Card examples">
          <button class="cshow-ex" type="button" aria-pressed="true" data-ex="0">Overview styles</button>
        </div>
        <div class="cshow-stage">
          <figure class="cshow-shot" data-ex="0" data-live-grid="images/landing/live/kpi_threshold images/landing/live/kpi_box images/landing/live/kpi_coverage images/landing/live/kpi_top_n images/landing/live/kpi_composition images/landing/live/kpi_gauge images/landing/live/kpi_donut images/landing/live/kpi_histogram" data-live-layout="cols-4">
            <a class="glightbox cshow-light" href="images/landing/live/poster/card_kpi_light.webp" data-type="image" data-gallery="cshow-card-light" data-title="Eight card styles from nf-core overview tabs" aria-label="Eight card styles from nf-core overview tabs, open full size"><img src="images/landing/live/poster/card_kpi_light.webp" alt="Eight metric cards, each with a different secondary view: threshold, box plot, coverage, top N, composition, gauge, donut and histogram" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/card_kpi_dark.webp" data-type="image" data-gallery="cshow-card-dark" data-title="Eight card styles from nf-core overview tabs" aria-label="Eight card styles from nf-core overview tabs, open full size"><img src="images/landing/live/poster/card_kpi_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
        </div>
        <ul class="cshow-points"><li>One metric per card: count, sum, average, median, unique values and more</li><li>A secondary view shows its shape: donut, box plot, sparkline, histogram, gauge</li><li>Follows every filter on the dashboard</li></ul>
        <a class="cshow-docs" href="features/components/#card-components">Card docs &rarr;</a>
      </div>
      <div class="cshow-panel" role="tabpanel" id="cshow-table" aria-labelledby="cshow-tab-table" tabindex="0" style="--c-accent: var(--depictio-blue);">
        <h3 class="cshow-heading"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M5,4H19A2,2 0 0,1 21,6V18A2,2 0 0,1 19,20H5A2,2 0 0,1 3,18V6A2,2 0 0,1 5,4M5,8V12H11V8H5M13,8V12H19V8H13M5,14V18H11V14H5M13,14V18H19V14H13Z"/></svg></span>Table</h3>
        <div class="cshow-examples" role="group" aria-label="Table examples">
          <button class="cshow-ex" type="button" aria-pressed="true" data-ex="0">Abundance</button>
        </div>
        <div class="cshow-stage">
          <figure class="cshow-shot" data-ex="0">
            <a class="glightbox cshow-light" href="images/landing/components/table_abundance_light.webp" data-type="image" data-gallery="cshow-table-light" data-title="Relative abundance per sample and phylum, nf-core/ampliseq" aria-label="Table: Abundance, open full size"><img src="images/landing/components/table_abundance_light.webp" alt="A table of relative abundance per sample and phylum" width="1600" height="831" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/components/table_abundance_dark.webp" data-type="image" data-gallery="cshow-table-dark" data-title="Relative abundance per sample and phylum, nf-core/ampliseq" aria-label="Table: Abundance, open full size"><img src="images/landing/components/table_abundance_dark.webp" alt="" width="1600" height="831" loading="lazy" decoding="async"></a>
          </figure>
        </div>
        <ul class="cshow-points"><li>AG Grid with server-side paging, so large tables stay fast</li><li>Sort and filter by column, export to CSV</li><li>Selecting rows filters the dashboard</li></ul>
        <a class="cshow-docs" href="features/components/#table-components">Table docs &rarr;</a>
      </div>
      <div class="cshow-panel" role="tabpanel" id="cshow-interactive" aria-labelledby="cshow-tab-interactive" tabindex="0" style="--c-accent: var(--depictio-green);">
        <h3 class="cshow-heading"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7,5H21V7H7V5M7,13V11H21V13H7M4,4.5A1.5,1.5 0 0,1 5.5,6A1.5,1.5 0 0,1 4,7.5A1.5,1.5 0 0,1 2.5,6A1.5,1.5 0 0,1 4,4.5M4,10.5A1.5,1.5 0 0,1 5.5,12A1.5,1.5 0 0,1 4,13.5A1.5,1.5 0 0,1 2.5,12A1.5,1.5 0 0,1 4,10.5M7,19V17H21V19H7M4,16.5A1.5,1.5 0 0,1 5.5,18A1.5,1.5 0 0,1 4,19.5A1.5,1.5 0 0,1 2.5,18A1.5,1.5 0 0,1 4,16.5Z"/></svg></span>Interactive</h3>
        <div class="cshow-examples" role="group" aria-label="Interactive examples">
          <button class="cshow-ex" type="button" aria-pressed="true" data-ex="0">Linked filters</button>
          <button class="cshow-ex" type="button" aria-pressed="false" data-ex="1">Filters in action</button>
          <button class="cshow-ex" type="button" aria-pressed="false" data-ex="2">Filter panel</button>
        </div>
        <div class="cshow-stage">
          <figure class="cshow-shot" data-ex="0" data-live-linked="images/landing/live/link_season images/landing/live/link_species" data-live-views="images/landing/live/link_mix images/landing/live/link_mass images/landing/live/link_trend images/landing/live/link_sex images/landing/live/link_scatter" data-live-all="3" data-live-seasons="2007-2009">
            <a class="glightbox cshow-light" href="images/landing/live/poster/int_linked_light.webp" data-type="image" data-gallery="cshow-interactive-light" data-title="Species and season filters driving four cards and a scatter, Palmer penguins" aria-label="Species and season filters driving four cards and a scatter, Palmer penguins, open full size"><img src="images/landing/live/poster/int_linked_light.webp" alt="A filter panel with a season range slider and a species multi-select next to four metric cards and a scatter plot" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/int_linked_dark.webp" data-type="image" data-gallery="cshow-interactive-dark" data-title="Species and season filters driving four cards and a scatter, Palmer penguins" aria-label="Species and season filters driving four cards and a scatter, Palmer penguins, open full size"><img src="images/landing/live/poster/int_linked_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="1" data-video="images/landing/components/interactive_filters" hidden>
            <a class="glightbox cshow-light" href="images/landing/components/interactive_filters_light.mp4" data-type="video" data-gallery="cshow-interactive-light" data-title="Filters narrowing a dashboard" aria-label="Filters narrowing a dashboard, open full size"><img src="images/landing/components/interactive_filters_light.webp" alt="Picking species, sex and a season range updates every card of a penguin dashboard" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/components/interactive_filters_dark.mp4" data-type="video" data-gallery="cshow-interactive-dark" data-title="Filters narrowing a dashboard" aria-label="Filters narrowing a dashboard, open full size"><img src="images/landing/components/interactive_filters_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="2" hidden>
            <a class="glightbox cshow-light" href="images/landing/components/interactive_da_light.webp" data-type="image" data-gallery="cshow-interactive-light" data-title="Filter panel: multi-selects and a log-fold-change slider, nf-core/ampliseq" aria-label="Interactive: Filter panel, open full size"><img src="images/landing/components/interactive_da_light.webp" alt="A filter panel with sample filters, contrast, phylum and kingdom selects and a log-fold-change slider" width="656" height="1468" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/components/interactive_da_dark.webp" data-type="image" data-gallery="cshow-interactive-dark" data-title="Filter panel: multi-selects and a log-fold-change slider, nf-core/ampliseq" aria-label="Interactive: Filter panel, open full size"><img src="images/landing/components/interactive_da_dark.webp" alt="" width="656" height="1468" loading="lazy" decoding="async"></a>
          </figure>
        </div>
        <ul class="cshow-points"><li>Range slider, slider, multi-select, date picker, segmented control, text search</li><li>Each filter applies to every linked component</li><li>Grouped in a filter panel at the side of the dashboard</li></ul>
        <a class="cshow-docs" href="features/components/#interactive-components">Interactive docs &rarr;</a>
      </div>
      <div class="cshow-panel" role="tabpanel" id="cshow-multiqc" aria-labelledby="cshow-tab-multiqc" tabindex="0" style="--c-accent: var(--mqc-ink);">
        <h3 class="cshow-heading"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.46,11.53A7.53,7.53 0 0,1 11.52,4.5V0.09A11.98,11.98 0 0,0 0.06,11.53ZM11.5,19.6A7.53,7.53 0 0,1 4.46,12.54H0.06A11.98,11.98 0 0,0 11.5,24ZM12.53,4.5A7.53,7.53 0 0,1 19.57,11.56H24A11.98,11.98 0 0,0 12.53,0.09ZM24,19.6A7.53,7.53 0 0,1 16.93,12.54H12.53A11.98,11.98 0 0,0 24,24Z"/></svg></span>MultiQC</h3>
        <div class="cshow-examples" role="group" aria-label="MultiQC examples">
          <span class="cshow-exgroup"><b>Plots</b><button class="cshow-ex" type="button" aria-pressed="true" data-ex="0">Status heatmap</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="1">Coverage lines</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="2">Insert size</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="3">Stacked bars</button><button class="cshow-ex" type="button" aria-pressed="false" data-ex="4">Variant effects</button></span>
          <span class="cshow-exgroup"><b>Table</b><button class="cshow-ex" type="button" aria-pressed="false" data-ex="5">General stats</button></span>
        </div>
        <div class="cshow-stage">
          <figure class="cshow-shot" data-ex="0" data-live-src="images/landing/live/mqc_fastqc_status">
            <a class="glightbox cshow-light" href="images/landing/live/poster/mqc_fastqc_status_light.webp" data-type="image" data-gallery="cshow-multiqc-light" data-title="FastQC status checks per sample, nf-core/viralrecon" aria-label="FastQC status checks per sample, nf-core/viralrecon, open full size"><img src="images/landing/live/poster/mqc_fastqc_status_light.webp" alt="A heatmap of FastQC pass, warn and fail per module and sample" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/mqc_fastqc_status_dark.webp" data-type="image" data-gallery="cshow-multiqc-dark" data-title="FastQC status checks per sample, nf-core/viralrecon" aria-label="FastQC status checks per sample, nf-core/viralrecon, open full size"><img src="images/landing/live/poster/mqc_fastqc_status_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="1" data-live-src="images/landing/live/mqc_mosdepth" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/mqc_mosdepth_light.webp" data-type="image" data-gallery="cshow-multiqc-light" data-title="Cumulative coverage, mosdepth, nf-core/viralrecon" aria-label="Cumulative coverage, mosdepth, nf-core/viralrecon, open full size"><img src="images/landing/live/poster/mqc_mosdepth_light.webp" alt="Mosdepth cumulative coverage distribution per sample" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/mqc_mosdepth_dark.webp" data-type="image" data-gallery="cshow-multiqc-dark" data-title="Cumulative coverage, mosdepth, nf-core/viralrecon" aria-label="Cumulative coverage, mosdepth, nf-core/viralrecon, open full size"><img src="images/landing/live/poster/mqc_mosdepth_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="2" data-live-src="images/landing/live/mqc_insert_size" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/mqc_insert_size_light.webp" data-type="image" data-gallery="cshow-multiqc-light" data-title="Insert size distribution, samtools, nf-core/sarek" aria-label="Insert size distribution, samtools, nf-core/sarek, open full size"><img src="images/landing/live/poster/mqc_insert_size_light.webp" alt="Insert size curves per sample" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/mqc_insert_size_dark.webp" data-type="image" data-gallery="cshow-multiqc-dark" data-title="Insert size distribution, samtools, nf-core/sarek" aria-label="Insert size distribution, samtools, nf-core/sarek, open full size"><img src="images/landing/live/poster/mqc_insert_size_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="3" data-live-src="images/landing/live/mqc_bcftools" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/mqc_bcftools_light.webp" data-type="image" data-gallery="cshow-multiqc-light" data-title="Variant substitution types, bcftools, nf-core/viralrecon" aria-label="Variant substitution types, bcftools, nf-core/viralrecon, open full size"><img src="images/landing/live/poster/mqc_bcftools_light.webp" alt="Stacked bars of substitution types per sample" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/mqc_bcftools_dark.webp" data-type="image" data-gallery="cshow-multiqc-dark" data-title="Variant substitution types, bcftools, nf-core/viralrecon" aria-label="Variant substitution types, bcftools, nf-core/viralrecon, open full size"><img src="images/landing/live/poster/mqc_bcftools_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="4" data-live-src="images/landing/live/mqc_vep_sift" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/mqc_vep_sift_light.webp" data-type="image" data-gallery="cshow-multiqc-light" data-title="SIFT predictions, VEP, nf-core/sarek" aria-label="SIFT predictions, VEP, nf-core/sarek, open full size"><img src="images/landing/live/poster/mqc_vep_sift_light.webp" alt="Stacked bars of SIFT predictions per variant caller" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/mqc_vep_sift_dark.webp" data-type="image" data-gallery="cshow-multiqc-dark" data-title="SIFT predictions, VEP, nf-core/sarek" aria-label="SIFT predictions, VEP, nf-core/sarek, open full size"><img src="images/landing/live/poster/mqc_vep_sift_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="5" data-live-src="images/landing/live/mqc_general_stats" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/mqc_general_stats_light.webp" data-type="image" data-gallery="cshow-multiqc-light" data-title="MultiQC general statistics, nf-core/viralrecon" aria-label="MultiQC general statistics, nf-core/viralrecon, open full size"><img src="images/landing/live/poster/mqc_general_stats_light.webp" alt="The MultiQC general statistics table" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/mqc_general_stats_dark.webp" data-type="image" data-gallery="cshow-multiqc-dark" data-title="MultiQC general statistics, nf-core/viralrecon" aria-label="MultiQC general statistics, nf-core/viralrecon, open full size"><img src="images/landing/live/poster/mqc_general_stats_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
        </div>
        <ul class="cshow-points"><li>MultiQC plots and the general stats table, inside the dashboard</li><li>Filtered with the rest of the dashboard</li></ul>
        <a class="cshow-docs" href="features/components/#multiqc-components">MultiQC docs &rarr;</a>
      </div>
      <div class="cshow-panel" role="tabpanel" id="cshow-map" aria-labelledby="cshow-tab-map" tabindex="0" style="--c-accent: var(--depictio-violet);">
        <h3 class="cshow-heading"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12,11.5A2.5,2.5 0 0,1 9.5,9A2.5,2.5 0 0,1 12,6.5A2.5,2.5 0 0,1 14.5,9A2.5,2.5 0 0,1 12,11.5M12,2A7,7 0 0,0 5,9C5,14.25 12,22 12,22C12,22 19,14.25 19,9A7,7 0 0,0 12,2Z"/></svg></span>Map</h3>
        <div class="cshow-examples" role="group" aria-label="Map examples">
          <button class="cshow-ex" type="button" aria-pressed="true" data-ex="0">Sampling sites</button>
        </div>
        <div class="cshow-stage">
          <figure class="cshow-shot" data-ex="0" data-live-src="images/landing/live/map_sites">
            <a class="glightbox cshow-light" href="images/landing/live/poster/map_sites_light.webp" data-type="image" data-gallery="cshow-map-light" data-title="Sampling sites coloured by habitat, nf-core/ampliseq" aria-label="Sampling sites coloured by habitat, nf-core/ampliseq, open full size"><img src="images/landing/live/poster/map_sites_light.webp" alt="A map of sampling sites coloured by habitat" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/map_sites_dark.webp" data-type="image" data-gallery="cshow-map-dark" data-title="Sampling sites coloured by habitat, nf-core/ampliseq" aria-label="Sampling sites coloured by habitat, nf-core/ampliseq, open full size"><img src="images/landing/live/poster/map_sites_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
        </div>
        <ul class="cshow-points"><li>Tile maps from latitude and longitude columns, no API key</li><li>A click or a lasso on the sites filters the dashboard</li></ul>
        <a class="cshow-docs" href="features/components/#map-components">Map docs &rarr;</a>
      </div>
      <div class="cshow-panel" role="tabpanel" id="cshow-genome" aria-labelledby="cshow-tab-genome" tabindex="0" style="--c-accent: #0b7285;">
        <h3 class="cshow-heading"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4 2h2v2c0 1.44.68 2.61 1.88 3.78.86.83 2.01 1.63 3.21 2.42l-1.83 1.19C8.27 10.72 7.31 10 6.5 9.21 5.07 7.82 4 6.1 4 4zm14 0h2v2c0 2.1-1.07 3.82-2.5 5.21-1.41 1.38-3.21 2.52-4.96 3.63-1.75 1.12-3.45 2.21-4.66 3.38C6.68 17.39 6 18.56 6 20v2H4v-2c0-2.1 1.07-3.82 2.5-5.21 1.41-1.38 3.21-2.52 4.96-3.63 1.75-1.12 3.45-2.21 4.66-3.38C17.32 6.61 18 5.44 18 4zm-3.26 10.61c.99.67 1.95 1.39 2.76 2.18C18.93 16.18 20 17.9 20 20v2h-2v-2c0-1.44-.68-2.61-1.88-3.78-.86-.83-2.01-1.63-3.21-2.42zM7 3h10v1l-.06.5H7.06L7 4zm.68 3h8.64c-.24.34-.52.69-.9 1.06l-.51.44H9.07l-.49-.44c-.38-.37-.66-.72-.9-1.06m1.41 10.5h5.84l.49.44c.38.37.66.72.9 1.06H7.68c.24-.34.52-.69.9-1.06zm-2.03 3h9.88l.06.5v1H7v-1z"/></svg></span>Genome browser</h3>
        <div class="cshow-examples" role="group" aria-label="Genome browser examples">
          <button class="cshow-ex" type="button" aria-pressed="true" data-ex="0">Tracks</button>
          <button class="cshow-ex" type="button" aria-pressed="false" data-ex="1">Navigator</button>
        </div>
        <div class="cshow-stage">
          <figure class="cshow-shot" data-ex="0">
            <a class="glightbox cshow-light" href="images/landing/components/genome_browser_light.webp" data-type="image" data-gallery="cshow-genome-light" data-title="Signal, peaks and annotations of a ChIP-seq run in the embedded genome browser, nf-core/chipseq" aria-label="Signal, peaks and annotations of a ChIP-seq run in the embedded genome browser, nf-core/chipseq, open full size"><img src="images/landing/components/genome_browser_light.webp" alt="The genome browser of a ChIP-seq dashboard: gene models, motif sites, signal tracks and MACS2 peaks of four libraries at one locus" width="1600" height="858" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/components/genome_browser_dark.webp" data-type="image" data-gallery="cshow-genome-dark" data-title="Signal, peaks and annotations of a ChIP-seq run in the embedded genome browser, nf-core/chipseq" aria-label="Signal, peaks and annotations of a ChIP-seq run in the embedded genome browser, nf-core/chipseq, open full size"><img src="images/landing/components/genome_browser_dark.webp" alt="" width="1600" height="858" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="1" hidden>
            <a class="glightbox cshow-light" href="images/landing/components/genome_navigator_light.webp" data-type="image" data-gallery="cshow-genome-light" data-title="Binned signal, one lane per library, driving the genome browser, nf-core/nascent" aria-label="Binned signal, one lane per library, driving the genome browser, nf-core/nascent, open full size"><img src="images/landing/components/genome_navigator_light.webp" alt="The nascent signal of eleven libraries in 250 kb windows along the genome, one lane each, coloured from 0 h to 72 h" width="1600" height="970" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/components/genome_navigator_dark.webp" data-type="image" data-gallery="cshow-genome-dark" data-title="Binned signal, one lane per library, driving the genome browser, nf-core/nascent" aria-label="Binned signal, one lane per library, driving the genome browser, nf-core/nascent, open full size"><img src="images/landing/components/genome_navigator_dark.webp" alt="" width="1600" height="970" loading="lazy" decoding="async"></a>
          </figure>
        </div>
        <ul class="cshow-points"><li>JBrowse 2 inside the dashboard, no browser server to run, bound to a manifest of track files: bigWig, BAM, VCF, BED, GFF</li><li>GenomeSpy lanes (the Navigator) show every library along the genome, here coloured by time point: brush a region and the browser opens on it</li><li>The browser's window is drawn as a band on the lanes, and a click on a feature filters the dashboard on its sample</li><li>Filters pick the tracks and frame the locus</li></ul>
        <a class="cshow-docs" href="features/genome-browser/">Genome browser docs &rarr;</a>
      </div>
      <div class="cshow-panel" role="tabpanel" id="cshow-text" aria-labelledby="cshow-tab-text" tabindex="0" style="--c-accent: #e91e63;">
        <h3 class="cshow-heading"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M10 19.11L12.11 17H7v-2h7v.12L16.12 13H7v-2h10v1.12l1.24-1.23c.48-.48 1.11-.75 1.8-.75c.33 0 .66.07.96.19V5a2 2 0 0 0-2-2H5c-1.11 0-2 .89-2 2v14a2 2 0 0 0 2 2h5zM7 7h10v2H7zm14.7 7.35l-1 1l-2.05-2.05l1-1a.55.55 0 0 1 .77 0l1.28 1.28c.21.21.21.56 0 .77M12 19.94l6.06-6.06l2.05 2.05L14.06 22H12z"/></svg></span>Text</h3>
        <div class="cshow-examples" role="group" aria-label="Text examples">
          <button class="cshow-ex" type="button" aria-pressed="true" data-ex="0">Overview</button>
          <button class="cshow-ex" type="button" aria-pressed="false" data-ex="1">Study &amp; run</button>
        </div>
        <div class="cshow-stage">
          <figure class="cshow-shot" data-ex="0" data-live-grid="images/landing/live/text_about images/landing/live/text_steps" data-live-layout="rows">
            <a class="glightbox cshow-light" href="images/landing/live/poster/text_overview_light.webp" data-type="image" data-gallery="cshow-text-light" data-title="Dashboard introduction, nf-core/ampliseq and nf-core/viralrecon" aria-label="Dashboard introduction, nf-core/ampliseq and nf-core/viralrecon, open full size"><img src="images/landing/live/poster/text_overview_light.webp" alt="Two text blocks: what the dashboard covers and the pipeline steps" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/text_overview_dark.webp" data-type="image" data-gallery="cshow-text-dark" data-title="Dashboard introduction, nf-core/ampliseq and nf-core/viralrecon" aria-label="Dashboard introduction, nf-core/ampliseq and nf-core/viralrecon, open full size"><img src="images/landing/live/poster/text_overview_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
          <figure class="cshow-shot" data-ex="1" data-live-grid="images/landing/live/text_study images/landing/live/text_run" data-live-layout="pair" hidden>
            <a class="glightbox cshow-light" href="images/landing/live/poster/text_study_run_light.webp" data-type="image" data-gallery="cshow-text-light" data-title="Study and run, nf-core/raredisease" aria-label="Study and run, nf-core/raredisease, open full size"><img src="images/landing/live/poster/text_study_run_light.webp" alt="Two text blocks with values from the data and the run parameters: the families, samples and trios of the study, and the reference, aligner and caller of the run" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/text_study_run_dark.webp" data-type="image" data-gallery="cshow-text-dark" data-title="Study and run, nf-core/raredisease" aria-label="Study and run, nf-core/raredisease, open full size"><img src="images/landing/live/poster/text_study_run_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
        </div>
        <ul class="cshow-points"><li>Markdown blocks between the plots</li><li>Say what the dashboard answers and how to read it</li><li>Values computed from the data and the run parameters, kept up to date</li></ul>
        <a class="cshow-docs" href="features/components/#text-components">Text docs &rarr;</a>
      </div>
      <div class="cshow-panel" role="tabpanel" id="cshow-image" aria-labelledby="cshow-tab-image" tabindex="0" style="--c-accent: var(--depictio-pink);">
        <h3 class="cshow-heading"><span class="cshow-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M22,16V4A2,2 0 0,0 20,2H8A2,2 0 0,0 6,4V16A2,2 0 0,0 8,18H20A2,2 0 0,0 22,16M11,12L13.03,14.71L16,11L20,16H8M2,6V20A2,2 0 0,0 4,22H18V20H4V6"/></svg></span>Image</h3>
        <div class="cshow-examples" role="group" aria-label="Image examples">
          <button class="cshow-ex" type="button" aria-pressed="true" data-ex="0">Cell Painting</button>
        </div>
        <div class="cshow-stage">
          <figure class="cshow-shot" data-ex="0" data-live-src="images/landing/live/image_gallery">
            <a class="glightbox cshow-light" href="images/landing/live/poster/image_gallery_light.webp" data-type="image" data-gallery="cshow-image-light" data-title="Cell and nucleus segmentation per well, nf-core/cellpainting (JUMP cpg0016)" aria-label="Cell and nucleus segmentation per well, nf-core/cellpainting (JUMP cpg0016), open full size"><img src="images/landing/live/poster/image_gallery_light.webp" alt="A gallery of four Cell Painting wells with cell and nucleus outlines" width="1280" height="800" loading="lazy" decoding="async"></a>
            <a class="glightbox cshow-dark" href="images/landing/live/poster/image_gallery_dark.webp" data-type="image" data-gallery="cshow-image-dark" data-title="Cell and nucleus segmentation per well, nf-core/cellpainting (JUMP cpg0016)" aria-label="Cell and nucleus segmentation per well, nf-core/cellpainting (JUMP cpg0016), open full size"><img src="images/landing/live/poster/image_gallery_dark.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"></a>
          </figure>
        </div>
        <ul class="cshow-points"><li>Image galleries served from S3-compatible storage</li><li>Filtered by the dashboard&#x27;s interactive components</li><li>Click a thumbnail for the full-size image</li></ul>
        <a class="cshow-docs" href="features/components/#image-components">Image docs &rarr;</a>
      </div>
    </div>
    <p class="cshow-more">A selection, not the full list: each component has more types, options and layouts. See <a href="features/components/">all components</a> and the <a href="features/advanced-visualizations/">advanced visualizations</a>.</p>
  </div>
</section>


<!-- Live Demo Section -->

<section class="live-demo-section">
  <div class="live-demo-info">
    <!-- Unified Demo Card with Badge and Expandable Info -->
    <div class="demo-note-card">
      <div class="demo-note-header" onclick="toggleDemoNote()">
        <div class="demo-badge-integrated">
          <span class="live-indicator"></span>
          <div class="demo-badge-content">
            <strong>Live interactive demo - Try it!</strong>
            <a href="https://showcases.depictio.embl.org/dashboard/646b0f3c1e4a2d7f8e5b8ca2" target="_blank" rel="noopener" class="demo-direct-link">
              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
                <path d="M14,3V5H17.59L7.76,14.83L9.17,16.24L19,6.41V10H21V3M19,19H5V5H12V3H5C3.89,3 3,3.9 3,5V19A2,2 0 0,0 5,21H19A2,2 0 0,0 21,19V12H19V19Z"/>
              </svg>
            </a>
          </div>
        </div>
        <div class="demo-note-toggle">
          <svg class="demo-toggle-icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
            <path d="M7.41,8.58L12,13.17L16.59,8.58L18,10L12,16L6,10L7.41,8.58Z"/>
          </svg>
        </div>
      </div>
      <div class="demo-note-content" id="demo-note-content">
        <p>The dashboard below is the output of an <a href="pipeline-templates/nf-core/ampliseq/">nf-core/ampliseq</a> run, ingested with the CLI and built from a pipeline template. The demo signs you straight into a <strong>temporary account</strong>, so you can browse the pre-loaded projects and create your own without registering.</p>
        <p><strong>Note:</strong> Accounts and related data will be reset after 1 hour to keep the demo environment clean.</p>

        <div class="demo-alternatives">
          <h4>Get started with Depictio</h4>
          <div class="demo-alt-buttons">
            <a href="https://showcases.depictio.embl.org/" class="demo-alt-btn demo-btn" target="_blank" rel="noopener">
              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
                <path d="M14,3V5H17.59L7.76,14.83L9.17,16.24L19,6.41V10H21V3M19,19H5V5H12V3H5C3.89,3 3,3.9 3,5V19A2,2 0 0,0 5,21H19A2,2 0 0,0 21,19V12H19V19Z"/>
              </svg>
              Try Demo Directly
            </a>
            <a href="https://codespaces.new/depictio/depictio?devcontainer_path=.devcontainer/try/devcontainer.json&amp;quickstart=1" class="demo-alt-btn" target="_blank" rel="noopener">
              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
                <path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/>
              </svg>
              Open in Codespaces
            </a>
            <a href="installation/docker/" class="demo-alt-btn install-btn">
              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
                <path d="M19,13H13V19H11V13H5V11H11V5H13V11H19V13Z"/>
              </svg>
              Install Locally
            </a>
          </div>
        </div>
      </div>
    </div>
  </div>

  <div class="hero-iframe-demo" id="iframe-container">
    <div class="demo-header" id="demo-header" style="display: none;">
      <div class="demo-header-content">
        <div class="demo-header-left">
          <span class="live-indicator"></span>
          <span class="demo-title">Live Demo</span>
        </div>
        <button class="close-btn" onclick="toggleFullscreen()" title="Exit Fullscreen">
          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/>
          </svg>
        </button>
      </div>
    </div>
    <button class="fullscreen-btn" onclick="toggleFullscreen()" title="Toggle Fullscreen">
      <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
        <path d="M7 14H5v5h5v-2H7v-3zm-2-4h2V7h3V5H5v5zm12 7h-3v2h5v-5h-2v3zM14 5v2h3v3h2V5h-5z"/>
      </svg>
    </button>
    <iframe id="demo-iframe" data-depictio-embed src="https://showcases.depictio.embl.org/dashboard/646b0f3c1e4a2d7f8e5b8ca2" width="100%" height="1080" frameborder="0" allowfullscreen style="zoom: 0.56;">
      <p>Your browser does not support iframes. <a href="https://showcases.depictio.embl.org/dashboard/646b0f3c1e4a2d7f8e5b8ca2">Click here to view the Depictio dashboard</a></p>
    </iframe>
  </div>
</section>


<section class="key-features-section">
  <h2 class="section-heading">
    <span class="section-heading-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M19,1L17.74,3.75L15,5L17.74,6.26L19,9L20.25,6.26L23,5L20.25,3.75M9,4L6.5,9.5L1,12L6.5,14.5L9,20L11.5,14.5L17,12L11.5,9.5M19,15L17.74,17.74L15,19L17.74,20.25L19,23L20.25,20.25L23,19L20.25,17.74"/></svg></span>
    <span>Key Features</span>
  </h2>
  <p class="key-features-intro">
    From the command line that reads your pipeline output to the instance an admin runs in production.
  </p>

  <div class="feature-flow">

    <div class="feature-group">
      <h3 class="feature-group-title"><span class="feature-group-num">01</span><span>Your data, in one place</span><a class="feature-group-link" href="usage/projects/guide/">Projects &rarr;</a></h3>
      <div class="feature-group-rows">

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: the project page">
          <img class="only-light" src="images/landing/project_light.webp" alt="A project page: its pipeline, runs and data collections, its dashboards, and the Data, Runs and Activity sections" loading="lazy">
          <img class="only-dark" src="images/landing/project_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><img class="feature-kicker-logo" src="images/logo/templates_catalog_icon.webp" alt="" aria-hidden="true"><span>Project &amp; template</span></span>
        <h3>One pipeline, many runs, one place</h3>
        <p>A project holds the workflows, the data collections and the dashboards that belong together. Declare it in a YAML file or build it from the browser, whichever suits the run. A template turns that declaration into a reusable recipe: one command against a new run of the same pipeline and the whole thing stands up again, project, data collections and dashboards included, ready to read.</p>
        <span class="feature-links">
          <a class="feature-link" href="usage/projects/guide/">What a project is &rarr;</a>
          <a class="feature-link" href="usage/projects/templates/">Templates &rarr;</a>
        </span>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: how Depictio reads a folder">
          <img class="only-light" src="images/guides/project-creation/read_levels_light.webp" alt="The New project dialog asking how to read a folder: flat tables, custom workflows or a pipeline template, with the detected nf-core pipeline" loading="lazy">
          <img class="only-dark" src="images/guides/project-creation/read_levels_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M19,20H4C2.89,20 2,19.1 2,18V6C2,4.89 2.89,4 4,4H10L12,6H19A2,2 0 0,1 21,8H21L4,8V18L6.14,10H23.21L20.93,18.5C20.7,19.37 19.92,20 19,20Z"/></svg><span>New project</span></span>
        <h3>Start from the data</h3>
        <p>Upload a table, or point Depictio at a folder, a bucket or one file URL and read it in place (nothing to upload; the tables are still copied into Depictio). It detects the pipeline and offers how to read the folder: flat tables, your own collections with the Project Builder, or a pipeline template. Another run or more tables join the same project later through <strong>Add data</strong>.</p>
        <span class="feature-links">
          <a class="feature-link" href="usage/projects/guide/#create-a-project">Create a project &rarr;</a>
          <a class="feature-link" href="usage/projects/guide/#project-builder">Project Builder &rarr;</a>
        </span>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: the ingestion report">
          <img class="only-light" src="images/landing/ingest_light.webp" alt="The project ingestion view, listing every data collection with its requirement, its status and its file count" loading="lazy">
          <img class="only-dark" src="images/landing/ingest_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M5,20H19V18H5M19,9H15V3H9V9H5L12,16L19,9Z"/></svg><span>Ingest</span></span>
        <h3>Read where your data lives</h3>
        <p>Point <code>depictio ingest</code> at a finished run, on your laptop or on the cluster where it landed, and it scans the output in place, pushing only the aggregated results, never the raw files. Smaller collections can be added straight from the browser instead. Either way the ingestion report says what was found, what was missing, and the parameters the pipeline ran with.</p>
        <a class="feature-link" href="depictio-cli/usage/">Ingest with the CLI &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <div class="feature-cast asciinema-cast" data-cast="assets/casts/depictio-nextflow-trigger.cast" data-poster="npt:0:59" data-idle-time-limit="2.5"></div>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M.005 4.424V0c6.228.259 11.227 5.268 11.477 11.506H7.058C6.828 7.715 3.786 4.673.005 4.424m7.082 8.089h4.424C11.251 18.741 6.242 23.741.005 23.99v-4.423c3.79-.231 6.832-3.273 7.082-7.054m9.826-1.036h-4.424C12.749 5.249 17.758.25 23.995 0v4.424c-3.79.23-6.832 3.263-7.082 7.053m7.082 8.099V24c-6.228-.259-11.227-5.268-11.477-11.506h4.424c.23 3.791 3.272 6.833 7.053 7.082"/></svg><span>Nextflow trigger</span></span>
        <h3>Or let the pipeline ingest itself</h3>
        <p>Install the trigger once on the machine that runs <code>nextflow</code>, and a pipeline that completes is ingested into Depictio on its own, with the template picked from the pipeline's name and version and not a line about Depictio in the pipeline. Install it opt-in with <code>--default-disabled</code> and only the runs that pass <code>--depictio_enabled true</code> are ingested. A failed run is never ingested, and a problem on Depictio's side leaves the pipeline's exit status alone.</p>
        <a class="feature-link" href="depictio-cli/nextflow-trigger/">Nextflow trigger &rarr;</a>
      </div>
    </article>

      </div>
    </div>

    <div class="feature-group feature-group--offset">
      <h3 class="feature-group-title"><span class="feature-group-num">02</span><span>Build the dashboard</span><a class="feature-group-link" href="usage/guides/dashboard_creation/">Build a dashboard &rarr;</a></h3>
      <div class="feature-group-rows">

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: a dashboard in edit mode">
          <img class="only-light" src="images/landing/build_light.webp" alt="The nf-core/ampliseq Alpha Diversity tab in edit mode, the Observed ASVs card pulled by its corner over the dashed outline of its new size" loading="lazy">
          <img class="only-dark" src="images/landing/build_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M13,3V9H21V3M13,21H21V11H13M3,21H11V15H3M3,13H11V3H3V13Z"/></svg><span>Build</span></span>
        <h3>Drag, drop, resize</h3>
        <p>Every component sits on the same grid: drag one anywhere, pull its corner to resize it, and the cards around it move out of the way. Figures, tables, metric cards, image galleries, maps, text, filters and MultiQC panels all behave the same way, and the layout is saved as you go. Nothing here needs code.</p>
        <a class="feature-link" href="usage/guides/dashboard_creation/#add-a-component-to-the-dashboard">Add a component &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: the component design step">
          <img class="only-light" src="images/landing/design_light.webp" alt="The Figure Component Design step, with a stacked bar preview of phylum abundance per sample beside its parameter groups" loading="lazy">
          <img class="only-dark" src="images/landing/design_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M3,17V19H9V17H3M3,5V7H13V5H3M13,21V19H21V17H13V15H11V21H13M7,9V11H3V13H7V15H9V9H7M21,13V11H11V13H21M15,9H17V7H21V5H17V3H15V9Z"/></svg><span>Design</span></span>
        <h3>Design your component</h3>
        <p>Adding a component starts with a choice, and this is the first branch: pick the type, connect it to a data collection, then tune it against a live preview. Axes, colours, layout, cross-filtering, and Code Mode when you want the Plotly figure itself.</p>
        <a class="feature-link" href="usage/guides/dashboard_creation/">Build a dashboard &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: the catalog browser">
          <img class="only-light" src="images/landing/catalog_light.webp" alt="The catalog browser, listing the tools recognised in the project and previewing a clustered heatmap" loading="lazy">
          <img class="only-dark" src="images/landing/catalog_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.5,11H19V7C19,5.89 18.1,5 17,5H13V3.5A2.5,2.5 0 0,0 10.5,1A2.5,2.5 0 0,0 8,3.5V5H4A2,2 0 0,0 2,7V10.8H3.5C5,10.8 6.2,12 6.2,13.5C6.2,15 5,16.2 3.5,16.2H2V20A2,2 0 0,0 4,22H7.8V20.5C7.8,19 9,17.8 10.5,17.8C12,17.8 13.2,19 13.2,20.5V22H17A2,2 0 0,0 19,20V16H20.5A2.5,2.5 0 0,0 23,13.5A2.5,2.5 0 0,0 20.5,11Z"/></svg><span>Catalog</span></span>
        <h3>Or take one off the shelf</h3>
        <p>The other branch: the tools catalog recognises which tool produced each output in your project and offers the visualizations that tool is known to support, pre-configured and previewed at the exact grid box the component will occupy.</p>
        <a class="feature-link" href="usage/guides/catalog-picker/">Pick from the catalog &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <div class="feature-code" role="img" aria-label="A terminal exporting a dashboard to dashboard.yaml, the file itself, and the command that imports it back">
          <div class="fc-line"><span class="fc-p">$ depictio dashboard export \</span>
<span class="fc-arg">    &lt;id&gt; -o dashboard.yaml</span></div>
          <div class="fc-file">
            <div class="fc-name">dashboard.yaml</div>
<pre><code><span class="fc-k">components</span>:
  - <span class="fc-w">component_type: card</span>
    <span class="fc-g">data_collection_tag: metadata</span>
    column_name: sample_id
    aggregation: nunique
  - <span class="fc-w">component_type: advanced_viz</span>
    <span class="fc-g">data_collection_tag: ancombc</span>
    viz_kind: volcano</code></pre>
          </div>
          <div class="fc-line"><span class="fc-p">$ depictio dashboard import \</span>
<span class="fc-arg">    dashboard.yaml</span></div>
        </div>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M14,17H17V19H14V17M14,5H17V7H14V5M14,11H17V13H14V11M4,3H12A2,2 0 0,1 14,5V19A2,2 0 0,1 12,21H4A2,2 0 0,1 2,19V5A2,2 0 0,1 4,3M5,7V9H11V7H5M5,11V13H11V11H5M5,15V17H11V15H5M20,3A2,2 0 0,1 22,5V19A2,2 0 0,1 20,21H19V3H20Z"/></svg><span>YAML</span></span>
        <h3>Or write the dashboard as code</h3>
        <p>Export any dashboard to a YAML file, review it in a pull request, and import it back into another instance. Sections, filters and every component are plain fields, so a change to a dashboard reviews like any other change.</p>
        <a class="feature-link" href="features/yaml-sync/">Dashboards as YAML &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: sections across tabs">
          <img class="only-light" src="images/landing/organise_light.webp" alt="A dashboard tab split into named sections, with a row of summary cards on top" loading="lazy">
          <img class="only-dark" src="images/landing/organise_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M3,3H21V7H3V3M3,9H21V13H3V9M3,15H21V19H3V15Z"/></svg><span>Organise</span></span>
        <h3>Room for a real dashboard</h3>
        <p>Group cards into sections, keep one filter panel across a family of tabs, dock a map beside the data, and inspect any component to see where its numbers come from.</p>
        <a class="feature-link" href="features/dashboards/#sections">Sections and tabs &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: a dashboard's version history">
          <img class="only-light" src="images/guides/versioning/settings_history_light.webp" alt="The History section of a dashboard's settings: its saved versions grouped by date, each with its author, a bookmark and its preview and restore actions" loading="lazy">
          <img class="only-dark" src="images/guides/versioning/settings_history_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 8H12v5l4.28 2.54.72-1.21-3.5-2.08zM13 3a9 9 0 0 0-9 9H1l3.96 4.03L9 12H6a7 7 0 0 1 7-7 7 7 0 0 1 7 7 7 7 0 0 1-7 7c-1.93 0-3.68-.79-4.94-2.06l-1.42 1.42A8.9 8.9 0 0 0 13 21a9 9 0 0 0 9-9 9 9 0 0 0-9-9"/></svg><span>Versions</span></span>
        <h3>Go back to any version, data included</h3>
        <p>Every change to a dashboard is kept as a version: bookmark one, share it as a read-only preview link, restore it, or bring back a single component. A version also records which commit of each table it drew from, so a past dashboard is shown with the data it showed at the time, and the editor can draw today's layout from earlier data.</p>
        <a class="feature-link" href="features/versioning/">Dashboard and data versions &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: the Metadata panel">
          <img class="only-light" src="images/guides/metadata-panel/metadata_panel_labels_light.webp" alt="The Metadata panel on a dashboard, with a label column typed next to the samplesheet" loading="lazy">
          <img class="only-dark" src="images/guides/metadata-panel/metadata_panel_labels_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M5.5,7A1.5,1.5 0 0,1 4,5.5A1.5,1.5 0 0,1 5.5,4A1.5,1.5 0 0,1 7,5.5A1.5,1.5 0 0,1 5.5,7M21.41,11.58L12.41,2.58C12.05,2.22 11.55,2 11,2H4C2.89,2 2,2.89 2,4V11C2,11.55 2.22,12.05 2.59,12.41L11.58,21.41C11.95,21.77 12.45,22 13,22C13.55,22 14.05,21.77 14.41,21.41L21.41,14.41C21.78,14.05 22,13.55 22,13C22,12.44 21.77,11.94 21.41,11.58Z"/></svg><span>Metadata</span></span>
        <h3>Label samples where you look at them</h3>
        <p>Open the <strong>Metadata</strong> panel on a dashboard and type labels next to the samplesheet. Each label becomes a group that filters and colours the linked charts, and you can save it back to the table or export it as a sheet.</p>
        <span class="feature-links">
          <a class="feature-link" href="features/metadata-panel/">Metadata panel &rarr;</a>
        </span>
      </div>
    </article>

      </div>
    </div>

    <div class="feature-group">
      <h3 class="feature-group-title"><span class="feature-group-num">03</span><span>Read the science</span><a class="feature-group-link" href="features/components/">Components &rarr;</a></h3>
      <div class="feature-group-rows">

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: a clustered heatmap">
          <img class="only-light" src="images/landing/visualize_light.webp" alt="A hierarchical heatmap with clustered rows and columns" loading="lazy">
          <img class="only-dark" src="images/landing/visualize_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 2h2v18h18v2H2zm12 12.5L12 18H7.94l-2.02-3.5L7.94 11H12zm.08-8L12.06 10H8L6 6.5L8 3h4.06zm7.17 4L19.23 14h-4.04l-2.02-3.5L15.19 7h4.04z"/></svg><span>Visualize</span></span>
        <h3>Plots built for omics</h3>
        <p>Volcano, Manhattan, UpSet, hierarchical heatmaps, phylogeny, ordination and many more, alongside the usual scatter and bar charts. Each one is an <em>advanced viz</em>: you bind it to any table or file whose columns fit it, rather than waiting for the tool that produced the data to draw it for you.</p>
        <a class="feature-link" href="features/components/#advanced-visualizations">Every advanced viz &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: a clade selected on a phylogenetic tree">
          <img class="only-light" src="images/landing/explore_light.webp" alt="A clade selected on a phylogenetic tree, its summary panel open and the dashboard filtered to the 127 tips it holds" loading="lazy">
          <img class="only-dark" src="images/landing/explore_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M9,2V8H11V10H5A2,2 0 0,0 3,12V14H1V20H7V14H5V12H11V14H9V20H15V14H13V12H19V14H17V20H23V14H21V12A2,2 0 0,0 19,10H13V8H15V2H9Z"/></svg><span>Explore</span></span>
        <h3>Pick a clade, filter everything</h3>
        <p>Click any internal node and the panel names what you picked: how many tips it holds, how deep it runs, how well the branch is supported, and how those tips break down by taxonomy. Send it through as a filter and every other component on the dashboard narrows to the same samples.</p>
        <a class="feature-link" href="features/advanced-visualizations/#phylogenetic">Phylogeny interaction &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: a MultiQC tab in a dashboard">
          <img class="only-light" src="images/landing/multiqc_light.webp" alt="A MultiQC tab in a dashboard, with the general statistics table, cutadapt and FastQC module plots each placed as its own card" loading="lazy">
          <img class="only-dark" src="images/landing/multiqc_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><img class="feature-kicker-logo only-light" src="images/logos/multiqc_light.svg" alt="" aria-hidden="true"><img class="feature-kicker-logo only-dark" src="images/logos/multiqc_dark.svg" alt="" aria-hidden="true"><span>MultiQC</span></span>
        <h3>Every QC report, in the dashboard</h3>
        <p>Hand Depictio the MultiQC reports a run produced, from the CLI or straight from the browser, and it aggregates them across every sample and every run; and their data becomes components you place like any other: General Statistics as a table, each module's plot as its own card. Then it goes past what the HTML report can do: join those panels to your sample sheet and to any other collection in the project, and filter all of them at once from your own metadata, from a map, from a date picker, or from any other filter component on the dashboard.</p>
        <a class="feature-link" href="usage/guides/dashboard_creation/#multiqc-integration-v050">Working with MultiQC &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: a dashboard compared by selection group">
          <img class="only-light" src="images/landing/group_light.webp" alt="Samples labelled by habitat: every card compares the four habitats beside All, and the rarefaction curves are coloured the same way" loading="lazy">
          <img class="only-dark" src="images/landing/group_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M12,5.5A3.5,3.5 0 0,1 15.5,9A3.5,3.5 0 0,1 12,12.5A3.5,3.5 0 0,1 8.5,9A3.5,3.5 0 0,1 12,5.5M5,8C5.56,8 6.08,8.15 6.53,8.42C6.38,9.85 6.8,11.27 7.66,12.38C7.16,13.34 6.16,14 5,14A3,3 0 0,1 2,11A3,3 0 0,1 5,8M19,8A3,3 0 0,1 22,11A3,3 0 0,1 19,14C17.84,14 16.84,13.34 16.34,12.38C17.2,11.27 17.62,9.85 17.47,8.42C17.92,8.15 18.44,8 19,8M5.5,18.25C5.5,16.18 8.41,14.5 12,14.5C15.59,14.5 18.5,16.18 18.5,18.25V20H5.5V18.25M0,20V18.5C0,17.11 1.89,15.94 4.45,15.6C3.86,16.28 3.5,17.22 3.5,18.25V20H0M24,20H20.5V18.25C20.5,17.22 20.14,16.28 19.55,15.6C22.11,15.94 24,17.11 24,18.5V20Z"/></svg><span>Group</span></span>
        <h3>Slice it, then compare</h3>
        <p>Lasso points on a plot, pick rows in a table, select a region on the map, or label samples in the <strong>Metadata</strong> panel, and each set becomes a named group. Every figure then colours by the groups at once, or splits into one panel per group, and every card compares them side by side, so treated and control sit together instead of in two browser tabs. A label can be shared on the dashboard, so others see the same comparison.</p>
        <a class="feature-link" href="features/interactive-selection-filtering/#selection-groups">Selection groups &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: a floating map panel">
          <img class="only-light" src="images/landing/map_light.webp" alt="The Sampling Sites map, expanded over the dashboard, its points coloured by habitat" loading="lazy">
          <img class="only-dark" src="images/landing/map_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M15,19L9,16.89V5L15,7.11M20.5,3C20.44,3 20.39,3 20.34,3L15,5.1L9,3L3.36,4.9C3.15,4.97 3,5.15 3,5.38V20.5A0.5,0.5 0 0,0 3.5,21C3.55,21 3.61,21 3.66,20.97L9,18.9L15,21L20.64,19.1C20.85,19 21,18.85 21,18.62V3.5A0.5,0.5 0 0,0 20.5,3Z"/></svg><span>Map</span></span>
        <h3>Where the samples came from</h3>
        <p>Any collection carrying coordinates becomes a map: points, choropleths from your own GeoJSON, or a panel that follows you across every tab. Dock it in the filter rail or float it over the grid, and lasso a region to filter every other component down to the samples inside it, exactly like a dropdown would. Geography stops being a column in a table and becomes a way to ask questions of the run.</p>
        <a class="feature-link" href="usage/guides/dashboard_usage/#the-map-panel-v140">The map panel &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <div class="feature-frame feature-frame--video">
          <video data-autoplay muted loop playsinline preload="none" poster="images/guides/whats-new/whats-new-overlay-split.webp" src="images/guides/whats-new/whats-new-overlay-split.mp4" aria-label="What's new on a dashboard: new points ringed in Overlay, then split from what was seen before"></video>
        </div>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5,8H12V13L16.28,15.54L17,14.33L13.5,12.25V8M13,3A9,9 0 0,0 4,12H1L4.96,16.03L9,12H6A7,7 0 0,1 13,5A7,7 0 0,1 20,12A7,7 0 0,1 13,19C11.07,19 9.32,18.21 8.06,16.94L6.64,18.36C8.27,20 10.5,21 13,21A9,9 0 0,0 22,12A9,9 0 0,0 13,3"/></svg><span>What's new</span></span>
        <h3><em>"What's new"</em> since your last visit</h3>
        <p>A dashboard remembers what you last saw. <strong>Overlay</strong> rings the new samples on every chart and fades the rest, <strong>Split</strong> sets them beside what you had seen, and <strong>Before | Now</strong> shows one tile as it was. A bell lists what changed while you were away.</p>
        <span class="feature-links">
          <a class="feature-link" href="features/whats-new/"><em>"What's new"</em> &rarr;</a>
        </span>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame feature-frame--contain" aria-label="Enlarge the screenshot: a MultiQC figure split on the new samples">
          <img class="only-light" src="images/guides/multiqc/split_multiqc_light.webp" alt="A MultiQC Sequence Counts figure split into the new runs and the samples seen before" loading="lazy">
          <img class="only-dark" src="images/guides/multiqc/split_multiqc_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M19,3H14V5H19V18L14,12V21H19A2,2 0 0,0 21,19V5C21,3.89 20.1,3 19,3M10,18H5L10,12M10,3H5C3.89,3 3,3.89 3,5V19A2,2 0 0,0 5,21H10V23H12V1H10V3Z"/></svg><span>Runs</span></span>
        <h3>Compare runs, MultiQC included</h3>
        <p>The <strong>Runs</strong> tab says what each run produced and what each scan changed. <strong>Compare</strong> opens a dashboard on the new samples, MultiQC figures and General Stats split on them, and a run naming samples already in the project is held back.</p>
        <span class="feature-links">
          <a class="feature-link" href="features/runs/">Runs and run comparison &rarr;</a>
          <a class="feature-link" href="features/multiqc/">MultiQC &rarr;</a>
        </span>
      </div>
    </article>

      </div>
    </div>

    <div class="feature-group feature-group--offset">
      <h3 class="feature-group-title"><span class="feature-group-num">04</span><span>Run it, extend it</span><a class="feature-group-link" href="usage/administration/">Administration &rarr;</a></h3>
      <div class="feature-group-rows">

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: a live dashboard">
          <img class="only-light" src="images/landing/live_light.webp" alt="A live dashboard with its event log, new rows highlighted as they arrive" loading="lazy">
          <img class="only-dark" src="images/landing/live_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M11,15H6L13,1V9H18L11,23V15Z"/></svg><span>Live</span></span>
        <h3>Watch a run as it lands</h3>
        <p>Opt a project into real-time events and its dashboards hold a WebSocket open. Each time the CLI ingests new data the server broadcasts on that channel and the affected components refresh themselves, with no reload and no polling. A log beside the grid lists the events as they arrive, so you can watch a run fill a dashboard in while it is still running.</p>
        <a class="feature-link" href="usage/guides/realtime-events/">Real-time events &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: the admin Backups tab">
          <img class="only-light" src="images/landing/operate_light.webp" alt="The admin Backups tab: the snapshots on the server, and the schedule and retention policy that produced them" loading="lazy">
          <img class="only-dark" src="images/landing/operate_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M12,15.5A3.5,3.5 0 0,1 8.5,12A3.5,3.5 0 0,1 12,8.5A3.5,3.5 0 0,1 15.5,12A3.5,3.5 0 0,1 12,15.5M19.43,12.97C19.47,12.65 19.5,12.33 19.5,12C19.5,11.67 19.47,11.34 19.43,11L21.54,9.37C21.73,9.22 21.78,8.95 21.66,8.73L19.66,5.27C19.54,5.05 19.27,4.96 19.05,5.05L16.56,6.05C16.04,5.66 15.5,5.32 14.87,5.07L14.5,2.42C14.46,2.18 14.25,2 14,2H10C9.75,2 9.54,2.18 9.5,2.42L9.13,5.07C8.5,5.32 7.96,5.66 7.44,6.05L4.95,5.05C4.73,4.96 4.46,5.05 4.34,5.27L2.34,8.73C2.21,8.95 2.27,9.22 2.46,9.37L4.57,11C4.53,11.34 4.5,11.67 4.5,12C4.5,12.33 4.53,12.65 4.57,12.97L2.46,14.63C2.27,14.78 2.21,15.05 2.34,15.27L4.34,18.73C4.46,18.95 4.73,19.03 4.95,18.95L7.44,17.94C7.96,18.34 8.5,18.68 9.13,18.93L9.5,21.58C9.54,21.82 9.75,22 10,22H14C14.25,22 14.46,21.82 14.5,21.58L14.87,18.93C15.5,18.67 16.04,18.34 16.56,17.94L19.05,18.95C19.27,19.03 19.54,18.95 19.66,18.73L21.66,15.27C21.78,15.05 21.73,14.78 21.54,14.63L19.43,12.97Z"/></svg><span>Operate</span></span>
        <h3>Run your own instance</h3>
        <p>Depictio is meant to be self-hosted, and the admin panel is built for that: scheduled backups with a retention policy and a restore gated behind validation, tasks, ingestion runs, logs and service health in one view, users and groups, and branding that reaches the whole instance, its name, its logo, its palette, the login screen and the figures it renders.</p>
        <a class="feature-link" href="usage/administration/monitoring/">Monitoring and tasks &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: Tool Studio">
          <img src="images/landing/contribute_light.webp" alt="Tool Studio showing a render card and the catalog YAML it will write" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><img class="feature-kicker-logo" src="images/logo/tools_catalog_icon.webp" alt="" aria-hidden="true"><span>Tools catalog</span></span>
        <h3>Add your tool without writing YAML</h3>
        <p>And the shelf is yours to stock. Drop one output file, bind its columns in Depictio's own component builder, and Tool Studio writes the catalog entry and opens the pull request for you, so the next person picks what you designed.</p>
        <a class="feature-link" href="https://depictio.github.io/depictio-tool-studio/" target="_blank" rel="noopener">Open Tool Studio &rarr;</a>
      </div>
    </article>

    <article class="feature-row">
      <div class="feature-row-visual">
        <button type="button" class="feature-frame" aria-label="Enlarge the screenshot: sending a project to another instance">
          <img class="only-light" src="images/guides/migration/send_checked_light.webp" alt="The Send to another instance dialog, the destination https://depictio.lab-b.org checked and ready to send" loading="lazy">
          <img class="only-dark" src="images/guides/migration/send_checked_dark.webp" alt="" loading="lazy">
          <span class="feature-zoom" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M15.5,14L20.5,19L19,20.5L14,15.5V14.71L13.73,14.43C12.59,15.41 11.11,16 9.5,16A6.5,6.5 0 0,1 3,9.5A6.5,6.5 0 0,1 9.5,3A6.5,6.5 0 0,1 16,9.5C16,11.11 15.41,12.59 14.43,13.73L14.71,14H15.5M9.5,14C12,14 14,12 14,9.5C14,7 12,5 9.5,5C7,5 5,7 5,9.5C5,12 7,14 9.5,14M12,10H10V12H9V10H7V9H9V7H10V9H12V10Z"/></svg></span>
        </button>
      </div>
      <div class="feature-row-text">
        <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M2,21L23,12L2,3V10L17,12L2,14V21Z"/></svg><span>Migration</span></span>
        <h3>Send a project to another instance</h3>
        <p>Ask the other instance for an invite code, paste it in the project settings and <strong>Send</strong>. The project lands there with its data, dashboards and images, is imported right away under that code and is served read-only. A ZIP export covers the offline case.</p>
        <span class="feature-links">
          <a class="feature-link" href="usage/administration/migrate/#send-to-another-instance">Move a project &rarr;</a>
        </span>
      </div>
    </article>

      </div>
    </div>

  </div>
</section>

<!-- Tools Catalog Section -->
<section class="catalog-landing-section">
  <div class="catalog-landing-content">
    <h2 class="section-heading catalog-landing-title">
      <span class="section-heading-icon is-logo"><img src="images/logo/tools_catalog_icon.webp" alt="" aria-hidden="true"></span>
      <span>Tools Catalog</span>
    </h2>
    <p class="catalog-landing-description">
      Depictio recognises the bioinformatics tools behind your data and offers the
      visualizations those tools are known to support, ready to drop on a dashboard.
    </p>
    <div class="catalog-landing-grid">

      <a href="catalog/" class="catalog-landing-card">
        <div class="catalog-landing-icon" style="background: var(--depictio-purple);">
          <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
            <path d="M6,3A1,1 0 0,0 5,4V6H3A2,2 0 0,0 1,8V19A2,2 0 0,0 3,21H21A2,2 0 0,0 23,19V8A2,2 0 0,0 21,6H19V4A1,1 0 0,0 18,3H6M7,5H17V6H7V5M3,8H21V11H16V10H14V11H10V10H8V11H3V8M3,13H8V14H10V13H14V14H16V13H21V19H3V13Z"/>
          </svg>
        </div>
        <h4>Browse the catalog</h4>
        <p>Every recognised tool, every output, and what each one renders as. Previewed on real fixture data.</p>
        <span class="catalog-landing-link">Open the catalog &rarr;</span>
      </a>

      <a href="usage/guides/catalog-picker/" class="catalog-landing-card">
        <div class="catalog-landing-icon" style="background: var(--depictio-teal);">
          <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
            <path d="M13.13 22.19L11.5 18.36C13.07 17.78 14.54 17 15.9 16.09L13.13 22.19M5.64 12.5L1.81 10.87L7.91 8.1C7 9.46 6.22 10.93 5.64 12.5M21.61 2.39C21.61 2.39 16.66 .269 11 5.93C8.81 8.12 7.5 10.53 6.65 12.64C6.37 13.39 6.56 14.21 7.11 14.77L9.24 16.89C9.79 17.44 10.61 17.63 11.36 17.35C13.5 16.53 15.88 15.19 18.07 13C23.73 7.34 21.61 2.39 21.61 2.39M14.54 9.46C13.76 8.68 13.76 7.41 14.54 6.63S16.59 5.85 17.37 6.63C18.14 7.41 18.15 8.68 17.37 9.46C16.59 10.24 15.32 10.24 14.54 9.46M8.88 16.53L7.47 15.12L8.88 16.53M6.24 22L9.88 18.36C9.54 18.27 9.21 18.12 8.91 17.91L4.83 22H6.24M2 22H3.41L8.18 17.24L6.76 15.83L2 20.59V22M2 19.17L6.09 15.09C5.88 14.79 5.73 14.47 5.64 14.12L2 17.76V19.17Z"/>
          </svg>
        </div>
        <h4>Pick, don't build</h4>
        <p>Adding a component starts with a choice: build it yourself, or pick a pre-configured one the catalog matched to your data.</p>
        <span class="catalog-landing-link">See the picker &rarr;</span>
      </a>

      <a href="https://depictio.github.io/depictio-tool-studio/" class="catalog-landing-card" target="_blank" rel="noopener">
        <div class="catalog-landing-icon" style="background: var(--depictio-pink);">
          <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
            <path d="M21.71,20.29L20.29,21.71A1,1 0 0,1 18.88,21.71L7,9.85A3.81,3.81 0 0,1 6,10A4,4 0 0,1 2,6C2,5.6 2.07,5.21 2.21,4.84L4.93,7.56L5.5,7C5.75,6.75 6.16,6.75 6.41,7L7,7.56L9.71,4.84C9.35,4.7 8.96,4.63 8.56,4.63A4,4 0 0,1 12.56,0.63C12.96,0.63 13.35,0.7 13.72,0.84L11,3.56L13.72,6.28L16.44,3.56C16.58,3.93 16.65,4.32 16.65,4.72A4,4 0 0,1 12.65,8.72L21.71,18.88A1,1 0 0,1 21.71,20.29M2.29,18.88L11.06,10.11L12.88,11.93L4.12,20.71A1,1 0 0,1 2.71,20.71L2.29,20.29A1,1 0 0,1 2.29,18.88Z"/>
          </svg>
        </div>
        <h4>Contribute a tool</h4>
        <p>Tool Studio authors an entry in the browser: drop an output file, bind its columns, and it opens the pull request for you.</p>
        <span class="catalog-landing-link">Open Tool Studio &rarr;</span>
      </a>

    </div>
  </div>
</section>


<section class="getting-started-section">
  <h2 class="section-heading">
      <span class="section-heading-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M10,16.5V7.5L16,12M12,2A10,10 0 0,0 2,12A10,10 0 0,0 12,22A10,10 0 0,0 22,12A10,10 0 0,0 12,2Z"/></svg></span>
      <span>Getting Started</span>
    </h2>
  <p class="getting-started-intro">Ready to get started with Depictio?</p>

  <article class="feature-row getting-started-quickstart">
    <div class="feature-row-text">
      <span class="feature-kicker"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="m14.25.18.9.2.73.26.59.3.45.32.34.34.25.34.16.33.1.3.04.26.02.2-.01.13V8.5l-.05.63-.13.55-.21.46-.26.38-.3.31-.33.25-.35.19-.35.14-.33.1-.3.07-.26.04-.21.02H8.77l-.69.05-.59.14-.5.22-.41.27-.33.32-.27.35-.2.36-.15.37-.1.35-.07.32-.04.27-.02.21v3.06H3.17l-.21-.03-.28-.07-.32-.12-.35-.18-.36-.26-.36-.36-.35-.46-.32-.59-.28-.73-.21-.88-.14-1.05-.05-1.23.06-1.22.16-1.04.24-.87.32-.71.36-.57.4-.44.42-.33.42-.24.4-.16.36-.1.32-.05.24-.01h.16l.06.01h8.16v-.83H6.18l-.01-2.75-.02-.37.05-.34.11-.31.17-.28.25-.26.31-.23.38-.2.44-.18.51-.15.58-.12.64-.1.71-.06.77-.04.84-.02 1.27.05zm-6.3 1.98-.23.33-.08.41.08.41.23.34.33.22.41.09.41-.09.33-.22.23-.34.08-.41-.08-.41-.23-.33-.33-.22-.41-.09-.41.09zm13.09 3.95.28.06.32.12.35.18.36.27.36.35.35.47.32.59.28.73.21.88.14 1.04.05 1.23-.06 1.23-.16 1.04-.24.86-.32.71-.36.57-.4.45-.42.33-.42.24-.4.16-.36.09-.32.05-.24.02-.16-.01h-8.22v.82h5.84l.01 2.76.02.36-.05.34-.11.31-.17.29-.25.25-.31.24-.38.2-.44.17-.51.15-.58.13-.64.09-.71.07-.77.04-.84.01-1.27-.04-1.07-.14-.9-.2-.73-.25-.59-.3-.45-.33-.34-.34-.25-.34-.16-.33-.1-.3-.04-.25-.02-.2.01-.13v-5.34l.05-.64.13-.54.21-.46.26-.38.3-.32.33-.24.35-.2.35-.14.33-.1.3-.06.26-.04.21-.02.13-.01h5.84l.69-.05.59-.14.5-.21.41-.28.33-.32.27-.35.2-.36.15-.36.1-.35.07-.32.04-.28.02-.21V6.07h2.09l.14.01zm-6.47 14.25-.23.33-.08.41.08.41.23.33.33.23.41.08.41-.08.33-.23.23-.33.08-.41-.08-.41-.23-.33-.33-.23-.41-.08-.41.08z"/></svg><span>Python package</span></span>
      <h3>Three commands, from results to dashboard</h3>
      <p>On a laptop and without Docker: install the package, start the server, then point it at a pipeline's output. The same server runs in Docker Compose or Kubernetes when a team needs it, and a local server <a href="installation/local/#move-to-docker-compose">moves to Docker Compose</a> with its data.</p>
      <a class="feature-link" href="installation/local/">Python package installation &rarr;</a>
    </div>
    <div class="feature-row-visual">
      <div class="feature-code">
<pre><code><span class="gs-cmd">uv tool install "depictio[local]"</span>
<span class="gs-cmd">depictio local up</span>
<span class="gs-cmd">depictio ingest path/to/results</span></code></pre>
      </div>
    </div>
  </article>

  <div class="installation-grid">
    <a href="https://showcases.depictio.embl.org/" class="installation-card demo" target="_blank" rel="noopener">
      <div class="card-icon">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M13,3V9H21V3M13,21H21V11H13M3,21H11V15H3M3,13H11V3H3V13Z"/></svg>
      </div>
      <div class="card-content">
        <h3>Live demo</h3>
        <p>Example dashboards, ready to explore</p>
        <span class="card-badge demo">No sign-up</span>
      </div>
      <div class="card-arrow">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
          <path d="M4,11V13H16L10.5,18.5L11.92,19.92L19.84,12L11.92,4.08L10.5,5.5L16,11H4Z"/>
        </svg>
      </div>
    </a>

    <a href="https://codespaces.new/depictio/depictio?devcontainer_path=.devcontainer/try/devcontainer.json&amp;quickstart=1" class="installation-card codespaces" target="_blank" rel="noopener">
      <div class="card-icon">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/></svg>
      </div>
      <div class="card-content">
        <h3>Codespaces</h3>
        <p>The Python package, in a cloud workspace</p>
        <span class="card-badge codespaces">No install</span>
      </div>
      <div class="card-arrow">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
          <path d="M4,11V13H16L10.5,18.5L11.92,19.92L19.84,12L11.92,4.08L10.5,5.5L16,11H4Z"/>
        </svg>
      </div>
    </a>

    <a href="https://codespaces.new/depictio/depictio?devcontainer_path=.devcontainer/workshop/devcontainer.json&amp;quickstart=1" class="installation-card codespaces" target="_blank" rel="noopener">
      <div class="card-icon">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/></svg>
      </div>
      <div class="card-content">
        <h3>Workshop</h3>
        <p>A Codespace with an nf-core/ampliseq run ingested, to follow the tutorials</p>
        <span class="card-badge codespaces">Hands-on</span>
      </div>
      <div class="card-arrow">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
          <path d="M4,11V13H16L10.5,18.5L11.92,19.92L19.84,12L11.92,4.08L10.5,5.5L16,11H4Z"/>
        </svg>
      </div>
    </a>

    <a href="installation/local/" class="installation-card python">
      <div class="card-icon">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="m14.25.18.9.2.73.26.59.3.45.32.34.34.25.34.16.33.1.3.04.26.02.2-.01.13V8.5l-.05.63-.13.55-.21.46-.26.38-.3.31-.33.25-.35.19-.35.14-.33.1-.3.07-.26.04-.21.02H8.77l-.69.05-.59.14-.5.22-.41.27-.33.32-.27.35-.2.36-.15.37-.1.35-.07.32-.04.27-.02.21v3.06H3.17l-.21-.03-.28-.07-.32-.12-.35-.18-.36-.26-.36-.36-.35-.46-.32-.59-.28-.73-.21-.88-.14-1.05-.05-1.23.06-1.22.16-1.04.24-.87.32-.71.36-.57.4-.44.42-.33.42-.24.4-.16.36-.1.32-.05.24-.01h.16l.06.01h8.16v-.83H6.18l-.01-2.75-.02-.37.05-.34.11-.31.17-.28.25-.26.31-.23.38-.2.44-.18.51-.15.58-.12.64-.1.71-.06.77-.04.84-.02 1.27.05zm-6.3 1.98-.23.33-.08.41.08.41.23.34.33.22.41.09.41-.09.33-.22.23-.34.08-.41-.08-.41-.23-.33-.33-.22-.41-.09-.41.09zm13.09 3.95.28.06.32.12.35.18.36.27.36.35.35.47.32.59.28.73.21.88.14 1.04.05 1.23-.06 1.23-.16 1.04-.24.86-.32.71-.36.57-.4.45-.42.33-.42.24-.4.16-.36.09-.32.05-.24.02-.16-.01h-8.22v.82h5.84l.01 2.76.02.36-.05.34-.11.31-.17.29-.25.25-.31.24-.38.2-.44.17-.51.15-.58.13-.64.09-.71.07-.77.04-.84.01-1.27-.04-1.07-.14-.9-.2-.73-.25-.59-.3-.45-.33-.34-.34-.25-.34-.16-.33-.1-.3-.04-.25-.02-.2.01-.13v-5.34l.05-.64.13-.54.21-.46.26-.38.3-.32.33-.24.35-.2.35-.14.33-.1.3-.06.26-.04.21-.02.13-.01h5.84l.69-.05.59-.14.5-.21.41-.28.33-.32.27-.35.2-.36.15-.36.1-.35.07-.32.04-.28.02-.21V6.07h2.09l.14.01zm-6.47 14.25-.23.33-.08.41.08.41.23.33.33.23.41.08.41-.08.33-.23.23-.33.08-.41-.08-.41-.23-.33-.33-.23-.41-.08-.41.08z"/></svg>
      </div>
      <div class="card-content">
        <h3>Python package</h3>
        <p>Try it on a laptop, no containers</p>
        <span class="card-badge local">No Docker</span>
      </div>
      <div class="card-arrow">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
          <path d="M4,11V13H16L10.5,18.5L11.92,19.92L19.84,12L11.92,4.08L10.5,5.5L16,11H4Z"/>
        </svg>
      </div>
    </a>

    <a href="installation/docker/" class="installation-card docker">
      <div class="card-icon">
        <img src="assets/docker.svg" alt="Docker" width="24" height="24">
      </div>
      <div class="card-content">
        <h3>Docker Compose</h3>
        <p>A shared instance for a team or a demo</p>
        <span class="card-badge recommended">Recommended</span>
      </div>
      <div class="card-arrow">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
          <path d="M4,11V13H16L10.5,18.5L11.92,19.92L19.84,12L11.92,4.08L10.5,5.5L16,11H4Z"/>
        </svg>
      </div>
    </a>

    <a href="installation/kubernetes/" class="installation-card kubernetes">
      <div class="card-icon">
        <img src="assets/kubernetes.svg" alt="Kubernetes" width="24" height="24">
      </div>
      <div class="card-content">
        <h3>Kubernetes</h3>
        <p>For production environments</p>
        <span class="card-badge production">Production</span>
      </div>
      <div class="card-arrow">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
          <path d="M4,11V13H16L10.5,18.5L11.92,19.92L19.84,12L11.92,4.08L10.5,5.5L16,11H4Z"/>
        </svg>
      </div>
    </a>

    <a href="installation/cli/" class="installation-card cli">
      <div class="card-icon">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
          <path d="M20,19V7H4V19H20M20,3A2,2 0 0,1 22,5V19A2,2 0 0,1 20,21H4A2,2 0 0,1 2,19V5C2,3.89 2.9,3 4,3H20M13,17V15H18V17H13M9.58,13L5.57,9H8.4L11.7,12.3C12.09,12.69 12.09,13.33 11.7,13.72L8.42,17H5.59L9.58,13Z"/>
        </svg>
      </div>
      <div class="card-content">
        <h3>CLI Tools</h3>
        <p>For data ingestion and management</p>
        <span class="card-badge tools">Tools</span>
      </div>
      <div class="card-arrow">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
          <path d="M4,11V13H16L10.5,18.5L11.92,19.92L19.84,12L11.92,4.08L10.5,5.5L16,11H4Z"/>
        </svg>
      </div>
    </a>
  </div>

</section>

<!-- Funding Section -->
<section class="funding-section">
  <h2 class="section-heading">
      <span class="section-heading-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M4,3C2.89,3 2,3.89 2,5V15A2,2 0 0,0 4,17H12V22L15,19L18,22V17H20A2,2 0 0,0 22,15V5C22,3.89 21.1,3 20,3H4M12,5L15,7L18,5V8.5L21,10L18,11.5V15L15,13L12,15V11.5L9,10L12,8.5V5M4,5H9V7H4V5M4,9H7V11H4V9M4,13H9V15H4V13Z"/></svg></span>
      <span>Funding</span>
    </h2>

  <!-- Statement about academic and public funding in a single sentence -->
  <p class="funding-intro">Depictio is developed with the support of academic and public funding, enabling us to provide a free and open-source platform for the bioinformatics community.</p>

  <div class="funding-grid">
    <div class="funding-card">
      <img src="./assets/EN_fundedbyEU_VERTICAL_RGB_POS.png" alt="EU Logo">
      <h3>Marie Skłodowska-Curie Grant</h3>
      <p>This project has received funding from the European Union's Horizon 2020 research and innovation programme under the Marie Skłodowska-Curie grant agreement No 945405</p>
      <a href="https://marie-sklodowska-curie-actions.ec.europa.eu/" class="md-button" target="_blank">Learn More</a>
    </div>

    <div class="funding-card">
      <img src="./assets/AriseLogo300dpi.png" alt="ARISE Logo">
      <h3>ARISE Programme</h3>
      <p>ARISE is a postdoctoral research programme for technology developers, hosted at EMBL.</p>
      <a href="https://www.embl.org/about/info/arise/" class="md-button" target="_blank">Learn More</a>
    </div>

    <div class="funding-card">
      <img src="./assets/EMBL_logo_colour_DIGITAL.png" alt="EMBL Logo">
      <h3>EMBL</h3>
      <p>The European Molecular Biology Laboratory is Europe's flagship laboratory for the life sciences.</p>
      <a href="https://www.embl.org/" class="md-button" target="_blank">Learn More</a>
    </div>
  </div>
</section>

<!-- Academic Partners Section -->
<section class="partners-section">
  <h2 class="section-heading">
      <span class="section-heading-icon"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M12,3L1,9L12,15L21,10.09V17H23V9M5,13.18V17.18L12,21L19,17.18V13.18L12,17L5,13.18Z"/></svg></span>
      <span>Academic Partners</span>
    </h2>
  <div class="partners-container">
    <div class="partner-card">
      <img src="./assets/scilifelab_logo.png" alt="SciLifeLab Logo">
      <h3>SciLifeLab Data Centre</h3>
      <p>SciLifeLab Data Centre provides data-driven life science research infrastructure and expertise to accelerate open science in Sweden and beyond.</p>
      <a href="https://www.scilifelab.se/data/" class="md-button" target="_blank">Learn More</a>
    </div>
  </div>
</section>

<!-- Technology Stack Section -->
<section class="tech-section">
  <div class="container text-center">
    <h2 class="section-heading">
      <span>Powered by Modern Technologies</span>
    </h2>
    <div class="tech-badges">
      <a href="https://react.dev/" target="_blank" rel="noopener" class="tech-badge react">
        <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/react/react-original.svg" alt="React">
        <span>React</span>
      </a>
      <a href="https://fastapi.tiangolo.com/" target="_blank" rel="noopener" class="tech-badge fastapi">
        <img src="https://fastapi.tiangolo.com/img/icon-white.svg" alt="FastAPI">
        <span>FastAPI</span>
      </a>
      <a href="https://www.mongodb.com/" target="_blank" rel="noopener" class="tech-badge mongodb">
        <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/mongodb/mongodb-original.svg" alt="MongoDB">
        <span>MongoDB</span>
      </a>
      <a href="https://github.com/seaweedfs/seaweedfs" target="_blank" rel="noopener" class="tech-badge minio">
        <img src="https://raw.githubusercontent.com/seaweedfs/seaweedfs/master/note/seaweedfs.png" alt="SeaweedFS">
        <span>SeaweedFS</span>
      </a>
      <a href="https://pola.rs/" target="_blank" rel="noopener" class="tech-badge polars">
        <img src="https://raw.githubusercontent.com/pola-rs/polars-static/master/logos/polars-logo-dark.svg" alt="Polars">
        <span>Polars</span>
      </a>
    </div>
  </div>
</section>

<style>
  /* CSS Variables for Theme Compatibility */
  :root {
    --depictio-purple: #9966cc;
    --depictio-violet: #7a5dc7;
    --depictio-blue: #6495ed;
    --depictio-teal: #45b8ac;
    --depictio-green: #8bc34a;
    --depictio-yellow: #f9cb40;
    --depictio-orange: #f68b33;
    --depictio-pink: #e6779f;
    --depictio-red: #e53935;
  }

  /* Dark theme support */
  [data-md-color-scheme="slate"] {
    --md-primary-fg-color: var(--depictio-blue);
    --md-accent-fg-color: var(--depictio-purple);
  }

  /* Light theme logo visibility */
  [data-md-color-scheme="default"] .logo-light {
    display: none;
  }

  [data-md-color-scheme="default"] .logo-dark {
    display: block;
  }

  /* Dark theme logo visibility */
  [data-md-color-scheme="slate"] .logo-dark {
    display: none;
  }

  [data-md-color-scheme="slate"] .logo-light {
    display: block;
  }

  /* nf-core logo theme support */
  [data-md-color-scheme="default"] .nf-core-dark {
    display: none;
  }

  [data-md-color-scheme="default"] .nf-core-light {
    display: block;
  }

  [data-md-color-scheme="slate"] .nf-core-light {
    display: none;
  }

  [data-md-color-scheme="slate"] .nf-core-dark {
    display: block;
  }

.md-button {
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.md-button svg {
  vertical-align: middle;
  margin-top: -1px; /* Fine-tune vertical position */
}

.md-button--primary {
  background-color: #9966CC !important;
  border-color: #9966CC !important;
  color: white !important;
}

.md-button--primary:hover {
  background-color: #9966CC !important;
  border-color: #9966CC !important;
}
.md-button--secondary {
  background-color: #8BC34A !important;
  border-color: #8BC34A !important;
  color: white !important;
}

.md-button--secondary:hover {
  background-color: #8BC34A !important;
  border-color: #8BC34A !important;
}
</style>

<style>
/* Funding Grid */
.funding-grid {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 1.5rem;
  margin: 2rem 0;
}

.funding-card {
  flex: 1 1 250px;
  padding: 1.5rem;
  border-radius: 12px;
  border: 1px solid var(--md-default-fg-color--lightest);
  box-shadow: 0 4px 12px rgba(0,0,0,0.08);
  transition: transform 0.45s cubic-bezier(0.22, 0.61, 0.36, 1),
              box-shadow 0.45s cubic-bezier(0.22, 0.61, 0.36, 1),
              border-color 0.45s ease;
  text-align: center;
  display: flex;
  flex-direction: column;
  background-color: var(--md-default-bg-color);
}

[data-md-color-scheme="slate"] .funding-card {
  box-shadow: 0 4px 12px rgba(0,0,0,0.3);
}

.funding-card:hover {
  transform: translateY(-6px);
  box-shadow: 0 18px 38px -14px rgba(0,0,0,0.22);
  border-color: var(--md-default-fg-color--lighter);
}

[data-md-color-scheme="slate"] .funding-card:hover {
  box-shadow: 0 18px 38px -14px rgba(0,0,0,0.6);
}

.funding-card img {
  height: 100px;
  object-fit: contain;
  margin-bottom: 10px;
  margin-left: auto;
  margin-right: auto;
}

.funding-card h3 {
  margin-top: 0.5rem;
  margin-bottom: 0.5rem;
}

.funding-card p {
  flex: 1;
  font-size: 0.9rem;
  color: var(--md-default-fg-color--light);
}

.funding-card a {
  margin-top: 1rem;
  align-self: center;
}

/* Partners Section */
.partners-container {
  display: flex;
  justify-content: center;
  margin: 2rem 0;
}

.partner-card {
  max-width: 500px;
  padding: 1.5rem;
  border-radius: 12px;
  border: 1px solid var(--md-default-fg-color--lightest);
  box-shadow: 0 4px 12px rgba(0,0,0,0.08);
  transition: transform 0.45s cubic-bezier(0.22, 0.61, 0.36, 1),
              box-shadow 0.45s cubic-bezier(0.22, 0.61, 0.36, 1),
              border-color 0.45s ease;
  text-align: center;
  display: flex;
  flex-direction: column;
  background-color: var(--md-default-bg-color);
}

[data-md-color-scheme="slate"] .partner-card {
  box-shadow: 0 4px 12px rgba(0,0,0,0.3);
}

.partner-card:hover {
  transform: translateY(-6px);
  box-shadow: 0 18px 38px -14px rgba(0,0,0,0.22);
  border-color: var(--md-default-fg-color--lighter);
}

[data-md-color-scheme="slate"] .partner-card:hover {
  box-shadow: 0 18px 38px -14px rgba(0,0,0,0.6);
}

.partner-card img {
  height: 60px;
  object-fit: contain;
  margin-bottom: 10px;
  margin-left: auto;
  margin-right: auto;
}

.partner-card h3 {
  margin-top: 0.5rem;
  margin-bottom: 0.5rem;
}

.partner-card p {
  flex: 1;
  color: var(--md-default-fg-color--light);
}

.partner-card a {
  margin-top: 1rem;
  align-self: center;
}

@media (max-width: 768px) {
  .funding-grid {
    flex-direction: column;
  }

  .funding-card {
    max-width: 100%;
  }
}
</style>

<style>
  /* Base Styles */
  .container {
    max-width: 800px;
    margin: 0 auto;
    padding: 0 1rem;
  }

  section {
    margin: 3rem 0;
  }

  /* Hero Section */
  .hero-section {
    text-align: center;
  }

  .hero-section img {
    margin-bottom: 1.5rem;
    display: block;
    margin-left: auto;
    margin-right: auto;
  }

  .hero-demo {
    margin: 2rem 0;
  }

  /* The overview video, 16:9; its src is set by javascripts/theme-video.js. */
  .hero-video {
    position: relative;
    padding-top: 56.25%;
  }

  .hero-video iframe {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    border: 0;
  }

  .demo-image {
    max-width: 100%;
    border-radius: 8px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
  }

  .live-demo-info {
    color: var(--md-default-fg-color);
    padding: 0;
    margin: 0.5rem 0 0.25rem 0;
    text-align: center;
  }

  .demo-header-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.5rem;
  }

  .demo-badge {
    display: inline-flex;
    align-items: center;
    gap: 16px;
    padding: 16px 28px 16px 32px;
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--md-default-fg-color);
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.8) 0%, rgba(255, 255, 255, 0.4) 100%);
    border: 1px solid rgba(255, 255, 255, 0.6);
    border-radius: 50px;
    backdrop-filter: blur(10px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1), inset 0 1px 0 rgba(255, 255, 255, 0.8);
    transition: all 0.3s ease;
    text-decoration: none;
  }

  [data-md-color-scheme="slate"] .demo-badge {
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.1) 0%, rgba(255, 255, 255, 0.05) 100%);
    border: 1px solid rgba(255, 255, 255, 0.2);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.3), inset 0 1px 0 rgba(255, 255, 255, 0.1);
  }

  .demo-badge:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.15), inset 0 1px 0 rgba(255, 255, 255, 0.9);
  }

  .live-indicator {
    width: 10px;
    height: 10px;
    background: #4ade80;
    border-radius: 50%;
    animation: pulse 2s infinite;
  }

  @keyframes pulse {
    0% {
      box-shadow: 0 0 0 0 rgba(74, 222, 128, 0.7);
    }
    70% {
      box-shadow: 0 0 0 10px rgba(74, 222, 128, 0);
    }
    100% {
      box-shadow: 0 0 0 0 rgba(74, 222, 128, 0);
    }
  }

  .demo-description {
    margin: 0 0 0.3rem 0;
    font-size: 0.9rem;
    font-weight: 500;
  }

  .demo-note {
    margin: 0;
    font-size: 0.65rem;
    opacity: 0.8;
    font-style: italic;
  }

  .try-it-banner {
    display: flex;
    align-items: center;
    gap: 6px;
    background: rgba(255, 255, 255, 0.25);
    padding: 6px 12px;
    border-radius: 16px;
    border: 1px solid rgba(255, 255, 255, 0.3);
    transition: all 0.3s ease;
    cursor: pointer;
  }

  .try-it-banner:hover {
    background: rgba(255, 255, 255, 0.3);
    transform: translateY(2px);
  }

  .try-it-text {
    font-weight: 600;
    font-size: 0.8rem;
    color: white;
  }

  .try-it-arrow {
    width: 14px;
    height: 14px;
    color: white;
    transition: transform 0.3s ease;
  }

  .try-it-banner:hover .try-it-arrow {
    transform: translateY(2px);
  }

  .live-demo-section {
    margin: 2rem 0;
    padding: 0 2rem;
  }

  .hero-iframe-demo {
    margin: 1rem auto 2rem auto;
    position: relative;
    max-width: 1200px;
  }

  .hero-iframe-demo iframe {
    border-radius: 8px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
  }

  .demo-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 12px 20px;
    border-radius: 8px 8px 0 0;
    position: relative;
    z-index: 11;
    width: 100%;
    box-sizing: border-box;
  }

  .demo-header-content {
    display: flex;
    justify-content: space-between;
    align-items: center;
    max-width: none;
    width: 100%;
  }

  .demo-header-left {
    display: flex;
    align-items: center;
    gap: 10px;
  }

  .demo-title {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    font-weight: 500;
    font-size: 1rem;
    letter-spacing: 0.5px;
  }

  .close-btn {
    background: rgba(255, 255, 255, 0.2);
    color: white;
    border: none;
    border-radius: 4px;
    padding: 6px;
    cursor: pointer;
    transition: background-color 0.3s ease;
    display: flex;
    align-items: center;
    justify-content: center;
  }

  .close-btn:hover {
    background: rgba(255, 255, 255, 0.3);
  }

  .fullscreen-btn {
    position: absolute;
    top: 10px;
    right: 10px;
    z-index: 10;
    background: rgba(0, 0, 0, 0.7);
    color: white;
    border: none;
    border-radius: 4px;
    padding: 8px;
    cursor: pointer;
    transition: background-color 0.3s ease;
    display: flex;
    align-items: center;
    justify-content: center;
  }

  .fullscreen-btn:hover {
    background: rgba(0, 0, 0, 0.9);
  }

  .hero-iframe-demo.fullscreen {
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    width: 100vw !important;
    height: 100vh !important;
    z-index: 9999 !important;
    margin: 0 !important;
    padding: 0 !important;
    background: black !important;
    border-radius: 0 !important;
    overflow: hidden !important;
    max-width: none !important;
    box-sizing: border-box !important;
  }

  .hero-iframe-demo.fullscreen::before {
    display: none !important;
  }

  .hero-iframe-demo.fullscreen .demo-header {
    display: block !important;
    position: relative !important;
    width: 100% !important;
    height: 60px !important;
    border-radius: 0 !important;
    box-sizing: border-box !important;
  }

  .hero-iframe-demo.fullscreen iframe {
    width: 100vw !important;
    height: calc(100vh - 60px) !important;
    border-radius: 0 !important;
    zoom: 1 !important;
    position: relative !important;
    left: 0 !important;
    top: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
    box-sizing: border-box !important;
  }

  .hero-iframe-demo.fullscreen .fullscreen-btn {
    display: none;
  }

  /* The hero statement: one large, tight headline over a quieter line. It
     stays inside the page's own 800px column, so it reads centred; rather
     than forcing single lines, `text-wrap: balance` spreads the words evenly
     across however many lines the viewport gives, which is what keeps a
     wrapped headline looking deliberate. */
  .hero-description {
    font-size: clamp(1.35rem, 2.6vw, 1.75rem);
    font-weight: 600;
    line-height: 1.25;
    letter-spacing: -0.02em;
    text-wrap: balance;
    margin: 0 auto 2rem;
    max-width: 54ch;
  }

  .hero-subtext {
    font-size: 1.05rem;
    font-weight: 400;
    line-height: 1.55;
    letter-spacing: 0;
    color: var(--md-default-fg-color--light);
    display: block;
    /* `pretty` rather than `balance`: this line is short enough to sit on one
       line, and balancing would split it in two to even out the ragged edge. */
    text-wrap: pretty;
    margin: 1rem auto 0;
    max-width: 78ch;
  }


  /* Dashboard Components Section */
  .components-section {
    padding: 1.5rem 2rem 3rem 2rem;
    margin: 0 -2rem;
  }

  .components-content {
    max-width: 1200px;
    margin: 0 auto;
    text-align: center;
  }

  /* The showcase breaks out of the page column, up to 1320px, so the live
     components get room. */
  @media (min-width: 1100px) {
    .components-section {
      width: min(100vw - 3rem, 1320px);
      margin-left: calc(50% - min(50vw - 1.5rem, 660px));
      margin-right: 0;
      padding-left: 0;
      padding-right: 0;
    }

    .components-section .components-content {
      max-width: none;
    }
  }

  .components-description {
    font-size: 1.2rem;
    color: var(--md-default-fg-color--light);
    margin-bottom: 2.5rem;
    max-width: 600px;
    margin-left: auto;
    margin-right: auto;
  }

  /* Far below the fold: skip its layout and paint, and so its lazy image,
     until it comes near. */
  .components-section {
    content-visibility: auto;
    contain-intrinsic-size: auto 1000px;
  }

  /* Dashboard Components: tabs on the left, the selected component on the
     right. The script adds .is-enhanced; without it every panel is shown,
     stacked, and the tabs and example pills (which need JS) are hidden. */
  .cshow {
    display: grid;
    gap: 1.25rem;
    text-align: left;
  }

  .cshow.is-enhanced {
    grid-template-columns: 220px minmax(0, 1fr);
    align-items: start;
  }

  .cshow > * {
    min-width: 0;
  }

  .cshow-panel[hidden] {
    display: none;
  }

  .cshow-tabs,
  .cshow-examples {
    display: none;
  }

  .cshow.is-enhanced .cshow-tabs {
    display: flex;
    flex-direction: column;
    gap: 0.3rem;
  }

  .md-typeset .cshow-tab {
    display: flex;
    align-items: center;
    gap: 0.7rem;
    width: 100%;
    padding: 0.5rem 0.7rem;
    border: 1px solid transparent;
    border-radius: 12px;
    background: none;
    color: var(--md-default-fg-color);
    font: inherit;
    text-align: left;
    cursor: pointer;
    transition: background-color 0.2s, border-color 0.2s;
  }

  .md-typeset .cshow-tab:hover {
    background: color-mix(in srgb, var(--c-accent) 7%, transparent);
  }

  .md-typeset .cshow-tab[aria-selected="true"] {
    border-color: color-mix(in srgb, var(--c-accent) 45%, transparent);
    background: color-mix(in srgb, var(--c-accent) 11%, var(--md-default-bg-color));
  }

  .cshow-tab:focus-visible,
  .cshow-ex:focus-visible,
  .cshow-panel:focus-visible,
  .cshow-shot a:focus-visible {
    outline: 2px solid var(--c-accent);
    outline-offset: 2px;
  }

  .cshow-icon {
    flex: none;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 34px;
    height: 34px;
    border-radius: 9px;
    color: var(--c-accent);
    background: color-mix(in srgb, var(--c-accent) 14%, transparent);
  }

  .cshow-icon svg {
    width: 20px;
    height: 20px;
  }

  .cshow-tab[aria-selected="true"] .cshow-icon {
    color: #fff;
    background: var(--c-accent);
  }

  /* MultiQC keeps its logo's own ink: near black on light, white on dark. */
  :root {
    --mqc-ink: #201637;
  }

  [data-md-color-scheme="slate"] {
    --mqc-ink: #f3f0fa;
  }

  [data-md-color-scheme="slate"] #cshow-tab-multiqc[aria-selected="true"] .cshow-icon {
    color: #201637;
  }

  .cshow-tab-text {
    display: flex;
    flex-direction: column;
    min-width: 0;
    line-height: 1.3;
  }

  .cshow-tab-text b {
    font-size: 0.95rem;
  }

  .cshow-tab-text small {
    font-size: 0.76rem;
    color: var(--md-default-fg-color--light);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .cshow-panel {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
    min-width: 0;
    padding: 1rem;
    border-radius: 14px;
    border: 1px solid var(--md-default-fg-color--lightest);
    border-top: 3px solid var(--c-accent);
    background: var(--md-default-bg-color);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.06);
  }

  [data-md-color-scheme="slate"] .cshow-panel {
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  }

  .md-typeset .cshow-heading {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    margin: 0;
    font-size: 1.1rem;
  }

  /* The tabs already name the panel */
  .cshow.is-enhanced .cshow-heading {
    display: none;
  }

  .cshow.is-enhanced .cshow-examples {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
    min-height: 1.9rem;
  }

  /* Examples sorted by what they show, one labelled row per group */
  .cshow-exgroup {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.4rem;
    width: 100%;
  }

  .cshow-exgroup > b {
    min-width: 6.5rem;
    color: var(--md-default-fg-color--light);
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    text-transform: uppercase;
  }

  .md-typeset .cshow-ex {
    padding: 0.25rem 0.75rem;
    border-radius: 999px;
    border: 1px solid color-mix(in srgb, var(--c-accent) 35%, transparent);
    background: none;
    color: var(--md-default-fg-color);
    font: inherit;
    font-size: 0.8rem;
    line-height: 1.3;
    cursor: pointer;
  }

  .md-typeset .cshow-ex[aria-pressed="true"] {
    border-color: var(--c-accent);
    background: var(--c-accent);
    color: #fff;
  }

  /* A fixed box, so switching tab or example never moves the page */
  .cshow-stage {
    position: relative;
    aspect-ratio: 16 / 10;
    border-radius: 10px;
    overflow: hidden;
    background: color-mix(in srgb, var(--c-accent) 5%, var(--md-default-bg-color));
  }

  /* .md-typeset figure is a fit-content flex column; undo that. */
  .md-typeset .cshow-shot {
    position: absolute;
    inset: 0;
    display: block;
    width: auto;
    margin: 0;
    max-width: none;
  }

  .md-typeset .cshow-shot[hidden] {
    display: none;
  }

  .md-typeset .cshow-shot a {
    position: absolute;
    inset: 0;
    display: block;
    padding: 0.75rem;
    cursor: zoom-in;
  }

  /* One link per theme; the other is display:none, so its lazy image is never
     fetched. */
  .cshow-dark,
  [data-md-color-scheme="slate"] .cshow-light {
    display: none !important;
  }

  [data-md-color-scheme="slate"] .cshow-dark {
    display: block !important;
  }

  .md-typeset .cshow-shot img {
    width: 100%;
    height: 100%;
    object-fit: contain;
    border-radius: 6px;
  }

  /* A live example: the exported component (or a grid of them, or a video)
     over its screenshot, which stays as the poster until it has loaded. */
  .cshow-live {
    position: absolute;
    top: 0;
    left: 0;
    display: grid;
    width: 100%;
    height: 100%;
    border: 0;
    opacity: 0;
    transition: opacity 0.25s ease;
  }

  /* Live components drawn at 85%, so more of each fits the stage. Scaling the
     box (not the frames' content) keeps pointer events exact. */
  @media (min-width: 761px) {
    div.cshow-live {
      width: calc(100% / 0.85);
      height: calc(100% / 0.85);
      transform: scale(0.85);
      transform-origin: 0 0;
    }
  }

  .cshow-live.is-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .cshow-live.is-rows {
    grid-template-columns: minmax(0, 1fr);
  }

  .cshow-live.is-pair {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  /* Text reads at a line length, not at the width of a plot. */
  #cshow-text .cshow-stage {
    width: 100%;
    max-width: 820px;
    margin-inline: auto;
  }

  @media (min-width: 761px) {
    #cshow-text .cshow-stage {
      aspect-ratio: 16 / 10.5;
    }

    #cshow-text .cshow-stage:has(> [data-live-layout="pair"]:not([hidden])) {
      aspect-ratio: 16 / 7.6;
    }
  }

  .cshow-live.is-cols-3 {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }

  /* Rows of cards at their own height; the stage takes the rows' height. */
  .cshow-live.is-cols-4 {
    grid-template-columns: repeat(4, minmax(0, 1fr));
    align-content: center;
    gap: 0.75rem;
    padding: 0.75rem;
  }

  .cshow-live.is-cols-4 iframe {
    height: 10rem;
  }

  .cshow-stage:has(> [data-live-layout="cols-4"]:not([hidden])) {
    aspect-ratio: 16 / 5.4;
  }

  /* Linked example: filters on the left, the cards and the plot they drive */
  .cshow-live.is-linked {
    grid-template-columns: minmax(0, 1fr) minmax(0, 3.2fr);
    grid-template-rows: auto minmax(0, 1fr);
    gap: 0.6rem;
    padding: 0.75rem;
  }

  .cshow-linked-filters {
    display: flex;
    grid-row: 1 / 3;
    flex-direction: column;
    gap: 0.25rem;
  }

  .cshow-linked-filters iframe {
    width: 100%;
    border: 0;
  }

  .cshow-linked-filters iframe:first-child {
    flex: none;
    height: 6.2rem;
  }

  .cshow-linked-filters iframe:last-child {
    flex: 1;
  }

  .cshow-linked-cards {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0.6rem;
    height: 9.5rem;
  }

  .cshow-slot,
  .cshow-linked-plot {
    position: relative;
  }

  .cshow-linked-plot > .cshow-slot {
    height: 100%;
  }

  .cshow-slot iframe {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    border: 0;
    opacity: 0;
    transition: opacity 0.2s ease;
  }

  .cshow-slot iframe.is-shown {
    opacity: 1;
  }

  .md-typeset .cshow-more {
    margin: 1rem 0 0;
    color: var(--md-default-fg-color--light);
    font-size: 0.85rem;
    text-align: center;
  }

  .cshow-live iframe {
    width: 100%;
    height: 100%;
    border: 0;
  }

  video.cshow-live {
    object-fit: contain;
    padding: 0.75rem;
  }

  .cshow-shot.is-live .cshow-live {
    opacity: 1;
  }

  .cshow-shot.is-live a {
    visibility: hidden;
  }

  .cshow-empty {
    position: absolute;
    inset: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 0.5rem;
    color: var(--md-default-fg-color--light);
  }

  .cshow-empty .cshow-icon {
    width: 64px;
    height: 64px;
    border-radius: 18px;
    color: #fff;
    background: var(--c-accent);
  }

  .cshow-empty .cshow-icon svg {
    width: 34px;
    height: 34px;
  }

  .md-typeset .cshow-empty p {
    margin: 0;
    font-size: 0.85rem;
  }

  .md-typeset ul.cshow-points {
    margin: 0;
    padding: 0;
    list-style: none;
    display: grid;
    gap: 0.25rem;
    min-height: 4.6rem;
    font-size: 0.86rem;
    line-height: 1.45;
    color: var(--md-default-fg-color--light);
  }

  .md-typeset ul.cshow-points li {
    position: relative;
    margin: 0;
    padding-left: 1.1rem;
  }

  .md-typeset ul.cshow-points li::before {
    content: "";
    position: absolute;
    left: 0.15rem;
    top: 0.55em;
    width: 0.4rem;
    height: 0.4rem;
    border-radius: 2px;
    background: var(--c-accent);
  }

  .md-typeset .cshow-docs {
    align-self: flex-start;
    font-size: 0.88rem;
    font-weight: 600;
    color: var(--c-accent);
    white-space: nowrap;
  }

  @media (max-width: 768px) {
    .components-section {
      padding: 1rem 0 2rem;
      margin: 0;
    }
  }

  /* Narrow: the tabs become a row of pills that scrolls on its own. */
  @media (max-width: 860px) {
    .cshow.is-enhanced {
      grid-template-columns: minmax(0, 1fr);
    }

    .cshow.is-enhanced .cshow-tabs {
      flex-direction: row;
      gap: 0.4rem;
      overflow-x: auto;
      overscroll-behavior-x: contain;
      scrollbar-width: none;
      padding-bottom: 0.2rem;
    }

    .cshow-tabs::-webkit-scrollbar {
      display: none;
    }

    .md-typeset .cshow-tab {
      flex: none;
      width: auto;
      gap: 0.45rem;
      padding: 0.3rem 0.8rem 0.3rem 0.35rem;
      border-radius: 999px;
      border-color: var(--md-default-fg-color--lightest);
    }

    .cshow-tab .cshow-icon {
      width: 26px;
      height: 26px;
      border-radius: 50%;
    }

    .cshow-tab .cshow-icon svg {
      width: 16px;
      height: 16px;
    }

    .cshow-tab-text small {
      display: none;
    }

    .cshow-tab-text b {
      font-size: 0.85rem;
      white-space: nowrap;
    }

    .md-typeset ul.cshow-points {
      min-height: 0;
    }
  }

  @media (max-width: 760px) {
    .cshow-live.is-cols-4 {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    /* Stacked text blocks need the height of their lines on a phone. */
    .cshow-stage:has(> [data-live-layout="rows"]:not([hidden])),
    .cshow-stage:has(> [data-live-layout="pair"]:not([hidden])) {
      aspect-ratio: 1 / 2.4;
    }

    .cshow-live.is-pair {
      grid-template-columns: minmax(0, 1fr);
    }

    .cshow-stage:has(> [data-live-layout="cols-4"]:not([hidden])) {
      aspect-ratio: 1 / 1.05;
    }

    /* Filters on top, then the cards two by two, then the plot */
    .cshow-live.is-linked {
      grid-template-columns: minmax(0, 1fr);
      grid-template-rows: auto auto minmax(0, 1fr);
    }

    .cshow-linked-filters {
      grid-row: auto;
      flex-direction: row;
    }

    .cshow-linked-filters iframe:first-child,
    .cshow-linked-filters iframe:last-child {
      flex: 1;
      height: 6.2rem;
    }

    .cshow-linked-cards {
      grid-template-columns: repeat(2, minmax(0, 1fr));
      height: 19.6rem;
    }

    .cshow-stage:has(> [data-live-linked]:not([hidden])) {
      aspect-ratio: 1 / 1.6;
    }
  }

  @media (max-width: 560px) {
    .cshow-stage {
      aspect-ratio: 4 / 3.4;
    }

    .cshow-live.is-cols-4 iframe {
      height: 12.5rem;
    }

    .cshow-stage:has(> [data-live-layout="cols-4"]:not([hidden])) {
      aspect-ratio: 1 / 2.55;
    }

    .cshow-linked-filters {
      flex-direction: column;
    }

    .cshow-linked-cards {
      height: 24rem;
    }

    .cshow-stage:has(> [data-live-linked]:not([hidden])) {
      aspect-ratio: 1 / 3.4;
    }

    .cshow-panel {
      padding: 0.75rem;
    }

    .md-typeset .cshow-shot a {
      padding: 0.4rem;
    }
  }

  /* Depictio in numbers */
  .kpi-section {
    padding: 1.5rem 0 3rem;
  }

  .kpi-content {
    max-width: 1200px;
    margin: 0 auto;
    text-align: center;
  }

  .kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 1rem;
    margin-top: 2rem;
    text-align: left;
  }

  .kpi-tile {
    display: flex;
    flex-direction: column;
    gap: 0.35rem;
    min-width: 0;
    padding: 1.25rem 1.25rem 1rem;
    border-radius: 14px;
    border: 1px solid var(--md-default-fg-color--lightest);
    border-top: 3px solid var(--kpi-accent);
    background: var(--md-default-bg-color);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.06);
  }

  [data-md-color-scheme="slate"] .kpi-tile {
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  }

  .md-typeset .kpi-figure {
    margin: 0;
    display: flex;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 0.2rem 0.6rem;
    line-height: 1;
  }

  .kpi-figure > .kpi-num {
    font-size: 2.9rem;
    font-weight: 800;
    letter-spacing: -0.03em;
    color: var(--kpi-accent);
  }

  .kpi-num {
    font-variant-numeric: tabular-nums;
  }

  .kpi-figure-sub {
    font-size: 1rem;
    font-weight: 600;
    color: var(--md-default-fg-color--light);
  }

  .kpi-figure-sub .kpi-num {
    color: var(--md-default-fg-color);
  }

  .md-typeset .kpi-label {
    margin: 0.15rem 0 0;
    font-size: 1rem;
    font-weight: 700;
    line-height: 1.35;
    color: var(--md-default-fg-color);
  }

  .md-typeset .kpi-sub {
    margin: -0.2rem 0 0;
    font-size: 0.85rem;
    color: var(--md-default-fg-color--light);
  }

  .kpi-example {
    margin: 0.6rem 0 0.4rem;
    min-height: 74px;
  }

  /* Template and tool logos scroll by in four rows, the visualization
     thumbnails in two, each row the opposite way to the one above, and stop
     under the pointer. hooks/landing_stats.py prints each row twice so the
     loop has no seam. */
  .kpi-marquee {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 0.45rem;
    overflow: hidden;
    -webkit-mask-image: linear-gradient(to right, transparent, #000 8%, #000 92%, transparent);
    mask-image: linear-gradient(to right, transparent, #000 8%, #000 92%, transparent);
  }

  .kpi-marquee-track {
    display: flex;
    width: max-content;
    animation: kpi-marquee 80s linear infinite;
  }

  .kpi-marquee-reverse .kpi-marquee-track {
    animation-direction: reverse;
  }

  .kpi-marquee:hover .kpi-marquee-track,
  .kpi-marquee:focus-within .kpi-marquee-track {
    animation-play-state: paused;
  }

  @keyframes kpi-marquee {
    to { transform: translateX(-50%); }
  }

  .md-typeset ul.kpi-logos {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    margin: 0;
    padding: 0 0.5rem 0 0;
    list-style: none;
  }

  .md-typeset ul.kpi-logos li {
    flex: none;
    margin: 0;
  }

  .md-typeset ul.kpi-logos img {
    display: block;
    max-width: none;
  }

  /* nf-core logos: one per theme, the other never fetched */
  .md-typeset .kpi-templates a {
    display: block;
    padding: 0.2rem 0.3rem;
    border-radius: 8px;
  }

  .md-typeset .kpi-templates a:hover,
  .md-typeset .kpi-templates a:focus-visible {
    background: color-mix(in srgb, var(--kpi-accent) 12%, transparent);
  }

  .kpi-templates img {
    height: 28px;
    width: auto;
  }

  .kpi-logo-dark,
  [data-md-color-scheme="slate"] .kpi-logo-light {
    display: none !important;
  }

  [data-md-color-scheme="slate"] .kpi-logo-dark {
    display: block !important;
  }

  /* Tools: the official logo on a white pill, so it reads in both themes;
     a plain name where there is no logo. */
  .md-typeset .kpi-tools li.kpi-tool {
    display: flex;
    align-items: center;
    gap: 0.35rem;
    height: 32px;
    padding: 0 0.7rem;
    border-radius: 999px;
    font-size: 0.78rem;
    font-family: var(--md-code-font-family);
    white-space: nowrap;
    color: var(--md-default-fg-color);
    background: color-mix(in srgb, var(--kpi-accent) 14%, transparent);
  }

  .md-typeset .kpi-tools li.kpi-tool-logo {
    padding: 0 0.6rem;
    color: #24292f;
    background: #fff;
    border: 1px solid var(--md-default-fg-color--lightest);
  }

  .kpi-tools img {
    height: 22px;
    width: auto;
  }

  .kpi-bar {
    display: flex;
    height: 12px;
    border-radius: 6px;
    overflow: hidden;
    gap: 2px;
  }

  .kpi-seg { display: block; height: 100%; }
  .kpi-seg-card { background: var(--depictio-teal); }
  .kpi-seg-advanced_viz { background: #d6336c; }
  .kpi-seg-table { background: var(--depictio-blue); }
  .kpi-seg-figure { background: var(--depictio-purple); }
  .kpi-seg-interactive { background: var(--depictio-green); }
  .kpi-seg-multiqc { background: var(--mqc-ink); }

  /* Two columns when they fit, one when the tile is narrow */
  .md-typeset ul.kpi-legend {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(7.5rem, 1fr));
    gap: 0.15rem 0.9rem;
    margin: 0.6rem 0 0;
    padding: 0;
    list-style: none;
    font-size: 0.75rem;
    color: var(--md-default-fg-color--light);
  }

  .md-typeset ul.kpi-legend li {
    margin: 0;
    display: flex;
    align-items: center;
    gap: 0.35rem;
    min-width: 0;
  }

  .kpi-legend-name {
    min-width: 0;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }

  .md-typeset ul.kpi-legend b {
    margin-left: auto;
    font-variant-numeric: tabular-nums;
    color: var(--md-default-fg-color);
  }

  .kpi-dot {
    width: 0.55rem;
    height: 0.55rem;
    border-radius: 2px;
    flex: none;
  }

  .md-typeset .kpi-viz a {
    display: block;
  }

  .md-typeset .kpi-viz img {
    width: 112px;
    height: 84px;
    object-fit: cover;
    object-position: center top;
    border-radius: 6px;
    border: 1px solid var(--md-default-fg-color--lightest);
  }

  .md-typeset .kpi-viz a:hover img,
  .md-typeset .kpi-viz a:focus-visible img {
    border-color: var(--kpi-accent);
  }

  .kpi-viz-dark,
  [data-md-color-scheme="slate"] .kpi-viz-light {
    display: none !important;
  }

  [data-md-color-scheme="slate"] .kpi-viz-dark {
    display: block !important;
  }

  .md-typeset .kpi-link {
    margin-top: auto;
    padding-top: 0.4rem;
    white-space: nowrap;
    font-size: 0.88rem;
    font-weight: 600;
    color: var(--kpi-accent);
  }

  .md-typeset .kpi-stamp {
    margin: 1rem 0 0;
    font-size: 0.78rem;
    color: var(--md-default-fg-color--light);
  }

  @media (max-width: 1100px) {
    .kpi-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }

  @media (max-width: 768px) {
    .kpi-section {
      padding: 1rem 0 2rem;
    }
  }

  @media (max-width: 560px) {
    .kpi-grid {
      grid-template-columns: minmax(0, 1fr);
    }
  }

  /* No motion: the logos wrap in place, the first rows shown. */
  @media (prefers-reduced-motion: reduce) {
    .kpi-marquee {
      max-height: 118px;
      -webkit-mask-image: linear-gradient(to bottom, #000 75%, transparent);
      mask-image: linear-gradient(to bottom, #000 75%, transparent);
    }

    .kpi-marquee-row + .kpi-marquee-row,
    .md-typeset ul.kpi-logos[aria-hidden="true"] {
      display: none;
    }

    .kpi-marquee-track {
      animation: none;
      width: auto;
    }

    .md-typeset ul.kpi-logos {
      flex-wrap: wrap;
    }
  }

  /* Workflow Section */
  .workflow-section {
    padding: 1.5rem 2rem 3rem 2rem;
    margin: 0 -2rem;
    border-radius: 0;
  }

  .workflow-content {
    max-width: 1000px;
    margin: 0 auto;
    text-align: center;
  }

  /* Tools Catalog section */
  .catalog-landing-section {
    padding: 3rem 2rem;
  }

  .catalog-landing-content {
    max-width: 1100px;
    margin: 0 auto;
    text-align: center;
  }

  .catalog-landing-description {
    font-size: 1.2rem;
    color: var(--md-default-fg-color--light);
    max-width: 720px;
    margin: 0 auto 2.5rem auto;
    line-height: 1.6;
  }

  .catalog-landing-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 1.5rem;
  }

  .catalog-landing-card {
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    gap: 0.75rem;
    padding: 1.75rem 1.5rem;
    border-radius: 12px;
    background: var(--md-default-bg-color);
    border: 1px solid var(--md-default-fg-color--lightest);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
    transition: transform 0.45s cubic-bezier(0.22, 0.61, 0.36, 1),
                box-shadow 0.45s cubic-bezier(0.22, 0.61, 0.36, 1),
                border-color 0.45s ease;
    color: inherit;
  }

  [data-md-color-scheme="slate"] .catalog-landing-card {
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  }

  .catalog-landing-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 18px 38px -14px rgba(0, 0, 0, 0.22);
    border-color: var(--md-default-fg-color--lighter);
    color: inherit;
  }

  [data-md-color-scheme="slate"] .catalog-landing-card:hover {
    box-shadow: 0 18px 38px -14px rgba(0, 0, 0, 0.6);
  }

  .catalog-landing-icon {
    width: 48px;
    height: 48px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #fff;
  }

  .catalog-landing-icon svg {
    width: 26px;
    height: 26px;
  }

  .catalog-landing-card h4 {
    margin: 0;
    font-size: 1.15rem;
    font-weight: 700;
    color: var(--md-default-fg-color);
  }

  .catalog-landing-card p {
    margin: 0;
    font-size: 0.95rem;
    line-height: 1.55;
    color: var(--md-default-fg-color--light);
  }

  .catalog-landing-link {
    margin-top: auto;
    padding-top: 0.5rem;
    font-weight: 600;
    font-size: 0.9rem;
    color: var(--depictio-purple);
  }

  [data-md-color-scheme="slate"] .catalog-landing-card {
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.35);
  }

  .workflow-description {
    font-size: 1.2rem;
    color: var(--md-default-fg-color--light);
    margin-bottom: 3rem;
    max-width: 600px;
    margin-left: auto;
    margin-right: auto;
  }

  .workflow-logos {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 1.5rem;
    max-width: 900px;
    margin: 0 auto;
  }

  .workflow-card {
    background: var(--md-default-bg-color);
    border-radius: 12px;
    padding: 1.5rem 1rem;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
    border: 1px solid var(--md-default-fg-color--lightest);
    transition: transform 0.45s cubic-bezier(0.22, 0.61, 0.36, 1),
                box-shadow 0.45s cubic-bezier(0.22, 0.61, 0.36, 1),
                border-color 0.45s ease;
    width: calc((100% - 3rem) / 3);
    min-height: 150px;
    box-sizing: border-box;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
  }

  [data-md-color-scheme="slate"] .workflow-card {
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  }

  /* On a phone, one card per line, lower, the Snakemake label beside its logo. */
  @media (max-width: 600px) {
    .workflow-logos {
      gap: 0.9rem;
    }

    .workflow-card {
      width: 100%;
      min-height: 96px;
      padding: 1rem;
    }

    .workflow-card .snakemake-catalog-link {
      flex-direction: row;
      gap: 0.9rem;
    }

    .workflow-card .workflow-label {
      margin-top: 0;
    }

    .snakemake-catalog-link .workflow-logo {
      height: 48px;
      width: 48px;
    }

    .workflow-card .workflow-logo {
      max-height: 56px;
    }
  }

  .workflow-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 18px 38px -14px rgba(0, 0, 0, 0.22);
    border-color: var(--md-default-fg-color--lighter);
  }

  [data-md-color-scheme="slate"] .workflow-card:hover {
    box-shadow: 0 18px 38px -14px rgba(0, 0, 0, 0.6);
  }

  .workflow-card a {
    display: flex;
    flex-direction: column;
    align-items: center;
    text-decoration: none;
    color: inherit;
  }

  .workflow-label {
    margin-top: 1rem;
    font-weight: 600;
    font-size: 1rem;
    color: var(--md-default-fg-color);
  }

  .workflow-logo {
    height: 50px;
    width: 150px;
    object-fit: contain;
  }

  .nf-core-logo {
    height: 60px;
    width: 250px;
    max-width: 120px;
  }

  .snakemake-catalog-link {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    text-decoration: none;
    vertical-align: middle;
  }

  .snakemake-catalog-link .workflow-logo {
    height: 65px;
    width: 65px;
    border-radius: 50%;
    flex-shrink: 0;
  }

  .snakemake-catalog-link strong {
    font-size: 1.1rem;
    color: var(--md-default-fg-color);
    white-space: nowrap;
    line-height: 35px;
    display: flex;
    align-items: center;
  }

  /* Features Section */
  .features-grid {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 1.5rem;
    margin: 2rem 0;
  }

  .feature-card {
    flex: 1 1 250px;
    padding: 1.5rem;
    border-radius: 8px;
    background-color: var(--md-primary-fg-color--light);
    color: var(--md-primary-bg-color);
    text-align: center;
  }

  .feature-icon {
    font-size: 2rem;
    margin-bottom: 0.75rem;
  }

  /* CTA Section */
  .cta-buttons {
    margin: 2rem 0;
  }

  .cta-buttons a {
    margin: 0 0.5rem;
  }

  /* Overview and Key Features Sections */
  .container h2 {
    margin-top: 2rem;
    margin-bottom: 1rem;
  }

  .feature-category {
    margin-bottom: 1.5rem;
  }

  .feature-category h3 {
    margin-bottom: 0.5rem;
  }

  /* Roadmap Section */
  .roadmap-items {
    padding-left: 1rem;
    margin-bottom: 2rem;
  }

  .roadmap-item {
    display: flex;
    align-items: flex-start;
    margin-bottom: 0.75rem;
  }

  .roadmap-item input[type="checkbox"] {
    margin-right: 0.5rem;
    margin-top: 0.25rem;
  }

  .task-list-item-checkbox {
    position: relative;
    top: 0.1em;
  }

  /* Getting Started Section */
  .installation-links {
    margin-top: 1rem;
  }

  .installation-links li {
    margin-bottom: 0.5rem;
  }

  /* Responsive Adjustments */
  @media (max-width: 768px) {
    .features-grid {
      flex-direction: column;
    }

    .feature-card {
      max-width: 100%;
    }
  }

  .text-center {
    text-align: center;
  }

  /* Header Styles */
  h2 {
    font-size: 2.25rem;
    font-weight: 900;
    color: var(--md-default-fg-color);
    margin: 3rem 0 1.5rem 0;
    line-height: 1.2;
    letter-spacing: -0.025em;
    font-stretch: ultra-condensed;
    font-variation-settings: "wght" 650;
    transform: scaleX(0.95);
  }

  h3 {
    font-size: 1.75rem;
    font-weight: 900;
    color: var(--md-default-fg-color);
    margin: 2.5rem 0 1rem 0;
    line-height: 1.3;
    letter-spacing: -0.02em;
    font-stretch: condensed;
  }

  h4 {
    font-size: 1.5rem;
    font-weight: 900;
    color: var(--md-default-fg-color--light);
    margin: 2rem 0 0.75rem 0;
    line-height: 1.4;
    font-stretch: condensed;
  }

  /* Dark theme header adjustments */
  [data-md-color-scheme="slate"] h2,
  [data-md-color-scheme="slate"] h3 {
    color: var(--md-default-fg-color);
  }

  [data-md-color-scheme="slate"] h4 {
    color: var(--md-default-fg-color--light);
  }

  /* Technology Stack Section */
  .tech-section {
    margin: 2rem 0;
  }

  .tech-section h2 {
    margin-bottom: 1.5rem;
    color: var(--md-default-fg-color);
  }

  .tech-section .container {
    max-width: 1200px;
  }

  .tech-badges {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 1rem;
    margin-top: 1rem;
  }

  .tech-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 10px 16px;
    border-radius: 12px;
    font-size: 0.9rem;
    font-weight: 700;
    color: #2d3748;
    text-decoration: none;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    white-space: nowrap;
    flex: 0 0 auto;
  }

  .tech-badge span {
    white-space: nowrap;
  }

  .tech-badge img {
    width: 20px;
    height: 20px;
    object-fit: contain;
  }

  .tech-badge:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
  }

  /* Individual technology colors */
  .tech-badge.plotly {
    background: linear-gradient(135deg, #5a6bc4 0%, #495ab3 100%);
    color: white;
  }

  .tech-badge.react {
    background: linear-gradient(135deg, #2d4f6d 0%, #1f3a52 100%);
    color: white;
  }

  .tech-badge.fastapi {
    background: linear-gradient(135deg, #4db6ac 0%, #409a94 100%);
    color: white;
  }

  .tech-badge.mongodb {
    background: linear-gradient(135deg, #66bb6a 0%, #5aa05e 100%);
    color: white;
  }

  .tech-badge.minio {
    background: linear-gradient(135deg, #ff8a80 0%, #e57373 100%);
    color: white;
  }

  .tech-badge.polars {
    background: linear-gradient(135deg, #00a2e8 0%, #0080c7 100%);
    color: white;
  }

  /* Lead line, directly under the hero */
  .lead-section {
    margin: 0 0 1rem 0;
    padding: 1.5rem 0 0.5rem 0;
    text-align: center;
  }

  .lead-text {
    margin: 0 auto;
    max-width: 62ch;
    font-size: 1.15rem;
    line-height: 1.65;
    color: var(--md-default-fg-color--light);
  }

  /* Big section headings, with a leading icon. The .md-typeset prefix is needed
     to outrank the theme's own `.md-typeset h2` rule. */
  .md-typeset .section-heading {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.7rem;
    margin: 0 0 1rem 0;
    font-size: 2rem;
    font-weight: 800;
    line-height: 1.15;
    letter-spacing: -0.02em;
    color: var(--md-default-fg-color);
  }

  .section-heading-icon {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 2.3rem;
    height: 2.3rem;
    flex-shrink: 0;
    border-radius: 12px;
    background: var(--md-default-fg-color--light);
    color: var(--md-default-bg-color);
  }







  .section-heading-icon svg {
    width: 1.3rem;
    height: 1.3rem;
    fill: currentColor;
  }

  .section-heading-icon.is-logo {
    background: none;
    box-shadow: none;
    width: 2.5rem;
    height: 2.5rem;
  }

  .section-heading-icon.is-logo img {
    width: 100%;
    height: 100%;
    object-fit: contain;
  }

  @media (max-width: 600px) {
    .md-typeset .section-heading {
      font-size: 1.5rem;
      gap: 0.5rem;
    }

    .section-heading-icon,
    .section-heading-icon.is-logo {
      width: 1.9rem;
      height: 1.9rem;
    }

    .section-heading-icon svg {
      width: 1.1rem;
      height: 1.1rem;
    }
  }

  /* Key Features Section */
  .key-features-section {
    margin: 3rem 0;
    text-align: center;
  }

  .key-features-intro {
    margin: 0 auto;
    color: var(--md-default-fg-color--light);
    font-size: 1.05rem;
    line-height: 1.6;
    max-width: 60ch;
  }

  .feature-row-text {
    text-align: left;
  }

  .feature-flow {
    display: flex;
    flex-direction: column;
    gap: 3.5rem;
    margin-top: 2.5rem;
  }

  /* Four groups, each a stage of the same story. The rows live in their own
     wrapper so `:nth-child(even)` keeps counting rows rather than counting the
     group heading as the first child and inverting the stagger. */
  .feature-group {
    display: flex;
    flex-direction: column;
    gap: 2rem;
  }

  .feature-group-rows {
    display: flex;
    flex-direction: column;
    gap: 3.5rem;
  }

  .md-typeset .feature-group-title {
    display: flex;
    align-items: center;
    gap: 0.85rem;
    margin: 0;
    text-align: left;
    font-size: 0.78rem;
    font-weight: 700;
    line-height: 1;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--md-default-fg-color--light);
  }

  /* Hairline between the label and the link, so the row reads as a divider
     rather than as another row title. */
  .md-typeset .feature-group-title::after {
    content: "";
    flex: 1;
    height: 1px;
    order: 1;
    background: var(--md-default-fg-color--lightest);
  }

  .md-typeset .feature-group-link {
    order: 2;
    flex-shrink: 0;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: var(--depictio-purple);
    text-decoration: none;
    white-space: nowrap;
  }

  .md-typeset .feature-group-link:hover {
    text-decoration: underline;
  }

  .feature-group-num {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-width: 1.7rem;
    height: 1.7rem;
    flex-shrink: 0;
    border-radius: 9px;
    background: var(--md-default-fg-color--light);
    color: var(--md-default-bg-color);
    font-size: 0.72rem;
    letter-spacing: 0;
  }

  .feature-row {
    display: grid;
    /* minmax(0, …): a 1fr column grows to its widest unbreakable content, and
       the terminal blocks would then widen the whole page on a phone. */
    grid-template-columns: minmax(0, 1fr);
    gap: 1.25rem;
    align-items: center;
  }

  /* The YAML band has no screenshot to show: the mode is a CLI round trip, not
     a view. A terminal frame stands in the visual slot instead, in the same
     export / file / import shape as the ECCB poster's "dashboards as code"
     panel, so the two read as the same product. Height follows the content
     rather than the 16/10 of a screenshot; the row centres it either way. */
  .feature-code {
    display: flex;
    flex-direction: column;
    gap: 0.9rem;
    width: 100%;
    border-radius: 14px;
    padding: 1.15rem 1.25rem;
    box-sizing: border-box;
    /* The section centres its text; a code block that inherits that is
       unreadable. */
    text-align: left;
    font-family: var(--md-code-font-family, monospace);
    font-size: 0.78rem;
    line-height: 1.6;
    background: #15171f;
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.06), 0 18px 40px -14px rgba(0, 0, 0, 0.22);
  }

  .fc-line {
    white-space: pre;
    overflow: hidden;
    color: #d8dde5;
  }

  .fc-p {
    color: #8ce563;
  }

  .fc-arg {
    color: #d8dde5;
  }

  /* The exported file, one shade up from the terminal it was written by. */
  .fc-file {
    border-radius: 10px;
    padding: 0.75rem 0.9rem;
    background: #242832;
  }

  .fc-name {
    color: #9aa0ab;
    margin-bottom: 0.15rem;
  }

  .md-typeset .feature-code pre {
    margin: 0;
    background: none;
    box-shadow: none;
  }

  .md-typeset .feature-code pre > code {
    display: block;
    padding: 0;
    background: none;
    color: #c3c8d1;
    font-size: inherit;
    line-height: inherit;
    white-space: pre;
    overflow: hidden;
  }

  .fc-k {
    color: #7aa2f7;
  }

  .fc-w {
    color: #ffffff;
  }

  .fc-g {
    color: #8ce563;
  }

  /* Two columns start at 900px, where the YAML terminal's column is narrowest. */
  @media (min-width: 900px) and (max-width: 1099px) {
    .feature-code {
      font-size: 0.72rem;
    }
  }

  /* On a phone the YAML terminal keeps its longest line on screen: smaller type,
     tighter padding. */
  @media (max-width: 600px) {
    .feature-code {
      padding: 1rem;
      font-size: clamp(0.5rem, 2.9vw, 0.78rem);
    }

    .fc-file {
      padding: 0.6rem 0.7rem;
    }

    /* No room for the hairline and the link beside the label: the link goes
       to its own line, under the label. */
    .md-typeset .feature-group-title {
      flex-wrap: wrap;
      row-gap: 0.5rem;
    }

    .md-typeset .feature-group-title::after {
      display: none;
    }

    .md-typeset .feature-group-link {
      flex-basis: 100%;
      padding-left: calc(1.7rem + 0.85rem);
    }
  }

  /* Material attaches a copy button to every `pre > code`. This block is an
     illustration, not a snippet to run, and the button lands on top of it. */
  .feature-code .md-clipboard,
  .feature-code .md-code__nav,
  .feature-code button {
    display: none !important;
  }

  /* The frame is a button so the screenshot can be opened full size */
  .feature-frame {
    display: block;
    position: relative;
    width: 100%;
    padding: 0;
    aspect-ratio: 16 / 10;
    border-radius: 12px;
    overflow: hidden;
    cursor: zoom-in;
    background: #ffffff;
    border: 1px solid rgba(0, 0, 0, 0.1);
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.06), 0 18px 40px -14px rgba(0, 0, 0, 0.22);
    transition: transform 0.3s cubic-bezier(0.22, 0.61, 0.36, 1),
                box-shadow 0.3s cubic-bezier(0.22, 0.61, 0.36, 1);
  }

  .feature-frame:hover,
  .feature-frame:focus-visible {
    transform: translateY(-4px);
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.06), 0 26px 54px -16px rgba(0, 0, 0, 0.32);
  }

  .feature-frame:focus-visible {
    outline: 2px solid var(--depictio-purple);
    outline-offset: 3px;
  }

  [data-md-color-scheme="slate"] .feature-frame {
    background: #0f1114;
    border-color: rgba(255, 255, 255, 0.14);
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.4), 0 18px 40px -14px rgba(0, 0, 0, 0.6);
  }

  /* A terminal recording in place of a screenshot: the same frame, no zoom. */
  .feature-cast {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid rgba(0, 0, 0, 0.1);
  }

  [data-md-color-scheme="slate"] .feature-cast {
    border-color: rgba(255, 255, 255, 0.14);
  }

  .feature-frame img {
    display: block;
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center top;
  }

  .feature-frame img.only-dark {
    display: none;
  }

  [data-md-color-scheme="slate"] .feature-frame img.only-dark {
    display: block;
  }

  [data-md-color-scheme="slate"] .feature-frame img.only-light {
    display: none;
  }

  /* A wide figure shown whole, centred in the frame, instead of cropped to fill it */
  .feature-frame--contain img {
    object-fit: contain;
    object-position: center;
    padding: 4%;
  }

  .feature-frame--video {
    cursor: default;
  }

  .feature-frame video {
    display: block;
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center top;
  }

  /* Animated media say so before they play: a ring in the brand purple and a
     "Video" pill on frames that play in place, a play button on posters that
     open a video in the lightbox. */
  .feature-frame--video,
  .md-typeset .cshow-shot a[data-type="video"] img {
    box-shadow: 0 0 0 2px rgba(124, 77, 255, 0.55), 0 18px 40px -14px rgba(124, 77, 255, 0.35);
  }

  .feature-frame--video::after,
  .md-typeset .cshow-shot[data-video].is-live::after {
    content: "Video";
    position: absolute;
    left: 0.7rem;
    bottom: 0.7rem;
    z-index: 2;
    padding: 0.28rem 0.65rem 0.28rem 1.65rem;
    border-radius: 999px;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: #fff;
    background: rgba(15, 17, 20, 0.62) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath fill='white' d='M8 5v14l11-7z'/%3E%3C/svg%3E") no-repeat 0.55rem center / 0.85rem;
    backdrop-filter: blur(6px);
    -webkit-backdrop-filter: blur(6px);
    pointer-events: none;
  }

  .md-typeset .cshow-shot[data-video].is-live::after {
    left: 1.3rem;
    bottom: 1.3rem;
  }

  .md-typeset .cshow-shot a[data-type="video"]::after {
    content: "";
    position: absolute;
    top: 50%;
    left: 50%;
    width: 4rem;
    height: 4rem;
    margin: -2rem 0 0 -2rem;
    border-radius: 50%;
    background: rgba(124, 77, 255, 0.88) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath fill='white' d='M8 5v14l11-7z'/%3E%3C/svg%3E") no-repeat 56% center / 1.9rem;
    box-shadow: 0 0 0 0.45rem rgba(124, 77, 255, 0.22), 0 8px 24px rgba(0, 0, 0, 0.3);
    transition: transform 0.25s ease;
    pointer-events: none;
  }

  .md-typeset .cshow-shot a[data-type="video"]:hover::after,
  .md-typeset .cshow-shot a[data-type="video"]:focus-visible::after {
    transform: scale(1.08);
  }

  /* Magnifier badge, revealed on hover */
  .feature-zoom {
    position: absolute;
    top: 0.7rem;
    right: 0.7rem;
    display: flex;
    align-items: center;
    justify-content: center;
    width: 2.1rem;
    height: 2.1rem;
    border-radius: 50%;
    background: rgba(15, 17, 20, 0.55);
    backdrop-filter: blur(6px);
    -webkit-backdrop-filter: blur(6px);
    color: #fff;
    opacity: 0;
    transform: scale(0.85);
    transition: opacity 0.25s ease, transform 0.25s ease;
  }

  .feature-zoom svg {
    width: 1.15rem;
    height: 1.15rem;
    fill: currentColor;
  }

  .feature-frame:hover .feature-zoom,
  .feature-frame:focus-visible .feature-zoom {
    opacity: 1;
    transform: scale(1);
  }

  .feature-kicker {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.45rem;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--depictio-purple);
  }

  .feature-kicker svg {
    width: 17px;
    height: 17px;
    fill: currentColor;
    flex-shrink: 0;
  }

  .feature-kicker-logo {
    width: 20px;
    height: 20px;
    object-fit: contain;
    flex-shrink: 0;
  }

  .feature-kicker-logo.only-dark {
    display: none;
  }

  [data-md-color-scheme="slate"] .feature-kicker-logo.only-dark {
    display: block;
  }

  [data-md-color-scheme="slate"] .feature-kicker-logo.only-light {
    display: none;
  }

  .feature-links {
    display: flex;
    flex-wrap: wrap;
    gap: 1.4rem;
    margin-top: 0.9rem;
  }

  .feature-links .feature-link {
    margin-top: 0;
  }

  .feature-row-text h3 {
    margin: 0 0 0.55rem 0;
    font-size: 1.5rem;
    font-weight: 600;
    line-height: 1.2;
    color: var(--md-default-fg-color);
  }

  .feature-row-text p {
    margin: 0;
    font-size: 0.98rem;
    line-height: 1.65;
    color: var(--md-default-fg-color--light);
    max-width: 48ch;
  }

  .feature-link {
    display: inline-block;
    margin-top: 0.9rem;
    font-size: 0.9rem;
    font-weight: 600;
    color: var(--depictio-purple);
    text-decoration: none;
  }

  .feature-link:hover {
    text-decoration: underline;
  }

  /* Staggered layout: the visual changes side on every other row. Groups 02 and 04
     open at an even position in the page-wide count, so they carry
     .feature-group--offset and start the alternation one step in: without it the
     zigzag restarts on the same side at every group heading. */
  @media (min-width: 900px) {
    .feature-flow {
      gap: 6.5rem;
    }

    .feature-group-rows {
      gap: 5rem;
    }

    .feature-row {
      grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
      gap: 3.5rem;
    }

    .feature-group:not(.feature-group--offset) .feature-row:nth-child(even) .feature-row-visual,
    .feature-group--offset .feature-row:nth-child(odd) .feature-row-visual {
      order: 2;
    }

    .feature-group:not(.feature-group--offset) .feature-row:nth-child(even) .feature-row-text,
    .feature-group--offset .feature-row:nth-child(odd) .feature-row-text {
      order: 1;
      justify-self: end;
    }
  }

  /* Reveal on scroll: every part rises from below as it enters the viewport.
     Driven by @keyframes rather than transitions, because the theme ships
     `*{transition:none!important}` under prefers-reduced-motion, which would
     silently flatten a transition-based reveal. */
  @keyframes depictio-rise-in {
    from {
      opacity: 0;
      transform: translateY(48px);
    }
    to {
      opacity: 1;
      transform: none;
    }
  }

  .feature-flow.is-enhanced .feature-row-visual,
  .feature-flow.is-enhanced .feature-row-text > * {
    opacity: 0;
    will-change: opacity, transform;
  }

  .feature-flow.is-enhanced .feature-row.is-visible .feature-row-visual,
  .feature-flow.is-enhanced .feature-row.is-visible .feature-row-text > * {
    animation: depictio-rise-in 0.8s cubic-bezier(0.16, 1, 0.3, 1) both;
  }

  .feature-flow.is-enhanced .feature-row.is-visible .feature-kicker {
    animation-delay: 0.1s;
  }

  .feature-flow.is-enhanced .feature-row.is-visible h3 {
    animation-delay: 0.18s;
  }

  .feature-flow.is-enhanced .feature-row.is-visible p {
    animation-delay: 0.26s;
  }

  .feature-flow.is-enhanced .feature-row.is-visible .feature-link,
  .feature-flow.is-enhanced .feature-row.is-visible .feature-links {
    animation-delay: 0.34s;
  }

  /* Reduced motion keeps the reveal, shorter and travelling less far. */
  @media (prefers-reduced-motion: reduce) {
    @keyframes depictio-rise-in {
      from {
        opacity: 0;
        transform: translateY(14px);
      }
      to {
        opacity: 1;
        transform: none;
      }
    }

    .feature-flow.is-enhanced .feature-row.is-visible .feature-row-visual,
    .feature-flow.is-enhanced .feature-row.is-visible .feature-row-text > * {
      animation-duration: 0.45s;
    }

    /* The theme sets `*{transition:none!important}` here, which would make every
       hover and the lightbox snap. Opt these back in, at half the duration. */
    .cshow-tab,
    .workflow-card,
    .catalog-landing-card,
    .feature-frame,
    .feature-zoom {
      transition-duration: 0.22s !important;
      transition-timing-function: ease-out !important;
    }

    .workflow-card {
      transition-property: transform, box-shadow, border-color !important;
    }

    .catalog-landing-card,
    .feature-frame {
      transition-property: transform, box-shadow !important;
    }

    .cshow-tab {
      transition-property: background-color, border-color !important;
    }

    .feature-zoom {
      transition-property: opacity, transform !important;
    }
  }

  /* Lightbox */
  .depictio-lightbox {
    position: fixed;
    inset: 0;
    z-index: 2000;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: clamp(1rem, 4vw, 3rem);
    background: rgba(10, 11, 14, 0.72);
    backdrop-filter: blur(14px) saturate(130%);
    -webkit-backdrop-filter: blur(14px) saturate(130%);
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.32s ease;
    cursor: zoom-out;
  }

  .depictio-lightbox.is-open {
    opacity: 1;
    pointer-events: auto;
  }

  .depictio-lightbox img {
    max-width: min(1400px, 100%);
    max-height: 100%;
    width: auto;
    height: auto;
    border-radius: 14px;
    box-shadow: 0 40px 90px -30px rgba(0, 0, 0, 0.75);
    transform: scale(0.94) translateY(18px);
    opacity: 0;
    transition: transform 0.42s cubic-bezier(0.22, 0.61, 0.36, 1),
                opacity 0.32s ease;
  }

  .depictio-lightbox.is-open img {
    transform: none;
    opacity: 1;
  }

  .depictio-lightbox-close {
    position: absolute;
    top: clamp(0.75rem, 2vw, 1.5rem);
    right: clamp(0.75rem, 2vw, 1.5rem);
    display: flex;
    align-items: center;
    justify-content: center;
    width: 2.6rem;
    height: 2.6rem;
    padding: 0;
    border: 1px solid rgba(255, 255, 255, 0.22);
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.1);
    color: #fff;
    cursor: pointer;
    transition: background 0.2s ease, transform 0.2s ease;
  }

  .depictio-lightbox-close:hover {
    background: rgba(255, 255, 255, 0.2);
    transform: rotate(90deg);
  }

  .depictio-lightbox-close svg {
    width: 1.3rem;
    height: 1.3rem;
    fill: currentColor;
  }

  /* Same opt-in as the feature bands: the theme's blanket
     `*{transition:none!important}` would make the lightbox snap open. */
  @media (prefers-reduced-motion: reduce) {
    .depictio-lightbox,
    .depictio-lightbox img,
    .depictio-lightbox-close {
      transition-property: opacity, transform, background !important;
      transition-duration: 0.2s !important;
      transition-timing-function: ease-out !important;
    }

    .depictio-lightbox img {
      transform: scale(0.98);
    }

    .depictio-lightbox.is-open img {
      transform: none;
    }

    .depictio-lightbox-close:hover {
      transform: none;
    }
  }
  /* Getting Started Section */
  .getting-started-section {
    margin: 3rem 0;
  }

  .getting-started-intro {
    text-align: center;
    font-size: 1.1rem;
    color: var(--md-default-fg-color--light);
    margin-bottom: 2rem;
  }

  .installation-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 1.5rem;
    margin-top: 2rem;
  }

  .installation-card {
    display: flex;
    align-items: center;
    gap: 1rem;
    padding: 1.5rem;
    background: var(--md-default-bg-color);
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
    border: 1px solid var(--md-default-fg-color--lightest);
    text-decoration: none;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
  }

  [data-md-color-scheme="slate"] .installation-card {
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  }

  .installation-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 4px;
    background: var(--card-color);
  }

  .installation-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15);
  }

  .installation-card.docker {
    --card-color: #9966CC;
  }

  .installation-card.kubernetes {
    --card-color: #6495ED;
  }

  .installation-card.cli {
    --card-color: #45B8AC;
  }

  .installation-card.python {
    --card-color: #E8A33D;
  }
  .installation-card.demo {
    --card-color: #8BC34A;
  }
  .installation-card.codespaces {
    --card-color: #E6779F;
  }

  .card-icon {
    width: 48px;
    height: 48px;
    background: var(--card-color);
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    flex-shrink: 0;
  }

  .card-icon svg {
    width: 24px;
    height: 24px;
  }

  .card-icon img {
    width: 24px;
    height: 24px;
    filter: brightness(0) invert(1);
  }

  .card-content {
    flex: 1;
  }

  .card-content h3 {
    margin: 0 0 0.5rem 0;
    font-size: 1.2rem;
    font-weight: 600;
    color: var(--md-default-fg-color);
  }

  .card-content p {
    margin: 0 0 0.75rem 0;
    color: var(--md-default-fg-color--light);
    font-size: 0.9rem;
  }

  .card-badge {
    display: inline-block;
    padding: 4px 8px;
    border-radius: 12px;
    font-size: 0.75rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }

  .card-badge.recommended {
    background: rgba(153, 102, 204, 0.1);
    color: #9966CC;
  }

  .card-badge.production {
    background: rgba(100, 149, 237, 0.1);
    color: #6495ED;
  }

  .card-badge.tools {
    background: rgba(69, 184, 172, 0.1);
    color: #45B8AC;
  }

  .card-badge.local {
    background: rgba(232, 163, 61, 0.12);
    color: #B9771A;
  }

  [data-md-color-scheme="slate"] .card-badge.local {
    color: #E8A33D;
  }
  .card-badge.demo {
    background: rgba(139, 195, 74, 0.14);
    color: #4F7A1F;
  }
  [data-md-color-scheme="slate"] .card-badge.demo {
    color: #8BC34A;
  }
  .card-badge.codespaces {
    background: rgba(230, 119, 159, 0.12);
    color: #B8456F;
  }
  [data-md-color-scheme="slate"] .card-badge.codespaces {
    color: #E6779F;
  }

  /* Six cards: the ways to try it, then the ways to run it. Three by two, two by
     three on a tablet, a single column on a phone (below). */
  .getting-started-section .installation-grid {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
  @media (max-width: 1100px) {
    .getting-started-section .installation-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }

  /* Getting Started opens on the three commands, in the terminal frame of the
     YAML band in Key Features. Larger type than there: three lines, to be read
     at a glance and run. CSS draws the prompts, so the copy button copies the
     commands alone. */
  .getting-started-quickstart {
    margin: 2.5rem 0 3rem;
  }

  .getting-started-quickstart .feature-code {
    padding: 1.6rem 1.75rem;
    font-size: 0.95rem;
  }

  .md-typeset .getting-started-quickstart .feature-code pre > code {
    color: #ffffff;
    line-height: 2;
    overflow-x: auto;
  }

  /* The type follows the width where the column is narrow, so the longest
     command still ends short of the copy button: in the right half of the row
     up to 1220px, and full width on a phone. */
  @media (min-width: 900px) and (max-width: 1219px) {
    .getting-started-quickstart .feature-code {
      font-size: 1.4vw;
    }
  }

  @media (max-width: 600px) {
    .getting-started-quickstart .feature-code {
      padding: 1rem 0.8rem;
      font-size: clamp(0.52rem, 3.2vw, 0.85rem);
    }
  }

  .gs-cmd::before {
    content: "$ ";
    color: #8ce563;
  }

  /* Unlike the YAML band, these are commands to run: Material's copy button
     stays. */
  .getting-started-quickstart .feature-code .md-code__nav {
    display: flex !important;
  }

  .getting-started-quickstart .feature-code .md-code__button {
    display: block !important;
    color: #9aa0ab;
  }

  .getting-started-quickstart .feature-code .md-code__button:hover {
    color: #ffffff;
  }

  .getting-started-quickstart .feature-row-text a:not(.feature-link) {
    color: var(--depictio-purple);
  }

  .card-arrow {
    width: 24px;
    height: 24px;
    color: var(--card-color);
    flex-shrink: 0;
    opacity: 0.7;
    transition: opacity 0.3s ease, transform 0.3s ease;
  }

  .installation-card:hover .card-arrow {
    opacity: 1;
    transform: translateX(4px);
  }

  .card-arrow svg {
    width: 100%;
    height: 100%;
  }

  @media (max-width: 768px) {
    .installation-grid,
    .getting-started-section .installation-grid {
      grid-template-columns: 1fr;
    }
  }

  /* One card per line on a phone: lower cards, so the list stays short. */
  @media (max-width: 600px) {
    .installation-grid,
    .getting-started-section .installation-grid {
      gap: 0.9rem;
    }

    .installation-card {
      gap: 0.85rem;
      padding: 1rem 1.1rem;
    }

    .card-icon {
      width: 40px;
      height: 40px;
      border-radius: 10px;
    }

    .card-content h3 {
      margin-bottom: 0.25rem;
      font-size: 1.05rem;
    }

    .card-content p {
      margin-bottom: 0.5rem;
      font-size: 0.85rem;
    }
  }

  /* Section Background Alternation */
  .workflow-section,
  .tech-section,
  .key-features-section,
  .funding-section {
    padding: 1.5rem 2rem 3rem 2rem;
    margin: 0 -2rem;
    border-radius: 0;
  }

  .getting-started-section,
  .partners-section {
    padding: 1.5rem 2rem 4rem 2rem;
    margin: 0 -2rem 0 -2rem;
    margin-bottom: 0 !important;
  }

  .workflow-section h2,
  .tech-section h2,
  .key-features-section h2,
  .getting-started-section h2,
  .funding-section h2,
  .partners-section h2 {
    margin-top: 0;
  }

  @media (max-width: 768px) {
    .workflow-section,
    .tech-section,
    .key-features-section,
    .getting-started-section,
    .funding-section,
    .partners-section {
      padding: 1rem 1rem 2rem 1rem;
      margin: 0 -0.8rem;
    }
  }

  /* Until the page is 1280px wide the content starts 0.8rem from the window
     edge, so the -2rem bleed ran the sections 24px past it. */
  @media (min-width: 769px) and (max-width: 1279px) {
    .components-section,
    .workflow-section,
    .tech-section,
    .key-features-section,
    .getting-started-section,
    .funding-section,
    .partners-section,
    .demo-unavailable-message {
      margin-left: -0.8rem;
      margin-right: -0.8rem;
    }
  }

  /* Demo Unavailable Message Styles */
  .demo-unavailable-message {
    background: #f8fafc;
    padding: 1.5rem 2rem 3rem 2rem;
    margin: 0 -2rem;
    border-radius: 0;
    text-align: center;
  }

  [data-md-color-scheme="slate"] .demo-unavailable-message {
    background: rgba(255, 255, 255, 0.03);
  }

  .demo-unavailable-content {
    max-width: 600px;
    margin: 0 auto;
  }

  .demo-unavailable-icon {
    width: 80px;
    height: 80px;
    margin: 0 auto 1.5rem auto;
    background: #f68b33;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
  }

  .demo-unavailable-icon svg {
    width: 40px;
    height: 40px;
  }

  .demo-unavailable-content h3 {
    margin: 0 0 1rem 0;
    font-size: 1.5rem;
    font-weight: 600;
    color: var(--md-default-fg-color);
  }

  .demo-unavailable-content p {
    margin: 0 0 2rem 0;
    color: var(--md-default-fg-color--light);
    line-height: 1.6;
  }

  .demo-unavailable-content a {
    color: var(--depictio-purple);
    text-decoration: none;
  }

  .demo-unavailable-content a:hover {
    text-decoration: underline;
  }

  .demo-alternative-actions {
    display: flex;
    gap: 1rem;
    justify-content: center;
    flex-wrap: wrap;
  }

  .demo-alternative-actions .md-button img {
    vertical-align: middle;
    margin-right: 8px;
    margin-top: -2px;
  }

  @media (max-width: 768px) {
    .demo-unavailable-message {
      padding: 1rem 1rem 2rem 1rem;
      margin: 0 -0.8rem;
    }

    .demo-alternative-actions {
      flex-direction: column;
      align-items: center;
    }

    .demo-alternative-actions .md-button {
      width: 100%;
      max-width: 280px;
    }
  }
</style>

<script>
function toggleDemoNote() {
  const content = document.getElementById('demo-note-content');
  const toggle = document.querySelector('.demo-note-toggle');

  content.classList.toggle('expanded');
  toggle.classList.toggle('expanded');
}

function toggleFullscreen() {
  const container = document.getElementById('iframe-container');
  const button = container.querySelector('.fullscreen-btn');
  const buttonIcon = button.querySelector('svg path');
  const header = document.getElementById('demo-header');

  if (container.classList.contains('fullscreen')) {
    // Exit fullscreen
    container.classList.remove('fullscreen');
    header.style.display = 'none';
    buttonIcon.setAttribute('d', 'M7 14H5v5h5v-2H7v-3zm-2-4h2V7h3V5H5v5zm12 7h-3v2h5v-5h-2v3zM14 5v2h3v3h2V5h-5z');
    button.setAttribute('title', 'Toggle Fullscreen');
    document.body.style.overflow = '';
  } else {
    // Enter fullscreen
    container.classList.add('fullscreen');
    header.style.display = 'block';
    buttonIcon.setAttribute('d', 'M5 16h3v3h2v-5H5v2zm3-8H5v2h5V5H8v3zm6 11h2v-3h3v-2h-5v5zm2-11V5h-2v5h5V8h-3z');
    button.setAttribute('title', 'Exit Fullscreen');
    document.body.style.overflow = 'hidden';
  }
}

// Function to check if the demo website is reachable
async function checkDemoAvailability() {
  const demoSection = document.querySelector('.live-demo-section');
  const iframe = document.getElementById('demo-iframe');
  const demoUrl = 'https://showcases.depictio.embl.org/dashboard/646b0f3c1e4a2d7f8e5b8ca2';

  if (!demoSection || !iframe) return;

  try {
    // Try to fetch the demo website
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 5000); // 5 second timeout

    const response = await fetch(demoUrl, {
      method: 'HEAD',
      mode: 'no-cors', // Allow cross-origin requests
      signal: controller.signal
    });

    clearTimeout(timeoutId);

    // If we get here, the site is reachable (even with no-cors, network errors will throw)
    console.log('Demo site is reachable');

  } catch (error) {
    console.log('Demo site not reachable:', error.message);

    // Hide the live demo section
    demoSection.style.display = 'none';

    // Create and show fallback message
    const fallbackMessage = document.createElement('div');
    fallbackMessage.className = 'demo-unavailable-message';
    fallbackMessage.innerHTML = `
      <div class="demo-unavailable-content">
        <div class="demo-unavailable-icon">
          <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
            <path d="M12,2C6.48,2 2,6.48 2,12C2,17.52 6.48,22 12,22C17.52,22 22,17.52 22,12C22,6.48 17.52,2 12,2ZM13,17H11V15H13V17ZM13,13H11V7H13V13Z"/>
          </svg>
        </div>
        <h3>Live Demo Temporarily Unavailable</h3>
        <p>The interactive demo is currently not accessible. Please try again later or <a href="https://showcases.depictio.embl.org/dashboard/646b0f3c1e4a2d7f8e5b8ca2" target="_blank" rel="noopener">visit the demo site directly</a>.</p>
        <div class="demo-alternative-actions">
          <a href="https://codespaces.new/depictio/depictio?devcontainer_path=.devcontainer/try/devcontainer.json&amp;quickstart=1" class="md-button" target="_blank" rel="noopener">Open in Codespaces</a>
          <a href="usage/get_started/" class="md-button">View Documentation</a>
        </div>
      </div>
    `;

    // Insert the fallback message after the workflow section
    const workflowSection = document.querySelector('.workflow-section');
    if (workflowSection) {
      workflowSection.insertAdjacentElement('afterend', fallbackMessage);
    }
  }
}

// The theme runs with navigation.instant, which swaps the DOM over XHR, so
// DOMContentLoaded fires once per session. document$ emits on every page view.
function onPageReady(fn) {
  if (window.document$ && typeof window.document$.subscribe === 'function') {
    window.document$.subscribe(function() { fn(); });
  } else {
    document.addEventListener('DOMContentLoaded', fn);
  }
}

// Handle ESC key to exit fullscreen
onPageReady(function() {
  document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape') {
      const container = document.getElementById('iframe-container');
      if (container && container.classList.contains('fullscreen')) {
        toggleFullscreen();
      }
    }
  });

  // Check demo availability when page loads
  checkDemoAvailability();
});

// Key Features: each staggered row fades in as it enters the viewport
function initFeatureFlow() {
  const flow = document.querySelector('.feature-flow');
  if (!flow) return;

  if (flow.dataset.revealBound === 'true') return;

  const rows = Array.from(flow.querySelectorAll('.feature-row'));
  if (!rows.length) return;

  // Without IntersectionObserver the rows must stay visible, so only opt into
  // the hidden starting state once we know we can reveal them again.
  if (!('IntersectionObserver' in window)) return;
  flow.dataset.revealBound = 'true';
  flow.classList.add('is-enhanced');

  const observer = new IntersectionObserver(function(entries) {
    entries.forEach(function(entry) {
      if (!entry.isIntersecting) return;
      entry.target.classList.add('is-visible');
      observer.unobserve(entry.target);
    });
    // Anything already past the trigger line when the page opens mid-scroll
    // is shown at once rather than waiting for a scroll that may never come.
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });

  rows.forEach(function(row) { observer.observe(row); });

  // Safety net: if the observer never fires (printing, a screenshot pass, a
  // restored scroll position), nothing would ever become visible again. Reveal
  // whatever is on screen at load, and once more on the first scroll.
  function revealOnScreen() {
    rows.forEach(function(row) {
      if (row.getBoundingClientRect().top < window.innerHeight) {
        row.classList.add('is-visible');
      }
    });
  }

  window.setTimeout(revealOnScreen, 800);
  window.addEventListener('load', function() {
    window.setTimeout(revealOnScreen, 400);
  });
  window.addEventListener('scroll', revealOnScreen, { passive: true, once: true });
}

onPageReady(initFeatureFlow);

// Screenshots open full size in a lightbox
function initLightbox() {
  const frames = Array.from(document.querySelectorAll('.feature-frame'));
  if (!frames.length) return;

  const stale = document.querySelector('.depictio-lightbox');
  if (stale) stale.remove();

  const box = document.createElement('div');
  box.className = 'depictio-lightbox';
  box.setAttribute('role', 'dialog');
  box.setAttribute('aria-modal', 'true');
  box.setAttribute('aria-hidden', 'true');
  box.innerHTML =
    '<button type="button" class="depictio-lightbox-close" aria-label="Close">' +
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19,6.41L17.59,5L12,10.59L6.41,5L5,6.41L10.59,12L5,17.59L6.41,19L12,13.41L17.59,19L19,17.59L13.41,12L19,6.41Z"/></svg>' +
    '</button><img alt="">';
  document.body.appendChild(box);

  const closeBtn = box.querySelector('.depictio-lightbox-close');
  const view = box.querySelector('img');
  let opener = null;

  function visibleImage(frame) {
    const imgs = Array.from(frame.querySelectorAll('img'));
    return imgs.find(function(img) { return img.offsetParent !== null; }) || imgs[0];
  }

  function open(frame) {
    const img = visibleImage(frame);
    if (!img) return;
    opener = frame;
    view.src = img.currentSrc || img.src;
    view.alt = img.alt || '';
    box.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    // One frame later, so the opening transition actually runs
    requestAnimationFrame(function() { box.classList.add('is-open'); });
    closeBtn.focus();
  }

  function close() {
    box.classList.remove('is-open');
    box.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    if (opener) { opener.focus(); opener = null; }
  }

  frames.forEach(function(frame) {
    frame.addEventListener('click', function() { open(frame); });
  });

  closeBtn.addEventListener('click', function(event) {
    event.stopPropagation();
    close();
  });
  box.addEventListener('click', close);
  document.addEventListener('keydown', function(event) {
    if (event.key === 'Escape' && box.classList.contains('is-open')) close();
  });
}

onPageReady(initLightbox);
// Depictio in numbers: each figure counts up from zero the first time it
// scrolls into view. The final number is in the HTML and stays there until
// then, so without JS, with reduced motion, or for a figure never scrolled to,
// the page reads as printed.
function initKpiCountUp() {
  const nums = Array.from(document.querySelectorAll('.kpi-num'));
  if (!nums.length || !('IntersectionObserver' in window)) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  function run(el) {
    const target = parseInt(el.dataset.target, 10);
    const start = performance.now();
    const duration = 1400;
    function frame(now) {
      const t = Math.min(1, (now - start) / duration);
      const eased = 1 - Math.pow(1 - t, 3);
      el.textContent = Math.round(target * eased).toLocaleString('en-US');
      if (t < 1) requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
  }

  const observer = new IntersectionObserver(function(entries) {
    entries.forEach(function(entry) {
      if (!entry.isIntersecting) return;
      observer.unobserve(entry.target);
      run(entry.target);
    });
  }, { threshold: 0.6 });

  nums.forEach(function(el) {
    if (el.dataset.target) return;
    const target = parseInt(el.textContent.replace(/[^0-9]/g, ''), 10);
    if (!target) return;
    el.dataset.target = String(target);
    observer.observe(el);
  });
}

onPageReady(initKpiCountUp);
// Dashboard Components: a tab list (arrow keys, Home, End) and, per panel, a
// row of example pills. No auto-advance. Hidden panels and examples are
// display:none, so their lazy images wait until shown; once the section is in
// view, the other tabs' first images are fetched when the browser is idle, in
// the current theme only.
function initComponentShowcase() {
  const root = document.querySelector('.cshow');
  if (!root || root.classList.contains('is-enhanced')) return;
  const tabs = Array.from(root.querySelectorAll('.cshow-tab'));
  const panels = tabs.map(function(tab) {
    return document.getElementById(tab.getAttribute('aria-controls'));
  });
  root.classList.add('is-enhanced');

  // Live examples: a shot with data-live-src shows that exported component
  // (dev/export_components.py) in an iframe, in the current theme, once the
  // section is on screen. All exports share one embed.js, so the browser
  // downloads it for the first live example only.
  let inView = false;
  const theme = function() {
    return document.body.getAttribute('data-md-color-scheme') === 'slate' ? 'dark' : 'light';
  };
  const calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function showVideo(shot) {
    const src = shot.dataset.video + '_' + theme() + '.mp4';
    let video = shot.querySelector('video');
    if (!video) {
      video = document.createElement('video');
      video.className = 'cshow-live';
      video.muted = true;
      video.loop = true;
      video.playsInline = true;
      video.controls = calm;
      video.addEventListener('loadeddata', function() { shot.classList.add('is-live'); });
      shot.appendChild(video);
    }
    if (video.getAttribute('src') !== src) {
      shot.classList.remove('is-live');
      video.poster = shot.dataset.video + '_' + theme() + '.webp';
      video.setAttribute('src', src);
    }
    if (!calm) video.play().catch(function() {});
  }
  const HUG_CSS = 'html,body{background:transparent!important}' +
    '#root>div,#root>div>div,.depictio-component-chrome{height:auto!important}';
  // A linked example: filter frames (data-live-linked) drive the frames of
  // data-live-views. Each view is a pack of exports, one per combination of
  // the filters' values; a filter frame posts its value and the views swap
  // to the matching export, drawn into a fresh frame so nothing flashes.
  const packs = {};
  function pack(base) {
    const url = base + '_' + theme() + '.json';
    if (!packs[url]) packs[url] = fetch(url).then(function(r) { return r.json(); });
    return packs[url];
  }
  function drawView(slot, base, key, hug, done) {
    pack(base).then(function(p) {
      const dir = new URL(base, location.href).href.replace(/[^/]*$/, '');
      const css = hug ? HUG_CSS : 'html,body{background:transparent!important}';
      const head = '<head><base href="' + dir + '"><style>' + css + '</style>';
      const frame = document.createElement('iframe');
      frame.title = slot.dataset.title;
      frame.addEventListener('load', function() {
        // The export renders once its module has run; give it a beat.
        setTimeout(function() {
          Array.from(slot.children).forEach(function(old) { if (old !== frame) old.remove(); });
          frame.classList.add('is-shown');
          if (done) done();
        }, 350);
      });
      frame.srcdoc = p.shell.replace('<head>', head).replace('__PAYLOAD__', function() { return p.variants[key]; });
      slot.appendChild(frame);
    });
  }
  function showLinked(shot) {
    let box = shot.querySelector('.cshow-live');
    if (box && box.dataset.theme === theme()) return;
    if (box) box.remove();
    shot.classList.remove('is-live');
    box = document.createElement('div');
    box.className = 'cshow-live is-linked';
    box.dataset.theme = theme();
    const title = shot.querySelector('a').getAttribute('data-title') || 'Live example';
    const state = {};
    const key = function() {
      const species = (state.species || []).slice().sort();
      const all = species.length === 0 || species.length === Number(shot.dataset.liveAll);
      const season = state.season || shot.dataset.liveSeasons.split('-');
      return (all ? '' : species.join('+')) + '|' + Math.round(season[0]) + '-' + Math.round(season[1]);
    };
    const filters = document.createElement('div');
    filters.className = 'cshow-linked-filters';
    const cards = document.createElement('div');
    cards.className = 'cshow-linked-cards';
    const plot = document.createElement('div');
    plot.className = 'cshow-linked-plot';
    box.append(filters, cards, plot);
    let pending = 0;
    const ready = function() { if (--pending === 0) shot.classList.add('is-live'); };
    const frames = shot.dataset.liveLinked.split(/\s+/).map(function(base) {
      const frame = document.createElement('iframe');
      frame.title = title;
      pending++;
      frame.addEventListener('load', function() {
        const style = frame.contentDocument.createElement('style');
        style.textContent = HUG_CSS;
        frame.contentDocument.head.appendChild(style);
        ready();
      }, { once: true });
      frame.src = base + '_' + theme() + '.html';
      filters.appendChild(frame);
      return frame;
    });
    const views = shot.dataset.liveViews.split(/\s+/).map(function(base, i, all) {
      const slot = document.createElement('div');
      slot.className = 'cshow-slot';
      slot.dataset.title = title;
      (i < all.length - 1 ? cards : plot).appendChild(slot);
      pending++;
      drawView(slot, base, key(), i < all.length - 1, ready);
      return { slot: slot, base: base, hug: i < all.length - 1 };
    });
    let shown = key();
    box.addEventListener('depictio-filter', function(event) {
      const f = event.detail || {};
      const value = Array.isArray(f.value) ? f.value : null;
      if (f.column_name === 'species') state.species = value;
      else if (f.column_name === 'year') state.season = value && value.length === 2 ? value : null;
      else return;
      const next = key();
      if (next === shown) return;
      shown = next;
      views.forEach(function(v) { drawView(v.slot, v.base, next, v.hug); });
    });
    box.frames = frames;
    shot.appendChild(box);
  }
  window.addEventListener('message', function(event) {
    const data = event.data || {};
    if (data.source !== 'depictio-embed' || data.type !== 'filter') return;
    root.querySelectorAll('.cshow-live.is-linked').forEach(function(box) {
      if (!box.frames.some(function(f) { return f.contentWindow === event.source; })) return;
      box.dispatchEvent(new CustomEvent('depictio-filter', { detail: data.filter }));
    });
  });

  function showLive(shot) {
    // One live example at a time: the others go back to their poster, which
    // frees their memory; the shared bundle stays cached for a return.
    root.querySelectorAll('video').forEach(function(v) { if (!shot || !shot.contains(v)) v.pause(); });
    root.querySelectorAll('div.cshow-live').forEach(function(box) {
      if (shot && shot.contains(box)) return;
      box.parentNode.classList.remove('is-live');
      box.remove();
    });
    if (!inView || !shot) return;
    if (shot.dataset.video) return showVideo(shot);
    if (shot.dataset.liveLinked) return showLinked(shot);
    const bases = (shot.dataset.liveGrid || shot.dataset.liveSrc || '').split(/\s+/).filter(Boolean);
    if (!bases.length) return;
    let box = shot.querySelector('.cshow-live');
    if (!box) {
      box = document.createElement('div');
      box.className = 'cshow-live' + (bases.length > 1 ? ' is-grid' : '') +
        (shot.dataset.liveLayout ? ' is-' + shot.dataset.liveLayout : '');
      const title = shot.querySelector('a').getAttribute('data-title') || 'Live example';
      const hug = shot.dataset.liveLayout === 'cols-4';
      bases.forEach(function() {
        const frame = document.createElement('iframe');
        frame.title = title;
        frame.addEventListener('load', function() {
          if (!frame.getAttribute('src')) return;
          if (hug) {
            // Let the card take its own height, over a transparent page, so
            // a row of them stays compact and a dropdown opens below it.
            const style = frame.contentDocument.createElement('style');
            style.textContent = HUG_CSS;
            frame.contentDocument.head.appendChild(style);
          }
          frame.dataset.loaded = '1';
          if (Array.from(box.children).every(function(f) { return f.dataset.loaded; })) {
            shot.classList.add('is-live');
          }
        });
        box.appendChild(frame);
      });
      shot.appendChild(box);
    }
    Array.from(box.children).forEach(function(frame, i) {
      const src = bases[i] + '_' + theme() + '.html';
      if (frame.getAttribute('src') === src) return;
      shot.classList.remove('is-live');
      frame.dataset.loaded = '';
      frame.setAttribute('src', src);
    });
  }
  const visibleShot = function() {
    return root.querySelector('.cshow-panel:not([hidden]) .cshow-shot:not([hidden])');
  };
  new MutationObserver(function() { showLive(visibleShot()); })
    .observe(document.body, { attributes: true, attributeFilter: ['data-md-color-scheme'] });

  function select(index, focus) {
    tabs.forEach(function(tab, i) {
      const on = i === index;
      tab.setAttribute('aria-selected', on ? 'true' : 'false');
      tab.tabIndex = on ? 0 : -1;
      panels[i].hidden = !on;
    });
    if (focus) tabs[index].focus();
    showLive(panels[index].querySelector('.cshow-shot:not([hidden])'));
    // Keep the selected pill in view when the tabs scroll sideways.
    if (root.querySelector('.cshow-tabs').scrollWidth > root.querySelector('.cshow-tabs').clientWidth) {
      tabs[index].scrollIntoView({ block: 'nearest', inline: 'nearest' });
    }
  }

  tabs.forEach(function(tab, i) {
    tab.addEventListener('click', function() { select(i, false); });
    tab.addEventListener('keydown', function(event) {
      const last = tabs.length - 1;
      const next = {
        ArrowDown: i === last ? 0 : i + 1,
        ArrowRight: i === last ? 0 : i + 1,
        ArrowUp: i === 0 ? last : i - 1,
        ArrowLeft: i === 0 ? last : i - 1,
        Home: 0,
        End: last
      }[event.key];
      if (next === undefined) return;
      event.preventDefault();
      select(next, true);
    });
  });

  panels.forEach(function(panel) {
    const pills = Array.from(panel.querySelectorAll('.cshow-ex'));
    const shots = Array.from(panel.querySelectorAll('.cshow-shot'));
    pills.forEach(function(pill) {
      pill.addEventListener('click', function() {
        pills.forEach(function(p) { p.setAttribute('aria-pressed', p === pill ? 'true' : 'false'); });
        shots.forEach(function(shot) {
          const on = shot.dataset.ex === pill.dataset.ex;
          shot.hidden = !on;
          if (on) showLive(shot);
        });
      });
    });
  });

  select(0, false);

  // Warm the other tabs' first images, current theme, once the section shows.
  if (!('IntersectionObserver' in window)) return;
  const idle = window.requestIdleCallback || function(fn) { return setTimeout(fn, 1200); };
  const observer = new IntersectionObserver(function(entries) {
    if (!entries.some(function(e) { return e.isIntersecting; })) return;
    observer.disconnect();
    inView = true;
    showLive(visibleShot());
    idle(function() {
      const dark = document.body.getAttribute('data-md-color-scheme') === 'slate';
      panels.forEach(function(panel) {
        const img = panel.querySelector('.cshow-shot .cshow-' + (dark ? 'dark' : 'light') + ' img');
        // Same URL as the img, so showing the tab later hits the cache.
        if (img) new Image().src = img.getAttribute('src');
      });
    });
  }, { rootMargin: '0px 0px -20% 0px' });
  observer.observe(root);
}

onPageReady(initComponentShowcase);
</script>
