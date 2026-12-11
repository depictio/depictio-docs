---
glightbox: true
title: "0. Setup"
description: "Install the Depictio CLI, connect it to the workshop server with your CLI.yaml, and check the connection."
---

# 0. Setup

<div class="ws-strip" markdown>
[**0** Setup](setup.md){ .ws-ep0 } [**1** No template](project-builder.md){ .ws-ep1 } [**2** nf-core run](nf-core-run.md){ .ws-ep2 } [**3** Together](collaborate-and-export.md){ .ws-ep3 } [**+** Going further](going-further.md){ .ws-ep4 }
</div>

<div class="ws-meta ws-ep0" markdown>
<span class="ws-chip" markdown="span">:material-account-group-outline: **Everyone**</span> <span class="ws-chip" markdown="span">:material-timer-sand-empty: **Before the session**</span>
</div>

!!! overview "Overview"
    - Open a terminal with the Depictio CLI: JupyterHub, Codespace or laptop.
    - Get your `CLI.yaml` and check the connection.

## :material-laptop: Where to run the CLI { #install-the-cli }

Pick the tab that suits you. You end up with the Depictio CLI and the folder `~/depictio-workshop`, where every command of the lesson is run.

=== ":material-domain: EMBL: JupyterHub"

    **Recommended for EMBL users: nothing to install.** The EMBL JupyterHub test instance gives you VS Code in your browser, with the CLI already installed.

    1. **Sign in.** Open the link from the e-mail you received and sign in with your EMBL account.
    2. **Pick and start.** Choose **Visual Studio Coding environment**. In its **Settings**, choose **+ Depictio CLI**, then click **Start**.

        ![JupyterHub Server Options with the Depictio CLI choice](../../../images/tutorials/workshop-cli/setup_jhub_profile.webp){ .ws-shot }

    3. **Open a terminal.** Press <kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> on Windows and Linux), type `terminal editor`, then choose **Create New Terminal in Editor Area**. This terminal is **remote**: it runs on the hub, not on your computer. Type `depictio`: the CLI prints its logo and version.

        ![A VS Code terminal on the JupyterHub: depictio prints its logo and version](../../../images/tutorials/workshop-cli/setup_jhub_terminal.webp){ .ws-shot }

    4. **Your folder.** Create the workshop folder and go into it:

        ```bash
        mkdir -p ~/depictio-workshop
        cd ~/depictio-workshop
        ```

        In every new terminal, run `cd ~/depictio-workshop` first.

    Then go on to [Your CLI.yaml](#your-cliyaml).

=== ":material-github: Not at EMBL: Codespace"

    Without an EMBL account, use the workshop **GitHub Codespace**: VS Code in your browser, with `~/depictio-workshop` and the CLI already set up. Its terminal is **remote**, as on the hub. You need a free personal GitHub account (an employer-managed one may not include free usage). The first start takes a few minutes.

    <div class="ws-cta" markdown>
    [:octicons-codespaces-16: Open the workshop Codespace](https://codespaces.new/depictio/depictio?devcontainer_path=.devcontainer/workshop-cli/devcontainer.json&quickstart=1){ .md-button .md-button--primary target=_blank }
    </div>

    1. Every new terminal opens in `~/depictio-workshop`. Type `depictio --version` to check the CLI.
    2. Go on to [Your CLI.yaml](#your-cliyaml).

    When you are done, stop the Codespace (**Codespaces → Stop current codespace**): free accounts have a monthly quota of hours.

=== ":material-laptop: Your laptop (optional)"

    You need **Python 3.11 to 3.13** (check with `python3 --version`) and a terminal on macOS or Linux; on Windows, use [WSL2](https://learn.microsoft.com/windows/wsl/install). Everything goes in one folder, `~/depictio-workshop`: the Python environment now, the files of each episode later.

    ??? warning "Python 3.10 or older, or `No module named venv`?"
        - **Python too old** (Ubuntu 22.04, WSL2, macOS): use the **uv** tab. uv fetches Python 3.12 without administrator rights.
        - **`No module named venv`** on Ubuntu or WSL2: run `sudo apt install python3-venv`, or use the **uv** tab.

    === "pip"

        ```bash
        mkdir -p ~/depictio-workshop
        cd ~/depictio-workshop
        python3 -m venv depictio-env
        source ~/depictio-workshop/depictio-env/bin/activate
        pip install "depictio[multiqc,builder]==1.24.10"
        ```

    === "uv"

        [uv](https://docs.astral.sh/uv/getting-started/installation/) fetches Python 3.12 for you. Not installed? Run `curl -LsSf https://astral.sh/uv/install.sh | sh`, then open a new terminal.

        ```bash
        mkdir -p ~/depictio-workshop
        cd ~/depictio-workshop
        uv venv --python 3.12 depictio-env
        source ~/depictio-workshop/depictio-env/bin/activate
        uv pip install "depictio[multiqc,builder]==1.24.10"
        ```

    `[multiqc]` adds ![MultiQC](../../../images/tutorials/workshop/multiqc-icon.svg){ .ws-logo .ws-logo-mono .off-glb } MultiQC, which reads the reports of episodes 1 and 2. `[builder]` adds the Project Builder server of episode 1. The environment takes about 1.2 GB.

    Check the install:

    ```console
    $ depictio --version
    Depictio CLI version: 1.24.10
    ```

    The version must be **1.24.10**. If it differs, run the install line again.

    !!! callout "A new terminal"
        In every new terminal, run:

        ```bash
        source ~/depictio-workshop/depictio-env/bin/activate
        cd ~/depictio-workshop
        ```

## :material-key-outline: Your CLI.yaml

The CLI reads one file, `~/.depictio/CLI.yaml`. You create it once on the server, from your account.

!!! callout "Where is your terminal?"
    - **JupyterHub or Codespace**: the terminal runs in the cloud, so a file downloaded in your browser is **not visible** from it. Drag the file onto the VS Code **Explorer**, or copy and paste its content.
    - **Laptop install**: the terminal and the browser are on the same computer, so the file is already in `~/Downloads`.

1. Open the **workshop server** (link in the Zoom chat) and sign in. The first time, choose your own password: until then, the server refuses everything else, the CLI included.
2. Click your profile badge at the top right (1): **Account settings** opens.
3. Open **CLI agents** (2), then click **Add configuration** (3).

    ![Account settings: profile badge (1), CLI agents (2), Add configuration (3)](../../../images/tutorials/workshop-cli/setup_cliagents.webp){ .ws-shot }

4. Give the configuration a **Name**, such as *hub*, then **Create** (4).

    ![New CLI configuration: a name, then Create (4)](../../../images/tutorials/workshop-cli/setup_new.webp){ .ws-shot }

5. The window shows the configuration **only once**. Before you click **Done** (6), save it:

    - **Download** (5) saves `CLI.yaml` on your computer, usually in `~/Downloads`.
    - **Copy** puts its content in your clipboard.

    ![Configuration created: Download (5) and Done (6)](../../../images/tutorials/workshop-cli/setup_created.webp){ .ws-shot }

6. Put the file where the CLI runs, as `~/.depictio/CLI.yaml`:

    === ":material-domain: JupyterHub or Codespace"

        Your terminal is remote, so the downloaded file is not in its `~/Downloads`. Create the folder first:

        ```bash
        mkdir -p ~/.depictio
        ```

        Then follow what you did in step 5:

        - **Copy.** Run `code ~/.depictio/CLI.yaml`: an empty file opens. Paste the content and save with <kbd>Cmd</kbd>/<kbd>Ctrl</kbd>+<kbd>S</kbd>.
        - **Download.** Drag `CLI.yaml` onto the VS Code **Explorer** panel, on the left. Then, in the terminal, from that folder:

            ```bash
            mv CLI.yaml ~/.depictio/CLI.yaml
            ```

        If the browser named the file `CLI (1).yaml`, use that name in the `mv` command.

    === ":material-laptop: Your laptop"

        The file is in your downloads folder:

        ```bash
        mkdir -p ~/.depictio
        mv ~/Downloads/CLI.yaml ~/.depictio/CLI.yaml
        ```

        If your browser saved it elsewhere or as `CLI (1).yaml`, use that path and name in the `mv` command.

The file has three parts:

```yaml
api_base_url: https://…          # the server the CLI talks to [[1]]
user:                            # who you are [[2]]
  email: you@example.org [[2]]
  token: [[2]]
    access_token: •••            #    signs each command in as you [[2]]
    refresh_token: •••           #    not used by the CLI today [[2]]
    expire_datetime: …           #    the configuration stops working on this date [[2]]
s3_storage:                      # where the CLI writes your tables [[3]]
  external_host: … [[3]]
  bucket: … [[3]]
  root_user: … [[3]]
  root_password: ••• [[3]]
```

1. **Which server.** `api_base_url` is the workshop server.
2. **Who you are.** Your account and its tokens; the configuration stops working on `expire_datetime`.
3. **Where your tables go.** The CLI writes your tables straight to the server's storage, hence its address, bucket and keys.

!!! warning "Keep it private"
    `CLI.yaml` works like a password. Never paste it in the chat or commit it to git. Lost it? Create another configuration.

## :material-check-circle-outline: Check the connection

```console
$ depictio --version
Depictio CLI version: 1.24.10
$ depictio config check
• Server: https://… (configuration ~/.depictio/CLI.yaml)
• Checking server accessibility...
✓ Depictio CLI configuration is model-compliant. [[1]]
✓ Server accessible - User: you@example.org [[2]]
… Checking S3 storage configuration...
✓ S3 storage configuration is valid [[3]]
```

The version must be **1.24.10**. The three ✓ lines mean that:

1. the file is complete;
2. the server knows your account;
3. the storage accepts your tables.

If a line starts with ✗, or the CLI answers *Change your password first*, set your password in the browser and run the check again. Still failing? Paste the last lines of the output in the Zoom chat, never the `CLI.yaml`. Otherwise you are ready: keep the terminal open.

!!! challenge "Challenge 0.1: until when?"
    Run `depictio config show`. Until when does your configuration work? Are your token and the storage password printed?

    ??? solution "Solution"
        `expire_datetime` is one year after you created the configuration. The tokens and the storage password are masked, so `config show` is safe to share on screen; `CLI.yaml` is not.

!!! keypoints "Key points"
    - The CLI must be at the server's version, 1.24.10.
    - `~/.depictio/CLI.yaml` is created once in **Account settings → CLI agents**.
    - `depictio config check` tests the file, the server and the storage.

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Back to</span><span class="ws-t">Depictio: build and share</span>](index.md){ .ws-prev .ws-ep0 }
[<span class="ws-k">Next episode</span><span class="ws-t">1. A project without a template</span>](project-builder.md){ .ws-go .ws-ep1 }
</div>
