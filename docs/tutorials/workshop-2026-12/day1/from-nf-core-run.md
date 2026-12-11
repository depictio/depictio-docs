---
title: "3. Create a project from an nf-core run"
description: "Hands-on 3: create a project from an nf-core/ampliseq run on S3 in three steps (name it, point at the run, check and create), then open its dashboard. Two Bonus exercises (your own sample table, one table from a URL) and a Going further list follow."
glightbox: true
---

# 3. Create a project from an nf-core run

<div class="ws-strip" markdown>
[**0** Setup](get-started.md){ .ws-ep0 } [**1** Read](view.md){ .ws-ep1 } [**2** Edit](edit-your-copy.md){ .ws-ep2 } [**3** Create](from-nf-core-run.md){ .ws-ep3 .ws-here } [**4** Showcases](showcases.md){ .ws-ep6 } [**+** From files](from-a-file.md){ .ws-ep4 }
</div>

<div class="ws-meta ws-ep3" markdown>
<span class="ws-chip" markdown="span">:material-plus-box-outline: **Creator**</span> <span class="ws-chip" markdown="span">:material-database-outline: **nf-core/ampliseq run on S3**</span> <span class="ws-chip" markdown="span">:material-timer-outline: **Hands-on 3 · 10 min**</span> <span class="ws-chip" markdown="span">:material-flag-outline: **After episode 0**</span>
</div>

!!! overview "Overview"
    **Questions**

    - How do I turn the results of an nf-core run into a dashboard?
    - Do I have to upload the files?

    **Objectives**

    - Name a project and point it at a run folder on S3.
    - Check what the template finds, create the project and open its dashboard.

The shared dashboard has a project behind it. Now you hold the other side: the results of an nf-core/ampliseq run, in one folder on S3. You are a **creator**: you create the project, and its dashboard comes with it. You do not build the dashboard: the template of the pipeline does.

A **run** is one execution of a pipeline. You rebuild the project you read in episode 1, from its run.

## :material-pencil-outline: Hands-on 3 · Step 1: name the project { #name-the-project }

1. Open **Projects**, then **New project**.
2. Give it **your own name**: names are unique on the server.
3. Click **Add data**. The expand icon **⛶**, at the top right of the dialog, gives it the whole window.

![New project: the name (2) and Add data (3)](../../../images/tutorials/workshop/ep3_name.webp){ .ws-shot }

## :material-folder-search-outline: Step 2: point at the run

In **Your data**, use **Read in place**: the run stays in its bucket and nothing is uploaded. Depictio still keeps its own copy of the tables it needs.

