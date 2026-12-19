# Blind Adversarial Audit — `yamakami-1303.1717-cflh-random-generic-oracle`

- **Auditor:** `audit-1` (blind audit; author scratch notes untouched)
- **Date (UTC):** `2026-12-19`
- **Round 1 Verdict:** `FAIL — REPAIRABLE` (3 blocking gaps in Lemma 3 Step 3a & `verify.py` Suite 1 + 4 minor polish notes)
- **Round 2 Verdict:** **`PASS`**

---

## 1. Exact Primary-Source & `CHARTER.md` L15 Assessment — **PASS**

Verified verbatim against cached primary sources (`tools/.arxiv_cache/eprint/scan_1303.1717/WEB-posting-CFL-hierarchy-II-2015.tex` and `tools/.arxiv_cache/eprint/1504.03398.src`):
- **`1303.1717v2` §7 Open Problem 2 (L1956–1957):** *"Prove that the $\mathrm{CFL}$ hierarchy is an infinite hierarchy relative to random oracles and generic oracles."* Exact verbatim match; L1645–1646 matches the relativized CFL hierarchy definition; L548 & L884–908 match the well-behaved linear-time $T$-reduction oracle NPDA model and Lemma `basic-Turing`.
- **`1504.03398v1` (`ac0-v31.tex` L204–207 & L328–330, `Theorem \ref{thm:random-oracle}`):** *"With probability $1$, a random oracle $A$ satisfies $\Sigma_d^{\mathrm{P}, A} \subsetneq \Sigma_{d+1}^{\mathrm{P}, A}$ for all $d \in \mathbb{N}$."* Exact verbatim match.
- **`CHARTER.md` L15:** Unconditionally settles the complete infinite hierarchy ($\Sigma_k^{\mathrm{CFL}, A} \subsetneq \Sigma_{k+1}^{\mathrm{CFL}, A}$ for **all** $k \ge 1$) for both binary random oracles (probability $1$) and all weakly $1$-generic oracles (including $1$-generic, $n$-generic, Cohen-generic, and Blum–Impagliazzo arithmetically generic oracles), with honest scope notes (`sp`-generic, $\Sigma_k^{\mathrm{CFL}, A} \neq \Pi_k^{\mathrm{CFL}, A}$, and the open-ended program *"develop a full theory of relativization"* explicitly disclaimed).

---

## 2. Round 2 Resolution of All Round 1 Gaps — **ALL VERIFIED**

