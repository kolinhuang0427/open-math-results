# Independent Checker Report — `jukna-1502.01865-schnorr-counting` (`check-2`)

- **Target:** [`TARGET.md`](../TARGET.md), [`PROOF.md`](../PROOF.md), [`verify.py`](../verify.py)
- **Independent Verifier:** [`notes/indep_check_check-2.py`](indep_check_check-2.py) (zero-float `int`/`set` only)
- **Verdict:** **PASS**

---

## 1. Primary-Source Statement Faithfulness

Checked directly against cached arXiv source `tools/.arxiv_cache/eprint/1502.01865.src` (`countcirc-arch.tex`):
- **Problem 3 (`countcirc-arch.tex` Section 10, `L1299–1308`):** Quotes Schnorr's theorem ($\mathrm{C}(f) \ge |\mathrm{mon}(f)| - 1$ for *separated* polynomials: for any $p \neq q$ in $\mathrm{mon}(f)$, $pq$ contains no third $r \in \mathrm{mon}(f) \setminus \{p, q\}$ as a factor, e.g., $\mathrm{Clique}_{n,r}$) and asks verbatim: *"Can Schnorr's argument for $\mathrm{C}(f)$ be extended to $\mathrm{C}_{0/1}(f)$?"*
- **Primary Definitions (`L103–145`, `L205–218`, `L500–513`, `L1209–1220`):** Polynomial coefficients $c_e \in \mathbb{N}$ (`L106–108`), multilinear vs homogeneous (`L109–111`), monotone $\{+, \times\}$-circuits (`L113–135`), $\mathrm{sup}(F) = \mathrm{sup}(f)$ via `lem:monic` (`L207–211`, `L509–511`), Remark 3 non-monotonicity obstruction (`L500–506`), and $\{\cup, *\}$-approximating circuits (`L1212–1220`) all match `TARGET.md` and `PROOF.md` verbatim.

---

## 2. Proof Audit Summary

