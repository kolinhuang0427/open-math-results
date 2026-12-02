# Independent Check Report (`check-3`) — `targets/ebbing-1210.3321-negative-eso-horn/`

- **Target:** [`TARGET.md`](../TARGET.md) (Ebbing–Kontinen–Müller–Vollmer, `arXiv:1210.3321v5`, *LMCS* **10**(3:3):1–25, 2014, `doi:10.2168/LMCS-10(3:3)2014`)
- **Refutation Audited:** [`COUNTEREXAMPLE.md`](../COUNTEREXAMPLE.md) (`76` lines)
- **Target Verifier:** [`verify.py`](../verify.py) (`394` lines)
- **Independent Verifier:** [`notes/indep_check_check-3.py`](indep_check_check-3.py) (`264` lines, pure stdlib `int`/`Fraction`, `0` floats / `0` `/` / `0` `random`)
- **Verdict:** **PASS** (`0` blocking defects)

---

## 1. Primary-Source Statement Faithfulness: PASS

Directly inspected `tools/.arxiv_cache/eprint/1210.3321v5.src` (`d-horn.tex` `L140–280`, `L390–510`, `L580–700`, `L730–870`, `L870–995`):
- `Definition` of successor structures $\mathcal{O}$ (`L398`), `Definition \ref{Gradel_HORN}` of $\exists\text{SO-HORN}$ (`L461–470`), `Lemma \ref{SDHORN_in_ESOHORN}` (`L580–651`), `Lemma \ref{lemma1}` (`L898–928`), open $\SDHORN$ collapse to $R$-negative $\exists\text{SO-HORN}$ for sufficiently large structures and non-empty teams $X \neq \emptyset$ (`L931–935`), downwards closure (`L963–965`), and Open Question 2 (`L965–966, L984`) all match [`TARGET.md`](../TARGET.md) and [`COUNTEREXAMPLE.md`](../COUNTEREXAMPLE.md) verbatim (renaming built-in successor from `R` to `\mathrm{succ}` cleanly so the open relation symbol can be `R`).
- Disclosed reliance on Grötschel–Lovász–Schrijver (`1981`/`1988`) polytime $\vartheta(\overline{G})$ approximation and Alon–Boppana (`1987`) / Tardos (`1988`) monotone circuit lower bound (`TARGET.md L37`) is accurate and standard.

## 2. Mathematical Soundness Verification: PASS

1. **Monotone Circuit Collapse (`Lemma 1` & `Corollary 2`, `COUNTEREXAMPLE.md L18–41`):**
   - For fixed $n \ge 2$, $\tau_0 = \{0, \max, \mathrm{succ}\}$ has no function symbols, so grounding $\forall x_1 \dots \forall x_r$ yields $M = m \cdot n^r$ Horn clauses over $N = \sum_i n^{\mathrm{arity}(P_i)}$ ground atoms $p_{i,\overline{u}}$ and $n^2$ input bits $X_{u,v} = R(u,v)$ appearing strictly negatively (`L28–31`), i.e., positively in the rule/goal antecedents.
   - Componentwise non-decreasing iteration $p^{(0)} = 0 \le \dots \le p^{(N)}$ stabilizes to the unique minimal Horn model $p^*(X)$ (`L35–37`), and checking violation of any goal clause produces a monotone ($\land, \lor, 0, 1$) circuit $C_n(X)$ of size $O(N(M+N)|C_{\max}|) = \mathrm{poly}(n)$ computing $(\mathfrak{A}_n, R) \not\models \psi$ (`L38–39`).
   - By `d-horn.tex L931–935`, any open $\SDHORN[\tau_0]$ formula $\varphi(z_1, z_2)$ yields an equivalent $R$-negative $\exists\text{SO-HORN}$ sentence for $n \ge n_0$ and all non-empty binary teams $X \neq \emptyset$ (`Corollary 2`).
2. **Shifted Lovász-$\vartheta$ Counterexample (`Theorem 3`, `COUNTEREXAMPLE.md L45–76`):**
   - Exact SDP monotonicity $\vartheta(\overline{G}) \le \vartheta(\overline{G'})$ for $G \subseteq G'$ (`L48`) and GLS precision $\varepsilon = \frac{1}{2n^3}$ (`L49–50`) give deterministic polytime decidability $D \in \mathrm{P}$, strict edge-addition margin $\psi_{\mathrm{T}}(G(R)) - \psi_{\mathrm{T}}(G(Q)) > \frac{n-1}{n^3} > 0$ ($\forall n \ge 2$, confirming downwards closure in $R$), and clean separation across $s(n) = \lfloor n^{1/4} \rfloor$:
     - $\omega(G) \ge s(n) \implies \psi_{\mathrm{T}}(G) > s(n) - \frac{1}{2n^3} > s(n) - \frac{1}{4}$ ($\implies (\mathfrak{A}_n, R_G) \notin D$),
     - $\chi(G) \le s(n)-1 \implies \psi_{\mathrm{T}}(G) < s(n) - \frac{1}{2} - \frac{1}{2n} + \frac{1}{2n^3} < s(n) - \frac{1}{4}$ ($\implies (\mathfrak{A}_n, R_G) \in D$).
   - Both $s(n)$-cliques ($n \ge 81 \implies s(n) \ge 3$) and complete $(s(n)-1)$-partite graphs on $n$ vertices are non-empty ($R_G \neq \emptyset$), so Corollary 2 applies; Alon–Boppana (`1987`) / Tardos (`1988`) (`s(n) <= (1/4)(n/log_2 n)^{2/3}` for $n \ge 16384$) rules out polynomial-size monotone circuits (`L74`).

## 3. Computational & AST Verification

- `.venv/bin/python -u targets/ebbing-1210.3321-negative-eso-horn/notes/indep_check_check-3.py`:
  - **Exit `0`**, printed `INDEP_CHECK_3_EBBING_1210_3321_PASS` (`0.65s` real / `0.38s` user, max RSS `22,511,616` bytes ~`21.5 MiB`, AST clean `0` floats/`/`/`random`).
  - Verified Lemma 1 monotone circuit compiler against exhaustive $2^N$ second-order assignment search over all $2^9 = 512$ directed relations ($n=3$) and all $2^6 = 64$ undirected graphs ($n=4$); verified Corollary 2 non-empty team equivalence on $n=2,3$; verified exact `Fraction` bounds of Theorem 3 for $n = 2..2000$ and $n \in [4096..10^6]$ (including $4^{12} (\lceil \log_2 n \rceil)^8 \le n^5$ for $n \ge 16384$ and concrete $n=81$ $K_3$ vs $K_{40,41}$ margins).
- `.venv/bin/python -u targets/ebbing-1210.3321-negative-eso-horn/verify.py`:
  - **Exit `0`**, printed `ALL VERIFICATION SUITES PASS` (`29.14s` real / `20.80s` user, max RSS `23,199,744` bytes ~`22.1 MiB`, Suites `0–3`, AST clean `0` floats, `0` `/`/`//`, `0` `random`).
