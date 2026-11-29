# Independent Verification Report — `targets/glasser-tr07-094-sigma1-tau-modulus/`

- **Checker:** `check-1`
- **Verdict:** **PASS**
- **Primary Source:** `tools/.arxiv_cache/pdf/0802.2868.pdf` (`arXiv:0802.2868v1` / STACS 2008, equivalent to `ECCC TR07-094`)
- **Gate 2 Receipt:** `targets/glasser-tr07-094-sigma1-tau-modulus/notes/novelty-gate2-watch-6.md` (**PASS**, verified by `watch-6`)

---

## 1. Statement Faithfulness Check

Verified `TARGET.md` and `PROOF.md` against `tools/.arxiv_cache/pdf/0802.2868.pdf`:

- **Definitions & Notation:**
  - `TARGET.md` quotes Remark 4.3 (`0802.2868v1` p. 10 = `TR07-094` Remark 5.6 p. 28) and Theorem 3.4 (`0802.2868v1` p. 9 = `TR07-094` Theorem 4.6): for every DFA $M$ of size $m = |M|$, $L(M) \in \Sigma_1^\tau(n) \implies L(M) \in \Sigma_1^{\tau_d}(n)$ with $d = c!$ where $c = |M|^{|M|}$.
  - Quantifiers, alphabet conventions ($A^+$, marked words $(w, f_0)$ with $w = u_0 u_1 \dots u_r$, $u_i \in A^+$, and `preceq_d` requiring $z \in A^+$ modulo $d$ congruence), and the `Sigma_1^tau(n) = union_d Sigma_1^{tau_d}(n)` characterization via Theorem 3.2 (absence of $n$-alternating $\preceq_d$-chains $(u_0, \dots, u_n)$ alternating between $L(M)$ and $\overline{L(M)}$) match `0802.2868v1` pp. 2, 5, 8–10 verbatim.
- **No statement drift or missing hypotheses** detected in `TARGET.md` or `PROOF.md`.

---

## 2. Independent Mathematical Audit of `PROOF.md`

### Theorem 1 (Superpolynomial Lower Bound $D_r = \exp((1+o(1))\sqrt{m_r \ln m_r})$)
- **Construction of $M_r$:** Binary DFA over $A = \{a, b\}$ with $m_r = r + 2 + \sum_{i=1}^r p_i$ states (prefix states $b_0, \dots, b_r$, sink state $\mathrm{dead}$, and $p_i$-cycles $C_i = \{(i,0), \dots, (i, p_i-1)\}$ entered via $a$ from $b_i$), accepting $L_r = \bigcup_{i=1}^r \{ b^i a w \in A^+ : |b^i a w| \not\equiv 0 \pmod{p_i} \}$.
- **$\Sigma_1^{\tau_{D_r}}(1)$ Membership:** Quantifier-free sentence $\Phi_r$ in signature $\tau_{D_r} = \{\le, Q_a, Q_b, \bot, \top, p, s, P_{D_r}^0, \dots, P_{D_r}^{D_r - 1}\}$ tests $s^{i-1}(\bot) \neq s^i(\bot)$ (length $\ge i+1$), $Q_b(s^t(\bot))$ for $0 \le t < i$, $Q_a(s^i(\bot))$, and $\bigvee_{c+1 \not\equiv 0 \pmod{p_i}} P_{D_r}^c(\top)$, defining $L_r$ on $A^+$ directly and hence placing $L_r \in \Sigma_1^{\tau_{D_r}}(1) \subseteq \Sigma_1^{\tau_d}(n)$ whenever $D_r \mid d$.
- **Non-membership when $D_r \nmid d$:** Pick prime $p_i \nmid d$ ($\gcd(d, p_i) = 1$) and $t \in \{1, 2\}$ with $i+t \not\equiv 0 \pmod{p_i}$. Starting from $w_0 = [b, \varepsilon]^i [a, \varepsilon]^{t-1} [a, a^{p_i}] \in B_{M_r}$ ($f_0(w_0) = b^i a^t \in L_r$), inductively replace the final $[a, a^{p_i}]$ by $[a, a^{p_i}][a, \varepsilon]^{k_s d - 1}[a, a^{p_i}]$ where odd $s$ picks $k_s \in \{1, \dots, p_i-1\}$ with $|f_0(w_{s-1})| + k_s d \equiv 0 \pmod{p_i}$ and even $s$ sets $k_s = 1$. Every step preserves $B_{M_r}$, gives $w_{s-1} \preceq_d w_s$ (unmarked insertion length $k_s d \equiv 0 \pmod{d}$), and alternates $f_0(w_s) \in L_r \iff s \equiv 0 \pmod 2$, yielding a $1$-alternating chain of length $n$ in $(B_{M_r}; \preceq_d)$ and thus $L_r \notin \Sigma_1^{\tau_d}(n)$ by `TR07-094` Theorem 4.2 (`0802.2868` Theorem 3.2).
- **Asymptotics:** Prime Number Theorem gives $\sum_{i=1}^r p_i \sim \frac{1}{2} r^2 \ln r$ and $\ln D_r = \sum_{i=1}^r \ln p_i \sim r \ln r$, yielding $D_r = \exp((1+o(1))\sqrt{m_r \ln m_r})$, ruling out any polynomial bound $d(m, n) \le \mathrm{poly}(m)$ for every $n \ge 1$.

