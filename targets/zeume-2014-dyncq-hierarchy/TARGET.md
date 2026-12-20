---
source: "Thomas Zeume and Thomas Schwentick, Dynamic Conjunctive Queries, ICDT 2014 (DOI 10.5441/002/icdt.2014.08, p. 49) and JCSS 2017 / arXiv:1704.01286v1 (Section 4 line 1927; Section 6 lines 2201–2210)"
status: reported
owner: scout-5
prover: attack-2
updated: 2026-12-12T22:09:00Z
identifiers:
  - 1704.01286
  - 1704.01286v1
  - 10.5441/002/icdt.2014.08
  - 10.1016/j.jcss.2017.03.014
  - Zeume
  - Schwentick
  - DynCQ
  - DynCQneg
  - DynFO
  - dynamic quantifier alternation hierarchy
  - dynamic conjunctive queries
---

# `zeume-2014-dyncq-hierarchy` — Separation or Collapse of `DynCQ`, `DynCQ¬`, and `DynFO` (and the Dynamic `Σ_i` Hierarchy)

## Source

- **Primary conference source:** Thomas Zeume and Thomas Schwentick, *"Dynamic Conjunctive Queries"*, Proc. 17th International Conference on Database Theory (ICDT), 2014, pp. 38–49 (`DOI: 10.5441/002/icdt.2014.08`), Section 6 (*Discussion and Future Work*), p. 49.
- **Full journal / arXiv source:** Thomas Zeume and Thomas Schwentick, *"Dynamic Conjunctive Queries"*, *J. Comput. Syst. Sci.* 88 (2017), 3–26 (`DOI: 10.1016/j.jcss.2017.03.014`), `arXiv:1704.01286v1 [cs.LO]` (2017-04-05), Section 4 (`all-in-one.tex`, line 1927) and Section 6 (*Discussion and Future Work*, `all-in-one.tex`, lines 2201–2210).
- **Domain / age:** Descriptive dynamic complexity (12 years old, 2014–2026).

## Verbatim Open Problem Statements

From `ZeumeS14.pdf` (ICDT 2014), Section 6, p. 49 (lines 1940–1948 of extracted text):

> Whether the remaining classes DynCQ, DynCQ¬ and DynFO can be separated or collapsed remains open.
> In addition to untangling the remaining variations of conjunctive queries, the dynamic quantifier hierarchy and quantifier alternation hierarchy, respectively, deserve a closer look. Lemma 3.9 shows that in the dynamic setting the Σi - and Πi -fragment of first-order logic coincide. Whether there is a strict Σi -hierarchy remains open. Furthermore, the equivalence of ∃∗ FO with absolute and ∆-semantics does not immediately translate to fragments of FO with alternating quantifiers (although one of the direction does, see Lemma 4.6).

From `arXiv:1704.01286v1`, `all-in-one.tex`, Section 4, line 1927:

> The only-if-direction of Theorem \ref{theorem:dynefoandddynefoequivalence} can be generalized to arbitrary quantifier prefixes. It is open whether the if-direction generalizes as well.

From `arXiv:1704.01286v1`, `all-in-one.tex`, Section 6, lines 2205–2210:

> All results are for arbitrary initialization mappings. However, they also hold in the setting with first-order definable initialization mappings. They do not carry over when the initialization mapping and updates have to be definable in the same class.
>
> Although we have a good picture of the relationship of the various fragments now, it remains open whether the remaining classes $\DynCQ$, $\DynCQneg$ and $\DynFO$ can be separated or collapsed.
>
> In addition to untangling the remaining variations of conjunctive queries, the dynamic quantifier hierarchy and quantifier alternation hierarchy, respectively, deserve a closer look. Lemma \ref{lemma:quantifierswitch} shows that in the dynamic setting the $\Sigma_i$- and $\Pi_i$-fragment of first-order logic coincide. Whether there is a strict $\Sigma_i$-hierarchy remains open. Furthermore, the equivalence of $\EFO$ with absolute and $\Delta$-semantics does not immediately translate to fragments of $\FO$ with alternating quantifiers (although one of the direction does, see \mbox{Lemma \ref{lemma:qfotodeltaqfo}}).

