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
    **Questions**

    - Where do I run the Depictio command line?
    - How does it know which server I use, and who I am?

    **Objectives**

    - Open the CLI: on the EMBL JupyterHub, in a GitHub Codespace, or on your laptop.
    - Download your `CLI.yaml` and check the connection.

## :material-laptop: Where to run the CLI { #install-the-cli }

Pick the tab that fits you. All three end with the same folder, `~/depictio-workshop`, and the Depictio CLI **1.24.7**, the version of the workshop server; every command of the lesson is written for it.

=== ":material-domain: EMBL: JupyterHub"

    **Recommended, nothing to install.** The **EMBL JupyterHub test instance** has an environment with VS Code in your browser and the Depictio CLI at the version of the workshop server. Its address is in the e-mail before the workshop; sign in with your EMBL account.

    1. Under **Server Options**, select **Visual Studio Coding environment**. In its **Settings** list, choose **Visual Studio Code (4.108.1) + Depictio CLI 1.24.7**, then click **Start**.

        ![JupyterHub Server Options: Visual Studio Coding environment selected, and the Depictio CLI choice in its Settings list](../../images/tutorials/workshop-cli/setup_jhub_profile.webp){ .ws-shot }

    2. VS Code opens in your browser. Open a terminal: press <kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> on Windows and Linux), type `terminal editor`, and choose **Terminal: Create New Terminal in Editor Area**.
    3. Type `depictio` and press Enter: the CLI answers with its logo and its version.

        ![A terminal in VS Code on the JupyterHub: depictio prints its logo and the version 1.24.7](../../images/tutorials/workshop-cli/setup_jhub_terminal.webp){ .ws-shot }

    4. Create the workshop folder and go into it:

        ```bash
        mkdir -p ~/depictio-workshop
        cd ~/depictio-workshop
        ```

        In every new terminal, run `cd ~/depictio-workshop` first.

    Then go on to [Your CLI.yaml](#your-cliyaml). To put the downloaded file in place, drag it from your computer onto the **Explorer** panel of VS Code, on the left: it lands in the folder shown there. Move it from that folder to `~/.depictio/CLI.yaml`.

=== ":material-github: Not at EMBL: Codespace"

    Without an EMBL account, use the workshop **GitHub Codespace**: VS Code in your browser, with the folder `~/depictio-workshop` and the Depictio CLI at the server's version already installed. It needs a free personal GitHub account (an account managed by an employer may not include free usage), and takes a few minutes to start the first time.

    <div class="ws-cta" markdown>
    [:octicons-codespaces-16: Open the workshop Codespace](https://codespaces.new/depictio/depictio?devcontainer_path=.devcontainer/workshop-cli/devcontainer.json&quickstart=1){ .md-button .md-button--primary target=_blank }
    </div>

    1. Every new terminal opens in `~/depictio-workshop`, with the CLI ready: type `depictio --version`.
    2. Go on to [Your CLI.yaml](#your-cliyaml). To put the downloaded file in place, drag it onto the **Explorer** panel (it lands in `/workspaces/depictio`), then:

        ```bash
        mkdir -p ~/.depictio
        mv /workspaces/depictio/CLI.yaml ~/.depictio/CLI.yaml
        ```

    3. The episodes download their files with `curl`, the same command as on the hub.

    Stop the Codespace when you are done (**Codespaces → Stop current codespace**): free accounts get a monthly quota of hours.

=== ":material-laptop: Your laptop (optional)"

    On your own machine you need **Python 3.11 to 3.13** (3.14 is not supported yet) and a terminal on macOS or Linux; on Windows, use [WSL2](https://learn.microsoft.com/windows/wsl/install). Check your Python with `python3 --version`.

    ??? warning "Python 3.10 or older, or `No module named venv`?"
        - **Python too old**: Ubuntu 22.04 (and WSL2 with Ubuntu 22.04) comes with Python 3.10, and the Python that comes with macOS is older still. Use the **uv** tab: uv fetches Python 3.12 for you, without administrator rights.
        - **`ensurepip is not available` or `No module named venv`** on Ubuntu or WSL2: Python's `venv` module is a separate package there. Install it once with `sudo apt install python3-venv`, or use the **uv** tab.

    Everything of the workshop goes in **one folder in your home directory**, `~/depictio-workshop`: the Python environment now, the files of each episode later. Every command of the lesson is written for it.

    === "pip"

        ```bash
        mkdir -p ~/depictio-workshop
        cd ~/depictio-workshop
        python3 -m venv depictio-env
        source ~/depictio-workshop/depictio-env/bin/activate
        pip install "depictio[multiqc,builder]==1.24.7"
        ```

    === "uv"

        [uv](https://docs.astral.sh/uv/getting-started/installation/) is faster, and `--python 3.12` fetches that Python for you even if yours is older. Not installed yet? `curl -LsSf https://astral.sh/uv/install.sh | sh`, then open a new terminal.

        ```bash
        mkdir -p ~/depictio-workshop
        cd ~/depictio-workshop
        uv venv --python 3.12 depictio-env
        source ~/depictio-workshop/depictio-env/bin/activate
        uv pip install "depictio[multiqc,builder]==1.24.7"
        ```

    The `[multiqc]` part adds ![MultiQC](../../images/tutorials/workshop/multiqc-icon.svg){ .ws-logo .ws-logo-mono .off-glb } MultiQC, which reads the MultiQC reports of episodes 1 and 2; the `[builder]` part adds the small web server of the Project Builder, which episode 1 starts on your own machine. The environment takes about 1.2 GB. Outside the workshop, `pip install "depictio==1.24.7"` is enough if you need neither: the CLI alone, a lighter install.

    Check the install:

    ```console
    $ depictio --version
    Depictio CLI version: 1.24.7
    ```

    The version must be the workshop's: **1.24.7**. If yours differs, run the install line again.

    !!! callout "A new terminal"
        In every new terminal, activate the environment and go back to the workshop folder:

        ```bash
        source ~/depictio-workshop/depictio-env/bin/activate
        cd ~/depictio-workshop
        ```

## :material-key-outline: Your CLI.yaml

The CLI reads one file, `~/.depictio/CLI.yaml`. You create it on the server, from your account, and download it once.

1. Open the **workshop server** address the instructor gave you and sign in. If the server asks you to **choose your own password**, set it first: until then it refuses everything else, the CLI included.
2. Click your profile badge at the top right (1): **Account settings** opens.
3. Open **CLI agents** (2), then click **Add configuration** (3).

    ![Account settings: the profile badge (1), the CLI agents section (2) and Add configuration (3)](../../images/tutorials/workshop-cli/setup_cliagents.webp){ .ws-shot }

4. Give the configuration a **Name**, such as *laptop*, then **Create** (4).

    ![New CLI configuration: the name laptop, then Create (4)](../../images/tutorials/workshop-cli/setup_new.webp){ .ws-shot }

5. Click **Download** (5), then **Done** (6). Your browser saves `CLI.yaml` where it saves downloads, usually `~/Downloads`. The window shows the file **only once**: after Done, the server cannot show it again.

    ![Configuration created: Download (5) and Done (6); the secret values are masked here](../../images/tutorials/workshop-cli/setup_created.webp){ .ws-shot }

6. Move the file from `~/Downloads` to `~/.depictio`, the folder the CLI reads:

    ```bash
    mkdir -p ~/.depictio
    mv ~/Downloads/CLI.yaml ~/.depictio/CLI.yaml
    ```

    Your browser saves elsewhere, or renamed the file because a `CLI.yaml` was already there (for example `CLI (1).yaml`)? Use that path and name in the `mv` command; the target stays `~/.depictio/CLI.yaml`.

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

1. **The server**: `api_base_url`, the address the CLI talks to.
2. **You**: your account and its token. The access token signs each command in as you; the configuration stops working on `expire_datetime`.
3. **The storage**: where the CLI writes your tables, with its address, bucket and keys.

The CLI writes your tables itself, straight to the server's storage: that is why the storage access is in the file.

!!! warning "Keep it private"
    `CLI.yaml` signs the CLI in as you and opens the server's storage. Do not paste it in the chat or commit it. Lost it? Create another configuration.

## :material-check-circle-outline: Check the connection

```console
$ depictio config check
• Server: https://… (configuration ~/.depictio/CLI.yaml)
• Checking server accessibility...
✓ Depictio CLI configuration is model-compliant. [[1]]
✓ Server accessible - User: you@example.org [[2]]
… Checking S3 storage configuration...
✓ S3 storage configuration is valid [[3]]
```

The three ✓ lines say:

1. the file is **complete**;
2. the server **knows your account**;
3. the storage **accepts your tables**.

A line starting with ✗ names the part that fails: write it in the Zoom chat.

!!! challenge "Challenge 0.1: until when?"
    Run `depictio config show`. Until when does your configuration work? Are your token and the storage password printed?

    ??? solution "Solution"
        `expire_datetime`, under `token`, reads one year after you created the configuration: after that date, create another one. The tokens and the storage password are masked: `config show` is safe to share on screen, `CLI.yaml` is not.

!!! keypoints "Key points"
    - The CLI runs at the server's version: ready on the EMBL JupyterHub test instance, or in its own Python environment on your laptop, `~/depictio-workshop/depictio-env`.
    - `~/.depictio/CLI.yaml` is created once in **Account settings → CLI agents**: the server, your token, and the storage the CLI writes to.
    - `depictio config check` tests the file, the server and the storage before anything else.

??? note "Bonus · Usage statistics"
    The first command you run prints a short notice: the CLI sends anonymous usage data (which command ran, whether it succeeded, the operating system and the versions), never file paths, arguments, project names or credentials. To turn them off, add `export DEPICTIO_TELEMETRY_ENABLED=false` to your shell, or set `DO_NOT_TRACK=1`.

<div class="ws-next ws-pn" markdown>
[<span class="ws-k">Back to</span><span class="ws-t">Depictio: build and share</span>](index.md){ .ws-prev .ws-ep0 }
[<span class="ws-k">Next episode</span><span class="ws-t">1. A project without a template</span>](project-builder.md){ .ws-go .ws-ep1 }
</div>
