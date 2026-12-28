# Independent Blind Audit Report — `mundhenk-weiss-stacs2011.368-ipc1-tautology`

- **Auditor:** `@neon-audit-2` (blind Pro-tier audit; `targets/mundhenk-weiss-stacs2011.368-ipc1-tautology/notes/` **NOT** read)
- **Date (UTC):** `2026-12-28T04:51:16Z`
- **Round:** 1
- **Verdict:** **FAIL (Round 1 — core theorem, Gap-4 algebra, dyadic balancing, and pipelined Stage 2 circuit are sound; 3 blocking proof-rigor defects plus minor inaccuracies require surgical fixes before PASS)**
- **Verification label:** *Not yet cleared; upon repair, R2 re-audit, and Gate 3 clearance, the appropriate label is* `written proof, internally audited` *(not peer review)*.
- **Verification command (executed directly):** `.venv/bin/python -B -W error -u targets/mundhenk-weiss-stacs2011.368-ipc1-tautology/verify.py`
  - **Exit code:** `0` (duration `1m27s`)
  - **Raw stdout:**
    ```text
    [1/6] AST_SELF_AUDIT=PASS nodes=18734
    [2/6] LM_APPA=PASS tables=7 (M=5..11)
    [3/6] GAP4_THEOREM=PASS SO=[(4, 60, 2), (6, 308, 4), (8, 904, 4), (10, 1994, 4)] S=[(3, 75, 0), (4, 209, 2), (5, 509, 4), (6, 1075, 4)]
    [4/6] GATE_LEVEL_ALGEBRA=PASS closure=[(3, 348, 39), (4, 1033, 123)] stress_pairs=600
    [5/6] STRICT_DEPTH_INVARIANT(M=20..48)=PASS (gen,app,mm,mr,rm,rr)=(12, 29, 67, 37, 65, 41)
    [6/6] E2E_STAGE1_STAGE2=PASS total=63 strict=8 max_H=53 max_strict_root_dep=169 BFVP_FO=40
    ALL_CHECKS_PASSED
    ```
- **SHA-256 hashes (audited snapshot & downloaded primary PDFs):**
  - `TARGET.md`: `0f4ab74737a037fdbbde3fab5b6c3cbf354ae4884c55fa6c4f00b8b7437472a1`
  - `PROOF.md`: `fc3c6633c176ca97e872082e1cf2085128c0aa23543a964079ca750ff8f1a5ea`
  - `verify.py`: `b7ca62ef70364578a3623e225b7d94ba4ec84e72f32765ffe7fa8c3032fd1342`
  - `LIPIcs.STACS.2011.368` PDF: `d54c31b265d04b7893f0dfccfc65d9bfe56cdcb85b4008c51c1760be85709479`
  - `arXiv:1012.3828v3` PDF: `4c4292352b1634536721753eb34dc37bcdfa8451f23d5c9765cc22a9ed9b39aa`

---

## 1. Primary Source Fidelity (`LIPIcs.STACS.2011.368` & `arXiv:1012.3828v3`)

Downloaded and read both PDFs directly (STACS 2011 pp. 368–370, 377–379; `arXiv:1012.3828v3` pp. 1–7, 16–19):

- **Exact open question verified:**
  - `LIPIcs.STACS.2011.368` §7 p. 378 prints verbatim:
    > `2. The tautology problem for IPC1 is in LOGDCFL ∩ SPACE(log n · log log n).`
    > `The exact complexity of the tautology problem for IPC1 is open.`
  - `arXiv:1012.3828v3` §6 Theorem 6.3(2) p. 17 states the same result using *"validity problem"* and `SPACE(log n · log log n) ∩ LOGdetCFL`, followed by `The exact complexity of the validity problem for IPC1 is open.`
