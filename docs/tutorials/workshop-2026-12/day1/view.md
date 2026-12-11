---
title: "1. Read a shared dashboard"
description: "Hands-on 1: open the Guide, filter a dashboard on a habitat, read the filtered values and check the run in MultiQC, then compare two groups of samples. A Going further list follows."
glightbox: true
---

# 1. Read a shared dashboard

<div class="ws-strip" markdown>
[**0** Setup](get-started.md){ .ws-ep0 } [**1** Read](view.md){ .ws-ep1 .ws-here } [**2** Edit](edit-your-copy.md){ .ws-ep2 } [**3** Create](from-nf-core-run.md){ .ws-ep3 } [**4** Showcases](showcases.md){ .ws-ep6 } [**+** From files](from-a-file.md){ .ws-ep4 }
</div>

<div class="ws-meta ws-ep1" markdown>
<span class="ws-chip" markdown="span">:material-account-eye-outline: **Reader**</span> <span class="ws-chip" markdown="span">:material-database-outline: **nf-core/ampliseq**</span> <span class="ws-chip" markdown="span">:material-timer-outline: **Hands-on 1 · 10 min**</span> <span class="ws-chip" markdown="span">:material-flag-outline: **After episode 0**</span>
</div>

!!! callout "You are a reader"
    - You open a dashboard shared with you, or a public one, as a collaborator, a PI, a reviewer or a public visitor would after it is published.
    - nf-core/ampliseq ran on 12 samples from 4 habitats, and the dashboard is shared with you.
    - You change nothing in the project: filters and groups stay with you.

!!! overview "Overview"
    **Questions**

    - How do I narrow a dashboard to the samples I care about?
    - What do the values say once it is filtered, and how do I check the quality of the run?
    - How do I compare two groups of samples?

    **Objectives**

    - Open the Guide of a dashboard and use its **Show me** buttons.
    - Read the filtered values, and find a MultiQC value with the dashboard search.
    - Optional: save two groups in **Analysis** mode and compare them.

Open **nf-core/ampliseq** from **Dashboards**.

## :material-book-open-variant: Hands-on 1 · Step 1: open the Guide { #guide }

Every dashboard comes with a **Guide**: one page that explains how to move around it, filter it and read its components. We do this step together, live.

1. In the left sidebar, under **Filters**, click **Guide**.
2. In any part, click **Show me**, for example **Show me the filter**: it rings the control in a small working example. What you try there does not change the dashboard.
3. Click **Back to Overview**, at the top right.

![The part Filter the data of the Guide: its explanation, a small example with a filter and a figure, and the button Show me the filter](../../../images/tutorials/workshop/ep1_guide_showme.webp){ .ws-shot }

## :material-filter-variant: Step 2: filter the samples { #filter }

1. Click **Filters** in the left sidebar. The panel is the same on every tab: **Sample filters**, **Campaign design** (date, site) and **Environment** (collapsed: click to open).
2. Set **Habitat** to *Soil*. Open the tabs one after the other: the filter comes with you. To reset, click the red eraser in the panel header.

![The Overview tab of the nf-core/ampliseq dashboard, with the Filters panel on the left](../../../images/tutorials/workshop/app_community.webp){ .ws-shot }

## :material-help-circle-outline: Step 3: ask the values { #values }

Now that the dashboard is filtered, read what it says.

1. With **Habitat** set to *Soil*, go back to **Overview** and scroll to **Key figures**: how many **Samples** and **Phyla** are left?
2. Clear the filter (red eraser in the panel header). Under **Environment**, drag **Temperature (°C)** to a maximum of 6: how many samples are left, from which habitats?
3. Clear the filter again, and check the run in the ![MultiQC](../../../images/tutorials/workshop/multiqc-icon.svg){ .ws-logo .ws-logo-mono .off-glb } MultiQC report: press **Ctrl+K** (**⌘K** on a Mac), or click the magnifier :material-magnify: **Search this dashboard** in the bottom toolbar. The search covers every tile of every tab and opens the tab that holds what you pick. Type *Filtered Reads* and open it: a Cutadapt plot, on the **MultiQC** tab. In red, the read pairs removed when the primers were trimmed. Which sample lost the biggest share of its pairs?

