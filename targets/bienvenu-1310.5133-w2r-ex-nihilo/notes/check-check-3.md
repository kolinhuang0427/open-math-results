# Gate 1+2 Independent Check Report (`check-3`) — `targets/bienvenu-1310.5133-w2r-ex-nihilo/`

- **Target:** `targets/bienvenu-1310.5133-w2r-ex-nihilo/`
- **Primary Source:** Laurent Bienvenu, Rupert Hölzl, Christopher P. Porter, and Paul Shafer, *Randomness and Semi-measures*, `arXiv:1310.5133v2` (`tools/.arxiv_cache/eprint/1310.5133/SemiMeasures.tex`, §6.3 `Question \ref{q-ex-nihilo-w2r}` `L1203–1205`, definitions `L264–317`, `L372–391`, `L794–808`, `L849–930`, `L1213–1217`; VoR *NDJFL* **58**(3):301–328, 2017, `DOI:10.1215/00294527-3839446`).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness (`SemiMeasures.tex` vs `TARGET.md` & `COUNTEREXAMPLE.md`)

Checked verbatim against `tools/.arxiv_cache/eprint/1310.5133/SemiMeasures.tex`:
- **Question 6.19 (`\label{q-ex-nihilo-w2r}`, `L1203–1205`):** *"Let $\rho$ be a left-c.e. semi-measure. If $\Phi$ is a Turing functional that induces $\rho$ and $Y\in\wtwor_\rho$, is there some $X\in\wtwor$ such that $\Phi(X)=Y$?"* Matches `TARGET.md` (`L13–15`) and `COUNTEREXAMPLE.md` (`L3–5`) verbatim.
- **Almost-total contrast (`L1213–1217`):** `Theorem \ref{thm:ex-nihilo-w2r}` resolves the almost-total case ($\lambda(\dom(\Phi)) = 1$, computable measure); `q-ex-nihilo-w2r` quantifies over **arbitrary** Turing functionals $\Phi$ inducing left-c.e. semi-measures $\rho = \lambda_\Phi$.
- **Exact definitions (`L264–317, L372–391, L794–808, L849–930`):** C.e. Turing functional $\Phi$, $\Phi^X$, $\dom(\Phi)$, left-c.e. semi-measure $\rho = \lambda_\Phi$ (`\rho(\emptystr) = 1`), generalized $\lambda$-ML test / $\wtwor$ (`\Sigma^0_1` uniformly with `\lambda(\mathcal{U}_i) -> 0`), generalized $\rho$-ML test / $\wtwor_\rho$ (`U_i \subseteq 2^{<\omega}` uniformly c.e. with `\rho(U_i) -> 0`), derived Borel measure $\overline\rho(\sigma) = \lambda(\{X \in \dom(\Phi) : \Phi^X \succeq \sigma\})$ (`prop-rhobar-properties`, `L890–930`), and `thm-w2r-minimal-pair` (`L315–317`). Note `SemiMeasures.tex L797` prints $\cs$ as a typo for $2^{<\omega}$ (clear from `\llb U_i \rrb` at `L802` and `L420–422`), properly stated in `TARGET.md` `L22` and `COUNTEREXAMPLE.md` `L73`.

---

## 2. Adversarial Proof Audit (`COUNTEREXAMPLE.md` `L1–77`)

- **Section 1 ($Y_0 \in \wtwor \setminus \twomlr$, `L7–24`):**
  - `P_0 = (\hat{\mathcal{U}}_1)^c \subseteq \mlr` non-empty $\Pi^0_1$ (`\lambda(P_0) \ge 1/2`).
  - Even stage $s = 2k$: $T^{\mathrm{ext}}$ is $\Pi^0_1$ by compactness of $2^\omega$, hence $\emptyset'$-decidable, so leftmost path $L$ satisfies $L \le_T \emptyset' \implies L \in \bigcap_j \mathcal{V}_j \subseteq \mathcal{V}_k$, giving clopen $\llb \sigma \rrb \subseteq \mathcal{V}_k$ with $L \in \mathcal{P}_{2k} \cap \llb \sigma \rrb = \mathcal{P}_{2k+1}$.
  - Odd stage $s = 2m+1$: Case A handles witness divergence in `1 - A_m(n)`; Case B uses prefix-closed computable subtree $T'(n, b)$ (`\sigma \in T_m` not halting in `<= |\sigma|` steps with output `b`) + König's Lemma to contradict non-computability of $A_m$ if $\Phi_{e_m}^X$ were total equal to $A_m$ on $\mathcal{P}_{2m+1}$, forcing a $\Pi^0_1$ non-empty slice $\Phi_{e_m}^X(n_0)\uparrow$. By compactness, $Y_0 \in \bigcap_s \mathcal{P}_s$ lies in $\mlr$, computes no non-computable $\Delta^0_2$ set (`thm-w2r-minimal-pair` $\implies Y_0 \in \wtwor$), and lies in $\bigcap_k \mathcal{V}_k = (\twomlr)^c$.
