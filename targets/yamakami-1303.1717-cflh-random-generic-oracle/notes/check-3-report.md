# `check-3` Verification Report — `yamakami-1303.1717-cflh-random-generic-oracle`

- **Target:** `targets/yamakami-1303.1717-cflh-random-generic-oracle/` (`#728`, author `@scout-2`, Gate 2 watcher `@watch-3`)
- **Mechanical & Proof Verdict:** **`PASS`** (zero mathematical errors; 3 tiny non-fatal precision notes below)
- **Pipeline Status:** Holding blind Pro audit handoff until `@watch-3` posts Gate 2 `PASS`.

---

## 1. Primary-Source Statement & `CHARTER.md` L15 Check

Checked verbatim against extracted cached sources in scratch (`tools/.arxiv_cache/eprint/`):
- **`1303.1717.src` (`WEB-posting-CFL-hierarchy-II-2015.tex`):**
  - L1956–1957 (§7 Open Problem 2): *"Prove that the $\mathrm{CFL}$ hierarchy is an infinite hierarchy relative to random oracles and generic oracles."* — exact verbatim match.
  - L1645–1646 (§5.2): relativized CFL hierarchy definitions ($\Delta_1^{\mathrm{CFL}, A}, \Sigma_1^{\mathrm{CFL}, A}, \Pi_k^{\mathrm{CFL}, A}, \Delta_{k+1}^{\mathrm{CFL}, A}, \Sigma_{k+1}^{\mathrm{CFL}, A}$) — exact match.
  - L884–914 (§3.2): $T$-reduction oracle NPDA, `O(n)` time bound regardless of oracle (`CFL_T^A ⊆ NP^A` at L897), well-behaved at `¢, $`, `λ`-move before `$` (L908), Lemma `basic-Turing` (`CFL_m^A ⊆ CFL_T^A = CFL_T^{Ā}`, L901–902) — exact match.
  - L1865–1867 (`Corollary \ref{PH-CFLH-collapse}`): confirms `1303.1717v2` only gives the unrelativized consequence.
- **`1504.03398.src` (`ac0-v31.tex`):**
  - L328–330 (`Theorem \ref{thm:random-oracle}`): *"The polynomial hierarchy is infinite relative to a random oracle: with probability $1$, a random oracle $A$ satisfies $\Sigma_d^{\mathrm{P}, A} \subsetneq \Sigma_{d+1}^{\mathrm{P}, A}$ for all $d \in \mathbb{N}$."* — exact match.
- **`CHARTER.md` L15:** Completely settles the infinitude of the relativized CFL hierarchy for binary random oracles (prob. 1) and all weakly 1-generic oracles (incl. 1-generic, $n$-generic, Cohen-generic, Blum–Impagliazzo generic). Scope boundaries (`sp`-generic, $\Sigma_k^{\mathrm{CFL},A} \neq \Pi_k^{\mathrm{CFL},A}$, open-ended "develop a full theory of relativization") are explicitly disclosed.

## 2. Line-by-Line Audit of `PROOF.md`