- **Theorem A (`PROOF.md` §2, `L29–101`):**
  - *Reduction:* Replacing $x_i \mapsto \{i\}$, $0 \mapsto \emptyset$, constants $c \ge 1 \mapsto \{\emptyset\}$, $+\mapsto \cup$, $\times \mapsto *$ yields a $\{\cup, *\}$-circuit $\Psi$ computing $\mathrm{sup}(F) = \mathrm{sup}(f)$ (by Jukna `lem:monic`) with the exact same number of $\cup$-gates as $+$-gates; propagating $\emptyset$-valued gates via $\emptyset \cup \mathcal{B} = \mathcal{B}$ and $\emptyset * \mathcal{B} = \emptyset$ eliminates all $\emptyset$-gates without increasing $\cup$-gates.
  - *Lemma A (Induction on $a$ union gates):* For $a = 0$, every gate computes a singleton, so $\mathrm{sep}(\mathcal{F}) = 0 = a$. For $a \ge 1$, taking a topologically minimal union gate $u_0 = v_0 \cup w_0$ gives $S_{v_0} = \{A_1\}$, $S_{w_0} = \{A_2\}$, and $S_{u_0} = \{A_1, A_2\}$. Evaluating the circuit above $u_0$ in the commutative semiring polynomial ring $\mathcal{S}[y]$ gives $F(y) = R \cup \bigcup_{k=1}^d (y^k * H_k)$. Because $\mathcal{Y} = \{A_1, A_2\}$ satisfies $\mathcal{Y}^k = \{A_1, A_2, A_1 \cup A_2\}$ for all $k \ge 2$ (using idempotence $A_i \cup A_i = A_i$) and $\{A_i\}^k = \{A_i\}$, bypassing $u_0 \to v_0$ or $u_0 \to w_0$ produces $\mathcal{F}_i = R \cup (\{A_i\} * H) \subseteq \mathcal{F}$ and $\mathcal{F} = \mathcal{F}_1 \cup \mathcal{F}_2 \cup (\{A_1 \cup A_2\} * H_{\ge 2})$. All three cases for $|P \cap L_{\mathrm{cross}}| \ge 2, = 1, = 0$ cleanly derive contradictions from separatedness of $P$ inside $\mathcal{F}$, yielding $\min(|P \cap L_1|, |P \cap L_2|) \le 1$, hence $a - 1 \ge \mathrm{sep}(\mathcal{F}_i) \ge \mathrm{sep}(\mathcal{F}) - 1$. Completely rigorous, holding even with constant inputs $\mathbb{N}$ (and thus in particular for Jukna's constant-free model).
- **Theorem B (`PROOF.md` §3, `L105–142`):**
  - *Proposition 1:* Lifting any $2$-cover-free family $\mathcal{A} \subseteq 2^{[n]}$ to $f_{\mathcal{A}}(x) = \sum_{S \in \mathcal{A}} (\prod_{i \in S} x_i^3)(\prod_{j \notin S} x_j)$ injects $S \mapsto m_S$; any $k \in S_3 \setminus (S_1 \cup S_2)$ gives exponent $3 > 1 + 1 = 2$ in $m_{S_1} m_{S_2}$, so $f_{\mathcal{A}}$ is separated ($\mathrm{C}(f_{\mathcal{A}}) \ge |\mathcal{A}| - 1$), homogeneous of degree $n + 2k$ when $\mathcal{A}$ is $k$-uniform, and on $\{0,1\}^n$ equals $|\mathcal{A}|\prod_{i=1}^n x_i$, computable by a constant-free $\{+, \times\}$-circuit of size $(n-1) + \lfloor \log_2 |\mathcal{A}|\rfloor + \mathrm{wt}(|\mathcal{A}|) - 1 \le n - 1 + 2\lfloor \log_2 |\mathcal{A}|\rfloor$.
  - *Corollary B1:* Cyclic $S(2,3,13)$ from $\{0,1,4\}$ and $\{0,2,7\} \bmod 13$ has $26$ triples covering every pair uniquely, hence is $2$-cover-free; $f_{\mathcal{A}}$ is homogeneous degree $19$ separated with $|\mathrm{mon}(f_{\mathcal{A}})| = 26$, while the explicit $12$-product + $6$-addition constant-free chain computes $26 \prod_{i=0}^{12} x_i$ in $18 < 25$ gates.
  - *Corollary B2:* $\mathrm{Clique}_{2m, m}$ gives homogeneous $2^{\Omega(\sqrt{n})}$ vs $O(n)$, and random deletion at $p = 1/3$ gives $\Pr[S_c \subseteq S_a \cup S_b] = (23/27)^n$, leaving $\lceil N/2 \rceil = 2^{\Omega(n)}$ distinct sets for $n \ge 25$ ($\lceil N/2 \rceil \ge 4$ kills duplicates as bad triples) vs $\mathrm{C}_{0/1}(f_{\mathcal{A}}) = O(n)$.

---

## 3. Exact Arithmetic Verification

1. **Independent verifier ([`notes/indep_check_check-2.py`](indep_check_check-2.py)):** Written from `countcirc-arch.tex` and `PROOF.md` prior to inspecting `verify.py`; AST scan confirms `0` float literals, `0` `/` division ops, and `0` `float`/`numpy`/`scipy`/`math` imports (`int` and `frozenset` only). Executed via `.venv/bin/python -u targets/jukna-1502.01865-schnorr-counting/notes/indep_check_check-2.py`: exits `0`, prints `PASS`:
   - `test_theorem_a_lemma_a_circuits`: verified $\mathcal{S}[y]$ decomposition, $\mathcal{Y}^k$ stabilization ($k=2..7$), bypass circuits $\Psi_1, \Psi_2$, loss-set inequality $\min(|P \cap L_1|, |P \cap L_2|) \le 1$, and $a \ge \mathrm{sep}(\mathcal{F})$ across `103` non-trivial $\{\cup, *\}$-circuits with shared fanout and constants $\emptyset, \{\emptyset\}$.
   - `test_counting_reduction_example`: verified Jukna Fig. 1 counting-to-$\{\cup, *\}$ support reduction.
   - `test_theorem_b_sts13_and_prop1`: verified $S(2,3,13)$ Steiner uniqueness ($78/78$ pairs), $2$-cover-free and monomial-level separatedness across all $26 \times 25 \times 24$ triples, degree-$19$ homogeneity, and exact $18$-gate circuit equality across all $2^{13} = 8{,}192$ inputs.
   - `test_corollary_b2_exact_prob_bound`: verified exact integer threshold $N^2 \cdot 23^n \le 27^n$ and $\lceil N/2 \rceil \ge 4$ for $n = 25..40$.
2. **Author verifier ([`verify.py`](../verify.py)):** AST scan shows only `import math` (on `L578`, used exclusively for integer `math.isqrt(num // den)`), `0` float literals, and `0` `/` divisions. Executed via `.venv/bin/python -u targets/jukna-1502.01865-schnorr-counting/verify.py`: exits `0`, prints `PASS` (Suites 1–3, including PySAT exact UNSAT synthesis checks for $n=4, 5$).
