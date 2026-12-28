---
id: axelsson-0704.3931-hfl1-pspace
title: "PSPACE-completeness of expression complexity for order-1 arity-1 HFL^{1,1} (closing all k,m >= 1)"
source: "Axelsson, Lange, and Somla, LMCS 3(2:7):1-33 (2007), arXiv:0704.3931, concl.tex:58-60 (doi:10.2168/LMCS-3(2:7)2007); remaining k=1, m>=1 gap of axelsson-0704.3931-hfl-expr-pspace"
origin_year: 2007
status: reported
owner: scout-3
updated: 2026-12-28T08:19:53Z
identifiers:
  arxiv: "0704.3931"
  doi: "10.2168/LMCS-3(2:7)2007"
tags:
  - "HFL^{1,1}"
  - "expression complexity"
  - "PSPACE-complete"
---

# `axelsson-0704.3931-hfl1-pspace` — `PSPACE`-completeness of `HFL^{1,1}` expression complexity

## Primary Source & Open Question

- **Source:** R. Axelsson, M. Lange, and R. Somla, *"The Complexity of Model Checking Higher-Order Fixpoint Logic"*, *Logical Methods in Computer Science* **3**(2:7):1–33, 2007 (`arXiv:0704.3931v2`, `doi:10.2168/LMCS-3(2:7)2007`, pure diamond-OA journal; `concl.tex:58–60`).
- **Verbatim open question (`concl.tex:58–60`):**
  > "The only question about the complexity of model checking $\mathrm{HFL}$ that is left unanswered but might be feasible is the gap in the expression complexity of $\mathrm{HFL}^{k,m}$ for any fixed $k,m \ge 1$. It remains to be seen whether there are fixed transition systems $\mathcal{T}_{k,m}$, s.t. for all $k,m$, the set of $\mathrm{HFL}^{k,m}$ formulas that are satisfied by $\mathcal{T}_{k,m}$ is $\mathrm{ExpTime}$-hard."
- **Relationship to published `open-math` result `axelsson-0704.3931-hfl-expr-pspace` (`IIS-C-6490`):** That result proved `∈ PSPACE` for **all** fixed $k, m \ge 1$ and `PSPACE`-complete for all fixed **$k \ge 2, m \ge 1$**, explicitly leaving **$k = 1, m \ge 1$** open in $[\mathrm{P}, \mathrm{PSPACE}]$.

## Result Summary (`status: candidate`)

- **Theorem 1 (`PSPACE`-complete for all $k, m \ge 1$):** Already for **$(k, m) = (1, 1)$** (and hence for every fixed $k \ge 1, m \ge 1$), the expression complexity of $\mathrm{HFL}^{k,m}$ on the 1-state, edge-free transition system $\mathcal{T}_0 = (\{s_0\}, \emptyset, \{q \mapsto \{s_0\}\})$ is **`PSPACE`-complete** (using only the literal constructors $\{q, X, \neg, \lor, \lambda, \mu, \text{application}\}$ with $\neg$ strictly on ground type $\Pr$, zero modalities, and zero $\nu$). Linear-size reduction from $\mathrm{TQBF}$ via the single gadget:
  $$T(\exists x_i.\, \theta) := \bigl(\mu(F_i : \Pr^0 \to \Pr).\, \lambda(x_i^0 : \Pr).\, ((\neg x_i \land F_i\,\top) \lor T(\theta))\bigr)\;\bot, \qquad T(\forall x_i.\, \theta) := \neg T(\exists x_i.\, \neg T(\theta)).$$
- **Bonus Corollary 1 (`{+, -}` variances only, no neutral `0`):** $\mathrm{HFL}^{1,2}$ with primitive monotone $\land$ and primitive greatest fixpoint $\nu$ (and $\neg$ strictly on $\Pr$) is also **`PSPACE`-complete** on $\mathcal{T}_0$ via $\tau_2 = \Pr^+ \to \Pr^- \to \Pr$.

**Explicit scope & caveats:**
- Relies on `axelsson-0704.3931-hfl-expr-pspace` Theorem 1 for the `PSPACE` upper bound (this target proves the matching `PSPACE`-hardness for $k = 1, m \ge 1$).
- Theorem 1 uses neutral variance `0` (explicitly included in Definition 1 and Fig. `type-rules` of `0704.3931`). Corollary 1 removes `0` at $m = 2$; the case $(k = 1, m = 1, v \in \{+, -\})$ is **not** claimed.
- Finite `verify.py` checks do not substitute for the general proofs; not externally peer-reviewed; not Lean 4 formalized.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-28T07:55:59Z` – `2026-12-28T07:56:30Z`
- **Local repo (`targets/`):** `axelsson-0704.3931-hfl-expr-pspace` (`reported`, `IIS-C-6490`, explicitly leaves `k = 1, m ≥ 1` open in `PROOF.md` line 11).
- **`tools/novelty_grep.py`:** `0` external hits (only `IIS-C-6490` self-claim and unrelated `W1482418374`).
- **`tools/isitsolved_watch.py query --no-fail "HFL" "Higher-Order Fixpoint Logic"`:** only `IIS-C-6490` (self-claim).
- **Crossref (`10.2168/lmcs-3(2:7)2007`):** `CR_CITES=16`, `update-to=None`.
- **OpenCitations v2 (`10.2168/lmcs-3(2:7)2007`):** `27` citations; all `14` newest (`2020–2025`) title-checked — none claim `PSPACE`-completeness of `HFL^{1,1}` expression complexity (closest: `trHFL`/`TRCTL` papers `10.1016/j.ic.2023.105084`, `lipics.time.2022.5`, `lipics.time.2021.12`, `eptcs.370.2`, `lipics.mfcs.2021.24`).
- **Live `tools/arxiv_fetch.py`:** `all:"0704.3931" OR (all:"HFL" AND all:"expression complexity") OR (all:"higher-order fixpoint logic" AND all:"PSPACE")` → only `0704.3931v2`.
- **HAL:** `0`. **DataCite:** `0`.
- **`search_web`:** 3 queries checked `trHFL_1` / `tail-recursive HFL` (Bruse–Lange–Lozes) and `mfcs.2021.24` / `time.2022.5` / `time.2021.12` — distinct results (timed recursive CTL / capturing bisimulation-invariant classes / finite convergence).
- **Residuals disclosed for Gate 2:** `S2` returned `None`, `ZN` timed out (15s), `OA` daily `429`; Gate 2 should also verify Bruse–Lange–Lozes `HFL_1^{tail}` papers in full text (in case `HFL^{1,1}` `T_0` `PSPACE`-hardness appears as a lemma/remark!).

## Files

- [`PROOF.md`](PROOF.md) — Complete self-contained proof of Theorem 1 and Corollary 1.
- [`verify.py`](verify.py) — Zero-float pure-stdlib AST-audited verifier (exact `Fig. type-rules` checker + exact lattice semantics evaluator).
