# Adversarial Audit Report: `targets/farago-cjtcs2010.005-geom-pos`

**Auditor:** `audit-4` (strictly blind Pro audit)
**Target:** `targets/farago-cjtcs2010.005-geom-pos/`
**Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, and primary source *CJTCS* 2010, Article 5, pp. 1–15 (`doi:10.4086/cjtcs.2010.005`, `cats9-2-1.pdf`)
**Verdict:** **`PASS`**

---

## Executive Summary

The disproof in `PROOF.md` cleanly and rigorously settles Open Problem 2 from Section 5 (p. 14) of András Faragó, *"On the Structure of Classes of Random Graphs"* (*CJTCS* 2010, Article 5): **both** $\mathbf{GEOM}(loc, inv) \preceq \mathbf{POS}$ and $\mathbf{GEOM}(loc, free) \preceq \mathbf{POS}$ are **false**.

A single elementary model $M^* \in \mathbf{GEOM}(loc, inv) \cap \mathbf{GEOM}(loc, free)$ — the random complete bipartite graph on domain $S = \{0, 1\}$ with i.i.d. $\mathrm{Bernoulli}(1/2)$ node variables and $f^{(n)}(x, y, z) = \mathbf{1}[x \neq y]$ — directly violates $\mathbf{POS}$ on every triangle for $n \ge 3$ and crucially admits **no** isomorphism-equivalent model $\widetilde{M} \in \mathbf{POS}$ (even non-symmetric) at any $n \ge 4$.

All definitions, page/theorem citations, proof steps, and sharpness remarks were checked line-by-line against the full 15-page *CJTCS* VoR PDF (including visual inspection of pages 4 and 14 for exact operator symbols). Both the target's `verify.py` and an independent zero-shared-code verification script (`/tmp/audit4_farago_independent.py`) passed with zero errors, zero floats, and zero divisions. Zero defects and zero nits found.

---

## 1. Primary-Source Statement & Definition Verification

Downloaded and read all 15 pages of the published *CJTCS* VoR PDF (`https://cjtcs.cs.uchicago.edu/articles/2010/5/cats9-2-1.pdf`, resolved via `doi:10.4086/cjtcs.2010.005`, CC-BY license):

- **Verbatim Open Problem 2 (Section 5, p. 14; confirmed visually via page image):**
  > *"Open problem 2. Is it true that in every local and name invariant geometric model the edges are positively correlated? In other words, does $\mathbf{GEOM}(loc, inv) \preceq \mathbf{POS}$ hold? Or does at least $\mathbf{GEOM}(loc, free) \preceq \mathbf{POS}$ hold?"*
  Exact word-for-word and symbol-for-symbol match with `TARGET.md` and `PROOF.md`.
- **Definitions & page citations verified verbatim:**
  - **Definition 2.1 (p. 2):** $M = (G_n; n \in \mathbb{N})$ (`G_1, G_2, ...`) undirected graphs on $n$ vertices.
  - **Section 2.2 & Definition 2.2 (p. 3):** Node variables $X_1, X_2, \dots$ take values in *"an arbitrary (nonempty) set $S$"* (no metric/topological structure required; p. 9 explicitly reiterates *"our model is abstract and does not involve any real geometry"*). Undirectedness $Y_{ij}^{(n)} = Y_{ji}^{(n)}$ ($i \neq j$), optional unused independent randomization $\xi_{ij} \sim U[0,1]$.
  - **Definitions 2.3–2.4 (pp. 3–4):** $M \sim \widetilde{M}$ iff $\Pr(G_n = G) = \Pr(\widetilde{G}_n = G)$ for every $n$ and graph $G$ up to isomorphism; $C_1 \preceq C_2$ iff every $M_1 \in C_1$ admits $M_2 \in C_2$ with $M_1 \sim M_2$.
  - **Definition 2.5 (p. 4):** $\mathbf{GEOM}(loc)$ uses $Y_{ij}^{(n)} = f^{(n)}(X_i, X_j, \xi_{ij})$ independent of $i, j$ and $X_k$ ($k \notin \{i, j\}$).
  - **Definitions 2.6–2.7 (pp. 4–5):** $\mathbf{GEOM}(inv)$ requires exchangeability of the infinite sequence $X_1, X_2, \dots$ (p. 4 explicitly notes i.i.d. sequences are exchangeable).
  - **Definition 2.8 (p. 5):** $\mathbf{GEOM}(free)$ requires mutual independence of $X_1, X_2, \dots$ (not requiring identical distributions).
  - **Definition 2.14 (p. 7):** $\mathbf{POS}$ requires $\Pr(e_1, \dots, e_k) \ge \Pr(e_1)\cdots\Pr(e_k)$ for every $n$ and every set $e_1, \dots, e_k$ of distinct edges of $G_n$.

