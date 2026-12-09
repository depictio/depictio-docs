---
search:
  exclude: true
glightbox: true
title: "A project file by hand"
description: "Read and edit the project.yaml the Project Builder wrote for the viralrecon runs, check it with a dry run, and refresh the project with --update-config."
---

# A project file by hand

<div class="ws-strip" markdown>
[**0** Setup](setup.md){ .ws-ep0 } [**1** No template](project-builder.md){ .ws-ep1 } [**2** nf-core run](nf-core-run.md){ .ws-ep2 } [**3** Together](collaborate-and-export.md){ .ws-ep3 } [**+** Going further](going-further.md){ .ws-ep4 .ws-here }
</div>

!!! note "Going further"
    Optional: not part of the timed workshop. It is one of the lessons of [Going further](going-further.md).

<div class="ws-meta ws-ep1" markdown>
<span class="ws-chip" markdown="span">:material-console: **Creator, from the terminal**</span> <span class="ws-chip" markdown="span">:material-file-code-outline: **The project file of episode 1**</span>
</div>

!!! overview "Overview"
    **Questions**

    - What is in the project file the Project Builder wrote?
    - How do I change a project that exists, and check the change first?

    **Objectives**

    - Read `project.yaml`, line by line.
    - Edit it, dry-run it, and refresh the project with `--update-config`.

In episode 1 the builder wrote `~/depictio-workshop/viralrecon-runs/project.yaml` and you never opened it. It is a plain text file: you can read it, edit it, keep it in git and hand it to a colleague. You did not finish episode 1? Run its steps 1 to 4 again: they write the file.

## :material-file-code-outline: Read the project file

Open `~/depictio-workshop/viralrecon-runs/project.yaml` in the editor. The file holds the project, one workflow with its four data collections, and three links. Here is the first collection and the first link, annotated (yours may differ in its regular expressions, not in its shape):

```yaml
name: yourname-viralrecon-runs            # the project; --project gives it another name [[1]]
is_public: false                          # who can see it on the server [[1]]
workflows:                                # where the tables come from [[2]]
- name: viralrecon                        # its name: dashboards refer to it [[2]]
  engine:
    name: nextflow                        # what produced the files [[2]]
  data_location:
    structure: sequencing-runs            # each folder under the location is one run [[3]]
    locations:
    - /home/you/depictio-workshop/viralrecon-runs   # real path of the folder [[3]]
    runs_regex: ^run_\d{4}-\d{2}-\d{2}$   # which folder names are runs [[3]]
  data_collections:
  - data_collection_tag: variants         # the table's name in Depictio [[4]]
    config:
      type: Table
      metatype: Aggregate                 # the rows of every run add up in one table [[4]]
      scan:
        mode: recursive                   # look in every run folder [[5]]
        scan_parameters:
          regex_config:
            pattern: ^run_[^/]+/variants/ivar/variants_long_table\.csv$   # the file that makes the table [[5]]
      dc_specific_properties:
        format: csv                       # how to read the file [[6]]
links:                                    # a filter on the source narrows the target [[6]]
- source_dc_tag: samplesheet
  source_column: sample
  target_dc_tag: variants
  link_config:
    resolver: direct
    target_field: SAMPLE
```

1. **The project**: its name and visibility.
2. **A workflow**: one source of results; `engine` says what produced them.
3. **Where the files are**: real, absolute locations, and the rule that makes each subfolder a **run**.
4. **A data collection**: the table's name; `Aggregate` adds up the rows of every run.
5. **Which files**: found in every run by a regular expression.
6. **How to read them**, and the **links** between collections.

## :material-pencil-outline: Edit it, dry-run it, refresh

1. Give the project a description. Add a line under `is_public:`:

    ```diff
     name: yourname-viralrecon-runs
     is_public: false
    +description: Three weekly viralrecon runs, with Nextclade and iVar variants
    ```

2. Check the file. A dry run reads it and the folders where they are, and sends nothing:

    ```console
    $ cd ~/depictio-workshop
    $ depictio ingest --project-config-path viralrecon-runs/project.yaml --update-config --dry-run
    ✓ Project configuration is valid (checked locally; a dry run does not contact the server)
    …
    ✓ Dry run complete (7/7 steps): the configuration is valid, and nothing was changed.
    ```

3. Refresh the project:

    ```bash
    depictio ingest --project-config-path viralrecon-runs/project.yaml --update-config
    ```

    `--update-config` is how you change a project that exists: it follows the file, every run is read again, and **your dashboards stay as they are**, edits included. Without it, the CLI refuses: *Project … already exists on this server. Ingest again with --update-config to refresh it in place.*

Open the project in the browser: the description is on its page, and the dashboard of episode 1 is unchanged.

!!! challenge "Challenge: a typo"
    In `project.yaml`, change `variants_long_table\.csv` to `variants_long_tables\.csv` (an added *s*) and run the dry run again. What changes? Put the file back.

    ??? solution "Solution"
        The `variants` collection finds **0** files, and the dry run warns that a data collection would match no file, naming `variants`. It still ends with *Dry run complete*: read the counts and the warnings, not only the last line.

!!! keypoints "Key points"
    - A project file lists the **runs** (the folders and the regular expression that picks them) and the **data collections** (one table each, found by `pattern`), then the **links**.
    - `--dry-run` reads the file and the folders where they are, and counts the files each table finds; read the counts before ingesting.
    - `--update-config` refreshes a project that exists and keeps its dashboards.

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Back to</span><span class="ws-t">Going further</span>](going-further.md){ .ws-prev .ws-ep4 }
[<span class="ws-k">Next lesson</span><span class="ws-t">A new run</span>](own-tables.md){ .ws-go .ws-ep2 }
</div>
