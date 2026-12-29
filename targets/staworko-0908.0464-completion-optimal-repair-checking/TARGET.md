---
source: Sławomir Staworko, Jan Chomicki, and Jerzy Marcinkowski, "Prioritized repairing and consistent query answering in relational databases", arXiv:0908.0464v3 (v1: 4 Aug 2009; v3: 7 Oct 2011; Annals of Mathematics and Artificial Intelligence 64(2–3):209–246, 2012, doi:10.1007/s10472-012-9288-8), Introduction (L468–471) & Corollary after Algorithm prioritized-repairing (L2758–2775)
status: reported
reported_utc: 2026-12-29T01:19Z
owner: scout-3
updated: 2026-12-28T10:33:00Z
identifiers:
  - arXiv:0908.0464
  - doi:10.1007/s10472-012-9288-8
  - completion-optimal
  - preferred-repair-checking
  - PTIME-complete
  - LOGSPACE
  - prioritized-repairing
---

# Target: Staworko–Chomicki–Marcinkowski (2009/2012) — Complexity of Completion-Optimal ($\mathcal{C}$-Preferred) Repair Checking

## Exact Primary Statement

From `tools/.arxiv_cache/eprint/0908.0464.src` (`arXiv:0908.0464v3`, v1: 4 Aug 2009, v3: 7 Oct 2011; *Annals of Mathematics and Artificial Intelligence* **64**(2–3):209–246, 2012, `doi:10.1007/s10472-012-9288-8`), `paper.tex` Introduction (`L468–471`) and Corollary after Theorem on Algorithm `prioritized-repairing` (`L2758–2775`):

> **Introduction (`L468–471`):** Using completion-optimal repairs also reduces the complexity: preferred repair checking is in PTIME and preferred consistent query answering becomes coNP-complete. It is an open question whether in this case the preferred repair checking is PTIME-complete or in LOGSPACE.
>
> **Corollary & Open Question (`L2758–2775`):** $\mathcal{C}$-preferred repair checking is in PTIME and $\mathcal{C}$-preferred consistent query answering is coNP-complete. ... The exact complexity of $\mathcal{C}$-preferred repair checking, namely whether it is PTIME-complete or in LOGSPACE, remains an open question.

