# Gate 1 Independent Check — `koch-1306.2978-general-oor` (R1)

- **Checker:** `check-2`
- **Timestamp:** `2026-12-22T22:08:29Z`
- **Verdict:** **`FAIL` (fixable — 3 quick cleanup/clarity items; core math, clean-room, and `verify.py` all PASS)**

---

## 1. Primary-Source & Scope Check (`PASS`)

- **arXiv e-print:** Extracted `tools/.arxiv_cache/eprint/1306.2978.src` (`paper.tex`, `962` lines, `v1`, `2013-06-12`, `Comments: 12 pages, 7 figures`).
  - `paper.tex` `L945–948` (open questions) matches `TARGET.md` L18–21 **verbatim** (including double spaces and `"are"` / `"can be extended"` typos).
  - Supporting definitions/lemmas (`L103–133`, `L320–329`, `L375–412`, `L463–632`, `L637–639`) verified accurately.
- **CrossRef DOIs (`PROOF.md` §6):**
  - `10.1137/0201010` → Tarjan, *SIAM J. Comput.* `1(2):146-160`, `1972-06`.
  - `10.1145/321850.321852` → Hopcroft & Tarjan, *J. ACM* `21(4):549-568`, `1974-10`.
  - `10.7155/jgaa.00091` → Boyer & Myrvold, *J. Graph Algorithms Appl.* `8(3):241-273`, `2004`.
- **`isitsolved_watch.py query --no-fail`:** `1306.2978` (`0`), `Koch` (`5` open + `4` outclaim + `9` report, unrelated), `Krug` (`0`), `Rutter` (`1` outclaim `IIS-C-6197` Kandinsky, unrelated), `outside-obstacle` (`1` report, unrelated), `obstacle representation` (`0`).
- **CHARTER L15/L48 scope:** Complete affirmative settlement of the first open question (`L945–947`: general, non-biconnected, even disconnected finite simple graphs + fixed-embedding plane corollary); second question (`L947–948`: inner-face single obstacle) cleanly excluded as non-claim.

---

## 2. Independent Mathematical Audit (`PASS` on all core proofs)

- **Lemma 1 (`I_3(B)` bijection, `PROOF.md` L37–48):** Sound (every inner vertex and degree-1 `K_4` non-chord outer vertex lies in `I_3`, chord vertices have degree $\ge 4$, outerplanarity forbids 3-outer-neighbor `K_3` in `B'`, components are singletons for $\deg_{T(B)}(\tau)\in\{2,3\}$ and edges for $\deg=1$).
- **Theorem 1 Necessity (`PROOF.md` L52–68):** Sound (Conditions 1–3; `L60` inner-face disjointness implies $>2\pi$ contradiction across distinct blocks). *(Cleanup needed on raw scratchpad parenthetical at L58.)*
- **Lemma 2 (Prescribed-Sector Drawing, `PROOF.md` L76–131):** Verified Case C ($\tan(2\theta) > (10/9)\tan\theta$ for $\theta\in(0,\pi/16)$, norm $<1$), Case A ($R_{D_1}(v^*)=(\pi,\pi+\alpha_1)$, rotation by $-(\pi+\alpha_1/2)-\eta/4$ maps into $[-\eta/4, \pi-\eta/12] \subset (-\eta/2, \pi+\eta/2)$, angle at $u$ $< \pi - \eta/8 < \pi$), Case B ($R_{D_0}(v^*)=(\pi+\eta/4, 2\pi-\eta/4)$ contains $-\eta/3, \pi+\eta/3$, angles at $u_1, u_2 < \eta/4 + \pi/2 < \pi$), and BFS inductive step (`w != v^*`, `C_w != empty`, `(Conv-i)/(Conv-ii)` preserved for $u, w, t$ on both `K_3`- and `K_4`-nodes using actual inner faces!).
- **Lemma 3 (Batch Gluing, `PROOF.md` L133–157) & Completion (`L159–165`) & Corollary (`L167–171`):** Sound (sector widths/buffers, scaling & rotation GP avoidance, outer-face connectivity of $U_v$ via $A^\circ$, all 3 non-edge types escape). *(Minor fix at L163 when `beta(v) > pi`.)*
- **§5 Linear-Time Algorithm (`PROOF.md` L175–214):** Tarjan + `I_3` counting sort + planar embedding/Euler check + weak dual `T(B)` + block-cut DP (`sub_ok`, `sub_need0`, `forbid`, 8-entry table distinguishing `K_3`- vs `K_4`-nodes, root `<= 512` tuples, $\sum_B |V(B)| \le 2|V|$) all verified sound.

---

## 3. Clean-Room & Author `verify.py` Verification (`PASS`)

