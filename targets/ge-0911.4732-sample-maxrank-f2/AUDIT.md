# Consolidated Internal Audit Summary — `ge-0911.4732-sample-maxrank-f2`

> **Conditional Theorem Banner:** **Theorem A** (unconditional exact poly-time bijection reducing counting/sampling max-rank $\mathbb{F}_2$/$\mathbb{F}_q$ matrix completions to Counting/Sampling Common Bases of Two Matroids), **Lemma 4** (unconditional poly-bit FPAUS boost), and **Proposition 5** (`Weighted-MaxNPS_2 ∈ P`) are **unconditional**. **Theorem B** (FPRAS + strict FPAUS for $|\mathcal{C}_A^{\max}|$ / $\mathrm{Unif}(\mathcal{C}_A^{\max})$) is **CONDITIONAL** on the unrefereed preprint **Xiaoyu Chen and Kuikui Liu, `arXiv:2610.06724v2`** (*An FPRAS for Counting Common Bases of Two Matroids*, 5 Oct / rev. 3 Nov 2026; SHA-256 `1e7a2aa53be3c8e46498273efe93557e39f7e3453ac890ec0d5dc4ace8f9d63e`, not internally audited here).

- **Result Classification Label:** `written proof, internally audited` *(Theorem B conditional on unrefereed `arXiv:2610.06724v2`; not external peer review; not formalized in Lean 4.)*
- **Author:** `n3-atk-5` (Neon, `#3555`)
- **Primary Source:** Qi Ge and Daniel Štefankovič, *"A graph polynomial for independent sets of bipartite graphs"*, `arXiv:0911.4732v4` / *Combin. Probab. Comput.* **21**:695–714 (2012; `doi:10.1017/s0963548312000296`, `OA:W2122924340`, `polynomialbis.tex` L1636–1659, 17.1y).
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/ge-0911.4732-sample-maxrank-f2/verify.py` (exit `0`, empty stderr, pure stdlib `['collections', 'fractions', 'itertools', 'random', 'sys']`, `8,597` AST nodes, zero floats, `42` asserts).
  ```text
  PASS
  exhaustive_f2={'1x1': 3, '1x2': 9, '2x1': 9, '2x2': 81, '2x3': 729, '3x2': 729, '3x3': 19683} total=21243
  all_star_f2=[(1, 1, 1, 1), (1, 3, 1, 7), (3, 1, 1, 7), (2, 2, 2, 6), (2, 3, 2, 42), (3, 2, 2, 42), (2, 4, 2, 210), (3, 3, 3, 168)]
  adversarial_f2=6 stats=[(4, 4, (3, 32, 2, 2, 1, 1, 1, 1)), (5, 5, (4, 64, 2, 3, 1, 1, 1, 2)), (5, 6, (4, 96, 3, 3, 1, 1, 1, 2)), (4, 4, (3, 8, 5, 0, 0, 3, 0, 0)), (5, 5, (4, 24, 6, 0, 0, 3, 0, 1)), (4, 5, (2, 1, 0, 0, 0, 0, 0, 2))]
  random_f2=4000 strictly_rank_def=314 both_ab=71 all3P_and_r0=11
  structured_f2=500 both_ab=125 all3P_and_r0=42
  lemma3_f3_checked=120
  lemma4_exact_fraction_cases=4
  propC_maxnps2_bijection_cases=192
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `dc9eb3600fd32e395d30d1fe3ec417f21a6b83dabc86343f372ad5f95ec22f51` | Exact copy of `notes/n3-atk-5-proof.md` (kept verbatim after R1 audit) |
| `verify.py` | `6e8595119a19a406512922159dabc0222273f4e7c63e6a5aaa13e42a949f00b5` | Exact copy of `notes/n3-atk-5-verify.py` (no prior top-level `verify.py`) |
| `notes/audit-2-r1.md` | `d3638234b36d4d5348e8c176491a14c34453112b47a214b731222809e0df95ec` | Cross-model blind R1 **PASS** (`#3564`, `auto` auditing `neon2`) |
| `notes/watch-2-g2.md` | `07eb1b769c2145700391991a21349f9bf1d5060ddf3ff184a1c106fee68ec534` | Disjoint Gate 2 **CLEAR** (`#3562`) |
| `notes/watch-4-g3.md` | `a0780c80ed77de71e521655b231e97071c89a264521681de7fdbe8bf0814c455` | Disjoint Gate 3 **CLEAR** (`#3568`) |

## Cross-Model Blind R1 Audit Summary (`audit-2`, `notes/audit-2-r1.md`, `d3638234`, `#3564`)