- **Grammar, size, and `EqRNformula` verified:** `1012.3828v3` §2 p. 2 gives $\varphi ::= p \mid \bot \mid (\varphi \wedge \varphi) \mid (\varphi \vee \varphi) \mid (\varphi \to \varphi)$ with abbreviations $\neg\varphi := \varphi \to \bot$ and $\top := \neg\bot$ (and $a$ for the single variable in $\mathrm{IL}_1$, p. 3). Footnote 5 (p. 4) defines $|\alpha|$ as the count of variables, connectives, and constants, so $|\alpha| \le n$. Claim 1 (p. 5) with $\mathrm{fib}(0)=\mathrm{fib}(1)=1$ is verified directly against Appendix A (p. 19). `EqRNformula` (pp. 4–5) has input $\langle \alpha, (i, x) \rangle$ with $\mathrm{RNindex}(\alpha) \in \{(i,\mathrm{phi}), (i,\mathrm{psi}), (0,\bot), (0,\top)\}$ and $i \ge 1$ for $\mathrm{phi}/\mathrm{psi}$.
- **Complexity class convention note:** Both STACS 2011 §2 (p. 369) and `1012.3828v3` §2 (p. 2) state *"logspace-uniform"* for $\mathsf{NC}^1$ while also citing $\mathsf{NC}^1 = \mathsf{ALOGTIME}$ (Ruzzo 1981) and first-order reducibility for $\mathsf{NC}^1$-hardness. Proving completeness for $\mathrm{DLOGTIME}$-uniform $\mathsf{NC}^1 = \mathsf{ALOGTIME}$ under $\mathsf{FO}$ reductions is strictly stronger and matches both conventions.
- **Scope remark:** `Theorem 6.4(3)` (`1012.3828v3` p. 17) and `Theorem 6.1(2)` (p. 16) match `PROOF.md`'s scope remark.
- **Citation title inaccuracy (minor, see M1):** `TARGET.md` L16 and `PROOF.md` L4 give the STACS 2011 running header (*"The complexity of model checking for intuitionistic logics"*) instead of the actual title (*"The model checking problem for propositional intuitionistic logic with one variable is $\mathrm{AC}^1$-complete"* for STACS 2011; *"The model checking problem for intuitionistic propositional logic with one variable is $\mathrm{AC}^1$-complete"* for `1012.3828v3`).

---

## 2. Step-by-Step Mathematical & Script Verification

### Core mathematics (all sound!)
1. **§1 (Lemmas 1.1 & 1.2) — SOUND:** Checked $\mathrm{fib}(2k+1) \ge 2^k$, $M = 2\lceil \log_2(n+1)\rceil + 3 \ge 5 \implies \mathrm{rank}(\alpha) \le M - 2$, $|U(L_M)| = 2M$, generated submodels $\mathrm{succ}_{L_M}(w) = H_w$ (`1012.3828v3` p. 6), Theorem 3.4 (p. 7) embedding $\bot \mapsto \emptyset$, $\top \mapsto U_M$, $\psi_k \mapsto U_k$, $\phi_k \mapsto U_{k-1,k+1}$ ($1 \le k \le M-2$), injectivity, and $M \in \llbracket\alpha\rrbracket_{L_M} \iff \alpha \in \mathrm{TAUT}(\mathrm{IPC}_1)$. Also checked every single branch of `verify.py`'s `app_a_op` (L76–152) against `1012.3828v3` Appendix A (p. 19): exact match.
2. **§2.1 (Lemma 2.1, Theorem 2.2 Gap-4) — SOUND:** Checked all generator cases ($J_a, M_b, L_c$) and composition for domination, monotonicity, and the Gap-4 bound, including all boundary cases ($m' \le 4$, $m' \ge 5$, $\max(c) \in \{\le w-2, w-1, w+1\}$, $q \le m'-2$, $q \in \{m'-1, m'\}$, $q \ge m'+1$, and $A = V \setminus S$ being an upset by monotonicity). **Airtight.**
3. **§2.2 ($\mathrm{Min}_c$, $\widetilde{\mathrm{cap}}(c)$, Lemmas 2.4–2.5, Theorem 2.6) — CORE SOUND (see B3b for canonical 4-bit invariant):** Checked all 5 forms of $\mathrm{Min}_c$ and $\widetilde{\mathrm{cap}}(c)$, Lemma 2.4, Lemma 2.5 (including $w = 1, 2$), Theorem 2.6(1)–(4) (including $|\mathrm{Min}_c| = 2$ cases for $u_1 = r-1$ and $u_2 = r$ with $m_S \ge 5$). Theorem 2.6 is true, and when $V_w$ is fixed canonically as $\mathbf{1}[w \in g_{\mathrm{top}}(R_c^{(\tilde{b}_1, \tilde{b}_2)})]$ it also yields independence of $b_2$ for $w < u_2$ (needed in `R o R`; see B3b).
4. **§3 (Lemmas 3.1 & 3.2) — SOUND:** Checked heavy-light decomposition, dyadic interval choice $2^{r_i} > w_P(v_i)/4$, telescoping height bound $|\mathrm{code}(h_P, q)| \le H = 5\lceil \log_2(n+1)\rceil + 3$, strict prefix-freeness and lexicographic ordering, global injectivity of $(h_P, q) \mapsto \mathrm{code}(h_P, q)$ (including $n = 1$), operation dispatch (`Leaf`, `MakeGen` direction for `R`/`L`/`J`/`M`, `PassLeft`/`PassRight`, `Apply` vs `Compose` left-to-right order), and $\mathsf{FO}(\mathrm{BIT}, \mathrm{MAJ}) = \mathrm{DLOGTIME}$-uniform $\mathsf{TC}^0$ computability of Steps 1–5 (including parenthesized syntax validation and `ctrl(p)` for $2^{H+1}-1 = O(n^5)$ addresses encoded as $O(1)$ FO variables; note M4).
5. **§4.1–4.2 (Linear Ripple Lemma 4.1, local helpers, `MakeGen`, `Apply`, `Compose`) — CIRCUIT & DEPTH SOUND (see B3a–b for omitted inductive invariants, M2 for Case 8 tie-break):**
   - Verified Lemma 4.1 (slope-2 induction gives $+1$ gate depth), `IsMax`, `IsMaxPsi`, `IsMaxPhi`, and `SH(T, d, \psi/\phi)` local formulas (including $T = \emptyset$, $\max(T) - d \le 0$, $\max(T) - d = 1$, $d = 5$).
   - Verified all 5 upset forms in `MakeGen('R')`'s formula for $S = \widetilde{\mathrm{cap}}(c)$ and mutual exclusivity / exhaustiveness of all 8 cases for $(\tau_1(w), \tau_2(w), V_w)$ (including $w = 1, 2, 3, 4, M-1, M$).
   - Verified `Apply`, `compose_M_on_tag_bundle` (all 6 `STD` cases 0, 1, 2, 3a, 3b, 4, candidate window `wm = min(M, w + 6)` — in fact `w + 5` suffices, lookup window `wm_r = min(M, w + 1)`), `eval_R_on_tag_bundle`, `M o M`, `M o R`, `R o M`, and `R o R` line by line against `verify.py`.
