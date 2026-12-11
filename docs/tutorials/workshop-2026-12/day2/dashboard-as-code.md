---
search:
  exclude: true
glightbox: true
title: "A dashboard as code"
description: "Export a Depictio dashboard to YAML, change it, check it with validate, and import it back."
---

# A dashboard as code

<div class="ws-strip" markdown>
[**0** Setup](setup.md){ .ws-ep0 } [**1** No template](project-builder.md){ .ws-ep1 } [**2** nf-core run](nf-core-run.md){ .ws-ep2 } [**3** Together](collaborate-and-export.md){ .ws-ep3 } [**+** Going further](going-further.md){ .ws-ep4 .ws-here }
</div>

!!! note "Going further"
    Optional: not part of the timed workshop. It is one of the lessons of [Going further](going-further.md).

<div class="ws-meta ws-ep3" markdown>
<span class="ws-chip" markdown="span">:material-file-code-outline: **Editor, in a text editor**</span> <span class="ws-chip" markdown="span">:material-view-dashboard-outline: **Your viralrecon dashboard**</span>
</div>

!!! overview "Overview"
    **Questions**

    - Can I write a dashboard as a file, and keep it with my code?
    - How do I know a file is correct before it reaches the server?

    **Objectives**

    - Export a dashboard to YAML and read how a figure is described.
    - Add a figure, validate the file, import it.

A dashboard is also a YAML file: one entry per component, with its type, its data collection and its settings. The file can be reviewed, kept in git and handed to a colleague.

## :material-file-export-outline: Export

Work in `~/depictio-workshop/viralrecon-runs`: the exported file lands where you run the command.

1. Open the dashboard of episode 1, *Viralrecon runs*. Its **ID** is the last part of the address: `…/dashboard/<ID>`.
2. Export it:

    ```console
    $ depictio dashboard export <ID> -o dashboard.yaml
    ✓ Dashboard exported to: dashboard.yaml
    ```

    Name the output `dashboard.yaml`, not the name of your project file: the export overwrites the output file without asking.

3. Open `dashboard.yaml`. A figure reads:

    ```yaml
    -   component_type: figure [[1]]
        workflow_tag: viralrecon [[1]]
        data_collection_tag: variants [[1]]
        visu_type: scatter [[2]]
        # --- optional ---
        figure_params: [[3]]
            x: POS [[3]]
            y: AF [[3]]
            color: EFFECT [[3]]
            hover_name: SAMPLE [[3]]
        mode: ui
        selection_enabled: false
        # --- generated on export ---
        tag: figure-scatter_POS_AF-… [[4]]
        index: … [[4]]
        layout: [[5]]
            x: 0 [[5]]
            y: 2 [[5]]
            w: 8 [[5]]
            h: 5 [[5]]
        title: Variants: position and allele frequency
    ```

    The values of `tag`, `index` and `layout` are yours: they depend on how you placed the components.

What each part says:

| Part | What it says |
|---|---|
| `component_type`, `workflow_tag`, `data_collection_tag` | What the component is, and the table it reads: the names of your project file |
| `visu_type` | The kind of figure: `scatter`, `line`, `bar`, `box`, `violin`, `histogram`, `ecdf`, `strip`, `area`, `funnel`, `density_heatmap`, `density_contour` or `heatmap` |
| `figure_params` | The figure's settings: the arguments of the [Plotly Express](https://plotly.com/python-api-reference/plotly.express.html) function of the same name, such as `x`, `y`, `color` |
| `tag`, `index` | Written by the server on export: leave them out of what you add |
| `layout` | Where the component sits on the dashboard grid (below) |

**The grid** is 8 columns wide and has as many rows as it needs, each about 100 pixels high. `x` (0 to 7) is the column of the left edge, `y` the row of the top edge, `w` the width in columns, `h` the height in rows. A component with `{x: 0, y: 2, w: 8, h: 5}` takes the full width from row 2 to row 6; the next free row is **7**. Read it in your file: the largest `y + h`.

**Which settings to use?** The quickest way: build the figure in the browser, export the dashboard, and copy its block. The keys of `figure_params` are passed to Plotly Express as they are; a key the figure does not know is ignored, without an error.

