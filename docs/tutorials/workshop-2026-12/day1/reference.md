---
title: "Reference"
description: "The words used in the Depictio workshop, in one table."
glightbox: true
---

# Reference

<div class="ws-meta ws-ep0" markdown>
<span class="ws-chip" markdown="span">:material-book-alphabet: **For learners**</span>
</div>

A page to look a word up in, when a lesson uses one you do not know. There is nothing to read in advance. Each concept keeps one colour in every figure of the lesson and of the docs:

![Depictio's concepts in the app's colours and icons: project and data collection teal, dashboard orange, run and version yellow, link grey, you blue](../../../images/data-model/concepts_light.png#only-light){ .ws-diagram }
![Depictio's concepts in the app's colours and icons: project and data collection teal, dashboard orange, run and version yellow, link grey, you blue](../../../images/data-model/concepts_dark.png#only-dark){ .ws-diagram }

| Word | Meaning |
|---|---|
| :material-jira:{ .ws-ic .ws-ic-project } **Project** | Where the data and its dashboards live, with who can open them. Built from one or more pipeline runs, or from files you add |
| :material-table:{ .ws-ic .ws-ic-dc } **Data collection** | One kind of data in a project, read from one file or several. Its type says what it holds: table, MultiQC report, images, phylogenetic tree, genome tracks, GeoJSON… |
| :material-link-variant:{ .ws-ic .ws-ic-link } **Link** (Cross-DC link) | Says which identifiers match between two data collections, so that a filter on the source narrows the target. It goes one way. The column names may differ, and a MultiQC report is matched on its sample names. Nothing is copied or merged |
| :material-set-center:{ .ws-ic .ws-ic-dc } **Join** | Two table data collections merged, on shared columns, into a new one, `joined_<name>`. The two stay as they are, and the joined table is rebuilt whenever one of them changes. Made in the browser with **Add join**, or written in `project.yaml` (`joins:`) for the command-line client |
| :material-table-column-plus-after:{ .ws-ic .ws-ic-other } **Add columns** | Copies columns from a file onto an existing table data collection, in place, matched on a column, as a new version of that table. No new table. For owners and editors, on uploaded tables |
| :material-view-dashboard:{ .ws-ic .ws-ic-dash } **Dashboard** | A set of components, in tabs, that read the data collections of one project |
| :material-chart-scatter-plot:{ .ws-ic .ws-ic-other } **Component** | One tile of a dashboard, reading one data collection: figure, table, card, filter, map, text, ![MultiQC](../../../images/tutorials/workshop/multiqc-icon.svg){ .ws-logo .ws-logo-mono .off-glb } MultiQC plot |
| :material-folder-play-outline:{ .ws-ic .ws-ic-run } **Run** | One batch of results added to a project: one execution of a pipeline, one upload, one field season. A project can hold several |
| :material-database-plus-outline:{ .ws-ic .ws-ic-other } **Append** | New rows added to a table with **Manage data**. A new version of the table, not a new run; the joins that read it are rebuilt |
| :material-folder-search-outline:{ .ws-ic .ws-ic-other } **Read in place** | You upload nothing: Depictio reads the files where they are (S3, a web address) and the source is never changed, but it still copies the tables it builds into its own storage; the dashboards read that copy |
| :material-upload:{ .ws-ic .ws-ic-other } **Upload** | The files are copied into Depictio |
| :material-file-cog-outline:{ .ws-ic .ws-ic-other } **Template** | What Depictio knows about a pipeline: which outputs to read, how to link them, which dashboard to build |
| :material-script-text-outline:{ .ws-ic .ws-ic-other } **Recipe** | A small script shipped with a template: it reads raw pipeline files and writes one tidy table, for example the QIIME2 `faith_pd` output as `alpha_diversity`. You rarely write one |
| :material-history:{ .ws-ic .ws-ic-version } **Version** | Each change of a table (an edit, an append, **Add columns**) and each save of a dashboard is kept; earlier ones can be shown or restored |
| :material-clock-outline:{ .ws-ic .ws-ic-you } **What's new** | What changed in a dashboard's data since your last visit |
| :material-account-key-outline:{ .ws-ic .ws-ic-other } **Owner, editor, reader** | Who can change a project or dashboard (owner, editor) and who can only open it (reader, *Viewer* on the Permissions page) |
| :material-account-multiple-outline:{ .ws-ic .ws-ic-you } **Group** | A named selection of samples, kept in your browser, compared in the cards |
| :material-account-group-outline:{ .ws-ic .ws-ic-other } **User group** | A set of accounts, created by an administrator. A project shared with it is open to all its members |
| :material-earth:{ .ws-ic .ws-ic-other } **Public** | A project every signed-in account can open |

The full picture: [Data model](../../../features/data-model.md).
