# Gate 1 Independent Verification — `bouchet-ejc1492-linear-tight-2matroid`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects; 2 tiny wording nits in `PROOF.md:98–99`)
- **Date (UTC):** `2026-12-25`

## 1. Files, Dedup, and Hygiene

- Directory contains `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/novelty-scout-2.md`; no `CONTESTED.md`, no `__pycache__/`, and no `*.pyc` files.
- Local dedup clean (no other target for Bouchet–Jackson 2000 / `10.37236/1492` / linear tight 2-matroids in `targets/`, `INDEX.md`, or `RESULTS.md`).
- Hygiene grep across `TARGET.md` and `PROOF.md` clean (only bare YAML `owner: scout-2` in `TARGET.md:3`, plus standard bibliographic `Crossref published-online: 1999-09-03` date note in `TARGET.md:25`; `status: candidate`, top-level `source`/`doi`/`vor_url`/`license`, `## Scope and Non-Claims`, relative links only, no `## Literature Check` section).

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v7i1r14/pdf` (23 pp., PDF 1.2).
- **Metadata verified:** André Bouchet and Bill Jackson, *"Parity Systems and the Delta-Matroid Intersection Problem"*, *Electron. J. Combin.* **7** (2000), `#R14`, pp. 1–23 (`doi:10.37236/1492`, Diamond OA author-retained copyright). VoR p. 1 dates: Submitted February 16, 1998; Accepted September 3, 1999 (matches `TARGET.md`, which properly notes `DC.Date.issued = 2000-01-01` placeholder).
- **Verbatim check (pp. 5–6, 16–17, 21; pp. 17 & 21 visually verified via `page_image` at high resolution):**
  - GF(2) skew-symmetric remark (p. 5), axioms 2.1–2.4 (p. 6), *tight* 2-matroid definition (p. 16), *linear* 2-matroid definition and open converse (*"Though it is not known whether the converse is true, we shall reserve the expression linear tight 2-matroid for a 2-matroid representable by a skew-symmetric matrix."*, p. 17), and the parenthetical invocation in Theorem 8.4 (p. 21) all match verbatim.

## 3. Hand Audit of `PROOF.md`