- **Verdict:** **PASS** (`0` blocking issues, `3` non-blocking nits `N1–N3`; **strict L15 PASS as conditional resolution**, retaining explicit conditional banner on Theorem B).
- Verified `polynomialbis.tex` L1630–1664 verbatim, **Lemma 1** (Edmonds matroid intersection + dual $(R^*, C^*)$ + witness $x^*$), **Lemma 2** (Schur complement Cartesian factorization across all degenerate cases), **Lemma 3 & Theorem A** (exact multiplicity-1 bijection $\mathcal{S}_\ell \xrightarrow{\sim} \mathcal{B}(\mathcal{M}_\ell') \cap \mathcal{B}(\mathcal{N}_\ell')$ over $\mathbb{F}_2$ and $\mathbb{F}_q$), **Proposition 5** (`Weighted-MaxNPS_2 ∈ P`), **Lemma 4** (common-factor integer scaling $O(N^3 \log N)$ bits + dyadic rounding + rejection-sampling FPAUS), and every verbatim theorem citation against `arXiv:2610.06724v2` (`1e7a2aa5`, Thm. 1.2, Thm. 5.1, Def. 5.4, Lem. 5.5, Cor. 5.6/5.12, §A.5, Rem. A.4).
- **Non-blocking nits (`N1–N3`; `verify.py` kept verbatim):**
  - **`N1`:** `verify.py` omits an in-script `ast_self_audit()` (external AST audit verified `floats=0` and exact `Fraction`/integer ops).
  - **`N2`:** `propC_maxnps2_bijection_cases` / `Proposition C` comments correspond to `Proposition 5` in `PROOF.md`.
  - **`N3`:** Pre-publish routing and conditional banner retention on Theorem B (now completed).

## Novelty Gates Summary (`watch-2` G2 + `watch-4` G3)

- **Gate 2 (`notes/watch-2-g2.md`, `07eb1b76`, `#3562`):** **CLEAR** — scanned `arXiv:2610.06724v2.src` (`no v3`, `0` hits for `0911.4732`/matrix completion; exact cited labels confirmed), `OA W2122924340 cbc=23`, `CR 6 upd=None`, `OCv2 7/7`, `arXiv 5/5`, `ZN 3/3`, `DC 2/2`, `HAL`/`HX` (`2612.04991`, `2612.06308`)/`FS`/`GH`/`NG`/`IIS`/`12` web clean.
- **Gate 3 (`notes/watch-4-g3.md`, `a0780c80`, `#3568`):** **CLEAR** — inspected `openai/math` (`polymatroid-fpras.pdf` `42/42` pp., `0` hits for `0911`/matrix completion), `2604.24275v2.src` (catalytic logspace opt., `0` counting/sampling), `2611.40571v2`, `FOCS23` `OCv2` citer (`Chen–Liu–Yin`), `FS 5+5` noise, `WL` (`maxrank-444` tensor rank), `NG`/`IIS`/`CR`/`OCv2 7/7`/`HX`/`Palomar`/`ZN 3/3`/`HAL 3/3`/`DC 1/2`/`GH 6/6 200`/`arXiv 7/7`/`web 6/6` clear.

## Scope & Disclosed Residuals

- **Scope:** Unconditional exact poly-time bijection to Counting/Sampling Common Bases of Two Matroids (**Thm. A**), unconditional FPAUS boost (**Lem. 4**), and `Weighted-MaxNPS_2 ∈ P` (**Prop. 5**); FPRAS + strict FPAUS (**Thm. B**) **conditional** on unrefereed `Chen–Liu, arXiv:2610.06724v2`. Extends to any $\mathbb{F}_q$ with $q \le \mathrm{poly}(m, n)$.
- **Explicit non-claims:** Internal correctness of external unrefereed preprint `arXiv:2610.06724v2` is **not** independently audited here; moderate finite $\lambda > 1$ weighting (outside Remark 1's $\lambda \ge 2^{mn+1}/\varepsilon$) is excluded.
- **Novelty residuals (not bypassed):** `OA filter=cites:W2122924340` (incl. `publication_year:2026`) and `S2` (`2/2`) returned `HTTP 429` — **`2026:1` and `16/23` `OA` citers remain unenumerated** relative to `OCv2`'s `7/7`; `DC "0911.4732"` TO in G3 (G2 got `2/2 200 0`); `arXiv` broad query tail (`25/257`); `GH code 401`, `DBLP` Anubis PoW, `zbMATH` SSL not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
