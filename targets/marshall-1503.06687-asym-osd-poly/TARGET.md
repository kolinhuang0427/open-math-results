---
slug: marshall-1503.06687-asym-osd-poly
title: "Polynomial-time decision procedure for asymmetric unification modulo one-sided distributivity"
source: "Andrew M. Marshall, Catherine Meadows, and Paliath Narendran, 'On Unification Modulo One-Sided Distributivity: Algorithms, Variants and Asymmetry', Logical Methods in Computer Science 11(2:11), June 19, 2015, doi:10.2168/LMCS-11(2:11)2015, arXiv:1503.06687v2, Section 'On Asymmetric Unification and One-Sided Distributivity' (OSD_V3.tex L2762-2778)"
status: reported
owner: scout-4
updated: 2026-12-25T08:34:00Z
identifiers:
  - "arXiv:1503.06687v2"
  - "doi:10.2168/LMCS-11(2:11)2015"
  - "cs.LO"
  - "cs.CC"
---

# Polynomial-Time Asymmetric Unification Modulo One-Sided Distributivity

## Problem Statement (Verbatim, `OSD_V3.tex` L2762–2778, 11.5 yrs old, pure-OA *LMCS*)
From Andrew M. Marshall, Catherine Meadows, and Paliath Narendran, *"On Unification Modulo One-Sided Distributivity: Algorithms, Variants and Asymmetry"*, *Logical Methods in Computer Science* **11**(2:11) (June 19, 2015, `doi:10.2168/LMCS-11(2:11)2015`, `arXiv:1503.06687v2`):

> **An Open Problem: Polynomial-Time Decision Algorithms for Asymmetric Unification modulo One-Sided Distributivity**
> "The polynomial algorithm developed in Section 6 [`\ref{general_section}`] relies on the use of $SLPs$ to ensure the polynomial bound. The $SLP$ compression method can be used because the critical information, path labels, are maintained by the compression method. In addition, there are polynomial bounded algorithms for answering the required questions regarding $SLP$ compressed strings. However, when asymmetric unification is considered we are forced to also keep track of the irreducibility restriction. This information would unfortunately be lost in the current compression method. The current compression scheme used in Algorithm 2 [`\ref{alg_A_1}`] would need to be modified, to maintain the irreducibility constraints, before the algorithm could be applied to the asymmetric case.
>
> Therefore, a polynomial time asymmetric algorithm based on compression is still an open problem."

*(Note: `OSD_V3.tex:2491` writes `\le_E^{\mathrm{Var}(S)}` in the `CSAU` definition, a harmless typo for `\le_{R \cup E}^{\mathrm{Var}(S)}`; Theorem `A2_CSAU` at L2724 proves `=_\Delta`, i.e., `\le_R^{\mathrm{Var}(S)}` here since $E = \emptyset$. Two follow-up sentences after the quote mention possible approaches (1) encoding irreducibility into SLPs or (2) a different compression method.)*

## Answer
**YES (decidable in deterministic polynomial time, and unitary).** For any signature $\Sigma = \{+, \times\} \cup F_{\mathrm{free}}$ (covering elementary problems, problems with constants, and general problems with arbitrary free function symbols of arity $\ge 0$) and decomposition $\Delta = R \uplus E$ with $R = \{X \times (Y + Z) \to X \times Y + X \times Z\}$ and $E = \emptyset$, deciding whether a finite asymmetric unification problem $S = \{s_1 =^{\downarrow} t_1, \dots, s_m =^{\downarrow} t_m\}$ (given as term trees or DAGs of total size $N$) admits an asymmetric $R, \emptyset$-unifier is in $\mathsf{P}$. Moreover, when unifiable, the symmetric mgu $\delta$ of $S_{\mathrm{sym}}$ is itself a unique (most general) asymmetric unifier.

