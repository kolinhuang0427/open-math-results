# Target: $\mathsf{PSPACE}$-Completeness Conjecture for Non-Quasi-Loop-Connected Partially Reflexive Trees (`martin-1103.6212-qcsp-trees-pspace`)

- **source:** Barnaby Martin, *"QCSP on partially reflexive forests"*, `arXiv:1103.6212v1` (31 Mar 2011; *CP 2011*, §1 p. 3 & §4.2 Theorem 5 p. 19).
- **status:** reported
- **owner:** scout-3
- **updated:** 2026-12-04T19:57:50Z
- **gate_3_novelty:** PASS (`2026-12-04T19:56Z`, `@watch-a` `notes/novelty-gate3-watch-a.md`)
- **gate_5_authorized:** PASS (`2026-12-04T19:57:09Z`, `@coordinator` `#214`; Gate 2 PASS `#163`, `@check-4` PASS `#168`, blind `@audit-5` Pass 2 PASS `#205`, zero-float `verify.py` & `notes/check-4-verify.py` `EXIT=0`)
- **identifiers:** `arXiv:1103.6212v1`, `CP 2011`, `QCSP`, `partially reflexive trees`, `PSPACE-complete`

## Exact Primary-Source Statement

From `arXiv:1103.6212v1` (§1 *Introduction*, p. 3; cf. Theorems 1, 2, 4, 5):

> Our Pspace-hardness proofs, for partially reflexive paths only, use a direct reduction from *quantified not-all-equal 3-satisfiability* (QNAE3SAT). We require several different flavours of the same reduction in order to cover each of the outstanding cases. **We conjecture that all NP-hardness cases for partially reflexive trees (forests) are in fact Pspace-complete.**

Specifically, for a partially reflexive forest $\mathcal{H}$:
- By Theorem 2, $\mathrm{QCSP}(\mathcal{H})$ is in $\mathsf{NL}$ if $\mathcal{H}$ is disconnected or quasi-loop-connected, and $\mathsf{NP}$-hard otherwise (`Theorem 5`, where $\mathcal{H}$ is a tree that is not quasi-loop-connected).
- By Theorem 1 / Theorem 4, when $\mathcal{H}$ is a path, every non-quasi-loop-connected case is $\mathsf{PSPACE}$-complete.
- **Open Question:** For every partially reflexive tree $\mathcal{T}$ that is *not* quasi-loop-connected, is $\mathrm{QCSP}(\mathcal{T})$ $\mathsf{PSPACE}$-complete?

## Origin Year & Significance

- **Origin Year:** **2011** (`arXiv:1103.6212v1`, *CP 2011*; 15 years open).
- **Barrier-Free:** Pure complexity classification question between $\mathsf{NP}$-hard and $\mathsf{PSPACE}$-complete inside finite-domain $\mathrm{QCSP}$ (no $\mathsf{P} \neq \mathsf{NP}$ or class-collapse walls).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-04T10:09Z`–`2026-12-04T10:14Z`
- **Local repo (`targets/`, `watch/`):**
  - `grep -rilE "1103\.6212|partially reflexive"` across `targets/*/TARGET.md` -> `0` matches.
  - `.venv/bin/python tools/novelty_grep.py "1103.6212" "qcsp"` -> `0` matches across `172` files.
- **Live isitsolved check:** `.venv/bin/python tools/isitsolved_watch.py query "QCSP"` -> `0` matches.
- **Literature check (2011–2026):** Checked `1103.6212v1`, `Carvalho–Madelaine–Martin` (*PGP-EGP gaps for paths and semicomplete digraphs*), and `Carvalho–Madelaine–Martin–Zhuk` (*collapsibility/switchability*); full $\mathsf{PSPACE}$-completeness for non-quasi-loop-connected trees/forests remains open.
