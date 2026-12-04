---
glightbox: true
title: "3. Work on your dashboard, together"
description: "Hands-on 3: on your own nf-core/viralrecon dashboard, comment and annotate a figure, save a version and compare it with the previous one, share the project with a group, and export the dashboard as one HTML file that opens without a server."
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
    - How do I keep a safe copy of my work, share it, or send it to someone with no server?

    **Objectives**

    - Comment on a figure and annotate it.
    - Save a version, then compare a component with the previous one.
    - Share the project with your group.
    - Export the dashboard as one HTML file.

You own the **nf-core/viralrecon** dashboard that episode 2 created: you can edit it, share it and export it. Work through the four steps in order. Open your project from the **Projects** page, and the dashboard from the project.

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
2. On the **Sample QC** tab, hover the same bar chart and open its **Component actions** menu, then click **Edit**. Open **Card header & style** and change the title, for example to `Genome covered per sample, at 1x and at 10x`. Click **Save changes**.
3. Click **Save** in the dock. Your dashboard now has a new version.
4. Open the **Component actions** menu of the chart again and click **History**. Use the left arrow to go to the previous version, then switch on **Compare**: the previous version is on the left, the component as it is now (**Current**) on the right. The titles differ.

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

## :material-file-export-outline: Step 4: export it for offline use { #export }

A dashboard does not have to stay on the server.

