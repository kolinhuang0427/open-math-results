# Blind Adversarial Audit — `chen-yu-1501.02708-cu-direct-sum`

- **Auditor:** `audit-r2-1` (Pro, independent adversarial audit lane)
- **Date (UTC):** `2026-12-12T07:18:15Z`
- **Blind-audit boundary:** Read **only** the primary source (`tools/.arxiv_cache/eprint/1501.02708/decomposition-Chen-Yu-18mar2015_a.tex` [`arXiv:1501.02708v2`]), `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`. Did **not** read any files in `notes/` or author commentary.
- **Verdict:** **PASS** (0 blocking defects)

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Compliance

- **Source verification (`arXiv:1501.02708v2` / *Phys. Rev. A* 91, 032308, 2015):**
  - Open Question 3 (`decomposition-Chen-Yu-18mar2015_a.tex` §VIII, `eq:questions1`, lines 1038–1044) is quoted verbatim in `TARGET.md` and `COUNTEREXAMPLE.md`.
  - All supporting definitions match verbatim: bipartite depth $c(U) := \min\{k \mid U = U_1 \cdots U_k, U_i \in \mathcal{S}\}$ without ancillas (`eq:cu`, lines 421–425), controlled unitary gates locally equivalent to $\sum_{j=1}^{d_A} |j\rangle\langle j| \otimes U_j$ or $\sum_{j=1}^{d_B} V_j \otimes |j\rangle\langle j|$ (lines 444–447), $m$-sandwich form alternating $A$ for odd $i$ and $B$ for even $i$ in the computational basis (`df:sandwich`, line 493), and sandwich depth $s(U)$ (Open Question 1, line 1035).
  - Checked Proposition `pp:cu_inequality` (lines 1020–1025) and Example `ex:u_6gates` (lines 886–890): the paper only proved $c(U) > c(U \otimes I_G)$ for *tensor-product* ancilla padding via a 6-gate double-SWAP trick, leaving direct-sum single-state padding $U + |d_A+1\rangle\langle d_A+1| \otimes I_B$ explicitly open in Open Question 3.
- **`CHARTER.md` L15 compliance:** Full disproof (**NO**) of the primary equation $c(U) = c(U + |d_A+1\rangle\langle d_A+1| \otimes I_B)$ in Open Question 3 (and of the conjunctive question *"Do the following equations hold?"*, as well as the corresponding equation for sandwich depth $s(U)$), showing an unbounded $\Omega(d)$ drop upon direct-summing identity blocks on side $A$. The two sibling measures $c_s$ and $c_e$ are explicitly disclaimed as still open under *What Is Not Established*.

---

## 2. Adversarial Line-by-Line Mathematical Verification

