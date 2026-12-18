# Integration Fork Management

Run a fork you intend to submit changes from, upstream, someday — so that
on submission day every change is already a clean branch, a written
report, and a rehearsed pull request.

## The model — lineage invariants

- **`main` is upstream + exactly one commit.** The single fork
  documentation commit (its README states the fork's purpose and the
  state of the branches) sits on top of upstream, and is **rebased
  onto upstream whenever `main` moves**. Refreshing the README means
  rewriting that one commit, never adding a second. `main` is never
  a snapshot base and never accumulates anything else.

- **Feature branches sit on `main`** — branched from it, and rebased
  onto it when `main` moves. Branches belong to **feature lines**:
  a line that lands more than once has a **home branch** that carries
  all of its work (the telemetry line landed six PRs from one branch).
  Follow-on changes to a line go onto its home branch as **additional
  commits, or fixups to the branch's existing commits**, and the
  integration branch is updated by merging the home branch again —
  one stand-in PR and one no-ff merge per landing, as always. A
  fresh branch per PR for a multi-landing line is the superseded
  pattern (it is how the rear light-bar line was run before
  2026-12-17, and the owner ruled it wrong that day): it fragments
  the line's history across dead branches and leaves no branch that
  carries the line's current state.

- **One stand-in PR per change**, from the feature branch into the
  integration branch. The stand-in PR is a rehearsal of the future
  upstream PR, not a submission. **Branches and PRs are grouped
  logically — by feature, not by age** (owner ruling, 2026-12-17):
  a fix, correction, or tuning of an existing feature updates
  that feature's PR, whenever it occurs — the fixup commits go
  on the feature's home branch, the PR's record is updated, and
  the integration branch is re-merged under the same PR number.
  A new PR is for a new feature or a genuinely new change, never
  for a fix to an existing one. (Worked example: the Dim/Medium
  tuning of the Synthwave brightness fix was landed as PR #48
  when it should have updated PR #47; the pair is recorded as
  one change, #48 folded under #47.)

- **One issue per upstream submission**, entered on the fork. The
  issue body is the upstream report text (summary, reproduction,
  evidence, proposed fix), written before or as the change lands.

- **The integration branch (`dev`) is a product, not an archive.**
  It is **(re)created from `main`** by merging the feature branches
  with **exactly one merge commit per PR, in PR order** — plus any
  amendment merges recorded under a PR that was updated in flight —
  no fast-forward, no squash. A feature enters `dev` only through its
  stand-in PR's merge, so `dev` is always replayable as
  `main` + the PR list, and every file in its tree is attributable
  to the branch and merge that carried it.

- **The structure record is part of the landing.** Every landing,
  rebase, recreation, and deletion updates the fork's structure
  record in the same pass (branch heads, PR numbers, merge SHAs,
  blob identities). A landing the record doesn't describe hasn't
  finished.

## Rules that protect the model

- Treat the **submission gate** as absolute: nothing is pushed to
  upstream and no PR or issue is opened upstream without the owner's
  explicit "submit" word. Fork issues and stand-in PRs are rehearsal.

- **Maintenance goes on the branch that introduced the feature,
  and updates that feature's PR.** A fix for a failing feature is
  committed to that feature's home branch and folded into the
  feature's existing stand-in PR (record updated, dev re-merged
  under the same number) — never a fresh single-purpose branch,
  never a new PR for the fix, and never mixed into another
  feature's branch. Grouping is logical, not by age: the fix
  belongs to the feature's PR no matter how much later it lands.
  (The telemetry line's fixes all landed on its own branch —
  PRs #9, #13, #14, #15, and #46 are that line's change history;
  under this rule a pure fix among them would have updated its
  feature's PR rather than taking a new number.)

- **Fork-only extras stay fork-only.** A change the owner marks
  fork-only (the Synthwave modes are the standing example) is never
  submitted upstream, always lands through its own PR(s), and is
  never mixed into a submittable change's branch or PR.

- Never commit **directly to the integration branch**. Even a
  dev-only change (a version/identity marker, say) arrives through
  a merge or becomes the one unexplained commit every audit trips
  over. Files that exist in `dev` only as merge products (no home
  branch reproduces their blobs) are guarded: any PR touching one
  is staged from `dev`'s current blobs, and the staging is recorded.

- **No snapshot landings.** A landing whose content was assembled
  as a working-tree snapshot can smuggle in files nobody chose —
  newer-upstream files rode into `dev` exactly that way (the F3
  drift: six upstream files carried silently by PR #5's snapshot).
  Content moves as commits on branches whose parentage is the
  lineage; if a file's presence in `dev` cannot be traced to a
  carrying branch and merge, it is a deviation, not a detail.

- **Cleanup is part of the same pass.** When a recreation or a
  superseding landing orphans a branch, close any PR it makes
  irrelevant and delete the branch — but only after its content
  is verified contained in (or reachable from) `dev`, and only
  after its head SHA is recorded in the structure record. Home
  branches, `main`, and `dev` are never deleted.

- Reset **placeholder commit authors** to the owner's verified
  identity before any upstream submission. Local staging commits
  often carry a placeholder author; check every branch headed
  upstream.

- **Built binaries stay local.** Installers and build outputs are
  never pushed to the repo; source, reports, and docs go to the
  repo. Whole-file SHA-256s of local builds may be recorded, with
  a "local copies only" label, for local verification.

## Landing procedure (one change)

- Branch off `main` — or continue the feature line's home branch —
  and implement and verify the change there (build/tests green)
  before anything is pushed.

- Write the fork issue with the upstream report text (for a
  submittable change; fork-only extras follow their own record).

- Push the branch to the fork; open the stand-in PR (feature →
  `dev`); read the PR back to confirm source, target, and title.

- Merge the stand-in PR with a merge commit (no-ff). Read back the
  merge commit on `dev` and confirm it names the PR.

- Record the landing (branch head, PR number, merge SHA, blobs) in
  the structure record, in the same pass. If `main`'s documentation
  state changed, refresh the single doc commit as part of the next
  rebase of `main`, not as a casual extra commit.

## Recreation cycle (when `main` moves, or lineage hygiene requires it)

The cycle that keeps the lineage honest; first executed 2026-12-17.

- **Phase 0 — snapshot before touching anything:** every branch
  head, the full `dev` tree manifest (path + blob SHA), `main`'s
  parent list, and the PR list, saved as the cycle's baseline.

- **Rebase the feature branches onto `main`:** transplant each
  branch's commits onto the (rebased) `main` — trees, messages,
  authors, committers verbatim; only parentage changes. Shared
  chains are transplanted once and reused.

- **Recreate `dev` on a scratch ref:** from `main`, apply one
  two-parent no-ff merge per PR, in PR order, each merge's tree
  equal to the recorded landing tree (plus any amendment the owner
  has named in advance — the 2026-12-17 cycle's one amendment was
  `README.md` joining `dev` from `main`). The live `dev` ref does
  not move yet.

- **Verify before moving anything:** the recreated tree must match
  the Phase 0 manifest file-for-file, plus only the named
  amendments. Any other difference is a **stop**: report the
  differing files, delete nothing, build nothing. Never falsify a
  merge tree (silently dropping or adding a file neither parent
  justifies) to force a match.

- **Move the `dev` ref**, then run the cleanup: close PRs the
  recreation made irrelevant; delete then-orphaned branches after
  reachability verification, head SHAs already recorded.

- **Rebuild and re-verify** the integration build from the
  recreated tree (provenance rule below), and complete the record:
  the PR ↔ recreated-merge mapping, drift carriage attributed to
  the merges that carry it, the deleted-refs table, and a fresh
  branch enumeration.

## Integration builds — the provenance rule

- Build release/integration binaries from the **integration
  branch's tree itself**, never from a local lineage that merely
  resembles it, and never from a single feature branch.

- Verify the build tree **blob-for-blob** against the integration
  branch (recursive tree walk, path + blob SHA) before building;
  allow only named, standing exceptions. Account for every
  difference in writing.

- String-check (or otherwise probe) the built binary for each
  integrated feature's presence before shipping it — including the
  feature's log strings, which is how a missing feature shows up
  even when the UI looks right. A build that silently lacks a
  feature it claims to integrate is the canonical failure this
  rule exists to prevent.

- Sign with the local signing setup (`~/.signing/`,
  osslsigncode, RFC 3161 timestamp where the TSA is reachable)
  and verify the PE certificate table afterwards. Package the
  portable zip into the goal's `files/` with the exe and zip
  SHA-256s recorded in the landing/recreation record.

## Audit procedure

- Enumerate, live: all branches; all PRs (open and closed, with
  source and target); all issues (open and closed); the
  integration branch's first-parent history; `main`'s history
  beyond the upstream base.

- Build the change map: **one row per PR/merge, grouped by
  feature line**, with its branch, issue, PR, and merge SHA. A
  healthy fork maps every PR to exactly one merge, every branch
  to exactly one feature line, and every `dev` file to a carrying
  branch. (One branch mapping to many PRs is healthy when it is
  the line's recorded home.)

- Verdict each invariant separately (met / partial / not met)
  with the enumeration as evidence, then list deviations in a
  table: direct-to-integration commits, unrecorded carriage
  (files in `dev` no branch accounts for — the drift pattern),
  files owned by two lines, live branches neither contained in
  `dev` nor recorded as homes, landings missing from the
  structure record, legacy branches or PRs that predate the model.

- Distinguish in-flight work from deviations: a change whose
  landing is actively in progress is reported as in-flight, not
  as a deviation.

- Report deviations; do not repair them (no branch deletions, PR
  closures, or issue edits) unless the owner directs the repair.

## Environment notes — worked example (BenGardiner/g-helper)

- The fork is `BenGardiner/g-helper` of `seerge/g-helper`. Its
  records live in the goal workspace: `files/FORK_STRUCTURE.md`
  (the structure record of truth, 3,485 lines after the
  recreation), `files/FORK_BRANCH_REVIEW_20261217.md` (the audit
  that specified the current model), and
  `files/FORK_RECREATE_20261217.md` (the recreation as executed).
  `files/FORK_AUDIT.md` is the historical first audit (2026-12-05).

- **State after the 2026-12-17 recreation (8 branches):**
  `main` `c1919b6c` (upstream `c0901745` + the one doc commit);
  `dev` `c0c7221f` (tree `b2e8a694`, 358 files incl. `README.md`).
  Home branches: telemetry → `feature/amd-gpu-smu-telemetry`;
  slate → `feature/slate-write-rights`; purge →
  `feature/purge-expand`; elevate → `feature/elevate-on-need`;
  overlay → `feature/overlay-battery-ac`. The rear light-bar
  line (incl. its Synthwave rear work) was run as fresh per-PR
  branches before 2026-12-17; the owner ruled that day that it
  follows the home-branch model like every other line, and its
  home is `feature/rear-lightbar` (the surviving PR #45 branch,
  renamed from `feature/rear-fallback-cached-write` on
  2026-12-17): new rear work lands there as additional commits
  or fixups, and `dev` is updated by re-merging it. Merge-product files under the
  staging guard: `app/Mode/ModeControl.cs`, `app/GHelper.csproj`.

- **Route:** all fork writes go through the repo-scoped PAT
  helper (`~/workspace/custom-connectors/custom.github-ghelper/bin/gh_api.py`).
  `git clone`/`git push` to github.com does not work from this
  host. Trees are fetched by the api.github.com tarball route;
  every pushed file is verified by blob read-back; a sync record
  is saved per push (temp-file + rename, never a direct
  overwrite).

- **API mechanics proven by the recreation:** branch rebases are
  git-data transplants (create the commits with new parents,
  trees verbatim); `dev` is built on a scratch ref and the ref
  PATCHed only after tree verification — for ref updates prefer
  the plural path `/git/refs/heads/<branch>` (the singular form
  404'd once after the objects were already created; on a 404,
  verify remote state before retrying only the ref update, and
  never create a duplicate commit). The helper crashes parsing
  the empty 204 body of a successful DELETE (exit 1 despite
  success), and a single-ref GET falls back to prefix matches —
  verify deletions by exact-match read or the final branch
  enumeration, never by the helper's exit code alone.

- **Build/signing on this host:** the .NET publish needs
  `-p:GITHUB_ACTIONS=true` to skip the csproj's PowerShell
  convenience targets (no `powershell` on the Linux host; the
  flag changes no compiled output). osslsigncode does not
  survive VM replacement — reinstall via apt before signing;
  the jsign fallback exists but its timestamp POST has failed
  before, so verify with `osslsigncode verify -CAfile
  ~/.signing/cert.pem` (the chain shows "self-signed" without
  the CA file — expected).

- Some surfaces have historically refused the push route
  (workflow files returned 403 under the old App route). Verify
  the surface exists and accepts the write before promising a
  landing on it.
