---
glightbox: true
title: "1. A project without a template"
description: "Hands-on 1: build a project from a folder of three nf-core/viralrecon runs with the Project Builder, running where the files are, write its project file, ingest it, and build a dashboard of five components."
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
    - Build a dashboard of five components, driven by one filter.

You describe a folder **yourself**, with no template: the way you start for a workflow that Depictio does not know yet. The folder holds three weekly runs of nf-core/viralrecon (16 SARS-CoV-2 samples each, 48 in all) and the sample sheet. **The builder runs where your files are: nothing is uploaded until you ingest.** It writes a **project file**, `project.yaml`, next to the data, and `depictio ingest` reads it.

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

<!-- SHOT: pb_vr_1: the builder opened in its browser tab on step 1 (Source & project), with the address printed in the terminal visible beside it -->

## :material-folder-search-outline: Step 2: the source and the project { #source }

On **Source & project**, **Data root** is the folder you gave on the command line, and **Writes to** is the same folder: the file lands next to the data. Under **Project**, type a **Project name** of your own, such as `yourname-viralrecon-runs` (it must be unique on the server), leave **Public project** off, and click **Data collections →**.

## :material-folder-multiple-outline: Step 3: the data collections { #collections }

The builder reads the folder and recognises the three run folders as **Sequencing runs**: *3 runs taken in*.

1. Under **1. Describe the workflow**, give the **Name** `viralrecon` and the **Engine** Nextflow. Open **More about the workflow** and paste `https://github.com/nf-core/viralrecon`: the description and the logo fill in.
2. Under **What every run contains**, click **Add all as collections**. Three collections appear at once:

    | Collection | Type | Reads |
    |---|---|---|
    | `multiqc` | :depictio-multiqc:{ .dp-multiqc } MultiQC | the 3 reports, one per run |
    | `variants` | :octicons-table-24:{ .dp-table } Table | the 3 `variants_long_table.csv` files (1,326 variants in all: 483, 318 and 525) |
    | `nextclade` | :octicons-table-24:{ .dp-table } Table | the 44 Nextclade files, one per sample (16, 13 and 15 per run; the 4 failed samples have none): `;` is detected as the separator, and the sample, which is the file name, becomes a `{sample}` wildcard |

    The wildcard matters for the links. Inside a Nextclade file, `seqName` reads `SAMPLE_02 MN908947.3`: the sample *and* the reference, never equal to the sample name. The file name is the sample, so `{sample}` makes a clean column `sample` that a link can match.

3. In the file tree, click `samplesheet.csv`: one file with 48 rows, with the type **Metadata**. Click **Add to viralrecon**.
4. Click **Review & create →**.

<!-- SHOT: pb_vr_2: Data collections step: workflow viralrecon, Structure Sequencing runs (3 runs taken in), the panel "What every run contains" with Add all as collections -->
<!-- SHOT: pb_vr_3: the three collections created by Add all as collections, then samplesheet.csv previewed with Add to viralrecon -->

## :material-link-variant: Step 4: links, preview, project file { #review }

On **Review & create**, a **link** says which identifiers match between two collections, so that a filter on one narrows the others (nothing is merged). Under **Links**, add three, all from `samplesheet`, column `sample`:

| To | How it matches | Target column |
|---|---|---|
| `multiqc` | **Sample mapping: MultiQC sample names** | `sample_name` |
| `variants` | direct | `SAMPLE` |
| `nextclade` | direct | `sample` (the wildcard column) |

Click **Preview the ingestion**: a dry run that creates nothing. It reads **4/4 collections ready**. Then click **Write project file**: the panel shows the path, `viralrecon-runs/project.yaml`, and the command to run next. Press <kbd>Ctrl</kbd>+<kbd>C</kbd> in the terminal to stop the builder.

<!-- SHOT: pb_vr_4: Review & create with the three links and the result of Preview the ingestion, 4/4 collections ready -->
<!-- SHOT: pb_vr_5: the panel after Write project file: the path and the ingest command -->

## :material-database-import-outline: Step 5: ingest the project file { #ingest }

The project is only a file until you ingest it. In the terminal, still in `~/depictio-workshop`:

```console
$ depictio ingest --project-config-path viralrecon-runs/project.yaml
…
✓ Project created on server [[1]]
✓ Data collection 'samplesheet' processed successfully. [[2]]
✓ Data collection 'multiqc' processed successfully. [[2]]
✓ Data collection 'variants' processed successfully. [[2]]
✓ Data collection 'nextclade' processed successfully. [[2]]
• Project: https://…/projects/… [[3]]
✓ Ingestion completed successfully! (7/7 steps) [[3]]
```

1. **The project** is created on the server, with the name you typed in step 2 (`--project` renames it).
2. **The four collections**: the CLI reads your files where they are and sends Depictio only the tables, which it stores.
3. **The address of the project**, and the 7 steps done. Add `--dry-run` to any `ingest` to check before sending.

Open the **Project** link: the workflow `viralrecon`, **3 runs**, 4 data collections and the 3 links.

<!-- SHOT: pb_vr_6: the project page after the ingestion: 3 runs, 4 data collections, 3 links -->

## :material-view-dashboard-outline: Step 6: a dashboard of five components { #dashboard }