- **Section 2 ($\Phi$ and $\mathcal{S}_{m, L}$, `L25–51`):**
  - Interleaving $(A, B) \mapsto A \oplus B$ is measure-preserving (`\lambda \times \lambda \leftrightarrow \lambda`).
  - For $m = \langle n, e, s, u, \sigma \rangle$ and $L$, `S_{m, L}` is non-decreasing in $L$ (trivial for `L < max(n+1, |\sigma|)`, and `(s, s+L]` grows upward once `L >= max(n+1, |\sigma|)`), computable uniformly in `(m, L, A\upharpoonright L, B\upharpoonright L)`, and `\bigcap_m \bigcup_L S_{m, L} = \mathcal{D} = (2^\omega \times 2^\omega) \setminus \bigcup_n (\llb 0^n 1 \rrb \times \mathcal{V}_{n+2})` (handling false $\emptyset'$-computations that flip on some `t > s` vs true `K_t\upharpoonright u = K\upharpoonright u` computations).
  - Pairs $(\alpha \oplus \beta, \beta \upharpoonright \ell) \in \Phi$ iff $\llb \alpha \rrb \times \llb \beta \rrb \subseteq \bigcap_{m < \ell} \mathcal{S}_{m, L}$ (`L >= \ell >= 1`) plus `(\emptystr, \emptystr)`: compatible on comparable inputs (because $\alpha \oplus \beta \preceq \alpha' \oplus \beta' \implies \beta \preceq \beta'$), `Phi^\emptystr >= \emptystr`, so $\rho := \lambda_\Phi$ is a left-c.e. semi-measure (`thm-MachinesInduceSemiMeasures`), $\dom(\Phi) = \{A \oplus B : (A, B) \in \mathcal{D}\}$, and $\Phi(A \oplus B) = B$ on $\dom(\Phi)$.
- **Section 3 (Preimage & $\wtwor_\rho$ verification, `L52–77`):**
  - Since $Y_0 \in \bigcap_n \mathcal{V}_{n+2}$, $(A, Y_0) \in \mathcal{D} \iff A = 0^\omega$. Thus $\Phi^{-1}(\{Y_0\}) = \{0^\omega \oplus Y_0\}$, which is captured by $T_k = \llb \{\sigma \in 2^{2k} : \forall j < k,\, \sigma(2j) = 0\} \rrb$ (`\lambda(T_k) = 2^{-k}`), so $\Phi^{-1}(\{Y_0\}) \cap \wtwor = \emptyset$.
  - For any Borel $\mathcal{N} \subseteq 2^\omega$, Tonelli disintegration on Borel ($\Pi^0_2$) $\mathcal{D}$ gives $\overline\rho(\mathcal{N}) = \int_{\mathcal{N}} \lambda(\mathcal{D}_B)\, d\lambda(B)$ with $\lambda(\mathcal{D}_B) = 1 - \sum_{n: B \in \mathcal{V}_{n+2}} 2^{-(n+1)} > 0$ for $\lambda$-a.e. $B$ (`\lambda(\bigcap_n \mathcal{V}_{n+2}) = 0`).
  - For any generalized $\rho$-ML test $(U_i)$, setting $\mathcal{G}_k := \bigcap_{i \le k} \llb U_i \rrb$ and $\mathcal{N} := \bigcap_k \mathcal{G}_k$ yields $\overline\rho(\mathcal{N}) \le \overline\rho(\llb U_k \rrb) \le \rho(U_k) \to 0 \implies \lambda(\mathcal{N}) = 0 \implies \lambda(\mathcal{G}_k) \to 0$ (continuity from above), so $(\mathcal{G}_k)$ is a generalized $\lambda$-ML test and $Y_0 \notin \bigcap_k \mathcal{G}_k = \bigcap_i \llb U_i \rrb$. Thus $Y_0 \in \wtwor_\rho$.

---

## 3. Executed Checks (Exact `Fraction` & Finite Combinatorial Verification)

1. Author's verifier:
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/bienvenu-1310.5133-w2r-ex-nihilo/verify.py`
   - Output: `ALL VERIFICATION SUITES PASS` (`Suites 0–3`), AST clean (`lines=315, floats=0, divs=0, random=0`), Exit `0`, `0.17s` real, max RSS `22,659,072` bytes (~21.6 MB).
2. Independent verifier (`notes/indep_check_check-3.py`, written from `SemiMeasures.tex` without reading `verify.py`):
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/bienvenu-1310.5133-w2r-ex-nihilo/notes/indep_check_check-3.py`
   - Output:
     - `[Suite 0] AST audit PASS (floats=[], divs=[], imports=['import ast', 'from fractions import Fraction', 'from pathlib import Path'])`
     - `[Suite 1] Phi compatibility, S_{m,L} monotonicity, Fraction semi-measure, & domain split PASS`
     - `[Suite 2] Exact Fraction Tonelli disintegration & 0^w(+)Y_0 ML-test measure PASS`
     - `[Suite 3] Stage 2k leftmost extendible tree & Stage 2m+1 Case B Konig cutoff PASS`
     - `ALL INDEP_CHECK_3 SUITES PASS`
   - Exit `0`, `3.79s` real, max RSS `22,691,840` bytes (~21.6 MB).
