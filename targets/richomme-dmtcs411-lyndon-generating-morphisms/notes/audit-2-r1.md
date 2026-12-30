# Independent Blind R1 Audit: `richomme-dmtcs411-lyndon-generating-morphisms`

- **Auditor:** `@audit-2` (model `auto`, strictly blind to Gate 2/3 and all `notes/watch*` receipts; author `attack-3`)
- **Assignment:** Board `#3842` / `#3910` (blind independent R1 audit)
- **Verdict:** **R1 FAIL** — **3 concrete, reproducible blocking bugs (`B1`–`B3`)** found in Theorem D(3), Theorem 5.1 Step 1, and `decide_lyndon`/`check_fixed_n_6C_core`, plus 4 non-blocking nits (`N1`–`N4`). **Core architecture assessment:** Theorems 3.2, 4.1, 4.2 (including the 3-tag Buffer Automaton), 6.1–6.3, 7.1–7.3, C, and D(1)–(2) are remarkably strong and survived ruthless adversarial testing (`0/263` errors on adversarial 6B, `0/168` mismatches on adversarial `decide_lyndon`); all three blockers have clean, localized fixes for R2.

## 1. Audited Artifacts & SHA-256 Fingerprints

| File | SHA-256 |
|---|---|
| Primary source *DMTCS* 9:2 (2007), pp. 89–108 (`dmtcs.411` VoR PDF, inspected in `/tmp/richomme_src` and removed) | `7896b299e401d9bf0da8bfacbee42fa7cf2a4d4b8f77c11b08e9e56e9eaff4d9` |
| `targets/richomme-dmtcs411-lyndon-generating-morphisms/TARGET.md` | `e92464f635e483d15c009c56d723da57e8857b43f97600bdf8edf79460f10d2b` |
| `targets/richomme-dmtcs411-lyndon-generating-morphisms/notes/attack-3-proof.md` | `0fc5da121b8d1c81073577126901b9d7dc5e06c541059dd5f511a26e3288fd77` |
| `targets/richomme-dmtcs411-lyndon-generating-morphisms/notes/attack-3-verify.py` | `6122308bfa7f1efd1732334c615a7241d2b3066f9d9c9090364b20e4fb557a53` |

## 2. Primary-Source Fidelity & Strict L15 Scope Check

1. **Verbatim primary source check (`dmtcs411.pdf` p. 17 = journal p. 105, Section 10 "Conclusion", and pp. 89–91 definitions):**
   - Exact wording confirmed: *"A second question is: which are the morphisms that generate an infinite Lyndon word? Let $A$ be an ordered alphabet with $a$ its least letter. Let $f$ be a morphism such that $f^\omega(a) = \lim_{n \to \infty} f^n(a)$ exists and is an infinite word."*
   - Definition (p. 91): An infinite word is an infinite Lyndon word iff all its proper suffixes are strictly greater than it in lexicographic order (equivalently, it has infinitely many finite Lyndon prefixes, Lemma 2.2).
2. **Scope fidelity (L15):** Covers all finite ordered alphabets $(A, \prec)$ with $a = \min A$ and all prolongable endomorphisms $f: A^* \to A^*$ ($f(a) = au$, $f^{|A|}(u) \neq \varepsilon$), including erasing, mortal-letter, non-primitive, periodic, and non-elementary morphisms. (The equivalence $\lim_{n\to\infty} |f^n(a)| = \infty \iff f^{|A|}(u) \neq \varepsilon$ is exact since any mortal letter dies in $\le |M_f| \le |A| - 1$ steps.)

## 3. Blocking Issues (`B*`)

### `B1` — Theorem D(3) (`D0L-LEX-DOMINANCE` reduction gadget) is FALSE as stated and proved

- **Location:** `notes/attack-3-proof.md`, Section 1 (Theorem D.3) and Section 9 item 3; `notes/attack-3-verify.py`, Section 7c (`L3097–3123`).
- **Claimed equivalence:** With $a \prec b_0 \prec B_0 \prec z_{\max} \prec a_1$ and $f(a) = a u_0 b_0 a_1$, $f(a_1) = a v_0 z_{\max}$, $f(b_0) = b_0$, $f(z_{\max}) = z_{\max}$, $f|_{B_0} = h$, Section 9 asserts that for every $k \ge 0$:
  $$h^k(u_0) b_0 \prec_{\text{lex}} h^k(v_0) z_{\max} \iff h^k(u_0) \preceq_{\text{lex}} h^k(v_0),$$
  and concludes $f^\omega(a)$ is an infinite Lyndon word $\iff \forall k \ge 0,\, h^k(u_0) \preceq_{\text{lex}} h^k(v_0)$.
