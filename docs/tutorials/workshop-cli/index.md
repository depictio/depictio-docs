---
title: "Depictio: build and share"
icon: material/hammer-wrench
description: "Day 2 of the workshop: set up the command line, build a project without a template with the Project Builder, bring an nf-core run with its template from the terminal, then work on your dashboard together. Going further holds the rest."
glightbox: true
---

# :material-hammer-wrench: Depictio: build and share

<p class="ws-lead">The second <a href="../courses/">hands-on course</a>. In <a href="../workshop/">Depictio in the browser</a> everything happens in the browser. Here you build projects with the Depictio command line, in two ways: without a template, describing a folder in the Project Builder, then with the template of an nf-core pipeline; then you work on the dashboard together. Everything is nf-core/viralrecon, and everything runs on the EMBL JupyterHub. Day 2 is on 16 December.</p>

![The CLI runs where the files are (a laptop, a server or cluster, the end of a Nextflow run, a scheduled job), reads the folder, writes the tables to the server's storage and records the project; the browser shows the dashboard](../../images/tutorials/workshop-cli/diagrams/cli-flow_light.png#only-light){ .ws-diagram }
![The CLI runs where the files are (a laptop, a server or cluster, the end of a Nextflow run, a scheduled job), reads the folder, writes the tables to the server's storage and records the project; the browser shows the dashboard](../../images/tutorials/workshop-cli/diagrams/cli-flow_dark.png#only-dark){ .ws-diagram }

<div class="ws-meta" markdown>
<span class="ws-chip" markdown="span">:material-console: **Some terminal practice**</span> <span class="ws-chip" markdown="span">:material-domain: **EMBL JupyterHub, nothing to install**</span> <span class="ws-chip" markdown="span">:material-account-group-outline: **EMBL only**</span>
</div>

## Episodes

<div class="grid cards ws-episodes" markdown>

-   <span class="ws-num">0</span> **[Setup](setup.md)**

    ---

    <span class="ws-role">Before the session</span>

    How do I install the CLI and connect it to the server?

-   <span class="ws-num">1</span> **[A project without a template](project-builder.md)**

    ---

    <span class="ws-role">3 viralrecon runs · the Project Builder and the command line</span>

    How do I turn a folder of results into a project, when no template exists?

-   <span class="ws-num">2</span> **[An nf-core run with its template](nf-core-run.md)**

    ---

    <span class="ws-role">A full nf-core/viralrecon run · the command line</span>

    How does a pipeline Depictio knows skip the project file?

-   <span class="ws-num">3</span> **[Work on your dashboard, together](collaborate-and-export.md)**

    ---

    <span class="ws-role">Your nf-core/viralrecon dashboard · in the browser</span>

    How do I comment on a figure, go back to a version, share the project, and hand the dashboard over as a file?

-   <span class="ws-num">+</span> **[Going further](going-further.md)**

    ---

    <span class="ws-role">Optional · A project file by hand, a new run, a dashboard as code</span>

    What else can the command line do?

</div>

## Timetable { #timetable }

16 December, 10:00 to 12:00, in the browser and in the terminal. Each episode ends with a hands-on; the times include it.

| Time | Block | Min | Hands-on |
|---|---|---|---|
| 10:00 | Welcome | 5 | |
| 10:05 | The command line: [your CLI.yaml](setup.md) | 10 | |
| 10:15 | [1 · A project without a template](project-builder.md) | 25 | 15 min |
| 10:40 | [2 · An nf-core run with its template](nf-core-run.md) | 20 | 10 min |
| 11:00 | Break | 10 | |
| 11:10 | [3 · Work on your dashboard, together](collaborate-and-export.md) | 25 | 15 min |
| 11:35 | Wrap-up | 10 | |
| 11:45 | Your questions | 15 | |

Nothing to install on the EMBL JupyterHub: open it before the day and check [Setup](setup.md).

## Two datasets

<div class="grid cards ws-data" markdown>

-   ![nf-core](../../images/pipeline-templates/nf-core/ampliseq/nf-core.png){ .ws-logo .off-glb } **viralrecon-runs: 3 runs**

    ---

    Three weekly runs of nf-core/viralrecon, 16 SARS-CoV-2 samples each (48 in all), and their sample sheet, downloaded as one zip of 6.1 MB. They come from the public full test of viralrecon 2.3, split into runs; four samples failed Nextclade in it, and the dashboard shows them. Described by hand in the Project Builder, then ingested from its project file.

    Episode 1 and Going further · [nf-core/viralrecon](https://nf-co.re/viralrecon/2.3)

-   ![nf-core](../../images/pipeline-templates/nf-core/ampliseq/nf-core.png){ .ws-logo .off-glb } **viralrecon.zip: a full run**

    ---

    A small but complete run of nf-core/viralrecon 3.0.0 with 3 samples, downloaded as one zip of 1.2 MB: ingested with its template, then the dashboard you work on.

    Episodes 2 and 3 · [nf-core/viralrecon](https://nf-co.re/viralrecon/3.0.0)

</div>

## Requirements

<div class="grid cards" markdown>

-   :material-laptop: **Technical**

    ---

    - **EMBL**: nothing to install, the CLI (1.24.7) and the Project Builder are ready on the EMBL JupyterHub test instance, in **Visual Studio Code + Depictio CLI 1.24.7** ([Setup](setup.md#install-the-cli)); its address comes by e-mail.
    - Optional, on your own laptop: **macOS or Linux** (on Windows, [WSL2](https://learn.microsoft.com/windows/wsl/install) with Ubuntu), **Python 3.11 to 3.13** (`python3 --version`; 3.14 is not supported yet) and about **1.5 GB** of free disk space. Without an EMBL account, the workshop [GitHub Codespace](setup.md#install-the-cli) works too. [Setup](setup.md#install-the-cli) has the details.
    - A network that reaches the workshop server **and** its storage: [Setup](setup.md) checks both. Try it before the day.
    - The workshop server address and a personal account, given by the instructor.

-   :material-school-outline: **Skills**

    ---

    - Running commands in a terminal: `cd`, `ls`, `unzip`, pasting a command and reading what it prints.
    - Moving a downloaded file and unzipping it.
    - The words of the browser course: project, data collection, link, run, dashboard. The [Reference](../workshop/reference.md) lists them; the course itself helps but is not required.
    - No coding: you run commands, you never write a script.

</div>

<div class="ws-next ws-links" markdown>
[<span class="ws-k">Start here</span><span class="ws-t">0. Setup</span>](setup.md){ .ws-go .ws-ep0 }
</div>