- **Forward direction ($\Leftarrow$):** Skew-symmetric zero-diagonal (alternating) $M'$ over any field $\mathbb{F}$ (incl. $\operatorname{char}(\mathbb{F}) = 2$) gives even $\operatorname{rk}(M'[S, S])$ via hyperbolic-pair orthogonal splitting, hence $r(A_S) \equiv |T| + |S| \pmod{2}$ and $r(A \Delta v) \equiv r(A) + 1 \pmod{2}$. Airtight.
- **Converse direction ($\Rightarrow$):**
  - Case $M$ already skew-symmetric (with zero diagonal) or $T = \emptyset$: trivial.
  - **Step 1:** $A_\emptyset = T$ has $r(T) = \operatorname{rk}(M[\emptyset, \emptyset]) + |T| = |T|$; induction on $|S|$ using tightness yields $r(A_S) \equiv |T| + |S| \pmod{2}$, hence $\operatorname{rk}(M[S, S]) \equiv 0 \pmod{2}$ for every $S \subseteq T$. Taking $S = \{i\}$ forces $M_{ii} = 0$ for all $i \in T$ (over every field, including $\operatorname{char}(\mathbb{F}) = 2$).
  - **Step 2 ($\operatorname{char}(\mathbb{F}) = 2$):** Zero-diagonal symmetric $M$ already satisfies $M_{ij} = M_{ji} = -M_{ji}$ and $M_{ii} = 0$.
  - **Step 3 ($\operatorname{char}(\mathbb{F}) \neq 2$):** Support graph $G = (T, \{\{i, j\} : i \neq j, M_{ij} \neq 0\})$ is simple and loopless. Any shortest odd cycle $C = (c_0, \dots, c_{2k})$ ($k \ge 1$) is induced (any chord splits $C$ into two paths summing to $2k+1$, one of even length $\le 2k-2$, forming a shorter odd cycle). In $\det(M[C, C])$, any surviving permutation satisfies $\pi(c_r) \in \{c_{r-1}, c_{r+1}\}$, so its cycles are $2$-cycles or a single $(2k+1)$-cycle; oddness eliminates all-$2$-cycle decompositions, leaving only $\pi_+$ and $\pi_-$, both with sign $(-1)^{2k} = +1$. By symmetry, $\det(M[C, C]) = 2 \prod_{r=0}^{2k} M_{c_r, c_{r+1}} \neq 0$ (since $\operatorname{char}(\mathbb{F}) \neq 2$ and $\mathbb{F}$ is a field), giving odd rank $2k+1$, contradiction. Hence $G$ is bipartite.
  - **Step 4:** For bipartition $T = X \uplus Y$ and $D = \operatorname{diag}(+1 \text{ on } X, -1 \text{ on } Y)$, $M' = DM$ is skew-symmetric with zero diagonal (verified on all 4 block pairs $X \times X, Y \times Y, X \times Y, Y \times X$), and for every $R, C \subseteq T$, $M'[R, C] = D[R, R] M[R, C]$ with invertible $D[R, R]$ (diagonal entries in $\{\pm 1\} \subseteq \mathbb{F}^\times$), so $\operatorname{rk}(M'[R, C]) = \operatorname{rk}(M[R, C])$ (including empty $R$ or $C$). Hence $M'$ represents the exact same 2-matroid $Q$ over the same field $\mathbb{F}$ and same base $T$ (and with respect to every base by Bouchet 1988, Proposition 4.3.3).
  - Completely airtight.

## 4. Independent Clean-Room Verification (Zero-Float)

Script: `scratch/check_bouchet00.py` (written and run before reading `verify.py`; zero floats, divisions, or powers).
- `.venv/bin/python -B -W error -u .../scratch/check_bouchet00.py` -> exit `0`:
  `CLEAN_ROOM_BOUCHET00_OK stats={(2, 2): (2, 0), (2, 3): (8, 1), (2, 4): (64, 23), (3, 2): (3, 0), (3, 3): (19, 0), (3, 4): (249, 0), (5, 2): (5, 0), (5, 3): (61, 0)} cyc_checked=45`
- Exhaustively verified all zero-diagonal symmetric matrices over $\mathbb{F}_2$ ($n \le 4$), $\mathbb{F}_3$ ($n \le 4$: all 249 even-rank matrices bipartite, skew-flip exact on all 256 submatrix pairs and tightness checked), and $\mathbb{F}_5$ ($n \le 3$); verified nonzero diagonal fails even principal ranks on $\mathbb{F}_2, \mathbb{F}_3$; verified Leibniz determinant formula on all 9 pairs `(p, m) ∈ {3, 5, 7} × {3, 5, 7}` across 45 nonzero edge-weightings.

## 5. Audit & Execution of `verify.py`

- Read `verify.py` (319 lines) in full. Exact pure-integer arithmetic over $\mathbb{F}_p$.
- External AST check: `BOUCHET_EXT_AST_HITS: [(17, 'import ast'), (18, 'import itertools'), (19, 'from pathlib import ...'), (51, 'Mod'), (258, 'Mod'), (54, 'Mod'), (62, 'Mod'), (76, 'Mod'), (91, 'Mod'), (102, 'Mod'), (104, 'Mod'), (131, 'Mod'), (252, 'Mod'), (253, 'Mod'), (257, 'Mod'), (135, 'Mod'), (80, 'Mod')]` — only stdlib allowlist imports and integer `%` mod $p$; zero floats, divisions, or powers.
- `.venv/bin/python -B -W error -u targets/bouchet-ejc1492-linear-tight-2matroid/verify.py` -> exit `0`:
  - `AST_SELF_AUDIT=PASS`
  - `SUITE1_OK counts=[(2, 2, 2, 2, 0), (2, 3, 8, 8, 1), (2, 4, 64, 64, 23), (3, 2, 3, 3, 0), (3, 3, 27, 19, 0), (3, 4, 729, 249, 0), (5, 2, 5, 5, 0), (5, 3, 125, 61, 0)]`
  - `SUITE2_OK odd_cycles_leibniz_checked=8`
  - `SUITE3_OK f3_n4_even=249 sub_pairs=63744 extra_pairs=5120`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__`/`*.pyc` count: `0`.

## 6. Tiny Non-Blocking Wording Nits (0 Blocking Defects)

1. **`PROOF.md:98` vs. `verify.py:242–251`:** summary writes *"induced odd cycles $C_3, C_5, C_7$ over $\mathbb{F}_3, \mathbb{F}_5, \mathbb{F}_7$"*, whereas Suite 2 checks 8 of the 9 `(p, length)` pairs (omitting `(7, 3)`; confirmed in clean-room check across all 9 pairs / 45 weightings).
2. **`PROOF.md:99` vs. `verify.py:276–283`:** *"and that the resulting 2-matroid satisfies axioms 2.1–2.4 and tightness"* applies to a 3-matrix sample (`idx in (0, 17, 248)`) plus `k22` (as `verify.py`'s own docstring accurately states), while all 249 matrices are checked on all 256 `(R, C)` submatrix ranks.

## 7. Residuals

- Handed off to `watch-3` for independent Gate 2 novelty check (no `OpenAlex` calls — `429` cooldown).
- Non-linear tight 2-matroids, change-of-field representability, and delta-matroid intersection complexity remain explicitly out of scope per `## Scope and Non-Claims`.
