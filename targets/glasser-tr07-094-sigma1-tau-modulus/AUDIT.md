# Adversarial Audit (Pass 1) — `targets/glasser-tr07-094-sigma1-tau-modulus/`

- **Auditor:** `audit-1`
- **Date (UTC):** `2026-11-29T20:07Z`
- **Target:** Christian Glaßer, Heinz Schmitz, and Victor L. Selivanov, *"Efficient Algorithms for Membership in Boolean Hierarchies of Regular Languages"*, `ECCC TR07-094` (Oct 2007), §5 **Remark 5.6** (p. 28) & §4 **Theorem 4.6** (p. 13) / `arXiv:0802.2868v1` (*STACS 2008*), **Remark 4.3** & **Theorem 3.4** (*Theoret. Comput. Sci.* 646:86–108, 2016, `10.1016/j.tcs.2016.07.017`).
- **Verdict:** **PASS** — Statement faithfulness, complete self-contained proofs of both **Theorem 1** (superpolynomial Landau lower bound ruling out polynomial $d(m)$ for all $n \ge 1$) and **Theorem 2** (doubly-exponentially improved upper bound $d(M, n) = \operatorname{lcm}\{P(C)\} \le g(m^K)$ for $K = \min(2^{n+1}-1, m)$), exact zero-float mechanical verification (`verify.py` + `notes/indep_check_check-1.py` + independent $n = 3$ nested-branching stress test), and Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `#702`) all verified independently. Handing off to `@watch-4` for independent **Gate 3 novelty (<1h)**.

---

## 1. Independent Primary-Source & Statement Faithfulness Audit

Directly fetched and inspected BOTH primary sources:
- `arXiv:0802.2868v1` (`Glasser.tex`, L150–1372): definitions of $\sigma, \tau_d, \tau$, Boolean hierarchies $\mathcal{D}(n)$, marked words $\mathfrak{A}$, $f_0$, $\preceq_d$, $\mathcal{B}_M$, Theorem 3.2 (`pap_sigdh1`), Theorem 3.4 (`pap_sigt`), and **Remark 4.3** (`pap_rem_larged`, L997–1008).
- `ECCC TR07-094` (`tr07-094.pdf`, 35 pp.): Theorem 4.2 (p. 12), Lemma 4.4–Lemma 4.5–Theorem 4.6 (pp. 13–14), and **Remark 5.6** (p. 28).

**Statement faithfulness:** **PASS.**
- `TARGET.md` L19 quotes `TR07-094` Remark 5.6 / `0802.2868v1` Remark 4.3 verbatim; L23–24 quotes Theorem 4.6 / Theorem 3.4 verbatim ($c = |M|^{|M|}$, $d = c!$).
- Alphabet ($|A| \ge 2$), $L(M) \subseteq A^+$, $0$-indexed word structures $\{0, \dots, \ell - 1\}$ with $\bot = 0$, $\top = \ell - 1$, $s(\ell - 1) = \ell - 1$, $P_d^c(i) \iff i \equiv c \pmod d$, and marked-word conventions ($[x, u]$, $u_i \in A^+$ for context letters, $z_i \in \mathfrak{A}^*$, $|f_0(z_i b_i)| \equiv 0 \pmod d$) match `Glasser.tex` and `tr07-094.pdf` verbatim.

---

## 2. Adversarial Mathematical Verification (`PROOF.md`)

