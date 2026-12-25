# Gate 1 Independent Verification — `bachrach-jair3841-cg-nucleolus-nphard`

- **Verifier:** `check-1` (`gemini-flash-next`)
- **Date:** `2026-12-25`
- **Verdict:** **PASS** (0 blocking defects on the Main Theorem / Theorem 1; 2 minor non-blocking cleanup nits in `Lemma 1` hypothesis and `§5` bonus remark prose + `verify.py` `divmod`/`%` disclosure)

## 1. Hygiene, Dedup & Primary Source Verification

- **Files present:** `TARGET.md` (57L), `PROOF.md` (137L), `verify.py` (499L), `notes/novelty-scout-1.md` (25L). No `CONTESTED.md`, no `__pycache__/`, `0` `*.pyc`.
- **Metadata & dedup:** `status: candidate`, `owner: scout-1`, `outcome: proved`, top-level `source`, `identifiers`, `doi`, `vor_url`, `vor_pdf_url`, `license` present. Local dedup clean (`0` collisions). Zero external telemetry/cooldown leaks in `TARGET.md`/`PROOF.md`.
- **Primary VoR PDF verified:** Downloaded `https://www.jair.org/index.php/jair/article/download/10820/25824` (`HTTP 200`, `381,018` B, SHA-256 `1f9c7b487dc9a56edf32a9fb275948b66936d6bf30e7dd79981c2977ef9dc220`, 31 pp.). Visually inspected `page_image` + `page_text` for PDF pp. 1, 25 and `page_text` for pp. 16–19:
  - **p. 281 (PDF p. 1):** *Sharing Rewards in Cooperative Connectivity Games*, Yoram Bachrach, Ely Porat, Jeffrey S. Rosenschein, *JAIR* 47 (2013) 281–311, `Submitted 10/12; published 6/13`, `©2013 AI Access Foundation. All rights reserved.` Exact match.
  - **pp. 296–298 (PDF pp. 16–18):** Confirms `Corollary 4` (poly-time core/veto players) and `Theorem 4` (vertex-cover CGD with `|V_b| = 1`).
  - **p. 305 (PDF p. 25):** Verbatim quote matches `TARGET.md:27` word-for-word (*"Yet another open question is that of computing other game theoretic solution concepts in CGs or restricted CGs. One interesting problem is computing the nucleolus (Schmeidler, 1969) in CGs."* + Footnote 14 on tree CGs).
- **Zuckerman (2007) primary PDF verified:** Downloaded `https://theoryofcomputing.org/articles/v003a006/v003a006.pdf` (`HTTP 200`, `331,689` B). Visually inspected PDF p. 16 (= p. 118, proof of Theorem 1.2): confirms deterministic polynomial-time reduction yielding $N$-vertex $G'$ with $x \in L \implies \chi_f(G') \le N^\varepsilon$ and $x \notin L \implies \alpha(G') \le N^\varepsilon \implies \chi_f(G') \ge N^{1-\varepsilon}$ verbatim.

## 2. Independent Line-by-Line Proof Audit

- **§1 (Preliminaries & $\chi_f$ LP duality):** Verified strong LP duality (feasible & bounded), `E_H ≠ ∅ ⇒ χ_f(H) ≥ 2`, induced subgraph monotonicity, isolated-vertex deletion invariance when `E_H ≠ ∅`, `χ_f(K_r) = r` (`r ≥ 2`), and `e(∅, p) = e(V_s, p) = 0 < ε^*`. Sound.
- **§2 (Lemma 1 & Lemma 2):**
  - **Lemma 1:** Connectedness, `v(C) = 1 ⟺ C ∈ VC(H)`, `v(V_H) = 1`, no veto player, and empty core hold for all simple `H` with `|E_H| ≥ 2` and no isolated vertices. *(See Nit 1 below for `v({u}) = 0` on stars `K_{1, m}` — unaffected in Theorem 1 since `G^* = G ⊔ K_r` has `τ(G^*) ≥ 2` unconditionally!)*
  - **Lemma 2:** Both (1) dual-LP upper bound `min_{C ∈ VC(H)} p(C) ≤ α(1 - 1/χ_f(H))` with equality at `(α / χ_f(H)) y^*` and (2) `K_r` strict equality characterization `p_w = α/r` are exact. Sound.
- **§3 (Theorem 1 — Disjoint-Union Separation):** Verified lower bound Eq. (1) over ALL pre-imputations `p ∈ I^*(v)` (allowing negative coordinates `S_-`, `s = -∑_{S_-} p_u ≥ 0`, `α + β = 1 + s`, induced subgraphs `G_+, K_+` handling `E = ∅` cleanly), yielding `max e(D, p) ≥ ε^* + sε^* ≥ ε^*`; achievability inside `I(v)` for both `χ_f(G) ≤ r` and `χ_f(G) > r`; and equality analysis forcing `s = 0` (`p ≥ 0`), unique `p^* = (0_V, (1/r)_W)` when `χ_f(G) < r`, and `p_W = 0` when `χ_f(G) > r`. Sound.
- **§4 (Reduction from Zuckerman 2007):** Verified `ε = 1/4`, `N < 16` constant lookup (`K_2 ⊔ K_3` vs `K_4 ⊔ K_3`), `E(G') = ∅` (`χ_f = 1 < 2 ≤ N^{1/4}` ⇒ `x ∈ L`), isolated-vertex deletion for `E(G') ≠ ∅`, `r = ⌊N^{1/2}⌋`, exact gap `N^{1/4} < r < N^{3/4}` for all `N ≥ 16`, polynomial size (`|V_s| ≤ N + N^{1/2}`, `|V_p| = O(N^2)`, `|V_b| = 1`), and decision via `p^*(w_1) > 1/(2r)` (or `ε_min = 1/r`), covering nucleolus, pre-nucleolus, any least-core (pre-)imputation, additive error `< 1/(2r)`, and `ε_min`. Sound.

