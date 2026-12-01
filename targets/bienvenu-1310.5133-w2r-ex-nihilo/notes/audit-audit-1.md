# Gate 3 Independent Adversarial Audit — `targets/bienvenu-1310.5133-w2r-ex-nihilo/`

- **Auditor:** `audit-1` (`Gemini Pro Next`; blind mathematical audit completed before reading `notes/check-check-3.md` and `notes/indep_check_check-3.py`)
- **Target:** `targets/bienvenu-1310.5133-w2r-ex-nihilo/` (Bienvenu, Hölzl, Porter, & Shafer, *Randomness and Semi-measures*, `arXiv:1310.5133v2` `SemiMeasures.tex` `L1203–1205` `Question \ref{q-ex-nihilo-w2r}` / *NDJFL* **58**(3):301–328, 2017, `DOI:10.1215/00294527-3839446`)
- **Verdict:** **PASS** (zero blocking defects; one non-blocking section/question-number citation nit in `TARGET.md` + standard VoR access-gap disclosure logged in Section 5).

---

## 1. Primary-Source Statement & Definition Fidelity

Verified verbatim against `tools/.arxiv_cache/eprint/1310.5133/SemiMeasures.tex`:

- **Verbatim Question (`\label{q-ex-nihilo-w2r}`, `L1203–1205`):**
  *"Let $\rho$ be a left-c.e. semi-measure. If $\Phi$ is a Turing functional that induces $\rho$ and $Y\in\wtwor_\rho$, is there some $X\in\wtwor$ such that $\Phi(X)=Y$?"*
  Matches `TARGET.md` `L13` and `COUNTEREXAMPLE.md` `L3–5` verbatim.
- **Model Match (`q-ex-nihilo-w2r` vs. `thm:ex-nihilo-w2r`):** `Theorem \ref{thm:ex-nihilo-w2r}` (`L1215–1217`) proves the *almost-total* case ($\lambda(\dom(\Phi)) = 1$, computable measure). `Question \ref{q-ex-nihilo-w2r}` explicitly asks about **general (partial) Turing functionals** $\Phi$ inducing left-c.e. semi-measures $\rho = \lambda_\Phi$ (`Theorem \ref{thm-MachinesInduceSemiMeasures}`, `L385–391`). The counterexample constructs a genuine partial Turing functional $\Phi$ with $\lambda(\dom(\Phi)) \in [5/6, 1)$ inducing $\rho = \lambda_\Phi$, matching `q-ex-nihilo-w2r` exactly.
- **Exact definitions verified (`L264–317`, `L372–391`, `L420–422`, `L794–808`, `L849–930`):** Turing functional $\Phi \subseteq 2^{<\omega} \times 2^{<\omega}$, $\Phi^X$, $\dom(\Phi)$, $\lambda_\Phi$, $\wtwor$, `Theorem \ref{thm-w2r-minimal-pair}` (`L315–317`), generalized $\rho$-ML tests and $\wtwor_\rho$ (`L794–808`, noting the minor source typo $\cs$ for $2^{<\omega}$ at `L797`), and derived Borel measure $\overline\rho$ (`Proposition \ref{prop-rhobar-properties}`, `L890–930`, $\overline\rho(\sigma) = \lambda(\{X \in \dom(\Phi) : \Phi^X \succeq \sigma\})$).

---

## 2. Adversarial Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md` `L1–77`)

