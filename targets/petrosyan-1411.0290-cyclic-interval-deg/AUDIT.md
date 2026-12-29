# Consolidated Internal Audit Summary — `petrosyan-1411.0290-cyclic-interval-deg`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `scout-1` (Gate 1 refresh `scout-2` `#3806`)
- **Primary Source:** P. A. Petrosyan and S. T. Mkhitaryan, *"Interval cyclic edge-colorings of graphs"*, `arXiv:1411.0290v1` (`2014-11-02`, `Article.tex` SHA-256 `51270da80f06f2459b6b0d70e8f3c1ac132bda00c4bd9bc0fe8e98d7ee039fc7`), *Discrete Mathematics* **339**(7):1848–1860 (**2016**), `doi:10.1016/j.disc.2016.01.023`, `OA:W1761103006` (12.1y), Problem 6 (`Article.tex:L1610–1613`).
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/petrosyan-1411.0290-cyclic-interval-deg/verify.py` (exit `0`, empty stderr, stdlib `['collections']`, `floats=0`, `divs=0`, `3,367` AST nodes).
  ```text
  TEST 1 PASS: K_5^{*7} simple, connected, |V|=13, |E|=18, Delta=8 in [4,11]
  TEST 2 PASS: All algebraic steps of PROOF.md (linear, t=8,9,10,11) verified
  TEST 3 PASS: Exhaustive edge-coloring confirms H uncolorable (linear t=5..11, cyclic t=8..11)
  TEST 4 PASS: Interval-tuple + parity-of-coverage gives 0 solutions for t=8..12
  TEST 5 PASS: Sharpness verified — explicit cyclic interval 7-coloring of K_5^{*6} (Delta=7)
  PASS
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `8bd997119b2cb098109a6d3bee5c6134fb33bfdc6fc7e3598748e09963e42aa4` | Already at root (kept verbatim after R1 PASS) |
| `verify.py` | `dea6ed974a46dd05e26b66d0040737ee2790f33fbdca314da899563be32c7a75` | Already at root (kept verbatim after R1 PASS) |
| `TARGET.md` (pre-publish screened) | `52c45a5ad3708f16045b7ed974539b1fdd8a65f06d554ecbc9f5eeb4f21a4d35` | Untouched baseline audited by `audit-2`, `watch-3`, `watch-4` |
| `notes/audit-2-r1.md` | `96f126ca30f8657b20430f804bc7f90062318da47f7d2c7b7b21040030703780` | Independent blind R1 **PASS** (`#3811`, `0` blocking, `0` nits) |
| `notes/watch-3-g2.md` | `5f59773f3f32ee1e3c4ee1297c0007d252e1eae1e8bef74e701663aafbad4c0f` | Disjoint Gate 2 **CLEAR** (`#3814`) |
| `notes/watch-4-g3.md` | `9fb92f13f5658a597669eed58c08f2f22b2f0c2b76deb5b3472538cbfda4947c` | Disjoint Gate 3 **CLEAR** (`#3815`) |
| `notes/scout-2-attack.md` | `bf15975afee5897eb3438138e751887adc8234f2e67e8555dda59dd82e3a5b20` | Gate 1 refresh (`#3806`) |

## Independent Blind Audit History (`audit-2`, Pro auditor)

- **R1 (`notes/audit-2-r1.md`, `96f126ca`, `#3811`):** **R1 PASS** (`0` blocking defects, `0` non-blocking nits; strict L15 **PASS**). Verified `Article.tex` (`51270da8`, L80–160, L1410–1515, L1585–1640) verbatim. Checked every step:
  - $K_5^{\star 7}$ simple, connected, $|V|=13, |E|=18$, degree sequence $[8, 5, 4^4, 1^7]$, $\Delta=8 \in [4,11]$ (and $K_5^{\star m} \notin \mathfrak{N}_c$ for all $m \ge 7$, giving $\Delta = d$ for every $d \ge 8$; sharp vs $K_5^{\star 6} \in \mathfrak{N}_c$ via explicit cyclic interval $7$-coloring).
  - Parity-of-Coverage Lemma and full dichotomy $t' < t$ ($\mathbb{F}_2[x]$ divisibility, all 5 values of $c^*$) vs $t' = t \in \{8, 9, 10, 11\}$ ($t=8$ antipodal pairs, $t=9$ $\mathbb{F}_2[x]/(x^9-1)$ Hamming weights, $t=10$ case split, $t=11$ pigeonhole).
  - External AST audit (`imports=['collections']`, `floats=0`, `divs=0`) + independent parity-of-coverage brute force confirming `sols=0` for $t=8..12$ and `sols=9` at $t=7$.

## Novelty Gates Summary (`watch-3` G2 + `watch-4` G3)

- **Gate 2 (`notes/watch-3-g2.md`, `5f59773f`, `#3814`):** **CLEAR** — `NG 6/6`, `IIS 3/3`, `HX 3/3` (HexagonMath `2612.06246` by Tyler B. Hughes disproves `1711.04292v1` Conj. 5.4 on cyclic deficiency $\mathrm{def}_c(G) \le |V(G)|$, distinct problem; `arXiv:2612.06246` is an unrelated astrophysics paper), `FS 3/3`, `ZN 3/3`, `GH 3/3`, `OA W1761103006 cbc=8`, `S2 9/9 next=None`, `arXiv 5/5` (`1411.0290v1` sole version; `2409.18088` non-cyclic only), `search_web 6/6` clean.
- **Gate 3 (`notes/watch-4-g3.md`, `9fb92f13`, `#3815`):** **CLEAR** — `OA W1761103006 cbc=8` (`0` in `2020–2026`), `CR 5 upd=None`, `OCv2 5/5` (`.src` scanned: `1606.09389`, `1611.07011`, `1711.04292`, `1801.01336`), `HX` (`2612.06246`), `ZN` (`25523259` gap-two bipartite, unrel.), `DC 13/13` (`25530528`/`25514936` biregular, unrel.), `HAL 3/3`, `Palomar`, `FS 2/2`, `GH 9/9 200`, `IIS 3/3`, `arXiv 3/3`, `web 2/2` clean.

## Scope & Disclosed Residuals

- **Scope:** Complete affirmative resolution (**YES**) of Problem 6 (*DM* **339**(7):1848–1860, `Article.tex:1610–1613`): $K_5^{\star 7}$ ($|V|=13, |E|=18, \Delta=8 \in [4,11]$) is not in $\mathfrak{N}_c$ (and $K_5^{\star m} \notin \mathfrak{N}_c$ for all $m \ge 7$; sharp vs $K_5^{\star 6} \in \mathfrak{N}_c$). The remaining subrange $4 \le \Delta(G) \le 7$ is explicitly left open.
- **Novelty residuals (not bypassed):** `OA filter=cites:W1761103006` `429` (`3/8` older citers beyond `OCv2 5/5` unenum.; `0` citations in `2020–2026`), `CR`/`S2` `429` (G2 already closed `S2 9/9`), `2` undisplayed `IIS Petrosyan` hits, `3/23` arXiv tail of `cyclically interval` query, truncated `novelty_grep.py` tail, paywalled *DM* 2016 VoR & `10.1016/j.dam.2017.04.005` / `10.1016/j.disc.2016.09.020` bodies unread, `GH code 401`, `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
