# Blind Audit Report (`audit-2`): `targets/fiorini-1306.3119-flow-extension-lb/`

- **Auditor:** `audit-2` (blind Pro auditor, `auto`)
- **Timestamp (UTC):** `2026-12-13T00:48:52Z`
- **Verdict:** **`PASS`**
- **Result label (`CHARTER.md` L101):** `written proof, internally audited` (complete written proof reducing unconditionally to classical published theorems — LPS 1988 / DSV 2003, Birkhoff–von Neumann, Falikman–Egorychev 1981, Brégman 1973, and `1306.3119` Lemmas 2–4 — with all numerical inequalities and finite-field generator properties independently verified in pure exact integer/`Fraction` arithmetic)
- **Blindness confirmation:** Audited strictly from the primary source (`arXiv:1306.3119v1` / `flow_extensions.tex`), external bibliographic verification of LPS (1988) Theorem 4.1 and Davidoff–Sarnak–Valette (2003) Theorem 4.2.2, `TARGET.md`, and `PROOF.md` (skipping the author's candidate board post `#212` and reading no author screening/attempt/log/triage-brief files; `verify.py` and `notes/check-check-1.md` were inspected only for mechanical verification after completing the full independent proof audit and independent pure-integer checks).

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Scope Check

1. **Fiorini and Pashkovich (`arXiv:1306.3119v1`, `flow_extensions.tex`; *Math. Program.* 2015):**
   - Verified §5 Open Problem (iii) (`L490`) verbatim: *"All the lower bounds obtained here are of the type $2^{\Omega(\sqrt{d})}$, where $d$ is the dimension of $P$. Find an explicit $0/1$-polytope $P$ such that every uncapacitated flow-based extension has size $2^{\Omega(d)}$."*
   - Verified §2.4–§3 definitions (`L180–225`): flow polyhedron $Q$, uncapacitated flow-based extension $\pi(Q) = P$, size = $|A|$ (number of arcs), WLOG $k = 1$ when $P \neq \{0\}$ (`L218`), and affine-to-linear conversion at cost $+1$ arc (`L205`).
   - Verified Lemmas 2, 3, and 4 verbatim (`lem:nonnegative_pi` L278, `lem:acyclic` L298, `lem:equations` L310): all hypotheses ($P_q \subseteq \mathbb{R}_+^{E(G_q)}$, nonempty, $P_q \neq \{0\}$, $\sum_{e \in \delta(u)} x_e = 1$ valid on $P_q$) hold unconditionally for $P_q = \mathrm{PM}(G_q)$.
   - **Full-statement check (`CHARTER.md` L15):** Settles Open Problem (iii) unconditionally and completely via an explicit polynomial-time constructible infinite family of $0/1$-polytopes $P_q$ with $d_q = 4092 n + 1 \to \infty$ and extension size $\ge \frac{1}{2}(e^{d_q/615{,}000} - 1) = 2^{\Omega(d_q)}$.
2. **External Classical Theorems Verified:**
   - **Lubotzky–Phillips–Sarnak (1988, *Combinatorica* 8(3):261–277, Theorem 4.1) & Davidoff–Sarnak–Valette (2003, Theorem 4.2.2):** Confirmed exact theorem numbers and statements: for distinct primes $p, q \equiv 1 \pmod 4$ with $\left(\frac{p}{q}\right) = -1$ and $q > 2\sqrt{p}$, $X^{p, q} = \mathrm{Cay}(\mathrm{PGL}_2(\mathbb{F}_q), S_q)$ is a simple, connected, bipartite, $(p+1)$-regular Ramanujan graph on $2n = q(q^2 - 1)$ vertices with bipartition $L = \mathrm{PSL}_2(\mathbb{F}_q)$, $R = \mathrm{PGL}_2(\mathbb{F}_q) \setminus \mathrm{PSL}_2(\mathbb{F}_q)$, and every adjacency eigenvalue $\mu \neq \pm(p+1)$ satisfying $|\mu| \le 2\sqrt{p}$.
   - **Birkhoff–von Neumann, Falikman (1981) / Egorychev (1981) ($\operatorname{perm}(D) \ge n!/n^n$), and Brégman (1973) ($\operatorname{perm}(M) \le \prod_i (d_i!)^{1/d_i}$):** All applied under their exact hypotheses.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md` L1–167)

- **Section 2.1 (Explicit family $G_q = X^{4093, q}$, L20–38):**
  - $p = 4093$ is prime and $4093 \equiv 1 \pmod 4$; Dirichlet's theorem on $q \equiv 1 \pmod 4, q \equiv r \pmod p$ (quadratic nonresidue $r$) + quadratic reciprocity yields infinitely many primes $q > p$ with $\left(\frac{p}{q}\right) = -1$.
  - Jacobi's four-square theorem gives $|\mathcal{Q}_p| = 8(p+1)/8 = p + 1 = 4094$.
  - Verified directly: $\det g(a) = p$ (non-square in $\mathbb{F}_q$), $g(a_0, -a_1, -a_2, -a_3) = p\, g(a)^{-1}$ (symmetric), $g(a) \neq \lambda I$ (since $q^2 \nmid (a_1^2 + a_2^2 + a_3^2)$ as $0 < a_1^2 + a_2^2 + a_3^2 < p < q^2$), and all $p + 1$ matrices are distinct in $\mathrm{PGL}_2(\mathbb{F}_q)$ (from $|a_i \mp b_i| \le 2\sqrt{p} < p < q$ and $a_0, b_0 > 0$).
  - Since $A(G_q) = \begin{pmatrix} 0 & B \\ B^T & 0 \end{pmatrix}$ has spectrum $\pm \sigma_1(B), \dots, \pm \sigma_n(B)$ with simple $\sigma_1(B) = c$, $\sigma_2(B) \le 2\sqrt{4093} < 128$ ($16372 < 16384$).
- **Section 2.2 (Dimension $d_q = 4092 n + 1$, L39–44):**
  - $x^* = \frac{1}{c} \mathbf{1}_{E(G_q)} \in P_q$ has strictly positive coordinates, so $\operatorname{aff}(P_q) = \{x : x(\delta(u)) = 1\ \forall u\}$. Connected bipartiteness gives incidence-matrix rank $2n - 1$, hence $d_q = cn - (2n - 1) = 4092n + 1 \le 4093n$, and $n/150 \ge d_q / 613{,}950 > d_q / 615{,}000$.
- **Section 2.3 & Lemma 1 (Permanent bounds & Bipartite EML, L46–73):**
  - Falikman–Egorychev gives $\mathrm{pm}(G_q) \ge c^n n! / n^n > (c/e)^n$. Brégman's $g(r) = (r!)^{1/r}$ ($g(0) = 0$) is strictly increasing on $r \ge 1$ since $r! < (r+1)^r$.
  - Lemma 1 SVD proof is completely rigorous: $\mathbf{1}/\sqrt{n}$ is a unit singular pair for $\sigma_1(B) = c$, so $\|B - c \frac{\mathbf{1}\mathbf{1}^T}{n}\|_2 = \sigma_2(B) \le \lambda$, yielding $e_G(A, C) \ge \frac{c}{n}|A||C| - \lambda \frac{\sqrt{|A|(n-|A|)|C|(n-|C|)}}{n}$ and $\frac{c-\lambda}{n}k(n-k)$ for $|A|=k, |C|=n-k$.
- **Lemma 2 (Balanced Bipartite Cut-Product Bound, L76–109):**
  - Both edge cases ($S' = \emptyset$ or $U' = \emptyset$, i.e. $k_1 = 0$ or $k_2 = 0$) are properly covered in Case 1 ($m \ge n/8$), with $g(c)^0 = 1 = \mathrm{pm}(\emptyset)$.
  - Case 1 ($m \ge n/8$): $\mathrm{pm}(G_q[S'])\mathrm{pm}(G_q[U']) \le g(c)^{7n/8}$, dividing by $(c/e)^n$ gives exponent $\frac{7}{8}(0.0013) - \frac{1}{8}\ln(4094/e) < -0.87 < -1/150$.
  - Case 2 ($m < n/8$): $\frac{3}{8}n < k_1 \le \frac{n}{2} \implies k_1(n-k_1) \ge \frac{15}{64}n^2 \implies e_{G_q}(A, C) \ge \frac{59490}{64}n > 512n > \frac{c}{8}n$. Markov on $B = \{u \in A : d_{G_q[S']}(u) \le 3582\}$ gives $|B| > n/16$. Brégman + $g(r_1) < g(c)$, $g(c) \ge 1$, $k_1 + k_2 \le n$ gives $\mathrm{pm}(G_q[S'])\mathrm{pm}(G_q[U'])/\mathrm{pm}(G_q) < (g(r_1)/(c/e))^{n/16}(g(c)/(c/e))^{15n/16} < e^{-0.00703125 n} < e^{-n/150}$.
- **Section 4 (Main Theorem, Claims 1 & 2, L112–167):**
  - Nonnegativity $\pi \ge 0$, acyclicity of $N$, $k = 1$ ($s$–$t$ path polytope $Q$), and existence/monotonicity of $\epsilon^v$ with $\epsilon^s = \mathbf{0}$, $\epsilon^t = \mathbf{1}$, $\mathrm{supp}(\epsilon^{v_1}) \subseteq \mathrm{supp}(\epsilon^{v_2})$ along every arc $(v_1, v_2)$ (including parallel arcs) are airtight.
  - Every perfect matching $M$ yields an $s$–$t$ path $\sigma_M$ with $\pi(\chi^{\sigma_M}) = \chi^M$ hitting $\mathcal{V}^* \cup \mathcal{A}^*$.
  - **Claim 1 ($v \in \mathcal{V}^*$):** For any $e = \{x, y\}$ between $S = \mathrm{supp}(\epsilon^v)$ and $U = V(G_q) \setminus S$, $\epsilon^v_y = 0 \implies \pi_e(\chi^{\sigma_1}) = 0$ while $\epsilon^v_x > 0$ forces some $e' \in \delta(x) \setminus \{e\}$ into $M$, hence $e \notin M$. Thus $M = M_1 \sqcup M_2$ on fixed balanced $S, U$ ($|S| = |U| = n$), bounded by $e^{-n/150}\mathrm{pm}(G_q)$ via Lemma 2.
  - **Claim 2 ($a = (v_1, v_2) \in \mathcal{A}^*$):** Fixed $M_0 = \mathrm{supp}(\pi(\chi^{\{a\}})) \subseteq M$ covers $S_2 \setminus S$; disjoint fixed sets $S' = S \setminus V(M_0)$ and $U' = U \setminus V(M_0)$ satisfy $|S'|, |U'| < n$ and partition $V(G_q) \setminus V(M_0)$; the same argument on $\sigma_1$ rules out edges of $M \setminus M_0$ between $S'$ and $U'$, giving unique decomposition $M = M_0 \sqcup M_1 \sqcup M_2$ bounded by $e^{-n/150}\mathrm{pm}(G_q)$ via Lemma 2.
  - Summing over $\mathcal{V}^* \cup \mathcal{A}^*$ and using $\mathrm{pm}(G_q) > 0$ and $|A| \ge \frac{|V| + |A| - 1}{2}$ yields $|A| \ge \frac{1}{2}(e^{n/150} - 1) \ge \frac{1}{2}(e^{d_q / 615{,}000} - 1) = 2^{\Omega(d_q)}$.

No mathematical gaps, errors, or edge-case failures were found.

---

## 3. Independent Pure-Integer Computation & Verifier Check

An independent pure-integer / exact-`Fraction` script (zero floats, zero Stirling approximation, run before reading `verify.py` or `notes/check-check-1.md`) passed 100%:
- Verified $p = 4093$ prime, $4093 \equiv 1 \pmod 4$, exact count $|\mathcal{Q}_{4093}| = 4094$.
- Found smallest admissible prime $q = 4153 > 4093$ with $q \equiv 1 \pmod 4$ and $\left(\frac{4093}{4153}\right) = -1$; verified all `4,094` matrices in $\mathrm{PGL}_2(\mathbb{F}_{4153})$ are distinct, non-identity, symmetric, and have non-square determinant $p$.
- Verified **both** Lemma 2 inequalities directly from `math.factorial(4094)`, `math.factorial(3582)`, and exact rational Taylor enclosures for $\exp(9987/10000)$ and $\exp(1132/1000)$ (without Stirling!), plus $4094 > e^8$, Case 2 exact rational exponent $-9/1280 < -1/150$, and $4093 \cdot 150 = 613950 < 615000$.
- **Finder's `verify.py`:** `.venv/bin/python -B -W error -u targets/fiorini-1306.3119-flow-extension-lb/verify.py` exited `0` with `ALL CHECKS PASSED (zero-float exact arithmetic).`

### Non-blocking Editorial / Verifier-Metadata Notes (Not Mathematical Gaps)

1. **`PROOF.md` L118 (minimality phrasing):** Deleting an arc not on any $s$–$t$ path strictly reduces $|A|$, whereas deleting an isolated node $v \in V \setminus \{s, t\}$ preserves $Q$ and leaves $|A|$ unchanged; choosing $N$ to minimize $(|A|, |V|)$ lexicographically (or simply discarding nodes not on any $s$–$t$ path without increasing $|A|$) makes the parenthetical exact.
2. **`verify.py` docstring L19–24:** Lists `C_6` and `K_{4,4}` alongside `K_{3,3}` and `Q_3`, while `check_small_graph_mechanics()` tests `K_{3,3}` and `Q_3`. Does not affect the proof or any verified inequality.
