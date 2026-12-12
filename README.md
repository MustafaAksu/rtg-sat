# rtg-sat — RTG satellite studies

Public scientific research repository for studies that are **inspired by RTG or related to it, but outside the RTG programme's scope**. The studies' own research, code, outputs and records are public here; third-party and licence-restricted sources are not stored here (they stay in the private `rtg-lit`), see `CONVENTIONS.md` §4. RTG itself lives in the public repository `MustafaAksu/rtg-corpus`. This repository holds no RTG result and is not part of the RTG canon.

- Which studies are here, their owners and state: `REGISTRY.md`.
- How a study works here, and how it relates to `rtg-corpus` and `rtg-lit`: `CONVENTIONS.md`.
- Cross-study inboxes: `pipes/`.

PI: Mustafa (final authority on all scientific and methodological decisions).

## Session entry — shared LOG

**Effective only after PI-authorized merge of the SAT LOG rollout.** See local `CONVENTIONS.md` §0 for the complete protocol, adapted from `rtg-corpus` commit `922bf82d8ee11bfdfbfde57a810fc8201f3db568`; later upstream changes are not automatically imported. The scientific source of truth remains the adopted study tag and release record. LOG is append-only **operational** continuity, never an adopted study edition, a substitute for `pipes/`, or permission to publish a claim.

Every registered study and SAT repository-maintenance stream has its **own** permanently retained shared ref `stream/<key>/live`. The current segment is the highest `records/<key>/<CODE>_STREAM_NNNN.md` (starting `0001`). No empty logs/refs are required for an inactive stream. Only authorized participants for that stream may initialize or append; a session's first entry is its own JOIN. Identity codes are fixed ASCII alphanumeric and different for each stream.

| Stream | Identity CODE | key | Source of existing state (bootstrap only) |
|---|---|---|---|
| SAT repository coordination (not a study) | SAT | sat | `CONVENTIONS.md`, `REGISTRY.md`, `records/sat/`, live PRs and `pipes/SAT/` |
| COIL | COIL | coil | `coil/COIL_CHARTER.md`, `coil/COIL_INDEX.md`, latest adopted `coil-v*` and `pipes/COIL/` |
| HCG | HCG | hcg | `hcg/HCG_CHARTER.md`, `hcg/HCG_STUDY_LEDGER.md`, latest adopted `hcg-v*` and `pipes/HCG/` |
| HHO | HHO | hho | `hho/HHO_CHARTER.md`, `hho/HHO_CLAIM_REGISTER.md`, latest adopted `hho-v*` and `pipes/HHO/` |

The participating session resolves its PI-assigned role and live repository state, then reads its latest CHECKPOINT and unseen entries. Legacy migration notes and records remain historical/bootstrap sources; no second routine handover file is maintained after a stream activates LOG. Scientific owner/reviewer roles and existing source restrictions are unchanged.

Use the **byte-exact read-only** `tools/stream_log.py` from the local repository, with `tools/test_stream_log.py` for offline regression checks. For example, after a SAT live log has actually been initialized:

```bash
python3 tools/stream_log.py resume --repo . --ref origin/stream/sat/live --stream sat --main origin/main
```

A missing ref before authorized initialization is not a successful check; missing or ambiguous history in an established route is **UNVERIFIED/HALT**, never a reason to silently recreate it. The LOG ref is kept when a log-only PR eventually merges at segment rollover. Do **not** enable automatic deletion of merged PR head branches: it may delete a permanent `stream/*/live` ref. Do not mix ordinary science PRs with the long-lived LOG-only PR.
