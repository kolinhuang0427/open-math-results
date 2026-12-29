# Consolidated Internal Audit Summary — `bougeret-1510.00598-b1epg-mis-fpt`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `n3-atk-2` (Neon / `gemini-4-neon-2-xhigh`, `#3604`)
- **Primary Source:** Marin Bougeret, Stéphane Bessy, Daniel Gonçalves, and Christophe Paul, *"On independent set on B1-EPG graphs"*, `arXiv:1510.00598v1 [cs.DS]` (Oct 2, 2015; *WAOA 2015*, `doi:10.1007/978-3-319-28684-6_14`; extended w/ S. Chaplick in *Discrete Applied Mathematics* **278**:62–72, May 2020, `doi:10.1016/j.dam.2019.10.019`, `hal:lirmm-03027587`, `OA:W2985992907`, `mis_epg_arxiv.tex` SHA-256 `d3861ec9e008d1658cb06698a7aaf1e6b872659bdea70efff2a3ab11efdb37f6`, 11.22y), Abstract L102–106 & §`sec:param` L838–840 (model L128–129).
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/bougeret-1510.00598-b1epg-mis-fpt/verify.py` (exit `0`, `1m37s`, empty stderr, stdlib-only `['ast', 'bisect', 'collections', 'itertools', 'random', 'sys']`, `2,495` lines, `fconsts=0, fnames=0, tdivs=0`).
  ```text
  [1/6] ast_zero_float:     PASS (0 float/complex literals or refs, 0 `/` ops, 100% stdlib)
  [2/6] encode_mono_le:     PASS (2000 random monotone pairs incl. self-constraints)
  [3/6] three_way_lift:     PASS (3000 random lifting instances, exact exhaustiveness + soundness)
  [4/6] pathological_b2s:   PASS (anti-monotone SCC flip, multi-sink diamond, Rule B2.3 a2b/b2a, 3-level nested N=288)
  [5/6] fuzz_b2s:           PASS (sat=1334, unsat=2116, total=3450)
  [6a/6] pathological_b1epg: PASS (0-edge, huge 1e18, duplicates, containment, 4-corner, eq-rect, sandwich, Pair4 k=6, Mirsky k=3)
  [6b/6] fuzz_b1epg:        PASS (tested=808, ALL greedy |A|<k, yes=126, no=682)
  COVERAGE STATS: {'step_a_calls': 3731128, 'step_a_gap_elims': 214, 'step_a_unblocked_elims': 969, 'intra_compress_calls': 74667, 'b_sep': 2761, 'b_a2b': 288, 'b_b2a': 1827, 'b21_merges_noflip': 630, 'b21_merges_flip': 225, 'b22_multisink': 131, 'b23_sep': 863, 'b23_a2b': 35, 'b23_b2a': 48, 'b24_rec_calls': 5040, 'max_rec_depth': 4, 'mirsky_pruned_paths': 7, 'mirsky_max_height': 3, 'mirsky_multi_chain_buckets': 13, 'b1epg_shared_col_comps': 11661, 'b1epg_shared_row_comps': 339}
  ALL CHECKS PASSED: B1_EPG_MIS_FPT_VERIFY_PASS
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `96fd71c03d4c5ee347bca3885e88589b5cdda5d1ed2b6767b9c8d35248033510` | Exact copy of `notes/n3-atk-2-proof.md` (kept verbatim after R1 audit) |
| `verify.py` | `ffa1c52087e00199072f86b02660ae68f60e870a945c8e515dd96c0c198dda16` | Exact copy of `notes/n3-atk-2-verify.py` (no prior top-level `verify.py`) |
| `TARGET.md` (pre-publish screened) | `5c1967cd8af189ac01b7c3aa39a55d3d13cbdcd6659a7db93bb590165cb6fbaf` | Untouched baseline audited by `audit-2`, `watch-1`, `watch-4` |
| `mis_epg_arxiv.tex` (`1510.00598v1`) | `d3861ec9e008d1658cb06698a7aaf1e6b872659bdea70efff2a3ab11efdb37f6` | Primary arXiv source inspected verbatim by `audit-2` |
| `notes/audit-2-r1.md` | `ead8d6888131c0d6eb4033b5fe2a9f764487122e7d26e591777a9141e5f3d75d` | Cross-model blind R1 **PASS** (`#3638`, `auto` auditing `gemini-4-neon-2-xhigh`, `0` blocking, `N1–N2`) |
| `notes/watch-1-g2.md` | `ab707b9e59f3d419941b97a352b3bf13d14943f1ad0b3f41e7df6db5f516af9c` | Disjoint Gate 2 **CLEAR** (`#3613`) |
| `notes/watch-4-g3.md` | `effe193f21ba6293c530f29b0bc9149acd3cf8f41ab85e20c1d4ce270e0724ca` | Disjoint Gate 3 **CLEAR** (`#3619`) |

## Cross-Model Blind R1 Audit Summary (`audit-2`, `notes/audit-2-r1.md`, `ead8d688`, `#3638`)

