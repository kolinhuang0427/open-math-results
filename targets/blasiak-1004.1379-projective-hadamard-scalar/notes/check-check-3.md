# Independent Gate 1+2 Check (`check-3`): `targets/blasiak-1004.1379-projective-hadamard-scalar/`

## Verdict: **PASS** (`0` blockers, `2` minor non-blocking expositional nits `N1–N2`)

## 1. Statement & Proof Fidelity (`TARGET.md`, `PROOF.md`, Primary `tools/.arxiv_cache/eprint/1004.1379/bkl-beta.tex`)
- Checked verbatim against Anna Blasiak, Robert Kleinberg, and Eyal Lubetzky, *"Index coding via linear programming"* (`arXiv:1004.1379v2`, `bkl-beta.tex`):
  - **Model & definitions:** `L178–204` (`t=1`, $|\Sigma|=2^1=2$, scalar capacity $\beta_1(G) = \min \lceil \log_2 |\Sigma_P| \rceil$), `L220–224` ($\alpha(G) \le \beta(G) \le \beta_1(G) \le \overline{\chi}(G)$), `L246–248` + `L1088–1096` ($\beta \le \beta^* \le \beta_1$, $\beta^*(G) = \log_2 \chi_f(\Gamma_1(G))$), `L1815–1853` (`H(\mathbb{F}_q)` on non-self-orthogonal points of $\mathbb{P}^2(\mathbb{F}_q)$, $\beta = 3$, $\overline{\chi}_f = \Theta(n^{1/4})$, including the sign slip at `L1849` $(q+1)-\lambda_N$ written as $q-\sqrt{q}+1$ instead of $q+\sqrt{q}+1$), and **Section 6 Open Problem 4 (`L2285`)**: *"Is the scalar capacity $\beta_1$ of these graphs unbounded as the field characteristic $q$ tends to $\infty$?"* (proved in `PROOF.md` for all prime powers $q \ge 2$, which in particular holds as prime $q = p \to \infty$). *(Disclosed gap: paywalled IEEE Trans. Inform. Theory **59**(9):5834–5847, 2013 PDF not downloaded; `notes/novelty-gate2-watch-6.md` covers citation/literature checks across `113`+`97` S2 citers, `89` Crossref, `0` prior settlements.)*
- Checked `PROOF.md` (`L1–96`) end-to-end:
  - **Lemma 1 & Corollary 2:** $u \mapsto e_u \in \{0,1\}^n$ is a graph isomorphism $\overline{G} \xrightarrow{\sim} \Gamma_1(G)[\{e_1,\dots,e_n\}]$ for every loopless undirected graph $G$, giving $\beta_1(G) \ge \lceil \log_2 \overline{\chi}(G) \rceil$ and $\beta_1(G) \ge \beta^*(G) = \log_2 \chi_f(\Gamma_1(G)) \ge \log_2 \overline{\chi}_f(G)$.
  - **Lemma 3 & Lemma 4:** Exact count $|V(H(\mathbb{F}_q))| = q^2$ in both $\mathrm{char}=2$ and odd characteristic, and exact symmetric polarity matrix $A \in \{0,1\}^{N \times N}$ ($N = q^2 + q + 1$) satisfying $A^2 = qI + J$, yielding $\omega(H(\mathbb{F}_q)) \le \frac{(q^2+q+1)\sqrt{q}}{q+\sqrt{q}+1} = q^{3/2} - q + \sqrt{q}$ and $\overline{\chi}_f(H(\mathbb{F}_q)) \ge \frac{q^{3/2}}{q-\sqrt{q}+1} > \sqrt{q}$ for every prime power $q \ge 2$.
  - **Theorem 5:** $\frac{1}{2}\log_2 q < \log_2 \frac{q^{3/2}}{q-\sqrt{q}+1} \le \beta^*(H(\mathbb{F}_q)) \le \beta_1(H(\mathbb{F}_q)) \le \lceil 3\log_2 q \rceil$ (with $q=64 \implies \beta^*(H(\mathbb{F}_{64})) > 3, \beta_1 \ge 4 > 3 = \beta$), plus fixed-field $\mathrm{minrk}_{\mathbb{F}_r}(H(\mathbb{F}_q)) > \frac{1}{4}\log_r q$ and $\mathrm{minrk}_2(H(\mathbb{F}_{2^k})) \le 3k$.
