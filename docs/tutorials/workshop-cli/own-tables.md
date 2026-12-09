---
search:
  exclude: true
glightbox: true
title: "A new run"
description: "A fourth weekly run arrives: add its folder and its sample, refresh the viralrecon project with --update-config, and see the new sample in your dashboard."
---

# A new run

<div class="ws-strip" markdown>
[**0** Setup](setup.md){ .ws-ep0 } [**1** No template](project-builder.md){ .ws-ep1 } [**2** nf-core run](nf-core-run.md){ .ws-ep2 } [**3** Together](collaborate-and-export.md){ .ws-ep3 } [**+** Going further](going-further.md){ .ws-ep4 .ws-here }
</div>

!!! note "Going further"
    Optional: not part of the timed workshop. It is one of the lessons of [Going further](going-further.md).

<div class="ws-meta ws-ep2" markdown>
<span class="ws-chip" markdown="span">:material-console: **Creator, from the terminal**</span> <span class="ws-chip" markdown="span">:material-folder-plus-outline: **A fourth run of the same folder**</span>
</div>

!!! overview "Overview"
    **Questions**

    - A new weekly run arrives: how do I add it to the project?
    - Do I have to change the project file?

    **Objectives**

    - Add a run folder and its sample.
    - Refresh the project with `--update-config` and find the new sample on the dashboard.

You continue with the project and the dashboard of episode 1, in `~/depictio-workshop/viralrecon-runs`. Its project file finds the runs by a rule, `runs_regex: ^run_\d{4}-\d{2}-\d{2}$`: a new folder with a matching name is a new run, with no change to the file.

## :material-folder-plus-outline: Add a run

The next week is `run_2026-11-24`. Here it is made from the last run, as a stand-in: you copy `run_2026-11-17`, keep only one of its samples, `SAMPLE_48`, under a new name, `SAMPLE_49`, and leave out its MultiQC report, which is a binary file this lesson does not edit (the run is then in 3 of 4 for MultiQC).

```bash
cd ~/depictio-workshop/viralrecon-runs
cp -r run_2026-11-17 run_2026-11-24
rm -r run_2026-11-24/multiqc
cd run_2026-11-24/variants/ivar
(head -n 1 variants_long_table.csv; grep '^SAMPLE_48,' variants_long_table.csv | sed 's/^SAMPLE_48,/SAMPLE_49,/') > tmp.csv && mv tmp.csv variants_long_table.csv
cd consensus/bcftools/nextclade
sed 's/SAMPLE_48/SAMPLE_49/g' SAMPLE_48.csv > SAMPLE_49.csv
find . -name 'SAMPLE_*.csv' ! -name SAMPLE_49.csv -delete
cd ~/depictio-workshop/viralrecon-runs
echo 'SAMPLE_49,sample_49_R1.fastq.gz,sample_49_R2.fastq.gz,paired-end,run_2026-11-24,2026-11-20,Hinxton,United Kingdom,22.3' >> samplesheet.csv
```

The lines say: copy the run; drop the MultiQC report; in the variants table, keep the header and the 39 rows of `SAMPLE_48`, renamed `SAMPLE_49`; in the Nextclade folder, write the file of `SAMPLE_48` as `SAMPLE_49.csv` (the `{sample}` wildcard reads the file name) and delete the 15 files that came with the copy; add the sample to `samplesheet.csv`, on the site Hinxton.

## :material-database-refresh: Refresh the project

```console
$ cd ~/depictio-workshop
$ depictio ingest --project-config-path viralrecon-runs/project.yaml --update-config
…
✓ Project updated on server
✓ Data collection 'variants' processed successfully.
✓ Ingestion completed successfully! (7/7 steps)
```

`--update-config` reads every run again, the new one included, and keeps your dashboard as it is. Open the project: **4 runs**. Open your dashboard and reload it: the first card reads 49, the second 45, and the table has 45 rows, one more than before (44).

!!! challenge "Challenge: Hinxton again"
    In the dashboard, pick the site **Hinxton**. How many samples does the first card count, how many rows does the nextclade table list, and how many variants does the scatter draw?

    ??? solution "Solution"
        **16** samples (the 15 of Hinxton, and `SAMPLE_49`), **14** rows in the table (13 of the 15 samples, two having failed Nextclade, and `SAMPLE_49`) and **423** variants (384, and the 39 of `SAMPLE_49`). The MultiQC component does not show `SAMPLE_49`: the new run has no report.

!!! further "Going further"
    `depictio watch` runs `ingest` again whenever a folder changes: useful when new runs land on a shared drive. See `depictio watch --help`.

!!! keypoints "Key points"
    - A project file finds runs by a rule: a new folder that matches `runs_regex` is a new run.
    - `depictio ingest --project-config-path … --update-config` reads every run again and keeps the dashboards.
    - A collection that a run lacks (here MultiQC) is not an error: it reads the runs that have it.

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Previous</span><span class="ws-t">A project file by hand</span>](first-project.md){ .ws-prev .ws-ep2 }
[<span class="ws-k">Next lesson</span><span class="ws-t">A dashboard as code</span>](dashboard-as-code.md){ .ws-go .ws-ep3 }
</div>