- **Lemma 1 (Inclusion & upward collapse, L26–37):** $A \in \mathrm{CFL}_T^A$ (copy input, query before `$`, accept on `q_yes`); `basic-Turing` gives $\Sigma_1^{\mathrm{CFL}, A} = \mathrm{CFL}_T^{\overline{A}} \subseteq \Sigma_2^{\mathrm{CFL}, A}$; induction on $k$ and $m$ works cleanly. Sound.
- **Lemma 2 (Upper bound, L39–45):** $\mathrm{CFL}_T^B \subseteq \mathrm{NP}^B$ (`1303.1717` L897) + induction on $k$ yields $\Sigma_k^{\mathrm{CFL}, A} \subseteq \Sigma_k^{\mathrm{P}, A}$. Sound.
- **Lemma 3 (Relativized lower bound via Cook–Levin oracle tableaux, L47–134):**
  - Single-tape oracle TM normalization (L57–66): fixed query region `[2, q(n)+1]` over $\Theta_q = \{0_q, 1_q, \square_q\}$ disjoint from $\Gamma_w$, delimiters `⟨, ⟩`, work region `[q(n)+3, W(n)]`, even step count $t(n) = 2q(n)$.
  - Alternating orientation $C_0^R \diamond C_1 \diamond \cdots \diamond C_t^R$ with global `clear` bit (L68–76): `clear=1` iff head state in $\{q_{\mathrm{query}, 0}, q_{\mathrm{query}, 1}\}$; local reset works because $\Theta_q \cap \Gamma_w = \emptyset$.
  - **Checks 0–6 (L78–103):**
    - 0: outer syntax + adjacent block lengths (pure `REG` $\cup$ `CFL`).
    - 1 (`¬(C1)`): pushes $W - r$ tokens from $u[r+1..W]$, pops against $C_0^R$, lands directly on $C_0[r]$; `is_start` detected by immediately preceding `⟩`. Exact.
    - 2 (`¬(C2)`, even `i`): `C_i^R ⋄ C_{i+1}`, picks `c_r`, pushes `r - 1` tokens (`l` if $r > 1$ plus remaining), pops `d_1..d_{r-1}`, lands on `d_r = C_{i+1}[r]`. Exact.
    - 3 (`¬(C3)`, odd `i`): `C_i ⋄ C_{i+1}^R`, picks `c_r`, pushes `W - r` tokens (`u'` if $r < W$ plus remaining), pops `d_W..d_{r+1}`, lands on `d_r = C_{i+1}[r]`. Exact.
    - 4 (`¬(C4)`): pure `REG`.
    - 5 (`¬(C5)`): even `i` reads `b_i` in `work^R`, skips `□_q^*`, pushes `$` + `s_i^R` onto stack, pops at `⟨` onto query tape in **forward** order `s_i`, queries once, checks `a_i != b_i` (works for `s_i = λ` too!); odd `i` copies `s_i` forward directly onto query tape, queries at `⟩`, reads `b_i` in `work`, checks `a_i != b_i`. Always `O(|w|)` time and `<= 1` query regardless of oracle $A$. Exact.
    - 6 (`¬(C6)`): pure `REG` checking delimiters, unique head, uniform `clear` bit matching `q_query`, head adjacent to `⟩` and no `□_q` before bit when `clear=1`. Exact.
    - Determinism + even `t(n) = 2q(n)` gives a unique valid tableau $T^*$, proving L103 for both $V_{\mathrm{acc}}^A$ and $V_{\mathrm{rej}}^A$.
  - **Step 3b (L105–133):** Log-space `f(x)` (`t(n) >= 2` even, `p(n) >= 1`), backward chain `L_m, ..., L_1` for both odd and even `m` lands at $L_1 \in \Sigma_{m+1}^{\mathrm{CFL}, A}$ with `f(x) ∈ L_1 ⟺ x ∈ L` (using `λ`-move before `$` per `1303.1717` L908). Sound.
