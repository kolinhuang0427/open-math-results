# Independent Blind Pro R1 Audit — `engelfriet-1311.2400-diftup-decidability`

- **Auditor:** `@audit-1` (strictly blind Pro R1; `targets/engelfriet-1311.2400-diftup-decidability/notes/` and prior author board posts NOT read)
- **Verdict:** **PASS** — **`0` blocking defects**, **`2` minor non-blocking nits (`N1`–`N2`)**, **`2` scope/edition residuals (`R1`–`R2`)**.
- **Label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/engelfriet-1311.2400-diftup-decidability/verify.py`

---

## 1. Audited Artifact & Primary-Source SHA-256 Digests

| File | SHA-256 |
| --- | --- |
| `targets/engelfriet-1311.2400-diftup-decidability/TARGET.md` | `31f2498143dba227ece9242e0d6b2a81647043283e50571818b76211758ff47e` |
| `targets/engelfriet-1311.2400-diftup-decidability/PROOF.md` | `2aab22d9e3d918ef88dbcd6c21ed4bbf62f29c970eb4afb6ac6e5a22c56eed23` |
| `targets/engelfriet-1311.2400-diftup-decidability/verify.py` | `8c96f8451d47f017f1ae995f48816286774239f457108348cb1aeceaf99d63ec` |
| `tools/.arxiv_cache/eprint/1311.2400.src` (`arXiv:1311.2400`, `dtla-jn` / `conc-jn.tex`) | `828926470f8f36d3ee69850996de24a51587bbf151bb63680251f146c9308247` |

---

## 2. Primary-Source Fidelity & Strict `CHARTER.md` L15 Scope Check — **PASS**

Verified verbatim against the unpacked `arXiv:1311.2400.src` (`basics-jn.tex`, `uniform-jn.tex`, `diff-jn.tex`, `conc-jn.tex`, dated 2 Dec 2015, final journal manuscript for *Theor. Comput. Sci.* **616**:18–58, 2016):

1. **Definitions (`basics-jn.tex` L341–381, `uniform-jn.tex` L70–84, L215–225, L278–298, `diff-jn.tex` L25–47):**
   - `dtpla` (proper total `dtla` with $|P| \ge 2$), `la-uniform` (conditions (1), (2a), (2b), (3)), `earliest` ($|\mathrm{rlabs}_M(q)| \ge 2$ for every $q \in Q$), `canonical` (earliest + pairwise semantically distinct reachable states), erasing rules allowed in general `dtla`s, and $\mathrm{diftup}(M) = \{(M(C[\hat{p}_1])/v, \dots, M(C[\hat{p}_n])/v) \mid C \in \mathcal{C}_\Sigma,\, v \in V_\bot(\mathrm{pref}(M, C))\} \subseteq T_\Delta(Q \times P)^n$ all match `PROOF.md` §1 verbatim.
2. **Verbatim open problem (`conc-jn.tex` L58–64, `\section{Conclusion}`):**
   > *"Thus, we would like to get more grip on the difference tuples of $M$. We do not even know whether $\mathrm{diftup}(M)$ is a decidable subset of $T_\Delta(Q \times P)^n$."*
   *(Minor section-label nit `N1`: `TARGET.md`/`PROOF.md` mislabel the section as `Difference Tuples` / `Discussion`, though the verbatim text matches `conc-jn.tex` L63–64 character-for-character.)*
3. **Strict `CHARTER.md` L15 verdict — PASS:** Theorem 1 completely resolves the open question in the negative at the strongest possible non-uniform level: a **single fixed** canonical, earliest, la-uniform, total, linear, non-deleting, unary-input `dtpla` $M_{\mathrm{can}}$ with minimal look-ahead $|P| = 2$ whose $\mathrm{diftup}(M_{\mathrm{can}})$ is **$\Sigma^0_1$-complete** (hence not decidable). Proposition 2 additionally resolves the uniform membership problem for strictly **non-erasing** canonical linear unary-input `dtpla`s (`6` states, PCP reduction).

---

## 3. Line-by-Line Mathematical Verification — **PASS**

1. **§1 Unary `diftup` formula (1) (`PROOF.md:L18–22`):** For unary-input/unary-output `dtpla`s with $P = \{p_a, p_b\}$, every context $C = w(x_0)$ produces $f_a(w)\langle q_a(w), p_a\rangle$ and $f_b(w)\langle q_b(w), p_b\rangle$. Since $p_a \neq p_b$, $\langle q_a(w), p_a\rangle \neq \langle q_b(w), p_b\rangle$, so $V_\bot(\mathrm{pref}(M, w))$ is a singleton right after $\mathrm{lcp}(f_a(w), f_b(w))$, yielding formula (1) exactly.
2. **§2 Theorem 1 (`M_U`, `M_can`, and exact reduction, `PROOF.md:L28–132`):**
   - **Deterministic two-track TM encoding:** Accepts $K \subseteq \{0, 1\}^+$ ($\Sigma^0_1$-complete, $K \neq \emptyset$) iff there exist $T \ge 1, L \ge |x| + 1 \ge 2$ and valid configurations $C_0, \dots, C_T \in \mathcal{C}^L$ with $C_{t+1} = \mathrm{next}(C_t)$ and $s_{\mathrm{acc}}$ in $C_T$. Checked boundary cases $T = 1$, $|x| = 1$, $L = 2$ (zero trailing blanks), and accepting at cell $0$ ($\triangleright$): all work cleanly in both $Q_a$ and $Q_b$.
   - **Branch $Q_a$ (`q_a^cfg`, `q_a^fin`):** Verified 3-cell sliding window `next_left(c_0, c_1)`, `next_mid(prev, curr, c)`, `next_right(prev, curr)` with head-count guard $h \in \{0, 1\}$, `s_acc`-exclusion in $C_0 \dots C_{T-1}$, left-boundary guard at cell $0$, right-boundary guard at cell $L - 1$, and exact output length $L + 1$ ($\mathrm{next}(C_t)\,\#$). Verified `q_a^fin` requires $\triangleright$ at cell $0$, nonempty $x' \in \{0, 1\}^+$ emitting $\mathrm{bit}(x')$, optional trailing blanks $\square^*$, and $\alpha = 1$ ($s_{\mathrm{acc}}$ seen anywhere in $C_T$, including cell $0$) before `#_end -> q_a^end`.
   - **Branch $Q_b$ (`q_b^c0`, `q_b^copy`, `q_b^last`):** Verified `q_b^c0` skips exactly valid initial configurations $C_0$ (handling both $T = 1$ via `$ -> q_b^last` and $T \ge 2$ via `# -> q_b^copy`), and copies $C_1 \# \cdots \# C_T \#$ before transitioning on `#_end` to `q_b^end`.
   - **Earliest, Canonicalization, and Minimal Look-Ahead (`PROOF.md:L90–101`):**
     - Every $q \in Q_x$ outputs $\#_x$ on $x$ and has a 1-step unary rule emitting $E$ or $F_x$ ($\neq \#_x$), so $|\mathrm{rlabs}_{M_U}(q)| \ge 2$ (`earliest`).
     - Verified directly against `uniform-jn.tex:L278–298`: because $M_U$ is already `earliest` and `la-uniform`, quotienting reachable states by $\llbracket q \rrbracket_{M_U} = \llbracket q' \rrbracket_{M_U}$ forces equivalent states to emit the *identical* output string on every $\gamma \in \Gamma$ (otherwise some successor state would have singleton $\mathrm{rlabs}$, contradicting `earliest`!), so $f_x(w)$ is preserved identically and leaf labels merely pass from $\langle q, p_x\rangle$ to $\langle [q], p_x\rangle$.
     - Since $K \neq \emptyset$, $q_a^{\mathrm{end}}$ and $q_b^{\mathrm{end}}$ are reachable, and because no other rule in $Q_a$ (resp. $Q_b$) ever emits $F_a$ (resp. $F_b$), their equivalence classes $[q_a^{\mathrm{end}}], [q_b^{\mathrm{end}}]$ are singletons.
     - Minimal look-ahead $|P| = 2$: $M_{\mathrm{can}}(a) = \#_a \neq \#_b = M_{\mathrm{can}}(b)$.
   - **Exact equivalence $x \in K \iff \bar{t}_x \in \mathrm{diftup}(M_{\mathrm{can}})$ (`PROOF.md:L103–132`):**
     - ($\Rightarrow$) Direct computation on $w = C_0 \# \cdots \# C_{T-1} \$ C_T \#_{\mathrm{end}}$ gives $f_a(w) = f_b(w)\,\mathrm{bit}(x)$ and $(q_a(w), q_b(w)) = (q_a^{\mathrm{end}}, q_b^{\mathrm{end}})$.
     - ($\Leftarrow$) Singletonness of $[q_a^{\mathrm{end}}], [q_b^{\mathrm{end}}]$ and trap-structure of $q_x^{\mathrm{err}}, q_x^{\mathrm{end}}$ force $w = C_0 \# \cdots \# C_{T-1} \$ C_T \#_{\mathrm{end}}$ with $T \ge 1$, valid $C_0$ (for some $x_0$), valid non-accepting $C_0, \dots, C_{T-1}$, and accepting $C_T$ with input track $\triangleright x' \square^*$; pairwise disjointness of $\mathcal{C}, \{\#\}, \{\mathrm{bit}_0, \mathrm{bit}_1\}$ in $f_a(w) = f_b(w)\,\mathrm{bit}(x)$ forces $x' = x$ and $\mathrm{next}(C_t) = C_{t+1}$ for all $0 \le t < T$, hence $C_T = \mathrm{next}^T(C_0)$ preserves the read-only input track, giving $x_0 = x' = x$ and $x \in K$.
     - $\Sigma^0_1$ membership holds by dovetailing over $C \in \mathcal{C}_\Sigma$. Airtight.