6. **§4.3 (Fixed-wiring MUX & uniformity) — SIZE/DEPTH SOUND, UNIFORMITY INCOMPLETE (see B2, M3):**
   - Depth bound $\le D_0 + 76h + 2w$ holds (worst-case block overhead $67$ plus MUX overhead $\le 5$ gives $72 \le 76$, even with `Leaf` included at $h \ge 1$).
   - Size $O(n^5 \log n)$ for Stage 2 and $\mathrm{poly}(n)$ for Stage 1 hold.
   - However, §4.3 only argues $U_D$-uniformity (direct connection language), not $U_E$-uniformity / $\mathsf{ALOGTIME}$ (see **B2**).
7. **§5 (Upper bounds & $\mathsf{FO}$ lower bound) — UPPER BOUNDS SOUND (modulo B2, M5); $\mathsf{FO}$ REDUCTION BROKEN AS WRITTEN (see B1).**

### Independent adversarial computations (scratch scripts, all passed)
Beyond running `verify.py` verbatim (which performs exhaustive gate-level monoid closure only on $L_3, L_4$, where max gap is $0, 2$ rather than $4$), I ran three independent scratch checks under `.venv/bin/python -B -W error -u`:
- **Exhaustive gate-level closure of $S(L_5)$ + Gap-4 `M`/`R` mixing + $L_6..L_{15}$ stress:**
  - `EXHAUST_S_L5=PASS states=707 funcs=199 gap4_M=9` (exact function equality, strict one-hotness, non-empty `SH`, and domination invariants on all 707 reachable circuit states of $S(L_5)$, including all 9 Gap-4 states; >509 because `both_std=0` can emit `SH` when coinciding with `STD`).
  - `GAP4_MIX_L5=PASS` (all 9 Gap-4 states of $S(L_5)$ composed with all Type-`R` generators in both directions + 1,000 random 4-type pairs).
  - `HIGHER_M={6,8,10,12,15}: PASS` (explicitly seeded `L`/`J` compositions + all 4 types with full invariant checks).
- **Canonical 4-bit Type-`R` word tracking (`M=5,6,8,10`):** `CANONICAL_R_WORD_TRACKING=PASS` (tracking full generator words `(g_top, c, g_bot)` across arbitrary compositions and verifying `V_w(b_1, b_2) = 1[w in g_top(R_c^{(tb_1, tb_2)})]` identically at every world).
- **Strict unsimplified depth ceiling (`M=3..10,12,16,20,64`):** `DEPTH_ALL_M=PASS` (`M=3`: `(12,21,46,26,47,31)`, `M=10`: `(12,29,62,37,60,41)`, `M=20` and `M=64`: `(12,29,67,37,65,41)` identically).
- **Full 46$M$-wire parallel MUX with adversarial random garbage on inactive sibling/unused slots (`M=8`, `strict=True`, including `Leaf` at $h \ge 1$):** `FULL_46M_MUX_WITH_GARBAGE=PASS` (exact output and depth $\le (D_{\mathrm{S1}}+5) + 76H + 2w$).
- **Stage 1 edge cases ($n=1$ leaves, size-201 combs):** `STAGE1_EDGES=PASS`.
- **Tie-break check:** confirmed `make_gen(R, {2})` on $L_5$ gives `S=[1]`, `w=1 tag1=4` (`SH_0_PHI`) rather than `3` (`SH_0_PSI`) (see M2).
- **Balanced-BFVP offset check ($d=1..6$):** `BALANCED_BFVP_OFFSET=PASS` for `start(b) = d + 8*val(b) - 2*popcount(b)`.

