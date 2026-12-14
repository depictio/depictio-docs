---
title: Advanced visualization keys
icon: material/table-key
description: Every key of the config block of each advanced visualization kind, with its type, default and meaning, generated from the Depictio models.
---

# :material-table-key: Advanced visualization keys

Every key the `config` block of an [advanced visualization](advanced-visualizations.md) accepts,
per `viz_kind`. The tables are generated from the Depictio models of the release this site
documents, so they list every key, not only the ones the examples use. Unknown keys are rejected.

```yaml
- tag: viz-de
  component_type: advanced_viz
  viz_kind: volcano
  config:
    viz_kind: volcano
    feature_id_col: gene_id
    effect_size_col: log2FoldChange
```

A key ending in `_col` binds a role to a column of the data collection. The first sentence of
each description is shown; the visualization's own page explains the rest.

--8<-- "_model-reference/advanced-viz.md"
