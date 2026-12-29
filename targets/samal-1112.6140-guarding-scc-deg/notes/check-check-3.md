# Independent Gate 1 Check — `samal-1112.6140-guarding-scc-deg` (`check-3`)

**Verdict: PASS (R2)** — All 3 R1 blocking issues and minor polish #4 are fixed and re-verified (`AST_BAD: []`, `verify.py` exit `0`, `ALL SUITES PASS`). Core constructions, game-theoretic correctness, and exact-arithmetic verifications for Theorems 1–3 all pass.

## 1. Primary-Source Statement & Charter Check
- **Source fetched:** `arXiv:1112.6140` via `tools/arxiv_fetch.py` (`abs/1112.6140.html`: `v1` 2011-12-28, `v2` 2013-11-14, `cs.GT`; unpacked `/tmp/1112_6140/cops.tex`, 1551 lines).
- **Verbatim match:** `TARGET.md` L17 matches `cops.tex` L1392–1396 word-for-word (including `\G`, `\PSPACE`, `\E`).
- **Blocking defect #1 (line citation & version):** `TARGET.md` L15 cites `cops.tex L1437–1442` (which is inside `\bibitem{Book}`) and L19 cites `L1443`; in `arXiv:1112.6140v2` (`2013-11-14`), the open problem is at **`cops.tex` L1392–1396** and the bounded-degree side question is at **`cops.tex` L1397**. Update L15/L19 and note version `v2`.
- **CHARTER L15:** Partially/fully scoped note — `TARGET.md` explicitly scopes out the side question on bounded degree (`L1397`) and settles the SCC-size threshold question (exact `s=2` vs. `s=3` threshold for `SCC(G[V_C])`, and bounds the full-graph `SCC(G)` threshold in `{3,4,5,6,7,8}`). Note: the primary question asks *"Is there some threshold for G to become E-complete from being PSPACE-complete?"* — proving `SCC(G) <= 2` is in `PSPACE` and `SCC(G) <= 8` is `E`-complete establishes existence of a threshold (assuming `E != PSPACE` / `E \not\subseteq PSPACE`, as framed in `cops.tex` L1386–1396), though does not pin down the exact integer in `{3..8}`.

## 2. Proof Audit (Line-by-Line)
- **Theorem 1 (`PROOF.md` L20–69):**
  - Membership in `PSPACE` (via `APTIME = PSPACE`, round bound `B = 1 + (1 + c(|V_C|-1))|V_R| <= |V|^3`): **SOUND** for both directed and undirected graphs (key diameter-1 observation holds for every SCC of size `<= 2`, Claim 1 fixed-point convergence in `<= |R_a|` rounds holds because `W_t` membership given `U(r)` is independent of `\vec p`, Claim 2 potential decrease holds).
  - **Blocking defect #2 (undirected `PSPACE`-hardness overclaim):** `TARGET.md` L27 and `PROOF.md` L22 claim `Guard[SCC_C <= 2]` is `PSPACE`-complete for *"directed or undirected"* instances (and *"in particular, `Guard[SCC <= 2]`"*). However, Fomin et al. (*Algorithmica* 61(4):839–856, 2011; `cops.tex` L287) proved `PSPACE`-hardness only for *directed* acyclic `V_R` (`cops.tex` L290 only covers the *reverse* game on *unrestricted* undirected graphs). Fix: narrow `PSPACE`-complete to **directed** `Guard[SCC_C <= 2]` / `Guard[SCC <= 2]`, and state that **undirected** `Guard[SCC_C <= 2]` is **in `PSPACE`**.
- **Theorem 2 (`PROOF.md` L73–134):**
  - Construction, double-forcer anti-parking, `r_init` pinning, `RM/RT/CM/RW/CT` simulation, `SCC(G[V_C]) <= 3`, size `O((p+f) log p)` edges (`FORCE_1` uses `O(|S|+m)` edges), length order `n (log n)^3` via `t:stocha` (`n log n`): **SOUND**.
  - **Minor polish #4:** `PROOF.md` L124 opening sentence reads `except F_y if r = RT_y^0` — should read `except F_y if r \in \{Sw_y^0, RT_y^0\}` to match the parenthetical at the end of L124 and `verify.py`.