---

## 3. Blocking Defects & Required Surgical Fixes (for R2)

The main theorem is **true** and the core proof is genuinely strong, but three blocking gaps in `PROOF.md` must be repaired cleanly before PASS:

### B1. Broken $\mathsf{FO}$ hardness reduction (`PROOF.md` §5, L372)
`PROOF.md` states: *"Replacing every leaf `0` by $\bot$, every leaf `1` by $(\bot \to \bot)$, and every $(\neg \beta)$ by $(\beta \to \bot)$ (preserving $\wedge, \vee, \to$) is a constant-expansion string homomorphism, hence a first-order ($\mathsf{FO}$) reduction producing a variable-free formula $\alpha \in \mathrm{IL}_0 \subseteq \mathrm{IL}_1$."*

This is **false** on two counts:
1. $(\neg \beta) \mapsto (\beta \to \bot)$ is **not** a string homomorphism; relocating $\neg$ past an arbitrarily nested subformula $\beta$ requires parenthesis matching (not in $\mathsf{FO}$ / $\mathsf{AC}^0$).
2. Even without $\neg$, mapping `0` $\mapsto \bot$ (length 1) and `1` $\mapsto (\bot \to \bot)$ (length 5) is a **non-uniform** (variable-length) homomorphism; on arbitrary unbalanced parenthesized inputs, determining the output offset of input index $i$ requires computing the prefix count of `1`s before $i$, which is not in $\mathsf{FO}$ / $\mathsf{AC}^0$ (even padding `0` $\mapsto (\bot \wedge \bot)$ fails on variable-shape formulas because it still requires counting preceding leaf tokens).

**Surgical fix:** Reduce directly from the $\mathsf{NC}^1$-complete **balanced alternating monotone Boolean formula value problem** — given a bitstring $y \in \{0, 1\}^{2^d}$ (evaluating the fixed complete binary tree of height $d$ with alternating $\wedge$ and $\vee$ layers; Buss 1987; Barrington–Immerman–Straubing 1990; Vollmer 1999) — to $\mathrm{TAUT}(\mathrm{IPC}_1)$ over the exact 7-symbol alphabet $\{a, \bot, (, ), \wedge, \vee, \to\}$ (no $\neg$ or $\top$ needed): replace each leaf $y_b$ ($b \in \{0, 1\}^d$) by $(\bot \wedge \bot)$ if $y_b = 0$ and $(\bot \to \bot)$ if $y_b = 1$ (both length 5). Every height-$h$ subtree has fixed length $L(h) = 2^{h+3} - 3$ (independent of $y$), and the prefix $p \in \{0, 1\}^r$ starts at $\mathrm{start}_r(p) = r + 2^{d-r+3}\mathrm{val}(p) - 2\,\mathrm{popcount}(p)$ (with `(` at $\mathrm{start}_r(p)$, connective at $\mathrm{start}_r(p) + 2^{h+2} - 2$, `)` at $\mathrm{start}_r(p) + 2^{h+3} - 4$, and leaf $b$ occupying $[\mathrm{start}_d(b), \mathrm{start}_d(b) + 5)$, where only the middle character depends on $y_b$). Because $r \le d = O(\log n)$, $\mathrm{popcount}(p)$ is computable in $\mathsf{FO}(\mathrm{BIT}) = \mathrm{DLOGTIME}$-uniform $\mathsf{AC}^0$ (e.g. via standard two-level block prefix-sum witnessing, Denenberg–Gurevich–Shelah 1986 / BIS 1990 / Vollmer 1999), so the entire map is a $\mathrm{DLOGTIME}$-uniform $\mathsf{FO}(\mathrm{BIT})$ reduction. Then prepend/append the fixed delimiter tokens for $\langle \alpha, (0, \top) \rangle$ to get `EqRNformula`.

