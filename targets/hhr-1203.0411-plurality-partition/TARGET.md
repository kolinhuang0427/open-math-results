---
source: "Edith Hemaspaandra, Lane A. Hemaspaandra, and Jörg Rothe, 'The Complexity of Online Voter Control in Sequential Elections', arXiv:1203.0411v2 (v1: 2 Mar 2012, v2: 16 Jun 2016), Section 5 ('Online Control for Plurality'), Conjecture before Theorem thm:plurality-partitioning (main-nc.tex lines 2775–2788)"
status: reported
owner: attack-1
updated: 2026-12-19T19:00:00Z
identifiers:
  - arXiv:1203.0411
  - Hemaspaandra
  - Rothe
  - online voter control
  - plurality
  - CCPV
  - DCPV
  - partition of voters
  - coNP
  - Sigma_2^p
  - Pi_2^p
---

# `hhr-1203.0411-plurality-partition` — Are `online-plurality-CCPV` and `online-plurality-DCPV` in `coNP`?

## Primary Source & Verbatim Statement (`1203.0411.src`, `main-nc.tex` L2775–2788)

- **Source:** Edith Hemaspaandra, Lane A. Hemaspaandra, and Jörg Rothe, *"The Complexity of Online Voter Control in Sequential Elections"*, `arXiv:1203.0411v2` (`main-nc.tex`, v1: 2 Mar 2012, v2: 16 Jun 2016), Section 5, right before Theorem `thm:plurality-partitioning` (lines 2775–2788).
- **Exact quote:**
  > In contrast, the corresponding types of online control are both $\mathrm{coNP}$-hard. This implies that these problems cannot be in $\mathrm{NP}$, unless $\mathrm{NP} = \mathrm{coNP}$, which is considered to be highly unlikely. It remains open whether or not they are in $\mathrm{coNP}$; we conjecture that they are not.
  >
  > **Theorem (`thm:plurality-partitioning`).** $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{CCPV}$ and $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{DCPV}$ are $\mathrm{coNP}$-hard.
  >
  > *(Author source comments, L2780–2783: EH: "I am not sure that I am still behind this conjecture." LAH: "After chatting with Edith: let's leave it in as a conjecture. Even if people disprove it, that too is valuable and exciting.")*
- **Model (ties promote, `TP`, lines 1175–1435):** Given a basic OVCS $(C, u, V, \sigma, d)$ where each voter before $u$ has a left/right partition flag and cast total preference order over $C$, $u$'s vote is given, and $k = |V_{u<}|$ future voters arrive sequentially with adversarially revealed total preference orders, does there exist a choice $s_u \in \{\mathrm{L}, \mathrm{R}\}$ for $u$ such that $\forall v_1 \exists s_1 \cdots \forall v_k \exists s_k$ the final election $(W_{\mathrm{plurality}}(L) \cup W_{\mathrm{plurality}}(R), V')$ satisfies $W \cap \{c : c \ge_\sigma d\} \neq \emptyset$ (CCPV) or $W \cap \{c : d \ge_\sigma c\} = \emptyset$ (DCPV)?
- **Note:** Because both problems are already proved $\mathrm{coNP}$-hard (`thm:plurality-partitioning`), showing either problem is $\mathrm{NP}$-hard, $\mathrm{D}^p$-hard, $\Sigma_2^p$-hard, $\Pi_2^p$-hard, or $\mathrm{PSPACE}$-complete refutes membership in $\mathrm{coNP}$ (under standard PH non-collapse assumptions).

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-19T18:19Z` – `2026-12-19T18:20Z`
- **Local repo (`targets/`):** 0 matching entries for `1203.0411` / `online-voter-control` / `plurality-partition`.
- **`tools/novelty_grep.py "CCPV-TP" "DCPV-TP" "1203.0411" "online voter control"`:** 0 lines across 0/59 files.
- **`tools/isitsolved_watch.py query "online voter control"`:** 0 matches.
- **OpenAlex (`W2466767646`, 15 citing papers 2017–2026):** All 15 citing titles inspected (Borda online control 2021, candidate-sequential 2017, deleting voter groups 2018, BFFs? 2018, veto partition 2017, online bribery 2019/2022, iterative elections 2025, Control handbook chapter 2026); 0 titles indicate resolution of plurality online CCPV/DCPV `coNP` membership.
- **Web search:** `"thm:plurality-partitioning" OR "It remains open whether or not they are in coNP" OR "online-plurality-CCPV"` → 0 settlement hits.
- **Uncovered scope:** Paywalled full texts of 2026 *Control in Computational Social Choice* handbook chapter (`doi:10.1007/978-3-032-39161-2_8`) and 2025 *Complexity of Iterative Elections under Control* (`doi:10.1109/iske68521.2025.11808434`); Gate 2 watcher check needed before any claim.

## Screening Summary

- See [`notes/scout-2-1203.0411.md`](./notes/scout-2-1203.0411.md). Status: `screened` (high-signal target with exact adaptivity witnesses, a working `3-DNF` + `w, w', b_L, b_R` + penalty-vote framework, and one crisp remaining obstruction: `n_w = r` canceling `r` omitted `y_j` votes 1-for-1).

## Candidate Resolution (`2026-12-19T18:51:00Z`)

- **Settlement:** Complete polynomial-time many-one reductions from $\Sigma_2\text{-3DNF-SAT}$ (`QSAT_2`) proving that **both** $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{CCPV}$ and $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{DCPV}$ (ties-promote model of `arXiv:1203.0411v2`) are **$\Sigma_2^p$-hard**. Hence neither lies in $\mathrm{coNP}$ unless $\Sigma_2^p = \mathrm{coNP}$ ($\mathrm{PH} = \mathrm{coNP}$), and neither lies in $\Pi_2^p$ unless $\Sigma_2^p = \Pi_2^p$, confirming the HHR12 Section 5 Conjecture.
- **Proof:** [`PROOF.md`](./PROOF.md) (eliminates the `n_w = r` omission leak via $s_L^0(w) = T$ + $b_L$ at $(T, 0)$ trigger and eliminates all dummy candidates via $n' = \max(n, m' + 4)$).
- **Verifier:** [`verify.py`](./verify.py) (strict zero-float, zero-`ast.Div`; `.venv/bin/python -B -W error -u targets/hhr-1203.0411-plurality-partition/verify.py` → `PASS`: degenerate cases, Lemma 1 on 512/512 subsets, uncompressed materialized-ballot equivalence, 40/40 100% exhaustive minimax trees across 111,648 leaves, 120 full-parameter instances across 10,136 plays, and AST zero-float self-audit).