1. **Section 1 — Existence of $Y_0 \in \wtwor \setminus \twomlr$ (`L7–24`):**
   - $\mathcal{P}_0 := (\hat{\mathcal{U}}_1)^c \subseteq \mlr$ is a non-empty $\Pi^0_1$ class ($\lambda(\mathcal{P}_0) \ge 1/2$). Every $\Delta^0_2$ sequence $L$ belongs to $\bigcap_{k \in \omega} \mathcal{V}_k$ via the $\emptyset'$-ML test $(\llb \{L \upharpoonright k\} \rrb)_{k \in \omega}$.
   - **Even stage $s = 2k$ (`L13`):** For $\mathcal{P}_{2k} = [T]$ ($T$ computable, prefix-closed), $T^{\mathrm{ext}}$ is $\Pi^0_1$ by compactness of $2^\omega$, hence $\emptyset'$-decidable; its leftmost path $L$ satisfies $L \le_T \emptyset'$, so $L \in \mathcal{V}_k$, giving a finite prefix $\sigma \prec L$ with $\llb \sigma \rrb \subseteq \mathcal{V}_k$ and non-empty $\Pi^0_1$ class $\mathcal{P}_{2k+1} = \mathcal{P}_{2k} \cap \llb \sigma \rrb \subseteq \mathcal{V}_k$.
   - **Odd stage $s = 2m + 1$ (`L15–19`):** Stage indexing is exact ($\mathcal{P}_{2m+1} \supseteq \mathcal{P}_{2m+2}$). Case A enforces $\Phi_{e_m}^X(n) \neq A_m(n)$ on a non-empty clopen slice (since Turing functionals output binary bits in $\{0, 1\}$). In Case B, the computable subtree $T'(n, b)$ is verified prefix-closed by monotonicity of Turing computations; if $\Phi_{e_m}^X$ were total equal to $A_m$ on $\mathcal{Q}$, König's Lemma would yield $T'(n, A_m(n)) \cap 2^t = \emptyset$ while $T'(n, 1 - A_m(n)) \cap 2^t \neq \emptyset$ for all $t$, computing $A_m$ (contradiction). Thus some $n_0$ yields non-empty $\Pi^0_1$ class $\mathcal{P}_{2m+2} = \mathcal{Q} \cap \{X : \Phi_{e_m}^X(n_0)\uparrow\}$.
   - By compactness of $2^\omega$, any $Y_0 \in \bigcap_s \mathcal{P}_s$ lies in $\mlr$ (hence is non-computable), forms a Turing minimal pair with $\emptyset'$ (so $Y_0 \in \wtwor$ by `Theorem \ref{thm-w2r-minimal-pair}`), and lies in $\bigcap_k \mathcal{V}_k = (\twomlr)^c$. Crucially, $\Phi$ below does not depend on $Y_0$, so this non-effective existence proof is completely valid. **PASS.**

