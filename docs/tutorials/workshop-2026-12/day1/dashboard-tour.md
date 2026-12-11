---
search:
  exclude: true
title: "Dashboard tour"
description: "The Dashboards, Projects and profile pages of Depictio."
glightbox: true
---

# Dashboard tour

<div class="ws-meta ws-ep0" markdown>
<span class="ws-chip" markdown="span">:material-book-open-page-variant-outline: **Optional**</span>
</div>

Three pages hold everything else: **Dashboards** and **Projects**, in the left sidebar, and your **profile**, behind the avatar at the top right. As a reader you look around them; you create and change nothing there. The rest of the course starts from them.

**Dashboards** and **Projects** each offer a short tour of their controls, the first time you open them. **Take the tour of this page**, the compass icon at the top right, plays it again.

## :material-view-dashboard: Dashboards { #reader-dashboards }

A dashboard is tabs of components that read the data of one project. You see a dashboard when it is public, shared with you or with your group, or yours. After you sign in, Depictio opens **Dashboards**, the list of all of them: *Open, pin and organise the dashboards you can access.* There is one row per dashboard: Title, Category, Project, Owner, Created and Modified.

![The Dashboards page as a table: a search box, Default sections, the toolbar icons, and one row per dashboard with its title, category, project, owner and dates](../../../images/tutorials/workshop/ep1_reader_dashboards.webp){ .ws-shot }

**Change the view.** The last icon of the toolbar, **Change view**, switches between two views of the same list:

- **Table**: *sortable columns + bulk select*. Click a column title to sort by it.
- **Thumbnails**: *cards with screenshot previews*, grouped in sections: **Owned**, **Accessed**, **Public**, **nf-core dashboards**. A section you have nothing in, like **Owned** before episode 2, shows *No owned dashboards*.

![The Thumbnails view: one card per dashboard with its preview, grouped in Owned, Accessed and Public](../../../images/tutorials/workshop/ep1_basics_dash_thumbnails.webp){ .ws-shot }

Hover a card: a larger preview of the dashboard opens beside it, with its tabs and its first page, before you open it.

![Hovering a card of the Thumbnails view: a larger preview of the dashboard, with its tabs and its first page](../../../images/tutorials/workshop/ep1_basics_dash_hover.webp){ .ws-shot }

**Find a dashboard.** The toolbar, from left to right:

| Control | What it does |
|---|---|
| Search box | Finds a dashboard by its title |
| **Default sections** | How the list is grouped |
| :material-star-outline: **Toggle favorites filter** | Shows only the dashboards you pinned |
| :material-filter-variant: **Filters** | Narrows the list by template, project, owner, workflow system and visibility |
| :material-link-variant: **Copy a link to this filtered view** | A link to the list as you see it now, to send to someone |
| :material-table-cog: **Table display** | Comfortable or compact rows, and which columns show: 9 of 14 at first |
| **Change view** | Table or Thumbnails |

![The Filters panel of the Dashboards page: Template, Project, Owner, Workflow system and Visibility](../../../images/tutorials/workshop/ep1_basics_dash_filters.webp){ .ws-shot }

The star at the start of a row, **Pin dashboard**, keeps that dashboard at the top of the list. The **Category** badges you meet as a reader:

| Badge | Meaning |
|---|---|
| **Public** | Anyone can open it |
| **Accessed** | Shared with you or with your group |
| **nf-core dashboards** | Built from an nf-core pipeline template |
| **Owned** | Your own dashboard |

**What you can do with a dashboard.** The menu :material-dots-vertical: at the end of each row, **Dashboard actions**: **Open**, **Edit**, **Duplicate**, **Export JSON** and **Delete**. On a dashboard you do not own, **Edit** and **Delete** are greyed out. **Duplicate** gives you your own copy, which you can edit: that is [episode 2](edit-your-copy.md). **Export JSON** saves the dashboard as a JSON file.

![The Dashboard actions menu of a dashboard you do not own: Open, Duplicate and Export JSON; Edit and Delete greyed out](../../../images/tutorials/workshop/ep1_basics_dash_actions.webp){ .ws-shot }

On the workshop server, everyone's copies appear too, named *… (copy)*. Use the search box to find yours, and pin it with the star.

!!! challenge "Try it: the Dashboards page"
    Switch **Dashboards** to **Thumbnails**, then back to **Table**. Pin the **nf-core/ampliseq** dashboard of the project *ampliseq-demo*, then click **Toggle favorites filter**. Which dashboards are left in the list?

    ??? solution "Solution"
        Only the one you pinned. Click **Toggle favorites filter** again to see them all; the pin stays, so this dashboard is now at the top of the list.

## :material-jira: Projects { #reader-projects }

A dashboard reads its data from a **project**: the data of one study, the tables of a pipeline run or of files you upload, with the links between them, the dashboards that read them, and who can use them. One project can have many dashboards. **Projects**, in the left sidebar: *The data behind your dashboards: workflows, data collections and who can use them.* One row per project: Name, Contents (such as *1 run of nf-core/ampliseq 2.18.0 · from S3*), Visibility (**Public** or **Private**), Pipeline and Owner. The first visit offers a short tour, *New to Projects?*, with **Show me around** and **Not now**.

![The Projects page: one row per project with its name, contents, visibility, pipeline and owner](../../../images/tutorials/workshop/ep1_reader_projects.webp){ .ws-shot }

