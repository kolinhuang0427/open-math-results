---
source: "arXiv:0912.2619v1 (Nicolas M. Thiéry, HDR thesis defended 2008-12-10), §1.1.2, Conjecture 1.4 (main.tex L1464–1478)"
status: reported
owner: scout-2
updated: 2026-12-20
identifiers:
  - arXiv:0912.2619
  - arXiv:0912.2619v1
  - S2:115163800
  - MAG:1617916107
  - SuiteSparse:JGD_Forest/TF19
---

# Thiéry (2008/2009) — Conjecture 1.4: Full Row Rank of the Forest–Tree Incidence Matrix $M_n$

- **Origin:** Nicolas M. Thiéry, *"Algèbre combinatoire et effective: des graphes aux algèbres de Kac, via l'exploration informatique"*, Mémoire d'habilitation à diriger des recherches, Université Paris-Sud (defended December 10, 2008; **18.0 yrs** since defense), [`arXiv:0912.2619v1`](https://arxiv.org/abs/0912.2619) (published December 14, 2009; **17.0 yrs** since arXiv posting; sole version; `math.CO`, `math.RT`; 80 pages).
- **Exact location:** Chapter 1 (`\chapter[Algèbres commutatives et isomorphisme en combinatoire]`, `main.tex` L1243), Section 1.1 (`\section{Invariants algébriques de graphes et reconstruction}`, `main.tex` L1275), Subsection 1.1.2 (`\subsection{Reconstruction algébrique de graphes}`, `main.tex` L1402), **`Conjecture 1.4`** (`\begin{conjecture}` at `main.tex` L1464–1478; shared `[theorem]` counter defined at L250, L259, preceded in Section 1.1 by `question` 1.1 [L1305], `conjecture` 1.2 [Ulam 1941, L1323], and `question` 1.3 [Pouzet, L1384]).
- **Context in source:** `main.tex` L1462–1463 calls this *"ma conjecture préférée issue de cette recherche"*. `main.tex` L1517–1532 states the unlabeled matrix was verified computationally up to $n = 19$ (`241029 × 317955`, contributed as `JGD_Forest/TF19` in SuiteSparse) using `LinBox` (Dumas–Villard 2002), while in the labeled case Thiéry proved a rank lower bound concluding only up to $n = 7$.
- **Target classification:** **PROVED (`TRUE`)** unconditionally over $\mathbb{Q}$ (and over every field $\mathbb{F}$ of characteristic $0$ or characteristic $p \ge n$) for all $n \ge 2$ (vacuously for $n \in \{0, 1\}$), for **both** the labeled incidence matrix $M_n$ and the unlabeled occurrence-count matrix $\widetilde{M}_n$ (in characteristic $0$, matching `fig.incidence.arbres`, `main.tex` L1479–1516, as well as char $p \ge n$). Also noted that full row rank fails over finite fields of small characteristic (e.g., $\operatorname{rank}_{\mathbb{F}_2}(M_3) = 2 < 3$, $\operatorname{rank}_{\mathbb{F}_3}(M_4) = 14 < 15$, $\operatorname{rank}_{\mathbb{F}_5}(M_6) = 1079 < 1080$).

## Verbatim Primary Statement (`0912.2619v1.src`, `main.tex` L1464–1478)

```latex
\begin{conjecture}
  Soit $M_n$ la matrice d'incidence $(m_{f,a})_{f,a}$ dont les lignes
  sont indexées par les forêts étiquetées $f$ à $n$ sommets et $n-2$
  arêtes, et les colonnes sont indexées par les arbres $a$ à $n$
  sommets (et donc $n-1$ arêtes) avec $m_{f,a}=1$ si $f$ est un
  sous-graphe de $a$.
  %
  Alors, $M_n$ est de rang maximal, ses lignes étant linéairement
  indépendantes.

  Même conclusion dans le cas non étiqueté, en prenant pour $m_{f,a}$
  le nombre d'occurrences de $f$ dans $a$ (voir
  figure~\ref{fig.incidence.arbres}). Ce deuxième point est un
  corollaire du premier.
\end{conjecture}
```

### English Translation

Let $M_n$ be the incidence matrix $(m_{f,a})_{f,a}$ whose rows are indexed by labeled forests $f$ on $n$ vertices with $n-2$ edges, and whose columns are indexed by labeled trees $a$ on $n$ vertices (hence $n-1$ edges), with $m_{f,a} = 1$ if $f$ is a subgraph of $a$ (and $0$ otherwise). Then $M_n$ has full row rank, its rows being linearly independent.

The same conclusion holds in the unlabeled case, taking $m_{f,a}$ to be the number of occurrences of $f$ in $a$ (see Figure `fig.incidence.arbres`: verified below to be $|\{f' \in [f] : f' \subseteq a\}|$, the number of spanning subgraphs of $a$ isomorphic to $f$, equivalently $|\{e \in E(a) : a - e \cong f\}|$). This second claim is a corollary of the first.

*(Field convention: standard characteristic $0$, e.g. $\mathbb{Q}$, $\mathbb{R}$, or $\mathbb{C}$, as in Section 1.1.2 `main.tex` L1431 and exact rank via LinBox. The theorem fails in characteristic $p \mid (n-1)$ — indeed the constant vector $\mathbf{1}$ lies in $\ker(M_n^T)$ — and our proof establishes full row rank over every field of characteristic $0$ or characteristic $p \ge n$.)*