---

## 2. Line-by-Line Adversarial Audit of `PROOF.md`

### Section 1 (Construction of $M^*$)
- Domain $S = \{0, 1\}$ is nonempty; $X_1, X_2, \dots \stackrel{\text{i.i.d.}}{\sim} \mathrm{Bernoulli}(1/2)$; $f^{(n)}(x, y, z) = \mathbf{1}[x \neq y]$ for $i \neq j$.
- Undirectedness ($\mathbf{1}[x \neq y] = \mathbf{1}[y \neq x]$), locality (depends only on $X_i, X_j$), freeness (mutual independence), and name invariance (exchangeability of i.i.d. sequences) all hold verbatim. Thus $M^* \in \mathbf{GEOM}(loc, inv) \cap \mathbf{GEOM}(loc, free)$.

### Section 2 (Direct failure of $\mathbf{POS}$ for $M^*$, $n \ge 3$)
- Each edge $e_{ij}$ has marginal $\Pr(X_i \neq X_j) = 1/2$, so $\Pr(e_{12})\Pr(e_{23})\Pr(e_{13}) = 1/8$.
- Since $X_1, X_2, X_3 \in \{0, 1\}$, at least two coincide by pigeonhole, so $\Pr(e_{12}, e_{23}, e_{13}) = 0 < 1/8$. Airtight.

### Section 3 (Failure of $\mathbf{POS}$ up to isomorphism equivalence $\sim$, $n \ge 4$)
- Essential and cleanly executed: rules out arbitrary non-symmetric relabeled models $\widetilde{M} \in \mathbf{POS}$ with $\widetilde{M} \sim M^*$.
- For any $n \ge 4$, $G_n^* \cong K_{r, n-r}$ ($r = |\{i : X_i = 0\}|$) is always bipartite (triangle-free), with $\Pr(G_n^* \cong K_{1, n-1}) = 2n / 2^n > 0$ and $\Pr(G_n^* \cong K_{2, n-2}) > 0$ ($\binom{4}{2}/16 = 3/8$ at $n = 4$; $2\binom{n}{2}/2^n$ for $n \ge 5$).
- Since there are finitely many labeled graphs on $[n]$ and $\widetilde{M} \sim M^*$, there exist labeled graphs $H_1 \cong K_{1, n-1}$ and $H_2 \cong K_{2, n-2}$ on $[n]$ with $\Pr(\widetilde{G}_n = H_1) > 0$ and $\Pr(\widetilde{G}_n = H_2) > 0$, while $\Pr(\widetilde{G}_n \text{ contains } K_3) = 0$.
- Deleting the unique star center $a$ of $H_1$ from $H_2$ (bipartition $(A, B)$ with $|A| = 2$, $|B| = n - 2 \ge 2$) leaves either $K_{1, n-2}$ ($n - 2 \ge 2$ edges) if $a \in A$, or $K_{2, n-3}$ ($2(n - 3) \ge 2$ edges) if $a \in B$.
- Picking any edge $bc \in E(H_2 - a)$ yields three distinct edges $ab, ac \in E(H_1)$ and $bc \in E(H_2)$ forming a triangle on $\{a, b, c\}$, with $\Pr(\widetilde{e}_1)\Pr(\widetilde{e}_2)\Pr(\widetilde{e}_3) \ge \Pr(\widetilde{G}_n = H_1)^2 \Pr(\widetilde{G}_n = H_2) > 0$ and $\Pr(\widetilde{e}_1, \widetilde{e}_2, \widetilde{e}_3) \le \Pr(K_3 \subseteq \widetilde{G}_n) = 0$, contradicting Definition 2.14. Airtight.

