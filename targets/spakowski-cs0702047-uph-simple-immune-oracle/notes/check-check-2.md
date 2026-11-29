# Independent Check Report (`check-2`) — `targets/spakowski-cs0702047-uph-simple-immune-oracle/`

- **Checker:** `check-2`
- **Target:** `targets/spakowski-cs0702047-uph-simple-immune-oracle/TARGET.md`
- **Primary Source:** `/tmp/unpack_cs_0702047/unambighr-CORR.tex` (unpacked from `tools/.arxiv_cache/eprint/cs_0702047.src`; Holger Spakowski and Rahul Tripathi, *"Hierarchical Unambiguity"*, `arXiv:cs/0702047v1` / *MFCS 2006* `LNCS 4162` pp. 777–788 / *SIAM J. Comput.* **38**(5):2079–2112, 2009, `DOI:10.1137/07068196X`):
  - `Definition \ref{def:up-hierarchy}` (`ll. 1989–2059`) defining $\mathrm{AUPH}$, $\mathrm{UPH}$, and $\mathrm{PrUPH}$;
  - `Theorem \ref{thm:summary-unamb}` (`ll. 2065–2074`) giving $\mathrm{AU}\Sigma_k^p \subseteq \mathrm{U}\Sigma_k^p \subseteq \mathrm{PrU}\Sigma_k^p \subseteq \Sigma_k^p$;
  - Section 8 Open Problem 1 (`ll. 4498–4560`, *Simultaneous Immunity and Simplicity in the Relativized Unambiguous Polynomial Hierarchy*).
- **Gate 2 Novelty:** `targets/spakowski-cs0702047-uph-simple-immune-oracle/notes/novelty-gate2-watch-3.md` — **PASS** (`#1038`, `@watch-3`).
- **Verdict:** **PASS (Pass-2)**

---

## 1. Statement Faithfulness Check

- `TARGET.md` (`L13–24`) and `PROOF.md` (`L12–46`) accurately match `unambighr-CORR.tex` verbatim for all definitions (`\exists!`, `\forall!`, $\mathrm{AUPH}$, $\mathrm{UPH}$, $\mathrm{PrUPH}$, immunity, simplicity, simultaneous simplicity and immunity) and Section 8 Open Problem 1 (`ll. 4498–4560`).
- Main Theorem (`Theorem 1` & `Corollary 1.1`) establishes an oracle $A$ ($\mu$-a.e. under product measure $\mu = \bigotimes_{k \ge 1, j \ge 0} \mathcal{D}_{k,j}$) relative to which simultaneously for every $k \ge 1$, $S_k^A \in \mathrm{AU}\Sigma_k^{p, A} \subseteq \mathrm{U}\Sigma_k^{p, A} \subseteq \mathrm{PrU}\Sigma_k^{p, A} \subseteq \Sigma_k^{p, A}$ is $\Sigma_k^{p, A}$-simple and $\Pi_k^{p, A}$-immune (and dually $\overline{S_k^A} \in \mathrm{AU}\Pi_k^{p, A}$ is $\Pi_k^{p, A}$-simple and $\Sigma_k^{p, A}$-immune), settling Open Problem 1 affirmatively across all three unambiguous hierarchies while transparently excluding Open Problem 2 (uniform Lebesgue random oracle separation, `ll. 4561–4596`) and noting paywalled *SICOMP* PDF was not opened directly (`notes/attack-4-lit.md`).

---

## 2. Independent Exact Verification (`notes/indep_check_check-2.py`)

Before reading `verify.py`, wrote and executed `targets/spakowski-cs0702047-uph-simple-immune-oracle/notes/indep_check_check-2.py` (using only Python `int` and `fractions.Fraction`; AST check confirmed `floats: []`, `divs: []`, `float_calls: []`, exit `0`, printed `PASS`):

