---
glightbox: true
title: "1. A project without a template"
description: "Hands-on 1: build a project from a folder of three nf-core/viralrecon runs with the Project Builder, running where the files are, write its project file, ingest it, and build a dashboard."
---

# 1. A project without a template

<div class="ws-strip" markdown>
[**0** Setup](setup.md){ .ws-ep0 } [**1** No template](project-builder.md){ .ws-ep1 .ws-here } [**2** nf-core run](nf-core-run.md){ .ws-ep2 } [**3** Together](collaborate-and-export.md){ .ws-ep3 } [**+** Going further](going-further.md){ .ws-ep4 }
</div>

<div class="ws-meta ws-ep1" markdown>
<span class="ws-chip" markdown="span">:material-plus-box-outline: **Creator**</span> <span class="ws-chip" markdown="span">:material-console: **Terminal and browser**</span> <span class="ws-chip" markdown="span">:material-folder-multiple-outline: **3 weekly runs of nf-core/viralrecon**</span> <span class="ws-chip" markdown="span">:material-timer-outline: **Hands-on 1 · 15 min**</span>
</div>

!!! overview "Overview"
    **Questions**

    - How do I turn a folder of results into a project, when no template exists?
    - What goes in the project file?
    - How do I check and ingest it?

    **Objectives**

    - Describe a folder of results with the **Project Builder**: runs, data collections and links.
    - Write the project file, ingest it, and open the project.
    - Build a dashboard of your own.

You describe a folder **yourself**, with no template: this is how you start with a workflow Depictio does not know yet. The folder holds three weekly runs of nf-core/viralrecon (16 SARS-CoV-2 samples each, 48 in all) and the sample sheet. **The builder runs where your files are: nothing is uploaded until you ingest.** It writes a **project file**, `project.yaml`, next to the data, and `depictio ingest` reads it.