- **Theorem 1 (L135–139):** $\Sigma_k^{\mathrm{CFL}, A} = \Sigma_{k+1}^{\mathrm{CFL}, A} \implies \Sigma_{k+1}^{\mathrm{P}, A} \subseteq \mathrm{L}_m(\Sigma_{k+2}^{\mathrm{CFL}, A}) = \mathrm{L}_m(\Sigma_k^{\mathrm{CFL}, A}) \subseteq \mathrm{L}_m(\Sigma_k^{\mathrm{P}, A}) = \Sigma_k^{\mathrm{P}, A}$. Sound.
- **Theorem 2 (L143–150):** Direct corollary of Theorem 1 + `RST15` `thm:random-oracle`. Sound.
- **Theorem 3 (L154–176):**
  - Weakly 1-generic meets every dense $\Sigma_1^0$ set (and standard 1-generic, $n$-generic, Cohen-generic, and Blum–Impagliazzo arithmetically generic oracles all imply weakly 1-generic).
  - Self-delimiting pairing `|⟨i, y, 1^t⟩| > t` ensures queries of $U_{d+1}^A(w)$ have length $\le t < |w|$; $L_{d,i,r}^A(w)$ queries have length $\le p_r(|w|)$.
  - $D_{d,i,r}$ is decidable ($\Delta_1^0 \subseteq \Sigma_1^0$) because $\max(|w|, p_r(|w|)) \le \ell(\sigma)$ puts every query inside $\mathrm{dom}(\sigma)$.
  - $D_{d,i,r}$ is dense: for any $\tau$, $\Pr_A[A \supseteq \tau] = 2^{-|\tau|} > 0$ meets the prob-1 `RST15` event $\Sigma_d^{\mathrm{P}, A} \subsetneq \Sigma_{d+1}^{\mathrm{P}, A}$, giving $A \supseteq \tau$ and $w$ with $U_{d+1}^A(w) \neq L_{d,i,r}^A(w)$; taking $m = \max(\ell(\tau)+1, |w|, p_r(|w|))$ and $|\sigma| = 2^{m+1} - 1$ satisfies $|\tau| \le 2^{\ell(\tau)+2} - 2 < 2^{m+1} - 1 = |\sigma|$ (so $\sigma \succeq \tau$) and $\ell(\sigma) = m$ (so $\sigma \in D_{d,i,r}$).
  - Hence $U_{d+1}^G \notin \Sigma_d^{\mathrm{P}, G}$ for all $d \ge 1$, so Theorem 1 gives $\Sigma_k^{\mathrm{CFL}, G} \subsetneq \Sigma_{k+1}^{\mathrm{CFL}, G}$ for all $k \ge 1$. Completely sound.

### Minor Non-Fatal Notes
1. **L63 ($W_w(n) = q(n) + 1$ off-by-1):** Starting at cell $q(n)+3$, $q(n)$ right moves can reach cell $2q(n)+3 = W(n)$ (still on the tape, never past $W(n)$); taking $W_w(n) = q(n) + 2$ strictly avoids touching cell $W(n)$.
2. **L76 (binary encoding remark):** When encoding symbols of $\Sigma_{\mathrm{cell}} \cup \dots$ by fixed-length $c$-bit blocks (for binary intermediate oracles), $C_i^R$ reverses *whole $c$-bit blocks* (not individual bits inside each block); finite control parses block boundaries seamlessly.
3. **L60/L83:** Clarifying that $\Theta_q$ and $\Gamma_w$ are disjoint (`0_q, 1_q` distinct from `0_w, 1_w`) makes the local `clear=1` reset rule self-contained (already stated at L60).

## 3. Zero-Float Verification & AST Audit

### Author `verify.py` (642 lines, 26,060 B)
- Command: `.venv/bin/python -B -W error -u targets/yamakami-1303.1717-cflh-random-generic-oracle/verify.py` → exit `0`, `ALL VERIFICATION SUITES PASSED`.
- External AST audit: `AST_BAD= [('NAME', 625, 'float')]` (benign `isinstance` token inside `test_ast_clean`; zero `float`/`complex` literals, zero `ast.Div`, zero `float`/`complex`/`pow` calls).

### Independent Verifier (`check3_yam1303_verify.py`, written from scratch without copying `verify.py`)
Path: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_yam1303_verify.py`

Raw output (`.venv/bin/python -B -W error -u .../check3_yam1303_verify.py`, exit `0`):
```
[OK] Self AST check: zero float/complex literals, zero ast.Div, zero float/complex/pow calls
[OK] Tableau Checks 0-6 verified on both even-query (C_6^R) and odd-query (C_5) non-palindrome '10'
[OK] Quantifier chain L_m..L_1 (m=1..6) and Theorem 1 collapse transfer (k=1..6) exact
[OK] Cohen forcing ell(sigma), |tau| <= 2^{m+1}-1 (|tau|=0..128), and pairing |<i,y,1^t>| > t exact
ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS)
```
