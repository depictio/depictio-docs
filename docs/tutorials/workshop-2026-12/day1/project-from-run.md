---
search:
  exclude: true
title: "How a project is built"
description: "How a project is built from a run: template, data sources, the Project Builder, MultiQC reports."
glightbox: true
---

# How a project is built

<div class="ws-meta ws-ep0" markdown>
<span class="ws-chip" markdown="span">:material-book-open-page-variant-outline: **Optional**</span>
</div>

## :material-sitemap-outline: How it works: template, collections, links { #how-it-works }

1. **Depictio reads `pipeline_info/`.** Every nf-core run writes its own records there. They tell Depictio which pipeline ran, in which version, and how its tasks ended.
2. **It picks the template written for that version.** A **template** is a file that describes the project for one pipeline version. Here it is the template of nf-core/ampliseq 2.18.0. The match is exact, and the checks say so.
3. **The template lists what the project holds.**
    - The **data collections**: for each one, which files of the run it reads. Some are **recipes**: Depictio computes them from several files with a script shipped with the template.
    - The **links** between data collections.
    - The **dashboard**.
4. **Depictio reads the files and builds the project.** Nothing is created before you confirm.

There are two ways to bring the data in:

- **Read in place**: the run stays in its bucket and nothing is uploaded from your computer. Depictio still copies the tables it builds from it into its own storage (the dashboards read that copy), not the run's other files. This is what you do for the run.
- **Upload**: the files are copied into Depictio, and each becomes a data collection. You do this in the optional [Create a project from files](from-a-file.md).

You can use both in the same step.

