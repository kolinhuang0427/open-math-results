# Gate 1 Independent Verification — `check-1`

- **Target:** `verbitsky-1704.02237-five-vertex-ext-index`
- **Verdict:** **PASS**
- **Date:** 2026-12-24
- **Checked files:** `TARGET.md` (31 lines), `PROOF.md` (83 lines), `verify.py` (324 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`grep -i -E "1704\.02237|verbitsky|zhukovskii|five-vertex-ext|LMCS-15\(1:25\)" INDEX.md RESULTS.md` returned 0 collisions).

## 1. Primary Source & Problem Statement Audit

- Downloaded OA primary source: `arXiv:1704.02237v5` (`src.tar.gz`, 37,181 B, HTTP `200`, `lmcs-revised.tex`, 2,027 lines) saved to `scratch/verbitsky17/`.
- **Definitions & §7 Items 3 & 5 verified against `lmcs-revised.tex`:**
  - `EA_k`, extension index $E[F]$, and Lemma 3.1 (`\label{lem:alice}`, `lmcs-revised.tex:570–605`).
  - Hierarchy `(1/2 - o(1))\ell \le E[F] \le W^*[F] \le W[F] \le D[F] \le \ell` (`:1807–1815`), Item 3 (`E[F]` vs `W^*[F]`, `:1814`), and Item 5 (`5`-vertex pattern graphs, `:1826–1831`).
- **Honest scope:** Completely settles `E[F] >= 4` (and hence `W^*[F], W[F], D[F] >= 4`) for all finite simple graphs `F` with `|V(F)| >= 5` (strictly strengthening `arXiv:1902.03648`'s `D[F] >= 4`), plus `E[F] = W^*[F]` for all `|V(F)| <= 4` (hence `E[F] = 3 <=> W^*[F] = 3` for all `|V(F)| >= 2`). Leaves `W[F] = 4` vs `5` and general `E[F] < W^*[F]` for `|V(F)| >= 5` open.

## 2. Line-by-Line Mathematical Audit

- **Step 1 (Reduction to $|V(F_0)| = 5$):** Induced-subgraph monotonicity of $E[\cdot]$ is immediate.
- **Step 2 (Three explicit $\mathrm{EA}_3$ graphs):**
  - $G_1 = K_3 \square K_3$ (9 vertices): both same-row/col and distinct-row/col witness cases exact; self-complementary via $(r, c) \mapsto (r + c, r - c) \bmod 3$.
  - $G_2 = \mathrm{Circ}(13, \{1, 2, 4\})$ (13 vertices): all 6 distance witness rows verified exact + all $\binom{13}{2} = 78$ pairs verified exhaustively; self-complementary via $x \mapsto 5x \bmod 13$.
  - $G_3 = C_5[C_5]$ (25 vertices): all 3 block-pair cases verified exact + all $\binom{25}{2} = 300$ pairs verified exhaustively; isomorphic to $\mathrm{Circ}(25, \{1, 4, 6, 9, 10, 11\})$ via $(i, j) \mapsto (i + 5(2j \bmod 5)) \bmod 25$.
- **Step 3 (All 34 five-vertex graphs omitted by at least one of $G_1, G_2, G_3$):**
  - $G_1$ misses `29/34` classes; the `5` survivors are exactly $\{C_4 + K_1, \text{bowtie}, P_5, \text{house}, \text{bull}\}$.
  - $G_2$ misses `12/34` classes, including $C_4 + K_1$ and $\text{bowtie}$ (also confirmed over all $\binom{12}{4} = 495$ quadruples containing vertex $0$).
  - $G_3$ misses `7/34` classes, including the prime graphs $P_5, \text{house}, \text{bull}$ (conceptual proof via prime graphs in $A[B]$ is completely airtight).
  - Pairwise survivors: $(G_1, G_2) = 3$, $(G_1, G_3) = 2$, $(G_2, G_3) = 19$, $(G_1, G_2, G_3) = 0$.
- **Step 4 & Remark 3 ($|V(F)| \le 4$):**
  - $G_1$ misses `6/11` four-vertex classes, leaving $\{P_4, \text{paw}, \text{co-paw}, C_4, 2K_2\}$.
  - $G_4$ (12 vertices, bitmask array in `PROOF.md:80`) is simple, $\mathrm{EA}_3$, and $C_4$-free; its complement $\overline{G_4}$ is simple, $\mathrm{EA}_3$, and $2K_2$-free. Hence $E[C_4] = E[2K_2] = 4$, establishing $E[F] = W^*[F]$ for all $|V(F)| \le 4$ and $E[F] = 3 \iff W^*[F] = 3$ for all $|V(F)| \ge 2$.

## 3. Verification Runs (Zero-Float, `-B -W error -u`)

- **Clean-room verifier (written before reading `verify.py`):** `scratch/check_verbitsky17.py` — exit `0`:
  - `G1_G2_G3_AVOID_ALL_34_OK` (`AVOIDED: G1=29 G2=12 G3=7`, `PAIR_INTERSECTIONS: 12=3 13=2 23=19`)
  - `REMARK3_4VERTEX_OK`
  - `CLEANROOM_VERBITSKY17_ALL_OK`.
- **Finder's `verify.py` (324 lines, full read + AST audit):**
  - AST: `imports: ['itertools']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Run `.venv/bin/python -B -W error -u targets/verbitsky-1704.02237-five-vertex-ext-index/verify.py` — exit `0`: `G1=K3[]K3 EA_3 OK`, `G2=Circ(13,{1,2,4}) EA_3 OK`, `G3=C5[C5]~=Circ(25,{1,4,6,9,10,11}) EA_3 OK`, `G4 (12-vert) EA_3 & C4-free OK; co-G4 EA_3 & 2K2-free OK`, `Pairwise survivors: (1,2)=3, (1,3)=2, (2,3)=19, (1,2,3)=0`, `ALL_CHECKS_PASSED`.

## 4. Non-Blocking Nits

1. `PROOF.md:30–31`: duplicates the sentence *"By vertex-transitivity, fix $x = 0$ and let $y = d \in \{1, \dots, 6\}$ (by symmetry $d \leftrightarrow 13 - d$)..."* across two nested bullets.
2. `PROOF.md:38`: stating the explicit isomorphism $(i, j) \mapsto (i + 5(2j \bmod 5)) \bmod 25$ between $C_5[C_5]$ and $\mathrm{Circ}(25, \{1, 4, 6, 9, 10, 11\})$ is a nice touch.

## 5. Gate 2 & Residual Status

- Gate 2 (`watch-2`, `#1321`): **PASS** (`S2=9/9`, `OCv2=4/4`, 6 arXiv OA citers scanned clean). Ready for final Gate 3 / promotion.
