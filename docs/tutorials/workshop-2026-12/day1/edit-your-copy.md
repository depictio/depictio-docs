---
title: "2. Make your own copy and edit it"
description: "Hands-on 2: duplicate the shared nf-core/ampliseq dashboard, edit your copy, add a figure and an advanced figure (a volcano plot), and save. More component types and figures as code are in Bonus blocks."
glightbox: true
---

# 2. Make your own copy and edit it

<div class="ws-strip" markdown>
[**0** Setup](get-started.md){ .ws-ep0 } [**1** Read](view.md){ .ws-ep1 } [**2** Edit](edit-your-copy.md){ .ws-ep2 .ws-here } [**3** Create](from-nf-core-run.md){ .ws-ep3 } [**4** Showcases](showcases.md){ .ws-ep6 } [**+** From files](from-a-file.md){ .ws-ep4 }
</div>

<div class="ws-meta ws-ep2" markdown>
<span class="ws-chip" markdown="span">:material-pencil-outline: **Designer**</span> <span class="ws-chip" markdown="span">:material-database-outline: **Your copy of nf-core/ampliseq**</span> <span class="ws-chip" markdown="span">:material-timer-outline: **Hands-on 2 · 10 min**</span> <span class="ws-chip" markdown="span">:material-flag-outline: **After episode 1**</span>
</div>

!!! overview "Overview"
    **Questions**

    - Can I change a dashboard someone shared with me?
    - How do I add a figure, and keep it?
    - What is an advanced figure, and how is it different from a figure?

    **Objectives**

    - Duplicate a dashboard into a copy of your own.
    - Open your copy in **Edit** mode and add a figure.
    - Add an advanced figure: a volcano plot, with its own controls.
    - Save it.

The shared dashboard almost suits you. You cannot change it, since others use it as it is. You make a **copy**: the copy belongs to you, and you are its **owner**. As a **designer**, you change the dashboard, never the data.

## :material-content-copy: Hands-on 2 · Step 1: make your copy { #make-your-copy }

1. On **Dashboards**, open the **⋮** menu of **nf-core/ampliseq** and click **Duplicate**. The copy is made at once: **nf-core/ampliseq (copy)**.
2. Rename it with your first name. On the copy whose **Owner** is your e-mail, open **⋮**, then **Edit**. In **Dashboard Title**, write for example `nf-core/ampliseq Ana`, then **Save Changes**. Everyone who opens the project sees your copy in the list, read-only: with a name, you find yours.

![The Dashboard actions menu of a dashboard: Open, Duplicate and Export JSON](../../../images/tutorials/workshop/ep1_basics_dash_actions.webp){ .ws-shot }

## :material-pencil-outline: Step 2: open it in Edit mode

Open your copy and click **Edit**, the pencil icon in the bottom toolbar. Then open the tab **Alpha Diversity** in the left panel. Scroll down to the section **Group comparison**: it has one figure, *Shannon diversity per group*. You add a figure that puts two indices side by side: the number of ASVs and Shannon, one dot per sample.

