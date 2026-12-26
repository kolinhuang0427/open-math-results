---
slug: laroussinie-1211.4651-cctlpm-mc
status: reported
owner: scout-3
updated: 2026-12-26T06:23:36Z
outcome: proved
source: "Francois Laroussinie, Antoine Meyer, and Eudes Petonnet, Counting CTL, Logical Methods in Computer Science 9(1:03), pp. 1-34 (2013)"
doi: "10.2168/LMCS-9(1:3)2013"
vor_url: "https://lmcs.episciences.org/1058"
vor_pdf_url: "https://lmcs.episciences.org/1058/pdf"
vor_pdf_sha256: "c6c586b1209a5fb39379eae2f9e66140ee69d36c8ab77f0d4751472d9f518e47"
license: "CC BY-ND 2.0"
identifiers: ["doi:10.2168/LMCS-9(1:3)2013", "arxiv:1211.4651", "lmcs:1058"]
tags: [model-checking, temporal-logic, counting-ctl, complexity-theory, one-counter-automata, delta-2-p]
---

# Exact Model-Checking Complexity of $\mathrm{CCTL}^{\pm}$ (Laroussinie, Meyer, and Petonnet 2013)

## Source & Verbatim Statement

From the published *Logical Methods in Computer Science* (**LMCS**) **9**(1:03):1–34 (2013) VoR PDF (submitted February 10, 2012; published February 15, 2013; `doi:10.2168/LMCS-9(1:3)2013`, resolving to `https://lmcs.episciences.org/1058`, `arXiv:1211.4651`; `CC BY-ND 2.0`; `434,908` bytes, `34` pages, SHA-256 `c6c586b1209a5fb39379eae2f9e66140ee69d36c8ab77f0d4751472d9f518e47`; conference precursor *FoSSaCS 2010*, LNCS 6014, pp. 206–220):

- **Section 7 (*Conclusion*), p. 32:**
  > "Further work on CCTL will include completing the study of succinctness of its fragments with respect to each other and to other logics, looking for an upper complexity bound for the model-checking of $\mathrm{CCTL}^{\pm}$, as well as investigating new kinds of constraints."

- **Figure 3(a), p. 33 (*CCTL model checking*; labeled `fig:global(a)` in source):** places $\mathrm{CCTL}^{\pm}$ in the box $\mathrm{EXPTIME},\ \Delta_2^P\text{-hard}$ (leaving the exact complexity open between $\Delta_2^P$-hard and an unproved upper bound).

