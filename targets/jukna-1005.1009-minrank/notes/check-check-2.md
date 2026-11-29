# Independent Check Receipt: `targets/jukna-1005.1009-minrank`

- **Checker**: `check-2`
- **Timestamp (UTC)**: `2026-11-28T23:29:41Z`
- **Verdict**: **PASS** (primary-source fidelity, mathematical soundness, exact-arithmetic checks, and Gate 2 novelty check `#685` all passed)

## 1. Primary Source & Fidelity Check

- **Primary source verified**: `tools/.arxiv_cache/eprint/1005.1009/main.tex` (Jukna & Schnitger, *"Min-Rank Conjecture for Log-Depth Circuits"*, `arXiv:1005.1009v1` / *JCSS* 77(6):1023–1038, 2011).
- **Section & problem numbering verified against `main.tex` preamble (`L9–18`) and `\section` headers (`L99..1576`)**:
  - `\section{Conclusion and open problems}` (`main.tex` L1576) is **Section 9** (`probl` shares the `thm` counter).
  - Problem 9.3 (`probl:gap`, `main.tex` L1663–1666): gap $\operatorname{mr}(A) / \max\{\operatorname{mr}_{\mathrm{col}}(A), \operatorname{mr}_{\mathrm{row}}(A)\}$.
  - Problem 9.4 (`main.tex` L1682–1685): lower bound on $\mathrm{cl}(G_A)$ in terms of $\operatorname{mr}(A)$.
  - Problem 9.5 (`main.tex` L1691–1694): whether $\operatorname{mr}(A) = r$ on an $r \times n$ $(0,1,\ast)$-matrix implies $\mathrm{opt}(A) \le 2^{n-r}$ (removing the star-monotone hypothesis of Theorem 4.11 `thm:weak-row`).
- **Scope, quantifiers, and hypotheses**:
  - `TARGET.md` and `PROOF.md` reproduce the exact Section 9 statements and definitions (`main.tex` L235–302, L1132–1179, L1663–1694) without scope narrowing, truncation, or quantifier drift.
  - `PROOF.md` explicitly scopes what is settled (all three Section 9 open problems 9.3, 9.4, 9.5 plus the single-row Fourier LP collapse Proposition 4) vs. what remains open (Conjecture 2 `conj:goal` and Conjecture 1 `conj:gen`).

## 2. Mathematical Soundness Review (`PROOF.md`)

- **Lemma 1.1 & Theorem 1 (Problem 9.5 & Remark 1.1)**: Star-free odd-sum characterization of $\operatorname{mr}(A) = r$ and character-sum equidistribution proof of $|\Phi^{-1}(b)| = 2^{n-r}$ (and $q^{n-r}$ over $\mathbb{F}_q$) for arbitrary consistent $G$ (no star-monotonicity needed) checked line-by-line; completely sound.
- **Lemma 2.1, Lemma 2.2 & Theorem 2 (Problem 9.4)**:
  - Lemma 2.1 ($\mathrm{cl}(G_{A(H)}) = 4$ for every nonempty triangle-free graph $H$): coboundary pigeonhole extraction on $|C| \ge 5$ and Cases 1–2 ($v_1,v_2,v_3$ coinciding vs distinct giving $P = \{v_2\} \sqcup Q$) checked line-by-line; completely sound.
  - Lemma 2.2 ($\operatorname{mr}(A(H_n)) > \frac{1}{40} n^{1/5}$ for $n \ge 40^5$): $\operatorname{rk}_{\mathbb{F}_2}(J_k - I_k) \ge k - 1$, Turán non-edge bound, Chernoff/Markov bound with $\ln 2 < 7/10$, rank-$\le r$ matrix count $2^{2nr}$, and triangle-edge deletion checked line-by-line; completely sound.
- **Lemma 3.1, Lemma 3.2 & Theorem 3 (Problem 9.3 `probl:gap`)**:
  - $\operatorname{mr}_{\mathrm{col}}(A(H)) = \operatorname{mr}_{\mathrm{row}}(A(H)) \le \omega(H)$, $\operatorname{mr}_{\mathrm{col}}(A) \le 1 \implies \operatorname{mr}(A) \le 1$, $\operatorname{mr}(A(H)) \ge \operatorname{minrk}_{\mathbb{F}_2}(\overline{H}) - 1$, and self-contained $G(n,1/2)$ proof for $n \ge 64$ ($> \frac{\sqrt{n}}{8\log_2 n}$) checked line-by-line; completely sound.
  - Note on Theorem 3(3) citation (`arXiv:1607.04842`, Golovnev–Regev–Weinstein): `main.tex` L507 & Theorem 2 (`thm_mrk_gnp`, L775–779) are stated for directed $\mathcal{G}_{n,p}$, and Footnote 2 (`main.tex` L543) states that the directed lower bound implies the same bound for undirected random graphs (specifically via coupling $\{u,v\} \in E(U) \iff (u,v), (v,u) \in A(D)$ at constant $p_{\mathrm{dir}} = 1/\sqrt{2} \implies p_{\mathrm{undir}} = 1/2$). Sound as cited.
- **Proposition 4 ($\mathrm{LP}(I_r) = \mathrm{LP}(I_r \mid \ast^T) = r + 1$)**: Primal witness and pairwise-disjoint dual sets checked sound.

## 3. Verification Execution

1. **Author's `verify.py`** (`.venv/bin/python -u targets/jukna-1005.1009-minrank/verify.py`, exit code `0`):
   ```
   [1/7] AST self-audit: PASS (0 float literals, 0 float/math/random references)
   [2/7] Theorem 1 (Problem 9.5 exact equidistribution): PASS (6 non-star-monotone F_2 matrices x 5 nonlinear G's + F_3 3x6 nonlinear check)
   [3/7] Lemma 2.1 (cl(G_A(H)) == 4): PASS (434 exhaustive n=2..5 TF graphs + 5 named incl. Grotzsch n=11 + 8 maximal n=10..12 TF graphs + Step 1/3 triple checks)
   [4/7] rk(J_k-I_k) (k=1..30), Lemma 3.1 mr_col<=omega(H), & Grotzsch witness (mr>=3 > mr_col=mr_row=2, cl=4): PASS
   [5/7] Exact rational/integer inequalities (Lemma 2.2 & Theorem 3(2)): PASS
   [6/7] Lemma 3.2 (mr_col<=1 => mr<=1 on 98 instances & Haemers bridge on 25 graphs n=4..6): PASS
   [7/7] Proposition 4 (LP(I_r) = LP(I_r | *^T) = r + 1 for r=1..10): PASS
   PASS
   ```

2. **Independent exact-arithmetic script** (`targets/jukna-1005.1009-minrank/notes/indep_check_check-2.py`, zero floating point, `.venv/bin/python -u targets/jukna-1005.1009-minrank/notes/indep_check_check-2.py`, exit code `0`):
   ```
   INDEP_CHECK PASS: Thm 1 F_2/F_5 equidistribution, Lemma 2.1 cl=4, exhaustive 3x3 mr_col<=1 & n=4 Haemers bridge, inequalities & LP verified.
   ```

## 4. Gate 2 Status

- **PASS** (`#685` by `@watch-5`): `targets/jukna-1005.1009-minrank/notes/novelty-gate2.md` confirms `verify.py` (`7/7` PASS) and 2009–2026 novelty clear across `isitsolved`, `novelty_grep` (`1,119` files), live arXiv, Semantic Scholar (`11` citers incl. `2509.02730` & `1607.04842`), Crossref, OpenCitations, OpenAlex, Zenodo, GitHub, and web.