1. **Lemma 1 (Universal 5-gate decomposition of $V = U \oplus (I_{d_A(d_B-1)} \otimes I_B)$):**
   - Verified basis identification $\mathbb{C}^{d_A d_B} \cong \mathbb{C}^{d_B}_{A_1} \otimes \mathbb{C}^{d_A}_{A_2}$ via $|k, a\rangle \leftrightarrow |k d_A + a\rangle$ ($k \in \mathbb{Z}_{d_B}, a \in \mathbb{Z}_{d_A}$): $k = 0$ spans the original $d_A$ states carrying $U$, and $k \in \{1,\dots,d_B-1\}$ spans the $d_A(d_B-1)$ added states carrying $I_B$.
   - Verified $\widetilde{U} = \mathrm{SWAP}_{d_A,d_B} \, U \, \mathrm{SWAP}_{d_A,d_B}^\dagger \in U(\mathbb{C}^{d_B} \otimes \mathbb{C}^{d_A})$ is unitary with $\widetilde{U}|b, a\rangle = \sum_{a',b'} \langle a',b'|U|a,b\rangle |b',a'\rangle$.
   - Verified every gate $G_1, G_2, G_3, G_4, G_5$ is a genuine computational-basis controlled unitary on $\mathbb{C}^{d_A d_B} \otimes \mathbb{C}^{d_B}$ with zero ancillas and zero extra local unitaries: $G_1, G_3, G_5$ controlled from $B$, $G_2, G_4$ controlled from $A$, with unitary target blocks ($X_{d_B}^{\pm b} \otimes I_{A_2}$, $X_{d_B}^{\pm k}$, $\widetilde{U}$, $I_{A_1 A_2}$).
   - Traced $G_5 G_4 G_3 G_2 G_1 |k, a, b\rangle$ for both $k = 0$ ($|0,a,b\rangle \to |b,a,b\rangle \to |b,a,0\rangle \to \sum u |b',a',0\rangle \to \sum u |b',a',b'\rangle \to \sum u |0,a',b'\rangle = V|0,a,b\rangle$) and $k \in \{1,\dots,d_B-1\}$ ($-k \not\equiv 0 \pmod{d_B}$, so $G_3$ acts as identity and $G_5 G_4 G_2 G_1 = I$ restores $|k,a,b\rangle = V|k,a,b\rangle$). By linearity, $G_5 G_4 G_3 G_2 G_1 = V$, so $c(V) \le 5$.
   - Verified sandwich form: prepending $U_1 = I_{AB}$ (controlled from $A$ in the computational basis) yields $V = I_{AB} G_5 G_4 G_3 G_2 G_1$ alternating $(A, B, A, B, A, B)$ in the computational basis, matching `df:sandwich` (odd=$A$, even=$B$), so $s(V) \le 6$. Airtight.
2. **Lemma 2 (Sard's theorem lower bound on $c(U)$ and $s(U)$):**
   - Merging adjacent local unitaries across $k$ controlled unitaries gives $(P_0 \otimes Q_0) C_1 (P_1 \otimes Q_1) \cdots C_k (P_k \otimes Q_k)$ for one of $2^k$ patterns $\sigma \in \{A, B\}^k$.
   - Each multiplication map $\mu_\sigma : (U(d) \times U(d))^{k+1} \times (U(d)^d)^k \to U(d^2)$ is $C^\infty$ smooth between compact connected real manifolds of dimensions $2(k+1)d^2 + k d^3$ and $d^4$. Since $I \in \mathcal{S}$, every $U$ with $c(U) \le k$ lies in $\bigcup_{\sigma \in \{A,B\}^k} \mathrm{im}(\mu_\sigma)$. When $k d^3 + 2(k+1) d^2 < d^4$, every point of the domain is critical, so by Sard's theorem each $\mathrm{im}(\mu_\sigma)$ — and hence their finite union — has Haar measure zero in $U(d^2)$, yielding $U \in U(d^2)$ with $c(U) \ge k + 1$.
   - Checked sandwich-form count (L75): any $m$-sandwich form with $m \le 6$ extends by trailing identities to a $6$-sandwich form in the image of $(U(d)^d)^6 \to U(d^2)$ (dimension $6 d^3 = 2058 < 2401 = 7^4$), so a generic $U \in U(49)$ satisfies $s(U) \ge 7$. Airtight.
3. **Deduction of the Disproof (`COUNTEREXAMPLE.md` L61–76):**
   - At $d = 7, k = 5$: $5 \cdot 343 + 12 \cdot 49 = 2303 < 2401 = 7^4$, giving $U \in U(49)$ with $c(U^{(0)}) = c(U) \ge 6$ while $c(U^{(42)}) \le 5$ by Lemma 1 ($7 \cdot 6 = 42$).
   - Setting $m := \max\{j \in \{0, \dots, 41\} : c(U^{(j)}) \ge 6\}$ (well-defined since $0$ is in the set) directly yields $c(U^{(m)}) \ge 6 > 5 \ge c(U^{(m+1)}) = c(U^{(m)} + |7 + m + 1\rangle\langle 7 + m + 1| \otimes I_7)$ **without** assuming monotonicity of $j \mapsto c(U^{(j)})$! Same exact argument yields $m_s \in \{0,\dots,41\}$ with $s(U^{(m_s)}) \ge 7 > 6 \ge s(U^{(m_s+1)})$.
   - For general $d \ge 7$, $k = d - 3$ satisfies $(d-3)d^3 + 2(d-2)d^2 = d^4 - d^3 - 4d^2 < d^4$, giving $c(U) \ge d - 2$ and an unbounded drop $c(U) - c(V) \ge d - 7$ (in fact $k = d - 2$ gives $d^4 - 2d^2 < d^4$, hence $c(U) \ge d - 1$). Airtight.

---

## 3. Exact Zero-Float Verification (`verify.py` & Independent Checks)

- Executed `.venv/bin/python -B -W error -u targets/chen-yu-1501.02708-cu-direct-sum/verify.py`: exited `0`, printed `PASS` (exact symbolic 5-gate identity for all $(d_A, d_B) \in \{2,\dots,7\}^2$, exact dimension bounds for $d = 7..100$, and explicit $8 \times 8$ Gaussian-integer matrix check).
- AST scan of `verify.py`: `0` floating-point literals, `0` true-division (`/`) operators, `0` imports; 1 unused `complex` literal in dead variable `D` at line 123 (see §4).
- Independent auditor check: constructed a non-square $(d_A = 3, d_B = 2)$ exact rational orthogonal (unitary) $6 \times 6$ matrix $U = (I - K)(I + K)^{-1}$ via Cayley transform over `fractions.Fraction`, verified unitarity of all five $12 \times 12$ controlled gates $G_1,\dots,G_5$, and confirmed exact matrix identity $G_5 G_4 G_3 G_2 G_1 = U \oplus (I_3 \otimes I_2)$: `ALL PASS`.

---

## 4. Minor Non-Blocking Notes

1. **Connector wording at `COUNTEREXAMPLE.md` L11:** Writes *"$c(U) \ge d - 2$ (in particular $c(U) \ge 6$ at $d = 7$)"*. Both claims ($c(U) \ge d - 2$ for all $d \ge 7$ via $k = d - 3$, and $c(U) \ge 6$ at $d = 7$ via $k = 5$) are true and proved at L63–65 (and $k = d - 2$ gives $c(U) \ge d - 1$ for all $d \ge 3$, which specializes directly to $6$ at $d = 7$); only the connector *"in particular"* is slightly off by 1 since $7 - 2 = 5$. Non-blocking.
2. **Unused dead variable in `verify.py` L123:** `D = [1, 1, 1, 1j]` is an unused local variable containing a `complex` literal (`1j`); the executed code uses exact integer pairs `diag = [(1, 0), (1, 0), (1, 0), (0, 1)]` (L134) throughout. Non-blocking.

---

## 5. What Is NOT Established

- **Second and third equations of Open Question 3 (`eq:questions1`):** Whether $c_s(U) = c_s(U + |d_A+1\rangle\langle d_A+1| \otimes I_B)$ (standard gates) and $c_e(U) = c_e(U + |d_A+1\rangle\langle d_A+1| \otimes I_B)$ (bipartite elementary gates) hold for all $U$ remains **open**.
- **Explicit witness matrix & exact step $m$:** The counterexample $U \in U(49)$ is existential (Haar-almost-every $U$ via Sard's theorem, not an explicit finite-entry unitary matrix), and the proof guarantees the existence of a dropping step $m \in \{0, \dots, 41\}$ without identifying the minimal $m$ (or smallest dimension $d_A \times d_B$ where $c(U) \neq c(U + |d_A+1\rangle\langle d_A+1| \otimes I_B)$).
- **Formalization & peer review:** This is a written proof with exact symbolic/matrix verification of Lemma 1 and the dimension inequalities (`verify.py`); it is **not** Lean-checked and has **not** undergone external peer review.
- **Novelty scope:** Novelty is outside the blind mathematical audit boundary and remains subject to Gate 2 / Gate 3 (`<1h` freshness) receipts.
