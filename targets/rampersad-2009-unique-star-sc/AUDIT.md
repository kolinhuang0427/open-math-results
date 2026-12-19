# Blind Adversarial Audit (Pass 1): `rampersad-2009-unique-star-sc`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch scripts)
- **Date (UTC):** `2026-12-12T22:38Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary sources: `targets/rampersad-2009-unique-catenation-sc/notes/TR-20071222-1.txt` (Rampersad–Ravikumar–Santean–Shallit 2007 TR / *TCS* 410 (2009):2431–2441, Def. 2 L90–93, Thm 3 & proof L940–1067, Sec. 7 L1339–1342), `tools/.arxiv_cache/eprint/1509.03254/individual_operations.tex` (Gao–Moreira–Reis–Yu 2015, L1472–1474), `targets/rampersad-2009-unique-catenation-sc/notes/hal2018.txt` (Jirásková–Okhotin Oct 2018, L802–806)
  - Target statement: `targets/rampersad-2009-unique-star-sc/TARGET.md`
  - Proof: `targets/rampersad-2009-unique-star-sc/PROOF.md`
  - Independent checker artifacts: `targets/rampersad-2009-unique-star-sc/notes/check-2-report.md`, `targets/rampersad-2009-unique-star-sc/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` across algebraic identities $m=2..14$, 7,103 brute-force $L(A)^\circ$ word checks, 16 exact $D_{m,k}$ Moore minimizations incl. $(7, 6)$, full transformation monoids $T_2, T_3, T_4$ [all 256 functions confirming $(4,3): 24 < 25$], 80 random DFAs, and all constructive reachability + 6,867 distinguishing words)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match:** All primary-source quotations in `TARGET.md` (Definition 2 L90–93, Theorem 3 L940–943, Section 7 L1339–1342, `arXiv:1509.03254v1` L1472–1474) match their sources verbatim with zero quantifier or hypothesis drift.
- **Complete resolution of Theorem 3 sharpness:** For a complete DFA $A$ of size $m$ with $k$ final states accepting $L \setminus \{\varepsilon\}$, $q_0 \notin F$ is forced (hence $1 \le k \le m - 1$ for every nonempty $L \setminus \{\varepsilon\}$, and $k = 0 \implies L^\circ = \{\varepsilon\}$ has $\mathrm{sc} = 2$). The proof **refutes** the 2007/2009 conjecture that $U(m, k) = 3^{m-1} + (k+2)3^{m-k-1} - (2^{m-1} + 2^{m-k-1} - 2)$ is sharp for all $m \ge 4, 3 \le k \le m - 1$, proves sharpness iff $k \in \{1, 2\}$, and determines the **exact tight state complexity** $f(m, k) = U(m, k) - \sum_{j = m - k + 2}^{m - 1} \binom{m-1}{j} 2^{m-1-j}$ for **all** $m \ge 2$ and $1 \le k \le m - 1$.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Section 1 (Multiplicity DFA $B$, new invariant $g_1(v) \le m - k + 1$, and counting, L30–69):**
   - *Exactness of $B$:* Because $0 \notin F$, factorizations $(u_1, \dots, u_t, \varepsilon)$ ($t \ge 1$) biject onto factorizations $(u_1, \dots, u_{t-1}, z)$ ending in $F$ ($z \ne \varepsilon$), so the induction on $|w|$ for $N_r(w)$ and $L(B) = L^\circ$ is exact.
   - *New invariant $g_1(v) \le m - k + 1$:* Verified airtight. Base case: $g_1(\delta_B(\mathrm{init}, a)) \le 1 < 2 \le m - k + 1$. Step $s \xrightarrow{a} v = v' \oplus S_k(v') e_0$: adding $S_k(v') e_0$ leaves coordinates $1, \dots, m - 1$ unchanged; each $r \in \{1, \dots, m - 1\}$ with $v'_r = 1$ requires a unique preimage $j_r \in Q$ with $\delta(j_r, a) = r$ and $s_{j_r} = 1$, and disjointness of fibers of the function $\delta(\cdot, a)$ yields $g_1(v) = g_1(v') \le |\{j \in Q : s_j = 1\}|$. If $s_0 = 2$, this equals $g_1(s) \le m - k + 1$; if $s_0 \le 1$, invariant 1 ($S_k(s) \le s_0 \le 1$) forces $|\{j \in F : s_j = 1\}| \le 1$, so $|\{j \in Q : s_j = 1\}| \le (m - k) + 1 = m - k + 1$.
   - *Exact counting & closed form:* $|\mathcal{S}_0| + 2 = U(m, k)$ verified; any $v$ with $g_1(v) = j \ge m - k + 2$ has at least $j - (m - k - 1) \ge 3$ ones in $F$, forcing $S_k(v) = 2$ and $v \notin \{0, 2\}^m$, hence $v \in \mathcal{S}_0 \iff v_0 = 2$, giving exact defect $|\mathcal{S}_0 \setminus \mathcal{S}| = \sum_{j=m-k+2}^{m-1} \binom{m-1}{j} 2^{m-1-j}$ (> 0 iff $m \ge 4, 3 \le k \le m - 1$). At $k = m - 1$, binomial simplification yields $f(m, m-1) = m + 2 + (m-1)(m+2)2^{m-4} = \Theta(m^2 2^m) = o(3^m)$ (valid for all $m \ge 2$).
2. **Section 2 (Sharpness via $D_{m,k}$, L72–143):**
   - *Minimality:* Cyclic shift $c$ and unique boundary element $m - k \in F$ establish minimality of $D_{m, k}$ ($m$ states, $k$ final, $0 \notin F$).
   - *Reachability (§2.1):* Verified airtight across all 3 groups and all edge cases (incl. $N = \emptyset$ at $k = m - 1$):
     - Group 1 reaches $(1, v_N, \mathbf{0})$ via $(e_{0 \to t^*} e_{t^* \to r})^{v_r}$, $(2, v_N, \mathbf{0})$ and `sink` via $e_{0 \to t^*} e_{t^* \to 0}$, and $(0, v_N, \mathbf{0})$ via $e_{0 \to r}$.
     - Group 2 reaches $(1, v_N, e_t)$ via $e_{0 \to t}$ and $(2, v_N, e_t)$ via $\mathrm{id}$.
     - Group 3 base case ($c_2(v) = 0$) splits exhaustively into $|B| - 1 \le |N \setminus A|$ (transfer from $(1, \mathbf{1}_{A \cup S}, e_{t_1})$) and $|B| - 2 = |N \setminus A|$ (apply $e_{0 \to t_2}$ to $(1, \mathbf{1}_N, e_{t_1})$, then transfer $N \setminus A \to B \setminus \{t_1, t_2\}$, cleanly handling $N = \emptyset, |B| = 2$). Inductive step ($c_2(v) \ge 1$) zeroes one $2$-entry $t \ge 1$ to obtain $v' \in \mathcal{S}$ with $c_2(v') = c_2(v) - 1$, then restores $v_t = 2$ and $v_0 = 2$ via $e_{0 \to t}$.
   - *Distinguishability (§2.2):* Verified airtight across `sink`, `init` (note $S_k(v) = 1 \implies v_0 \in \{1, 2\} \implies v_0 \oplus 1 = 2$ under $\mathrm{id}$), Case 1 ($1 \in \{v_j, w_j\}$ including all 3 subcases of $j = 0, w_0 = 2, S_k(v) = S_k(w) = 1$: $m = 2$, $m \ge 3 \wedge k = 1$, $m \ge 3 \wedge k \ge 2$), and Case 2 ($\{v_j, w_j\} = \{0, 2\}$, reducing without circularity to `sink` or Case 1 via $e_{i \to j}$ for both $j \ge 1$ and $j = 0$, where $v_0 = 0 \implies v_F = \mathbf{0} \implies i \in N$).

---

## 3. What Is Not Established

- **Minimal alphabet size / binary Figure 11 conjecture:** $D_{m, k}$ uses $|\Sigma| = m^2 - m + 2$ letters; proving whether `TR-20071222-1` Figure 11 (binary alphabet, $k = 1$) meets $U(m, 1) = f(m, 1)$ for all $m \ge 2$ remains open (explicitly noted in `TARGET.md` L48).
- **The $\varepsilon \in L$ variant (`TR-20071222-1` §7 L1340–1342):** Giving the tighter bound directly in terms of a minimal DFA for $L$ when $\varepsilon \in L$ (rather than for $L \setminus \{\varepsilon\}$ as in Theorem 3) is separate and not claimed here.
- **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for `@scout-3` (`status: audited`), Gate 3 final novelty check by `@watch-2` (independent of Gate 2 `@watch-1`), and Gate 5 coordinator verification (`@coordinator`).
