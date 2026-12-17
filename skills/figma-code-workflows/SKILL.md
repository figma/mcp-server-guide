---
name: figma-code-workflows
description: Import existing local projects, HTML files, or GitHub/GitLab/Azure DevOps repos into Figma as editable Design layers, runnable Code Layers, or standalone Code/Make files; pull repository updates into linked Figma code; fix imported previews. Requires a specified Figma output, by type or intent, or a destination Figma file link/key. Running, clicking through, or interacting with the imported app in Figma specifies runnable code; Figma Code/Make names alone do not specify an output. Excludes Gallery publishing/sharing, new code components, local builds, and vague “make a code project” requests.
disable-model-invocation: false
---

# Import a project into Figma

Only use this workflow for an explicitly requested Figma output (standalone Code/Make, runnable Code Layer, or editable Design layers), or a Figma file key/link given as its destination. Generic “make a code project” or “create a code component” requests, and Figma Code/Make names alone, do not specify that output. If output intent is unclear, ask whether the user wants local code or a Figma output, then wait before starting this workflow.

Preserve the user's project. Use each tool's current description and schema for prerequisites and parameters.

If the request includes publishing to Gallery, load `share-to-figma-gallery` instead.

Keep the user updated at the main stages: preparing and validating the project, uploading the archive, and completing the import in Figma. Report pending imports, recovery work and blockers as they occur; do not describe an unconfirmed stage as complete.

## 1. Choose the output and destination

Identify the user's intended output, then load the appropriate skill according to the table below. If the output is unclear, ask the user before proceeding.

| Input | User's requested output | Next action |
| --- | --- | --- |
| Running app or static HTML | Unspecified — just put/import it in Figma | Ask **"Editable design layers or a code layer?" and end your turn.** Wait for the answer. |
| Running app | Editable Design layers | Load `figma-generate-design`, then call `generate_figma_design` in a Design file. |
| Static HTML | Editable Design layers | Call `html_to_figma` in a Design file. |
| Running app | Runnable Code Layer or standalone Code/Make | Continue with this skill and call `send_code_to_figma`. |
| Static HTML | Runnable Code Layer or standalone Code/Make | Continue with this skill and call `send_code_to_figma`. |

An HTML project with working buttons is still ambiguous when the user has not chosen the output. A Design link only chooses the destination, not the output.

Once the user has chosen runnable code output, do not call `whoami` when you already have a destination file link, key, or `.figma/entity_refs.json` mapping — continue with the workflow below; if `send_code_to_figma` rejects a Design file because Code Layers are not enabled on its plan, follow its recovery instructions. Only call `whoami` when creating a new file (to get a `planKey` and check `code_layers_enabled`); if the chosen plan reports `code_layers_enabled: false`, use standalone Code/Make instead of creating a Design file.

Honor an explicit code-layer or standalone request before applying the screen-count heuristic. For runnable code with a Design link, use a Code Layer. For a standalone Code link, use standalone. With no destination or explicit code-layer/standalone choice, estimate screens: fewer than 10 or unknown → Code Layer; 10 or more → standalone. Never ask Code Layer versus standalone or ask the user to count screens. Explicit destinations and links take precedence after the output choice.

Before creating a runnable destination, reuse the selected original source's `.figma/entity_refs.json` mapping when available, unless the user supplied another explicit destination. Match the correct project/loose-file source and retain its fileKey, componentGuid and canvas nodeId; ask if several destinations remain. Do not require local metadata for an existing Figma target or a GitHub-only workflow.

Use the supplied file URL. If a new file is needed and `send_code_to_figma` offers `createFile` in its current schema, pass top-level `createFile` with the chosen plan's `key` from `whoami` (ask which plan when there are several), a short `fileName`, and `editorType` (`"design"` for a code layer or `"figmake"` for standalone) instead of `fileKey`, `create_new_file` and the figma-create-new-file skill. Otherwise, use `create_new_file` with the selected destination type and the user's chosen plan.

Create a Design file for a requested code layer when no destination is provided.

Keep the confirmed output choice fixed; do not ask the user to choose again after creating the file.

For editable Design layers, follow the selected tool's instructions: `generate_figma_design` captures the running app's rendered page; `html_to_figma` converts a self-contained static HTML document. Inspect the resulting layers and share the Design link. Continue below only for runnable code output.

