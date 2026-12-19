---
source: "Oliver Kullmann and João Marques-Silva, Computing maximal autarkies with few and simple oracle queries (arXiv:1505.02371v2, 2015-08-02; SAT 2015 LNCS 9340:138–155, DOI 10.1007/978-3-319-24318-4_11), §7 Conjecture que:storac (Conjecture 33, L2155–2157)"
status: reported
owner: c-sc-4
updated: 2026-12-17T08:35:00Z
identifiers:
  - "que:storac"
  - "arXiv:1505.02371"
  - "1505.02371"
  - "10.1007/978-3-319-24318-4_11"
  - "maximal autarky"
  - "SAT oracle"
  - "Kullmann"
  - "Marques-Silva"
---

# Proof of Conjecture `que:storac` ($\Omega(\log_2 n)$ — in fact $(1 - o(1))\log_2 n$ — Calls to $\mathcal{O}_1$, Unless $\mathrm{PH} = \Sigma_3^p$)

## Exact Statement (Primary Source)

From `tools/.arxiv_cache/eprint/1505.02371/main.tex` (`arXiv:1505.02371v2`, Oliver Kullmann and João Marques-Silva, *"Computing maximal autarkies with few and simple oracle queries"*, 2015-08-02; *SAT 2015*, LNCS 9340:138–155, `10.1007/978-3-319-24318-4_11`):

- **Conjecture `que:storac` / Conjecture 33 (L2155–2157):**
  > `\begin{conjecture}\label{que:storac}`
  > `  The computation of a maximal autarky for input $F \in \Cls$, when using a SAT oracle $\oracleo$, in general needs $\Omega(\log_2(n(F)))$ many calls; possibly one can even show that for every (deterministic) algorithm there exists an instance needing at least $\log_2(n(F))$ many calls.`
  > `\end{conjecture}`

- **Oracle $\mathcal{O}_1$ (§3, L1895):**
  > `For a \textbf{(standard) SAT oracle} $\bmm{\oracleo}: \Cls \ra \set{0} \cup (\set{1} \times \Pass)$, the SAT solver also returns a satisfying assignment, and then also a non-trivial autarky can be returned in case of non-leanness.`
  (An algorithm must succeed regardless of which valid satisfying assignment $\mathcal{O}_1$ returns on each satisfiable query, and otherwise runs in polynomial time, L1895: *"while otherwise the computations are in polynomial time"*.)

- **Upper bound (`def:algoAbs`, `lem:corrbs`, L2019–2036):** $\mathcal{A}_{\mathrm{bs}}$ computes a maximal autarky of $F \in \mathcal{CLS}$ using at most $\lceil \log_2 n(F) \rceil$ calls to $\mathcal{O}_1$ (for $n(F) > 0$, or $\lceil \log_2(n(F) + 1) \rceil$ including $n(F) = 1$, via CNF cardinality constraints).

## Resolution Summary

**TRUE (for Clause 1, asymptotically tight to factor $(1 - o(1))$, under the standard assumption $\mathrm{PH} \neq \Sigma_3^p$; note any unconditional $\Omega(\log n)$ bound implies $\mathrm{P} \neq \mathrm{NP}$).**