![The dashboard search with Filtered Reads typed: one result, a MultiQC tile](../../../images/tutorials/workshop/ep1_search_filtered_reads.jpg){ .ws-shot }

??? solution "Answer"
    1. 3 samples of 12, and 26 phyla (57 without the filter): the link carries the three soil samples to the taxonomy.
    2. 5 samples: 2 *Riverwater* (SRR10070130, SRR10070134) and 3 *Soil*.
    3. SRR10070132: 10,488 of its 50,654 pairs (21 %), against 2 to 7 % for the others. It is also the sample with the fewest reads (0.05 M in **General Stats**) and the shortest after trimming. It is a groundwater sample: keep it in mind when you read its results.

!!! challenge "Challenge: find the samples without choosing a habitat"
    Clear the filters. With **Environment** only, keep **Nitrate** of at least 15 mg/L **and** **Temperature** of at most 6 °C. Which habitat is left, how many samples and phyla?

    ??? solution "Solution"
        Only *Soil*: 3 samples (SRR10102392, SRR10102393, SRR10102394) and 26 phyla, as with **Habitat** = *Soil*. Filters add up: a sample must pass all of them.

!!! question "Check your understanding"
    You set a filter on **Habitat**, a column of the metadata. Why did the **Phyla** card, which reads the taxonomy, change too?

    ??? solution "Answer"
        The metadata is linked to the other data collections, so the filter reaches them. **Sample filters** carries a pin :material-pin:, so its filters reach every tab. A box selection on a figure (Step 4) acts on its own tab only.

## :material-chart-scatter-plot: Step 4 (optional): Analysis mode, two groups, then Compare { #groups .ws-analysis }

If you have time left. **Analysis** (bottom toolbar) keeps selections as named groups and compares them; groups stay in your browser. Clear all filters first. Use **Water** (*Riverwater*, *Groundwater*) and **Solid** (*Sediment*, *Soil*), so your results match the challenge.

1. Open **Ordination & Clustering**, then click **Analysis** in the bottom toolbar.
2. On the PCoA, use **Box select** on the six water points on the left (hover a point for its ID). In the **Analysis** panel, name the group `Water` and click **Save group**.
3. Box-select the six other points and save them as `Solid`.
4. Turn on **Compare groups in cards**, then open **Alpha Diversity**: each card shows one value per group beside **All**.

![Two saved groups, Water and Solid, colour the PCoA and the distance matrix](../../../images/tutorials/workshop/hands_groups.webp){ .ws-shot }

!!! challenge "Challenge: compare two groups"
    With your groups **Water** and **Solid**, read the **Shannon** and **Observed ASVs** cards of **Alpha Diversity**. Which group is the more diverse, and by how much?

    ??? solution "Solution"
        **Solid**: Shannon about 9.0 against 6.2 for **Water**, and about 1050 observed ASVs against 470 (medians of each group).

!!! keypoints "Key points"
    - A dashboard is made of components, grouped in sections, on tabs: filters on the left, a bottom bar for search, comments, Analysis and Edit.
    - Filter first, then read the values: the key figures follow the filters. The dashboard search finds a MultiQC plot on any tab.
    - A filter of a pinned section reaches every tab. From the metadata, the links carry the picked samples to every data collection, MultiQC included.
    - **Analysis** keeps selections as groups and compares them in the cards; groups stay in your browser.
    - As a reader, the dashboard and its data are read only. Others see your view only through a view link.

!!! further "Going further"
    - Building and editing dashboards: [Dashboards](../../../features/dashboards.md).
    - How a filter reaches the other data collections: [Cross-DC filtering](../../../features/cross-dc-filtering.md).
    - Selecting points, rows and markers: [Interactive selection](../../../features/interactive-selection-filtering.md).
    - Comments on a figure: Day 2, [Collaborate and export](../day2/collaborate-and-export.md).

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Previous</span><span class="ws-t">0. Setup</span>](get-started.md){ .ws-prev .ws-ep0 }
[<span class="ws-k">Next episode</span><span class="ws-t">2. Make your own copy and edit it</span>](edit-your-copy.md){ .ws-go .ws-ep2 }
</div>
