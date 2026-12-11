---
title: "3. Create a project from an nf-core run"
description: "Hands-on 3: create a project from an nf-core/ampliseq run on S3 in three steps (name it, point at the run, check and create), then open its dashboard. A Going further list follows."
glightbox: true
---

# 3. Create a project from an nf-core run

<div class="ws-strip" markdown>
[**0** Setup](get-started.md){ .ws-ep0 } [**1** Read](view.md){ .ws-ep1 } [**2** Edit](edit-your-copy.md){ .ws-ep2 } [**3** Create](from-nf-core-run.md){ .ws-ep3 .ws-here } [**4** Showcases](showcases.md){ .ws-ep6 } [**+** From files](from-a-file.md){ .ws-ep4 }
</div>

<div class="ws-meta ws-ep3" markdown>
<span class="ws-chip" markdown="span">:material-plus-box-outline: **Creator**</span> <span class="ws-chip" markdown="span">:material-database-outline: **nf-core/ampliseq run on S3**</span> <span class="ws-chip" markdown="span">:material-timer-outline: **Hands-on 3 · 10 min**</span> <span class="ws-chip" markdown="span">:material-flag-outline: **After episode 0**</span>
</div>

!!! callout "You are a creator"
    - You load the data, share the project and add new runs.
    - You have the results folder of an nf-core/ampliseq run.
    - You create the project, and its dashboard comes with it: the pipeline template builds it.

!!! overview "Overview"
    **Questions**

    - How do I turn the results of an nf-core run into a dashboard?
    - Do I have to upload the files?

    **Objectives**

    - Name a project and point it at a run folder on S3.
    - Check what the template finds, create the project and open its dashboard.

The shared dashboard has a project behind it. Now you build that project yourself, from the run it came from. A **run** is one execution of a pipeline.

## :material-pencil-outline: Hands-on 3 · Step 1: name the project { #name-the-project }

1. Open **Projects**, then **New project**.
2. Give it **your own name**: names are unique on the server.
3. Click **Add data**. The expand icon **⛶**, at the top right of the dialog, gives it the whole window.

![New project: the name (2) and Add data (3)](../../../images/tutorials/workshop/ep3_name.webp){ .ws-shot }

## :material-folder-search-outline: Step 2: point at the run

In **Your data**, use **Read in place**: the run stays in its public S3 bucket and nothing is uploaded. Depictio still keeps its own copy of the tables it needs.

![Where can Depictio read from: an S3 bucket (public, allowed by the admin, or private with its keys in the project settings) and a file on the web (one table) are read in place, with nothing to upload, but their tables are still copied into Depictio (the web file is fetched once at ingestion); files on your computer are uploaded, copied into Depictio. Depictio copies the tables (Delta Lake) and the MultiQC data (Parquet) in its own storage, and the dashboards read from there; changes at the source show only when the project is ingested again. Genome-browser files on S3 or the web are the exception: they are read in place, not copied. From the terminal, Day 2, the CLI reads a folder where it is and sends Depictio the tables, which it stores.](../../../images/tutorials/workshop/diagrams/read-from_light.png#only-light){ .ws-diagram }
![Where can Depictio read from: an S3 bucket (public, allowed by the admin, or private with its keys in the project settings) and a file on the web (one table) are read in place, with nothing to upload, but their tables are still copied into Depictio (the web file is fetched once at ingestion); files on your computer are uploaded, copied into Depictio. Depictio copies the tables (Delta Lake) and the MultiQC data (Parquet) in its own storage, and the dashboards read from there; changes at the source show only when the project is ingested again. Genome-browser files on S3 or the web are the exception: they are read in place, not copied. From the terminal, Day 2, the CLI reads a folder where it is and sends Depictio the tables, which it stores.](../../../images/tutorials/workshop/diagrams/read-from_dark.png#only-dark){ .ws-diagram }

Fill in the dialog in this order:

1. In the tab **Folder or bucket**, paste the **S3 address** of the run, with no `/` at the end:

    ```text
    s3://nf-core-awsmegatests/ampliseq/results-2723d4c298d48321594920d0324697e14d73ee94
    ```

    Depictio finds the **Pipeline template** nf-core/ampliseq 2.18.0 in `pipeline_info/`: leave **Only the … found** selected.

2. Open **More pipeline settings**. Two fields to fill:

    - **Metadata file**: paste this web address. The file adds the habitat, the date, the place and the CTD measurements of each sample.

        ```text
        https://raw.githubusercontent.com/depictio/depictio/main/depictio/projects/nf-core/ampliseq/3.1.0/input/Metadata_full.tsv
        ```

    - **Group column**: write `habitat`.

Click **Next**. It can take a few seconds: wait for the page to change.

![More pipeline settings: Metadata file set to the address of Metadata_full.tsv](../../../images/tutorials/workshop/ep3_v124_metadatafile.webp){ .ws-shot }

More settings: [Pipeline templates](../../../usage/projects/templates.md) and [From a run folder](../../../usage/projects/remote-data.md#from-a-run-folder). The other sources of data are in [Remote data](../../../usage/projects/remote-data.md#which-way-to-use).

## :material-clipboard-check-outline: Step 3: check, create, open

1. The page **What Depictio found** checks the run before anything is created. Find three lines:
    - **Exact match**: Depictio knows this version of the pipeline (nf-core/ampliseq 2.18.0).
    - **COLLECTIONS**: **23 ready**, the tables that will become data collections.
    - **TASKS**: **207**, the steps the pipeline ran, all completed.
2. Click **Next**. The last step says how many data collections will be ingested, in the background.
3. Click **Create Project**. Nothing is created before this click.
4. The ingestion takes about 30 seconds. When it is done, open your project from **Projects**, then its dashboard: it has 7 tabs.

![What Depictio found: the checks for nf-core/ampliseq 2.18.0, with Exact match](../../../images/tutorials/workshop/ep3_v124_checks.webp){ .ws-shot }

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
        23 data collections (the template's), 7 tabs and 19 links, mostly from `metadata`: this is why one filter on Habitat reached every tab in episode 1.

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

!!! further "Going further"
    - Create and fill a project, from the browser: [Projects](../../../usage/projects/guide.md).
    - Where data can come from: [Remote data](../../../usage/projects/remote-data.md).
    - The data model: project, data collection, link: [Data model](../../../features/data-model.md).

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Previous</span><span class="ws-t">2. Make your own copy and edit it</span>](edit-your-copy.md){ .ws-prev .ws-ep2 }
[<span class="ws-k">Next episode</span><span class="ws-t">4. Showcases</span>](showcases.md){ .ws-go .ws-ep6 }
</div>