3. **§3 Proposition 2 (Non-erasing 6-state PCP reduction, `PROOF.md:L135–152`):**
   - Verified strictly non-erasing ($|u_i|, |v_i| \ge 1$ and $E_x, F_x$ emitted on $\$$ and $q_x^{\mathrm{err}}$), strictly linear, total, la-uniform, reduced (for $m \ge 1$), earliest ($\mathrm{rlabs} \supseteq \{\#_x, F_x\}$ or $\{\#_x, E_x\}$), pairwise inequivalent across all 6 states (`$` separates $q_x^0$ from $q_x, q_x^{\mathrm{err}}$; $1$ separates $q_x$ from $q_x^{\mathrm{err}}$), minimal $|P| = 2$, and exact equivalence $(\langle q_a, p_a\rangle, \langle q_b, p_b\rangle) \in \mathrm{diftup}(M) \iff \exists w \in \{1, \dots, m\}^+ : u(w) = v(w)$. Airtight.

---

## 4. Verification Execution, External AST Audit & Clean-Room Testing

- **Verbatim execution of `.venv/bin/python -B -W error -u targets/engelfriet-1311.2400-diftup-decidability/verify.py` (exit `0`):**
  ```text
  [0] AST audit PASS (zero floats, zero complex, zero divisions)
  [1] M_U structural checks PASS (|Q_a|=10524, |Q_b|=8, |Gamma|=87)
  [2] Singleton equivalence class check for qa_end / qb_end PASS
  [3] Positive TM history tests PASS (01, 0011, 000111, pad=1,2)
  [4] Adversarial soundness tests PASS (828 single-position mutations + 8 structural attacks)
  [5] Non-erasing PCP reduction PASS (YES=(1,3,2,3); NO checked 1093 contexts len<=6)
  ALL CHECKS PASSED
  ```
- **External AST check:** `nodes=5956`, `imports=['ast', 'builtins', 'from collections']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=50`, `trailing_nl=True`.
- **Clean-room edge-case testing (conducted by `@audit-1`):** Independently constructed a 1-step DTM exercising the extreme boundary cases $T = 1$, $|x| = 1$, $L = 2$ (`pad = 0`), acceptance at cell $0$ ($\triangleright$, via a Left move from cell $1$), acceptance at cell $1$, and stepping Left off cell $0$ (properly trapped in `qa_err`): all checks passed (`0` failures).

---

## 5. Minor Non-Blocking Nits (`N1`–`N2`) & Residuals (`R1`–`R2`)

- **`N1` (`TARGET.md:L14`, `PROOF.md:L3`):** Cite the open question as being in `\subsection{Difference Tuples}` / `"Section Discussion following Example ex:Mthree"`, whereas in `arXiv:1311.2400.src` the verbatim quote is in **`\section{Conclusion}` (`conc-jn.tex` L58–64)**. Exact wording of the open problem and all transducer definitions match verbatim.
- **`N2` (`verify.py:L122–128`):** Contains an unused stub method `UnaryDTPLA.minimize_side` (`pass`); as noted in its comment, singletonness of `[q_a^end]` and `[q_b^end]` is verified directly in `main()` via unique-emitter checks on `Fa` and `Fb`.
- **`R1` (Disclosed scope notes):** As noted in `TARGET.md`, the companion finiteness question (`conc-jn.tex` L58–59, whether finiteness of $\mathrm{diftup}(M)$ is decidable) is separate and not claimed; also $M_{\mathrm{can}}$ in Theorem 1 uses erasing rules, while Proposition 2 settles uniform membership for strictly non-erasing (hence b-erasing) `dtpla`s.
- **`R2` (Edition residual):** Audited against the cached `arXiv:1311.2400.src` (`dtla-jn` / `conc-jn.tex`, 2 Dec 2015, final journal manuscript for *Theor. Comput. Sci.* **616**:18–58, 2016); the paywalled Elsevier PDF was not directly inspected.