![Read in place: nothing is uploaded, Depictio reads the run folder on S3, applies the template and still copies the tables into its own storage. Upload: the files are copied, one data collection each](../../../images/tutorials/workshop/diagrams/two-ways-in_light.png#only-light){ .ws-diagram }
![Read in place: nothing is uploaded, Depictio reads the run folder on S3, applies the template and still copies the tables into its own storage. Upload: the files are copied, one data collection each](../../../images/tutorials/workshop/diagrams/two-ways-in_dark.png#only-dark){ .ws-diagram }

How Depictio reads remote folders: [Remote data](../../../usage/projects/remote-data.md).

## :material-database-import-outline: Where data can come from { #where-data-can-come-from }

In episode 3 you use three ways: a public S3 bucket, an uploaded file and one file by URL. Depictio reads more. The browser and the command line read the same sources: the command line is another interface, not another source (Day 2). The table groups them by where the data is.

| Where the data is | In the browser | From the command line | On the workshop server |
|---|---|---|---|
| **S3 buckets** | | | |
| A public bucket | **Read in place**, **Folder or bucket**: paste the `s3://` location | `depictio ingest s3://bucket/run42` | Used in episode 3: the server is set to read this public bucket |
| A private bucket, with credentials | **Use my own credentials**: access key and secret for that bucket | `depictio ingest`, with the S3 endpoint and keys of the CLI configuration | Not used |
| Another S3-compatible service | Same, with its **Endpoint** | Same, with `endpoint_url` in the CLI configuration | Not used |
| Google Cloud Storage | In progress | In progress | Not used |
| **HTTP** | | | |
| One file, by URL | **Read in place**, **One file URL** | `--bind tag=https://host/data.csv` | Used in the Bonus of episode 3 |
| Many files, listed in a manifest | **From Manifest** | `--manifest <url or path>` | Not used |
| **Your computer** | | | |
| Files or whole folders | **Upload**: drop them, up to 50 MB each | `depictio ingest <folder>` | Used in the Bonus of episode 3 |
| **Command line and pipelines** | | | |
| A results folder, the end of a Nextflow run, or a folder watched for changes | | `depictio ingest`, the Nextflow trigger, `depictio watch` | Day 2 |

!!! note "A folder on the server's own disk"
    Depictio can read a folder on the machine it runs on only when it runs on that machine: `depictio local`, Docker with the disks mounted, or the Python bundle. The workshop server cannot read a folder on its own disk. Use **Upload**, or a bucket.

Details of each case: [Remote data](../../../usage/projects/remote-data.md#which-way-to-use).

## :material-hammer-wrench: The Project Builder, for a pipeline with no template { #project-builder }

Day 2 does this hands-on: [Tables without a template](../day2/project-builder.md).

Some pipelines have no template. Then you define the data collections yourself, in the **Project Builder**. The instructor shows it on the shared screen.

1. **Choose how to read the folder.** In **Add data**, under **How should Depictio read this folder?**, pick **Custom workflows**, then click **Open the Project Builder**. A custom workflow has no dashboard to start with.

    ![Add data with Custom workflows selected and the button Open the Project Builder](../../../images/tutorials/workshop/ep3_builder_1_choice.webp){ .ws-shot }

2. **Source & project.** Give the data root: an `s3://` location, with a switch for a bucket that needs credentials. Depictio counts the folders at the top. If it recognises the pipeline, it offers **Start from Ampliseq Microbial Community Analysis**, to keep the template's collections, recipes and dashboards and change only what you need. **Keep building from scratch** ignores the template.

    ![Project Builder, step 1: the data root, the recognised nf-core/ampliseq 2.18.0 and the two buttons](../../../images/tutorials/workshop/ep3_builder_2_source.webp){ .ws-shot }

3. **Define a data collection.** The file tree is on the left, the workflows on the right. Click a file, such as `input/Metadata_full.tsv`: its first rows and column types show. Fill in the tag, the workflow and the format, then click **Add to main**. Tick a file's siblings to cover every sample in one scan.

    ![Project Builder, step 2: the file tree, the first rows of Metadata_full.tsv and the form of a new data collection](../../../images/tutorials/workshop/ep3_builder_3_collection.webp){ .ws-shot }

4. **Review and create.** The page lists the data collections per workflow and the links. **Preview the ingestion** is a dry run: nothing is created. **Create project** is available after it. On the right, the project definition as YAML: **Download YAML** saves it, and `depictio ingest <folder or s3://prefix> --template <this file>` reuses it on the next runs. Dashboards are built afterwards, in the editor.

    ![Project Builder, step 3: the data collections of the main workflow, Preview the ingestion, Create project and the YAML definition](../../../images/tutorials/workshop/ep3_builder_4_review.webp){ .ws-shot }

An AI assistant to draft these definitions is planned.

## :material-source-branch: Where your project comes from: template, catalog, Tool Studio { #where-project-comes-from }

The **Differential Abundance** tab of your project comes from two files, which the instructor shows on the shared screen.

| | Where | What it holds |
|---|---|---|
| Template | [`nf-core/ampliseq/2.18.0/template.yaml`](https://github.com/depictio/depictio/blob/main/depictio/projects/nf-core/ampliseq/2.18.0/template.yaml){target=_blank} | The collection `ancombc_results`: which files of the run it reads, and the recipe that reshapes them |
| Tools catalog | [`catalog/qiime2/ancombc.yaml`](https://github.com/depictio/depictio/blob/main/depictio/catalog/qiime2/ancombc.yaml){target=_blank} | The same output, described once for every pipeline that runs ANCOM-BC: the same recipe, and what it renders as |
| Tool Studio | [Tool Studio](../../../developer/tool-studio.md) | Where a tool is added to the catalog, in the browser |

More in [Pipeline templates](../../../pipeline-templates/nf-core/ampliseq.md) and the [Tools catalog](../../../catalog/index.md). To contribute: [a template](../../../developer/contributing-templates.md), [a tool](../../../developer/contributing-a-tool.md).

## :material-chart-box-multiple-outline: Several MultiQC reports in one collection { #several-multiqc }

Your run in episode 3 has **one** MultiQC report. A MultiQC data collection can hold **several**, for example one per sequencing run or per batch:

- Depictio merges them into **one collection**, and checks that they match: the same modules and the same MultiQC version. If one report differs, it says which one.
- **Linked to the sample sheet** on the sample name, the collection follows the filters of the sheet: a filter on a column of the sheet keeps only those samples in every MultiQC plot, across the reports.
- With a template, nothing changes for you: when the data root holds several run folders, each with its MultiQC report, the template builds one collection from all of them.

Where to read more: [MultiQC in Depictio](../../../features/multiqc.md), with [adding reports](../../../features/multiqc.md#add-reports), [the link to sample metadata](../../../features/multiqc.md#link-to-sample-metadata) and [comparing runs](../../../features/multiqc.md#compare-runs).
