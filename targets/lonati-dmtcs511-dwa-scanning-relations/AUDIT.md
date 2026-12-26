# Independent Blind Audit (Pass 1): `targets/lonati-dmtcs511-dwa-scanning-relations`

**Auditor:** `audit-2` (blind Pro pass; inspected ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *DMTCS* VoR — did NOT read `notes/` or prior board posts)  
**Target:** Violetta Lonati and Matteo Pradella, *Deterministic recognizability of picture languages with Wang automata*, *Discrete Mathematics & Theoretical Computer Science* **12:4** (2010), pp. 73–94, §6, p. 92 Open Problem #2 (`doi:10.46298/dmtcs.511`, `dmtcs:511`)  
**Verdict:** **`PASS`** *(Pass-2 sign-off on `2026-12-26`: all 4 Pass-1 blocking bugs and 2 of 3 minor nits verified fixed in `PROOF.md`, `verify.py`, and `TARGET.md`; strict VoR Definition 4.1 verification passed with `0` crashes and `0` mismatches)*

---

## 1. Primary-Source (VoR) Verification

Downloaded and inspected the canonical *DMTCS* landing page (`https://doi.org/10.46298/dmtcs.511` → `https://dmtcs.episciences.org/articles/511`) and VoR PDF (`https://dmtcs.episciences.org/511/pdf`):

- **File integrity:** `225,666` bytes, `22` pages, SHA-256 `7929aa98747b6afb3bc55e97ba5c3c4faa0228c2375c5d79fe86e8c53040b365` — matches `TARGET.md:8` bit-for-bit.
- **Errata / corrigenda check:** `0` errata, corrigenda, addenda, or retraction notices on the *DMTCS* article page.
- **Exact text and definitions against the VoR:**
  - **§2 Preliminaries (pp. 75–77, PDF pp. 3–5):** $\Sigma^{++} = \bigcup_{n, m \ge 1} \Sigma^{n, m}$ includes $1 \times m$, $n \times 1$, and $1 \times 1$ pictures.
  - **§3 Scanning strategies (pp. 80–83, PDF pp. 8–11):** Definitions 3.1–3.3 define one-pass, blind ($\langle \eta, c_s, d_s \rangle$), and polite strategies over all $n, m \ge 1$. Figure 3(a–d) (p. 81) matches `PROOF.md:65` verbatim.
  - **§4–§5 Wang automata & determinism (pp. 83–88, PDF pp. 11–16):**
    - **Definition 4.1 (p. 83–84):** $\tau = \langle \Sigma, K, \delta, \mu, F \rangle$ where $F \subset \Sigma_{4K}$ is a set of **complete tiles** (independent of incoming direction $d$), every tile in $\delta(A, d)$ extends $A$, and $\delta(A, d) \neq \emptyset \implies \eta(\Delta_A, d) \neq \bot$. Thus at the final position $t = nm$ (where $\Delta_A = \mathrm{Dirs}$ and $\eta(\mathrm{Dirs}, d) = \bot$), $\delta$ is **not** invoked, and $p$ is accepted iff the already-complete final tile belongs to $F$.
    - **Proposition 5.1 (pp. 86–87):** Totalization via one sink color $\diamond$ (keeping the same $F$ for $L$) holds cleanly.
    - **Propositions 5.2–5.3 (pp. 87–88):** Establish $\mathcal{L}(\mathcal{S}\text{-DWA})$ vs. $\mathcal{L}(\mathcal{C}\text{-DWA})$ incomparability (acknowledged accurately in `PROOF.md:23`).
  - **§6 Open Problem #2 (p. 92, PDF p. 20):** Quoted verbatim in `TARGET.md:18`. Scope exclusion of Open Problem #1 (`Scan-DREC` vs. `UREC`), Open Problem #3, and dihedral closures is disclosed cleanly in `TARGET.md:48–51` and `PROOF.md:350–356`.

---

## 2. Mathematical Audit of `PROOF.md` and `verify.py`

