# Dependency-maintenance harness and closeout integrity

Use with [fleet policy](workspace-dependency-maintenance.md), [isolated trials](isolated-dependency-maintenance.md), and [review/bot evidence](dependency-maintenance-review-and-bot-evidence.md). These are general verification techniques, not permanent dependency pins or environment limitations.

## Check landing policy before expensive preparation

For each authoritative repository, inspect fresh default-branch protection, required reviews/checks, rules, workflows, hooks and deployment evidence before substantial installation/review work. A bot-config-only change is still subject to the same landing policy. Owner/admin membership and `enforce_admins: false` do **not** authorize bypassing required PR reviews. Under John's no-manual-PR exception, preserve a useful candidate and report the exact required approval/check context when it cannot land normally; do not change protections or create a manual PR.

Do not equate every HTTP 403 with a permission failure or every HTTP 404 with no protection. A private free-plan repository may explicitly report that a protection/rules feature requires GitHub Pro. Keep that feature-unavailable response separate from arbitrary authorization failures. Recheck branch `protected`, repository push permission and exact API messages. Only an ordinary non-force, server-enforced push may be considered where otherwise authorized; unknown policy or rejection is not permission to bypass it. Do not buy a plan, make a private repository public, or weaken controls to finish maintenance.

## Git representation versus dereferenced instruction bytes

A tracked `CLAUDE.md` may be a symlink to `AGENTS.md`. `Path.read_bytes()` follows the symlink, while a Git blob for mode `120000` contains the **link target**, not the referenced Markdown. Comparing those directly can falsely fail after a completely successful push and primary fast-forward.

1. Capture the initial index/staged state, file types, symlink targets and dereferenced guidance content separately. Use `lstat`/`is_symlink`; a dangling link needs explicit handling rather than an `exists()`-only check.
2. Inspect the authoritative entry with `git ls-tree <sha> -- <path>`.
3. For regular files, compare working-file bytes with `git show <sha>:<path>`.
4. For mode `120000`, require the working entry to remain a symlink and compare `os.fsencode(os.readlink(path))` with the Git blob. Separately verify that the resolved guidance file's content and ownership remain preserved. A regular file containing the target name is not an equivalent symlink.
5. Regression-test regular files, symlinks, target changes, missing entries and changed referents. Do not dereference a link while copying it into a candidate and silently convert its tracked type.

A verification failure **after** push does not mean the push failed. Read back remote SHA/version, candidate commit, primary HEAD/index/status and guidance representations. Resume only the unfinished verification/receipt phase. Do not replay a commit/push, rewrite main, add an empty patch bump, or repair correct application source to satisfy a broken receipt assertion.

## Baseline fixtures must stay outside test discovery

Ignored directories are not necessarily excluded by test runners. A complete unchanged-source baseline placed under an ignored candidate `.output/` directory can be rediscovered by Vitest during a pre-push hook, doubling the apparent suite count even though no extra application tests exist.

- Prefer a separate sibling baseline worktree or an external disposable scratch directory, with its own sandbox and controlled writable outputs.
- If a source baseline is temporarily nested under the candidate, inspect the runner's actual discovery rules; never assume Git ignore rules control discovery.
- Archive baseline logs and digests, then remove only that owned generated baseline **before** final canonical gates and commit/push hooks.
- If discovery contamination already happened, record the real breakdown honestly, remove the owned fixture, and rerun the exact canonical command against the frozen candidate. Do not count baseline copies as distinct application coverage or weaken test exclusions to hide the harness mistake.
- Compare diagnostic identities/source positions and relevant unchanged bytes when classifying baseline warnings. Preserve existing diagnostics and real exit codes; a baseline warning is not permission to suppress it.

## Sandbox writable paths follow project identity, not log labels

Use an explicit canonical project identifier to derive disposable HOME, cache/store paths, temporary environments and writable mounts. Do not infer identity with `label.split('-')[0]`: legitimate project names contain hyphens.

If a label-derived fallback is necessary, select the longest exact known project prefix (`label == project` or `label.startswith(project + '-')`) from the inventory. Test colliding/hyphenated names and require every intended write path to be under a writable mount. Keep production paths read-only and credentials hidden.

For a harness-only mount/path failure, preserve the failed attempt log, fix and regression-test the path mapping, then rerun the **same install argv** with a new immutable attempt label. Continue through frozen installation, strict peers and the full project gates. Do not alter source, package-manager policy or release-age exemptions to compensate for a sandbox error.

## Respect ncu configuration precedence

A blanket `--target latest` CLI argument can override a repository's custom `.ncurc` `target` function. Preserve raw latest-release discovery as separate evidence, but run a policy-aware ncu pass without the overriding target flag for actual proposals. Record intentional rejects/targets and independently query their current registry releases and peer constraints; hiding a package from ncu is not proof that its hold remains valid. Never use the raw discovery output as permission to replace local links or bypass documented compiler compatibility.

## Keep independent review outputs immutable

Give each asynchronous or foreground reviewer a unique output path. Never write a controller-generated wrapper or fallback verdict over another reviewer's artifact, even if its completion notification has not arrived. Read and preserve existing content first; keep raw verdicts, input/log digests and the controller's selected-review pointer separate.

A bounded foreground independent static review is appropriate when required review delivery has not produced a usable verdict; it is not an excuse for indefinite incidental probing or repeated duplicate reviewers. Verify CLI flags, submit the complete frozen diff and file-hash map, prohibit writes, and parse JSON deliberately around possible headers/session metadata. Require empty blocking/security/logic findings and exact hash-map coverage. A reviewer that copies supplied digests provides snapshot binding, not independent filesystem hashing or execution. The controller must recompute current hashes, retain real gate evidence and resolve any material later finding against the actual source snapshot.

## Bot ecosystem coverage: honest N/A versus missing work

A Python project with `dependencies = []`, no build/optional dependency requirements and no Actions workflow has no routine bot version-update target to invent. Conversely, a stdlib application can still maintain third-party GitHub Actions that warrant weekly bounded Actions coverage. An inline `pip install pytest==...` workflow command does not by itself create a supported pip dependency manifest; do not claim pip coverage from it.

Schema validation and isolated tests establish candidate quality, not remote enablement. Verify the default-branch configuration and available settings/check state only after authorized landing. If protection blocks the candidate, report it as **prepared, tested and reviewed, not enabled**. Refresh alert/PR counts after source maintenance when practical, retain API-permission/graph-completeness caveats, and do not infer vulnerability fixes merely from disappearing alerts.