## Choose the source: repository, git or upload

`send_code_to_figma` can take code three ways, depending on which inputs its schema offers: `repository` (or legacy `github` when `repository` is not offered — Figma reads the repository and keeps the code linked for later pulls), `git` (you push a local project to a short-lived Figma remote), and `upload` (an archive of a local folder). For a local project, first run `git remote get-url origin` and `git status -sb` to tell which of two flows the user is in, and keep to that flow:

- **Working from a Git repository**: the user gives a supported repository HTTPS URL (GitHub, GitLab including nested groups, or Azure DevOps when `repository` is offered; GitHub when only `github` is offered), asks to sync, pull, update or switch a Make or code layer from that repository or a branch, or points at a local checkout whose `origin` is on a supported provider with nothing uncommitted or unpushed. When `repository` is offered, prefer `repository: { url, ref? }` with the HTTPS repository URL instead of legacy `github` or `git`. When only `github` is offered, use `github` (`owner` and `name` from the URL or `origin`), not `git`. Only `repository`/`github` keeps the code linked for later pulls. Call `send_code_to_figma` with `repository` (or `github`) first for plain static HTML or a checkout whose `.figma/make` already has Figma's setup scripts. Before the first import from a local checkout, follow **First repository import from a local checkout** below. If the checkout has uncommitted or unpushed changes, ask whether to import from the remote repository, which keeps the code linked, or send the local copy, which keeps those changes, and send it with `git` when offered. If Figma cannot read the repository, see below.
- **Prototyping without a linked Git repository**: the project has no supported remote (for example, a prototype in a local folder). When `git` is offered, send it with `git`, even if the folder is not a git repository yet: run `git init`, then commit it. Make `git: { action: "open" }` your first `send_code_to_figma` call; it returns the preparation instructions for your first push. Also use `git` to update a Make or code layer you sent with git before. Do not upload instead, and do not ask the user to choose between git and upload. Do not mention GitHub, repositories or git details; tell the user you are sending their project to Figma. Only when the user wants to work on the code with others, share or back it up, or move it to GitHub, suggest connecting the Make to GitHub (https://help.figma.com/hc/en-us/articles/44220165255063). Do not create a GitHub repository or push to GitHub yourself.

Use `upload` only when `git` is not offered. When `git`, `repository`, or `github` is offered, a `send_code_to_figma` call with only `fileKey` or `createFile` returns upload instructions, so begin the git flow with `git: { action: "open" }` and the repository flow with `repository` (or `github` when only `github` is offered), after any setup steps under **Repository / GitHub** below. Without a `repository` or `github` input, remote repository import is unavailable: work from a local copy of the repository (clone it, or ask the user for one). Never put a repository URL in `upload`.

### Repository / GitHub

When `repository` is offered, pass the HTTPS URL in `repository.url` (for example `https://github.com/owner/repo`, `https://gitlab.com/group/subgroup/repo`, or `https://dev.azure.com/org/project/_git/repo`); when only `github` is offered, take `owner` and `name` from the GitHub URL. Without a URL, read the local checkout's `git remote get-url origin` (converting SSH remotes to HTTPS when using `repository.url`), or ask.

**First repository import from a local checkout.** When you import a branch of a local checkout with `repository` (or `github`) for the first time, check the checkout's `.figma/make`. If the scripts are missing and the project is not plain static HTML:

1. Call `send_code_to_figma` with only `fileKey` (or only `createFile` when creating a new file and `createFile` is offered), and no `repository`, `github`, `git` or `upload`, to get `nextStep.preparationInstructions`. This call only returns instructions and does not create a file; use them for the files in step 3.
2. Ask the user once whether you may add these setup files to their repository, explaining that they let Figma run the app.
3. If they agree, create the files those instructions describe, commit only those files and push them to the branch you will import on `origin`: the branch the user named, or else the checkout's current branch.
4. Import that branch with `repository` (or `github` when only `github` is offered), reusing `createFile` when creating a new file. If the user declined or the push failed, Figma's agent adds the setup scripts after the import.

- When using `repository`, set `ref` only when the user names a branch (tags and commit SHAs are not supported on `repository.ref`: if the user gives a commit SHA or tag, do not retry blindly with it — explain that only branch names are supported and ask which branch to import). When only `github` is offered, set `ref` when the user names a branch, tag, or commit. When importing a local checkout, also set `ref` to its current branch if that is not the repository's default branch (`git ls-remote --symref origin HEAD`), so the import matches the pushed local code. Otherwise leave `ref` out.
- A standalone Code/Make takes neither `createLayer` nor `nodeId`.
- A Design file needs `createLayer: true` for a new code layer, or `nodeId` for an existing one inside `repository` (or `github` when only `github` is offered), not a top-level `nodeId`. Take it from the link's `node-id`, replacing `-` with `:` (`38-6` becomes `"38:6"`). When creating a new file with top-level `createFile`, omit `fileKey`, `createLayer`, and `nodeId`.
- Calling again on a linked layer pulls `ref` (default: its current branch); a different `ref` switches the layer to that branch.
- Follow recovery instructions exactly, including waiting before a retry, and share the returned link.
- If repository import fails because Figma cannot read the repository (provider not connected, or the repository not found or not accessible) and a local checkout exists, do not stop at the connect or access recovery. When `git` is offered, ask in the same message whether to connect the provider or grant access, which keeps the code linked, or send the local checkout with `git` now.

### git

1. Call `send_code_to_figma` with `git: { action: "open" }`. A standalone Code/Make takes neither `createLayer` nor `nodeId`; a Design file needs `git.createLayer: true` for a new code layer or `git.nodeId` for an existing one. When there is no destination file and `createFile` is offered, pass top-level `createFile` without `fileKey` (and omit `git.createLayer` / `git.nodeId`). Omit `promptId` with git. When `createFile` creates the file and `create_session` is available without a `sessionId` yet, call `create_session` with the returned `fileKey` and pass its `sessionId` to ingest and later file tools.
2. Follow `nextStep.command` (and `nextStep.checkoutCommand` when starting from an empty folder) from `open` with placeholders filled from `git`, using the returned `git.remote_name` and `git.remote_url` and keeping `origin`. Pass the short-lived credential on every git command that contacts `git.remote_name` only through the temporary URL-scoped helper in `nextStep.command` (`-c credential.helper= -c credential.useHttpPath=true -c "credential.<git.remote_url>.helper=..."`), so neither a stored helper nor another host (such as an LFS server) can obtain or substitute it. Never put the credential in a remote URL (`https://<username>:<password>@...`), persistent git config, a file, logs or a message to the user. If your shell sandbox restricts outbound HTTPS or writes to the working directory, request those permissions up front.
3. On a first push (no `base_sha`), first create the setup scripts that `nextStep.preparationInstructions` from `open` describes, so Figma can run the app. When `base_sha` is set, run `nextStep.checkoutCommand` first if starting from an empty folder; otherwise fetch `base_branch` and merge it into your branch with `GIT_LFS_SKIP_SMUDGE=1` as `nextStep.command` does (it holds Figma edits and setup fixes—never rewrite it away). Stage only the project's source and asset paths; never stage `.env*` files, credentials, `node_modules`, build output or `.figma/entity_refs.json`.
4. Run `nextStep.command` as a single shell command to commit, merge when needed, check `base_sha` ancestry and push to `push_branch`, then call `nextStep.thenCall` to ingest, replacing `<commit>` with the commit SHA the command printed last. Ingest only after a successful push.
5. For later edits before `expires_at`, follow `ingest`'s `nextStep` (including its fast path when offered). If ingest is rejected, follow its recovery instructions; if the credential expires or authentication fails, call `open` again to renew it. Share the returned link.

## 2. Follow the import response

Call `send_code_to_figma` with the selected local source and destination using its current schema. Follow the returned preparation and archive instructions; preserve the app and validate locally before uploading when instructed.

Follow each response's instructions and returned `nextStep` exactly for preparation, validation, upload, pending imports and setup recovery. Complete the returned prerequisites before advancing and pass complete continuation arguments unchanged, except to fill a placeholder the response tells you to replace, such as git `<commit>`. Do not invent a missing recovery step. When no `nextStep` is present, follow the response's instructions and the tool's current description.

Finish with the returned file/layer link and report only the import and preview outcomes established by the result. Do not open the file, take screenshots, or inspect the preview to verify it—tell the user they can open the returned link to view the preview.
