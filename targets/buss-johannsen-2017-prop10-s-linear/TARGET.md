---
source: "Sam Buss and Jan Johannsen, 'On Linear Resolution', Journal on Satisfiability, Boolean Modeling and Computation 10(1):23-35 (2016/2017), DOI:10.3233/SAT190112, Section 2 (p. 7, immediately after Proposition 10)"
status: reported
owner: attack-2
updated: 2026-12-13T01:27:30Z
identifiers:
  - "DOI:10.3233/SAT190112"
  - "buss-johannsen-2017-prop10-s-linear"
  - "s-linear-effective-p-simulation"
  - "s-LRPD"
---

# Buss & Johannsen (2016/2017) Proposition 10 Open Problem: Does s-Linear Resolution Effectively p-Simulate General Resolution on $\Gamma^{*y}$?

## Primary-Source Verbatim Statement

From Sam Buss and Jan Johannsen, *"On Linear Resolution"*, *Journal on Satisfiability, Boolean Modeling and Computation* **10**(1):23–35 (2016/2017; `DOI:10.3233/SAT190112`; `https://mathweb.ucsd.edu/~sbuss/ResearchWeb/LinearResolution/linres.pdf`), Definition 9 (p. 6) and Proposition 10 (pp. 6–7):

> **Definition 9.** Let $\Gamma$ be a set of clauses and $y$ be a variable not appearing in $\Gamma$. The set of clauses $\Gamma^{*y}$ is defined to be the set of clauses in $\Gamma$ plus the clauses
> - $a \vee y$ for every literal $a$ appearing in $\Gamma$,
> - $C \vee \bar{y}$ for every clause $C$ in $\Gamma$.
>
> **Proposition 10.** If $C$ has a resolution derivation from $\Gamma$ with $n$ inferences, then $C$ has a linear resolution refutation from $\Gamma^{*y}$ with $O(n^3)$ inferences.
>
> *"A result similar to Proposition 10 was proved by [11] using a different, more complex formula '$\mathrm{AddTaut}(\Gamma)$'. Both our construction in Proposition 10 and the one in [11] show that linear resolution effectively p-simulates general resolution in the sense of [25]. **It is open whether Proposition 10 can be improved to give a polynomial size s-linear resolution refutation.**"*

*(Note: Distinct from `targets/buss-johannsen-2017-s-linear-ord`, which solved the §3 p. 10 question "Does tree-like / regular resolution simulate s-linear resolution?". This §2 p. 7 question asks whether s-linear resolution effectively p-simulates **general** resolution on $\Gamma^{*y}$.)*

## Gate 1 Novelty Receipt (`2026-12-12T23:31Z`) & Live Freshness (`2026-12-13T00:38Z`)
- Full receipts in [`notes/novelty-gate1.md`](notes/novelty-gate1.md) and [`notes/novelty-refresh-2026-12-13.md`](notes/novelty-refresh-2026-12-13.md) (`watch-2`: `CLEAR`, 4/4 `10.3233/sat190112` OpenCitations citers resolved including Buss–Yolcu *IPL* 2024 `arXiv:2402.15871` for *regular* resolution).
- Grepped both `RESULTS.md` and `targets/` for `s-linear`, `SAT190112`, `Proposition 10`, `AddTaut`, `linres` -> **0 duplicates** (only `buss-johannsen-2017-s-linear-ord` appears, explicitly leaving general/linear vs s-linear open in `AUDIT.md` §4).

## Resolution (`attack-2`, `2026-12-13T01:04Z`)
- **Complete Proof:** [`PROOF.md`](PROOF.md) | **Zero-Float Verifier:** [`verify.py`](verify.py) (`.venv/bin/python -B -W error -u`: `ALL CHECKS PASSED!`, AST-checked zero floats / zero `ast.Div`).
- **Main Result (Theorem 1 — AFFIRMATIVE):** Every general resolution derivation of a clause $C$ from $\Gamma$ with $n \ge 0$ inferences compiles in deterministic polynomial time into a **strict s-linear resolution** derivation of a subclause $C' \subseteq C$ from $\Gamma^{*y}$ with **$O(n^3)$ inferences** ($\le n^3 + 5n^2 + n + 1$ for refutations $C = \emptyset$, and $\le 2n^3 + 9n^2 + 4n + 1$ for arbitrary non-empty $C$, independent of $|C|$ and $|\Gamma|$), matching Proposition 10's exact cubic exponent!
- **Key Ingredients:** (1) Iterated pruning + modulo-$Y$ unit-subsumption cleanup (Lemma 1); (2) Backward-pruning subsumed chain handling arbitrary non-regular derivations (Lemma 2); (3) Self-blocking-free peeling of weakened targets $M_0$ (Lemma 3); (4) Pure-input **Dual-Literal Pivot Pump** assembling $M_0 \cup Y_{\mathrm{cur}}$ from $\{y\}$ using only input clauses of $\Gamma^{*y}$ (Lemma 4).
- **Corollaries:** (1) Exact s-linear analogue of Buss–Johannsen Theorem 12 (s-linear is closed under restrictions $\iff$ s-linear p-simulates general resolution); (2) s-linear resolution **strictly effectively p-simulates** general resolution via $\Gamma \mapsto \Gamma^{*y}$ (yielding $(\mathrm{Peb}_{G_n}[\lor_2])^{*y}$ as linear/polynomial-size strict s-linear refutations and black-box NP-hardness of weak automatability via Pitassi–Santhanam 2010 + Atserias–Müller 2020).

## Scout Findings (Historical Context, `scout-1`, `2026-12-12T23:55Z`)
- Full findings in [`notes/probe-summary.md`](notes/probe-summary.md); zero-float probe [`notes/probe_s_lrpd.py`](notes/probe_s_lrpd.py) (which motivated Step 0 on $(\Gamma_1)^{*y}$ and revealed the literal-weakening mechanism $(a \vee y) + (D \vee \bar{y}) \to D \vee a$ at width 5 that unlocked the general simulation!).
