# Blind Adversarial Audit Report — `akshay-1707.01157-1r1i-coverability`

**Verdict:** **`PASS`** (0 blocking or mathematical defects; 1 minor non-blocking notation remark)  
**Target:** `targets/akshay-1707.01157-1r1i-coverability/`  
**Files Audited (strictly blind — `notes/` never listed, opened, or read):**
- [TARGET.md](TARGET.md)
- [PROOF.md](PROOF.md)
- [verify.py](verify.py)
- Primary VoR PDF: `LIPIcs.CONCUR.2017.40` (Schloss Dagstuhl diamond-OA, pp. 40:1–40:17, `doi:10.4230/LIPIcs.CONCUR.2017.40`)
- Primary arXiv source: `tools/.arxiv_cache/eprint/1707.01157/{prelim.tex,problem.tex,hirpn.tex,rhipn.tex,appendix_complete.tex,ms.tex}`
- Cited companion VoR PDF: Finkel–Leroux–Sutre, `LIPIcs.FSTTCS.2018.31` (pp. 31:1–31:14, `doi:10.4230/LIPIcs.FSTTCS.2018.31`)

---

## 1. Primary-Source & Verbatim Verification

- **Verbatim open problem (`PROOF.md` L5–9):** Matches `LIPIcs.CONCUR.2017.40` §5.2 (p. 40:12) and `rhipn.tex` (L151–155) word-for-word (*"Finally, the problem of coverability in Petri nets with 1 inhibitor arc and 1 reset arc is open. **Problem 1.** Is coverability in Petri nets with 1 reset arc and 1 inhibitor arc decidable ?"*), as well as §7 Conclusion (p. 40:15: *"We leave open one technical question of coverability for Petri nets with 1 reset and 1 inhibitor arc (without hierarchy)."*).
- **Exact syntax and semantics (`PROOF.md` L26–54):** Matches `LIPIcs.CONCUR.2017.40` §2–3 (pp. 40:3–40:4) and `prelim.tex` / `problem.tex`:
  - Flow function $F : (P \times T) \cup (T \times P) \to \mathbb{N} \cup \{I, R\}$ (no transfer arcs in scope) with $F(t, p) \in \mathbb{N}$, so $I(t), R(t), O(t)$ partition $P$ and $(p_R, t_R) \neq (p_I, t_I)$ automatically in `1R1I`.
  - Reset arcs impose no firing precondition (`CONCUR 2017` p. 40:8, p. 40:10) and yield $M'(p) = F(t, p)$ after firing (strictly subsuming the $F(t, p) = 0$ convention); inhibitor arcs require $M(p) = 0$ and yield $M'(p) = F(t, p)$.
  - `HRPN` / `HIPN` definitions in `PROOF.md` L53 are provably equivalent to `CONCUR 2017` Definitions 3.1–3.2 (p. 40:4): placing the reset (resp. inhibited) place set $P_R$ (resp. $P_I$) as an initial segment of a total order $\sqsubseteq$ on all places $P$ makes every $R(t)$ (resp. $I(t)$) a downward-closed prefix of $(P, \sqsubseteq)$.
  - `Appendix A.4` reference (`PROOF.md` L5, L21) verified against `ms.tex` L57–58 and `appendix_complete.tex` L367 (`\subsection{Reachability in Petri nets with 1 reset arc and 1 inhibitor arc}\label{1I1RPN}`).
- **TRVASS & citation accuracy (`PROOF.md` L17, L21, L65, L75):**
  - Verified directly against `LIPIcs.FSTTCS.2018.31` (pp. 31:2–31:3, 31:13): Finkel–Leroux–Sutre define `TRVASS` as VASS in class $T_1 R_2$ (zero-tests on counter 1, resets on counter 2), prove effective Presburger-definability only in dimension $2$, and leave arbitrary-dimension TRVASS boundedness open (§7, p. 31:13). Arbitrary-dimension TRVASS encodes directly into Petri nets with all inhibitor arcs on one place $p_I$ and all reset arcs on one place $p_R$, hence is validly subsumed by Theorem 2; boundedness is accurately disclaimed as not addressed (`PROOF.md` L21).
  - External citations verified exact: Valk & Jantzen (1985, *Acta Informatica* **21**:643–674, `doi:10.1007/BF00289715`), Reinhardt (2008, *ENTCS* **223**:239–264), Bonnet (2011, *MFCS 2011*, *LNCS* **6907**:145–157 — 1 zero-test), Bonnet (2013, PhD thesis, ENS Cachan — full `HIPN`, matching `CONCUR 2017` Table 1 `[20, 5]`), Dufourd–Finkel–Schnoebelen (1998).