### Theorem 2 (Improved Upper Bound $d(M, n) = \operatorname{lcm}\{P(C)\} \le g(m^K)$)
- **Product-SCC bound:** Define $d(M, n) = \operatorname{lcm}\{P(C)\}$ over nontrivial SCCs $C$ of the $K$-fold product DFA $M^K$, where $K := \min(2^{n+1}-1, m)$ and $\operatorname{lcm}(\emptyset) := 1$. Because distinct nontrivial SCCs $C_i$ of $M^K$ are disjoint subsets of $Z^K$ and each decomposes into $P(C_i)$ cyclic classes ($P(C_i) \le |C_i|$), $\sum_i P(C_i) \le m^K$, bounding $d(M, n) \le g(m^K) = \exp((1+o(1))\sqrt{m^K \ln(m^K)})$ via Landau's function $g$, exponentially/doubly-exponentially improving $(m^m)!$.
- **Contrapositive pumping ($L(M) \notin \Sigma_1^{\tau_d}(n) \implies L(M) \notin \Sigma_1^\tau(n)$ for $d := d(M,n)$):**
  - Given a $1$-alternating chain $(w_0, \dots, w_n)$ in $(B_M; \preceq_d)$ and any non-zero multiple $e$ of $d$, parent-to-child matching induces trees $T(r)$ of size $\le 2^{n+1}-1$ whose prefix-state sets $S_r$ satisfy $1 \le |S_r| \le K$.
  - **Step 1 (Schur relabeling):** Padding $S_r$ to $\vec{s}_r \in Z^K$ places $\vec{s}_r$ in a nontrivial SCC $C_r$ of $M^K$ with $P_r = P(C_r) \mid d$; by Schur's theorem on loop lengths at $\vec{s}_r$, there exists a uniform $M_0 \ge 1$ and loops $v_r^* \in A^+$ of length $M_0 e + P_r$ fixing $\vec{s}_r$, preserving $f_0(\tilde{w}_i) = f_0(w_i)$, $B_M$-membership, and $\tilde{w}_i \preceq_d \tilde{w}_{i+1}$.
  - **Step 2 (Iterative $t = 0, \dots, n-1$ rightmost-descendant pumping):** At step $t$, setting $k_j := Q_j - (c_j \bmod Q_j) \in \{1, \dots, Q_j\}$ ($Q_j := e/P_{r_j}$, $|f_0(z_j b_j)| = c_j P_{r_j}$) and inserting $s_j := [(v_{r_j}^*)^{k_j}, \varepsilon]$ immediately after the rightmost descendant $\rho_i(p_j^{(L)})$ in $w_i^{(t)}$ ($t+1 \le i \le n$) achieves $y_t \preceq_e y_{t+1}$ while keeping every subsequent relation $w_i^{(t+1)} \preceq_d w_{i+1}^{(t+1)}$ and all prefix states intact, yielding a $1$-alternating chain $(y_0, \dots, y_n)$ in $(B_M; \preceq_e)$ for every multiple $e$ of $d$. All edge cases ($\operatorname{lcm}(\emptyset) = 1$, $K < 2^{n+1}-1$, non-group DFAs) hold.

---

## 3. Independent Exact Verification & Target Verifier Output

Wrote an independent exact verifier (`targets/glasser-tr07-094-sigma1-tau-modulus/notes/indep_check_check-1.py`) directly from the definitions in `0802.2868v1` and `PROOF.md`, and ran both scripts:

1. **Independent check:**
   `.venv/bin/python -u targets/glasser-tr07-094-sigma1-tau-modulus/notes/indep_check_check-1.py`
   - Exhaustively verified `M_r == L_r == Phi_r` on all binary words of lengths `1..9` for `r = 1..4`.
   - Verified 1-alternating `preceq_d` chains across all `1 <= d <= D_r` not dividing `D_r` for `r = 2, 3` (`n = 1..4`) and superpolynomial primorial bounds (`D_10 > m_10^4`, `D_13 > m_13^6`).
   - Verified product-SCC `d(M, 1) = 6` on a 5-state non-group DFA and full end-to-end Step 1 + Step 2 rightmost-descendant pumping on `trans4` (`d = 2`, `n = 1, 2`, `e in [2, 4, 6, 10]`) and `trans3p` (`d = 3`, `n = 1`, `e in [3, 6, 9]`).
   - Output:
     ```text
     [indep] Theorem 1 (M_r == L_r == Phi_r, alternating chains, primorial bounds) passed
     [indep] Theorem 2 (product-SCC periods & full Step 1+2 rightmost-descendant pumping) passed
     PASS
     ```
   - Exit code: `0`.

2. **Target verifier:**
   `.venv/bin/python targets/glasser-tr07-094-sigma1-tau-modulus/verify.py`
   - Output:
     ```text
     Suite 1: Superpolynomial lower bound M_r ...
       PASS (verified r=2,3,4 chains, prefix invariants, and D_10=6469693230 > m_10^4=395254161)
     Suite 2: SCC-period bound & end-to-end pumping ...
       m=3 exhaustive K=3: max d(M,1) = 4 (vs (3^3)! = 10888869450418352160768000000)
       non-group m=3 DFA: d(M,1)=4, d(M,2)=4
       PASS (exhaustive m=3, non-group P=4 n=1,2, and 6-state lcm=6 multi-context pumping verified)
     PASS
     ```
   - Exit code: `0`.
