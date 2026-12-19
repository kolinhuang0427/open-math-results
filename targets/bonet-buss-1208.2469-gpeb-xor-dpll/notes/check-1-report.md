# `check-1` Independent Verification Report — `bonet-buss-1208.2469-gpeb-xor-dpll`

- **Verifier:** `check-1` (Flash, independent mechanical & statement verification)
- **Date (UTC):** `2026-12-19`
- **Target:** `targets/bonet-buss-1208.2469-gpeb-xor-dpll`
- **Primary sources:** M. L. Bonet, S. Buss, and J. Johannsen, *"Improved Separations of Regular Resolution from Clause Learning Proof Systems"*, `arXiv:1208.2469v1` (`paperBBJ.tex`, §5 L2171–2190); published *JAIR* **49** (2014), pp. 669–703, `doi:10.1613/jair.4260` (§1 p. 672, §5 p. 696).
- **Verdict:** **`PASS`** (with 2 minor non-blocking prose/exponent notes logged in §4: `O(M^6)` vs `O(M^5)` naive scan at L32/L412, and Lemma 3 L261 `x' = e` unit-propagation wording)

---

## 1. Statement, Primary-Source & `CHARTER.md` L15 Compliance

1. **Direct Check of `tools/.arxiv_cache/eprint/1208.2469.src` (`paperBBJ.tex`):**
   - L2176–2179 verbatim match with `TARGET.md` and `PROOF.md` (conjectures polynomial-size greedy, unit-propagating, no-restart DPLL clause learning refutations for `GPeb^{k⊕}(G)`, analogously to Theorem `DPLLpolySizeThm` for `GGT_n`).
   - Published *JAIR* 2014 §5 p. 696 model explicitly includes clause garbage collection (`Δ^- ⊆ Δ`) and learning zero or more clauses by conflict-based input resolution from `Γ ∪ Δ` (verified in `notes/gpeb-lit-check.md` and transparently scoped at `PROOF.md` L36).
2. **`CHARTER.md` L15:** Complete unconditional affirmative settlement for **all** pointed DAGs $G$, **all** $k \ge 1$, and **all** valid guard functions $\rho$. Not a partial case.
3. **Adversarial Line-by-Line Audit of `PROOF.md`:**
   - **Proposition 1 (L58–74):** $n \ge 4$, $n_{\mathrm{int}} \ge \max(2, \lceil (n-1)/2 \rceil) \ge 3n/8$, $n_{\mathrm{src}} \ge 2$, $M \ge \frac{3}{32} n 2^{3k}$ and $M > 2^{3k-1}$ for all $k \ge 2$. Exact.
   - **Claim 1.1 (L110–116):** Subsumption-clean reason substitution `clean(C)` guarantees every intermediate and final clause is a valid non-tautological input-resolution derivation from `Γ ∪ Δ` falsified by `τ`, and restarting on `ℓ ∉ C'` strictly moves backward along `τ`. Exact.
   - **Proposition 2 ($k = 1$, L122–139):** Topological sweep at decision depth $\le 1$, $\le n$ conflicts, $0$ garbage collection. Exact.
   - **Lemma 1 (Vertex-Atomicity, L162–177):** Exact for all $k \ge 2$ and arbitrary clause scan order (guard propagation immediately forces twin-clause conflict).
   - **Lemma 2 (Non-$H$ Quarantine, L179–200):** Uses (Inv 4) universal parity-0 path-avoidance + acyclicity (`x` proper descendant of `w` cannot lie in `H ⊆ G ↾ w`). Exact.
   - **Lemma 3 (Leftmost-Path Immunity, L247–267):** Target-path immunity, unique falsified clause $D$, and permanent learning of $D$ via `[D ∨ ȳ, D ∨ y]` all hold (see minor prose note §4 item 2 for `x' = e`).
   - **Lemma 4 (Invariant Preservation across $Q(C_0, D)$, L269–296):** Overlapping restricted-ancestor sets $U_w, U_b, U_a$ repair *JAIR* 2014 Eq. (4); last-vertex argument covers even $v \in U \setminus U_*$; swap ensuring $b$ not an ancestor of $a$ secures $b \notin H'_{\mathrm{int}}$ in Type 3; acyclicity secures $b$-avoidance in Type 3 (Inv 4). Handled $e = w$, $b \in U$, $a \in U$ edge cases. Exact.
   - **Lemmas 5–6 (`REFUTE` topological stack, zero interference, prefix-snapshot learning, $V \subseteq M_v \subseteq V \cup L$, once-per-parity-0 memoization, L327–365):** Hand-traced adversarial `k = 2` Case B-inside-Case B double-collapse (both `q` and `q_q` propagated at the same decision level `d`) and confirmed prefix-snapshot ordering yields exact $V \subseteq M_v \subseteq V \cup L$; semantic flip-bit-$j$ argument proves $V \subseteq M_v$; conflict at $d = d_0$ exits `REFUTE` immediately. Exact.
   - **Lemma 7 & §6 bounds (L367–413):** `(#REFUTE)` $< M_{\mathrm{peb}} 2^{3k-2}$, `(#conflicts)` $< M_{\mathrm{peb}} 2^{3k-1}(1 + n 2^{3k-2}) < \frac{3}{2} M^3$ (and $< n^2 2^{9k}$), `|Δ| <= 7/6 M < 2M`, `<= n + 2` learned clauses/conflict, `<= nk + 1` resolution steps/conflict. All exact (see §4 item 1 for naive-scan `O(M^6)` vs `O(M^5)` typo).