Complexity measure: **data complexity** (`L846–849`, `L1034–1047`: schema $\mathcal{R}$ and denial constraints $F$ are fixed; input is $(I, \succ, I')$ under the input promise that $I' \in \mathrm{Rep}(I, F)$ and $\succ$ is a valid acyclic priority on neighboring pairs). Origin: `arXiv:0908.0464v1`, 4 Aug 2009 (**17.4 years** from `v1`; `15.2 yr` from `v3`, `14.8 yr` from *AMAI* 2012).

## Resolution Summary (`PROOF.md`, `verify.py`)

**ANSWER: $\mathsf{PTIME}$-complete** (under $\mathsf{LOGSPACE}$ many-one reductions) — hence **not** in $\mathsf{LOGSPACE}$ unless $\mathsf{LOGSPACE} = \mathsf{PTIME}$.

- **Theorem 1:** Fix the single 4-ary relation schema $R(A, B, C, D)$ and the two functional dependencies $F = \{R : A \to B,\; R : C \to D\}$. In data complexity, deciding whether $I' \in \mathrm{CRep}(I, F, \succ)$ is **$\mathsf{PTIME}$-complete** under $\mathsf{LOGSPACE}$ many-one reductions from `MCVP` (via alternating `AMCVP`). Hardness holds even when every priority $\succ$ is a height-2 strict partial order (irreflexive, asymmetric, transitive, acyclic) restricted to neighboring pairs, and $B, D \in \{0, 1\}$.
- **Lemma 1 (self-contained):** $I' \in \mathrm{CRep}(I, F, \succ)$ iff there exists an ordering $e_1, \dots, e_N$ of $I$ such that (1) $e_p \succ e_q \implies p < q$, and (2) every $e_p \in I \setminus I'$ belongs to some conflict $C \subseteq (I' \cap \{e_1, \dots, e_{p-1}\}) \cup \{e_p\}$. (Yields both the $\mathsf{PTIME}$ upper bound and the exact reduction correctness.)
- **Proposition 2 (sharpness at 1 FD):** For a single FD $R : X \to Y$ (hence also a single key dependency), $\mathcal{C}$-preferred repair checking is in $\mathsf{LOGSPACE}$ (proved directly from Lemma 1, under the input promise that $\succ$ is acyclic; $O(\log(|I| + |\mathord{\succ}|))$ workspace).
- **Remark A:** Restricted to *total* priorities (under the acyclicity input promise and $\mathsf{LOGSPACE}$-checkable built-in predicates of $F$), $\mathcal{C}$-preferred repair checking is in $\mathsf{LOGSPACE}$ for any fixed $F$.
- **Remark B (side discrepancy in `0908.0464v3`):** Proposition `prop:collapse`(iii) (`L2796–2853`) asserting $\mathrm{GRep} = \mathrm{CRep}$ for a single FD has a 4-tuple counterexample ($I = \{R(0,0,0), R(0,0,1), R(0,1,0), R(0,2,0)\}$, $F=\{A\to B\}$, $R(0,1,0)\succ R(0,0,0)$, $R(0,2,0)\succ R(0,0,1)$, $I'=\{R(0,0,0),R(0,0,1)\}$); Proposition 2 does not rely on it.

**Verification & SHA-256:**
- [PROOF.md](PROOF.md) (`254` lines): `f114ae92223651cd9726bcfb42fc390daa2ba0605906190ef9803ead1b3adc83`
- [verify.py](verify.py) (`966` lines): `ea0b34d9830802ec4209142783495af0c346b2cb468e2439967d8f06009bd4ac`
- `.venv/bin/python -B -W error -u targets/staworko-0908.0464-completion-optimal-repair-checking/verify.py` exited `0`:
  - `AST_AUDIT_PASSED` (imports in `{'ast', 'itertools', 'sys'}`, zero float/complex constants, zero `/`, `//`, `%`, zero bitwise ops, banned names `float`/`complex`/`eval`/`exec`/`__import__`/`pow`/`divmod`)
  - `TEST1_LEMMA1_PASSED pairs=223 yes=149 no=74` (incl. 3-ary hypergraphs vs. raw total-extension definition)
  - `TEST2_REDUCTION_PASSED circuits=198 raw_ext_checked=14 true=99 false=99` (1-gate 2-input, 32 circuits `op2(op1(b1,b2),b3)`, 8 edge cases incl. duplicate-input `AND`/`OR`, 150 random 3–8-gate DAGs)
  - `TEST3_PROP2_AND_REMARK_B_PASSED pairs=314 witnesses=198` (incl. repaired Lemma 1 ordering witness verification + 4-tuple regression $\succ = \{(y_2, x_2), (x_2, y_1)\}$)
  - `TEST4_REMARK_A_PASSED pairs=331` (100 2-FD instances)
  - `ALL_CHECKS_PASSED`

## Scope & Non-Claims

- Theorem 1 holds in **data complexity** for fixed $R(A, B, C, D)$ and $F = \{A \to B, C \to D\}$ under the standard input promise that $I' \in \mathrm{Rep}(I, F)$ and $\succ$ is an acyclic priority on neighboring pairs (Proposition 2 and Remark A rely on this acyclicity promise for $\mathsf{LOGSPACE}$ membership, since checking acyclicity of an arbitrary relation is $\mathsf{NL}$-complete; Remark A also assumes $\mathsf{LOGSPACE}$-checkable built-in predicates of $F$).
- Verified verbatim against `arXiv:0908.0464v3` (`paper.tex`); the paywalled *AMAI* 2012 VoR (`doi:10.1007/s10472-012-9288-8`) was not inspected (including whether it amended `prop:collapse`(iii)).
- Not externally peer-reviewed and not mechanized in Lean or another proof assistant.

## Gate 1 Novelty Receipt (`2026-12-28T10:25Z`–`10:28Z`)
- `targets/`: `0` collisions (`0908.0464`, `completion-optimal`, `prioritized-repair`).
- `tools/novelty_grep.py "0908.0464" "completion-optimal" "preferred repair checking"`: only `oa-retro-675-684-2026-12-23.json:382` (listing the paper itself, `W1967693793`).
- `tools/isitsolved_watch.py query --no-fail "0908.0464" "completion-optimal"`: `counts={}` for `0908.0464`; `completion-optimal` returns unrelated substring hits only.
- `tools/arxiv_fetch.py query 'all:"completion-optimal" AND all:"repair"'`: `total=6`; closest papers fetched and inspected locally (`1603.01820` Kimelfeld–Livshits–Peterfreund 2016 studies *uniqueness* / c-categoricity; `2003.05746` KR 2020 studies ontology/grounded semantics and does not resolve `c-repair` checking `P`-complete vs `LOGSPACE`).
- Crossref: `10.1007/s10472-012-9288-8` (*AMAI* 64(2–3), Mar 2012, `cites=67`).
- HAL: `8` docs (top hit `2003.05746`/KR 2020); GitHub: `0` repos.
- `search_web`: 4 queries covering `completion-optimal` + `repair checking` + `LOGSPACE`/`PTIME-complete`/`Fagin`/`Kimelfeld`/`Kolaitis`/`c-repair` — `0` prior resolutions found.
- **Flagged for Gate 2:** Check all `67` citers of `10.1007/s10472-012-9288-8` (especially Fagin–Kimelfeld–Kolaitis PODS 2015, Livshits–Kimelfeld–Roy PODS 2018, Bienvenu–Bourgaux KR 2020, and Kimelfeld–Livshits–Peterfreund 2016/2020 journal version) and confirm the *AMAI* 2012 published PDF retains the open question (and check whether the published version fixed `prop:collapse`(iii)).