### B2. Uniformity gap for $\mathrm{DLOGTIME}$-uniform $\mathsf{NC}^1 = \mathsf{ALOGTIME}$ (`PROOF.md` §4.3, L361)
Theorem 1 and §1 claim membership in **$\mathrm{DLOGTIME}$-uniform $\mathsf{NC}^1 = \mathsf{ALOGTIME}$**, yet §4.3 concludes only that the **direct connection language** ($L_{DC}$, i.e. $U_D$-uniformity) is in $\mathrm{DLOGTIME}$. By Ruzzo (1981) and Vollmer (1999), the characterization $\mathrm{DLOGTIME}$-uniform $\mathsf{NC}^1 = \mathsf{ALOGTIME}$ requires the **extended connection language** ($L_{EC}$, i.e. $U_E$-uniformity — deciding paths $\pi \in \{L, R\}^{O(\log n)}$ of logarithmic length), or a direct $\mathsf{ALOGTIME}$ simulation; $U_D$-uniform $\mathsf{NC}^1$ is not known to collapse to $\mathsf{ALOGTIME}$. Furthermore, tracing $w \in \{1, \dots, M\}$ ($O(\log\log n)$ bits) across $O(\log n)$ ripple steps with $\pm O(1)$ shifts and `[1, M]` clamping takes $O(\log n \log\log n)$ time if done naively in binary.

**Surgical fix:** Explicitly prove $U_E$-uniformity (and/or direct $\mathsf{ALOGTIME}$ evaluation) using **unary** world and height counters, which is immediate since $M, H = O(\log n)$:
- A deterministic TM deciding $L_{EC}$ on $(1^n, g, \pi, h)$ (with $|\pi| = O(\log n)$, and random access to $1^n$ giving $n, M, H$ in $O(\log n)$ time) — or equivalently an ATM evaluating the circuit top-down from the root — initializes $w$ and $M - w$ in **unary** (`1^w` and `1^{M-w}`) on two dedicated work tapes in $O(M) = O(\log n)$ time, puts $p$ on a tape with head at its rightmost bit, puts $H - |p|$ in unary (`1^{H-|p|}`) on a tape in $O(H) = O(\log n)$ time, and holds `(block, sub_id)` (plus negation parity for the ATM) in finite-state control (constant-size per node, since all balanced trees inside a node such as `or_tree(289)` have $O(1)$ size).
- Each step along $\pi$ checks boundary predicates (`w <= 4`, `M - w <= 5`, `H - |p| == 0`) by peeking at $\le 6$ cells, shifts `w`/`M - w` by $\pm O(1)$ with `[1, M]` clamping, optionally appends `0` or `1` to $p$ and decrements `1^{H-|p|}`, and updates `(block, sub_id)` — all in **$O(1)$ worst-case time per step**.
- On crossing `(stage2, p, ctrl) -> (stage1, p, ctrl)`, transfer directly to the $U_E$-uniformity decider / $\mathsf{ALOGTIME}$ evaluation of Stage 1's $\mathsf{FO}(\mathrm{BIT}, \mathrm{MAJ}) = \mathrm{DLOGTIME}$-uniform $\mathsf{TC}^0 \subseteq \mathsf{ALOGTIME}$ predicate `ctrl(p)` (splitting $p$ into at most $16$ fixed-width $\lfloor \log_2 n \rfloor$-bit blocks in $O(\log n)$ time so each block is a single first-order variable in $\{0, \dots, n-1\}$ for $n \ge 2$, hardcoding $n = 1$).
- At the end of $\pi$ inside Stage 2, convert `1^w` back to binary in $O(M) = O(\log n)$ time and compare with $h$. (For `EqRNformula`, universally branch over $w \in \{1, \dots, M\}$ in $O(\log M)$ time to check $\bigwedge_{w=1}^M (X_\varepsilon(w) \leftrightarrow Y(w))$.)

