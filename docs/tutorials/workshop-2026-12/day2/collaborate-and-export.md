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

    - How do I comment on a figure and go back to a version?
    - How do I share a project?
    - How do I hand a dashboard over as a file?

    **Objectives**

    - Comment on a figure and annotate it.
    - Save a version and compare it with the previous one.
    - Share the project with your group, and optionally export the dashboard.

You own the **nf-core/viralrecon** dashboard that episode 2 created. Open your project from the **Projects** page, then the dashboard.

## :material-comment-text-outline: Hands-on 3 · Step 1: comment and annotate { #comment-and-annotate }

Open the **Sample QC** tab and find **Genome covered per sample, at 1x and at 10x**, a bar chart.

!!! info "In view mode, and on your own project"
    Comments and annotations are in **view** mode, not in **Edit** mode. Anyone who can open the dashboard can comment. **Annotate** needs the **Owner** or **Editor** role on the **project**: owning a dashboard is not enough. On your Day 1 ampliseq copy, inside the shared *ampliseq-demo* project, you can comment but not annotate.

1. **Comment.** In **view** mode, hover the figure and click the **comment icon**. The thread keeps your filters and selection. Type a remark, for example `SAMPLE2_PE covers only 90 % of the genome at 10x. Keep it, or sequence it again?`, and click **Post**.
2. **Annotate.** As owner or editor of the project, hover the figure and click **Annotate**, then **Note**, then the bar of the sample you mean. Type a label, for example `Lowest breadth at 10x`, and click **Save**. Click **Leave annotate mode**.
3. **Reply, resolve, show.** Others can reply in the thread. A **resolved** thread leaves the list. **Visible to viewers** shows your notes to readers.

![The bar chart with its note on SAMPLE2_PE, and the Comments panel](../../../images/tutorials/workshop-cli/ep3vr_2_comment.jpg){ .ws-shot }

Annotate a bar chart: on a figure with a log axis, the note is saved but not drawn.

## :material-history: Step 2: edit a component, save, compare { #versions }

Every save records a version of the dashboard, and each component keeps its own history: you cannot break anything for good.

1. Click **Edit** in the dock. If a **Not now** button appears, click it.
2. On the **Sample QC** tab, open the **Component actions** menu of the same bar chart, then click **Edit**. Make changes you will see:

    - Open **Card header & style**. Set **Style** to **Minimal**, change the **Title** (for example `Breadth of coverage per sample`), type a **Caption** (for example `Bars under the 90% line need a second look.`), and pick an **Icon** with a colour.
    - Then change the figure itself. It is a code figure: below the card options, the editor shows its Python code. Two statements change, the one that starts with `fig = px.bar(` and the one that starts with `fig.add_hline(`. Replace each with the version below, split over several lines to read it easily; every other line stays as it is.

        ```python
        fig = px.bar(
            d.to_pandas(), x='sample', y='breadth', color='depth', barmode='group',
            color_discrete_sequence=['#2A9D8F', '#F4A261'],                       # new: bar colours
            labels={'sample': 'Sample', 'breadth': 'Breadth (%)', 'depth': 'Depth'},  # new: axis title
        )
        ```

        ```python
        fig.add_hline(
            y=90, line_dash='dash', line_color='#C1121F', line_width=3,         # new: 90 %, red, thick
            annotation_text='90% floor',
        )
        ```

        What you will see: teal and orange bars, a thick red line at 90 %, and the axis named *Breadth (%)*.

    Click **Save changes**.

3. Click **Save** in the dock. Your dashboard now has a new version.
4. Open the **Component actions** menu again and click **History**. Use the left arrow to go to the previous version, then switch on **Compare**: the previous version is on the left, **Current** on the right. The card, the bar colours and the threshold line differ.

![Component history in Compare mode: previous version on the left, current on the right](../../../images/tutorials/workshop-cli/ep3vr_3_history.jpg){ .ws-shot }

**Restore this component** brings the old one back, and leaves the rest of the dashboard as it is. **Bookmark** a version to find it again.

