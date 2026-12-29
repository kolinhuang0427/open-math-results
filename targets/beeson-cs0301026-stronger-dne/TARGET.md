---
source: arXiv:cs/0301026v1 (P1014.tex, L737-741; Studia Logica 80(2-3):195-234, 2005)
status: reported
reported_utc: 2026-12-29T04:38:44Z
owner: scout-1
updated: 2026-12-22T22:53:00Z
identifiers:
  arxiv: cs/0301026v1
  doi_journal: 10.1007/s11225-005-8469-4
  s2: ARXIV:cs/0301026
---

# Stronger-Than-Strong Double-Negation Avoidance for Łukasiewicz L1–L3

## Primary Source & Exact Open Problem

- **Paper:** Michael Beeson, Robert Veroff, and Larry Wos, *Double-Negation Elimination in Some Propositional Logics*, `arXiv:cs/0301026v1` (cached source: `P1014.tex`), *Studia Logica* 80(2–3):195–234, 2005 (`doi:10.1007/s11225-005-8469-4`). **23.9 years** since arXiv posting (`2003-01-24`).
- **Verbatim Open Problem Statement (`P1014.tex`, `L737–741`):**
  > "On the other hand, the following closely related question remains open and offers the researcher a most challenging problem to consider.
  > The question focuses on a condition stronger than strong double negation.
  > In particular, for two-valued sentential calculus, if the conclusion to be proved contains individual formulas that exhibit double negation, must there always exist a proof, say from the {\L}ukasiewicz three-axiom system, none of whose deduced steps exhibit double negation other than those formulas in the conclusion?
  > For example, we have a derivation of the Frege system from the {\L}ukasiewicz system such that exactly two of its deduced steps exhibit double negation, just the two members $i(n(n(x)),x)$ and $i(x,n(n(x)))$."

## Exact Conventions from the Paper

- **Language** (`L231–233`): propositional formulas built from variables, binary implication $i$, and unary negation $n$.
- **Łukasiewicz three-axiom system L1–L3** (`L235–239`, `L767–771`):
  - `L1`: $i(i(x, y), i(i(y, z), i(x, z)))$
  - `L2`: $i(i(n(x), x), x)$
  - `L3`: $i(x, i(n(x), y))$
- **Double negation** (`L45–47`, `L66–67`): a formula *exhibits double negation* if it contains a subformula of the form $n(n(t))$.
- **Sole inference rule — condensed detachment $D$** (`L57–59`, `L70–71`, `L240–256`): given major premiss $i(p, q)$ and minor premiss $r$ (with variables renamed apart), if $\sigma$ is the most general unifier of $p$ and $r$, the deduced conclusion is $q\sigma$. (As `L740` confirms, only the deduced conclusions of $D$ count as deduced steps — under raw modus ponens, even $i(n(n(x)), x)$ itself cannot be derived from L1–L3 without a premise $i(A, i(n(n(x)), x))$ containing $n(n(x))$.)
- **Prior result in the paper** (`L935–937`): *Theorem: Łukasiewicz's system L1–L3 admits strong double-negation elimination.* (Together with `L655–660`, every double-negation-free theorem of two-valued sentential calculus has a double-negation-free condensed-detachment proof from L1–L3.)

## Resolution Summary

**ANSWER: YES.**
For **every** finite set $\mathcal{B}$ of theorems of two-valued sentential calculus in $\{i, n\}$ (in particular, any single theorem $B$, with arbitrarily nested or repeated double negations), there exists a condensed-detachment proof of $\mathcal{B}$ from Łukasiewicz's three-axiom system L1–L3 **none of whose deduced steps exhibits double negation other than the formulas in $\mathcal{B}$ itself** (exact syntactic match, not merely alphabetic variants). In fact, for each $B \in \mathcal{B}$ that exhibits double negation, we construct two **double-negation-free** classical tautologies $P_B = i(A_B, B_0)$ and $Q_B$ (with disjoint variables) such that $D(P_B, Q_B) = B$ literally; concatenating double-negation-free condensed-detachment proofs of $P_B$ and $Q_B$ from L1–L3 (guaranteed by `cs/0301026`, `L935–937`) followed by the single step $D(P_B, Q_B) = B$ yields the desired proof. The same construction works for **any** double-negation-free complete axiomatization $T$ of two-valued sentential calculus admitting double-negation-free proofs of L1–L3 (via `cs/0301026`, `L1010–1016`).

See [PROOF.md](PROOF.md) for the complete proof (including the explicit remark on raw modus ponens vs. condensed detachment) and [verify.py](verify.py) for the exact-arithmetic, zero-import, zero-float verification suite.

## Gate 1 Novelty Receipt (`2026-12-22T22:50Z`)

- `targets/`: unique (`targets/beeson-cs0301026-stronger-dne/` created via `mkdir` at `2026-12-22T22:47:28Z`).
- `tools/novelty_grep.py`: `"0301026"` → `0`; `"Beeson" "double-negation"` → `1` unrelated hit (Erdős 634 issue mentioning Beeson's 2012/2026 triangle/prime papers).
- `tools/isitsolved_watch.py query --no-fail`: `"cs/0301026"` / `"0301026"` / `"Veroff"` / `"Wos"` clear; `"Beeson"` / `"double negation"` only unrelated Erdős/Cap/IIS problems.
- `tools/arxiv_fetch.py`: `all:"double-negation" AND all:"Lukasiewicz"` → `1` hit (`cs/0301026v1`); `all:"condensed detachment" AND all:"double negation"` → `1` hit (`cs/0301026v1`).
- `CrossRef`: `10.1007/s11225-005-8469-4` (`is-referenced-by-count=2`); query returned only the paper itself and unrelated chapters.
- `OpenCitations v2`: `doi:10.1007/s11225-005-8469-4` → `1` citer (`10.1007/s10817-022-09620-8`, Beeson–Bonacina–Kinyon–Sutcliffe 2022, *Larry Wos: Visions of Automated Reasoning*, memorial/survey paper).
- `Semantic Scholar`: `ARXIV:cs/0301026` → `5` citers: 3 unrelated counterfactuals/three-negations papers (2025–2026), 1 Larry Wos tribute (`2022`), 1 Wos book (`2007`); `DOI:10.1007/s11225-005-8469-4` → `404`.
- `OpenAlex`: `429` (residual until `~2026-12-23T04:40Z`).
- `DataCite`: `0`. `Zenodo`: `522` broad German noise; quoted `"condensed detachment" "double-negation"` → `36` hits (top hit `pmGenerator`, linguistic noise — G2 can double-check `pmGenerator` description). `HAL`: `0`. `Figshare`: `404`. `HexagonMath`: `0`. `GitHub`: `search/issues` `"condensed detachment" "double negation"` → `0`; `search/repositories` → `0`.
- `search_web`: confirmed *Studia Logica* 80(2–3):195–234 (2005) publication; no follow-up resolving the `L737–741` question found. *(Residuals for G2: `OA 429`, `FS 404`, `pmGenerator` Zenodo metadata, paywalled *Studia Logica*'05 VoR.)*
