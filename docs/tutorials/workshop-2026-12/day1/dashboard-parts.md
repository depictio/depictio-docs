---
search:
  exclude: true
title: "Parts of a dashboard"
description: "The parts of a dashboard, the Guide, what is yours as a reader, and Analysis mode in more detail."
glightbox: true
---

# Parts of a dashboard

<div class="ws-meta ws-ep0" markdown>
<span class="ws-chip" markdown="span">:material-book-open-page-variant-outline: **Optional**</span>
</div>

## :material-view-dashboard-outline: Anatomy of a dashboard { #anatomy }

A dashboard is made of components, grouped in sections, on tabs. The numbers mark each part on the **Community & Diversity** tab of the nf-core/ampliseq dashboard.

![The Community & Diversity tab of the nf-core/ampliseq dashboard, with six numbered parts: tabs, filters, the tab's question, sections, components and the bottom bar](../../../images/tutorials/workshop/anatomy.webp){ .ws-shot }

<ol class="ws-ann-legend">
<li><strong>Tabs</strong>: one per question, on the left.</li>
<li><strong>Filters</strong>: pinned sections reach every tab.</li>
<li><strong>The tab's question</strong>: and how to read it.</li>
<li><strong>Sections</strong>: group the components.</li>
<li><strong>Components</strong>: cards, figures, tables, MultiQC.</li>
<li><strong>Bottom bar</strong>: search, comments, Analysis, Edit.</li>
</ol>

## :material-book-open-variant: The Guide in detail { #guide-detail }

Every dashboard comes with a **Guide**: a page that explains how to move around it, filter it and read its components. It answers most of the "where is…?" questions.

The first time you open a dashboard, a box **About this dashboard** asks *First time on this dashboard?*. It shows the dashboard's one-line description and two buttons: **See how this dashboard works** and **Got it**.

![The box About this dashboard: First time on this dashboard?, the dashboard's description, and the buttons See how this dashboard works and Got it](../../../images/tutorials/workshop/ep1_guide_welcome.webp){ .ws-shot }

**See how this dashboard works** opens the Guide. You can open it again at any time, from **Guide** in the left sidebar, under **Filters**.

The Guide is one page, *Guide — How to move around this dashboard, filter it and read its components*. It is not a tour: there are no steps and nothing to dismiss. It is a column of parts, listed at the top: About this Guide, Tabs, Sections, Filters, Components, Analysis, Metadata, Comments, Versions, What's new and Settings. A part only appears when the dashboard has what it covers.

![The Guide: the list of parts at the top, then the first parts, one under the other](../../../images/tutorials/workshop/ep1_guide.webp){ .ws-shot }

Each part has a short explanation, a small working example built from this dashboard's own components and data, and a **Show me** button, such as **Show me the filter**, that rings the control in the example. What you try in the examples stays in the Guide: the dashboard does not change.

![The part Filter the data of the Guide: its explanation, a small example with a filter and a figure, and the button Show me the filter](../../../images/tutorials/workshop/ep1_guide_showme.webp){ .ws-shot }

**Back to Overview**, at the top right of the Guide, returns to the dashboard.

!!! challenge "Try it: the Guide"
    Open the **nf-core/ampliseq** dashboard from **Dashboards**, then open the Guide. Go to the part **Filters**, click **Show me**, then click **Back to Overview**. Which two places open the Guide?

    ??? solution "Solution"
        The box shown the first time you open a dashboard (**See how this dashboard works**), and **Guide** in the left sidebar, under **Filters**. If you clicked **Got it** and the box is gone, the sidebar entry is still there.

## :material-account-eye-outline: You are a reader: what is yours, what is shared { #reader }

Someone shared a finished dashboard with you: you are a **reader**. You cannot change the dashboard or its data. You can filter it, select samples and compare groups: that changes only your own view. Your filters and selections are kept for your account, in any browser you sign in on; your groups stay in this browser. Others see your view only if you send them its link.

![As a reader, the dashboard and its data are read only. Your view is yours: filters and selections kept for your account, groups kept in this browser, shown to others only by a view link](../../../images/tutorials/workshop/diagrams/yours-and-shared_light.png#only-light){ .ws-diagram }
![As a reader, the dashboard and its data are read only. Your view is yours: filters and selections kept for your account, groups kept in this browser, shown to others only by a view link](../../../images/tutorials/workshop/diagrams/yours-and-shared_dark.png#only-dark){ .ws-diagram }

<figure markdown="span" class="ws-media"><video autoplay controls muted loop playsinline poster="../../../../images/tutorials/workshop/filter.webp" src="../../../../images/tutorials/workshop/filter.mp4"></video></figure>

## :material-chart-scatter-plot: Analysis mode in more detail { #analysis-more }

**Analysis**, in the bottom toolbar, keeps selections as named groups and compares them. Groups are kept in your browser: nobody else sees them. Unlike a selection, a group reaches every data collection, even from the PCoA: groups also follow the links backwards. The steps are in [episode 1](view.md#groups).

<figure markdown="span" class="ws-media"><video autoplay controls muted loop playsinline poster="../../../../images/tutorials/workshop/groups.webp" src="../../../../images/tutorials/workshop/groups.mp4"></video></figure>

In the **Analysis** panel, **Color figures by → A column** picks a column, such as `habitat`: it recolours every figure whose data carries that column. **My groups** colours the figures by the groups you saved.

Two other things in the bottom bar are hands-on elsewhere:

- **Metadata** labels samples, and your labels recolour the figures: the Bonus at the end of [episode 1](view.md).
- **Comments** on a figure are part of Day 2: [Collaborate and export](../day2/collaborate-and-export.md).
