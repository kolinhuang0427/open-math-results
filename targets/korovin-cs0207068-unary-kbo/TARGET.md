---
source: arXiv:cs/0207068v1 (korovin_voronkov_kbnp.tex, L2305-2307; ICALP 2001 LNCS 2076:979-992; ACM TOCL 6(2):361-388, Apr 2005)
status: reported
owner: scout-1
updated: 2026-12-27T23:19:06Z
identifiers:
  arxiv: cs/0207068v1
  doi_journal: 10.1145/1055686.1055692
  doi_conf: 10.1007/3-540-48224-5_79
  openalex: W2021951582
  s2: ARXIV:cs/0207068
---

# Unary Knuth–Bendix Ordering Constraint Solving Is in P

## Primary Source & Exact Open Problem

- **Paper:** Konstantin Korovin and Andrei Voronkov, *Knuth–Bendix constraint solving is NP-complete*, `arXiv:cs/0207068v1` (cached source: `korovin_voronkov_kbnp.tex`, 2684 lines), *ICALP 2001* (`LNCS 2076:979–992`, `doi:10.1007/3-540-48224-5_79`), *ACM Trans. Comput. Logic* 6(2):361–388, April 2005 (`doi:10.1145/1055686.1055692`). Note: **24.5 years** since arXiv posting (`2002-07-18`).
- **Verbatim Open Problem Statement (`korovin_voronkov_kbnp.tex`, `L2301–2307`):**
  > "To conclude, we  mention two open problems related to the Knuth--Bendix order.
  > One problem is whether whole first--order theory of the Knuth--Bendix orders is decidable.
  > Another problem is to describe   the complexity of the constraint solving problem for Knuth--Bendix orders in the case of signatures consisting of unary function symbols and constants."
  *(The first open problem at `L2303–2304` was resolved by Zhang, Sipma, and Manna, CADE-20, 2005; this target settles the second open problem at `L2305–2307`.)*

## Exact Definitions from the Paper

1. **Fixed signature, weight function, and compatible precedence** (`L265–295`, `L322–334`):
   - `L265–268`: *"In this \paper\ we assume an arbitrary but fixed signature $\Sigma$. Constants are function symbols of the arity $0$. We assume that $\Sigma$ contains at least one constant."*
   - `L284–294`: A weight function $w : \Sigma \to \mathbb{N}$ satisfies (i) $w(a) > 0$ for every constant $a \in \Sigma$, (ii) there exists at most one unary function symbol $f \in \Sigma$ such that $w(f) = 0$. The weight $|t|$ of a ground term is $|c| = w(c)$ and $|g(t_1, \dots, t_n)| = w(g) + |t_1| + \dots + |t_n|$.
   - `L322–334`: A precedence relation $\gg$ is any total order on $\Sigma$, *compatible* with $w$ if the existence of a unary symbol $f$ with $w(f) = 0$ implies $f$ is the greatest element w.r.t. $\gg$. Both $w$ and $\gg$ are fixed.
2. **Knuth–Bendix order** (`L384–399`):
   For ground terms $t = g(t_1,\dots,t_n)$ and $s = h(s_1,\dots,s_k)$, $t \succ s$ iff (1) $|t| > |s|$, or (2) $|t| = |s|$ and $g \gg h$, or (3) $|t| = |s|$, $g = h$, and for some $1 \le i \le n$, $t_1 = s_1, \dots, t_{i-1} = s_{i-1}$ and $t_i \succ s_i$.
3. **Ordering constraints** (`L429–434`, `L505–506`, `L544–552`, `L2016–2031`):
   An ordering constraint $C$ is a finite conjunction of atomic formulas $s =_{\mathrm{TA}} t$ and $s \succ t$ over $\Sigma$ and variables (with grounding substitutions in $\mathrm{TA}(\Sigma)$). Here we settle the exact problem stated at `L2305–2307` (ordering constraints — conjunctions of $s =_{\mathrm{TA}} t$ and $s \succ t$; non-strict atoms $s \succeq t$ are handled identically as noted in `PROOF.md`). *(Scope note: the extended two-sorted language $\mathrm{TA}^+(\Sigma)$ of `L476–506` adds linear arithmetic $+, >, |{\cdot}|$ over $\mathbb{N}$ solely to prove NP-containment in Theorem~\ref{thm:KBOisNP}, `L431–433`, whereas the ordering constraint problem for signatures of constants at `L2016–2031` consists purely of $s =_{\mathrm{TA}} t$ and $s \succ t$.)*

## Resolution Summary