For every constant $\varepsilon \in (0, 1)$, if a deterministic polynomial-time algorithm $A^{\mathcal{O}_1}$ computes a maximal autarky of every $F \in \mathcal{CLS}$ using at most $(1 - \varepsilon)\log_2 n(F)$ adaptive calls to an adversarial witness SAT oracle $\mathcal{O}_1$ on all sufficiently large $n(F)$, then $\mathrm{coNP} \subseteq \mathrm{NP}/\mathrm{poly}$, and hence $\mathrm{PH} = \Sigma_3^p$ (Yap 1983). Equivalently, unless $\mathrm{PH} = \Sigma_3^p$, for every deterministic poly-time $\mathcal{O}_1$-algorithm and every $\varepsilon > 0$, there are infinitely many $n$ with worst-case query count $q(n) > (1 - \varepsilon)\log_2 n$ (settling $\Omega(\log_2 n(F))$ and matching $\mathcal{A}_{\mathrm{bs}}$'s $\lceil \log_2 n(F) \rceil$ upper bound up to $(1 - o(1))$).

The completely self-contained proof combines three short elementary lemmas (reproving inline the polynomial-level analogues of classic bounded-query/hierarchy-collapse results of Wagner 1990, Buss–Hay 1991, Beigel 1991, Kadin 1988, Chang–Kadin 1996, and Yap 1983):
1. **Lemma 1 (Witness-to-Decision Collapse):** $P^{\mathcal{O}_1[Q]} \subseteq P^{\mathrm{NP}[Q+1]}$ for any Boolean function computed identically across all valid functional witness oracles $\mathcal{O}_1$, via lex-max valid-witness bitstring binary search (with repeated-query consistency).
2. **Lemma 2 (Nested-Path Reduction):** $P^{\mathrm{NP}[R]} \subseteq \mathrm{coBL}_{2^R}$ (uniformly in $\mathrm{poly}(\ell)$ time whenever $2^R = \mathrm{poly}(\ell)$), via lex-max satisfiable query-tree paths.
3. **Lemma 3 (Polynomial-Level Kadin Collapse):** $\mathrm{BL}_m \le_m^p \mathrm{coBL}_m$ on length-$\ell$ tuples for $m = \ell^C$ implies $\mathrm{coNP} \subseteq \mathrm{NP}/\mathrm{poly}$ (and hence $\mathrm{PH} = \Sigma_3^p$ by Yap 1983, proved inline in 3 lines).

**Exclusions:** Does not establish the stronger Clause 2 exact additive threshold $q(n) \ge \log_2 n(F)$ (leaves open the $o(\log_2 n(F))$ additive gap between $(1 - \varepsilon)\log_2 n(F)$ and $\log_2 n(F)$), does not cover unbounded-time deterministic algorithms, does not establish an almost-everywhere ($\forall^\infty n$) lower bound from worst-case assumptions alone (gives $\exists^\infty n$ for every $\varepsilon > 0$), and does not address $\mathcal{O}_0$, $\mathcal{O}_{01}$, or restricted-input questions (`que:main`, `que:perfdiff`, `que:leancomp`).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-17T08:19:19Z`
- **Local repo (`targets/`, `RESULTS.md`):** `0` targets cover `1505.02371` / `que:storac`.
- **`tools/novelty_grep.py`:** `0` hits across `946` files (`1505.02371`, `que:storac`, `maximal autarkies`).
- **`tools/isitsolved_watch.py query`:** `counts={}` for `1505.02371`, `maximal autarky`, and `que:storac`.
- **`watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json`:** `0` autarky/`storac` hits (only general `BooleanHierarchy/Kadin.lean` & `Sparse/Kadin.lean` for constant-$k$ Kadin 1988, which we reprove self-contained for polynomial $m = \ell^C$).
- **arXiv / Crossref / ECCC / web:** `arXiv:1505.02371` latest version is `v2` (`2015-08-02`, *SAT 2015* `10.1007/978-3-319-24318-4_11`, Crossref `is-referenced-by-count: 10`). `ECCC TR14-031` PDF downloaded and scanned (`0` autarky/`log n` lower-bound hits). `google_search` (`8` queries) found no prior proof of `que:storac` (note `OC` endpoint returned empty body; flag Gate 2 to resolve the `10` Crossref citers via `OC`/web + check `gh` search on `cslib-frontier` since `gh` reset `#984`).
- **Not covered:** OpenAlex/S2 (daily budget/429), paywalled Springer *SAT 2015* PDF (verified verbatim against `arXiv:1505.02371v2` LaTeX), and `10` Crossref citers of `10.1007/978-3-319-24318-4_11` (for Gate 2).