1. Click the gear in the header (**Settings**), then **Export**. Under **Dashboard only (serverless)**, click **Export dashboard…**. Every export uses the filters you have right now.

    !!! info "On a public dashboard, Export starts with files that are ready"
        A public project, such as the ones on [showcases](https://showcases.depictio.embl.org), can keep its files already built. **Export** then opens on **Ready to download**: they download at once and show the default view, with no filters. The cards for your own filters are under **Your own view**. Your project is private since step 3, so you see the cards directly.

        ![Settings, Export on a public dashboard: Ready to download with the report and dashboard, the report as PDF and the dashboard alone, then Your own view](../../images/tutorials/workshop-cli/ep3vr_5_ready.jpg){ .ws-shot }

    ![Dashboard settings, Export: the report, the report with the dashboard, and the dashboard alone](../../images/tutorials/workshop-cli/ep3vr_5_export.jpg){ .ws-shot }

2. A dialog lists what the file will carry: every tile of the dashboard with its tier, and the tables, with their rows and columns. **Live** tiles are redrawn in the browser. **Frozen** tiles ship as a picture of the current view. **Omitted** tiles are left out. Read it before you go on.
3. Click **Export**. Building the file takes about a minute; it weighs about 70 MB, the Python runtime included.
4. Turn the network off, and open the `.html` file from your disk. On the **Sample QC** tab, open **Filters** and pick a **Sample ID**: the cards follow.

![The exported file opened from disk, on the Sample QC tab: SAMPLE2_PE picked in the filter panel, the cards read that sample only](../../images/tutorials/workshop-cli/ep3vr_5_offline.jpg){ .ws-shot }

!!! bug "One figure of the file shows an error"
    With Depictio 1.24, the figure **Median depth against genome covered at 10x** reads *importing 'pyarrow' is not allowed in a code figure* in the exported file. It draws normally on the server.

!!! warning "Anyone you send the file to can read this data"
    The dialog says it: *Anyone you send it to can read this data, with no sign-in.* Check the tables it lists before you send it.

!!! question "Check your understanding"
    Your group is **Editor** on your project. Can someone in your group change the title you edited in step 2? Can someone in the other group read your comment?

    ??? solution "Answer"
        Your group can: an **Editor** changes and saves the dashboard, and every save is a version you can go back to. The other group cannot read anything: a **Private** project opens only to its members.

!!! challenge "Challenge: what stays interactive"
    Open **Export dashboard…** again, and read the dialog without exporting. How many tiles stay interactive, how many do not, and how large can the file be at most?

    ??? solution "Solution"
        On the nf-core/viralrecon dashboard, **122 of 126** tiles stay interactive (**Live**). Four do not: **3** are **Frozen**, **1** is **Omitted**. The dialog announces **up to about 60 MB**; the file built when this lesson was checked weighed 69 MB.

        ![The export dialog: 122 of 126 tiles stay interactive, Live 122, Frozen 3, Omitted 1, and the list of tables the file carries](../../images/tutorials/workshop-cli/ep3vr_5_dialog.jpg){ .ws-shot }

!!! keypoints "Key points"
    - A comment and a note stay on the figure they were written on.
    - Every save is a version. The history of a component compares it with an earlier one, and restores just that component.
    - **Permissions** says who sees the project: public or private, then people or groups, each as owner, editor or viewer.
    - **Dashboard only (serverless)** exports one HTML file with the filters you have at that moment. Anyone who gets it can read its data.

??? note "Bonus · Label samples in Metadata mode, on your ampliseq copy"
    nf-core/ampliseq publishes its sample metadata in `input/`, so your project has a sample table you can label; viralrecon publishes none. Here you label four samples, then colour the ampliseq figures by your labels.

    1. On your **nf-core/ampliseq (copy)** dashboard, click **Metadata** in the dock at the bottom. A panel opens on the right. It shows the table **metadata**, with **key: ID**: one row per sample.
    2. Next to **Columns**, click the green **+**. Type `my_group` and click **Add**. A new teal column appears.
    3. Double-click the `my_group` cell of a row, type a label, and press Enter. Do it for four samples: `water` for `SRR10070130` (Riverwater) and `SRR10070132` (Groundwater), `solid` for `SRR10070149` (Sediment) and `SRR10102392` (Soil).
    4. In the header of `my_group`, click the chart icon. The **Analysis** button in the dock now shows **2** (your two groups, `solid` and `water`).
    5. Click **Analysis**. Under **Color figures by**, click **A column**, then **Pick a column…**, and choose `my_group` (it is at the end of the list). The panel switches to **My groups**. On the Overview tab it says that no component can receive the groups: that is expected.
    6. In the icon bar on the left, click the scatter-plot icon, the fourth from the top. This is the **Ordination & Clustering** tab. In **Sample ordination (PCoA, Bray-Curtis)** the legend now reads **solid**, **water**, **Other**: the grey **Other** is every sample you did not label. The heatmap beside it shows the same groups.

    ![The Metadata panel of the ampliseq copy: the table metadata, key ID, and the new my_group column with water on two rows and solid on two rows](../../images/tutorials/workshop-cli/ep3_bonus_metadata.jpg){ .ws-shot }

    ![The Ordination and Clustering tab after the colouring: the PCoA legend shows solid, water and Other, and the Bray-Curtis heatmap has a Group legend with solid and water](../../images/tutorials/workshop-cli/ep3_bonus_metadata_ordination.jpg){ .ws-shot }

    The labels stay on your dashboard. The colouring is a temporary view: the Analysis panel says it stays in this browser and nobody else sees it. The **Alpha Diversity** tab also takes the groups (in **Rarefaction curves**); the taxon bar charts of **Community & Diversity** do not.

??? note "Bonus · Fix your comment"
    Open the comments of the bar chart again. Hover your comment and click the pencil. Change the text so that it also quotes the depth of the sample, and save it.

    ??? solution "Solution"
        The text is replaced, and the comment stays on the figure. Example: `SAMPLE2_PE has the lowest depth (181) and only 90 % of the genome at 10x. Keep it, or sequence it again?`

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Previous</span><span class="ws-t">2. An nf-core run with its template</span>](nf-core-run.md){ .ws-prev .ws-ep2 }
[<span class="ws-k">Then</span><span class="ws-t">Going further</span>](going-further.md){ .ws-go .ws-ep4 }
</div>