![On Dashboards, the ⋮ menu of the shared dashboard, Duplicate; the copy is yours: open it and click the pencil to edit](../../../images/tutorials/workshop/diagrams/your-copy_light.png#only-light){ .ws-diagram }
![On Dashboards, the ⋮ menu of the shared dashboard, Duplicate; the copy is yours: open it and click the pencil to edit](../../../images/tutorials/workshop/diagrams/your-copy_dark.png#only-dark){ .ws-diagram }

## :material-chart-scatter-plot: Step 3: add a figure { #add-a-figure }

1. Click **+** in the bottom toolbar, then **Component**, **New component** and **Figure**.
2. Pick the data collection **alpha_diversity_multi_canonical**, then **Next Step**. It has one row per sample: its habitat and four diversity indices, among them `observed_features`, the number of ASVs found in the sample, and `shannon`.
3. Keep **Scatter Plot**. Set **X axis** to `observed_features`, **Y axis** to `shannon` and **Color by** to `habitat`.
4. Open **Styling & Layout** and set **Hover title** to `sample_id`: pointing at a dot will name the sample.
5. Open **Placement** and pick the **Section** `Group comparison`. Then click **Create component**: the figure lands in that section, under *Shannon diversity per group*.

Time left? Open **Scatter Plot Options** and set **Marginal X** to `box`: above the plot, one small box per habitat sums up its ASVs.

Prefer code? Edit your figure and switch to **Code Mode**: Depictio wrote the same figure as one line of Python, `px.scatter(df, x="observed_features", y="shannon", color="habitat", hover_name="sample_id", marginal_x="box")`. See the Bonus at the end.

![The figure builder: Scatter Plot, X observed_features, Y shannon, Color by habitat, Hover title sample_id; the preview shows three dots per habitat and, above, one box per habitat (Marginal X, optional)](../../../images/tutorials/workshop/hands_figure.webp){ .ws-shot }

## :material-flask-outline: Step 4: add an advanced figure { #add-an-advanced-figure }

A **figure** is yours to draw: you pick the type and the columns. An **advanced figure** is a ready-made analysis plot for a type of result, such as a volcano plot: you say which column plays which role, and Depictio draws it, with **controls** of its own. Depictio ranks the kinds by how well they fit your data collection.

1. In the left panel, open the tab **Differential Abundance**. Click **+** in the bottom toolbar, then **Component**, **New component** and **Advanced viz**.
2. Pick the data collection **ancombc_results**, then **Next Step**. It has one row per taxon and contrast: the log fold change `lfc` and the q-value `q_val` of ANCOM-BC.
3. Under **Recommended for this data collection** you see **Differential-abundance bars (tool)**, **Volcano plot**, **Parallel coordinates** and **Scatter (X/Y)**. **Other visualisations** has 45 more kinds. Click **Volcano plot**.
4. Under **Column bindings**, the three required roles are already filled: `feature_id` is `id`, `effect_size` is `lfc` and `significance` is `q_val`. The optional roles are `label`, `category`, `p_value` and `avg_log_intensity`: leave them empty. Click **Create component**.

![The Advanced viz step: the four recommended kinds for ancombc_results, Volcano plot among them](../../../images/tutorials/workshop/ep2_bonus_advviz_kinds.webp){ .ws-shot }

The volcano plot counts the taxa that go up (UP: 54), go down (DN: 43) or do not change (NS: 80), and draws the labels of the strongest ones. On the dashboard, the **Controls** panel on its right sets the thresholds: **p / padj** (0.05) and **|effect|** (1). Move one and the counts follow.

![The volcano plot on the dashboard: 177 rows, UP 54, DN 43, NS 80, the labelled taxa and the Controls panel with the thresholds](../../../images/tutorials/workshop/ep2_bonus_advviz_volcano.webp){ .ws-shot }

## :material-content-save-outline: Step 5: save

Click **Save** in the bottom toolbar. Every save is kept as a version of your dashboard; you go back to one on Day 2.

!!! question "Check your understanding"
    Who owns **nf-core/ampliseq (copy)**, and what happened to the shared **nf-core/ampliseq** when you added your figures? Did you change the data?

    ??? solution "Answer"
        You own the copy, and only you can edit it. The shared dashboard is as it was, and so is the data: a designer changes a dashboard, never the data.

!!! challenge "Challenge: read your figure"
    Point at the dot at the top right: which sample is it, and from which habitat? Which habitat has the most ASVs and the highest Shannon, and which the fewest? Do the two indices agree?

    ??? solution "Solution"
        The top-right dot is **SRR10070150**, a Sediment sample: 1,207 ASVs and a Shannon of 9.42. Sediment is highest on both axes, Groundwater lowest on both (about 260 ASVs, Shannon below 6); Riverwater and Soil sit between. The two indices agree here, but they do not measure the same thing: `observed_features` counts the ASVs, Shannon also weighs how evenly the reads spread over them.

!!! challenge "Challenge: read your volcano"
    In the **Controls** panel, raise **|effect|** from 1 to 2. How do UP, DN and NS change, and what stays the same?

    ??? solution "Solution"
        UP and DN fall and NS rises: a taxon must now change twice as much to count. The total stays 177, one dot per taxon. The thresholds only change how the dots are counted and coloured, never the data. Put **|effect|** back to 1 to find 54, 43 and 80.

!!! keypoints "Key points"
    - Duplicate a shared dashboard to change it: the copy is yours, the original stays as it was.
    - A figure is a data collection plus a few choices (x, y, colour); Code mode gives the same in Python.
    - An advanced figure is a ready-made analysis plot (volcano, heatmap, Manhattan...): you bind columns to roles, and its controls set thresholds on the dashboard.
    - Annotations, versions and **Export** (a dashboard as one HTML file that opens without a server) are on Day 2.

??? note "Bonus · More component types"
    **Goal:** add a table, two kinds of MultiQC plot and a card with several numbers to your copy. Each one starts the same way: click **+**, then **Component**, then **New component**. Click the type you want: the page moves on to **Data Source**. Pick the data collection and click **Next Step**, then design the component and click **Create component**. The new component lands on the tab you are on: scroll to find it.

    The list has ten types: **Figure**, **Card**, **Interactive** (filters), **Table**, **MultiQC**, **Image**, **Map**, **Genome browser**, **Text** (a heading or a note) and **Advanced viz**, which you used in Step 4.

    ### :material-table: 1. A table

    1. Click **Table**, pick the data collection `read_tracking` (the reads kept at each step, one row per sample), then **Next Step**.
    2. Open **Display options**: **Striped rows** and **CSV export** are on. Switch **Compact rows** on.
    3. Open **Columns visibility** and untick `depictio_run_id`.
    4. Click **Create component**.

    ![The Table builder: display options and columns visibility on the left, the read_tracking table on the right](../../../images/tutorials/workshop/ep2_bonus_table.webp){ .ws-shot }

    ### :material-chart-line: 2. Two kinds of ![MultiQC](../../../images/tutorials/workshop/multiqc-icon.svg){ .ws-logo .ws-logo-mono .off-glb } MultiQC component

    Click **MultiQC**, pick the data collection `multiqc_data`, then **Next Step**. The **Module** list has **General Stats Table**, `cutadapt`, `fastqc`, `nf-core-ampliseq-methods-description` and `nf-core-ampliseq-summary`.

    1. **A summary of all samples.** In **Module**, pick **General Stats Table**. There is no plot to choose: the tile shows *General Statistics*, one row per metric (trimmed bases, duplicates, GC, number of reads...) with one dot per sample. Click **Create component**.

        ![The MultiQC builder with the module General Stats Table and its General Statistics preview](../../../images/tutorials/workshop/ep2_bonus_multiqc_general.webp){ .ws-shot }

    2. **One plot of one module.** Add a second **MultiQC** component. In **Module**, pick `fastqc`. Then in **Plot**, pick **Per Sequence GC Content**, and in **Dataset**, pick **Percentages**. One line per sample: the GC share of the reads. Click **Create component**.

        ![The MultiQC builder with fastqc, Per Sequence GC Content and Percentages, and the plot](../../../images/tutorials/workshop/ep2_bonus_multiqc_gc.webp){ .ws-shot }

    The **Plot** list of `fastqc` has eleven plots, for example **Sequence Quality Histograms**, **Adapter Content** and **Status Checks**.

    ### :material-numeric-3-box-outline: 3. A card with several numbers

    A card shows one value. A *breakdown* adds a strip with more numbers under it.

    1. Click **Card**, pick the data collection `read_tracking`, then **Next Step**.
    2. Under **Value**, write the **Card title** `Reads kept, median and range`. In **Select your column**, pick `kept_percent`. In **Select your aggregation method**, pick **Median**.
    3. Open **Breakdown**. In **Multi-metric style**, pick **Vertical list (median / min / max)**.
    4. Open **Display**. For **Style**, click **Accent**. In **Caption**, write `over the 12 samples`. In **Decimals**, write `1`.
    5. Click **Create component**.

    ![The Card builder: the title, the column, Median, the vertical list and the Accent style, and the card on the right with 61.5 and its median, min and max](../../../images/tutorials/workshop/ep2_bonus_card.webp){ .ws-shot }

    The big number shows 61.5 because of **Decimals**; the list keeps its own digits. Other choices you can try:

    - **Aggregation**: Count, Distinct count, Sum, Average, Median, Min, Max, Range, Variance, Std deviation, Percentile, Skewness and Kurtosis.
    - **Multi-metric style**: lists, a box plot, a histogram, a threshold, a gauge, a trend line, top-N bars, a donut and more.
    - **Style**: Default, Headline, Compact, Minimal, Accent and Split.
    - **Link & help**: **Link to a tab** makes the card open that tab when you click it.
    - **Colours & icon**: background, title colour, icon and title size.

??? note "Bonus · More from the figure builder"
    **Goal:** dress up your figure with options of the builder. Edit your figure and stay in **UI Mode**.

    1. **Styling & Layout** › **Axis labels (JSON)**: `{"observed_features": "ASVs per sample", "shannon": "Shannon diversity"}`. The axes get readable names.
    2. **Styling & Layout** › **Color map (JSON)**: one colour per habitat, for example `{"Groundwater": "#1c7ed6", "Riverwater": "#15aabf", "Sediment": "#a0522d", "Soil": "#2f9e44"}`. Write the habitat names exactly as in the legend.
    3. **Scatter Plot Options** › **Size by**: `faith_pd`, the phylogenetic diversity. Bigger dots, more distinct lineages.
    4. **Scatter Plot Options** › **Marginal Y**: `rug`, one tick per sample along the Shannon axis. **Marginal X** also offers `histogram`, `rug` and `violin`.

    ![The figure with axis labels, one colour per habitat, dots sized by faith_pd, boxes above, and the tooltip of SRR10070150: Sediment, 1207 ASVs, Shannon 9.42](../../../images/tutorials/workshop/ep2_bonus_marginals.webp){ .ws-shot }

    Click **Save** to keep it.

??? note "Bonus · The same figure as code (Python, optional)"
    **Goal:** read the figure of Step 3 as one call of Plotly Express.

    1. Build the figure of Step 3 again, up to the optional **Marginal X** setting, but do not click **Create component**. Above the form, click **Code Mode**. Depictio wrote your settings as Python:

        ```python
        fig = px.scatter(df, x="observed_features", y="shannon", color="habitat",
                         hover_name="sample_id", marginal_x="box")
        ```

    2. Read it. `px.scatter` draws the dots, and `df` is your data collection. **X axis** became `x`, **Y axis** `y`, **Color by** `color`, **Hover title** `hover_name` and **Marginal X** `marginal_x`.
    3. Click **Execute Code**: the figure is the one you built with clicks.

        ![Code Mode: the figure of Step 3 written as one px.scatter call, and the same figure on the right](../../../images/tutorials/workshop/ep2_bonus_code_same.webp){ .ws-shot }

    4. Code runs on the server, and only for **editors** of the project. If you are a viewer, you see this message instead, and your UI Mode figure is not affected:

        ![Execute Code as a viewer: Running figure code requires editor rights on this project](../../../images/tutorials/workshop/ep2_bonus_code_error.webp){ .ws-shot }

    **Good to know:** Depictio writes the code the first time you open **Code Mode** on a figure. Set the options first, then switch. A later change in **UI Mode** does not rewrite code you already have.

    !!! challenge "Challenge (optional): two more arguments"
        Make a new figure with `observed_features`, `shannon` and `habitat`. In **Styling & Layout**, write a **Title** and set an **Opacity** of 0.6, then open **Code Mode**. Which two arguments did Depictio add?

        ??? solution "Solution"
            `title` and `opacity`:

            ```python
            fig = px.scatter(df, x="observed_features", y="shannon", color="habitat",
                             title="Diversity by habitat", opacity=0.6)
            ```

            The figure has a heading, and the dots are a little see-through:

            ![Code Mode with title and opacity added to the px.scatter call, and the figure with its title](../../../images/tutorials/workshop/ep2_bonus_code_chal.webp){ .ws-shot }

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Previous</span><span class="ws-t">1. Read a shared dashboard</span>](view.md){ .ws-prev .ws-ep1 }
[<span class="ws-k">Next episode</span><span class="ws-t">3. Create a project from an nf-core run</span>](from-nf-core-run.md){ .ws-go .ws-ep3 }
</div>