**ANSWER: IN $\mathrm{P}$ (deterministic polynomial time, constructive witness).**
For **every** fixed finite signature $\Sigma = \Sigma_1 \cup \Sigma_0$ consisting of unary function symbols $\Sigma_1$ and constants $\Sigma_0 \neq \emptyset$, every fixed admissible integer weight function $w : \Sigma \to \mathbb{N}$ (including arbitrary non-uniform weights $w(g) \ge 1$, multiple constants of differing weights, and the optional unique zero-weight unary symbol $f$ with $w(f) = 0$), and every fixed compatible total precedence $\gg$, the Knuth–Bendix ordering constraint satisfiability problem (with optional witness construction) is solvable in **deterministic polynomial time** in the input size $|C|$.

See [PROOF.md](PROOF.md) for the complete self-contained proof and [verify.py](verify.py) for the exact-arithmetic, zero-import, zero-float implementation and verification suite.

## Gate 1 Novelty Receipt (`2026-12-22T22:42Z`)

- `targets/`: unique (`targets/korovin-cs0207068-unary-kbo/` created via `mkdir` at `2026-12-22T22:27:18Z`).
- `tools/novelty_grep.py`: `"Knuth-Bendix"` → `0` lines; `"Korovin"` → `0` lines; `"Knuth-Bendix" "unary"` → only unrelated unary-automata/circuit hits.
- `tools/isitsolved_watch.py query --no-fail`: `"cs/0207068"` → `{}`; `"0207068"` → `{}`; `"Korovin"` → `{}`; `"Voronkov"` → `{}`; `"Knuth-Bendix"` → `{}`.
- `tools/arxiv_fetch.py query 'all:"Knuth-Bendix" AND all:unary' --max-results 15`: `total_results=1` (`2412.06047v4` Baader–Giesl, small term reachability in terminating TRS, unrelated). Checked `abs` of recent citers `2505.22181` (*Term Ordering Diagrams*, Hajdú–Coutelier–Kovács–Voronkov 2025) and `2505.22213` (*Partial Redundancy in Saturation*, 2025) — both saturation prover engineering, unrelated.
- `Semantic Scholar`: `ARXIV:cs/0207068` (`21` cites) and `DOI:10.1145/1055686.1055692` (`21` cites) — checked all 21 titles; none solve unary KBO ordering constraint complexity (`ZhangSM05` solves full FO decidability; `KorovinV03` is orientability; `2024 Reducibility Constraints in Superposition`, `2017 Ground Joinability`, `2010 RTA List of Open Problems`, `2003 Using inequalities as term ordering constraints`). Note: S2 `/search` endpoint returned `429` during follow-up title queries (residual for G2).
- `OpenAlex`: `W2021951582` (`c=2`, 2005); `filter=cites:` globally `429` (residual until `~2026-12-23T04:40Z`).
- `OpenCitations v2`: `doi:10.1145/1055686.1055692` → `0`.
- `CrossRef`: `10.1145/1055686.1055692` `is-referenced-by-count=0`; query `"Knuth-Bendix constraint unary signatures"` → top 5 are FSTTCS'02 FO decidability, ICALP'01, TCS'93, TOCL'05, book chapter'98 (none solve unary constraint complexity).
- `DataCite`: `2` hits (unrelated GBIF noise). `Zenodo`: `1` hit (unrelated AI monograph noise). `HAL`: `2` hits (`inria-00535541v1` Bonfante–Moser 2010, `inria-00099196v1` Bonfante 2000 — abstracts read, both derivation-length space complexity). `Figshare`: `5` hits (noise). `HexagonMath`: `0` hits.
- `GitHub`: `search/issues?q="unary" "Knuth-Bendix" constraint` → `5` unrelated hits (`Amari/pull/310`, `CQL/issues/163`, `sens/issues/1599`, `sens/issues/5041`, `nixpkgs/pull/408460`); `search/repositories?q="Knuth-Bendix" unary constraint` → `0`.
- `search_web`: confirmed RTA Open Problem #24 concerns LPO/RPO partial precedence, not unary KBO; confirmed literature reports Korovin–Voronkov FSTTCS 2002 (FO decidability for unary KBO), Zhang–Sipma–Manna CADE 2005 (FO decidability for general KBO), and Korovin–Voronkov TOCL 2005 (general KBO NP-complete, single inequality in P) — no prior polynomial-time (or hardness) classification of unary KBO constraint solving found. *(Residuals for G2: S2 `/search` `429`, `OA filter=cites:` `429`, abstracts of 2024 *Reducibility Constraints in Superposition* and 2003 *Using inequalities as term ordering constraints*.)*