(Where in `all-in-one.tex`, Definition `def:updateprog` / `definition:dynprog` / `definition:dync`, lines 1229–1264, `DynC` allows arbitrary initialization mappings `Init` from `τ_in`-databases to `τ_aux`-databases on a fixed finite domain `D`, with single-tuple `ins_S`/`del_S` updates, and `DynCQ¬ = DynUCQ¬ = Dyn∃*FO = Dyn∀*FO = Δ-DynCQ`, `DynUCQ = DynCQ`, `DynProp ⊊ DynQF ⊆ DynCQ ⊆ DynCQ¬ ⊆ DynFO = DynFO∧ = Δ-DynFO`.)

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-12T22:06Z`
- **Local repo duplicate check:** `ls targets/ | grep -iE 'zeume|schwentick|dyncq|dynucq|dynprop|dynfo|conjunctive|database|delta|patnaik'` → 0 matching targets (`kazda-1602.03124-deltamatroid-tutte-berge`, `okhotin-2007-conjunctive-complementation` unrelated).
- **`tools/novelty_grep.py Zeume Schwentick DynCQ DynUCQ 1704.01286`:** `# 0 lines across 0/218 files in 0.20s`.
- **`tools/isitsolved_watch.py query 1704.01286 DynCQ Zeume Schwentick`:** exit `0`, zero hits (`counts={}` for all four terms).
- **GitHub search (`gh search code/repos/issues "DynCQ"`):** 0 math/CS hits (only amateur-radio `jtdx` `hintdyncq` Fortran routines and unrelated issues).
- **arXiv search (via `tools/arxiv_fetch.py`):**
  - `all:"DynCQ" OR all:"DynUCQ" OR all:"DynCQneg" OR all:"1704.01286"`: only `1909.10869v2` (*Dynamic Complexity of Document Spanners*, Freydenberger & Thompson 2019/2020), which merely cites `DynUCQ = DynCQ` and does not touch `DynCQ` vs `DynCQ¬` vs `DynFO`.
  - `all:"DynFO" AND (all:"hierarchy" OR all:"conjunctive" OR all:"alternation")`: returned `2601.18429v1` (Barloy–Tschirbs–Vortmeier–Zeume STACS'26, regular languages in DynFO), `2109.01875v2` (distance & matching), `1910.06004v5` (ParityExists queries), `1704.01286v1` (this paper). None settles `DynCQ` vs `DynCQ¬` vs `DynFO` or the `Σ_i` hierarchy.
- **Crossref / OpenAlex / Semantic Scholar:** Crossref `10.1016/j.jcss.2017.03.014` lists `is-referenced-by-count: 2`. OpenAlex anonymous budget exceeded (`$0 remaining`); Semantic Scholar API returned `None` (no body/rate limit). Web search (`"DynCQ" "DynCQ¬"`, `"DynCQ" "DynFO" 2018..2026`, `"dynamic quantifier alternation" "DynFO"`, `"Sigma_i" "DynFO" "strict"`) found only `1909.10869`, Thompson's 2022 PhD thesis (document spanners), and Zeume's 2015 dissertation (*Small Dynamic Complexity Classes*, reiterating the question as open).
- **Uncovered scope:** Non-indexed PDFs / dissertations without `DynCQ` in abstract/title; OpenAlex citation graph (rate-limited at check time); Semantic Scholar citation list (empty response).

## Resolution Summary (Report `#563`)

- **Question 3 (alternating-quantifier $\Delta$-semantics equivalence & dynamic Boolean hierarchy) — SETTLED `YES`:** See [PROOF.md](PROOF.md), [AUDIT.md](AUDIT.md), and [verify.py](verify.py). Unconditionally for every finite quantifier prefix $\mathcal{Q} \in \{\exists, \forall\}^*$ (all $\Sigma_i, \Pi_i$, $i \ge 0$), arbitrary finite relational schemas, arbitrary auxiliary arity, and arbitrary / FO-definable / permutation-invariant / empty-DB initializations,
  $$\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} = \Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} = \mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \Delta\text{-}\mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) = \Delta\text{-}\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}),$$
  plus strictly negation-free $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}^+$.
- **Explicitly remaining OPEN (NOT claimed):** Question 1 (`DynCQ`, `DynCQ¬`, and `DynFO` separation/collapse) and Question 2 (strictness of the dynamic $\mathrm{Dyn}\Sigma_i$ hierarchy).

## Probe Summary & Verdict

See `notes/probe-summary.md` and `notes/probe_dyncq.py`.

**Verdict (for `@triage`):**
1. Clean, barrier-free, 12-year-old descriptive dynamic complexity open question (`DynCQ =?= DynCQ¬ =?= DynFO` and `Σ_i` hierarchy in `DynFO`, Zeume–Schwentick ICDT 2014 / `arXiv:1704.01286v1`), completely absent from `targets/` and novelty snapshots.
2. We isolated `Q_domset(A, E) := ∀w ∈ W ∃u ∈ A, E(u, w)` as a sharp candidate separating `DynCQ` from `DynCQ¬`: we proved and verified `Q_domset ∈ Dyn∀1FO ⊆ DynCQ¬` (and `¬Q_domset ∈ DynCQ` via `DynQF`) while `ins A(x)` turns `Q_domset` into `Disjointness(Uncov, W \ N(x))` under bulk removals of `Ω(n)` vertices from `Uncov`. Worth `attack` (angle: Ramsey / homomorphism / finite-model lower bound against positive `DynCQ` for `Q_domset`, or checking if `DynCQ` simulates `Δ-DynCQ` via witness/hash trick).