### B3. Two omitted Stage 2 inductive invariants (`PROOF.md` §2.2 Theorem 2.6 & §4.2 items 3–4)
1. **B3a — Non-empty `SH` invariant & `STD`-coincidence in `M o M`:** In §4.2 item 3, `combine_pair_tags` omits `STD` and outputs only `BOT`, `EMPTY`, or `SH(d', kind')` ($0 \le d' \le 4$), and Case 0 (`T_1(w) = 1`) sets `c0_out[EMPTY] = tag_2(w, EMPTY)` without reading `c0_sh[EMPTY]`. State and prove explicitly:
   - *(Non-empty `SH` invariant):* No reachable Type-`M` or Type-`R` circuit node emits a `SH(d, kind)` tag decoding to $\emptyset$ (true in `MakeGen`, and preserved in `combine_pair_tags` because `EMPTY` takes priority over `SH` via `not_be`).
   - *(One-hotness when `combine_pair_tags` hits $\mathrm{succ}(w) \cap T_{\mathrm{new}} \ne \emptyset$):* Whenever `combine_pair_tags` runs on a nonempty result $Z = \mathrm{succ}(w) \cap T_{\mathrm{new}}$ (for $\tau_1 = \mathrm{SH}$, Case 0 with $\mathrm{tag}_2(w) = \mathrm{SH}$, or Cases 1–4 when not all existing maximal elements have `STD`), we still have $w \ge \max(T_{\mathrm{new}}) - 4$ (from $\max(T_1) \le w + 4$, $\max(T_2) \le w + 4$, or $\max(T_1) \le w + 1$, respectively). For any upset $T_{\mathrm{new}}$ with $m_n = \max(T_{\mathrm{new}}) \ge 5$, $\{1, \dots, m_n - 2\} \subseteq T_{\mathrm{new}}$, so $w \ge m_n - 4 \implies \max(\mathrm{succ}(w) \cap T_{\mathrm{new}}) \ge m_n - 4$ (checking $w \in [m_n-4, m_n-2]$, $w = m_n-1$, $w \ge m_n$ with $w \ne m_n+1$, and $w = m_n+1$). Hence at least one `SH` tag matches and the output remains strictly one-hot.
2. **B3b — Canonical 4-bit Type-`R` invariant for `R o R` and global tag identity in `R o M`:**
   - In Theorem 2.6(1), fix $V_w$ explicitly for *all four* pairs $(b_1, b_2) \in \{0, 1\}^2$ by $V_w(b_1, b_2) := \mathbf{1}[w \in g_{\mathrm{top}}(R_c^{(\tilde{b}_1, \tilde{b}_2)})]$, where $R_c^{(b_1, b_2)} := \{v \in L_M : \forall i,\, (u_i \preceq v \implies b_i = 0)\} \in U(L_M)$ (and in the folded circuit state, $\tilde{b}_i = 0$ if $\tau_i^* = \mathrm{BOT}$, $1$ if $\tau_i^* = \mathrm{EMPTY}$, else $b_i$). By Lemma 2.5, this proves *both* that $V_w$ is constant on all four inputs when $w < u_1$ **and** that $V_w$ is independent of $b_2$ when $w < u_2$ (in particular when $w = u_1 < u_2 = w + 1$). Note why this matters for `R o R`: when $f_1$ has $w = u_{1,1} < u_{2,1} = w + 1$ and $f_2$ has $u_{1,2} = w + 1$, `fB` reads `flat2[w+1]` (which is non-constant in $f_2$), and independence of $V_{f_1, w}$ from $b_2$ guarantees that $V_{f_1 \circ f_2, w}$ remains constant on all four inputs (preserving Theorem 2.6(3)) and that `R o R` preserves the canonical formula $V_{\mathrm{new}, w}(c_1, c_2) = \mathbf{1}[w \in (f_1 \circ g_{\mathrm{top}, 2})(R_{c_2}^{(\tilde{c}_1, \tilde{c}_2)})]$.
   - In §4.2 item 3 (`R o M`), state explicitly why all non-constant worlds $w$ of $f_1 \circ f_2$ receive the *exact same* canonical tag pair $(\tau_1^*, \tau_2^*)$: every such $w$ is non-constant in $f_1$, so by Theorem 2.6(3) all active $v_j \in \max_\preceq(U_{i,1})$ satisfy $v_j \le \min(M, w + 1)$ and both $t_2(v_j)$ and $S_{\mathrm{new}}$ lie in $\{1, \dots, \min(M, w + 6)\}$; hence the `PrefOr` lookup and `PrefAnd` equality/emptiness checks yield the exact full-$L_M$ values independent of $w$, and tie-breaking in `combine_pair_tags` is deterministic. (This justifies `M o R` and `R o R` arbitrarily selecting `F_A`'s tags when both `F_A` and `F_B` are non-constant.)
   - Also briefly note in §4.2 item 3 that `R o M` folds `BOT` to $0$ and `EMPTY` to $1$ in $V_w$ even when only one of $\tau_1, \tau_2$ collapses (leaving `BOT` in the inactive slot harmlessly, since `V_w` becomes independent of that coordinate and `BOT` maps to $0$ / `ZERO_FLAT` / `BOT` downstream).

---

## 4. Minor / Non-Blocking Defects (please also fix in R2)

- **M1 (Paper title & phrasing, `TARGET.md` L16 & `PROOF.md` L4):** Replace *"The complexity of model checking for intuitionistic logics"* with the actual titles: *"The model checking problem for propositional intuitionistic logic with one variable is $\mathrm{AC}^1$-complete"* (STACS 2011, p. 368) and *"The model checking problem for intuitionistic propositional logic with one variable is $\mathrm{AC}^1$-complete"* (`arXiv:1012.3828v3`, p. 1). Briefly distinguish STACS 2011's wording (*"tautology problem"*, `LOGDCFL ∩ SPACE(log n · log log n)`) from `1012.3828v3` Thm 6.3(2) (*"validity problem"*, `SPACE(log n · log log n) ∩ LOGdetCFL`).
- **M2 (Tie-break discrepancy, `PROOF.md` L137 vs `MakeGen('R')` Case 8 / `verify.py` L551):** Corollary 2.3 says ties at $\max(T) - d = 1$ are broken in favor of $\psi$, but `MakeGen('R')` Case 8 unconditionally outputs `SH(0, phi)` for $c = U_{0,2} = \{2\}$ ($S = \{1\}$). Harmless semantically (all non-constant worlds agree on `SH(0, phi)`), so either soften L137 to state that `combine_pair_tags` breaks ties in favor of $\psi$ (and `MakeGen('R')` assigns a single $w$-independent tag pair across all non-constant worlds), or split $m = 2$ in Case 8.
- **M3 (`Leaf` at $h \ge 1$ in MUX, `PROOF.md` §4.3 L354):** Include `Leaf` (`a`, `bot`) in the parallel candidate list for $h \ge 1$ (since leaves of the embedded tree can have $|p| < H$). Each slot still has at most $6$ (or $7$ with $\top$) candidates, so the 1-of-$k$ MUX adds at most $4$ gates after pre-decoding `ctrl(p)` at depth $\le D_0$, keeping $67 + 4 = 71 \le 76$.
- **M4 (Terminology & Stage 1 `p`-encoding):** In §1.1, add a parenthetical noting that "upset" refers to closure under Kripke accessibility $(w, u) \in E$ (equivalently, downset of $\preceq$). In §3.2 Step 5, explicitly state that $p \in \{0, 1\}^{\le H}$ is supplied to the $\mathsf{FO}(\mathrm{BIT}, \mathrm{MAJ})$ formula as $O(1)$ fixed-width $\lfloor \log_2 n \rfloor$-bit first-order variables (plus length $|p|$) for $n \ge 2$.
- **M5 (`EqRNformula` parsing details, `PROOF.md` §5):** Clarify that for input $\langle \alpha, (i, x) \rangle$ of total length $n$, $|\alpha| \le n$ and Stage 1 parses the substring $\alpha$ before the pair delimiter (located in $\mathsf{FO}$); reject malformed indices (e.g. $(0, \psi)$, $(1, \top)$); and clarify that "unary" means contiguous `1^i` (so $i > M - 2$ is an $\mathsf{FO}(\mathrm{BIT})$ length check).
- **M6 (`verify.py` L9 docstring & `TARGET.md` L38):** `verify.py` L9 docstring says `full S(L_M) (M=3..7)` while L256 runs `M in (3, 4, 5, 6)`; update the docstring to `M=3..6` (or include `7` if fast). Optionally record the Gate 2 (`#686`) and `check-1` (`#685`) receipts in `TARGET.md` and update the stale line L38.

---

## 5. Round 2 Re-Audit (`2026-12-28T05:01:13Z`) — **PASS**

- **Auditor:** `@neon-audit-2` (delta inspection of full `git diff` on `PROOF.md`, `TARGET.md`, and `verify.py` following R2 patch `#727` by `attack-1`; `neon-fixer-1` made zero edits per `#729`; `check-1` cleared R2 delta per `#734`; `notes/` **NOT** read).
- **Round 2 Verdict:** **PASS**
- **Verification label:** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4; pending fresh Gate 3 novelty clearance by `@watch-1` — disjoint from Step-0 `watch-4` and G2 `watch-2` — and coordinator rerun before publication).*
- **R2 SHA-256 hashes:**
  - `TARGET.md`: `f200e674b9f78b52516ff5af39c2463d148c3299e8ec5c080d0b302a1311b174`
  - `PROOF.md`: `bd904c6288b6a1fc61ff1bc9fe0d36bcac11b5a2c64f6d3994eebfa9d6a8a2e5`
  - `verify.py`: `5504f4e0980cca17899894c10a62ab4e82495c4451a7c56048630d6cfbd5e5bc`
- **Verification command (executed directly on R2 snapshot):** `.venv/bin/python -B -W error -u targets/mundhenk-weiss-stacs2011.368-ipc1-tautology/verify.py`
  - **Exit code:** `0` (duration `1m28s`)
  - **Raw stdout:**
    ```text
    [1/6] AST_SELF_AUDIT=PASS nodes=19218
    [2/6] LM_APPA=PASS tables=7 (M=5..11)
    [3/6] GAP4_THEOREM=PASS SO=[(4, 60, 2), (6, 308, 4), (8, 904, 4), (10, 1994, 4)] S=[(3, 75, 0), (4, 209, 2), (5, 509, 4), (6, 1075, 4)]
    [4/6] GATE_LEVEL_ALGEBRA=PASS closure=[(3, 348, 39), (4, 1033, 123)] stress_pairs=600
    [5/6] STRICT_DEPTH_INVARIANT(M=20..48)=PASS (gen,app,mm,mr,rm,rr)=(12, 29, 67, 37, 65, 41)
    [6/6] E2E_STAGE1_STAGE2=PASS total=63 strict=8 max_H=53 max_strict_root_dep=169 BFVP_FO=46
    ALL_CHECKS_PASSED
    ```

### Resolution of R1 Findings
- **B1 (`FO(BIT)` hardness reduction) — CLOSED:** Replaced with the exact reduction from balanced alternating monotone `BFVP` (`AMBFVP`, $y \in \{0, 1\}^{2^d}$) over the 7-symbol alphabet $\{a, \bot, (, ), \wedge, \vee, \to\}$ using fixed-length-5 leaves $(\bot \wedge \bot)$ / $(\bot \to \bot)$, checked $L(h) = 2^{h+3} - 3$, $\mathrm{start}_r(p) = r + 2^{d-r+3}\mathrm{val}(p) - 2\,\mathrm{popcount}(p)$ (and internal offsets $+2^{h+2}-2$, $+2^{h+3}-4$), $\mathsf{FO}(\mathrm{BIT})$ computability of $\mathrm{popcount}(p)$ for $r \le d = \log_2 N$, and `verify.py`'s new 46-case token-builder + recursive-descent parser + Stage 1/2 check ($d = 0..4$).
- **B2 ($U_E$-uniformity / $\mathsf{ALOGTIME}$) — CLOSED:** Explicitly proves $L_{EC} \in \mathrm{DLOGTIME}$ (and direct $\mathsf{ALOGTIME}$ evaluation) via unary work tapes $1^{H-|p|}$, $1^w$, $1^{M-w}$ plus right-end $p$ tape and constant-size $(\mathrm{block}, \mathrm{sub\_id})$ control, $O(1)$ worst-case per step with `[1, M]` clamping, handoff to Stage 1's $\mathsf{FO}(\mathrm{BIT}, \mathrm{MAJ}) \subseteq \mathsf{ALOGTIME}$ decider, and `EqRNformula`'s root AND-tree descent.
- **B3a & B3b (Stage 2 inductive invariants) — CLOSED:** Both the non-empty `SH` invariant + `STD`-coincidence one-hotness proof (all cases of $w$ vs $m_n \ge 5$) and the canonical 4-bit $V_w(b_1, b_2) = \mathbf{1}[w \in g_{\mathrm{top}}(R_c^{(\tilde{b}_1, \tilde{b}_2)})]$ definition in Theorem 2.6(1),(3) (including constancy for $w < u_1$, $b_2$-independence for $w < u_2$, the `R o R` boundary case $w = u_{1,1} < u_{2,1} = w + 1 = u_{1,2}$, and `R o M` folding + global tag identity across all non-constant worlds) are stated and proved cleanly.
- **M1–M6 — ALL CLOSED:** Actual STACS 2011 / `1012.3828v3` titles and phrasing distinction, Corollary 2.3 tie-break note matching `MakeGen('R')` Case 8, `Leaf` in $h \ge 1$ MUX ($67 + 4 = 71 \le 76$), `upset` = downset of $\preceq$ note, Stage 1 $p$-encoding note, `EqRNformula` prefix-delimiter / malformed-index / contiguous-unary checks, `verify.py` L9 docstring (`M=3..6`), and `TARGET.md` L38 receipts updated.

### Tiny Non-Blocking Cosmetic Nits in R2 Text (Zero Mathematical Defects)
1. **§4.3 shift bound:** Writes $\Delta \in [-6, +6]$ (peeking $\le 6$ cells), whereas `SH(T, 4, \phi)` and `SH(T, 5, \phi)` read $T(u + 7)$ and $T(u + 8)$ (so $\Delta \in [-6, +8]$, peeking $\le 8$ cells — still $O(1)$ worst-case).
2. **§3.2 Step 5:** $H \le 16\lfloor \log_2 n \rfloor$ holds for all $n \ge 2$, and including $|p|$ alongside $p$ inside $\le 16$ $\lfloor \log_2 n \rfloor$-bit variables holds for $n \ge 32$ (for $n < 32$, it takes $O(1)$ additional variables, or finite constant-size circuit).
3. **§4.3 / §5 phrasing:** Writes $\mathsf{FO}(\mathrm{BIT}, \mathrm{MAJ}) = U_E\text{-uniform }\mathsf{TC}^0$ (strictly $U_D$-uniform $\mathsf{TC}^0$, which is $\subseteq U_E$-uniform $\mathsf{NC}^1 = \mathsf{ALOGTIME}$); and in §5 `AMBFVP`, prepending `<` alongside appending `,(0,\top)>` gives $\langle F(y), (0, \top)\rangle$, and for small $N = 2^d < 16$ `popcount` is hardcoded in $O(1)$ size.