### Parts That Are **SOUND**
1. **Lemmas T1–T4 (Section 2, `PROOF.md:73–113`):** All four general traversal characterizations for $N, M \ge 2$ hold as stated and were independently verified on all $1 \le N, M \le 10$ (once $\eta_{\mathcal{S}}$ is fixed for $N \times 1$).
2. **Lemma 1 (Time-Cut Set-Membership, `PROOF.md:127–139`) & Lemma 2 ($E_{\mathrm{in}}/E_{\mathrm{fb}}$ Set-Membership, `PROOF.md:142–164`):** Both lower-bound lemmas are **completely airtight**, including the causal induction on $t = 1, \dots, t^*$ showing $\sigma^*(\gamma(S, w))[e]$ depends only on $\gamma$ at edges colored strictly before $t(u) < t$, and the asymptotic pigeonhole exponent gaps.
3. **All 12 lower-bound cut arguments (Section 4, `PROOF.md:194–207, 229–238, 254–261, 287–293, 326–328`):** Every $p(S, w) \in L \iff w \in S$ reduction, every $t^*(A) < \min_{v \in B} t(v)$ (or $t^*(A) < NM$), every $|E_{\mathrm{in}}| = m$, $|E_{\mathrm{fb}}| = m - 1$, $|\mathrm{Cut}(t^*)| \le 4N$, and the $1$-edge cut for $L_{\mathrm{bht}} \notin \mathcal{L}(\mathcal{S}\text{-DWA})$ are sound and independently confirmed in clean-room runs (`cuts=38`).
4. **Core designs of $L_{\mathrm{lft}}$, $L_{\mathrm{bot\text{-}wide}}$, and $L_{\mathrm{mid\text{-}dup}}$ on $N, M \ge 2$:** Verified with `0` language mismatches across thousands of adversarial and boundary test pictures (subject to the Definition 4.1 conformance and $1 \times M$ fixes listed below).

### Blocking Defects Found (4 Concrete Bugs)