---

## 2. Independent Zero-Float Verification

Script written **before** reading `verify.py`, purely from `PROOF.md` definitions:
- **Path:** `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_gpeb.py`
- **AST check:** Passed (`self_ast_check()` — zero floats, zero `/` true division, zero `float` refs outside checker).
- **Results (exit code `0`):**
  - `[1] Proposition 1 (exact sizes) & Proposition 2 (k=1 sweep, 0 GC): PASS` (`chain4`, `sym4`, `pyr2`; `k=1` under `gamma_first`, `reverse`, `random_shuffle`).
  - `[2] Strict JAIR 2014 CDCL k=2,3 (incl. overlap Eq.4, Case B, pyr3, adv guards/UP): PASS (65 runs; pyr3 conf=560, d=54)` — full greedy UP, zero restarts, per-step explicit input-resolution chain verification, exact `(Inv 1)–(Inv 4)` checks at every unfinished leaf, exact Lemma 3 permanent learning, exact Lemma 6 full-width $V \subseteq M_z \subseteq V \cup L$ on every snapshot, exact Lemma 6(2) non-re-entry, exact Lemma 7 `REFUTE` bound, `|Δ| <= 2M`, `<= n+2` clauses/conflict, `<= nk+1` res steps/conflict, `2 * #conflicts < 3 M^3`, across `dag4`, `overlap_eq4` (breaks *JAIR* 2014 Eq. (4) disjoint partition!), `caseB_wU` (`e -> w` with other pred of `w` in `U`), `fib6`, `pyr2`, and `pyr3`, over `k ∈ {2, 3}`, guard modes `{adversarial, lowest, highest, random}`, and UP orders `{gamma_first, reverse, random_shuffle}`.

*(Note: initial draft of `check1_gpeb.py` erroneously put Case A `M_z` cut clauses onto level `d-1`'s GC list instead of retaining them in `Δ_refute` until `d_0`, triggering re-entry on `overlap_eq4`; fixing that to match `PROOF.md` L321 passed 65/65 immediately.)*

---

## 3. Author `verify.py` Audit & Run

- **AST zero-float audit:** `lines=1042, floats=0, divs=0, float_names=0`.
- **Command:** `.venv/bin/python -B -W error -u targets/bonet-buss-1208.2469-gpeb-xor-dpll/verify.py`
- **Result:** **Exit code `0`** (`42s`):
  - Part 1: exact linear scaling on unguarded Pyramid DAGs up to `h=8, n=36, k=2` (`max_REFUTE=177 <= 6n=216`) and `h=5, n=15, k=3` (`max_REFUTE=567 <= 40n=600`).
  - Part 2: `k=1` `192/192`, `k=2` `168/168`, `k=3` `32/32` (`N4_Fib` & `Pyramid(h=3)` under `lowest`, `constant_pair`, `ancestor_first`, `random` guards and `gamma_first`/`random_shuffle` UP).
  - Total: `ALL 401/401 STRICT ZERO-FLOAT VERIFICATION CHECKS PASSED!` (`10,805` full-width `M_z` clauses).

---

## 4. Non-Blocking Minor Prose / Exponent Notes

1. **`PROOF.md` L32 & L412 (naive-scan runtime exponent):** `O(M^3 · M · n^2 k^2) = O(M^4 n^2 k^2)` is **`O(M^6)`** (not `O(M^5)`), since for fixed $k = 2$, $M = \Theta(n)$ so $n^2 k^2 = \Theta(M^2)$. With literal occurrence lists, $O(M^3 \cdot M \cdot nk) = O(M^4 nk) = \mathbf{O(M^5)}$. (Still strictly polynomial in $M$!)
2. **`PROOF.md` L261 (`Lemma 3`, head vertex `v = w`, `x' = e`):** When `e -> w` and the other predecessor of `w` lies in `U` (parity `1`), a `(β)`-clause of `w` *can* become unit on `x_{e, k}` when `e` has `k - 1` bits assigned matching `β^*_e[1..k-1]` — forcing `x_{e, k}` to **parity `0` = `β^*_{e, k}`** (which agrees with the target path and never contradicts item (1)). Rephrase *"cannot become unit or falsified"* → *"cannot be falsified or force any bit away from $\beta^*$."*