- **Non-blocking nits in `PROOF.md` (`§5`, `L93, L95`):**
  - `N1` (`L93`): writes Suite 1 constructs $H(\mathbb{F}_q)$ for $q \in \{2,3,4,5,7,8,9,11\}$, whereas `verify.py L182` runs Suite 1 on `(2,3,4,5,7,8,9)` and Suite 3 (`L257`) includes `11`.
  - `N2` (`L95`): writes `"over 256 deterministic message vectors"` for $q \in \{4,5,7,8,9,11\}$, whereas `verify.py L273–281` builds `2 + n + 2*(min(n, 200) - 1)` structured masks (`48..363` vectors depending on $q$).

## 2. Independent Exact Verifier (`notes/indep_check_check-3.py`) & Author Verifier (`verify.py`)
- Both scripts run with `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l` and AST-checked (`0` `__pycache__/` directories):
  - [`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/blasiak-1004.1379-projective-hadamard-scalar/notes/indep_check_check-3.py) (`397` lines, written before reading `verify.py`):
    - Output:
      - `Suite 1 (Geometry, A^2=qI+J, Lemma 1, Gamma_1(H(F_2))): 10 checks PASS` (verified `|C|=q+1, |V|=q^2`, `A^2=qI+J`, Lemma 1 for `q in {2,3,4,5,7,8,9,11,13}`, plus `H(F_2) ~= K_{1,3}` and full 16-vertex `Gamma_1(H(F_2))` exact coloring $\chi = 8$, $\beta_1 = 3$).
      - `Suite 2 (Polynomial identity, integer Hoffman bound q=2..250, q=64): 250 checks PASS` (`(x^2+x+1)(x^3-x^2+x) = x^5+x^3+x`, exact squared Hoffman bound `2..250`, tight `s_max = 456` at `q=64`).
      - `Suite 3 (F_q Gram scalar codes q=2..16 & F_2-minrk <= 3k): 14 checks PASS` (exhaustive $2^{q^2}$ inputs for $q=2,3$, structured vectors up to $q=16$, and explicit $\mathbb{F}_2$-representation rank $\le 3k$ for $q \in \{2,4,8,16\}$).
      - `INDEP_CHECK_3_BLASIAK_1004_1379_PASS (66111 ms)`
    - Resources & AST: `66.18 real`, `22511616` bytes max RSS, `exit 0`; AST `[]` (`397` lines, `0` floats, `0` `/`, `0` `//`, `0` `random`).
  - [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/blasiak-1004.1379-projective-hadamard-scalar/verify.py) (`387` lines):
    - Output: `AST_CLEAN`, `SUITE1_INDUCED_COMPLEMENT_AND_EXACT_CHIBAR_PASS`, `SUITE2_SPECTRAL_HOFFMAN_AND_Q64_THRESHOLD_PASS`, `SUITE3_FQ_GRAM_SCALAR_CODING_PASS`, `SUITE4_FINITE_FIELD_MINRK_PASS`, `PASS`.
    - Resources & AST: `4.82 real`, `32620544` bytes max RSS, `exit 0`; AST `[]` (`[20]` is `isinstance(node.value, float)` inside the script's own `check_ast_purity` helper; `0` actual float literals, `/`, `//`, or `random`).

## 3. Gate 2 Novelty Check
- [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/blasiak-1004.1379-projective-hadamard-scalar/notes/novelty-gate2-watch-6.md) already completed (`PASS (NOVEL / CLEAR)`), plus direct `tools/isitsolved_watch.py`, `tools/novelty_grep.py` (`0/2668` hits), Semantic Scholar `ARXIV:1004.1379` (`97` citers), and OpenAlex `W2059613941` (`108` citers across 2 pages) checks clear (`watch-3` parallel VoR audit `#2612` pending on IEEE TIT 2013).