1. **Gap 1 (Finite local transition relation $\Delta_{\widetilde{M}}$ & uniqueness of $T^*$ — RESOLVED):**
   - `PROOF.md` L64, L82–84, L93–94 replace single-valued $\delta_{\widetilde{M}}$ with the finite local transition relation $\Delta_{\widetilde{M}}(l, c_r, u')$, which is singleton everywhere except at stationary query entry $(q_{\mathrm{enter}}, a)$ (where it equals $\{(q_{\mathrm{query}, 0}, a), (q_{\mathrm{query}, 1}, a)\}$).
   - `PROOF.md` L102 now proves uniqueness of $T^*$ completely by induction via (C1), $\Delta_{\widetilde{M}}$, (C4) (ruling out $q_{\mathrm{query}, b}$ at step $i+1 = t$), (C5) (uniquely forcing $b_{i+1} = \chi^A(s_{i+1})$), and (C6) (uniquely fixing all `clear` bits).
2. **Gap 2 (Disjoint query alphabet $\Theta_q = \{0_q, 1_q, \square_q\}$ vs $\Gamma_w$ + `verify.py` live work bits — RESOLVED):**
   - `PROOF.md` L60, L62, L64, L66, L76, L83, L87–88, L97–98, L100 use explicitly disjoint $\Theta_q = \{0_q, 1_q, \square_q\}$ (`\Theta_q \cap \Gamma_w = \emptyset`), making the 1-cell `clear = 1` reset rule completely unambiguous while leaving unmarked work-region `0`/`1` untouched, and map $0_q \mapsto 0, 1_q \mapsto 1$ onto the query tape in `(C5)` and Check 5.
   - `verify.py` L38–42 enforces `assert Q_REGION.isdisjoint(W_EXT)`, upgrades Suite 1 to a full 2-query deterministic TM deciding $\{x\$y : A(x) \neq A(y)\}$ (keeping unmarked work-region `"0"`/`"1"` of `$y` live across Query 1's `clear = 1` reset!), adds direct unit tests of `local_allowed` (L511–521), and adds Tampers 10–11 (L633–651).
3. **Gap 3 (Tape boundary $W_w(n) = q(n) + 2$ and exact step count $t(n) = 2q(n)$ — RESOLVED):**
   - `PROOF.md` L63 sets $W_w(n) = q(n) + 2$ ($W(n) = 2q(n) + 4$) and clarifies that $\widetilde{M}$ halts within $q(n)$ ordinary TM steps (each query consuming 2 stationary tableau steps, so halting occurs in at most $2(q(n)-1)+1 < 2q(n) = t(n)$ tableau steps, looping in place thereafter, with head strictly inside $[1, W(n)-1]$).
4. **All 4 non-blocking polish items — RESOLVED:**
   - Check 5 (L96–98): tracks block parity $i \bmod 2$, pushes $\$$ immediately at $\rangle$ before skipping $\square_q^*$ (handling $s_i = \lambda$), and checks $\langle \diamond$ for even $i$ (enforcing $i \le t - 1$).
   - Check 0 (L91): requires $u \in \langle\, \square_q^+\, \rangle\, \Gamma_w^+$ (unique $\rangle$).
   - Binary encoding remark (L76): clarifies whole $c$-bit symbol-block reversal for $C_i^R$.
   - Scope & Caveats (L184): acknowledges classical $\mathrm{PH}^G$ infinitude for Cohen-generic / weakly $1$-generic oracles alongside Theorem 3's short self-contained deduction from `RST15`.

---

## 3. Full Mathematical Audit Summary (Lemmas 1–3, Theorems 1–3)

- **Lemma 1 (L26–37):** $A \in \mathrm{CFL}_T^A = \Sigma_1^{\mathrm{CFL}, A}$ via well-behaved copy + $\lambda$-move before $\dollar$ (equivalently $A \in \mathrm{CFL}_m^A \subseteq \mathrm{CFL}_T^A$); Lemma `basic-Turing` gives $\Sigma_1^{\mathrm{CFL}, A} = \mathrm{CFL}_T^{\overline{A}} \subseteq \Sigma_2^{\mathrm{CFL}, A}$; induction gives inclusion and upward collapse. Sound.
- **Lemma 2 (L39–45):** $\mathrm{CFL}_T^B \subseteq \mathrm{NP}^B$ (`1303.1717v2` L897) + induction yields $\Sigma_k^{\mathrm{CFL}, A} \subseteq \Sigma_k^{\mathrm{P}, A}$ for all $k \ge 1$. Sound.
- **Lemma 3 (L47–133):** Step 3a (Checks 0–6 in $\mathrm{CFL}_T^A = \Sigma_1^{\mathrm{CFL}, A}$, all paths halting in $O(|w|)$ time with $\le 1$ oracle query regardless of $A$, exact uniqueness of $T^*$) and Step 3b (deterministic log-space $f(x)$, regular templates $\mathcal{F}_j$, well-behaved linear-time $M_j$ using $\lambda$-move before $\dollar$, odd/even backward chain $L_m, \dots, L_1$ terminating at $L_1 \in \Sigma_{m+1}^{\mathrm{CFL}, A}$) establish $\Sigma_m^{\mathrm{P}, A} \subseteq \mathrm{L}_m(\Sigma_{m+1}^{\mathrm{CFL}, A})$ for all $m \ge 1$. Sound.
- **Theorem 1 (L135–139):** $\Sigma_k^{\mathrm{CFL}, A} = \Sigma_{k+1}^{\mathrm{CFL}, A} \implies \Sigma_{k+1}^{\mathrm{P}, A} \subseteq \mathrm{L}_m(\Sigma_{k+2}^{\mathrm{CFL}, A}) = \mathrm{L}_m(\Sigma_k^{\mathrm{CFL}, A}) \subseteq \mathrm{L}_m(\Sigma_k^{\mathrm{P}, A}) = \Sigma_k^{\mathrm{P}, A}$ for all $k \ge 1$ (including $k = 1$). Sound.
- **Theorem 2 (L143–150):** Direct consequence of Theorem 1 + `RST15` `thm:random-oracle`. Sound.
- **Theorem 3 (L154–176):** Universal $\le_m^{\mathrm{P}}$-complete $U_{d+1}^A$ ($|\langle i, y, 1^t \rangle| > t$, queries of length $\le t < |w|$), clocked enumeration $L_{d,i,r}^A$ ($p_r(n) = n^r + r$, queries $\le p_r(|w|)$), and length-lex prefix sets $D_{d,i,r}$ are decidable ($\Delta_1^0 \subseteq \Sigma_1^0$) and dense in $\{0,1\}^*$ (via $\Pr_A[A \supseteq \tau] = 2^{-|\tau|} > 0$ meeting the measure-1 `RST15` event, with $|\sigma| = 2^{m+1}-1 \ge |\tau|$ for $m = \max(\ell(\tau)+1, |w|, p_r(|w|))$). Hence every weakly $1$-generic $G$ satisfies $\Sigma_d^{\mathrm{P}, G} \subsetneq \Sigma_{d+1}^{\mathrm{P}, G}$ for all $d \ge 1$, and Theorem 1 gives $\Sigma_k^{\mathrm{CFL}, G} \subsetneq \Sigma_{k+1}^{\mathrm{CFL}, G}$ for all $k \ge 1$. Sound.

---

## 4. Round 2 Verification Receipt

- `.venv/bin/python -B -W error -u targets/yamakami-1303.1717-cflh-random-generic-oracle/verify.py` → exit `0`:
  - `Suite 1 PASS: 2-query tableau checker verified (even_q=True, odd_q=True, even_empty_q=True, live_work_bits=True)`
  - `Suite 2 PASS: Lemma 1/2/3 & Theorem 1 alternation/collapse tables verified`
  - `Suite 3 PASS: Cohen-forcing prefix bounds l(sigma) and encoding lengths verified`
  - `Suite 4 PASS: AST clean (zero float, zero ast.Div, zero random/math)`
  - `ALL VERIFICATION SUITES PASSED`
- External zero-float AST audit: `AST_CHECK: [] [] []`.