- **Theorem 3 (`PROOF.md` L138–208):**
  - Construction (`K_R` size `8`, `FLG_R` size `5`, `FLG_C` size `4`, `VAR/CNT/CNT'` size `3`, acyclic gates/enforcers size `1`), double-buffered counter synchronization, phase actions `k = 0..2^L-1`, forced start at `r_init`, and `SCC(G) <= 8`: **SOUND**.
  - **Blocking defect #3 (log-factor error in Theorem 3 size & length order):** `PROOF.md` L172 states `O(p log p)` edges, and `PROOF.md` L140, L208 & `TARGET.md` L29 state total edges `O((p+f) log(p+f))` and length order `n (log n)^3`. Actually, L172 adds `3 * 2^L * L` blockers `BLOCK(r_2^\sigma, E_k \cup \{b'_d\})`, each having `|E_k| = L` edges from `E_k` plus 3 fixed edges, totaling `3 * 2^L * L * (L + 3) = \Theta(p (\log p)^2)` edges (confirmed exactly for `L=3..6` below). Hence total edges are `O((p+f)(\log p)^2)`, encoding is `O(|\mathcal{F}|(\log|\mathcal{F}|)^3)` bits, and composing with `t:stocha` (`n \log n`) gives length order **`n (\log n)^4`** (not `n (\log n)^3`). (Theorem 2 genuinely stays `O((p+f)\log p)` and `n (\log n)^3`.)

## 3. Clean-Room & Author Verification
- **Clean-room script (`scratch/clean_check_samal.py`, written before reading `verify.py`):** exit `0`:
  - `THM1_RANDOM_PASS: 120 graphs (rounds <= B <= |V|^3)`
  - `THM2_SCC_C_PASS: max_scc_C=3 (|V|=65,159, c=4,9)`
  - `THM3_SCC_ALL_PASS: max_scc=8 max_scc_C=5 L172_edges=[(2,3,432,432),(6,4,1344,1344),(14,5,3840,3840),(30,6,10368,10368)]`
- **Author `verify.py` (`.venv/bin/python -B -W error -u targets/samal-1112.6140-guarding-scc-deg/verify.py`, `task-2389`):** exit `0`, duration `54s`:
  - `SUITE 1 PASS: 251 instances (rob=169, cop=82), max_dist/bound=2/3`
  - `SUITE 2 PASS: 41 FormSAT (tau,alpha) instances matched (rob=9, cop=32), SCC(G[V_C])==3, K_2 mutation caught`
  - `SUITE 3 PASS: 6 FormSAT (tau,alpha) instances matched on full SCC(G)<=8 graph (rob=2, cop=4), max_SCC(G)=8, vc_SCCs=[1, 3, 4, 5], FLG_C 3-cycle mutation caught`
  - `ALL SUITES PASS`
- **External AST audit:** `IMPORTS: [('collections', 29), ('itertools', 30), ('random', 31)]`; `AST_BAD: [('op', 0, 'Pow')]` (integer `len(g.verts) ** 3`, zero floating-point).
- **Minor verifier note #5:** `verify.py` `FLG_C` 3-cycle mutation check only asserts edge presence (`"FC_f" in gm.adj["FC_t"]` and `"FC_f" not in g0.adj["FC_t"]`) rather than re-running the game solver on `gm`.

## R2 Verification (`PASS`)
1. `TARGET.md` L15/L19 verified: `arXiv:1112.6140v2` (`2013-11-14`, `cops.tex` L1392–1396) and `L1397`.
2. `TARGET.md` L27 & `PROOF.md` L22 verified: `PSPACE`-complete narrowed to **directed** `Guard[SCC_C <= 2]` / `Guard[SCC <= 2]`; undirected `Guard[SCC_C <= 2]` stated as **in `PSPACE`**.
3. `TARGET.md` L29 & `PROOF.md` L140, L172, L208 verified: `3 \cdot 2^L \cdot L(L+3) = \Theta(p(\log p)^2)` edges, total `O((p+f)(\log p)^2)` edges, `O(|\mathcal{F}|(\log|\mathcal{F}|)^3)` bits, length order **`n (\log n)^4`**.
4. `PROOF.md` L124 verified: `r \in \{Sw_y^0, RT_y^0\}`.
5. `verify.py` re-run (`task-2462`, `.venv/bin/python -B -W error -u`): exit `0`, `50s`, `SUITE 1 PASS: 251`, `SUITE 2 PASS: 41`, `SUITE 3 PASS: 6`, `ALL SUITES PASS`; external AST audit: `IMPORTS: [('collections', 29), ('itertools', 30), ('random', 31)]`, `AST_BAD: []`. (Optional note #5 on `FLG_C` 3-cycle mutation check remains non-blocking.)
- **Gate 1 Verdict: `PASS`.**
