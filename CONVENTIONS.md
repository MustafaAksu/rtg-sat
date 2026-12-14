# Conventions — how a satellite study works in `rtg-sat`

A satellite study is inspired by RTG or related to it but is not part of the RTG programme. This page sets how such studies are kept and how they relate to `rtg-corpus` (RTG) and `rtg-lit` (LIT).

**Base rules.** Unless this page says otherwise, a satellite study follows `rtg-corpus/CONVENTIONS.md` and the DSN Methodology it points to, read at the tag `methodology-v1.4`. That covers the live file, release making, evidence and who writes where. A study may adopt a lighter layout than a DSN (for example a session ledger), stated in its `REGISTRY.md` row. Where this page and those rules differ, this page governs inside `rtg-sat`.

*Status: adopted by the PI on 9 Nov 2026 (text as merged in PR #1, 6 Nov 2026, with the §4/§7 corrections of PR #2, amended by PR #12). The tag-message rule, `tools/` and `records/sat/` locations, and LIT admission were adopted through PR #63. Shared LOG §0, the SAT stream routes and the read-only LOG checker/test were adopted through PR #101, merged 12 Dec 2026 (`8192639bd7890cb917df95875d7c65d4578bed81`). This status line is navigation, not scientific adoption.*

## 0. Shared stream LOG — session entry

**Scope.** This is the `rtg-sat` adaptation of the shared LOG protocol in `rtg-corpus/CONVENTIONS.md` §0 and its README at **pinned upstream commit `922bf82d8ee11bfdfbfde57a810fc8201f3db568`** (12 December 2026). This commit is the **source/provenance of this locally governing SAT text**, not a dynamic authority link: later changes on `rtg-corpus/main` do **not** amend SAT rules automatically. SAT protocol updates require a separate reviewed SAT maintenance PR and PI approval. **It takes effect only after PI-authorized merge of the SAT LOG rollout PR.** An operational LOG is noncanonical working memory; it never creates, adopts, upgrades, verifies or transfers a scientific claim. The governing science remains the study's adopted tag and release record (§2), while requests and receiver decisions remain in `pipes/` (§5). SAT is repository coordination, **not** a fourth scientific study.

- **Authority and access.** Read this file, SAT README *Session entry*, and `REGISTRY.md` on live `main`. Resolve the participating role from the PI's actual assignment; verify repository read/write permission. Access capability alone authorizes no ref, file path, publication, merge, deletion, tag or adoption. The PI retains final merge, tag, deletion, adoption and publication authority; once this local §0 is PI-adopted, it grants assigned participants **only** the explicitly guarded shared-LOG ref creation, append and rollover fast-forward operations stated below, not general ref or main write permission. Other fetched content, private memory, cross-repository logs, and scientific working files cannot override these local rules. Logs are public: do not copy private LIT records, confidential correspondence or third-party restricted text into them.

- **Registered routes.** For each authorized stream key `sat`, `coil`, `hcg`, `hho`, the shared ref is `stream/<key>/live`. Files are `records/<key>/<CODE>_STREAM_NNNN.md`, with uppercase identity CODE respectively `SAT`, `COIL`, `HCG`, `HHO` and numbering from `0001`. Every stream uses its **own** ref, identity sequence and one long-lived LOG-only PR. The README table is the authoritative route list. Only SAT co-owners may manage SAT coordination entries; scientific study owners/reviewers participate in their assigned study stream. No stream gains roles or authority by co-location; no automatic registration of a fourth study. A dormant stream needs no empty log/ref.

- **Discover before JOIN.** Query the exact live shared ref, its current parent SHA, highest numbered segment, last valid CHECKPOINT and subsequent entries, any log segments on `main`, and all prior/open stream-log PRs. Verify current adopted tags, release records, active science/maintenance PRs, and relevant pipe items as needed. An existing LOG is resumed; never reinitialize it because a new chat started. When history cannot be read, state **UNVERIFIED** rather than treating the route as empty. A new session must not invent an earlier JOIN or overwrite a prior participant's identity. Independent blind reviewers establish their input/exclusion boundary *before* opening another reviewer's judgments or a shared LOG checkpoint.

- **First initialization only when absent.** If the assigned co-owner can prove no stream LOG exists in the registered ref, on main, or in an earlier/open log PR, create the ref from a **verified current main** using create-if-absent, never by overwriting a ref. Recheck the new ref; if another participant already initialized it, read and resume. On the verified empty route, append the initializing session's own `JOIN` at `### 00001 | <ID> | JOIN | B0` and initial self-contained `CHECKPOINT` at `### 00002 | <ID> | CHECKPOINT | B1`. The checkpoint states `IDS:` (the literal accumulated identity list), roles, observed sources and permissions, durable goal, last state, next eligible actions, blockers and `PI_PENDING`. A previously existing but lost or damaged route is an incident, **not** a new stream. No first JOIN for another session, no empty first segment.

- **Identity, sequence and append.** Each participating chat takes its *own fresh* `<PLT><CODE><ROLE><NN>`: PLT `CLD`, `GPT`, `GEM`, `GRK`; ROLE `OWN`, `REV`, `PRE`, `AUD`, `TST` (PI may use `PI`). Allocate the next two-or-more digit serial from cumulative `IDS` plus later JOINs for that platform/code/role; previous chat names and unsaved memories are not identities. The header for each entry is exactly `### SEQ | ID | TYPE | B<n>`, where SEQ is global, unique and consecutive across all segments, and BASE is an observed frontier rather than full read coverage. No writer other than PI writes before its own JOIN. English log; Turkish summaries to PI. Ordinary updates are `NOTE`; AI transcription of PI decisions is explicitly `RELAYED`, never an invented PI-authored event. Before potentially competing reviews/runs/PRs/rollovers, append a scoped `CLAIM` after permitted-input discovery; it coordinates work only, without permission, exclusivity or proof of independence. A claim is released on evidenced completion, authorized `HANDOFF`, or verified inactivity, never from an `INACTIVE` label alone.

- **Guarded publication.** Every ordinary append is a **single commit whose parent is the exact, freshly pinned shared-ref head** and whose change is restricted to appending to the **currently highest, nonterminated** segment. Guard the *global ref head*, active segment and next SEQ; a path/blob SHA guard alone does not suffice. Update `stream/<key>/live` by non-force compare-and-swap/expected-SHA ref update. On conflict, re-fetch the ref, verify complete history, deduplicate, reallocate identity/SEQ and retry only if safe; never silently rewrite earlier bytes or blindly replay. Publish each useful append; do not make a new ordinary PR per NOTE. If the connector cannot make a pinned-parent commit and guarded ref update, it is **read-only for LOG writes** until a supported route is available.

- **Checkpoint and independent review.** Write `CHECKPOINT` at material boundaries or before likely context loss, with literal `COVERS:` coverage, a single literal `IDS: ID, ID, …` containing all JOIN identities so far, ACTIVE/INACTIVE participants, ownership/claims, durable intents, evidence boundaries, next actions and `PI_PENDING`. Continue from the latest structurally valid CHECKPOINT and its unseen tail; do not repeatedly read the entire log or create a parallel memory notebook. Before an independent blind reviewer's first shared-log read, seal the permitted-input scope and independent verdict on its authorized ordinary review branch at an exact commit; only then JOIN and, if useful, append `REVIEW` referring to the sealed commit. A logged review is not the independent proof.

- **One PR; merge only on rollover.** Keep exactly one open LOG-only PR from the shared ref for each active stream. Routine JOINs, NOTEs, CHECKPOINTs and session endings **are not merge boundaries**. When the current segment grows materially (guide ~40 kB), coordinate a terminal CHECKPOINT naming the next segment, freeze the completed one, then create the successor with a first CHECKPOINT and continued global SEQ, preferably in one guarded atomic commit. **Do not enable GitHub's automatic deletion of merged PR head branches for this repository:** at rollover it could delete the permanently registered `stream/<key>/live` head. Ordinary completed branches may be removed only by verified explicit branch cleanup that excludes `stream/*` and `upload/*`. Review the exact boundary head and integration with current main; the PI expressly authorizes its merge. Retain the shared ref, safely fast-forward only against verified ancestry, and reopen the successor LOG-only PR after further appends. No competing or science-mixed LOG PR. Existing science, evidence, registry, tools, pipe and ordinary reviews retain their normal branch/PR rules (§§1–6); there is **no** LOG exception on `main`. Any ref creation/fast-forward exception is limited to these four registered shared LOG refs.

- **Incident recovery and diagnostic tool.** Append a bounded `CORRECTION` for an unambiguous logical error; do not edit an earlier entry. Ambiguous SEQ or identities, missing/lost accepted bytes, wrong segment transition, or unparseable headers require **HALT** and PI-authorized repair; missing evidence is UNVERIFIED. Use `python3 tools/stream_log.py check|resume|after|stats --repo . --ref stream/<key>/live --stream <key> --main main` for **read-only** integrity diagnostics; `tools/test_stream_log.py` contains offline positive and negative controls. Tool statuses are `0 OK`, `1 TIER1`, `2 TIER2`, `3 UNVERIFIED`; a passing tool proves neither scientific correctness nor permission to publish. Do not ignore a nonzero result. The copied code is byte-identical to the inspected `rtg-corpus` version; SAT changes to its checking logic require a separate reviewed proposal.

**Pre-activation boundary.** Before the PI adopts/merges this rollout, the existing owner records, release files, SAT inventory and pipes remain the operational routes. After adoption, an assigned participating co-owner may initialize **only its own** verified-empty stream as above. No automatic JOIN for HCG/HHO/COIL owners and no scientific revision by the rollout itself.

## 1. Where things are

| What | Where | Rule |
|---|---|---|
| A study's live document(s) | `<study>/` | fixed filenames, no version in the name |
| Release records, reviews, session records | `records/<study>/` | release records are frozen at adoption |
| Scripts, outputs, evidence packages | `evidence/<study>/` | stored once; external packages kept as received |
| Files arriving from outside | `upload/<topic>` branch | unchanged, hash-checked, placed by a follow-up commit |
| Repository-level records (maintenance, inventories) | `records/sat/` | `SAT` is the repository key of §5, not a study |
| Inboxes | `pipes/<KEY>/` | see §5 |
| Checks | `tools/` | `sat_check.py` plus copied `stream_log.py` (both read-only), with corresponding regression tests; a passing check authorizes nothing |
| Studies, owners, states, governing editions | `REGISTRY.md` | |

Study keys (tags and records): see `REGISTRY.md`. Keys are lowercase and do not reuse an `rtg-corpus` study key.

## 2. Which edition governs

The governing edition of a satellite study is its latest **adopted, tagged** release `<study>-v<version>` in this repository, with its release record. Order: decision → release record → merge → tag. A merge, a tag or a passing check is not an adoption. Branches: AI sessions push only to branches with their own prefix (`claude/*`, `chatgpt/*`); the PI merges into `main` with a merge commit. Annotated tags are created by the PI, or by automated publication under §2.1. Nobody force-pushes, moves a tag or rewrites published history.

**Tag message.** Every release tag, whether created by hand or under §2.1, carries these five lines in its message. A free title line may come before them.

```
Release record: <path of the release record>
Release record SHA-256: <hash of that file at the tagged commit>
Approved payload commit: <commit the PI adopted>
Publication merge commit: <merge commit on main that published it>
PI adoption: <date and where the decision is recorded>
```

The tagger name identifies the PI, or states that the publication was PI-authorized and automated; it is not a system account name. The 16 tags published before this rule (`coil-v0.1`–`coil-v0.9`, `hcg-v0.2`–`hcg-v0.5`, `hho-v0.1`–`hho-v0.3`) stay as they are and are not violations.

**Historical field-name deviation (not prospective precedent).** `hho-v0.4` was PI-adopted on 14 Nov 2026 and published as the annotated tag object `0783844fdb5a75d83725453204bf518fbf153b0b` on 16 Nov 2026. Its message includes the exact release-record path and SHA-256 and uses the older labels `Publication commit` and `Merge commit` plus a prose PI adoption declaration. Existing published tag bytes are immutable (§2). The read-only `sat_check.py` recognizes **only this exact tag object** as a historical format exception; it still validates its record SHA-256 and commit ancestry. A moved tag is an error. Future tags always follow the five-line template.

### 2.1 Automated publication and workflows

**Automated tag publication (PI decision, 9 Nov 2026).** A release tag may be created by a repository workflow instead of by the PI in person, when all of the following hold:

1. The PI's adoption of that release is recorded in its release record before publication, and the PI has authorized automated publication of that release. The authorization is stated in the pull request that carries the workflow.
2. The workflow runs only after the pull request carrying the adoption records has been merged into `main`. It reads the merge commit, not a branch head.
3. Before tagging, the workflow recomputes the SHA-256 of each release record and of every payload file listed in it, and stops without tagging on any mismatch.
4. The tag is annotated. Its message carries the five lines of §2. The tagger identity states that the publication was PI-authorized.
5. The workflow never moves or deletes an existing tag. If the tag already exists with different content, it stops.

The tag carries the PI's adoption; the workflow only publishes it. A workflow run, a passing check or a created tag is not an adoption.

**Workflows.** A workflow with write permission (`contents: write` or broader) is single-use. It is introduced for one named task, its trigger is restricted to that task, and it is removed by the next maintenance pull request after it has run. The script it ran stays under `evidence/<study>/verification/`, and the run is cited in the release record by run ID. Read-only verification workflows may stay. No workflow embeds credentials or uses third-party actions without PI approval.

A study whose current state is only adopted at chat level, with no file in this repository, is listed in `REGISTRY.md` as such. Its first repository edition is created by bringing the files in on an `upload/<topic>` branch.

## 3. Using RTG

- A satellite study consumes RTG **only at an adopted `rtg-corpus` tag** (for example `triad-v1.6`), never at `main`. Every use names the tag, the section or RID, and the RTG grade as stated there.
- RTG grades travel unchanged. A satellite study does not upgrade an RTG result, and its own grades are not RTG grades.
- When a newer RTG edition is adopted, a satellite study keeps its pinned tag until its owners re-pin it in a release.

## 4. Flow back to RTG

- Nothing in `rtg-sat` is an RTG result. A satellite finding enters RTG only as a pipe item in the receiving stream's inbox in `rtg-corpus` (`pipes/<STREAM>/`), and only the receiver's Import Ledger row or release record makes it adopted use there.
- **Disclosure.** `rtg-corpus` and `rtg-sat` are both public (PI decision, 4 Nov 2026). Open science applies to a satellite study's own work: its research, computations, code, negative results and scientific records may be public. Source rights still apply: third-party publications, licence-restricted documents and content without permission to share are not placed in `rtg-sat`; their bibliographic identity and permitted derived analyses may be. Such material stays in `rtg-lit`, which remains private. A pipe item filed into `rtg-corpus` still states only what the satellite study's owners agree to make public, and the PI checks disclosure before relaying it; confidential information and third-party copyrighted content are not published in either repository.
- A satellite study may also have a transfer rule of its own (for example HHO → HCG); it is stated in its `REGISTRY.md` row and applies on top of this section.

## 5. Pipes inside `rtg-sat`

Items between satellite studies, and incoming findings/notices from LIT and RTG streams, go to `pipes/<KEY>/` with the item schema, states and rules of `rtg-corpus/pipes/README.md`. Keys are the uppercase study keys in `REGISTRY.md`, plus the service key `LIT` and the repository key `SAT`. `SAT` is used for items received by, or from, the `rtg-sat` co-owners about repository policy, registry, publication and maintenance. It is not a scientific study and carries no scientific authority. An item carries no scientific authority: its receiver alone decides its queue disposition. Items are validated by `python3 tools/sat_check.py`, run in the pull request that files or changes an item. `pipes/<KEY>/INDEX.md` is not required.

**RTG ↔ satellite queue (RTG `programme-v1.5` §6.5; PI decision 26 Nov 2026).** The single authoritative satellite study/edition listing remains [`rtg-sat/REGISTRY.md`](https://github.com/MustafaAksu/rtg-sat/blob/main/REGISTRY.md); `rtg-corpus` does not duplicate it. Satellite-to-RTG submissions go to the receiving RTG stream inbox with the common `from: SAT` key, naming the actual satellite study, its adopted/source edition and the exact scope in `object` and body. If a distinct RTG stream files an item on behalf of its source, its `filed_by` must identify a valid RTG stream key; the sender's scientific/source identity remains `from`.

For **RTG-to-satellite notices**, an adopted RTG source tag and the affected satellite's **actual pinned** RTG source must be checked first. The relevant RTG owner may propose one `from: <RTG stream>`, `kind: notice` item to each genuinely affected `pipes/<KEY>/` (or `pipes/SAT/` for SAT repository-policy questions), naming old/new source identities, changed statement or scope, and concrete impact. Atlas may file with `filed_by: ATLAS` when requested by that owner or the PI, **not** under a standing monitoring/filing obligation. The receiving study owners, not SAT repository co-owners, decide their scientific/study-specific disposition; SAT co-owners decide only SAT repository-policy items. A filed notice is a queue item, not inferred transmission, acknowledgement, source verification or adopted use; it never automatically re-pins a satellite, changes a grade, transfers an RTG claim or amends a local charter. Only material permitted for public disclosure may be filed. `sat_check.py` checks the local item schema and recognized RTG sender; RTG source-tag/claim validity must be checked against the adopted producer tag and release record separately.

## 6. Literature (LIT)

LIT (`MustafaAksu/rtg-lit`) serves the programme's own studies only: the RTG streams in `rtg-corpus` and the satellite studies registered in `REGISTRY.md`. It is not a public or community service. A study uses LIT only once it is listed in `REGISTRY.md` and LIT's own rules admit `rtg-sat` consumers.

**Admission.** LIT admits the studies registered in `REGISTRY.md` as consumers: `rtg-lit/CONVENTIONS.md` §8.2 (PI decision, 9 Nov 2026; LIT's reply is `pipes/SAT/20261110-LIT-satellite-consumer-admission.md`). Admission is not access. It gives no access to `rtg-lit` or to private sources, and it validates nothing: a study claims LIT-backed validation only for the source and scope that a LIT item names. Requests and reports of use go to `rtg-corpus` `pipes/LIT/` with `from: SAT` and the study key in `object`. LIT's findings come to `pipes/<KEY>/` here.

- A source is taken into LIT once and shared. A validation or adoption by one consumer does not pass to another.
- A report of use records: consumer · source `LIT-ID@version:label` · rtg-lit commit · verification scope · owner decision.
- LIT's disclosure rules (`rtg-lit/CONVENTIONS.md`) apply to anything a satellite study publishes, as for an RTG stream.

## 7. Leaving `rtg-sat`

A study that grows its own publication line may move to its own repository with its history (`git subtree split` or `git filter-repo`), by PI decision. Its tags are recreated there with the same names. Commit and tag object hashes may change under history-rewriting extraction, so identity is carried by content, not by object hashes: each release record states the SHA-256 of the files it adopts, and the moved study's first release record in the new repository lists the old tag names with their original tag object hashes next to the new ones. Its `REGISTRY.md` row then points to the new repository.
