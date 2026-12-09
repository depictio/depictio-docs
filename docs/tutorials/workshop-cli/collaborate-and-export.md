---
glightbox: true
title: "3. Work on your dashboard, together"
description: "Hands-on 3: on your own nf-core/viralrecon dashboard, comment and annotate a figure, save a version and compare it with the previous one, share the project with a group, and, optionally, export the dashboard as one HTML file that opens without a server."
---

# 3. Work on your dashboard, together

<div class="ws-strip" markdown>
[**0** Setup](setup.md){ .ws-ep0 } [**1** No template](project-builder.md){ .ws-ep1 } [**2** nf-core run](nf-core-run.md){ .ws-ep2 } [**3** Together](collaborate-and-export.md){ .ws-ep3 .ws-here } [**+** Going further](going-further.md){ .ws-ep4 }
</div>

<div class="ws-meta ws-ep3" markdown>
<span class="ws-chip" markdown="span">:material-pencil-outline: **Owner of the project**</span> <span class="ws-chip" markdown="span">:material-web: **In the browser**</span> <span class="ws-chip" markdown="span">:material-database-outline: **Your nf-core/viralrecon dashboard**</span> <span class="ws-chip" markdown="span">:material-timer-outline: **Hands-on 3 · 15 min**</span>
</div>

!!! overview "Overview"
    **Questions**

    - How do I talk about a figure with a colleague?
    - How do I keep a safe copy of my work and share it?
    - Optional: how do I send a dashboard to someone with no server?

    **Objectives**

    - Comment on a figure and annotate it.
    - Save a version, then compare a component with the previous one.
    - Share the project with your group.
    - Optional: export the dashboard as one HTML file.

You own the **nf-core/viralrecon** dashboard that episode 2 created: you can edit it, share it and export it. Work through the three steps in order; the export is optional. Open your project from the **Projects** page, and the dashboard from the project.

## :material-comment-text-outline: Hands-on 3 · Step 1: comment and annotate { #comment-and-annotate }

Open the **Sample QC** tab and find **Genome covered per sample, at 1x and at 10x**, a bar chart.

!!! info "In view mode, and on your own project"
    Comments and annotations are in **view** mode: in **Edit** mode their icons are not there. Anyone who can open the dashboard can comment. **Annotate** needs the **Owner** or **Editor** role on the **project**: owning a dashboard is not enough. So on your Day 1 ampliseq copy, inside the shared *ampliseq-demo* project, you can comment but not annotate.

1. **Comment.** Hover the figure and click the comments icon in its action bar. Type your remark, for example `SAMPLE2_PE covers only 90 % of the genome at 10x. Keep it, or sequence it again?`, and click **Post**.
2. **Annotate.** Hover the figure again and click **Annotate**. In the tool palette, pick **Note**, and click the bar of the sample you mean. Type a label, for example `Lowest breadth at 10x`, and click **Save**. Click **Leave annotate mode**.

![The bar chart with its note on SAMPLE2_PE, and the Comments panel with the comment](../../images/tutorials/workshop-cli/ep3vr_2_comment.jpg){ .ws-shot }

Use a bar chart for the note. On a figure with a log axis, the note is saved but not drawn.

## :material-history: Step 2: edit a component, save, compare { #versions }

You cannot break anything for good: every save records a version, and each component keeps its own history.

1. Click **Edit** in the dock. If a **Not now** button appears, click it.
2. On the **Sample QC** tab, hover the same bar chart and open its **Component actions** menu, then click **Edit**. Open **Card header & style**. Change the **Title**, for example to `Genome covered per sample, at 1x and at 10x (v2)`, and type a **Caption**, for example `Bars under 90 % at 10x need a second look.`. Click **Save changes**.
3. Click **Save** in the dock. Your dashboard now has a new version.
4. Open the **Component actions** menu of the chart again and click **History**. Use the left arrow to go to the previous version, then switch on **Compare**: the previous version is on the left, the component as it is now (**Current**) on the right. The title and the caption differ.