## :material-account-multiple-outline: Step 3: share the project with your group { #share }

The project decides who sees its dashboards. Go back to your project and click **Permissions**, then:

1. **Check that it is Private.** The project of your own run is **Private**: only the people you list can open it. If the page says **Public** (any signed-in user can open it), switch it to **Private**.
2. **Add your group.** There are two groups, :material-tea: **tea** and :material-coffee: **coffee**, and you are in one. Under **Groups**, type your group in **Search groups**, pick it and click **Add group**.
3. **Choose Editor.** On the row of your group, change **Viewer** to **Editor**. An **Editor** can change the dashboards; a **Viewer** can only look.

**Everyone with access** now lists you and your group. Last, open the project of someone in your group, then its dashboard. In view mode, leave a **comment** and a **Note** on a bar: as **Editor** of their project, you can do both.

![The Permissions page: Private project, the group tea as Editor, and Everyone with access](../../../images/tutorials/workshop-cli/ep3vr_4_share.jpg){ .ws-shot }

## :material-file-export-outline: Step 4 (optional): export it for offline use { #export }

!!! note "Optional"
    Skip it if you are short of time: nothing depends on it.

**Export** gives you a file for someone who has no account. Choose one of three:

| Choice | File | Result |
|---|---|---|
| :material-file-document-multiple-outline: **Report + dashboard** | :material-language-html5: HTML file | :material-gesture-tap: Interactive |
| :material-file-document-outline: **Report** | :material-file-pdf-box: PDF file | :material-image-outline: Static |
| :material-view-dashboard-outline: **Dashboard only** | :material-language-html5: HTML file | :material-gesture-tap: Interactive |

!!! warning "The data is inside"
    The HTML files are **self-contained**: the data is inside. Anyone you send them to can read it, with no sign-in.

1. Click the gear in the header (**Settings**), then **Export**. Under **Dashboard only (serverless)**, click **Export dashboard…**. Every export uses your current filters.

    !!! info "On a public dashboard, Export starts with files that are ready"
        A public project, such as those on [showcases](https://showcases.depictio.embl.org), can keep its files already built: **Export** opens on **Ready to download**, with the default view and no filters. Your own filters are under **Your own view**. Your project is private since step 3, so you see the cards directly.

        ![Settings, Export on a public dashboard: Ready to download, then Your own view](../../../images/tutorials/workshop-cli/ep3vr_5_ready.jpg){ .ws-shot }

    ![Dashboard settings, Export: the three choices](../../../images/tutorials/workshop-cli/ep3vr_5_export.jpg){ .ws-shot }

2. A dialog lists what the file will carry. **Live** tiles are redrawn in the browser, **Frozen** tiles ship as a picture of the current view, and **Omitted** tiles are left out.
3. Click **Export**. Building the file takes about a minute; it weighs about 70 MB.

**Open it from disk.** The file works without a server:

1. Turn the network off.
2. Open the `.html` file from your disk.
3. On the **Sample QC** tab, open **Filters** and pick a **Sample ID**: the cards follow. Tabs and tables work too.

![The exported file opened from disk: SAMPLE2_PE picked in the filter panel](../../../images/tutorials/workshop-cli/ep3vr_5_offline.jpg){ .ws-shot }

<small>Known limit (1.24.7): in a file built on your own view, a few code figures (for example *Median depth against genome covered at 10x* and *Breadth of coverage per sample*) can show a `pyarrow` error instead of a plot. They draw normally on the server.</small>

!!! keypoints "Key points"
    - A comment keeps your filters; a note stays on its figure.
    - Every save is a version; a component's history compares and restores it.
    - **Permissions** says who sees the project, as owner, editor or viewer. Optional: **Export** gives HTML files that hold the data and open from disk.

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Previous</span><span class="ws-t">2. An nf-core run with its template</span>](nf-core-run.md){ .ws-prev .ws-ep2 }
[<span class="ws-k">Then</span><span class="ws-t">Going further</span>](going-further.md){ .ws-go .ws-ep4 }
</div>
