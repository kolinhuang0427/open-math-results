# `check-2` Verification Report — `thiery-0912.2619-forest-tree-incidence-rank`

**Target:** Nicolas M. Thiéry, *"Algèbre combinatoire et effective: des graphes aux algèbres de Kac, via l'exploration informatique"*, HDR thesis defended 2008-12-10 (`arXiv:0912.2619v1`, 2009-12-14), §1.1.2, **Conjecture 1.4** (`main.tex` L1464–1478).

**Verdict:** **`PASS`** (0 blocking defects; 1 tiny non-blocking doc-accuracy note on `TARGET.md` L77).

## 1. Primary Source & Statement Fidelity (`PASS`)

Extracted `tools/.arxiv_cache/eprint/0912.2619.src` via `tar -xzf` (`main.tex`, `5,182` lines, `264,382` bytes).

- **Section & shared `[theorem]` counter:** `\newtheorem{theorem}{Théorème}[section]` (L250) shared with `conjecture` (L259), `question` (L264), etc. Chapter 1 (L1243), Section 1.1 (L1275), Subsection 1.1.2 (L1402). Preceding items in Section 1.1: `question` 1.1 (L1305), `conjecture` 1.2 (Ulam 1941, L1323), `question` 1.3 (Pouzet, L1384), **`conjecture` 1.4** (L1464–1478, *"ma conjecture préférée issue de cette recherche"* L1462–1463). Matches `TARGET.md`.
- **Verbatim match & figure:** `TARGET.md` L24–38 matches `main.tex` L1464–1478 verbatim. Column sums of `fig.incidence.arbres` (`main.tex` L1493–1511) are all `5 = n - 1`, confirming subgraph-count normalization $|\{F' \in [F] : E(F') \subseteq E(T)\}| = |\{e \in E(T) : T - e \cong F\}|$. Field context in §1.1.2 (L1431) is $\mathbb{C}$ (characteristic $0$).
- **`CHARTER.md` L15 compliance:** Complete exact settlement (`TRUE`) for all $n \ge 2$ (vacuously $n \in \{0, 1\}$), for both labeled $M_n$ and unlabeled $\widetilde{M}_n$, over every field of characteristic $0$ or characteristic $p \ge n$.
- **Proof audit (`PROOF.md`):**
  - **Base case (`n = 2`):** $\mathcal{F}(V)=\{(V,\emptyset)\}$, $\mathcal{T}(V)=\{(V,\{\{x,y\}\})\}$, $M_2=(1)$, holds over every field.
  - **Lemma 1 (leaf-reattachment invariance):** Verified for all $n \ge 3$ (explicitly including $n=3$, $|V'|=2$). Uses only subtraction and the induction hypothesis $(\star_{V'})$ on $V' = V \setminus \{w\}$, with $T = T' + \{w, u\}$, $T - \{w, u\} = T' \sqcup \{w\}$ independent of $u$, and $T - f = (T' - f) + \{w, u\}$ for $f \in E(T')$. Exact.
  - **Lemma 2 (transitivity of leaf-reattachments):** Verified all 3 stages: Stage 1 strictly reduces $\min(|C_1|, |C_2|)$ to $1$ (using a tree of size $\ge 2$ having $\ge 2$ leaves); Stage 2 strictly reduces $|A|$ to $1$ keeping $z^* \in A$ (works for $n = 3$ in 1 step); Stage 3 strictly reduces $\Phi(T_1) = \sum_{x \in V \setminus \{z^*\}} \operatorname{dist}_{T_1}(x, r)$ by $d - 1 \ge 1$ (maximizer $w$ is a leaf, reattaching to $r$ leaves all other $r$–$x$ paths unchanged). Terminates at $F^*$. Exact.
  - **Conclusion of inductive step:** $v(F) = c$ for all $F \in \mathcal{F}(V)$; applying (1) to any $T \in \mathcal{T}(V)$ gives $(n-1)c = 0$, so $c = 0$ since $\operatorname{char}(\mathbb{F}) = 0$ or $\operatorname{char}(\mathbb{F}) \ge n$. Exact.
  - **Part 2 (unlabeled case):** Pullback $v(F) := \tilde{v}([F])$ satisfies $(M_n^T v)(T) = (\widetilde{M}_n^T \tilde{v})([T]) = 0$; Part 1 gives $v = 0$, hence $\tilde{v} = 0$ since every orbit is nonempty. Representative-independence verified. Exact.
  - **Remarks 1–3:** All characteristic sharpness notes, $|\operatorname{Aut}(F)|$ divisibility / embedding-count remark (including $p = n = 2$ edge case for $\overline{K_2}$), and $|\mathcal{F}_n| \le |\mathcal{T}_n| = n^{n-2}$ are exact.

## 2. Independent Zero-Float Verification (`PASS`)

Wrote `check2_thiery0912.py` independently from `main.tex` + `PROOF.md` (before reading `verify.py`) using Prüfer decoding, sparse $\mathbb{F}_p$ elimination, fraction-free Bareiss determinants over $\mathbb{Z}$, and rooted-tree canonicalization (zero floats, zero `Div`/`Pow`/`pow`, `re` used solely to parse `main.tex` bitstrings).

- **Independent script:** `.venv/bin/python -B -W error -u .../scratch/check2_thiery0912.py` → exit `0`:
  `PASS: labeled M_2..M_6 exact ranks (incl. small-p drops), leaf-reattachment connected n=2..5, fig.incidence.arbres 36/36 exact (det=-60), unlabeled |det|={2: 1, 3: 2, 4: 3, 5: 8, 6: 60}`
  - Verified exact labeled counts `(1,1), (3,3), (15,16), (110,125), (1080,1296)` and exact ranks over $\mathbb{F}_p$: `(2,2):1`, `(3,2):2`, `(3,3/5/7):3`, `(4,2):10`, `(4,3):14`, `(4,5/7):15`, `(5,2):74`, `(5,3):101`, `(5,5/7/11):110`, `(6,3):990`, `(6,5):1079`, `(6,7):1080`.
  - Parsed `fig.incidence.arbres` directly from `main.tex` L1493–1511 (colex upper-triangular `ugraph-<15 bits>`) and matched all `36/36` entries; Bareiss $\det(\widetilde{M}_6) = -60$.
  - Verified unlabeled $|\det(\widetilde{M}_n)| = 1, 2, 3, 8, 60$ for $n = 2..6$.
  - Verified Lemma 2 leaf-reattachment graph connectivity on $\mathcal{F}_n$ for $n = 2..5$.
- **Author script:** `.venv/bin/python -B -W error -u targets/thiery-0912.2619-forest-tree-incidence-rank/verify.py` → exit `0` (`ALL 4 SUITES PASSED`).
- **External AST audit:**
  - `check2_thiery0912.py`: `bad= []` (zero floats, `Div`, `Pow`, `pow`, or banned modules).
  - `verify.py`: `bad= []` (zero imports, floats, `Div`, `Pow`, or `pow`).

## 3. Minor Note (Non-Blocking)
- `TARGET.md` L77 summarizes `verify.py` as checking unlabeled $\widetilde{M}_n$ for `n = 2..7` (both subgraph-count and embedding-count normalizations) and leaf-reattachment connectivity for `n = 2..5`; in fact `verify.py` checks unlabeled $\widetilde{M}_n$ for `n = 2..6` (subgraph-count only, matching `PROOF.md`) and leaf-reattachment connectivity for `n = 3..5`. No impact on `PROOF.md` or the theorem.