### Sharpness Remarks 1 & 2
- **Remark 1 ($n = 4$ minimal for $M^*$ under $\sim$):** Verified exact. At $n = 3$, $\widetilde{G}_3$ placing $1/4$ on $\emptyset$ and $3/4$ on the single labeled path $\{e_{13}, e_{23}\}$ matches $G_3^*$'s isomorphism distribution and satisfies Definition 2.14 on all $7$ nonempty edge subsets ($3/4 \ge 9/16$ on $\{e_{13}, e_{23}\}$).
- **Remark 2 ($k = 2$ pairwise correlation):** Both arguments verified completely rigorous:
  - In $\mathbf{GEOM}(loc, inv)$, adjacent pairs $(e_{12}, e_{13})$ embed in the infinite exchangeable $0/1$ sequence $e_j = f^{(n)}(X_1, X_j, \xi_{1j})$ ($j \ge 2$, matching Faragó Theorem 3.4, p. 10), and disjoint pairs $(e_{12}, e_{34})$ embed in the infinite exchangeable $0/1$ sequence $g_m = f^{(n)}(X_{2m-1}, X_{2m}, \xi_{2m-1, 2m})$ ($m \ge 1$, via block-pair permutations of $X_1, X_2, \dots$). In both cases de Finetti's theorem (pp. 9–10) and Jensen/Cauchy–Schwarz yield $\Pr(e_1, e_2) = \mathbb{E}[\xi^2] \ge (\mathbb{E}[\xi])^2 = \Pr(e_1)\Pr(e_2)$. (Explains why $k = 3$ is sharp for $\mathbf{GEOM}(loc, inv)$.)
  - In $\mathbf{GEOM}(loc, free)$ (non-i.d.), $X_1 \sim \mathrm{Bernoulli}(1/2)$, $X_2 \equiv 0$, $X_3 \equiv 1$, $X_i \equiv 0$ ($i \ge 4$), $f^{(n)}(x,y,z) = \mathbf{1}[x = y]$ gives $\Pr(e_{12}, e_{13}) = 0 < 1/4$ directly for all $n \ge 3$ (with exact conservative note that $n = 3$ gives deterministic $K_2 \cup K_1$ under $\sim$).

---

## 3. Computational Verification

### 3.1 Target `verify.py`
Executed `.venv/bin/python -B -W error -u targets/farago-cjtcs2010.005-geom-pos/verify.py`:
- **Exit code:** `0`
- **Output:**
  ```
  SUMMARY: n_range=3..6, iso_pairs_checked=62, n3_pos_subsets=7, k2_non_id_check=1
  ALL_CHECKS_PASSED
  ```
- **AST purity:** 231 lines, zero `float`, zero `complex`, zero `/` (`ast.Div`), zero `//` (`ast.FloorDiv`); pure integer/`Fraction` arithmetic.

### 3.2 Independent Zero-Shared-Code Verification (`/tmp/audit4_farago_independent.py`)
Executed `.venv/bin/python -B -W error -u /tmp/audit4_farago_independent.py`:
- **Exit code:** `0`
- **Output:**
  ```
  [PASS] 1. Independent AST audit clean (lines=231, floats=0, Div=0, FloorDiv=0).
  [PASS] 2. Exact M* distributions, trace(A^3)=0, pairwise indep, and K_{r,n-r} counts verified for n=3..7.
  [PASS] 3. Exhaustive (K_{1,n-1}, K_{2,n-2}) obstruction verified for n=4,5,6 (152 pairs) + 100 random n=4 ~-distributions.
  [PASS] 4. Remark 1 (n=3 sharpness) & Remark 2 (200 exchangeable k=2 POS checks + non-i.d. free check) verified.
  INDEPENDENT_FARAGO_AUDIT_PASSED
  ```

---

## Verdict

**`PASS`** — Exact verbatim match to Faragó (*CJTCS* 2010, Art. 5, Open Problem 2, p. 14); complete, airtight disproof of both $\mathbf{GEOM}(loc, inv) \preceq \mathbf{POS}$ and $\mathbf{GEOM}(loc, free) \preceq \mathbf{POS}$ (including isomorphism equivalence $\sim$ and sharpness remarks); zero defects, zero nits.
