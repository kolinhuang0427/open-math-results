---
source: "arXiv:1611.05672v5 (cs.LO, v1 2016-11-17, v5 2017-08-14; LMCS 13(3:9)2017, doi:10.23638/LMCS-13(3:9)2017; FSCD 2016, doi:10.4230/LIPIcs.FSCD.2016.19; Andrej Dudenhefner, Moritz Martens, Jakob Rehof)"
status: reported
owner: attack-2
attack_start_utc: "2026-12-22T00:42:21Z"
updated: "2026-12-22T02:05:39Z"
identifiers:
  - "arXiv:1611.05672v5"
  - "doi:10.23638/LMCS-13(3:9)2017"
  - "doi:10.4230/LIPIcs.FSCD.2016.19"
  - "doi:10.48550/arXiv.1611.05672"
  - "doi:10.17877/de290r-20108"
---

# Target: Decidability & Rank-1 `NEXPTIME` Upper Bound for Algebraic Intersection Type Unification (Dudenhefner–Martens–Rehof, *FSCD 2016* / *LMCS 2017*)

- **Primary source:** Andrej Dudenhefner, Moritz Martens, and Jakob Rehof, *"The Algebraic Intersection Type Unification Problem"*, `arXiv:1611.05672v5` (`cs.LO`, v1 `2016-11-17`, v5 `2017-08-14`; no `Comments:` field in arXiv metatable; `Journal-ref:` *"Logical Methods in Computer Science, Volume 13, Issue 3 (August 15, 2017) lmcs:2543"*; `doi:10.23638/LMCS-13(3:9)2017`; conference version *"The Intersection Type Unification Problem"*, *FSCD 2016*, `doi:10.4230/LIPIcs.FSCD.2016.19`).
- **Location:** `paperFSCD16_LMCS_final.tex` (extracted from `arXiv:1611.05672.src`), `\begin{abstract}` (L203), Section 6 *On Decidability of Rank 1 Unification* (`sec:rank1`, L1165–1258), and Section 7 *Conclusion and future work* (`sec:conclusion`, L1260–1267, conjecturing an `NEXPTIME` upper bound for rank-1 unification); rank-1 decidability is conjectured as Conjecture 7 (p. 76) in Andrej Dudenhefner's 2019 TU Dortmund PhD thesis (`doi:10.17877/de290r-20108`).
- **Age:** **10.09 yrs** from `v1` (`2016-11-17`).

## Verbatim Statements (`paperFSCD16_LMCS_final.tex`)

Primary conjecture (`sec:conclusion`, L1266–1267):
```latex
We conjecture an \textsc{NExptime}-upper bound for rank 1 restricted unification, in which variables are substituted by intersections of simple types. Since organized rank 1 subtyping corresponds to set inclusion, one can reduce a rank 1 unification problem to satisfiability of set constraints with projections~\cite{CharatonikP94} in finite sets. Unfortunately, 
standard set constraint interpretations may contain infinite sets, which is why this approach needs further investigation.
```

Related main open problem (`\begin{abstract}`, L203; `sec:rank1`, L1172–1173):
```latex
It is unknown and remains open whether the algebraic intersection type unification problem is decidable.
```
```latex
In this section we sketch the reduction of rank 1 unification to set constraints with projections in finite sets with cardinalities. 
Unfortunately, only the complexity of set constraints with projections in infinite sets is known to be \textsc{NExptime}~\cite{CharatonikP94} and complexity in finite sets is unknown.
```

## Exact Target Scope

- **Primary target (self-contained conjecture):** Prove or disprove the `NEXPTIME` upper bound (or exact complexity/decidability) for **rank-1 algebraic intersection type unification** (under BCD subtyping with constants $\mathcal{C}$ and $\omega$, Definition `\ref{def:subtyping}` L411–419, where each variable is mapped by a substitution $S$ to a possibly empty intersection of simple types, L1170). Recall rank-1 unification is already proved `EXPTIME`-hard (`cor:codomain-restriction`, L1038–1041).
- **Companion / broader question (distinct prior art):** Decidability of unrestricted-rank algebraic intersection type unification (`\begin{abstract}` L203, `sec:conclusion` L1264) was recently proved in Lean `v4.34.0` with a non-elementary tower bound by Yichen Xu and Claude Opus 5.5 (`https://github.com/Linyxus/intersection-unification`, 2026-10-04, commit `5dcee2cbe8ff`; open signature with $\omega$), which does not settle rank-1 decidability, `NEXPTIME`, closed signatures, or $\omega$-free variants.
- **Explicit non-claims:** Variants with union/negation/recursive types or alternative subtyping theories (`BDS13`) are outside this target.

## Gate 1 Novelty Receipt (`2026-12-21T16:59Z`–`17:08Z`)