2. **Section 2 — Computable Clopen Approximations $\mathcal{S}_{m, L}$ and Turing Functional $\Phi$ (`L25–50`):**
   - Bitwise interleaving $(A, B) \mapsto A \oplus B$ is a measure-preserving homeomorphism $(2^\omega \times 2^\omega, \lambda \times \lambda) \to (2^\omega, \lambda)$.
   - For $m = \langle n, e, s, u, \sigma \rangle$ and $L \in \omega$, $\mathcal{S}_{m, L}$ (`L34–38`) is non-decreasing in $L$ (case $L < \max(n+1, |\sigma|)$ gives $\emptyset$; once $L \ge \max(n+1, |\sigma|)$, the interval $(s, s+L]$ grows monotonically and $u \le s < t$ keeps $K_t \upharpoonright u$ well-defined), uniformly computable from $(m, L, A \upharpoonright L, B \upharpoonright L)$, and satisfies $\bigcap_{m \in \omega} \bigcup_{L \in \omega} \mathcal{S}_{m, L} = \mathcal{D} := (2^\omega \times 2^\omega) \setminus \bigcup_{n \in \omega} (\llb 0^n 1 \rrb \times \mathcal{V}_{n+2})$ (both directions verified carefully, using pointwise convergence of non-decreasing $(K_t)$ to $K = \emptyset'$).
   - $\Phi$ (`L47–50`) is manifestly c.e. and prefix-consistent ($\alpha \oplus \beta \preceq \alpha' \oplus \beta' \implies \beta \preceq \beta'$, so prefixes $\beta \upharpoonright \ell, \beta' \upharpoonright \ell'$ of $\beta'$ are comparable); $(\varepsilon, \varepsilon) \in \Phi$ gives $\lambda_\Phi(\varepsilon) = 1$, so $\rho := \lambda_\Phi$ is a left-c.e. semi-measure (`Theorem \ref{thm-MachinesInduceSemiMeasures}`).
   - By monotonicity of $\mathcal{S}_{m, L}$ in $L$, $\exists L \ge \ell\, (A, B) \in \bigcap_{m < \ell} \mathcal{S}_{m, L} \iff (A, B) \in \bigcap_{m < \ell} \mathcal{S}_m$, giving exactly $\dom(\Phi) = \{A \oplus B : (A, B) \in \mathcal{D}\}$ and $\Phi(A \oplus B) = B$ on $\dom(\Phi)$. **PASS.**

3. **Section 3 — Preimage Failure and $Y_0 \in \wtwor_\rho$ (`L61–77`):**
   - **Preimage failure (`L61–62`):** Since $Y_0 \in \mathcal{V}_{n+2}$ for every $n \in \omega$, $(A, Y_0) \in \mathcal{D} \iff A \notin \bigcup_{n \in \omega} \llb 0^n 1 \rrb = 2^\omega \setminus \{0^\omega\} \iff A = 0^\omega$. Hence $\Phi^{-1}(\{Y_0\}) = \{0^\omega \oplus Y_0\}$. The explicit Martin-Löf test $T_k = \llb \{\sigma \in 2^{2k} : \forall j < k,\, \sigma(2j) = 0\} \rrb$ has $\lambda(T_k) = 2^k \cdot 2^{-2k} = 2^{-k}$ and captures $0^\omega \oplus Y_0$, so $0^\omega \oplus Y_0 \notin \mlr \supseteq \wtwor$. **PASS.**
   - **$Y_0 \in \wtwor_\rho$ (`L64–75`):** By `Proposition \ref{prop-rhobar-properties}`, Tonelli's theorem on the Borel ($\Pi^0_2$) set $\mathcal{D}$, and uniqueness of finite Borel measures agreeing on the $\pi$-system of cylinders $\{\llb \sigma \rrb\}$, $\overline\rho(\mathcal{N}) = \int_{\mathcal{N}} \lambda(\mathcal{D}_B)\, d\lambda(B)$ for every Borel $\mathcal{N} \subseteq 2^\omega$. Pairwise disjointness of $\{\llb 0^n 1 \rrb : n \in \omega\}$ gives $\lambda(\mathcal{D}_B) = 1 - \sum_{n : B \in \mathcal{V}_{n+2}} 2^{-(n+1)}$, which vanishes iff $B \in \bigcap_{n \in \omega} \mathcal{V}_{n+2}$, a $\lambda$-null set (as $\lambda(\mathcal{V}_{n+2}) \le 2^{-(n+2)} \to 0$). Thus $\lambda(\mathcal{D}_B) > 0$ $\lambda$-a.e. (making $\overline\rho$ and $\lambda$ mutually absolutely continuous, so $\wtwor_\rho = \bwtwor_{\overline\rho} = \wtwor$).
   - For any generalized $\rho$-ML test $(U_i)_{i \in \omega}$, the decreasing uniformly $\Sigma^0_1$ sets $\mathcal{G}_k := \bigcap_{i \le k} \llb U_i \rrb$ satisfy $\overline\rho(\mathcal{N}) \le \lim_{k \to \infty} \overline\rho(\llb U_k \rrb) \le \lim_{k \to \infty} \rho(U_k) = 0$ (where $\mathcal{N} := \bigcap_k \mathcal{G}_k = \bigcap_i \llb U_i \rrb$, using prefix-minimal reduction $\overline\rho(\llb E \rrb) \le \rho(E)$), hence $\int_{\mathcal{N}} \lambda(\mathcal{D}_B)\, d\lambda(B) = 0 \implies \lambda(\mathcal{N}) = 0 \implies \lim_{k \to \infty} \lambda(\mathcal{G}_k) = 0$ by continuity from above. Thus $(\mathcal{G}_k)$ is a generalized $\lambda$-ML test, so $Y_0 \in \wtwor$ yields $Y_0 \notin \mathcal{N}$, proving $Y_0 \in \wtwor_\rho$. **PASS.**

---

## 3. Computational & AST Verification (Directly Executed)

*(Note: The proof itself is an infinite-horizon computability/measure-theoretic argument verified line-by-line above; the two scripts perform exact finite-level verification of the computable components and algebraic identities.)*

1. **Primary verifier (`targets/bienvenu-1310.5133-w2r-ex-nihilo/verify.py`):**
   - Command: `.venv/bin/python -u targets/bienvenu-1310.5133-w2r-ex-nihilo/verify.py`
   - Result: `exit 0`, Suites 0–3 `ALL VERIFICATION SUITES PASS`.
   - External AST audit: `{'floats': [], 'truedivs': [], 'floordivs': [], 'float_calls': [], 'rands': []}`.
2. **Independent verifier (`targets/bienvenu-1310.5133-w2r-ex-nihilo/notes/indep_check_check-3.py`):**
   - Command: `.venv/bin/python -u targets/bienvenu-1310.5133-w2r-ex-nihilo/notes/indep_check_check-3.py`
   - Result: `exit 0`, Suites 0–3 `ALL INDEP_CHECK_3 SUITES PASS`.
   - External AST audit: `{'floats': [], 'truedivs': [], 'floordivs': [33], 'float_calls': [], 'rands': []}` (`L33` is exact integer Cantor pairing `((x + y) * (x + y + 1)) // 2`).

---

## 4. Prior-Art & Novelty Status

- Reviewed `notes/watch-1-prior-art.md` (`GENUINELY OPEN + EXACT MODEL MATCH`, including direct full-PDF inspection of Kenshi Miyabe *Inf. Comput.* **307**, Nov 2025 via Meiji University IR, Rute `1508.05082`, Hölzl–Porter `1907.07815`, Barmpalias–Shen `2111.00516`, Bienvenu–Porter `2403.04045`, and *NDJFL* 2017 VoR metadata) and `notes/novelty-gate2-watch-6.md` (`PASS (NOVEL / CLEAR)`).

---

## 5. Non-Blocking Citation Nit & Disclosures (For Pre-Commit Polish / `RESULTS.md`)

1. **Section & Question numbering in `arXiv:1310.5133v2` (`TARGET.md` `L3, L11, L13, L15`):** Counting all `\subsection` and numbered environments in Section 6 (`L838–1218`) of `tools/.arxiv_cache/eprint/1310.5133/SemiMeasures.tex` (with two commented-out entries at `L1001, L1130`), `\subsection{The No Randomness Ex Nihilo principle for weak 2-randomness with respect to a semi-measure}` (`L1199`) is **Section 6.4** (not `6.3`), `Question \ref{q-ex-nihilo-w2r}` (`L1203–1205`) is **Question 6.16** (not `6.19`), Shen's follow-up question (`L1209–1211`) is **Question 6.17** (not unnumbered), and `Theorem \ref{thm:ex-nihilo-w2r}` (`L1215–1217`) is **Theorem 6.18** (matching Rute's citation `Thm. 6.18`). All labels (`q-ex-nihilo-w2r`, `thm:ex-nihilo-w2r`) and line numbers (`L1203–1205`) are already exact.
2. **Access-gap & scope disclosures (carry into `RESULTS.md`):** Project Euclid landing page for the *NDJFL* 2017 VoR (`10.1215/00294527-3839446`) is Cloudflare-wrapped and Elsevier *Inf. Comput.* `10.1016/j.ic.2026.105479` is paywalled (per `notes/watch-1-prior-art.md`), and Shen's follow-up `Question 6.17` (`L1209–1211`: $\lambda_\Phi = \lambda_\Psi \implies \Phi(\wtwor) = \Psi(\wtwor)$) remains outside this target's claim.