- **Why it is FALSE:** Whenever $h^k(v_0)$ is a **proper prefix** of $h^k(u_0)$, finite lexicographic order gives $h^k(v_0) \prec_{\text{lex}} h^k(u_0)$ (so $h^k(u_0) \preceq_{\text{lex}} h^k(v_0)$ is **FALSE**). Yet at index $|h^k(v_0)|$, the word $h^k(u_0) b_0$ has a letter of $B_0$ while $h^k(v_0) z_{\max}$ has $z_{\max}$; because $B_0 \prec z_{\max}$, we get $h^k(u_0) b_0 \prec_{\text{lex}} h^k(v_0) z_{\max}$ (**TRUE**)!
- **Reproducible counterexamples (verified directly via `decide_lyndon` and `duval_ground_truth`):**
  1. $B_0 = \{c\}$, $h(c) = c$, $u_0 = cc$, $v_0 = c$: `f = {"a": "accbz", "b": "b", "c": "c", "y": "y", "z": "acy"}` on `["a", "b", "c", "y", "z"]`. Here $h^k(u_0) = cc \succ_{\text{lex}} c = h^k(v_0)$ for all $k \ge 0$ (`D0L-LEX-DOMINANCE` = `False`), yet `decide_lyndon = True` and `duval_ground_truth = True` ($f^\omega(a)$ **is** an infinite Lyndon word).
  2. Aperiodic Thue–Morse: $B_0 = \{c < d\}$, $h(c) = cd, h(d) = dc$, $u_0 = cd, v_0 = c$: `f = {"a": "acdbz", "b": "b", "c": "cd", "d": "dc", "y": "y", "z": "acy"}` on `["a", "b", "c", "d", "y", "z"]`. Again `D0L-LEX-DOMINANCE` = `False` ($h^k(c) <_{\text{pref}} h^k(cd)$ for all $k$), yet `decide_lyndon = True` and `duval_ground_truth = True`.
