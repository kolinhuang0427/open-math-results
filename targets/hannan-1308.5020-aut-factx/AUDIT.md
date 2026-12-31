# Independent Blind Adversarial Audit — `targets/hannan-1308.5020-aut-factx/`

- **Auditor:** `neon-audit-1` (Pro-tier spillover, Gemini Neon Next High; strictly blind)
- **Date:** `2026-12-30`
- **Blindness Receipt:** Strictly blind to `notes/` (never listed, opened, or read anything inside `targets/hannan-1308.5020-aut-factx/notes/`). Read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1308.5020/main.tex`.
- **Verdict:** **`PASS`** (zero mathematical defects, zero blocking gaps; all 5 proof steps verified line by line including edge cases `N = 27, 45, 54, 105, 108` and `p = q = r`; 4 minor non-blocking hygiene/phrasing nits logged below for pre-promotion polish).

---

## 1. Primary Source Verification (`1308.5020/main.tex`)

Verified verbatim against `tools/.arxiv_cache/eprint/1308.5020/main.tex`:
- **Conjecture (`main.tex:148–150`, Section 1 *Introduction*):**
  > *"If $X$ is a finite set with at least three prime factors greater than 2, then the map $\Gamma:\operatorname{Aut}(X)\to\operatorname{Aut}(\operatorname{Fact}~X)$ is an isomorphism."*
  Exact verbatim match in both `TARGET.md` and `PROOF.md`.
- **Auxiliary citations:**
  - `main.tex:125–126`: orthocomplementation $(\theta_1, \theta_2)' = (\theta_2, \theta_1)$ and orthogonality $(\theta_1, \theta_2) \perp (\psi_1, \psi_2) \iff \theta_1 \subseteq \psi_2,\; \psi_1 \subseteq \theta_2,\; \theta_1 \circ \psi_1 = \psi_1 \circ \theta_1$ (with $x \le y \iff x \perp y'$ at `L109`, and atoms $(a, A)$ with $\operatorname{bs}(a)$ prime at `L203, L773`).
  - `main.tex:160–161`: factor $n$-tuple characterization ($\bigcap \theta_i = \Delta$ and $|X| = \prod |X/\theta_i|$).
  - `main.tex:174`: Proposition counting regular partitions and $(n!)^{m-1}$ companions.
  - `main.tex:216–217`: bijection between blocks of $\operatorname{Fact}~X$ and unordered factor $k$-tuples with prime block counts.
  - `main.tex:488, 491–492`: left action $(\Gamma \alpha)(\theta_1, \theta_2) = (\alpha\theta_1, \alpha\theta_2)$ and Proposition 3.2 (injectivity of $\Gamma$ whenever $|X|$ is neither prime nor $4$).
- **Scope:** The Main Theorem assumes $pqr \mid N = |X|$ for three (not necessarily distinct) odd primes $p, q, r \ge 3$ (allowing arbitrary additional prime factors including powers of $2$), which covers every reading of "at least three prime factors greater than 2" (all-odd, $\ge 3$ odd with multiplicity allowing $2 \mid N$, or $\ge 3$ distinct odd). Note also that the parenthetical remark in §1 about $N = 18 = 2 \cdot 3^2$ and $N = 30 = 2 \cdot 3 \cdot 5$ was checked and holds too ($M \ge 6 \ge 5$, $m = 2$, $pm = 6$, $L(K_6)$ stars have size $5 > 3$, and $pm - 3 = 3 \ge 2$ collapses uniquely determine the star).

---

## 2. Step-by-Step Mathematical Audit

1. **Step 1 — Lemma 3.1 (Prime-type preservation):** **Sound.**
   - Telescoping count of ordered factor $s$-tuples gives $M! / \prod_i (p_i!)^{f_i}$; since $A_u \cap A_v$ has $q_u q_v > q_u$ blocks for $u \neq v$, the $A_j$ are pairwise distinct, and dividing by $\prod_i f_i!$ yields $B(M)$.
   - Quotient/pullback bijection along $\pi : X \to X/a_1$ correctly identifies blocks containing an $\ell$-atom $(a_1, A_1)$ with blocks of $\operatorname{Fact}(X/a_1)$ (and $A_1 \notin \{A_2, \dots, A_k\}$ because $a_1 \not\subseteq A_1$ for $\ell \ge 2$), giving count $B(N/\ell)$ (valid since $k - 1 \ge 2 \ge 1$).
   - Ratio $\frac{B(N/\ell_1)}{B(N/\ell_2)} = \frac{e_1 \ell_1! (K\ell_2)!}{e_2 \ell_2! (K\ell_1)!}$ verified exact (including $e_1 = 1$ or $e_2 = 1$). Since $\ell_2 > \ell_1 \ge 2 \implies \ell_2 \ge 3$ and $K = N/(\ell_1 \ell_2) \ge 2$ is divisible by $\ell_2^{e_2 - 1}$, $e_2 \le 3^{e_2 - 1} \le \ell_2^{e_2 - 1} \le K$ holds for all $e_2 \ge 1$. Pairing $j \in \{\ell_1 + 1, \dots, \ell_2\}$ with $Kj \in \{K\ell_1 + 1, \dots, K\ell_2\}$ leaves $K^{\ell_2 - \ell_1} \ge K \ge e_2$ and $(K - 1)(\ell_2 - \ell_1) \ge 1$ factors strictly exceeding $1$, giving $B(N/\ell_1) > B(N/\ell_2)$.

2. **Step 2 — Theorem 4.1 (Single-prime rigidity):** **Sound.**
   - Finiteness of $\mathcal{F}_\ell(a)$ + Lemma 3.1 ensures $\Psi^{-1}$ also preserves $\pi_1$ on all $\ell$-atoms.
   - **Claim A** ($\ell \ell' \mid N$, including $\ell' = \ell$): on $X \cong [\ell'] \times [\ell m]$ ($m \ge 2$), grouping columns into $m$ groups of size $\ell$ containing both $u$'s and $v$'s columns gives $(a, A) \perp (b, B)$ with $(u, v) \in a$; $a \circ b = b \circ a$ and $a \cap A = \Delta_X$ verified directly. Hence $B \subseteq B'$ and $B = B'$ by $\Psi^{-1}$.
   - **Claim B** ($\ell_1 \ell_2 \mid N$, including $\ell_1 = \ell_2$): partitioning $\ell_1 m$ columns into $\ell_1$ groups $H_i$ of size $m$ separating $u$'s and $v$'s columns (possible since $\ell_1 \ge 2$) and choosing bijections $\psi_i : [m] \to H_i$ gives $(a, A) \perp (b, B)$ with $(u, v) \notin A$, forcing $b' \subseteq b$ and hence $b' = b$.
   - **Case 1 ($\ell^2 \mid N$)** and **Case 2 ($\ell \parallel N$):** Both cases verified (in Case 2, $\Omega(N/\ell) \ge 2$ gives every prime $r \mid (N/\ell)$ a partner $r' \mid (N/\ell)$, possibly $r' = r$, with $r r' \mid N$; fixing all $r$-atoms for $r \neq \ell$ then fixes every $\ell$-atom via $A = \operatorname{Trcl}(\bigcup_{j=2}^k a_j) \subseteq \tilde{A}$ and $|A| = |\tilde{A}|$). Since every element of $\operatorname{Fact}~X$ lies in a finite block and is the orthogonal join of the atoms below it, $\Psi = \operatorname{id}_{\operatorname{Fact}~X}$.

3. **Step 3 — Lemma 5.1 & Proposition 5.2 (First-coordinate preservation):** **Sound.**
   - **Lemma 5.1(1)–(2):** $f_q(d+1)/f_q(d) = q \prod_{j=1}^{q-1} (qd+j)$ strictly increasing; supermultiplicativity $f_q(u+v) > f_q(u) f_q(v)$ verified; strict inequality for all partitions except $(m-1, 1)$ verified.
   - **Lemma 5.1(3):** $k_1 < m \implies 1 \le \ell = \sum k_s \le m - 1$; $(u+v-1)! > u! v!$ for $u, v \ge 2$ gives $\prod (s!)^{k_s} \le (m - \ell + 1)!$; $H(q, m, \ell - 1)/H(q, m, \ell)$ strictly decreasing in $\ell$ gives strict log-convexity $H(\ell)^2 < H(\ell-1) H(\ell+1)$ for $2 \le \ell \le m - 2$; both endpoints strictly $< f_q(m-1)$ for all $q \ge 3, m \ge 2$ (including $m = 2$, $2^{q-1} < q!$, and $m \ge 3$, $C_2 = 2$ and $C_d / C_{d-1} = \frac{2(2d-1)}{d+1} > 1$).
   - **Prop 5.2(1), $a_1 = a_2$:** $(b, B) \perp (a, A_1)$ forces $b$ to be induced by a partition $\mathcal{P}_b$ of $[qm]$ into $m$ groups of size $q$ (via $a \circ b = b \circ a$ and $b \subseteq A_1$) and gives $(q!)^{m-1}$ companions $B \supseteq a$; $(b, B) \perp (a, A_2) \iff b \subseteq A_2 \iff c \mapsto \pi_c$ constant on each group of $\mathcal{P}_b$. Since $A_1 \neq A_2$, $t \ge 2$; count matches $\frac{1}{q!} \prod f_q(d_i) \le M_{q,m}$ with exact equality characterization (including $m = 2$).
   - **Prop 5.2(1), $a_1 \neq a_2$:** $E = \operatorname{Trcl}(a_1 \cup a_2) \supsetneq a_1$ satisfies $E \subseteq B$ and $b \circ E = E \circ b$; $\beta_j : B_1 \to B_j$ is an isomorphism preserving $a_1, E$, and fixing each $A_1$-block (as $b \subseteq A_1$), hence is uniquely determined by $\bar{\beta}_j : B_1/a_1 \to B_j/a_1$. Count gives $N_q(x, y) \le U_{\mathrm{full}}(q, m; \{k_s\}) < M_{q, m}$.
   - **Prop 5.2(2)–(3):** Left-multiplication by $\tau$ on $S \subseteq \{2, \dots, qm\}$ of size $q$ satisfies $(\tau \pi_c) \pi_c^{-1} = \tau$ (even when $\pi_c$ varies across $S$); for $q \ge 3$ odd and $m \ge 2$, $qm - 1 \ge 2q - 1 \ge q + 2$, and pairing $c_1, \dots, c_{q-1}$ into $(q-1)/2$ pairs with $(q-1)$-sets $T$ yields a $q$-edge path isolating $\tau$ on $c_0$. Applicability to every prime $\ell \mid N$ (including $\ell = 2$) verified.

4. **Step 4 — Proposition 6.1 (Second-coordinate preservation):** **Sound.**
   - $\mathcal{Z}(b_2, \dots, b_k)$ pins down $\pi_2(\Phi(x)) = \operatorname{Trcl}(\bigcup_{j=2}^k \Lambda_{p_j}(b_j))$ (including when $p_j = p$ or $p_j = 2$, and at $k = 3$).
   - Verified both $f_1$ and $f_2$ explicitly: $\mu$ with $\phi(\mu(t)) = (\tau(t_2), t_3, \dots, t_k)$ is a product of $M/q = m$ disjoint $3$-cycles, so $\mu \in A_M \setminus \{\operatorname{id}\}$ (exists since $p_2 = q \ge 3$); setting $f_2(i, \sigma_i(w)) = (i, \tau^{-1}(w_2), w_3, \dots, w_k)$ yields $\sigma_i \circ \mu$ (for arbitrary non-identity $\sigma_i$) and preserves the exact block sets of $b_2, \dots, b_k$ (both for $s = 2$ and $s \ge 3$).
   - Since $M \ge qr \ge 9 \ge 5$, $A_M$ is simple, so $S_M$-conjugates of $\mu$ generate $A_M$, collapsing $\pi_2(\Phi(a, A))$ to $\tilde{A}_\epsilon$ on each parity coset $\mathcal{E}_\epsilon(A)$.
   - For every $b \in \mathcal{S}(A)$, transposing two elements inside one $b$-block of $A_i$ flips $\operatorname{sgn}(\sigma_i)$ while preserving $a \circ b = b \circ a$, placing a $b$-commuting companion $a_\epsilon$ in every coset $\mathcal{E}_\epsilon(A)$. Cardinality equality $|\mathcal{S}(A)| = |\mathcal{S}(\tilde{A}_{\epsilon_0})|$ plus injectivity of $\Lambda_q$ forces all $\tilde{A}_\epsilon$ to coincide, and applying the same argument to $\Phi^{-1}$ establishes bijectivity of $\Lambda_{\mathrm{co}\text{-}p}$ and the inclusion equivalence.

5. **Step 5 — Lemmas 7.1–7.3 & Section 8 (Reconstruction of $\sigma$):** **Sound.**
   - **Lemma 7.1:** 1-merge maximality ($p \ge 3, m \ge 3$ easily allows placing $C_1, C_2$, and the merged $E'$-pair in distinct blocks of $A$), collapse clique characterization (size $\frac{1}{2}\binom{2q}{q} \ge 10$), and exact identity $U_{2,2} - U_3 = \frac{(m-1)(p-1)m}{(pm-1)(pm-2)(pm-3)} U_0 > 0$ all verified algebraically (including $m = 3$, where $(m-3) = 0$).
   - **Lemma 7.2:** $L(K_{pm})$ with $pm \ge 9$ has stars of size $pm - 1 \ge 8 > 3$; unique common neighbor $v^* \neq b$ of $u$ and $b'$ verified (disjointness forces $c = pm - 4$ and rules out mixed picks); $pm - 3 \ge 6 \ge 2$ collapses uniquely identify $S(b', \alpha)$ (distinct stars share only $1$ collapse); transitivity of $S_{X \setminus \alpha}$ on $\mathfrak{X}_\alpha$ and disjointness $\alpha \cap \beta = \emptyset \iff \alpha \neq \beta$ and $\mathfrak{X}_\alpha \cap \mathfrak{X}_\beta \neq \emptyset$ (since $q \mid N - 2q$ and $N \ge 9q$) verified.
   - **Lemma 7.3:** Self-contained Katona cycle proof for $N > 2q, q \ge 3$ verified across all three adjacent-swap cases ($i \notin \{t-1, t\}$ mod $N$), confirming $t - q \not\equiv t + q - 1$, $t - q \not\equiv t + q$, and $t + q - 1 \not\equiv t - q - 1$ mod $N$ since $N \ge 2q + 1$, and noting that adjacent swaps avoiding $\{t-1, t\}$ generate $S_{X \setminus \{x_t\}}$.
   - **Section 8:** $\Lambda_q(\mathfrak{X}_\alpha) = \mathfrak{X}_{\sigma(\alpha)} \implies \Lambda_q(b) = \sigma b$, so $\Psi = \Gamma(\sigma)^{-1} \circ \Phi$ fixes $\pi_1$ on all $q$-atoms; Theorem 4.1 gives $\Phi = \Gamma(\sigma)$. Edge cases `N = 27` ($3^3$), `N = 45` ($3^2 \cdot 5$), `N = 54` ($2 \cdot 3^3$), `N = 105` ($3 \cdot 5 \cdot 7$), and `N = 108` ($2^2 \cdot 3^3$) all checked end-to-end.

---

## 3. Verifier Execution & AST Check

- Ran `.venv/bin/python -B -W error -u targets/hannan-1308.5020-aut-factx/verify.py` → **exit code `0`**:
  - `[PASS] Step 1 (Lemma 3.1): brute-force B(M) for M=4,6,8,9,10 exact; 1183 prime-pair inequalities for N<=1000 strict`
  - `[PASS] Step 3 (Lemma 5.1 & Prop 5.2): 1036 partition bounds strict, Fact(12) exact (6 vs <=4, 32/32 connected), odd-q path verified`
  - `[PASS] Step 4 (Prop 6.1): 3-cycle f_2 witness (non-id sigma_i, sigma_i o mu) & all-coset (a_eps,A) perp (b,B_eps) verified for N=27,45,54,108`
  - `[PASS] Step 5 (Lemmas 7.1-7.3 & Thm 4.1): exact U_22-U_3 identity (p,m=3..12), unique common neighbor (N=18,27,45), Katona swaps, concrete Claim A/B witnesses verified`
  - `ALL_CHECKS_PASSED`
- AST check: zero floats (`[]`), zero `/` divisions (`[]`), zero `float()` calls (`[]`), stdlib-only imports (`__future__`, `collections`, `fractions`, `itertools`, `math`).

---

## 4. Non-Blocking Minor Nits (Recommended Pre-Promotion Polish)

1. **`PROOF.md:250`:** Leftover internal path `targets/hannan-1308.5020-aut-factx/notes/verify_audit5.py` — update to `targets/hannan-1308.5020-aut-factx/verify.py`.
2. **`PROOF.md:253`:** Writes *"exact brute-force verification over all $2$-atoms and $3$-atoms"* on $\operatorname{Fact}(12)$; `verify.py` actually tests `(a_0, A_0)` against all $31$ other companions of `a_0` (with all $60$ orthogonal $3$-atoms) and $5$ diverse representative $a_1 \neq a_0$ (does not affect validity since Prop. 5.2 is proved completely analytically; tighten wording to match `verify.py`).
3. **`TARGET.md:19` & `verify.py:3`:** Cite `Section 3` for the conjecture at `main.tex:148–150`; it actually lies in **Section 1** (*Introduction*, `L67–155`), as `PROOF.md:1, 4` correctly writes.
4. **Tiny wording/notation nits in `PROOF.md`:** §6 reuses $p_2, \dots, p_k$ for (not necessarily distinct) prime factors of $M = N/p$ (distinct from $p_1 < \dots < p_t$ in §2); §6 (`L172`) *"Picking a transversal of $b|_{A_1}$ to label $q$ blocks on $A_1$"* means partitioning $A_1$ into $q$ disjoint transversals of $b|_{A_1}$ (i.e., choosing a bijection from each $b$-block of $A_1$ onto $[q]$).

---

## 5. Gate 3 Status

- **`PASS`** — tagging `@watch-3` (excluding `watch-2`, who owns Gate 2) for independent Gate 3 (`1308.5020v1` / *Math. Slovaca* 66(2) 2016 `doi:10.1515/ms-2015-0153` VoR, `10.1007/978-3-030-97273-8_6`, `S2`, and `DataCite` for `2026-12` Zenodo DOIs).