The toolbar works as on **Dashboards**: search, favorites, **Filters** (by visibility and pipeline), a link to the filtered list, and **Table display**, whose columns include **Your role** and **Members**. At the end of each row: **Open data manager**, **Open permissions**, and the menu **Project actions**: **Edit**, **Export as ZIP** and **Delete**. As a reader, only **Export as ZIP** is open to you.

![The Project actions menu of ampliseq-demo, as a reader: Export as ZIP; Edit and Delete greyed out](../../../images/tutorials/workshop/ep1_basics_project_actions.webp){ .ws-shot }

**Inside a project.** Click a project's name to open its page. Read it now, or come back to it after [episode 3](from-nf-core-run.md), where you build a project like this one yourself. At the top, a summary: the **pipeline** and its version, the **run**, the **data collections** by type (Table 21, MultiQC 1, Phylo tree 1 for *ampliseq-demo*) and the **source** of the data. Below, two parts:

- **Dashboards**: one card per dashboard built on this project. Click one to open it.
- **Data**: the workflows, then four views.

![A project page: the summary with the pipeline, the run, the data collections by type and the source, then its Dashboards and its Data](../../../images/tutorials/workshop/ep1_basics_project_top.webp){ .ws-shot }

| View | What it shows |
|---|---|
| **Data collections** | Each table of the project: its type, name, size and last update |
| **Cross-DC links** | Which data collections are linked, by which column: a map, or a table |
| **Runs** | Each run and what it holds |
| **Activity** | What happened, and when: the last ingestion and the history |

**Cross-DC links** explains what you will see in the hands-on: one filter reaches every tab. In *ampliseq-demo*, `metadata` has 15 connections: a filter on the sample metadata reaches the 15 data collections linked to it, so every figure that reads one of them follows.

![The Cross-DC links map of ampliseq-demo: metadata in the middle, linked to 15 data collections; samplesheet linked to 3](../../../images/tutorials/workshop/ep1_basics_project_links.webp){ .ws-shot }

**Activity** shows how the project was filled: here the template of nf-core/ampliseq 2.18.0, **Healthy**, with 11 of 11 required data collections found in the run, and 12 of 12 optional ones. **Runs** reads *This project has no pipeline run yet* for *ampliseq-demo*: it was built from the template, not from a run folder. Episode 3 adds a run.

![Activity: the last ingestion of ampliseq-demo, Healthy, 11/11 required and 12/12 optional data collections found, then one row per data collection](../../../images/tutorials/workshop/ep1_basics_project_activity.webp){ .ws-shot }

As a reader you can look but not change. **Add data**, **Add join**, **Add link** and the actions of each data collection are greyed out, with the tooltip *Owner permission required*. **Project settings** and **Permissions** are for the project's owners. **Create a dashboard** is there for every reader: that is [episode 2](edit-your-copy.md).

![The Data part of a project as a reader: Add data and the actions of each data collection are greyed out, with the tooltip Owner permission required](../../../images/tutorials/workshop/ep1_reader_project_data.webp){ .ws-shot }

## :material-account-circle: Your profile { #profile }

The avatar at the top right of every page opens **Account settings**: *Your account, password, CLI access and preferences, and the server you are connected to.* Each part has the icon shown here, and opens with a click.

![Account settings: the Account part open, with the profile picture, the email, name, role, groups and dates, then Password, CLI agents and Preferences, closed](../../../images/tutorials/workshop/ep1_basics_profile.webp){ .ws-shot }

| Part | What is in it |
|---|---|
| :material-account-circle-outline: **Account** | Your **picture**, email, name, role and **groups**: the groups you are in decide what is shared with you. Click the picture to add or change it; if you sign in with an identity provider such as Google, its picture is used until you add your own. Without one, it shows your initials |
| :material-lock-outline: **Password** | Change the password you sign in with |
| :material-console-line: **CLI agents** | Tokens for the Depictio command line: [Day 2](../day2/index.md) |
| :material-tune-variant: **Preferences** | **Theme** light or dark; **Look**, *Paper* (panels on a white page, actions in a dock) or *Classic* (a header bar and a tab sidebar); **Font size** of the figures, tables and cards; **Changes since your last visit**, when the marks of what changed clear |
| :material-compass-outline: **Getting started** | **Take the tour** of the page again; **Offer every tour again** |
| :material-server-outline: **Server** | The Depictio version of the server, and links to the documentation and to report an issue |

![Preferences open: Theme Light or Dark, Look (Instance default, Paper, Classic), Font size, and Changes since your last visit; below, Getting started, Server and Sign out](../../../images/tutorials/workshop/ep1_basics_profile_prefs.webp){ .ws-shot }

:material-logout: **Sign out** is at the bottom. The **Theme**, **Look** and **Font size** are kept in this browser, for you only; the other settings are kept on your account.

!!! challenge "Try it: your profile"
    Open your profile. Which groups are you in? Which version of Depictio does the server run? Switch the theme to **Dark**, open the **nf-core/ampliseq** dashboard, then come back and switch to **Light**.

    ??? solution "Solution"
        Your groups are listed under **Account**, **Groups**; the optional [project from files](from-a-file.md#share-it-your-group-then-everyone) shares a project with one of them. The version is under **Server**, **Server version**: 1.24.0 on the workshop server. The theme changes the whole app at once, dashboards included. The moon icon at the top right of every page switches it too.

Next: [Pick samples: four ways in](pick-samples.md).
