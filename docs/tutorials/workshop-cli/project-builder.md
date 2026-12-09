---
glightbox: true
title: "1. A project without a template"
description: "Hands-on 1: build a project from a folder of three nf-core/viralrecon runs with the Project Builder, running where the files are, write its project file, ingest it, and build a dashboard of seven components."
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

    - How do I turn a folder of results into a project when no template exists for it?
    - How does Depictio know that each subfolder is a run, and how do tables find each other?
    - What does a project file hold?

    **Objectives**

    - Start the **Project Builder** on a folder, and describe its data collections and links.
    - Write the project file, ingest it, and open the project.
    - Build a dashboard of seven components, driven by two filters.

You describe a folder **yourself**, with no template: the way you start for a workflow that Depictio does not know yet. The folder holds three weekly runs of nf-core/viralrecon (16 SARS-CoV-2 samples each, 48 in all) and the sample sheet. **The builder runs where your files are: nothing is uploaded until you ingest.** It writes a **project file**, `project.yaml`, next to the data, and `depictio ingest` reads it.

![A project file or a template. Episode 1: your folder, the project.yaml you wrote with the builder, four data collections, a dashboard you build. Episode 2: a run folder, recognised, and a template made of a project, recipes and a dashboard; it gives fifteen data collections and a dashboard of eight tabs.](../../images/tutorials/workshop-cli/diagrams/project-vs-template_light.png#only-light){ .ws-diagram }
![A project file or a template. Episode 1: your folder, the project.yaml you wrote with the builder, four data collections, a dashboard you build. Episode 2: a run folder, recognised, and a template made of a project, recipes and a dashboard; it gives fifteen data collections and a dashboard of eight tabs.](../../images/tutorials/workshop-cli/diagrams/project-vs-template_dark.png#only-dark){ .ws-diagram }

**A project file** points at one folder: its runs, its data collections, its links. It works for that folder only. **A template** is a project plus dashboards, written for any run of one pipeline version. So the builder gives you a project of your own for any data. A template gives you the same project for every run of that pipeline, with nothing to write. This episode uses the builder; [episode 2](nf-core-run.md) uses a template.

!!! note "About this folder: test data, rearranged for the workshop"
    It comes from the public **full test** of nf-core/viralrecon 2.3 (Illumina amplicon, ARTIC v1, Nextclade 1.10.2), an older version than the 3.0.0 of episode 2. It is **not** a real surveillance series:

    - the 48 samples (`SAMPLE_01` to `SAMPLE_48`) are split into **three weekly runs** of 16: `SAMPLE_01` to `SAMPLE_16` in `run_2026-11-03`, `SAMPLE_17` to `SAMPLE_32` in `run_2026-11-10`, `SAMPLE_33` to `SAMPLE_48` in `run_2026-11-17`;
    - the pipeline was **not run again**: each run keeps its iVar variants and its Nextclade results as the test produced them, and its MultiQC data is MultiQC 1.31 run on that run's logs;
    - four samples (`SAMPLE_22`, `SAMPLE_23`, `SAMPLE_26` and `SAMPLE_39`) **failed Nextclade** in the test: they have no Nextclade file and no rows in the variants table;
    - in `samplesheet.csv`, the columns `collection_date`, `site`, `country` and `ct_value` are **invented**.

## :material-folder-download-outline: Hands-on 1 · Step 1: get the folder, start the builder { #start }

In a terminal. The commands are the same on the hub, in a Codespace and on a laptop:

```bash
cd ~/depictio-workshop
curl -L -o viralrecon-runs.zip \
  https://github.com/depictio/depictio-workshop-2026/releases/download/workshop-data/viralrecon-runs.zip
unzip viralrecon-runs.zip
depictio project-builder viralrecon-runs
```

The download is 6.1 MB. `~/depictio-workshop/viralrecon-runs/` holds the runs `run_2026-11-03`, `run_2026-11-10` and `run_2026-11-17`, and `samplesheet.csv`: the 48 samples, with the invented demo columns `collection_date`, `site`, `country` and `ct_value`. The terminal prints where the builder listens and stays busy: leave it running.

```console
  Depictio Project Builder on /home/you/depictio-workshop/viralrecon-runs
  Open https://…/proxy/8129/projects/build  (Ctrl-C to stop)
```

Only the way the page opens depends on where you work:

=== ":material-domain: EMBL JupyterHub"

    The builder opens in a **new browser tab**, through the hub's proxy. If no tab opens (a pop-up blocker, for example), <kbd>Cmd</kbd>/<kbd>Ctrl</kbd>+click the address the terminal printed.

=== ":material-laptop: Your laptop"

    The builder opens in your browser, at `http://127.0.0.1:8129/projects/build`. If it does not, open that address. It needs the `builder` extra of the [Setup](setup.md) install.

=== ":material-github: Codespace"

    Codespaces forwards port 8129 and opens `https://<name>-8129.app.github.dev/projects/build` in a browser tab. If it does not, click the address in the terminal, or open the **Ports** tab, find 8129 and click its globe.

## :material-folder-search-outline: Step 2: the source and the project { #source }

On **Source & project**, **Data root** is the folder you gave on the command line, and **Writes to** is the same folder: the file lands next to the data. Under **Project**, type a **Project name** of your own, such as `yourname-viralrecon-runs` (it must be unique on the server). The project is private unless you change it under **More options**. Click **Workflow →**.

![Step 1 of the Project Builder, Source and project: the data root viralrecon-runs and the project name yourname-viralrecon-runs](../../images/tutorials/workshop-cli/ep1vr_1_source.jpg){ .ws-shot }

## :material-folder-multiple-outline: Step 3: the workflow and the data collections { #collections }

On **Workflow**, the builder has already read the folder: **Structure** says **Sequencing runs**, and the **Runs regex** takes in the three run folders: *3 runs taken in*.

1. Set **Name** to `viralrecon` (it proposes `main`) and **Engine** to **Nextflow** (it proposes Python).
2. Open **More about the workflow**, paste `https://github.com/nf-core/viralrecon` in **Repository URL** and click **Fetch**: the description and the logo fill in. Fetch also takes the name and the latest version of the repository: set **Name** back to `viralrecon`, and empty **Workflow version** (these files come from version 2.3).
3. Click **Data collections →**.

    ![Step Workflow: the name viralrecon, the engine Nextflow, Sequencing runs with 3 runs taken in, and the repository URL](../../images/tutorials/workshop-cli/ep1vr_2_workflow.jpg){ .ws-shot }

4. Under **What every run contains**, click **Add all as collections**. Three collections appear at once:

    ![Step Data collections: the panel What every run contains lists multiqc.parquet, the nextclade files and variants_long_table.csv, with the button Add all as collections](../../images/tutorials/workshop-cli/ep1vr_3_run_contents.jpg){ .ws-shot }

    | Collection | Type | Reads |
    |---|---|---|
    | `multiqc` | :depictio-multiqc:{ .dp-multiqc } MultiQC | the 3 reports, one per run |
    | `nextclade` | :octicons-table-24:{ .dp-table } Table | the 44 Nextclade files, one per sample (16, 13 and 15 per run; the 4 failed samples have none): `;` is detected as the separator, and the sample, which is the file name, becomes a `{sample}` wildcard |
    | `variants_long_table` | :octicons-table-24:{ .dp-table } Table | the 3 `variants_long_table.csv` files (1,326 variants in all: 483, 318 and 525) |

    The wildcard matters for the links. Inside a Nextclade file, `seqName` reads `SAMPLE_02 MN908947.3`: the sample *and* the reference, never equal to the sample name. The file name is the sample, so `{sample}` makes a clean column `sample` that a link can match.

5. Shorten the third name: click the pencil of `variants_long_table`, set **Tag** to `variants` and click **Save changes**.
6. In the file tree, click `samplesheet.csv`: one file with 48 rows, with the type **Metadata**. Click **Add to viralrecon**.
7. Click **Review & create →**.

    ![The four collections of the workflow viralrecon: multiqc, nextclade, variants and samplesheet](../../images/tutorials/workshop-cli/ep1vr_4_collections.jpg){ .ws-shot }

## :material-link-variant: Step 4: links, preview, project file { #review }

On **Review & create**, a **link** says which identifiers match between two collections, so that a filter on one narrows the others (nothing is merged). The builder suggests three links, all from `samplesheet`, column `sample`: click each of them.

| To | How it matches | Target column |
|---|---|---|
| `multiqc` | **Sample mapping: MultiQC sample names** | `sample_name` |
| `variants` | direct | `SAMPLE` |
| `nextclade` | direct | `sample` (the wildcard column) |

Under each link, the builder counts the sample names it finds in the target: 48 of 48 for `multiqc`, 44 of 48 for `variants` (the four failed samples have no variants). For `nextclade` it reads fewer, 20 of 48, because this check samples only some of the 44 files; after the ingestion the link matches all 44.

![Review and create: the four collections and the three links from samplesheet.sample, with the number of sample names found in each target](../../images/tutorials/workshop-cli/ep1vr_5_links.jpg){ .ws-shot }

Click **Preview the ingestion**: a dry run that creates nothing. It reads **4/4 collections ready**. Then click **Write project file**: the panel shows the path, `viralrecon-runs/project.yaml`, and the command to run next. Press <kbd>Ctrl</kbd>+<kbd>C</kbd> in the terminal to stop the builder.

![The preview with 4 of 4 collections ready, then the message Project file written and the ingest command](../../images/tutorials/workshop-cli/ep1vr_6_written.jpg){ .ws-shot }

## :material-database-import-outline: Step 5: ingest the project file { #ingest }

The project is only a file until you ingest it. In the terminal, still in `~/depictio-workshop`:

```console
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

1. **The project** is created on the server, with the name you typed in step 2 (`--project` renames it).
2. **The four collections**: the CLI reads your files where they are and sends Depictio only the tables, which it stores.
3. **The address of the project**, and the 7 steps done. Add `--dry-run` to any `ingest` to check before sending.

Open the **Project** link: the workflow `viralrecon`, **3 runs**, 4 data collections and the 3 links.

![The project page after the ingestion: one workflow, four data collections and three links](../../images/tutorials/workshop-cli/ep1vr_7_project.jpg){ .ws-shot }

## :material-view-dashboard-outline: Step 6: a dashboard of seven components { #dashboard }

1. On the project page, click **Create a dashboard**, give it a title (`Viralrecon runs`) and click **Create Dashboard**. Open it from the list, then click **Edit**.
2. For each component below, click **+**, then **Component**, **New component** and its type. Pick the data collection and click **Next Step**, set the options, then click **Create component**. When the seven are in, click **Save**.

    | Component | Data collection | Options |
    |---|---|---|
    | :depictio-bx-slider-alt:{ .dp-interactive } **Interactive** (filter 1) | `samplesheet` | **Select your column** `site` |
    | :depictio-bx-slider-alt:{ .dp-interactive } **Interactive** (filter 2) | `samplesheet` | **Select your column** `ct_value`; **Select your interactive component** `RangeSlider` |
    | :depictio-formkit-number:{ .dp-card } **Card** (samples in the sheet) | `samplesheet` | **Card title** `Samples`; **Select your column** `sample`; aggregation **Count**; under **Breakdown**, **Multi-metric style** `Top-N bars`, **Breakdown column** `site`, **Top N** 3 |
    | :depictio-formkit-number:{ .dp-card } **Card** (samples with a result) | `nextclade` | **Card title** `Samples with a Nextclade result`; **Select your column** `sample`; aggregation **Count**; under **Breakdown**, **Multi-metric style** `Top-N bars`, **Breakdown column** `qc.overallStatus`, **Top N** 3 |
    | :octicons-table-24:{ .dp-table } **Table** (full width) | `nextclade` | In **Columns visibility**, keep `sample`, `clade`, `qc.overallScore` and `qc.overallStatus` |
    | :material-chart-box:{ .dp-figure } **Figure** | `variants` | **Scatter Plot**; **X axis** `POS`; **Y axis** `AF`; **Color by** `EFFECT`; **Hover title** `SAMPLE` |
    | :depictio-multiqc:{ .dp-multiqc } **MultiQC** | `multiqc` | **Module** `fastp`; **Plot** `Filtered Reads` |

3. Place the two filters and the two cards on the top row, the table on a row of its own across the full width, then the figure and the MultiQC plot side by side. Click **Save**.
4. Without a filter, the first card reads **48** and the second **44**. In the **Filters** panel, pick a site in **Select on site**, or move the **ct_value** range: both cards, the table, the figure and the MultiQC plot follow.

Each card shows several metrics: the count is the large number, and the **Top-N bars** under it split it by `site` (first card) or by `qc.overallStatus` (second card). Read the two counts together: the first minus the second is the number of samples that failed Nextclade, 4 here.

Both filters read a column of `samplesheet`, and each link starts there: that is how they reach `nextclade`, `variants` and `multiqc`, none of which has a `site` or a `ct_value` column. Links go one way: a filter on `variants` would not narrow `samplesheet`.

![The dashboard Viralrecon runs: the site filter, the Samples card at 48, the nextclade table, the variants scatter plot and the fastp Filtered Reads plot](../../images/tutorials/workshop-cli/ep1vr_8_dashboard.jpg){ .ws-shot }

!!! challenge "Challenge: the samples that failed"
    Pick **Grenoble**. The first card reads 18, the second fewer: how many Grenoble samples failed Nextclade, and how many of the others read `bad`? How many variants does the figure draw, and which effect is the most frequent? Then pick **Hinxton**: how many samples failed there?

    ??? solution "Solution"
        **Grenoble**: 18 samples, 17 in the table, so **1** failed: `SAMPLE_26`. It is in `samplesheet`, so the first card counts it, but it has no Nextclade file and no variants. Of the 17 others, **3** read `bad`, 2 `mediocre` and 12 `good`: the second card shows it. The figure draws **544** variants, **365** of them `missense_variant`. **Hinxton**: 15 samples, 13 in the table, so **2** failed: `SAMPLE_23` and `SAMPLE_39`. (The fourth failed sample, `SAMPLE_22`, is in Heidelberg.)

        ![The dashboard filtered on Grenoble: the card reads 18, the table 17 rows, and the two figures follow](../../images/tutorials/workshop-cli/ep1vr_9_grenoble.jpg){ .ws-shot }

!!! keypoints "Key points"
    - `depictio project-builder <folder>` serves the builder where the files are: nothing leaves your machine until `depictio ingest`.
    - **Sequencing runs** makes each subfolder a run; **Add all as collections** turns each file shape into a data collection.
    - A **wildcard** (`{sample}`) turns part of a file name into a column, so that a **link** can match it.
    - **Links** go one way: a filter on `samplesheet` narrows the collections its links point to.
    - The builder writes a **project file**; `depictio ingest --project-config-path` creates the project from it.

??? note "Optional · Compare with a ready-made dashboard"
    Once you have built your own, import ours and compare. [`viralrecon-runs-dashboard.yaml`](viralrecon-runs-dashboard.yaml) describes the same seven components. Download it into `~/depictio-workshop`, then run the commands below. The project ID is the last part of your project's address, `…/projects/<ID>`.

    ```console
    $ cd ~/depictio-workshop
    $ curl -L -O https://depictio.github.io/depictio-docs/latest/tutorials/workshop-cli/viralrecon-runs-dashboard.yaml
    $ depictio dashboard import viralrecon-runs-dashboard.yaml --project <ID>
    ✓ Dashboard imported successfully!
    ```

    `import` checks the file, then creates a dashboard titled *Viralrecon runs, reference* in your project, next to yours. It reads your data collections by name (`samplesheet`, `nextclade`, `variants`, `multiqc`), so it needs the names of step 3. A dashboard with the same title is refused unless you add `--overwrite`.

??? note "Bonus · Read the project file the builder wrote"
    Open `~/depictio-workshop/viralrecon-runs/project.yaml` in the editor. Here it is, shortened (yours may differ in its regular expressions, not in its shape):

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

    1. **The project**: its name and its visibility.
    2. **The runs**: each folder under the location whose name matches `runs_regex` is a run.
    3. **A collection**: its tag, the pattern of its files with the `{sample}` wildcard, and the `;` separator.
    4. **A link** from `samplesheet.sample` to the column `sample` of `nextclade`.

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Previous</span><span class="ws-t">0. Setup</span>](setup.md){ .ws-prev .ws-ep0 }
[<span class="ws-k">Next episode</span><span class="ws-t">2. An nf-core run with its template</span>](nf-core-run.md){ .ws-go .ws-ep2 }
</div>