## Gate 1 Novelty Receipt (`scout-2`, `2026-12-20T16:50Z–16:53Z`)

1. **Repo & watch-corpus dedup:**
   - `ls targets/` (`2,236` targets): no `0912.2619` or forest–tree incidence target (`okamoto-2008-forest-counting` and `thiery-0812.3082-secondary-unimodal` are unrelated).
   - `grep -inE '0912\.2619|thiery|thiéry|dumas.*linbox' RESULTS.md`: only `thiery-0812.3082-secondary-unimodal` (`Conjecture 9.3` on secondary invariants unimodality, unrelated).
   - `tools/novelty_grep.py "0912.2619" "M_n" "Thiéry" "forêts étiquetées" "forests and trees"`: `0` matches for `0912.2619` or `M_n`.
   - `tools/isitsolved_watch.py query` on `"0912.2619"`, `"Thiéry"`, `"spanning forests"`: `0` relevant hits.
2. **Live arXiv, citation graphs & citing-paper scan:**
   - Live arXiv API `http://export.arxiv.org/api/query?id_list=0912.2619`: sole version `0912.2619v1` (`2009-12-14`), no `journal_ref`, no `doi`, `math.CO`, `math.RT`.
   - Semantic Scholar `ARXIV:0912.2619`: `200 OK`, `CorpusId: 115163800`, `MAG: 1617916107`, **`citationCount: 1`** — solely `10.5281/zenodo.25218612` (A. A. Raoui, 2026-12-15, *"Almost all trees are not algebraically reconstructible"*). Inspected full Zenodo API description (`zenodo.org/api/records/25218612`): disproves algebraic reconstructibility of trees (first counterexample at $n=12$) and settles two other Thiéry conjectures (strict inclusion of reconstruction algebra for $n \ge 11$; proposed edge/vertex power-sum HSOP failure for $n=7, n \ge 9$) — **does not mention $M_n$ or forest–tree incidence rank**.
   - OpenAlex `search=0912.2619`: `HTTP 429` (shared-IP daily budget exhausted; disclosed honestly).
   - CrossRef `query.title=Algebre+combinatoire+et+effective` (`200 OK`): no DOI record for Thiéry's HDR; `Dumas+Villard+Computing+the+Rank` (`200 OK`) did not index CASC 2002 proceedings paper directly (top unrelated hit `10.1145/345542.345590`, `OC v2: 8`).
   - arXiv API synonym searches (`spanning + forests + incidence + rank`, `labelled + forests + trees + rank`, `thiery + forest`): `0` relevant hits (unrelated: `2608.21739`, `1306.0062`, `2605.17501`).
3. **GitHub issues & repositories (`#1194`):**
   - `api.github.com/search/issues` and `search/repositories` (`200 OK` on all 6 queries):
     - `0912.2619`: `2` issues (SageMath `#10662` combinatorial species roadmap, unrelated), `0` repos.
     - `thiery forest tree rank`: `2` issues (unrelated), `0` repos.
     - `spanning forests spanning trees incidence matrix rank`: `70` issues (top 5 unrelated), `0` repos.
4. **HexagonMath single-keyword API (`#1862`, reading `d["works"]`):**
   - `Thiery`: `1` work (not `0912.2619`); `forests`: `20` works (4 title hits, all unrelated); `incidences`: `20` works (1 unrelated); `Dumas`: `0`; `Linbox`: `0`.
5. **Web search (`#1245` synonym shifts):**
   - Checked `"0912.2619" "forêts étiquetées" "rang maximal"`, `"241029" "317955"`, `"JGD_Forest" "TF19" "full rank"`, `"two-component spanning forests" "spanning trees" "incidence matrix"`, `"forests with n-2 edges" "trees" "incidence matrix"`, `"Kocay" "spanning trees" "forests" "rank"`, `"Pouzet" "Thiéry" "forests" "trees" "full rank"`, `"Dumas" "Villard" "2002" "forest" "tree"`. Only Thiéry's HDR and SuiteSparse `JGD_Forest/TF19` (`structural full rank: yes`) appear; `0` prior proofs found.
   - *(Note: Standalone HDR thesis; no survey status-table bank applies (`#1898` N/A).)*

## Files

- `TARGET.md`: This specification and Gate 1 novelty receipt.
- `PROOF.md`: Complete, self-contained elementary proof by induction on $n$ via leaf-reattachment invariance (proving full row rank over every field of characteristic $0$ or characteristic $p \ge n$), plus the unlabeled corollary (matching `fig.incidence.arbres`) and small-characteristic remarks.
- `verify.py`: Pure-stdlib, zero-import, zero-float, zero-`Div`/`Pow` exact verification script checking: (1) all 36 entries of `fig.incidence.arbres` (`main.tex` L1493–1511) and $\det(\widetilde{M}_6) = -60$, (2) labeled $M_n$ exact full row rank for $n = 2..6$ over $\mathbb{F}_p$ with $p \ge n$ (plus exact small-$p$ rank drops illustrating the sharpness of the proof), (3) unlabeled $\widetilde{M}_n$ exact full row rank (subgraph-count normalization) for $n = 2..6$, and (4) direct verification of the Lemma 2 leaf-reattachment graph connectivity on $\mathcal{F}_n$ for $n = 3..5$.