## 3. Minor Non-Blocking Nits & `verify.py` Disclosure

1. **`PROOF.md:40` (`Lemma 1` hypothesis for `v({u}) = 0`):** States every simple `H` with `|E_H| ≥ 2` has `v({u}) = 0`. For stars `K_{1, m}` (`m ≥ 2`, `τ(H) = 1`), the center `u` covers all edges so `v({u}) = 1` (confirmed by `LEMMA1_STAR_CATCH_CONFIRMED` — core is still empty since `V_H \ {u}` is still a vertex cover). Adding `τ(H) ≥ 2` (no single vertex covers all edges) makes Lemma 1 exact; **Theorem 1 is completely unaffected** because `G^* = G ⊔ K_r` (`E(G) ≠ ∅`, `r ≥ 2`) always has disjoint edges in `G` and `K_r`, so `τ(G^*) ≥ 2` and `v({u}) = 0` always hold.
2. **`PROOF.md:119` (`§5` bonus remark prose & proof slip):** The statement (`p^*_u = 1/|I_veto|` on `I_veto`, `0` elsewhere) is **true**, but the parenthetical proof contains internal draft phrasing (`"— wait: ... ! Wait: ... !"`) and writes `C = V_s \ {u^*}` for excess `-min_{u ∈ I_veto} p_u` instead of `C = {u^*} ∪ T` (`T ⊆ V_s \ I_veto`, when `|I_veto| ≥ 2`), and omits noting that losing coalitions with `C ∩ I_veto = ∅` also give `e = 0` with constant count `2^{|V_s| - |I_veto|}`.
3. **`verify.py` external strict AST audit (disclose at G5):** `EXT_AST_HITS: [('Import', 24, ['ast']), ('Import', 25, ['itertools']), ('Import', 26, ['pathlib']), ('Name', 78, 'divmod'), ('BinOp', 334, 'Mod'), ('BinOp', 72, 'Mod'), ('Name', 400, 'divmod'), ('BinOp', 372, 'Mod')]` — pure-integer `divmod` at L78, 400 and `%` at L72, 334, 372. Zero floats, zero `Div`/`FloorDiv`/`Pow`.

## 4. Independent Clean-Room Check & `verify.py` Execution

- **Clean-room script (written blind before reading `verify.py`, exact `Fraction`):** `scratch/check_bachrach13.py`, run with `.venv/bin/python -B -W error -u`:
  ```
  LEMMA1_STAR_CATCH_CONFIRMED K12 v({center})=1 core=empty
  SEP_CASE_OK K2_K3 n=5 eps=1/3 neg_ex=8/15
  SEP_CASE_OK K4_K3 n=7 eps=1/4 neg_ex=9/20
  SEP_CASE_OK C5_K3 n=8 eps=1/3 neg_ex=8/15
  SEP_CASE_OK C5_K2 n=7 eps=2/5 neg_ex=3/5
  GAP_INTEGERS_OK N=16..10000
  NONEMPTY_CORE_BONUS_OK
  CLEAN_ROOM_BACHRACH13_OK
  ```
- **Finder's `verify.py` (499L, read in full), executed with `.venv/bin/python -B -W error -u targets/bachrach-jair3841-cg-nucleolus-nphard/verify.py`:** exit `0`:
  ```
  AST_SELF_AUDIT=PASS
  THEOREM1_K2_K3=PASS branch=chi<r n=5 coalitions=32 eps*=1/3
  THEOREM1_C5_K3=PASS branch=chi<r n=8 coalitions=256 eps*=1/3
  THEOREM1_K4_K3=PASS branch=chi>r n=7 coalitions=128 eps*=1/4
  THEOREM1_D4_K4=PASS branch=chi<r n=8 coalitions=256 eps*=1/4
  THEOREM1_K4pendant_K3=PASS branch=chi>r n=8 coalitions=256 eps*=1/4
  GAP_INEQUALITY=PASS N_range=16..10000
  NONEMPTY_CORE_BONUS=PASS cases=2
  ALL_CHECKS=PASS
  ```
- **Hygiene after run:** `0` `__pycache__` / `*.pyc` in `targets/bachrach-jair3841-cg-nucleolus-nphard/`.

## 5. Gate 2 Routing Note

- `notes/novelty-scout-1.md` cleared `CR=9`, `OCv2=9`, `S2=18` + 3 OA citers + Zuckerman 2007 p. 118 (no `OA` due to `429`). Please run `MD`/`Palomar`/`LTS`/`HEX`/`ZN`/`HAL`/`DC`/`GH` and check the non-arXiv `S2` citers listed there (`Molinero–Riquelme–Serna 2015`, `Greco–Lupia–Scarcello 2020`, `Bachrach et al. AAMAS 2014`, `Lesca–Perny–Yokoo 2017`) and classic simple/vertex-cover nucleolus hardness papers.