The run is in a public S3 bucket, the first line of the diagram below. The other sources are in [Remote data](../../../usage/projects/remote-data.md#which-way-to-use).

![Where can Depictio read from: an S3 bucket (public, allowed by the admin, or private with its keys in the project settings) and a file on the web (one table) are read in place, with nothing to upload, but their tables are still copied into Depictio (the web file is fetched once at ingestion); files on your computer are uploaded, copied into Depictio. Depictio copies the tables (Delta Lake) and the MultiQC data (Parquet) in its own storage, and the dashboards read from there; changes at the source show only when the project is ingested again. Genome-browser files on S3 or the web are the exception: they are read in place, not copied. From the terminal, Day 2, the CLI reads a folder where it is and sends Depictio the tables, which it stores.](../../../images/tutorials/workshop/diagrams/read-from_light.png#only-light){ .ws-diagram }
![Where can Depictio read from: an S3 bucket (public, allowed by the admin, or private with its keys in the project settings) and a file on the web (one table) are read in place, with nothing to upload, but their tables are still copied into Depictio (the web file is fetched once at ingestion); files on your computer are uploaded, copied into Depictio. Depictio copies the tables (Delta Lake) and the MultiQC data (Parquet) in its own storage, and the dashboards read from there; changes at the source show only when the project is ingested again. Genome-browser files on S3 or the web are the exception: they are read in place, not copied. From the terminal, Day 2, the CLI reads a folder where it is and sends Depictio the tables, which it stores.](../../../images/tutorials/workshop/diagrams/read-from_dark.png#only-dark){ .ws-diagram }

1. Under **Read in place**, open the tab **Folder or bucket** and paste the address of the run, as given, with no `/` at the end:

    ```text
    s3://nf-core-awsmegatests/ampliseq/results-2723d4c298d48321594920d0324697e14d73ee94
    ```

    nf-core runs each release of a pipeline on a test dataset and keeps the results in the public bucket `nf-core-awsmegatests`. This folder is the ampliseq 2.18.0 run.
2. Look at **How should Depictio read this folder?**. Depictio has found the **Pipeline template**, nf-core/ampliseq 2.18.0, in the `pipeline_info/` folder of the run. Leave **Only the … found** selected: Depictio reads what this run contains. What a template is: [Pipeline templates](../../../usage/projects/templates.md).
3. Open **More pipeline settings**. The run only holds a basic sample sheet (5 columns). **Metadata file** replaces it with a richer table, that adds the habitat, the sampling date and place and the CTD measurements. Paste its address, a file of the [Depictio repository](https://github.com/depictio/depictio/blob/main/depictio/projects/nf-core/ampliseq/3.1.0/input/Metadata_full.tsv){target=_blank}:

    ```text
    https://raw.githubusercontent.com/depictio/depictio/main/depictio/projects/nf-core/ampliseq/3.1.0/input/Metadata_full.tsv
    ```

    The template then groups the samples by its `habitat` column. If you leave **Metadata file** empty, set **Group column** to `habitat`: otherwise Depictio groups by `name` and finds 22 collections instead of 23. The other settings are described in [From a run folder](../../../usage/projects/remote-data.md#from-a-run-folder).
4. Click **Next**. It can take a few seconds: wait for the page to change.

![More pipeline settings: Metadata file set to the address of Metadata_full.tsv; Group column left empty](../../../images/tutorials/workshop/ep3_v124_metadatafile.webp){ .ws-shot }

## :material-clipboard-check-outline: Step 3: check, create, open

1. **What Depictio found** lists the checks. Read three: the badge **Exact match** says the template was written for this version, **TASKS** reads 207 tasks, and **COLLECTIONS** reads 23 ready.
2. Click **Next**. The last step says how many data collections will be ingested, in the background.
3. Click **Create Project**. Nothing is created before this click.
4. The ingestion takes about 30 seconds. When it is done, open your project from **Projects**, then its dashboard: it has 7 tabs.

![What Depictio found: the checks for nf-core/ampliseq 2.18.0, with Exact match (screenshot taken with Group column empty: 22 collections found; with habitat you get 23)](../../../images/tutorials/workshop/ep3_v124_checks.webp){ .ws-shot }

!!! question "Check your understanding"
    Which pipeline and version did Depictio find? How many collections? What does the **Tasks** line say?

    ??? solution "Answer"
        | Check | Value |
        |---|---|
        | Pipeline | nf-core/ampliseq, exact match on 2.18.0 |
        | Collections found | 23 |
        | Tasks | 207 tasks completed (4 after a retry), none failed |

## :material-folder-eye-outline: Step 4 (optional): tour your project page

Open **Projects** and click the name of your project. The page has a summary at the top (the pipeline and its version, the run, the data collections by type and the source of the data), then **Dashboards** (one card per dashboard) and **Data**.

1. In **Data**, open the view **Data collections**: one row per table, with its type and size. Find the MultiQC collection and the sample table `metadata`.
2. Further down the page, open the collapsible section **Cross-DC links**: `metadata` sits in the middle, linked to the other collections. This is why one filter reached every tab in episode 1.
3. Open **Activity**: the last ingestion, with the template found and the collections it expected.

Each view is described in [Projects](../../../usage/projects/guide.md).

!!! challenge "Challenge: what was created?"
    Open your project from **Projects**. How many data collections does it hold, and how many links? How many tabs has its dashboard?

    ??? solution "Solution"
        23 data collections, the ones of the template, and 7 tabs. The links are the 19 of the template. They mostly start from the sample metadata (`metadata`), which is why one filter on Habitat reached every tab in episode 1. If you also did the Bonus with your own table, add `sampling_sites` and one link for each link you made.

!!! challenge "Challenge: a filter the template does not offer"
    The dashboard filters on Habitat only. Which columns of the **Metadata** table could you filter on? Add one filter on it, as in episode 2.

    ??? solution "Solution"
        With **Metadata file**, the table has 17 columns: the date, the place (`city`, `lon`, `lat`) and eight CTD measurements (`ctd_temperature_c`, `ctd_ph`...). For example `city` (3 places) or a range on `ctd_temperature_c`. Without it, the table has 5 columns.

!!! callout "Your project is private"
    Only you can open it until you share it, under **Permissions** on the project page, as in the optional [Create a project from files](from-a-file.md#share-it-your-group-then-everyone) (Optional A).

!!! keypoints "Key points"
    - A run is one batch of results; here one execution of a pipeline, whose results folder stays where it is, on S3.
    - Depictio reads `pipeline_info/`, finds the pipeline and its version, and builds data collections, links and a dashboard from the template.
    - Read in place keeps the run in its bucket; upload sends your files. Either way, Depictio stores a copy of the tables and the MultiQC data it reads in its own storage, and the dashboards read that copy.
    - Nothing is created before you confirm.

??? note "Bonus · Your own sample table, linked to the run"
    Add a table of your own to the project: where and when each sample was taken.

    Download [sampling_sites.tsv](sampling_sites.tsv). It has one row per sample of the run, 12 in all, taken from the public records of the study in the European Nucleotide Archive (ENA). Its columns are `ID`, `site`, `collection_date`, `latitude`, `longitude` and `read_count`. The samples come from four sites near Tübingen.

    In step 2, before you click **Next**:

    1. Under **Upload**, drop `sampling_sites.tsv` on **Drop files or folders here**. The file is listed as *Table, TSV* with *Geomap: latitude / longitude*: Depictio recognised the two columns as map coordinates.
    2. In step 3, **What Depictio found** also lists **Files you dropped**: one file, one table, `sampling_sites.tsv` with 6 columns.

    ![Your data: the run location under Read in place, sampling_sites.tsv dropped under Upload, Pipeline template selected, Next at the bottom right](../../../images/tutorials/workshop/ep3_v124_run_drop.webp){ .ws-shot }

    ### :material-link-variant: Link your table

    Depictio reads the files in the background. When it is done, the dialog **Project created** reports what it ingested: the run folder (23 data collections) and the file you dropped (1 of 1 file added). Below them is **Link your tables**, with *5 possible links found*.

    A **link** lets a filter on one data collection narrow another. It goes one way, from a source to a target. Here the source is `sampling_sites` and the targets are the run's data collections. A filter on `sampling_sites` narrows the target. A filter on the target does not narrow `sampling_sites`. The link needs a column that holds the same values on both sides: here `ID` in `sampling_sites`. Depictio checks how many of its values it finds on the other side.

    1. Read the first suggestion: `sampling_sites`, column `ID` to `multiqc_data`. *12 of 12 values found* says that every `ID` has a match, and the preview, opened in the screenshot, shows the matched values side by side.
    2. Click **Link** on that line. The other suggestions go to `alpha_diversity_multi_canonical`, `alpha_rarefaction`, `bray_curtis_canonical` and `embedding_pcoa`: add them if you want.

    ![Project created: Link your tables, five suggestions for sampling_sites, each with a Link button, the first one opened with its preview](../../../images/tutorials/workshop/ep3_v124_created_links.webp){ .ws-shot }

    Depictio suggests at most 5 links per table. It ranks them by the share of values found, then puts MultiQC first, then sorts by name. That is why `metadata` is not in the list. `metadata` is the sample sheet, and it is the data collection that most other links of the template start from, so it is the one to link to. A filter follows links one after the other, up to three: with `sampling_sites` → `metadata`, a filter on `sampling_sites` reaches `metadata`, then every data collection `metadata` links to. Use **Link it yourself**, at the bottom of **Link your tables**: link `sampling_sites` to `metadata` on `ID`. You can also use **Add link** on the project page later.

    Then click **Stay on projects**.

    !!! challenge "Challenge 3.2: what changed with your table?"
        Open your project from **Projects**. How many data collections does it hold, and how many links? How many tabs has its dashboard?

        ??? solution "Solution"
            24 data collections: the 23 of the template, plus `sampling_sites` (23 in all for the run), and 25 if you also added `ena_runs` from its URL. 7 tabs. The links are the 19 of the template, plus one for each link you added. The template's links mostly start from the sample metadata (`metadata`), which is why one filter on Habitat reached every tab in episode 1.

            ![The page of a project with the template's 23 data collections plus sampling_sites and ena_runs: 25 data collections, and its dashboard with 7 tabs](../../../images/tutorials/workshop/ep3_bonus_project.webp){ .ws-shot }

??? note "Bonus · One table from a URL"
    ### :material-web: One table from a URL

    !!! note "Optional"
        This part is not part of the live session. Do it if you have time, or afterwards.

    A table can also come from an address. You add one to the project you just created: the run table of the same study, from ENA. ENA is the public archive where the sequencing runs of the study are deposited. The Depictio server fetches the file: nothing goes through your browser.

    1. Open your project from **Projects**. On the project page, click **Add data**.
    2. Under **Read in place**, open the tab **One file URL**.
    3. Paste this address:

        ```text
        https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA563986&result=read_run&fields=run_accession,sample_title,collection_date,instrument_model,read_count,base_count&format=tsv
        ```

    4. The server previews the file: *The server can read filereport*. The address has no table extension (`.csv`, `.tsv`, `.parquet`, `.feather`), so pick **Format**: **TSV**. Set **Name** to `ena_runs`.
    5. Click **Add 1 table**. A message confirms *ena_runs was added from its URL.*

    ![Add data, One file URL: the ENA address, a Name, a Format to pick, and the preview of the file](../../../images/tutorials/workshop/ep3_v124_url.webp){ .ws-shot }

    `ena_runs` has six columns: `run_accession`, `sample_title`, `collection_date`, `instrument_model`, `read_count` and `base_count`. The address can be an `https://` or an `s3://` file, in CSV, TSV, Parquet or Feather, gzipped or not. The server accepts any public `https://` host by default. It refuses plain `http://` unless its settings allow it.

    !!! challenge "Challenge 3.3 (optional): what would you link `ena_runs` to?"
        Look at the rows of `ena_runs` and of `sampling_sites`. Which column of `ena_runs` would you link to which collection, and why? Does `ena_runs` have as many rows as `sampling_sites`?

        ??? solution "Solution"
            `run_accession` in `ena_runs` holds the same values as `ID` in `sampling_sites` and `metadata`: the ENA run accessions, such as `SRR10070130`. A link needs a column with the same values on both sides, and this is the one. The link goes one way: choose which of the two should be filtered by the other. `ena_runs` has 24 rows, `sampling_sites` 12. The study has 24 runs in ENA, and this run of the pipeline used 12 of them. All 12 `ID` values are among the 24 `run_accession` values. To count the rows yourself, run `curl -s '<the ENA address>' | tail -n +2 | wc -l`: the header line is skipped.

            ![How Depictio checks a link: the values of the column ID of sampling_sites, matched to the other data collection, 12 of 12 found. The column run_accession of ena_runs would be matched the same way](../../../images/tutorials/workshop/ep3_v124_created_links.webp){ .ws-shot }

!!! further "Going further"
    - Create and fill a project, from the browser: [Projects](../../../usage/projects/guide.md).
    - Where data can come from: [Remote data](../../../usage/projects/remote-data.md).
    - The data model: project, data collection, link: [Data model](../../../features/data-model.md).

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Previous</span><span class="ws-t">2. Make your own copy and edit it</span>](edit-your-copy.md){ .ws-prev .ws-ep2 }
[<span class="ws-k">Next episode</span><span class="ws-t">4. Showcases</span>](showcases.md){ .ws-go .ws-ep6 }
</div>