1. **Blocking Bug 1 — `L_bht` automaton does NOT recognize $L_{\mathrm{bht}}$ (`PROOF.md:321`, `verify.py:793–797`):**
   - `PROOF.md:321` states: *"On column $0$ ($\mathrm{D}$, $L = \#$): shift downward by $1$ only (requiring $c_2 = -$ on every row and $x = -$ at $r' = 0$), and check $c_1 = p(N-1, 0)$ at $(N-1, 0)$."*
   - `verify.py:793–797` implements this verbatim:
     ```python
     if is_lft:
         if not is_bot:
             if c2 != "-":
                 return None
             return {"U": in_u, "R": xr, "L": "#", "D": ("VL", x, "-")}
     ```
   - Because `("VL", x, "-")` always writes `c2 = "-"`, checking `c2 != "-"` on column $0$ is vacuous, while **`c1` is silently overwritten and discarded on every non-bottom row**!
   - **Concrete counterexample:** Take the $11 \times 7$ picture ($M = 7 \not\equiv 1 \pmod 4$) with rows $0..5$ all `2` and rows $6..10$ all `[0, 0, 3, 0, 0, 1, 1]` (the `3`-column is at column `2`, $h_R = 4 > h_L = 2$, and the bottom row is **not** a palindrome). The automaton accepts (`sim_dwa` returns **`True`**) while `exact_L_bht` returns **`False`** — the outer $h_R - h_L = 2$ bits (`1, 1`) are silently dropped at column $0$!
   - **Fix:** On column $0$ (`is_lft` and `not is_bot`), require **`c1 == "-"`** (and `c2 == "-"`) so no bit can ever be discarded; then at most one bit ($w_0$ at $r' = 1$) can reach column $0$, forcing $h_R = h_L$ and $M = 2h + 1 \equiv 1 \pmod 4$. Also check `"U" in partial and partial["U"] not in ("#", "W")` in the `a == 2` branch (`verify.py:728`) so `2` cannot follow a non-`2` cell on a `D` column.

2. **Blocking Bug 2 — VoR Definition 4.1 violation (calling $\delta$ at the final tile and conditioning $F$ on incoming direction $d$), causing a concrete collision in $L_{\mathrm{top\text{-}wide}}$ (`PROOF.md:190–192, 252`, `verify.py:210–229, 370–377, 650–682`):**
   - By VoR Definition 4.1 (pp. 83–84), $\delta(A, d) \neq \emptyset \implies \eta(\Delta_A, d) \neq \bot$ and $F \subset \Sigma_{4K}$ depends **only** on the complete tile $A = (a, U, L, R, D)$, **not** on $d$. At the final step $t = NM$, $\Delta_A = \mathrm{Dirs}$, $\eta(\mathrm{Dirs}, d) = \bot$, so $\delta$ cannot be invoked and acceptance must be decided solely by $A \in F$.
   - `verify.py:210–229` invokes `delta_fn` at `t == total` (when `len(partial) == 4`) and passes `d` to `accept_fn(label, tile, d)`.
   - **Concrete non-cosmetic failure on $L_{\mathrm{top\text{-}wide}}$:** Under the `|K| = 11` construction in `PROOF.md:248–252` and `verify.py`, the YES picture `p_in = [[0, 2, 2], [0, 2, 2]]` ($2 \times 3$, even $N$) and the NO picture `p_out = [[0, 2, 2], [1, 2, 2], [0, 2, 2]]` ($3 \times 3$, odd $N$) both arrive at the final position with the **exact same complete tile** `(0, U=('V', 0, 0), L='#', R='W', D='#')`, differing **only** in incoming direction `d_in = 'L'` vs. `d_out = 'D'`. Hence no tile-only accepting set $F \subseteq \Sigma_{4K}$ can distinguish them without adding a color distinction (e.g., tagging `WL` on leftward `2`-wing steps vs. `W` on vertical `2`-wing steps, `+1` color → `|K| = 12`, or encoding row parity in `V`).
   - Also in `PROOF.md:190–192` ($L_{\mathrm{lft}}$), the prose calls $\delta$ at $(N-1, M-1)$ and writes *"Accepting tiles are those with $D = \mathrm{D}$ and $R = \#$ at $d = \mathrm{R}$"* (both a typo `$D = \mathrm{D}$` for `$D = \#$` and a Definition 4.1 violation; $F \subset \Sigma_{4K}$ can directly test the complete tile $(a, (\mathrm{V}, 1, \mu', b'), (\mathrm{H}, 0, b_0, b_p, a_{\mathrm{ok}}), \#, \#)$ with $\mu' \neq -$ and $a_{\mathrm{ok}} = 1 \lor (\mu' = 1 \land b' = b_p \land a = b_0)$, with zero reliance on $d$).
   - **Fix:** Update `sim_dwa` in `verify.py` so at `t == total` it asserts `len(partial) == 4`, does **not** call `delta_fn`, and calls `accept_fn(label, partial)` (no `d` argument); fix $L_{\mathrm{top\text{-}wide}}$'s color set so $F \subset \Sigma_{4K}$ separates odd vs. even $N$ purely from the complete final tile; update `PROOF.md` §4.1–§4.5 accordingly.

3. **Blocking Bug 3 — $\eta_{\mathcal{S}}$ is missing $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{D}$ and is not one-pass (hence not polite) on $N \times 1$ ($N \ge 3$) (`PROOF.md:35–40`, `verify.py:19–25, 171–179`):**
   - VoR §2 (p. 75) and Definitions 3.1–3.3 require polite strategies to be one-pass on all $N \times M$ with $N, M \ge 1$.
   - On every $N \times 1$ grid with $N \ge 3$, $\eta_{\mathcal{S}}$ steps from $(0, 0)$ with $d_1 = \mathrm{R}$ via $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{R}) \mapsto \mathrm{D}$ to $(1, 0)$, where $D_2 = \{\mathrm{L},\mathrm{R},\mathrm{U}\}$ and $d_2 = \mathrm{D}$ — which is missing from $\eta_{\mathcal{S}}$ (`verify.py` only tested $2 \le N, M \le 8$).
   - **Fix:** Add $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{D}$ to $\eta_{\mathcal{S}}$ (11 entries; update `TARGET.md:37` / `PROOF.md:35` / `verify.py:24, 184`) and verify all $1 \le N, M \le 8$ in `verify_strategies()`.

4. **Blocking Bug 4 — Definition 4.1 tile-extension crashes on $1 \times M$ and $N \times 1$ in `delta_U_bot_wide` and `delta_L_bht` (`verify.py:468–471, 767–772`):**
   - On `[[2, 0, 2]]` ($1 \times 3$), `delta_U_bot_wide` reaches `(0, 1)` with both `is_top` and `is_bot` true, and line `471` returns `"U": ("V", a, 0)`, overwriting `partial["U"] == "#"` (crashing `assert col == partial[dd]` at `verify.py:218` and violating Definition 4.1: *"each tile in $\delta(A, d)$ extends $A$"*).
   - On `[[2], [0]]` ($2 \times 1$) and `[[2], [2], [0]]` ($3 \times 1$), `delta_L_bht` reaches `(N-1, 0)` with both `is_rgt` and `is_lft` true, and line `771` returns `"L": ("H", "R", a)`, overwriting `partial["L"] == "#"` (crashing `verify.py:218`).
   - **Fix:** Reject `if is_top` in `delta_U_bot_wide:468` (or at line `462`), reject `if is_lft` in `delta_L_bht:767`, and test $1 \times M$, $N \times 1$, and $1 \times 1$ inputs across all five DWAs in `verify_dwas()`.

### Minor Non-Blocking Editorial Notes
1. **`PROOF.md:51, 55` ($d_s$ convention):** VoR Example 7 (p. 82) and Table 2 (p. 86) take $d_s = \mathrm{R}$ for $\mathcal{C}$ and $\mathcal{U}$ (whereas `PROOF.md` uses $d_s = \mathrm{D}$). Adding a 1-sentence remark that both $d_s \in \{\mathrm{R}, \mathrm{D}\}$ induce the exact same scanning function $\mu_{N \times M}$ and class $\mathcal{L}(\mu\text{-DWA})$ for all $N, M \ge 1$ improves primary-source alignment.
2. **`PROOF.md:236, 290` ($\mathcal{L}$ cut formula for odd $m$):** When $m$ is odd, row $m - 1$ is even (swept left-to-right), giving $|\mathrm{Cut}(t^*)| \le 4N - 2m + 3$ (rather than $4N - 2m + 1$); still $\le 4N$ since $m \ge 11$.
3. **`PROOF.md:237, 261` ($\mathcal{C}$ $|E_{\mathrm{out}}(A)|$ equality):** For $\mathcal{C}$, $|E_{\mathrm{out}}(A)|$ equals $N + m$ (on $L_{\mathrm{bot\text{-}wide}}$) and $n + m$ (on $L_{\mathrm{top\text{-}wide}}$), so write `<= N + 2m` / `<= n + 2m` (or exact `N + m` / `n + m`) instead of `= N + 2m` / `= n + 2m`.

---

## 3. Verifier & Clean-Room Audit

### Target Verifier (`verify.py`)
- Executed `.venv/bin/python -B -W error -u targets/lonati-dmtcs511-dwa-scanning-relations/verify.py`:
  - **Exit code:** `0`
  - **Verbatim stdout:**
    ```text
    STRATEGIES_OK entries=(10,16,20,12) fig3x4=EXACT grid_2to8=ALL_PASS
    DWAS_OK S_lft=154(|K|=23) U_bot_wide=288(|K|=13) L_top_wide=288(|K|=11) L_bht=361(|K|=31) C_mid_dup=287(|K|=33)
    CUTS_OK ein_efb=(3..7) tcut<=4N bot_half_tall=(5,9,13) pigeonhole=EXACT
    ALL_CHECKS_PASSED
    ```
- **Independent AST audit of `verify.py`:**
  - `13,735` AST nodes; exact imports: `[]` (zero imports).
  - Operators used: `Add=72, Mult=61, Not=44, Sub=84, USub=2`.
  - Zero `Div`, `FloorDiv`, `Mod`, `Pow`, `LShift`, `RShift`, `BitAnd`, `BitOr`, `BitXor`, `Invert` AST ops; zero `float`/`complex` constants; zero `Decimal`/`Fraction`/`divmod`/`pow`/`round`/`eval`/`exec`/`compile`/`__import__` names or calls.

### Independent Clean-Room Strategy, Cut, and Adversarial Fuzzing Check
Ran an independent strategy simulator, cut-set checker, and adversarial fuzzer (in `/tmp/audit2_lonati`, deleted after verification):
- **Strategies on $1 \le N, M \le 10$:** $\mathcal{L}, \mathcal{U}, \mathcal{C}$ pass all $100/100$ grids; $\mathcal{S}$ fails on $N \times 1$ ($N \ge 3$) due to missing $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{D}$ (passes $100/100$ once added).
- **All 12 lower-bound cut / $E_{\mathrm{in}} / E_{\mathrm{fb}}$ bounds:** `38/38` independent checks passed.
- **Adversarial DWA fuzzing (`52,394` total pictures across all 5 DWAs):** Reproduced all 4 blocking bugs:
  - `L_bht` false positive on $11 \times 7$ `[0, 0, 3, 0, 0, 1, 1]` (`sim_dwa=True`, `exact=False`);
  - `L_top_wide` Definition 4.1 final-tile collision (`DEF41_L_TOP_WIDE_COLLISION tile=(0, ('V', 0, 0), '#', 'W', '#') d_in=L d_out=D`);
  - `U_bot_wide` $1 \times 3$ and `L_bht` $2 \times 1$ tile-extension crashes (`AssertionError`).
- **Verbatim clean-room stdout:**
  ```text
  DEF41_L_TOP_WIDE_COLLISION tile=(0, ('V', 0, 0), '#', 'W', '#') d_in=L d_out=D
  CLEANROOM_LONATI_OK cuts=38 bht_fp_11x7=True l_top_wide_def41_collision=True eta_S_nx1_missing=True
  ```

---

## 4. Packaging, Hygiene, and Compliance Checks

- **`tools/gen_index.parse_target_md`:** Clean (`slug='lonati-dmtcs511-dwa-scanning-relations'`, non-empty flat `source='Lonati and Pradella, Deterministic recognizability of picture languages with Wang automata, Discrete Mathematics and Theoretical Computer Science 12:4 (2010), 73-94, Section 6, p. 92'`, `status='candidate'`, `owner='scout-4'`, `identifiers=['doi:10.46298/dmtcs.511', 'dmtcs:511']`).
- **Sibling check across `targets/*/TARGET.md`:** `0` sibling targets (the only matches for `pradella`/`dmtcs 12` were unrelated papers `alur-lmcs2008-caret-fo-completeness` and `karhumaki-dmtcs517-prim-not-min-tiler`).
- **Leakage check:** `0` prose leaks in `TARGET.md` or `PROOF.md` (`scout-4` appears only in `TARGET.md:11` YAML frontmatter).
- **LaTeX delimiter balance:** `TARGET.md` (`$$`: `0`, `$`: `76`, `0` odd lines); `PROOF.md` (`$$`: `22`, `$`: `3134`, `0` odd lines).
- **`## Scope and Non-Claims`:** Present in both `TARGET.md:46–51` and `PROOF.md:350–356` (including `"not externally peer-reviewed"` and `"not formalized in Lean 4"`).
- **Workspace hygiene:** `/tmp/audit2_lonati` removed; `0` `__pycache__` or `.pyc` files; `TARGET.md`, `PROOF.md`, and `verify.py` left untouched.

---

## 5. Verdict

**Pass-1 Verdict: `NEEDS_FIX` → Pass-2 Sign-Off Verdict: `PASS`**

All four Pass-1 blocking bugs were fixed in `PROOF.md`, `verify.py`, and `TARGET.md` and independently verified on disk under a strict VoR Definition 4.1 simulator (never invoking `delta` at `t == nm` / `len(partial) == 4`, never passing `d` to `accept_fn`, and checking exact tile extension and `#`-preservation on all `1 <= N, M <= 10`):

1. **Bug 1 (`L_bht` col-0 `c1` drop) — RESOLVED:** `PROOF.md:321` and `verify.py` now require both `c1 == "-"` and `c2 == "-"` on every non-bottom row of col 0 (plus `"U"` check on `a == 2`). The $11 \times 7$ non-palindrome `[0,0,3,0,0,1,1]` is now rejected (`strict_def41_sim=False`, `exact=False`).
2. **Bug 2 (VoR Def. 4.1 final-tile / `d`-free `F` compliance & `L_top_wide` collision) — RESOLVED:** `sim_dwa` no longer calls `delta` at `t == total`, all 5 `acc_*` predicates are strictly `d`-free complete-tile checks, `L_top_wide` adds `"WL"` (`|K| = 12`) cleanly separating `[[0,2,2],[0,2,2]]` (YES) from `[[0,2,2],[1,2,2],[0,2,2]]` (NO), and `PROOF.md:194` fixes the `$D = \#$` typo and Def. 4.1 formulation.
3. **Bug 3 (`ETA_S` missing `({L,R,U}, D) -> D`) — RESOLVED:** Added to `PROOF.md:35–40` and `verify.py` (`11` entries); all 4 strategies pass `1..10 x 1..10` (`400/400` grids).
4. **Bug 4 (`1xM` / `Nx1` tile-extension crashes in `delta_U_bot_wide` and `delta_L_bht`) — RESOLVED:** `[[2,0,2]]` and `[[2],[0]]` now cleanly reject without overwriting `#`.
5. **Pass-2 re-checks:** `verify.py` exit `0` (`STRATEGIES_OK entries=(11,16,20,12) fig3x4=EXACT grid_1to8=ALL_PASS`, `DWAS_OK S_lft=161(|K|=23) U_bot_wide=295(|K|=13) L_top_wide=299(|K|=12) L_bht=369(|K|=31) C_mid_dup=294(|K|=33)`, `CUTS_OK ...`, `ALL_CHECKS_PASSED`), AST clean (`14,599` nodes, `IMPORTS: []`, `Add=73/Mult=62/Not=50/Sub=84/USub=2`, `0` banned/disclosed ops), `parse_target_md` clean, `0` leaks, balanced `$$`/`$` (`TARGET.md`: `0/76`; `PROOF.md`: `22/3268`), `0` `__pycache__`. Strict Def. 4.1 clean-room token: `CLEANROOM_LONATI_P2_OK strats_1to10=400 def41_strict=True fuzz_total=6230 crashes=0 mismatches=0`. *(One harmless cosmetic wording residual remains at `PROOF.md:261`: `|E_out(A)| = n + 2m` is strictly `n + m <= n + 2m`.)*

**Final Verdict: `PASS`**