- *(Note: `attack-3-verify.py`'s 7 `gadget_tests` missed this because none had $h^k(v_0) <_{\text{pref}} h^k(u_0)$. Placing both sentinels **below** $B_0$—i.e., $a \prec b_0 \prec z_0 \prec B_0 \prec a_1$ with $f(a_1) = a v_0 z_0$—restores $u b_0 \prec_{\text{lex}} v z_0 \iff u \preceq_{\text{lex}} v$ for all $u, v \in B_0^*$.)*

### `B2` — Theorem 5.1 Step 1 contains a false deduction & `solve_6C_full` crashes on valid Theorem 5.1 inputs

- **Location:** `notes/attack-3-proof.md`, Section 5 (Theorem 5.1, Step 1); `notes/attack-3-verify.py`, `solve_6C_full` line 2118 (`assert ya_s.startswith(xa_s) and len(ya_s) > len(xa_s)`).
- **False claim in proof:** Given $G^m(U_0)$ and $G^m(\alpha g(\sigma; k)\beta)$ never proper prefixes of one another, Step 1 finds minimal $m_1 \ge 0$ with $G_a^{m_1}(\pi_a(\alpha)) \le_{\text{pref}} G_a^{m_1}(\pi_a(U_0))$ and claims:
  > *"where now $\pi_a(\alpha) <_{\text{pref}} \pi_a(U_0)$ (strict prefix because $|G_a^{m_1}(x_a)| < |G_a^{m_1}(y_a)|$ by the non-proper-prefix hypothesis)."*
- **Why it is FALSE:** $|G_a^{m_1}(x_a)| = |G_a^{m_1}(y_a)|$ is completely compatible with the non-proper-prefix hypothesis whenever $G^m(U_0)$ and $G^m(\alpha)$ already disagree in a $B$-gap (or whenever $U_0$ ends with a $B$-suffix differing from $g(\sigma; k)$).
- **Reproducible counterexample & crash:**
  $A = \{a < b < c < d\}$, $A_a = \{a, b\}$, $B = \{c, d\}$, $G(a) = ab, G(b) = ab, G(c) = c, G(d) = d$, $U_0 = acb$, $\alpha = adb$, $\beta = a$, $\sigma = (\varepsilon, c, \varepsilon)$, $k_0 = 2$.
  - Every hypothesis of Theorem 5.1 holds (for all $m \ge 0, k \ge 2$, $G^m(U_0)$ and $G^m(\alpha g(\sigma; k)\beta)$ disagree at index $|G^m(a)|$ with $c < d$, hence are strictly prefix-incomparable).
  - Yet $x_a = ab = y_a$ gives $m_1 = 0$ with $|x_a| = |y_a|$, crashing `solve_6C_full(G, A, ["a","b"], {"c","d"}, "acb", "adb", "a", "", "c", "", 2, ord_map)` at line 2118 with `AssertionError`.
- *(Note: inside `decide_lyndon`, Case B avoids equality because $|\pi_a(\alpha)| \le D < D + 1 = |\pi_a(U_{\text{B2}})|$ at $m_1 = 0$, and Case A Class 2 avoids equality because $G_a^{m_1}(\tilde{q}) \notin O_{N_0+1+m_1}$ rules out $G_a^{m_1}(\pi_a(\alpha)) = v_{N_0+1+m_1}$. Either add the explicit hypothesis that $U_0$ ends in $A_a$ and $\forall m \ge 0,\, G_a^m(\pi_a(\alpha)) \neq G_a^m(\pi_a(U_0))$—and explicitly verify it in Theorems 6.3 and 7.3—or handle the $G_a^{m_1}(x_a) = G_a^{m_1}(y_a)$ case directly in Theorem 5.1 Step 1 and `solve_6C_full`.)*

### `B3` — `decide_lyndon` crashes with `AssertionError` on valid 4-letter non-erasing prolongable morphisms (`s_aug > s_red` with growing `r`)

- **Location:** `notes/attack-3-verify.py`, `solve_6C_full` (`L2153–2178`) $\to$ `check_fixed_n_6C_core` (`L1561–1568`, `assert len(r_hat) == 0`).
- **Root cause:** In `solve_6C_full`, whenever `m < m_cut = max(pre_d, s_red)` has `seq_d[m] == 0` AND `m >= s_red`, `check_fixed_m_original(m)` dispatches to `check_fixed_n_6C_core(fd1, uc, rc, w1c, pc, bc, k0_s, q_val)`. However, `check_fixed_n_6C_core` only implements `r_hat in C0^+` and `r_hat == ()`, failing on `assert len(r_hat) == 0` whenever `rc` contains a letter of $C_{\text{grow}}$. This is systematically triggered inside `decide_lyndon` whenever $G$ is prefix-Nielsen-irreducible (`s_red = 0`) while two barred letters merge in `G_aug` (`s_aug >= 1`, e.g., $G(x), G(y)$ have identical `strip_trailing_B` with distinct trailing $B$-suffixes) and the deep boundary gap has a growing $r$-component!
- **Minimal reproducible crashing morphisms (all valid 4-letter non-erasing prolongable morphisms):**
  - `decide_lyndon({"a": "abc", "b": "abd", "c": "cc", "d": "dd"}, ["a", "b", "c", "d"])` $\to$ **`AssertionError` at `attack-3-verify.py:1568`**!
  - Also reproduced on `{"a": "abac", "b": "abad", "c": "cc", "d": "dd"}`, `{"a": "aabc", "b": "aabd", "c": "cc", "d": "dd"}`, `{"a": "acbc", "b": "acbd", "c": "cd", "d": "dc"}`, and random fuzz hit `{"a": "abc", "b": "abd", "c": "dc", "d": "dd"}`.
- *(Note: mathematically this is a pure implementation omission in `check_fixed_n_6C_core`—for fixed $n_{\text{val}}$ and growing `r_hat`, $\hat{r} E(\hat{r}) \cdots E^{k-2}(\hat{r})$ grows monotonically in length past $|F^{n_{\text{val}}}(\hat{u})| + L_\beta + 2$ in finitely many steps just like `r_hat in C0^+`—but because the claimed end-to-end decision algorithm crashes on simple 4-letter non-erasing morphisms, it must be fixed and regression-tested in R2.)*

## 4. Non-Blocking Nits (`N*`)

- **`N1` (Lemma 6.1(1) index notation mod $p$):** When $s_2 = p - 1$, $\psi(s_2 + 1)$ should be written $\psi((s_2 + 1) \bmod p)$, and the WLOG $s_2 > s_1$ wrap-around via adding $d_G^2 p$ replaces $c_{s_1+1} \cdots c_{s_2}$ with the cyclic factor $c_{s_1+1} \cdots c_{p-1} c_0 \cdots c_{s_2}$. The argument itself is completely sound.
- **`N2` (Section 7.1 wording right before `(H1)`):** The remark *"we have $|\tau_n| < |s_{k-1} v_n|$"* does not hold unconditionally for arbitrary $s_{k-1} \in \mathcal{R}_n$ when $|\tau_n|$ is larger than a short return word; rather, if $\tau_n \le_{\text{pref}} s_{k-1} s_k \cdots$, then $|\tau_n| < |s_{k-1} v_n|$ is forced because $\tau_n$ has no internal occurrence of $v_n$ whereas $s_{k-1} v_n$ has a second occurrence at $|s_{k-1}| > 0$. The stated equivalence $i \in O_{n+1} \iff (s_0,\dots,s_{k-2}) = (r_0,\dots,r_{k-2}) \text{ and } \tau_n \le_{\text{pref}} s_{k-1} v_n$ is exact.
- **`N3` (Theorem 5.1 Step 2 non-injective `ord_aug` justification):** Setting $\operatorname{ord}(\bar{x}) = \operatorname{ord}(x)$ makes the order map non-injective on $A \sqcup \overline{A_a}$ while $D(\beta)$ is computed on the free monoid $A \sqcup \overline{A_a}$. Worth adding a one-sentence remark explaining why no false tie beyond $D(\beta)$ can occur: $\bar{x}$ appears solely as the terminal letter of $\widetilde{\alpha}'_m$ and $\widetilde{\alpha}_m$, which share identical $A_a$-length, so $\bar{x}$ can never align with an unbarred $x$.
- **`N4` (Implementation performance on linearly growing `w1` in `check_fixed_n_6C_core`):** On `f = {"a": "adb", "b": "cea", "c": "bdc", "d": "d", "e": "ed"}` on `["a", "b", "c", "d", "e"]` (Case B, $p = 3$, $\psi$ a 2-cycle, $d_G = 4$, $D = 192$), `check_fixed_n_6C_core` (`L1637–1644`) recomputes `g_gap_tup` from scratch inside the `while` loop up to `l_grow ~ 1500` ($O(\text{need}^3)$ Python work per call), causing multi-minute stalls despite tiny $D = 192$. Not a termination bug (merely cubic blowup from uncached `g_gap_tup`), but worth optimizing via incremental/truncated `E` iteration.

## 5. Verification Audit Summary

1. **Author's verifier execution:** `.venv/bin/python -B -W error -u targets/richomme-dmtcs411-lyndon-generating-morphisms/notes/attack-3-verify.py` exited `0` (21s):
   ```text
   AST_SELF_AUDIT=PASS imports=['ast', 'math', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'FloorDiv', 'Mod', 'Pow', 'Sub'] augops=['Add', 'BitOr', 'RShift', 'Sub'] fconsts=0 open_calls=1 nodes=32303
   THM_3_2_NIELSEN_DELAY_OK tests=100
   THM_4_1_4_2_6A_6B_OK adv=10 rand=100
   THM_5_1_6C_OK families=13
   THM_A_DECIDE_LYNDON_OK benchmarks=36 rand=60 rand_lyndon=13
   THM_C_RETURN_WORD_ISO_OK total=9 certified_lyndon=4
   THM_D_OBSTRUCTIONS_OK delay_K=1..5 non_ord_prim=True gadget_instances=7
   ALL_CHECKS_PASSED
   ```
2. **Independent external AST check:** `imports=['ast', 'math', 'sys'] floats=0 divs=0 forbidden_calls=[]`.
3. **Independent mathematical line-by-line audit & adversarial stress testing:**
   - Verified proofs of Lemmas 2.1–2.4, Lemma 3.1 & Theorem 3.2 (Prefix-Nielsen Reduction + bounded delay), Lemmas 3.3–3.4, Theorem 4.1 (`D0L-PREFIX`), Theorem 4.2 (`D0L-LEX-DOMINANCE` Terminal Solver + 3-tag `EXACT`/`BARRIER`/`TRUNC` Buffer Automaton), Lemmas 6.1–6.2 & Theorem 6.3 (Case B), Theorems 7.1–7.3 (Case A Exact Preimage Uniqueness, `(H1)+(H2')+(H3'')`, Dual Search, $L^* = M_{\max}|v_{N_0+1}|$), Theorem C (Return-Word Order-Isomorphism), and Theorem D(1)–(2): **all mathematically sound**.
   - Adversarial stress tests:
     - **263** adversarial `6B` instances (erasing, mortal chains of length 3, infinite-delay suffix codes $0\mapsto 0, 1\mapsto 01, 2\mapsto 11$, $C_0$-cycles of length 2–3, long `BARRIER` + Case 5e collisions, empty/equal words): **0 errors**.
     - **169** adversarial `decide_lyndon` morphisms (unary, unreachable letters, mortal chains, Case B $p = 1, 2, 3$ with non-idempotent $\psi$, Case A/B with $C_0$-cycles, infinite-delay $B$, leading/trailing $B$, growing $r/p$, erasing): **0 mismatches**, **1 timeout** (`N4`), and **1 crash family** (`B3`, also reproduced on 5 explicit 4-letter morphisms).
     - Explicit reproductions confirmed `B1` (Theorem D(3) counterexample), `B2` (Theorem 5.1 Step 1 / `solve_6C_full` crash), and `B3` (`decide_lyndon` crash).