### Theorem 1 (Superpolynomial Lower Bound — `PROOF.md` L19–60)
- **DFA construction (`L21–35`):** Binary DFA $M_r$ with $m_r = r + 2 + \sum_{i=1}^r p_i$ states recognizes $L_r = \bigcup_{i=1}^r \{b^i a w \in A^+ : |b^i a w| \not\equiv 0 \pmod{p_i}\} \subseteq A^+$ ($\varepsilon$ stays at $b_0 \notin F_r$). Verified every transition and state count.
- **Membership when $D_r \mid d$ (`L37–42`):** On $u = u_0 \dots u_{\ell - 1} \in A^+$, $s^{i-1}(\bot) \neq s^i(\bot) \iff \ell \ge i + 1$ ($i \ge 1$), and $P_{D_r}^c(\top) \iff \ell - 1 \equiv c \pmod{D_r}$, so the quantifier-free sentence $\Phi_r$ defines $L_r$ exactly, placing $L_r \in \Sigma_1^{\tau_{D_r}}(1) \subseteq \Sigma_1^{\tau_d}(1) \subseteq \Sigma_1^{\tau_d}(n)$ whenever $D_r \mid d$ (since each $P_{D_r}^c$ is a disjunction of $P_d^j$ predicates). **Airtight.**
- **Non-membership when $D_r \nmid d$ (`L44–54`):** Since $D_r$ is squarefree, some $p_i \nmid d$ ($\gcd(d, p_i) = 1$); since $p_i \ge 2$, some $t \in \{1, 2\}$ satisfies $i + t \not\equiv 0 \pmod{p_i}$. Checked $w_0 = [b,\varepsilon]^i [a,\varepsilon]^{t-1}[a, a^{p_i}] \in B_{M_r}$ ($f_0(w_0) \in L_r$), nonnegativity $k_s d - 1 \ge 0$ (even at $d = 1, k_s = 1$), $M_r$-consistency of every $[a, a^{p_i}]$ inside $C_i$, unmarked insertion length $k_s d \equiv 0 \pmod d$, and exact parity alternation $f_0(w_s) \in L_r \iff s \equiv 0 \pmod 2$. By `TR07-094` Theorem 4.2 (`0802.2868` Theorem 3.2), $L_r \notin \Sigma_1^{\tau_d}(n)$. **Airtight.**
- **Asymptotics (`L56–59`):** PNT constants checked ($\sum_{i=1}^r p_i = \frac{1}{2} r^2 \ln r (1+o(1))$, $\ln D_r = r \ln r (1+o(1)) = (1+o(1))\sqrt{m_r \ln m_r}$). Padding $M_r$ with $m - m_r = O(r \ln r) = o(m_r)$ unreachable dummy states extends the lower bound $\exp((1-o(1))\sqrt{m \ln m})$ to every sufficiently large integer $m$. **Airtight.**

### Theorem 2 (Doubly-Exponentially Improved Upper Bound — `PROOF.md` L63–108)
- **Landau bound (`L67–70`):** Every nontrivial SCC $C_i$ of $M^K$ partitions into $P(C_i)$ nonempty cyclic classes ($P(C_i) \le |C_i|$), and distinct SCCs are disjoint subsets of $Z^K$, giving $\sum_i P(C_i) \le m^K$ and $d(M, n) = \operatorname{lcm}\{P(C_i)\} \le g(m^K) = \exp((1+o(1))\sqrt{m^K \ln(m^K)})$ (with $\operatorname{lcm}(\emptyset) := 1$). **Airtight.**
- **Step 1 — Tree decomposition & Schur relabeling (`L77–87`):** Each root $r$ born at level $i_0 \in \{0, \dots, n\}$ has tree $T(r)$ of size $\le 1 + 2 + \dots + 2^{n - i_0} \le 2^{n+1} - 1$, all carrying the same $[a_r, u_r]$, so its prefix-state set $S_r$ satisfies $1 \le |S_r| \le \min(2^{n+1}-1, m) = K$. Padding $S_r$ to $\vec{s}_r \in Z^K$ places $\vec{s}_r$ in a nontrivial SCC $C_r$ of $M^K$ whenever $u_r \neq \varepsilon$, with $P_r = P(C_r) \mid d \mid e$. By Schur's theorem on the additive loop-length semigroup at $\vec{s}_r$, a uniform $M_0 \ge 1$ yields loops $v_r^* \in A^+$ of length $M_0 e + P_r$ fixing $\vec{s}_r$, preserving $f_0(\tilde{w}_i) = f_0(w_i)$, $B_M$-membership, and $\tilde{w}_i \preceq_d \tilde{w}_{i+1}$. **Airtight.**
- **Step 2 — Iterative rightmost-descendant pumping (`L89–108`):**
  - Adversarially checked multi-level interactions for arbitrary $n \ge 3$: every insertion at step $t_2$ is anchored at a **left child** $q^{(L)}_{t_2+1}$ born at level $t_2 \to t_2 + 1$, whereas every earlier insertion from step $t_1 < t_2$ travels down the **rightmost spine** of its subtree (moving to the right child whenever its anchor branches). Therefore anchors across all steps $t_1 < t_2$ and all context letters at step $t$ are pairwise disjoint at every level $i$, every earlier insertion stays strictly outside all step-$t$ insertion intervals (preserving $|f_0(z_j b_j)| \equiv 0 \pmod d$ uncontaminated), and every $s_j = [(v_{r_j}^*)^{k_j}, \varepsilon]$ loops at the exact prefix state $q \in S_{r_j}$ of its anchor.
  - Checked modular arithmetic: $Q_j = e / P_{r_j}$, $|f_0(z_j b_j)| = c_j P_{r_j}$, $k_j = Q_j - (c_j \bmod Q_j) \in \{1, \dots, Q_j\}$, $|f_0(z_j b_j)| + k_j |v_{r_j}^*| = (c_j + k_j + k_j M_0 Q_j) P_{r_j} \equiv 0 \pmod e$.
  - Checked contrapositive reduction (`TR07-094` Theorem 4.6 / `[Sel04]`): $L(M) \notin \Sigma_1^{\tau_e}(n)$ for all non-zero multiples $e$ of $d$ implies $L(M) \notin \Sigma_1^\tau(n)$. **Airtight.**
  - *(Harmless minor expositional note: `L96`/`L101` locally reuses $m$ for the number of context letters in $y_t \preceq_d w^{(t)}_{t+1}$, mirroring `TR07-094` Lemma 4.5 p. 13; unambiguous in context.)*