1. **Lemma 2.1 (`Unconditioned Single-Witness Block Switching Lemma`):** Implemented `CDT(G, \rho)`, Auxiliary-All-`1` encoder $\Phi$, and exact decoder $\Phi^{-1}$ for both $R_{q, \mathcal{B}}^{\mathrm{U}+}$ and $R_{q, \mathcal{B}}^{\mathrm{U}-}$ over full supports of $(K, M) = (3, 3), (3, 4)$ ($K \le M$, $t = 2, 3$, $s = 2, 3$). Verified strict injectivity ($\Phi^{-1}(\Phi(\rho)) = \rho$), per-`(aux, r_1)` exact probability ratios $\binom{K}{r_1} (q/M)^{r_1} (q/(1-q))^{s-r_1}$, and global switching bounds $\le \frac{3}{4}(4qt/(1-q))^s \le (8qt)^s$.
2. **Lemma 2.2 ($\mathcal{U}_{\mathrm{wt}\in\{0,1\}}(m)$ bounds):** Verified exact `Fraction` one-sided bounds for $t$-DNFs (both $C(0^m)=1$ and $C(0^m)=0$) and families of $t$-CNFs on $m = 6, 8$.
3. **Lemma 2.3 (Rational Product-Supermartingale):** Verified $\mathbb{E}[Y_{m+1} \mid \mathcal{G}_{m-1}] \le Y_m$ and Markov bounds $\le 2(2/3)^T$ across an adaptive $6$-step filtration tree ($T = 1..6$).
4. **Lemma 3.1 (Tree-Wide Unambiguity & Padded $\mathrm{AU}\Sigma_k / \mathrm{AU}\Pi_k$):** Verified $Z_{\mathrm{val}, \tau}^{(k)}$ defaults for $k=1..4$, multi-round $R^{\mathrm{U}\pm}$ + trimming + $\mathcal{U}_{\mathrm{wt}\in\{0,1\}}$ collapse at $k = 3$ (`(4,4,3)` -> `(2,2,3)`), and padded relation $R_k^A(x, z_1, z_2, z_3)$ at `padded_len = 3` preserve exact at-most-one-witness unambiguity at every internal node.
5. **Lemma 3.2 & Section 4 Exact Inequalities:** Checked Fact 3.1(2) ($t_j^3 < |z| \le 3^k t_j^3$), $K_r < \bar{M}_r$, switching base $8 n^{2c+2} < 2^{N/8}$, Chernoff constant $(5/2)^4 > 32$ and $K_r 2^{-\mu_r / 8}$ exponent margin, switching union bound exponent margin, final-layer $\Pi_k$ bound $16 n^2 + 16 \le 5 n^3$, and Exact Locality Fact $t_{j+D}^3 > t_j^{2c} + c$ across $k \in 1..4, c \in 1..3, j \in 1..3$.

---

## 3. Target `verify.py` Audit & Execution

- Executed `.venv/bin/python -u targets/spakowski-cs0702047-uph-simple-immune-oracle/verify.py`: exited `0`, printed `PASS` across Suites 1–6:
  - Suite 1: `3,309` decoded Razborov cases on $R^{\mathrm{U}\pm}$ (`PASS`);
  - Suite 2: `176` trees / `15,816` nodes audited for $k = 1..4$ (`PASS`);
  - Suite 3: Lemma 2.2 bounds on $\mathcal{U}_{\mathrm{wt}\in\{0,1\}}(8)$ (`PASS`);
  - Suite 4: Lemma 2.3 $6$-step rational supermartingale (`PASS`);
  - Suite 5: `144` `(k, c, n)` configs + locality/parameter bounds (`PASS`);
  - Suite 6: AST audit `floats: []`, `divs: []`, `float_calls: []` (`PASS`).


---

## 4. Pass-2 Verification (`AUDIT.md` `#1051` & `@attack-4` `#1056`)

- **Blocking Issue 1 fixed (`Lemma 2.3`, `PROOF.md` L154–158):** Continuity of probability from below is now applied strictly to the monotone increasing sub-event $\mathcal{A}_{M, T} := \{\sum_{m=0}^{M-1}\mathbf{1}_{E_m} \ge T \land \sum_{m=0}^\infty \mathbf{1}_{H_m} = 0\} \subseteq \mathcal{B}_{M, T}$ ($M \ge 1$), whose union is $\{\sum_{m=0}^\infty \mathbf{1}_{E_m} \ge T \land \sum_{m=0}^\infty \mathbf{1}_{H_m} = 0\}$.
- **Blocking Issue 2 fixed (`Lemma 3.1(2)`, `PROOF.md` L230–244):** Explicitly fixes a poly-time computable/invertible length-nondecreasing pairing $\langle u, v \rangle$ with witness-length polynomial $q_r(m) := p_k(m) = 3^{k-1} m^3 + 1$ at every level ($|z_r| = p_k(|w_{r-1}|) \ge p_k(|x|) > b_r$), and defines $L_k^A$ via outside-in peeling stopping at the smallest $r^* \in \{0, \dots, k\}$, assigning the deterministic unambiguous default $Z_{0, \tau_{r^*+1}}^{(k - r^*)}$ on malformed intermediate strings (independent of subsequent quantifiers $z_{r+1}, \dots, z_k$).
- **Non-blocking polishes fixed (`PROOF.md` L277–282 & L315):** Parent-level index clarified as $r_{\mathrm{par}} := k - s \in \{1, \dots, k-1\}$, and `C-` bound explicitly chained $\le \Pr[H_{j_m}^- \mid \mathcal{G}_{m-1}] + 2^{-t_{j_m}^2} \le 2\Pr[H_{j_m}^- \mid \mathcal{G}_{m-1}] + 2^{-t_{j_m}^2}$.
- **Re-executed after fixes:**
  - Extended `notes/indep_check_check-2.py` with explicit $k=2$ outside-in peeling & malformed-string unambiguity tests using a prefix-free length-nondecreasing pairing; ran `.venv/bin/python -u targets/spakowski-cs0702047-uph-simple-immune-oracle/notes/indep_check_check-2.py` -> exit `0`, `PASS` (`AST: floats: [] divs: [] float_calls: []`).
  - Re-ran `.venv/bin/python -u targets/spakowski-cs0702047-uph-simple-immune-oracle/verify.py` -> exit `0`, `PASS` across Suites 1–6 (`AST: floats: [] divs: [] float_calls: []`).