![A project file or a template. Episode 1: your folder, the project.yaml you wrote with the builder, four data collections, a dashboard you build. Episode 2: a run folder, recognised, and a template made of a project, recipes and a dashboard; it gives fifteen data collections and a dashboard of eight tabs.](../../../images/tutorials/workshop-cli/diagrams/project-vs-template_light.png#only-light){ .ws-diagram }
![A project file or a template. Episode 1: your folder, the project.yaml you wrote with the builder, four data collections, a dashboard you build. Episode 2: a run folder, recognised, and a template made of a project, recipes and a dashboard; it gives fifteen data collections and a dashboard of eight tabs.](../../../images/tutorials/workshop-cli/diagrams/project-vs-template_dark.png#only-dark){ .ws-diagram }

A **project file** describes one folder. A **template** is a project plus dashboards, written for any run of one pipeline version, so there is nothing to write. This episode uses the builder; [episode 2](nf-core-run.md) uses a template.

!!! note "About this folder: test data, rearranged for the workshop"
    It comes from the public **full test** of nf-core/viralrecon 2.3, older than the 3.0.0 of episode 2. It is **not** a real surveillance series:

    - the 48 samples (`SAMPLE_01` to `SAMPLE_48`) are split into **three weekly runs** of 16, in `run_2026-11-03`, `run_2026-11-10` and `run_2026-11-17`;
    - the pipeline was **not run again**: each run keeps the results the test produced;
    - four samples (`SAMPLE_22`, `SAMPLE_23`, `SAMPLE_26` and `SAMPLE_39`) were sequenced too poorly for Nextclade: they have no Nextclade file and no rows in the variants table;
    - in `samplesheet.csv`, the columns `collection_date`, `site`, `country` and `ct_value` are **invented**.

## :material-folder-download-outline: Hands-on 1 · Step 1: get the folder, start the builder { #start }

In a terminal (the same on the hub, in a Codespace and on a laptop):

```bash
cd ~/depictio-workshop
curl -L -o viralrecon-runs.zip \
  https://github.com/depictio/depictio-workshop-2026/releases/download/workshop-data/viralrecon-runs.zip
unzip viralrecon-runs.zip
depictio project-builder viralrecon-runs
```

The download is 6.1 MB. `viralrecon-runs/` holds the three runs and `samplesheet.csv`.

`depictio project-builder` opens the builder in a **new tab**, on port 8129 (`--port` picks another one; `--no-open` opens no tab). The terminal stays busy: **leave it running** and open a second terminal for the next commands. (The builder can also be opened from the server UI; this lesson uses the terminal.)

```console
  Depictio Project Builder on /home/you/depictio-workshop/viralrecon-runs
  Open https://…/proxy/8129/projects/build  (Ctrl-C to stop)
```

The terminal prints the builder's address. How the page opens depends on where you work:

=== ":material-domain: EMBL JupyterHub"

    The builder opens in a new tab, through the hub's proxy. If nothing opens (a pop-up blocker), <kbd>Cmd</kbd>/<kbd>Ctrl</kbd>+click the printed address.

=== ":material-laptop: Your laptop"

    The builder opens at `http://127.0.0.1:8129/projects/build`. If not, open that address. It needs the `builder` extra of the [Setup](setup.md) install.

=== ":material-github: Codespace"

    Codespaces forwards port 8129 and opens a tab. If not, click the address in the terminal, or open the **Ports** tab and click the globe of 8129.

In the builder, you name your project, then go through four steps, detailed below:

1. **Workflow.** Name it `viralrecon`, choose **Nextflow**, add its repository.
2. **Collections.** Click **Add all as collections**, rename `variants_long_table` to `variants`, add `samplesheet.csv`.
3. **Links.** Click the 3 suggested links.
4. **Project file.** Click **Preview the ingestion**, then **Write project file**.

## :material-folder-search-outline: Step 2: the source and the project { #source }

On **Source & project**, the data root is your folder, and the project file will be written next to the data. Type a **Project name** of your own, unique on the server, such as `yourname-viralrecon-runs`. The project is private by default. Click **Workflow →**.

![Source and project: data root viralrecon-runs and a project name](../../../images/tutorials/workshop-cli/ep1vr_1_source.jpg){ .ws-shot }

## :material-folder-multiple-outline: Step 3: the workflow and the data collections { #collections }

On **Workflow**, the builder has already read the folder: the structure is **Sequencing runs**, and your 3 runs are listed.

1. Set **Name** to `viralrecon` and **Engine** to **Nextflow**.
2. Open **More about the workflow**, paste `https://github.com/nf-core/viralrecon` in **Repository URL** and click **Fetch**. Fetch also overwrites the name and the version: set **Name** back to `viralrecon` and empty **Workflow version**.
3. Click **Data collections →**.

    ![Workflow step: name, engine, 3 runs and repository URL](../../../images/tutorials/workshop-cli/ep1vr_2_workflow.jpg){ .ws-shot }

4. Under **What every run contains**, click **Add all as collections**. Three collections appear:

    ![Data collections step: What every run contains, with Add all as collections](../../../images/tutorials/workshop-cli/ep1vr_3_run_contents.jpg){ .ws-shot }

    | Collection | Type | Reads |
    |---|---|---|
    | `multiqc` | :depictio-multiqc:{ .dp-multiqc } MultiQC | the 3 reports, one per run |
    | `nextclade` | :octicons-table-24:{ .dp-table } Table | the 44 Nextclade files, one per sample: the file name becomes a `{sample}` wildcard |
    | `variants_long_table` | :octicons-table-24:{ .dp-table } Table | the 3 `variants_long_table.csv` files (1,326 variants) |

    The wildcard matters for the links: inside a Nextclade file, `seqName` reads `SAMPLE_02 MN908947.3`, which never equals the sample name. The file name does, so `{sample}` gives a clean `sample` column to link on.

5. Click the pencil of `variants_long_table`, set **Tag** to `variants` and click **Save changes**.
6. In the file tree, click `samplesheet.csv` (type **Metadata**) and click **Add to viralrecon**.
7. Click **Review & create →**.

    ![The four collections: multiqc, nextclade, variants and samplesheet](../../../images/tutorials/workshop-cli/ep1vr_4_collections.jpg){ .ws-shot }

## :material-link-variant: Step 4: links, preview, project file { #review }

On **Review & create**, a **link** says which identifiers match between two collections, so that a filter on one narrows the others. The builder suggests 3 links: click each of them. All start from `samplesheet.sample`.

| To | How it matches | Target column |
|---|---|---|
| `multiqc` | **Sample mapping: MultiQC sample names** | `sample_name` |
| `variants` | direct | `SAMPLE` |
| `nextclade` | direct | `sample` (the wildcard column) |

![Review and create: the three links from samplesheet.sample](../../../images/tutorials/workshop-cli/ep1vr_5_links.jpg){ .ws-shot }

Click **Preview the ingestion**, a dry run that should read **4/4 collections ready**. Then click **Write project file**: the panel shows `viralrecon-runs/project.yaml` and the command to run next. You can now stop the builder with <kbd>Ctrl</kbd>+<kbd>C</kbd>, or leave it and use a second terminal.

![Preview with 4 of 4 collections ready, then Project file written](../../../images/tutorials/workshop-cli/ep1vr_6_written.jpg){ .ws-shot }

## :material-database-import-outline: Step 5: ingest the project file { #ingest }

The project is only a file until you ingest it. In a free terminal:

```console
$ cd ~/depictio-workshop
$ depictio ingest --project-config-path viralrecon-runs/project.yaml
…
✓ Project created on server [[1]]
✓ Data collection 'multiqc' processed successfully. [[2]]
✓ Data collection 'nextclade' processed successfully. [[2]]
✓ Data collection 'variants' processed successfully. [[2]]
✓ Data collection 'samplesheet' processed successfully. [[2]]
• Project: https://…/projects/… [[3]]
✓ Ingestion completed successfully! (7/7 steps) [[3]]
```

1. The project is created on the server, with the name you typed in step 2.
2. The four collections are sent: the CLI reads your files where they are and sends the server only what the dashboards show.
3. The address of the project. Add `--dry-run` to any `ingest` to check before sending.

Open the **Project** link: you see the workflow, its 3 runs, 4 data collections and 3 links.

![The project page: one workflow, four data collections, three links](../../../images/tutorials/workshop-cli/ep1vr_7_project.jpg){ .ws-shot }

## :material-view-dashboard-outline: Step 6: a dashboard { #dashboard }

Build a dashboard of your own. The table below suggests components: use some, all, or your own ideas.

1. On the project page, click **Create a dashboard**, give it a title and click **Create Dashboard**. Open it from the list, then click **Edit**.
2. To add a component, click **+**, then **Component**, **New component** and its type. Pick the data collection, click **Next Step**, set the options, then click **Create component**. Click **Save** when you are done.

    **Suggested components:**

    | Component | Data collection | Options |
    |---|---|---|
    | :depictio-bx-slider-alt:{ .dp-interactive } **Interactive** (filter 1) | `samplesheet` | **Select your column** `site` |
    | :depictio-bx-slider-alt:{ .dp-interactive } **Interactive** (filter 2) | `samplesheet` | **Select your column** `ct_value`; **Select your interactive component** `RangeSlider` |
    | :depictio-formkit-number:{ .dp-card } **Card** (samples in the sheet) | `samplesheet` | **Card title** `Samples`; **Select your column** `sample`; aggregation **Count**; under **Breakdown**, **Multi-metric style** `Top-N bars`, **Breakdown column** `site`, **Top N** 3 |
    | :depictio-formkit-number:{ .dp-card } **Card** (samples with a result) | `nextclade` | **Card title** `Samples with a Nextclade result`; **Select your column** `sample`; aggregation **Count**; under **Breakdown**, **Multi-metric style** `Top-N bars`, **Breakdown column** `qc.overallStatus`, **Top N** 3 |
    | :octicons-table-24:{ .dp-table } **Table** (full width) | `nextclade` | In **Columns visibility**, keep `sample`, `clade`, `qc.overallScore` and `qc.overallStatus` |
    | :material-chart-box:{ .dp-figure } **Figure** | `variants` | **Scatter Plot**; **X axis** `POS`; **Y axis** `AF`; **Color by** `EFFECT`; **Hover title** `SAMPLE` |
    | :depictio-multiqc:{ .dp-multiqc } **MultiQC** | `multiqc` | **Module** `fastp`; **Plot** `Filtered Reads` |
    | :material-chart-scatter-plot-hexbin:{ .dp-advanced-viz } **Advanced viz** | `variants` | **Lollipop plot**; **Column bindings** `feature_id` = `GENE`, `position` = `POS`, `category` = `EFFECT`; optional `effect` = `AF` (stem height) |

3. Arrange the components as you like, then click **Save**.
4. Try the filters: pick a site, or move the **ct_value** range. Everything linked follows. With the suggested components, the two cards read **48** and **44** without a filter; the difference is the 4 samples that failed Nextclade.

The filters read a column of `samplesheet`, and the links start there: that is how they reach `nextclade`, `variants` and `multiqc`. Links go one way: a filter on `variants` would not narrow `samplesheet`.

![An example dashboard: site filter, Samples card, nextclade table, variants scatter plot and fastp plot](../../../images/tutorials/workshop-cli/ep1vr_8_dashboard.jpg){ .ws-shot }

!!! challenge "Challenge: the samples that failed"
    With the suggested dashboard, pick **Grenoble**. The first card reads 18, the second fewer: how many Grenoble samples failed Nextclade? Then pick **Hinxton**: how many failed there?

    ??? solution "Solution"
        **Grenoble**: 18 samples, 17 in the table, so **1** failed (`SAMPLE_26`): it is in `samplesheet` but has no Nextclade file and no variants. **Hinxton**: 15 and 13, so **2** failed (`SAMPLE_23` and `SAMPLE_39`). The fourth, `SAMPLE_22`, is in Heidelberg.

        ![The dashboard filtered on Grenoble: the card reads 18, the table 17 rows](../../../images/tutorials/workshop-cli/ep1vr_9_grenoble.jpg){ .ws-shot }

!!! keypoints "Key points"
    - `depictio project-builder <folder>` runs where the files are: nothing leaves your machine until `depictio ingest`.
    - A **wildcard** (`{sample}`) turns part of a file name into a column, so that a **link** can match it.
    - The builder writes a **project file**; `depictio ingest --project-config-path` creates the project from it.

??? note "Optional · Compare with a ready-made dashboard"
    Import ours and compare with yours. [`viralrecon-runs-dashboard.yaml`](viralrecon-runs-dashboard.yaml) describes a dashboard with the suggested components. The project ID is the last part of your project's address, `…/projects/<ID>`; you can also find it in the dashboard's Settings.

    ```console
    $ cd ~/depictio-workshop
    $ curl -L -O https://depictio.github.io/depictio-docs/latest/tutorials/workshop-2026-12/day2/viralrecon-runs-dashboard.yaml
    $ depictio dashboard import viralrecon-runs-dashboard.yaml --project <ID>
    ✓ Dashboard imported successfully!
    ```

    This creates a dashboard titled *Viralrecon runs, reference* next to yours. It needs the collection names of step 3. A dashboard with the same title is refused unless you add `--overwrite`.

??? note "Bonus · Read the project file the builder wrote"
    Open `~/depictio-workshop/viralrecon-runs/project.yaml`. Shortened (your regular expressions may differ):

    ```yaml
    name: yourname-viralrecon-runs [[1]]
    is_public: false [[1]]
    workflows:
    - name: viralrecon
      engine:
        name: nextflow
      data_location:
        structure: sequencing-runs [[2]]
        locations:
        - /home/you/depictio-workshop/viralrecon-runs [[2]]
        runs_regex: ^run_\d{4}-\d{2}-\d{2}$ [[2]]
      data_collections:
      - data_collection_tag: nextclade [[3]]
        config:
          type: Table
          metatype: Aggregate
          scan:
            mode: recursive
            scan_parameters:
              regex_config:
                pattern: ^variants/ivar/consensus/bcftools/nextclade/{sample}\.csv$ [[3]]
                wildcards:
                - name: sample
                  wildcard_regex: '[^/]+?'
          dc_specific_properties:
            format: csv
            polars_kwargs:
              separator: ; [[3]]
    links:
    - source_dc_tag: samplesheet [[4]]
      source_column: sample
      target_dc_tag: nextclade
      target_type: table
      link_config:
        resolver: direct [[4]]
        target_field: sample
    ```

    1. The project: name and visibility.
    2. The runs: each folder matching `runs_regex` is a run.
    3. A collection: its tag, the file pattern with the `{sample}` wildcard, and the `;` separator.
    4. A link from `samplesheet.sample` to the column `sample` of `nextclade`.

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Previous</span><span class="ws-t">0. Setup</span>](setup.md){ .ws-prev .ws-ep0 }
[<span class="ws-k">Next episode</span><span class="ws-t">2. An nf-core run with its template</span>](nf-core-run.md){ .ws-go .ws-ep2 }
</div>