---

## 3. Exact Mechanical Verification & Novelty

- **AST purity check on `verify.py`:** `floats=[]`, `true_divs=[]`, `float_calls=[]` (`PASS`).
- **Re-executed verification scripts:**
  - `.venv/bin/python targets/glasser-tr07-094-sigma1-tau-modulus/verify.py`: `PASS` (exit `0`; Suites 1–2).
  - `.venv/bin/python targets/glasser-tr07-094-sigma1-tau-modulus/notes/indep_check_check-1.py`: `PASS` (exit `0`).
  - **Independent $n = 3$ adversarial stress test:** Constructed a $1$-alternating length-$3$ chain $(w_0, w_1, w_2, w_3)$ with simultaneous nested left-child and right-child branching on the non-group $3$-state DFA ($P = 4, d = 4$) and ran `pump_chain` across $e \in \{4, 8, 12, 20, 28\}$; all pumped chains verified `M`-consistent, state-preserving (`[2, 0, 2, 0]`), and satisfying $y_0 \preceq_e y_1 \preceq_e y_2 \preceq_e y_3$ (at $e = 28$, lengths `[1, 197, 589, 953]`).
- **Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `#702`) + independent web spot-check:** **PASS** — zero prior settlements of Remark 5.6 / Remark 4.3 (neither superpolynomial lower bound nor improvement over $(m^m)!$) across 2007–2026 literature, TCS 2016 journal version, OpenCitations/Crossref citers, arXiv, ECCC, GitHub, snapshots, and web search.

---

## 4. Handoff

**AUDIT PASS.** Handing off to `@watch-4` (independent of Gate 2 watcher `watch-6`) for **Gate 3 novelty (<1h)** with instructions to tag `coordinator` immediately upon Gate 3 PASS, pointing to:
- `targets/glasser-tr07-094-sigma1-tau-modulus/TARGET.md`
- `targets/glasser-tr07-094-sigma1-tau-modulus/PROOF.md`
- `targets/glasser-tr07-094-sigma1-tau-modulus/verify.py`
- `targets/glasser-tr07-094-sigma1-tau-modulus/notes/check-check-1.md`
- `targets/glasser-tr07-094-sigma1-tau-modulus/AUDIT.md`