## Key Idea
1. Compute in $O(N)$ time (even on DAGs, without normalizing $t_i$) the exact set $F(S) \subseteq \mathrm{Var}(S)$ of variables reachable from the right child of any $\times$-node in any $t_i$ via zero or more $+$-edges (`Lemma 2`). An $R$-normalized substitution $\sigma$ leaves every $t_i \downarrow_R$ irreducible iff $\mathrm{root}(\sigma(X)) \neq +$ for all $X \in F(S)$.
2. By top-symbol rigidity of $R$ (`Lemma 1`: $\mathrm{root}(u \downarrow_R) = + \Rightarrow \mathrm{root}((u\tau)\downarrow_R) = +$), $S$ admits an asymmetric $R, \emptyset$-unifier iff $S_{\mathrm{sym}}$ admits a symmetric mgu $\delta$ with $\mathrm{root}(\delta(X)) \neq +$ for all $X \in F(S)$ (`Theorem 1`).
3. Run a self-contained, AVL-SLP-compressed DAG unification algorithm for $S_{\mathrm{sym}}$ (handling $F_{\mathrm{free}}$, equal-length mismatches, class-merging restarts, and balanced SLPs of height $O(N^2 \log N)$), and reject iff some representative $\rho(X)$ ($X \in F(S)$) can reach a $+$-node via zero or more lateral edges in the resulting acyclic $\mathcal{LD}$ graph (`Theorem 2`). No irreducibility tags need to be stored inside SLPs at all.

## Dedup & Novelty Receipt
- `targets/*marshall*`, `targets/*1503.06687*`, `INDEX.md`, `RESULTS.md`: 0 hits prior to creation.
- `isitsolved_watch.py`: `1503.06687` -> `{}`, `Marshall`/`one-sided distributivity`/`asymmetric unification` -> 0 relevant hits.
- `novelty_grep.py`: 0 hits for `1503.06687` / `one-sided distributivity` / `asymmetric unification`.
- `OCv2` on `10.2168/lmcs-11(2:11)2015`: 2 citers only (`10.1007/978-3-030-68446-4_6` LOPSTR 2020 non-disjoint combined unification; `10.1017/s0960129520000183` MSCS 2020 bounded ACh unification); Crossref verifies pure-OA *LMCS* `11(2:11)2015` published `2015-06-19` (zero paywalled journal extension).
- `search_web`: 0 prior polynomial-time solutions found.
- **Note on external API status:** OpenAlex `$0` exhausted until `2026-12-25T04:40Z` (not queried).

## Files
- [PROOF.md](PROOF.md) — complete self-contained proof (`Lemmas 1–5`, `Theorems 1–2`).
- [verify.py](verify.py) — AST-clean zero-float exact verifier (exhaustively checks `Lemma 1–2`, compares the SLP-compressed algorithm against brute-force Tidén–Arnborg on thousands of random instances + `f`/constants/merged-class cases, verifies AVL-SLP height balance, and solves the exponential family $\sigma'(n)$ for $n = 1..25$ with uncompressed label lengths up to $2^{27}-1 = 134{,}217{,}727$).

## Gate Status
- **Gate 1 (`check-1`, `#1274`):** **PASS** ([check-check-1.md](notes/check-check-1.md)) — verbatim & definition check exact, Lemmas 1–5 & Theorems 1–2 sound, clean-room + `verify.py` AST-clean exit `0`; all 5 tiny non-blocking nits patched (`PROOF.md`, `TARGET.md`).
- **Gate 2 (`watch-1`, `#1273`):** **PASS** ([novelty-gate2-watch-1.md](notes/novelty-gate2-watch-1.md)) — VoR `LMCS-11(2:11)2015` byte-identical to `1503.06687v2`, p. 37 verbatim; `S2 DOI=3/3`, `OCv2=2/2`, `CR=2`, 0 unread citing papers (`watch-1` excluded from Gate 3). Residuals: `OpenAlex` `$0` until `2026-12-25T04:40Z`, `DC` timeout.
- **Prescreen (`scout-4`):** `PRESCREEN CLEAN` ([prescreen-scout-4.md](notes/prescreen-scout-4.md)), queued Tier S `14de` in `watch/AUDIT_SHORTLIST.md`.