- Local repo collision check (`ls targets | grep 1611.05672`): none.
- `tools/novelty_grep.py "1611.05672"` → `0` lines across `337` files.
- `tools/isitsolved_watch.py query "1611.05672"` → `counts={}`.
- `tools/arxiv_fetch.py abs 1611.05672`: `v1` `2016-11-17`, `v5` `2017-08-14`, `Journal-ref: LMCS 13(3:9)2017`, no `Comments:`.
- **Semantic Scholar (`ARXIV:1611.05672/citations`):** `200`, **`5/5 next=None`** (`1811.10815`, `1803.09660` ×2, Church intersection types 2019, *Fast Verified BCD Subtyping* 2018 — none solve rank-1 or general unification).
- **OpenCitations (`OCv2` `doi:10.23638/LMCS-13(3:9)2017`):** `200`, **`2/2`** (subset of S2).
- **DataCite API (`api.datacite.org/dois`):** `"1611.05672"` → `0`; `"intersection type unification"` → `3` (self + `10.4230/lipics.fscd.2016.19` + Dudenhefner thesis `10.17877/de290r-20108`).
- **Zenodo API (`zenodo.org/api/records`):** `"1611.05672"` → `0`; `"intersection type unification"` → `0`.
- **GitHub API (`search/issues`):** `1611.05672` → `0`.
- **`search_web`:** confirms `EXPTIME`-hardness and open decidability / rank-1 `NEXPTIME` conjecture; no follow-up resolution surfaced.
- **Residuals for Step-0 / Gate 2:** Check `10.17877/de290r-20108` (Dudenhefner PhD thesis, TU Dortmund) and `FSCD 2016` DOI (`10.4230/LIPIcs.FSCD.2016.19`) citers via S2/OCv2; retry arXiv keyword query (timed out once).

## Settlement Summary (`2026-12-22T01:29:53Z`, `@attack-2`)

- **Verdict:** **PROVED (`NEXPTIME` upper bound & decidability)** — completely settles the primary verbatim `NEXPTIME` conjecture of `paperFSCD16_LMCS_final.tex` Section 7 (`sec:conclusion`, L1266–1267) and the rank-1 decidability conjecture of Dudenhefner's 2019 PhD thesis (`doi:10.17877/de290r-20108`, Conjecture 7, p. 76):
  - **Main Theorem (`PROOF.md` §§2–5):** Rank-1 algebraic intersection type satisfiability and unification under BCD subtyping (arbitrary-rank input $\mathcal{C}$ of syntax-tree size $n$, rank-1 substitutions $S : \mathbb{V} \to \mathbb{T}_1$) are **decidable and lie in $\mathrm{NTIME}(2^{O(n^3)}) \subseteq \mathrm{NEXPTIME}$** (simultaneously covering open infinite constant signature via Lemma 1 single-fresh-atom sufficiency, closed fixed signature $\mathbb{C}_{\mathrm{in}}$, and the $\omega$-free fragment). Combined with `cor:codomain-restriction` (L1038–1041), rank-1 unification/satisfiability is `EXPTIME`-hard and in `NEXPTIME`.
  - **Core architecture:** (1) Exact $O(n^4 \log n)$-time / $m \le 2n^3 + 5n$-variable Stage-1 reduction (`U_S/L_S` simple-type bounds + memoized `Decompose`, bypassing the exponential normalization blow-up of Example 1 / L1179) establishing that BCD rank-1 unification emits **strictly right-only (`tgt`-only) projections** `(C5R)` alongside `(C0)–(C7)`; (2) Right-Spine Separation & Shortening (Theorem 2): $S_{\mathrm{safe}} = S \setminus R(T_1)$ is closed under `(C5R)` witnesses and admits an acyclic escape rank, while the right-spine forest $R(T_1)$ compresses around $\le 2^m + 3m$ pinned vertices to $|W| \le (2^m + 3m)(2^m + 1) + 2^m + |\mathcal{A}| = O(4^m)$, yielding a single-exponential Right-Spine Certificate $\Pi$ verifiable in deterministic $2^{O(m)} = 2^{O(n^3)}$ time with collision-safe Phase 1 + Phase 2 finite-solution reconstruction.
  - **Explicit non-claims & prior-art distinction:** Unrestricted-rank BCD unification decidability (`\begin{abstract}` L203, `sec:conclusion` L1264) was proved in Lean `v4.34.0` with a non-elementary tower bound in `https://github.com/Linyxus/intersection-unification` (Yichen Xu & Claude Opus 5.5, 2026-10-04, commit `5dcee2cbe8ff`, open signature with $\omega$, without settling rank-1, `NEXPTIME`, closed signatures, or $\omega$-free) and is outside our claimed scope; the exact complexity gap between `EXPTIME` and `NEXPTIME`, alternative subtyping theories (`BDS13`), and two-sided (`src` + `tgt`) finite set constraints with $|\alpha|=1$ remain outside scope.
- **Files:** [`PROOF.md`](PROOF.md), [`verify.py`](verify.py) (`.venv/bin/python -B -W error -u verify.py` exit `0`, `0.53s`, `AST_BAD: []`, Suites 1–4 `ALL SUITES PASS`), [`notes/lit-step0-duden-lit.md`](notes/lit-step0-duden-lit.md) (Step-0 synonym-shift & bibliography check `CLEAR w/ CAVEAT`; 20/20 DOIs HTTP `200`; disclosed access residuals: paywalled CP10 *JACM*/CP94 *FOCS*/CT02 *RTA*/GTT99 *IC* PDFs unread, OA `/works?search=` & 13/22 S2 author `429`, DBLP API empty body).