---

## 2. Line-by-Line Mathematical Audit

1. **Lemma 1 (Valk–Jantzen Effective Basis Computation, `PROOF.md` L69–92):** **AIRTIGHT.**
   - Ideal-complement recursion $\mathbb{N}^D \setminus \uparrow(K \cup \{m\}) = \bigcup_{x \in \mathrm{Ideals}(K)} \bigcup_{p \in D,\, m(p) > 0} \downarrow(x[p := \min(x(p), m(p) - 1)])$ handles $K = \emptyset$, $m = \mathbf{0}$ (empty union), $U = \emptyset$, $U = \mathbb{N}^D$, and even $D = \emptyset$ ($|P| = 1$) cleanly.
   - Coordinate-by-coordinate minimization (`PROOF.md` L85–90): termination at each coordinate $i$ follows from existence of a finite witness $y \in (\downarrow x^{(i-1)}) \cap U$; upward-closure of $U$ gives $m = x^{(d)} \in U$; $m \le x \in \mathrm{Ideals}(K)$ gives $m \notin \uparrow K$; and minimality holds because any $y \in U$ with $y < m$ disagrees on some $p_i$ with $y(p_i) \le m(p_i) - 1$ while still satisfying $y \le m \le x^{(i-1)}$, contradicting minimality of $m(p_i)$. Termination in $|\min(U)|$ steps follows from Dickson's Lemma (Fact 1).

2. **Lemma 2 ($\preceq_I$-Monotonicity of $N_{\neg I}$, `PROOF.md` L95–107):** **AIRTIGHT.**
   - Every $t \in T \setminus T_I$ satisfies $I(t) = \emptyset$. Both $p_I \in O(t)$ and $p_I \in R(t)$ (the case $p_R = p_I$) preserve $M_1'(p_I) = M_2'(p_I)$, and every $p \in D$ preserves $M_1'(p) \le M_2'(p)$. Note: absence of transfer arcs is essential and holds by problem specification.

3. **Lemma 3 (Backward Coverability Basis $U_0$ in $N_{\neg I}$, `PROOF.md` L111–122):** **AIRTIGHT.**
   - Exact backward step $\mathrm{pb}_t(b)$ checks the reset post-weight guard $\forall p \in R(t),\; F(t, p) \ge b(p)$ (correctly dropping infeasible transitions when $F(t, p) < b(p)$), sets $\mathrm{pb}_t(b)(p) = 0$ on $R(t)$, and sets $\max(F(p, t), b(p) + F(p, t) - F(t, p)) \ge 0$ on $O(t)$. Monotonicity of $N_{\neg I}$ and Dickson's Lemma guarantee exact finite stabilization $\mathcal{B}_0 = \min(U_0)$.