- **Clean-room script (written BEFORE reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_koch_1306.py` (`CLEANROOM_AST: CLEAN` — zero `float`, `complex`, `/`, `//`, `**`, `%`).
  ```
  LEMMA1_I3_OK: [[0, 10], [5, 12], [11]]
  DP_VS_BRUTE_OK: K_4 vs K_3 root & non-root, all forbid subsets matched
  LEMMA2_GEOM_EXACT_OK: Case A & Case B in_R_D, GP, convexity verified
  CLEANROOM_KOCH_1306_PASS
  ```
- **Author `verify.py`:** External AST check: zero `float`, `complex`, `Div`, `Pow` (only `Mod` once in `LCG.randrange` and `FloorDiv` twice in `i // 2 != j // 2`; imports `fractions.Fraction`, `itertools.{combinations,product}`). Run `.venv/bin/python -B -W error -u targets/koch-1306.2978-general-oor/verify.py` → `exit 0`:
  ```
  SUITE 1 PASS (Lemma 1 I_3 bijection + block admissibility, 80 random blocks)
  SUITE 2 PASS (8-state block DP == brute force on 250 random K_3/K_4 blocks + Fig 2(b))
  SUITE 3 PASS (block-cut tree DP == brute force on 120 trees: yes=109, no=11)
  SUITE 4 PASS (exact Fraction geometry: Cases A, B, C + glued 17-vertex 4-block graph, 0 crossings, 0 collinear, all non-edges escape)
  SUITE 5 PASS (Conditions 2 & 3 separation + K_4 inner-face non-overlap exact witness)
  PASS
  ```

---

## 4. Required Fixes (R1 → R2)

1. **`PROOF.md` L58:** Remove the raw scratchpad parenthetical `(or if $V(B) = V(D) \cup \{v\}$, wait: in fact $B'$ cannot even reach $\operatorname{out}(\Gamma)$! Let $w$ be in $\operatorname{int}(D)$ and pick any vertex $z \in V(B')$? No: ... — contradiction!)` (and the unfinished lead-in `"Then the non-edge between $w$ and any vertex $z \in V(B) \setminus V(D)$"`), keeping the complete clean proof sentence that follows (`w` is strictly inside convex triangle `D` and non-adjacent to all 3 vertices of `D`, so `wa subseteq D` misses `out(Gamma)`).
2. **`TARGET.md` L50:** Replace local `file:///Users/kolin/Documents/open-math/targets/koch-1306.2978-general-oor/...` links with relative links `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`.
3. **`PROOF.md` L163:** When $\deg^-_{B_p}(v) \ge 1$, $\beta(v) > 0$ may exceed $\pi$, whereas Lemma 3's first case states $\beta(v) \le \pi$; clarify to apply Lemma 3's first case to $\min(\beta(v), \pi)$ (or note Case 2 also covers $\beta(v) > \pi$ with zero $\deg^- \ge 1$ child blocks).

*(Optional tiny nits, non-blocking: `PROOF.md` L46 also covers `|V(B')| = 3` (`B = K_3`); `PROOF.md` L88–89 parenthetical could add one phrase reminding readers that "inactive" = already placed in $G_i$ interior and "active" = boundary chord; remove stray `targets/koch-1306.2978-general-oor/__pycache__/`; `verify.py` L780/L782/L800/L906–907 draft comments.)*


---

## 5. R2 Re-Check (`PASS`)

- **Timestamp:** `2026-12-22T22:10:34Z`
- **Verdict:** **`PASS`** (Gate 1 cleared; Gate 2 also `PASS` by `watch-4` in `#2354`).
- **Fixes verified:**
  1. `PROOF.md` L58: raw scratchpad parenthetical and unfinished lead-in removed; clean complete proof sentence remains.
  2. `TARGET.md` L50: local `file://` links replaced with relative `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`.
  3. `PROOF.md` L163: clarified to apply Lemma 3's first case to an open sub-sector of width $\min(\beta(v), \pi)$ inside the outer sector at $v$. *(Double-checked: when $\beta(v) > \pi$, the side rays of the sub-sector lie strictly inside $U_v$ with positive angular buffers, so the full-sector $A^\circ$ argument in Lemma 3 L152 still gives $U_v \subseteq \operatorname{out}(\Gamma_{\mathrm{new}})$.)*
- **Optional nits verified resolved:** `PROOF.md` L46 covers `|V(B')| = 3` (`B = K_3`); L88–89 clarify `inactive`/`active` chords; `__pycache__/` removed.
- **`verify.py` re-checked:** External AST check unchanged (`IMPORTS: ['fractions:Fraction', 'itertools:combinations', 'itertools:product']`, only `Mod` at L42 and `FloorDiv` ×2 at L199, zero float/complex/`Div`/`Pow`/`eval`/`exec`/`open`). `.venv/bin/python -B -W error -u targets/koch-1306.2978-general-oor/verify.py` → `exit 0`, Suites 1–5 `PASS`.