## :material-pencil-outline: Change it

1. Change `title:` at the top, for instance to *Viralrecon runs, allele frequencies*.
2. Add a figure at the end of `components:`:

    ```yaml
    -   component_type: figure
        workflow_tag: viralrecon
        data_collection_tag: variants
        visu_type: box
        title: Allele frequency per sample
        figure_params:
            x: SAMPLE
            y: AF
            color: EFFECT
        layout: {x: 0, y: 7, w: 8, h: 5}
    ```

    Put the `y:` of the layout on the next free row of your own file.

3. Check the file:

    ```console
    $ depictio dashboard validate dashboard.yaml --server ~/.depictio/CLI.yaml
    ✓ Schema + domain OK
    ✓ Server schema OK
    ✓ Validation passed
    ```

    `validate` reads the file twice, and each ✓ line is one reading:

    - **Schema + domain**, in the CLI, before anything is sent: every component has the keys it needs, and each value is one the server accepts (a `visu_type` from the list above, an `aggregation` that exists).
    - **Server schema**, against your data on the server: each `column_name` of a card or a filter exists in its data collection, and its `aggregation` suits the column's type. `--server ~/.depictio/CLI.yaml` makes a problem here an error; without it, the same problem is only a warning.

    Nothing is sent: `validate` only reads.

## :material-file-import-outline: Import

`import` sends the file to the server. It first runs the same two checks as `validate`, and refuses a file that fails them. The server matches dashboards **by title**: a title new to your project makes a new dashboard; the title of an existing one is refused, unless you add `--overwrite` to update it in place.

Your file has a new title, so this import makes a new dashboard:

```console
$ depictio dashboard import dashboard.yaml
✓ Dashboard imported successfully!
  Dashboard ID: …
  Title: Viralrecon runs, allele frequencies
  Project ID: …

View at: https://…/dashboard/…
```

Open the address the CLI prints: the new box plot is at the bottom.

<!-- SHOT: dac_vr_1: the imported dashboard with its new title and the new box plot of AF per sample -->

*Viralrecon runs, allele frequencies* now sits in your project next to *Viralrecon runs*, the dashboard you exported, which has not changed.

!!! challenge "Challenge 3.1: import twice"
    Change the colour of your new figure to `GENE`, then run `depictio dashboard import dashboard.yaml` again. What happens? How do you update the dashboard?

    ??? solution "Solution"
        The import is refused: *Dashboard 'Viralrecon runs, allele frequencies' already exists in this project. Use --overwrite to update it.* With `depictio dashboard import dashboard.yaml --overwrite` it reads *Dashboard updated successfully!*, and the dashboard keeps its address.

!!! challenge "Challenge 3.2: a typo"
    In the card of `dashboard.yaml`, change `column_name: sample` to `column_name: samples`. Run `depictio dashboard validate dashboard.yaml`. Is the mistake caught? Then run it with `--server ~/.depictio/CLI.yaml`.

    ??? solution "Solution"
        Without `--server`, validate only warns: *Column 'samples' not found in 'viralrecon/samplesheet'*, lists the available columns, and still ends with *Validation passed*. Naming the server makes the check count: *Validation failed (1 error(s))*. `import` refuses the file either way.

!!! warning "What validate does not check: the columns of a figure"
    The server-schema check reads the `column_name` of cards and filters, not the columns inside `figure_params`. A typo there, such as `x: PO`, passes `validate` and `import`, and the figure shows up **empty**. Before importing, compare the columns of your figures with the list `validate` prints when a card's column is wrong (challenge 3.2), or with the columns of the data collection in the browser.

!!! keypoints "Key points"
    - `dashboard export` writes a dashboard as YAML; `import` sends one back.
    - The server matches dashboards by title: a new title makes a new dashboard, `--overwrite` updates one.
    - `validate --server ~/.depictio/CLI.yaml` checks columns against your data before you import.

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Previous</span><span class="ws-t">A new run</span>](own-tables.md){ .ws-prev .ws-ep2 }
[<span class="ws-k">Back to</span><span class="ws-t">Going further</span>](going-further.md){ .ws-go .ws-ep4 }
</div>