![Component history in Compare mode: the version saved before on the left, the current component on the right](../../images/tutorials/workshop-cli/ep3vr_3_history.jpg){ .ws-shot }

**Restore this component** brings the old one back. The rest of the dashboard stays as it is.

## :material-account-multiple-outline: Step 3: share the project with your group { #share }

A dashboard belongs to a project, and the project decides who sees it. Your account is in one of two groups: **tea** or **coffee**.

1. Go back to your project and click **Permissions**.
2. A project ingested from a template reads **Public**: any signed-in user can open it. Switch it to **Private** (*Only listed members can view this project*).
3. Under **Groups**, type your group in **Search groups**, pick it and click **Add group**. On its row, change **Viewer** to **Editor**.
4. Read **Everyone with access**: you, and each member of your group.
5. On the **Projects** page, open the project of someone in your group, then its dashboard. In view mode, leave a **comment** and a **Note** on a bar: as **Editor** of their project, you can do both.

![The Permissions page: the project is Private, the group tea is Editor, and Everyone with access lists the two members of the group](../../images/tutorials/workshop-cli/ep3vr_4_share.jpg){ .ws-shot }

## :material-file-export-outline: Step 4 (optional): export it for offline use { #export }

!!! note "Optional"
    Nothing after this depends on it. Skip it if you are short of time.

A dashboard does not have to stay on the server.

1. Click the gear in the header (**Settings**), then **Export**. Under **Dashboard only (serverless)**, click **Export dashboard…**. Every export uses the filters you have right now.

    !!! info "On a public dashboard, Export starts with files that are ready"
        A public project, such as the ones on [showcases](https://showcases.depictio.embl.org), can keep its files already built. **Export** then opens on **Ready to download**: they download at once and show the default view, with no filters. The cards for your own filters are under **Your own view**. Your project is private since step 3, so you see the cards directly.

        ![Settings, Export on a public dashboard: Ready to download with the report and dashboard, the report as PDF and the dashboard alone, then Your own view](../../images/tutorials/workshop-cli/ep3vr_5_ready.jpg){ .ws-shot }

    ![Dashboard settings, Export: the report, the report with the dashboard, and the dashboard alone](../../images/tutorials/workshop-cli/ep3vr_5_export.jpg){ .ws-shot }

2. A dialog lists what the file will carry: every tile of the dashboard with its tier, and the tables, with their rows and columns. **Live** tiles are redrawn in the browser. **Frozen** tiles ship as a picture of the current view. **Omitted** tiles are left out.
3. Click **Export**. Building the file takes about a minute; it weighs about 70 MB, the Python runtime included.
4. Turn the network off, and open the `.html` file from your disk. On the **Sample QC** tab, open **Filters** and pick a **Sample ID**: the cards follow.

![The exported file opened from disk, on the Sample QC tab: SAMPLE2_PE picked in the filter panel, the cards read that sample only](../../images/tutorials/workshop-cli/ep3vr_5_offline.jpg){ .ws-shot }

!!! bug "Known limit of Depictio 1.24.7"
    In the exported file, the figure **Median depth against genome covered at 10x** can show an error (*importing 'pyarrow' is not allowed in a code figure*) instead of a plot. It draws normally on the server.

!!! keypoints "Key points"
    - A comment and a note stay on the figure they were written on.
    - Every save is a version. The history of a component compares it with an earlier one, and restores just that component.
    - **Permissions** says who sees the project: public or private, then people or groups, each as owner, editor or viewer.
    - Optional: **Dashboard only (serverless)** exports one HTML file with the filters you have at that moment.

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Previous</span><span class="ws-t">2. An nf-core run with its template</span>](nf-core-run.md){ .ws-prev .ws-ep2 }
[<span class="ws-k">Then</span><span class="ws-t">Going further</span>](going-further.md){ .ws-go .ws-ep4 }
</div>