1. On the project page, click **Create a dashboard**, give it a title (`Viralrecon runs`) and click **Create Dashboard**. Open it from the list, then click **Edit**.
2. For each component below, click **+**, then **Component**, **New component** and its type. Pick the data collection and click **Next Step**, set the options, then click **Create component**. When the five are in, click **Save**.

    | Component | Data collection | Options |
    |---|---|---|
    | :depictio-bx-slider-alt:{ .dp-interactive } **Interactive** (a filter) | `samplesheet` | **Select your column** `site` |
    | :depictio-formkit-number:{ .dp-card } **Card** | `samplesheet` | **Card title** `Samples`; **Select your column** `sample`; aggregation **Count** |
    | :octicons-table-24:{ .dp-table } **Table** | `nextclade` | In **Columns visibility**, keep `sample`, `clade`, `qc.overallScore` and `qc.overallStatus` |
    | :material-chart-box:{ .dp-figure } **Figure** | `variants` | **Scatter Plot**; **X axis** `POS`; **Y axis** `AF`; **Color by** `EFFECT`; **Hover title** `SAMPLE` |
    | :depictio-multiqc:{ .dp-multiqc } **MultiQC** | `multiqc` | **Module** `fastp`; **Plot** `Filtered Reads` |

3. Without a filter the card reads **48**. In the **Filters** panel on the left, pick a site in **Select on site**: the card, the table, the figure and the MultiQC component all follow.

The filter reads a column of `samplesheet`, and each link starts there: that is how it reaches `nextclade`, `variants` and `multiqc`, none of which has a `site` column. Links go one way: a filter on `variants` would not narrow `samplesheet`.

<!-- SHOT: pb_vr_7: the finished dashboard: the site filter, the Samples card, the nextclade table, the POS/AF scatter, the MultiQC general stats -->

!!! challenge "Challenge: the samples that failed"
    Pick **Grenoble**. The **Samples** card reads 18, but the `nextclade` table lists fewer rows: how many Grenoble samples failed Nextclade, and of the others, how many read `bad` in `qc.overallStatus`? How many variants does the figure draw, and which effect is the most frequent? Then pick **Hinxton**: how many samples failed there?

    ??? solution "Solution"
        **Grenoble** has 18 samples and the table lists **17**: **1** sample failed, `SAMPLE_26` (in `run_2026-11-10`): it is in `samplesheet`, so the card counts it, but it has no Nextclade file and no variants. Of the 17 others, **3** read `bad` (`SAMPLE_09`, `SAMPLE_13` and `SAMPLE_19`), 2 `mediocre` and 12 `good`. The figure draws **544** variants, **365** of them `missense_variant`, the most frequent effect. **Hinxton** has 15 samples and the table lists **13**: **2** failed, `SAMPLE_23` and `SAMPLE_39`. (The fourth failed sample, `SAMPLE_22`, is in Heidelberg.)

        <!-- SHOT: pb_vr_8: the dashboard filtered on Grenoble: card 18, the table with 17 rows, 544 points in the scatter -->

!!! callout "Why a project file and not a template?"
    A **project file** points at **this folder**, with its real paths: it describes one project. A **template** is a project **plus its dashboards**, written once for a pipeline and reusable on any run of it: `depictio ingest <folder>` picks the right one. Episode 2 does that on a full run, with the template that ships with Depictio.

!!! keypoints "Key points"
    - `depictio project-builder <folder>` serves the builder where the files are: nothing leaves your machine until `depictio ingest`.
    - **Sequencing runs** makes each subfolder a run; **Add all as collections** turns each file shape into a data collection.
    - A **wildcard** (`{sample}`) turns part of a file name into a column, so that a **link** can match it.
    - **Links** go one way: a filter on `samplesheet` narrows the collections its links point to.
    - The builder writes a **project file**; `depictio ingest --project-config-path` creates the project from it.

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
          scan:
            mode: recursive
            scan_parameters:
              regex_config:
                pattern: ^run_[^/]+/variants/ivar/consensus/bcftools/nextclade/{sample}\.csv$ [[3]]
                wildcards:
                - name: sample
                  wildcard_regex: '[^/]+'
          dc_specific_properties:
            polars_kwargs:
              separator: ; [[3]]
    links:
    - source_dc_tag: samplesheet [[4]]
      source_column: sample
      target_dc_tag: nextclade
      link_config:
        resolver: direct [[4]]
        target_field: sample
    ```

    1. **The project**: its name and its visibility.
    2. **The runs**: each folder under the location whose name matches `runs_regex` is a run.
    3. **A collection**: its tag, the pattern of its files with the `{sample}` wildcard, and the `;` separator.
    4. **A link** from `samplesheet.sample` to the column `sample` of `nextclade`.

    **Exercise.** Which lines make the column `sample` of `nextclade`, and which make the link find it?

    ??? solution "Solution"
        The `{sample}` in the `pattern`, with its entry under `wildcards`, makes the column. The link names it in `target_field: sample`, and `resolver: direct` compares the values as they are.

??? note "Bonus · A second figure: the allele frequencies"
    Add a **Figure** on `variants`: **Box Plot**, **X axis** `SAMPLE`, **Y axis** `AF`. Which sample has the lowest median allele frequency?

    ??? solution "Solution"
        `SAMPLE_01`, with a median of about **0.64**, from only 2 variants; `SAMPLE_13` follows with 0.76 (2 variants too). Every other sample is at 0.94 (`SAMPLE_31`) or 1.0: its variants are fixed. Both `SAMPLE_01` and `SAMPLE_13` read `bad` in the `nextclade` table.

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Previous</span><span class="ws-t">0. Setup</span>](setup.md){ .ws-prev .ws-ep0 }
[<span class="ws-k">Next episode</span><span class="ws-t">2. An nf-core run with its template</span>](nf-core-run.md){ .ws-go .ws-ep2 }
</div>