**Ambient definitions (Definitions 2.1–2.3, pp. 3–5):** Over a finite Kripke structure $\mathcal{S} = \langle Q, R, \ell \rangle$ with total transition relation $R \subseteq Q \times Q$, $\mathrm{CCTL}^{\pm}$ extends CTL with modalities $\mathrm{E}\,\varphi\,\mathrm{U}_{[C]}\,\psi$ and $\mathrm{A}\,\varphi\,\mathrm{U}_{[C]}\,\psi$, where $C$ is a single atomic linear constraint $(\sum_{r=1}^m \alpha_r \cdot \#\phi_r) \sim k$ with binary-encoded $\alpha_r, k \in \mathbb{Z}$ (subsuming $k \in \mathbb{N}$) and $\sim \in \{<, \le, =, \ge, >\}$, evaluated on the prefix $\rho|_{i-1}$ before reaching $\psi$ at $\rho(i)$.

## Result Proved

**$\mathrm{CCTL}^{\pm}$ model checking over finite Kripke structures is $\Delta_2^P$-complete** (full proof in [PROOF.md](PROOF.md)):

- **Lower bound ($\Delta_2^P$-hard):** Inherited directly from the syntactic fragment $\mathrm{CCTL} \subseteq \mathrm{CCTL}^{\pm}$ (Laroussinie, Meyer, and Petonnet 2013, Theorem 4.9, p. 18).
- **Upper bound ($\mathrm{P}^{\mathrm{NP}} = \Delta_2^P$):** Bottom-up dynamic programming over the subformula DAG reduces $\mathrm{CCTL}^{\pm}$ model checking to at most $|Q| \cdot |\Phi|$ single-modality queries (after handling the $i = 0$ base case and $q_0 \notin \llbracket \varphi \rrbracket$ in $\mathrm{P}$), with each query in $\mathrm{P}$ or $\mathrm{NP}$:
  1. $\mathrm{E}\,\varphi\,\mathrm{U}_{[\le k]}\,\psi \in \mathrm{P}$ (Lemma 2: $n$-step Bellman–Ford plus reachable negative-weight cycle reaching $T$).
  2. $\mathrm{E}\,\varphi\,\mathrm{U}_{[= k]}\,\psi \in \mathrm{NP}$ (Lemma 3: Eulerian multigraph flow with self-contained two-pointer pigeonhole cycle-cancellation bound $|f| \le n^3 + n + 2n(|k| + (n^3 + n^2 W + 2n)W)$).
  3. $\mathrm{A}\,\varphi\,\mathrm{U}_{[\le k]}\,\psi \in \mathrm{P}$ (Lemma 4: monotone safe-weight DP capturing positive safe cycles, finite escapes to $F$, eventually $T$-free infinite walks in $S \setminus T$, and zero-weight safe cycles through $T$).
  4. $\neg(\mathrm{A}\,\varphi\,\mathrm{U}_{[= k]}\,\psi) \in \mathrm{NP}$: the finite-to-$F$ part lies in $\mathrm{P}$ (Lemma 5), and the infinite-in-$S$ part (`Avoid-Zero`) reduces to two non-termination queries for $\mathbb{N}$-OCA with disequality tests (Lemma 6).
  5. **Theorem 6 (Non-termination of $\mathbb{N}$-OCA with disequality tests is in $\mathrm{NP}$):** Self-contained proof using $N_Q$-layer nonnegative-counter DP for short positive cycles (Lemma 7), bounded/unbounded $q$-chain decomposition with at most $N_Q^2$ bounded chains (Lemma 8), flow-decomposition certificates for pessimistic runs (Lemma 9), and a first-repeat bounded-chain shortcutter with lexicographic termination on $\Phi = (v(a_1), \dots, v(a_K)) \in \{0, \dots, Z_{\max}\}^K$ yielding polynomial-size Type 1, Type 2, or Type 3 witnesses.

## Verification

- Exact-integer companion verifier [verify.py](verify.py), executed via `.venv/bin/python -B -W error -u targets/laroussinie-1211.4651-cctlpm-mc/verify.py`, exit `0`, printing `ALL CHECKS PASSED` (covering Lemmas 2–9, Theorem 6, trapped 4-state bounded-chain Type-2 witness, guard-jump certificates with forgery rejection, Case 2 lexicographic shortcutter, and end-to-end nested $\mathrm{CCTL}^{\pm}$ formulas).

## Scope and Non-Claims

- **Scope:** Exact complexity of model checking for $\mathrm{CCTL}^{\pm}$ (single atomic linear constraints with binary-encoded $\mathbb{Z}$-coefficients and $\mathbb{Z}$-thresholds, subsuming $\mathbb{N}$-thresholds) over finite Kripke structures with total transition relations, matching Definitions 2.1–2.3 and Section 7 of Laroussinie, Meyer, and Petonnet (*LMCS* **9**(1:03), 2013).
- **Not claimed:**
  - We do **not** claim that state-to-configuration *reachability* in $\mathbb{N}$-OCA with disequality tests is in $\mathrm{NP}$ (the bounded-chain shortcut solves *non-termination*, not target *reachability*).
  - We do **not** address Boolean combinations of constraints with negative weights ($\mathrm{CCTL}^{\wedge\pm1}$, $\mathrm{CCTL}^{\wedge\pm}$, already proved undecidable in Theorem 4.12 of the paper), cumulative/variable variants ($\mathrm{CCTL}^c_{\pm}$, $\mathrm{CCTL}^v$), or satisfiability.
  - **Not externally peer-reviewed and not formalized in Lean 4.**