4. **Lemma 4 (Backward Inhibitor Operator $\Phi_t$ and Upward Closure of $W$, `PROOF.md` L126–143):** **AIRTIGHT.**
   - For $t \in T_I$, $I(t) = \{p_I\}$, $R(t) \subseteq D$, and $O(t) = D \setminus R(t)$ because $F$ is a function. Exact finite basis $\mathcal{E}_t(\mathcal{D})$ holds for **any** $R(t) \subseteq D$ (even if $R(t)$ is not in the reset hierarchy of $N_{\neg I}$, matching Theorem 2's hypothesis literally).
   - Upward-closure of $W(a, \uparrow \mathcal{C})$ follows directly from Lemma 2 because $(u_1, a) \preceq_I (u_2, a)$ preserves the exact zero coordinate $p_I = 0$ at the end of the $N_{\neg I}$ run.

5. **Lemma 5 (Ideal-Hit Oracle via $\widetilde{N} \to \widehat{N}$, `PROOF.md` L147–172):** **AIRTIGHT.**
   - **Step 1 ($\widetilde{N}$):** Fresh 1-safe phase places $\{\mathrm{ph}_{\mathrm{init}}, \mathrm{ph}_{\mathrm{run}}, \mathrm{ph}_{\mathrm{drain}}\}$ enforce the unique monotone phase decomposition $\rho_{\mathrm{init}} \cdot \mathrm{start}_{\mathrm{run}} \cdot \rho_{\mathrm{run}} \cdot \mathrm{start}_{\mathrm{drain}} \cdot \rho_{\mathrm{drain}}$. Crucially, `init` and `drain` never touch $p_I$, forcing exact initial value $p_I = a$ before $\rho_{\mathrm{run}}$ and exact final value $p_I = 0$ after $\rho_{\mathrm{run}}$ (including 0-step runs $\rho_{\mathrm{run}} = \varepsilon$ when $a = 0$). Handles $\mathcal{C} = \emptyset$ (empty union = false) and $x(p) \in \{0, \mathbb{N}, \omega\}$ uniformly.
   - **Step 2 ($\widetilde{N} \to \widehat{N}$):** Replacing each reset transition $t \in T \setminus T_I$ ($R(t) \neq \emptyset$) by a phase-locked gadget $(\mathrm{ph}_{\mathrm{res}, t}, t_{\mathrm{enter}}, \{t_{\mathrm{drain}, p}\}_{p \in R(t)}, t_{\mathrm{exit}})$ preserves the 1-safe invariant $\mathrm{ph}_{\mathrm{init}} + \mathrm{ph}_{\mathrm{run}} + \mathrm{ph}_{\mathrm{drain}} + \sum_t \mathrm{ph}_{\mathrm{res}, t} = 1$. Since $\widehat{M}_{\mathrm{tgt}}(\mathrm{ph}_{\mathrm{drain}}) = 1$, every $t_{\mathrm{enter}}$ must complete with $t_{\mathrm{exit}}$ (draining every $p \in R(t)$ to $0$ before adding $F(t, p)$ for all $p \in P$, including $p \in R(t)$ and $p_I$ if $p_I \in R(t)$). Placing $P_R$ as an initial segment of $\widehat{P}$ puts $\widehat{N} \in \mathrm{HIPN}$ (and strictly $\le 1$ inhibitor arc, $0$ reset arcs for `1R1I`), decidable by Fact 2.
   - **Boundary sanity check (`2R1I`):** With two incomparable reset arcs on $p_1, p_2$ in $N_{\neg I}$, $\widehat{N}$ acquires incomparable inhibitor arcs on $p_1, p_2$ ($\notin \mathrm{HIPN}$), precisely matching undecidability of `2R1I` coverability (`CONCUR 2017` Theorem 5.6).

6. **Section 4 (Algorithm, Claims 1–3, Theorems 1–2, Subcases §4.3, `PROOF.md` L169–228):** **AIRTIGHT.**
   - **Final suffix after last $T_I$ firing (`U_0|_a` check):** Step 2 sets $\mathcal{B}_{0, t} := \{b|_D \mid b \in \mathcal{B}_0,\; b(p_I) \le F(t, p_I)\}$, which satisfies $(u, F(t, p_I)) \in U_0 = \uparrow \mathcal{B}_0 \iff u \in \uparrow \mathcal{B}_{0, t}$ identically — covering arbitrary $N_{\neg I}$ suffixes after the final $T_I$ firing even when $p_I$ never returns to $0$ (or increases further). Because $\mathcal{C}_{k+1}$ includes $\mathcal{C}_k$, all $1$-inhibitor-step suffixes remain captured throughout the fixed-point iteration.
   - **Base case, empty $\mathcal{C}_1$, and stabilization:** Claim 1 ($\widetilde{S}_k = \uparrow \mathcal{C}_k$ for all $k \ge 1$), Claim 2 (finite stabilization at $k^* \ge 1$ by Dickson's Lemma with $\bigcup_{k \ge 1} \widetilde{S}_k = \uparrow \mathcal{C}_{k^*}$), and Claim 3 (exactness of Steps 1 and 4, including the equivalence $(\downarrow u_0) \cap W(a_0, \uparrow \mathcal{C}_{k^*}) \neq \emptyset \iff u_0 \in W(a_0, \uparrow \mathcal{C}_{k^*})$ via Lemma 4(2)) are completely rigorous.
   - **All `1R1I` subcases (§4.3):** All three configurations ($p_R = p_I$, $t_R = t_I$, and the non-hierarchical $p_R \neq p_I \land t_R \neq t_I$), as well as $T_I = \emptyset$ and $0$-reset nets, are properly covered.

---

## 3. Verification Script & Independent Adversarial Checks

- **Supplied `verify.py`:** Ran `.venv/bin/python -B -W error -u targets/akshay-1707.01157-1r1i-coverability/verify.py` → **`RC=0` (`6.49s`), `PASS`**.
  - AST self-check strictly forbids float literals, `float`/`Decimal`/`Fraction`, and true division `/`.
  - Code implements Lemmas 1–5 and §4.1 literally (verified line-by-line against `PROOF.md`). The bounded-net BFS oracle honestly constructs and validates both symbolic `N_tilde`/`N_hat` (asserting 0 resets and $\le 1$ inhibitor on `1R1I` / `HIPN` hierarchy on Theorem 2) and verifies `N_hat == N_tilde` reachability with 1-safe phase invariants on every call; the unbounded test explicitly lifts concrete runs with $M(p_R) \in \{0, 1, 7, 25\}$.
- **Independent from-scratch adversarial audit script (no imports from `verify.py`):** Verified 100% agreement against independent forward BFS ground truth across `7` targeted edge-case suites (`28/28` targets):
  1. `U_0|_a` suffix trap where `t_I` outputs `p_I = 1` and no transition ever drains `p_I` (`5/5` targets).
  2. Multi-step suffix where `N_{\neg I}` increases `p_I` from `1` to `4` after the final `t_I` firing (`4/4` targets).
  3. Empty `D = \emptyset` ($1$-place net $P = \{p_I\}$ with $p_R = p_I$, `4/4` targets).
  4. Empty $\mathcal{C}_1 = \emptyset$ with both $M_0 \in U_0$ (YES, `2/2`) and $M_0 \notin U_0$ (NO, `3/3`).
  5. `t_R = t_I` reset post-weight boundary $F(t_I, p_R) = 2$ against $d(p_R) \in \{1, 2, 3\}$ (`5/5` targets).
  6. Theorem 2 edge case where $t_I \in T_I$ resets $p_2$ outside the reset hierarchy $\{p_1\}$ of $N_{\neg I}$ (`5/5` targets).
- **Hygiene:** Verified zero `file:` URIs in `PROOF.md`, `verify.py`, and `TARGET.md`; zero worker handles in `PROOF.md`, `verify.py`, and `TARGET.md` prose; relative links only; `TARGET.md` status cleanly reflects `candidate`.

---

## 4. Minor Non-Blocking Editorial Remark

- `PROOF.md` L235 (Section 5 prose) writes `$S_1 \subseteq S_2 \subseteq \dots \subseteq S_{k^*} = S_{k^*+1}$` as shorthand for `$\widetilde{S}_1 \subseteq \widetilde{S}_2 \subseteq \dots \subseteq \widetilde{S}_{k^*} = \widetilde{S}_{k^*+1}$` defined in §4.2 (L188). Non-blocking; meaning is unambiguous.

---

## 5. Final Verdict

**`PASS`** — Both Theorem 1 (full resolution of Problem 1 of `LIPIcs.CONCUR.2017.40` for `1R1I` Petri nets) and Theorem 2 (generalization to $\mathrm{HRPN}$ + single inhibited place $p_I$, including arbitrary-dimension TRVASS) are mathematically sound, self-contained, and thoroughly verified. Ready for independent Gate 3 novelty review.