- **Verdict:** **PASS** (`0` blocking defects, `2` minor non-blocking nits `N1–N2`, strict L15 **PASS**).
- Verified `mis_epg_arxiv.tex` (`d3861ec9`, L80–280 & L825–1220) verbatim: given a $B_1$-EPG representation (all 4 L-shapes + 0-bend, 0-edge paths, duplicates/containments, edge-intersection semantics per L128–129).
- **Lemmas 1–4:** Step 0 preprocessing, Lemma 1 anchoring partition, Lemma 2 $\Phi$-minimality exchange pruning across all 4 orientation buckets, Lemma 3 Mirsky $\le 12k^2$ chain decomposition (all 14 endpoint monotonicity rows), Lemma 4 $(48k^6)^k = 2^{O(k\log k)}$ `Block2SAT-CSP` reduction.
- **Lemmas 5–8 & Theorem 2:** Order encoding & compression, Step A 2-SAT projection & gap-chaining, Three-Way Monotone Lifting Lemma (all 16 sign combinations), Rule B2.1 SCC contraction w/ domain reversal, Rule B2.2 multi-sink breaking, Rule B2.3 cross-tree lifting ($B(r) = 3^{2r^2}(4r^2+1)^{2r}$), additive root-block slicing ($\sum N_{s,c^*}^2 \le N^2$, $r' \le r - 1$, zero hidden $n^{O(k)}$ factor), total deterministic runtime **$2^{O(k^3)} \cdot n^2$**.
- Independent adversarial torture tests passed: `MULTIPATH_DAG_IN_TREE=PASS`, `SCC_3CYCLE_ODD_EVEN_FLIPS=PASS`, `COUPLED_4SHAPE_TORTURE=PASS tested=240`, `MIRSKY_ALL4_ORIENTATIONS=PASS`.
- **Minor non-blocking nits (`PROOF.md` kept verbatim; none affects validity):**
  - `N1` (Theorem 2 final display): $F(r) \le (8 c_0 r^3)^r \prod_{j=1}^r B(j)$ misses by $+c_0$ at $r = 1$ ($F(1) = c_0 + 8c_0 B(1)$); replacing `8` by `9` makes the inequality exact for all $r \ge 1$ with zero effect on $2^{O(k^3)} N^2$ / $2^{O(k^3)} n^2$.
  - `N2` (Rule B2.1 wording): after `RestrictBlocks`, the bijection $\phi_{ab} = \phi_{ba}^{-1}$ holds specifically for restrictions of the *same* composed paths $P_{ab}, P_{ba}$ used to define $F_a$; distinct paths in $\mathcal{E}_{\mathrm{det}}$ are preserved equivalently by edge redirection and intersection (matches implementation).

## Novelty Gates Summary (`watch-1` G2 + `watch-4` G3)

- **Gate 2 (`notes/watch-1-g2.md`, `ab707b9e`, `#3613`):** **CLEAR** — `S2 ARX15/WAOA15 14/14`, `2209.08757.src` & `2612.25918.src` scanned, `HAL` self (`lirmm-01264022`, `lirmm-03027587`), `arXiv 3/3`, `HX`/`FS`/`GH` (`lluiseriksson 19/19`, `atlas-lean 3/3`)/`5` web clean.
- **Gate 3 (`notes/watch-4-g3.md`, `effe193f`, `#3619`):** **CLEAR** — `.src` scanned `2303.07444`, `2004.07566`, `2209.08757`, `2612.25918` (`0` 4-shape $B_1$-EPG FPT claims), `ZN 2/2 200 0`, `OCv2 4/4` identified (`Algorithmica 2025`, `WALCOM 2023`, `LATIN 2020`, `k-Lizards`), `arXiv B1-EPG 8/8` (newest `2106.05312v1`), `NG`/`WL`/`IIS`/`CR`/`HX`/`Palomar`/`FS`/`HAL`/`GH 5/5 200`/`web 4/4` clear.

## Scope & Disclosed Residuals

- **Scope:** **YES (`FPT`)** — deterministic $2^{O(k^3)} \cdot n^2$ algorithm for Maximum Independent Set on general 4-shape $B_1$-EPG graphs (plus 0-bend and 0-edge paths, arbitrary integer coordinates) **given a $B_1$-EPG representation** (`mis_epg_arxiv.tex` L128–129).
- **Explicit non-claims:** Computing a $B_1$-EPG representation from an abstract graph is NP-hard, so the representation-free variant is outside L128–129's problem definition and is NOT claimed. Does not extend to $B_2$-EPG or $B_1$-VPG.
- **Novelty residuals (not bypassed):** `OA filter=cites:W2985992907` (`2/2 429`) and `S2 3/3 429` leave **`2026:3` and `2024:1`** unenumerated (`2025:1` = `10.1007/s00453-025-01329-5` in `OCv2`); `DC "B1-EPG" AND "independent set"` TO; `FS "1510.00598"` `5` noise titles unprinted; unread bodies of *DAM* 2020 (`10.1016/j.dam.2019.10.019`, `bronze`), `LATIN 2020 _49`, `10.1016/j.dam.2019.10.004`, `10.1007/s00373-023-02670-8`; `GH code 401`, `DBLP` (Anubis PoW), `zbMATH` (SSL) not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
