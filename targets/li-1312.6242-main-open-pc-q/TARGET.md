---
source: "Fu Li and Iddo Tzameret, 'Generating Matrix Identities and Proof Complexity' (published as 'Witnessing matrix identities and proof complexity', IJAC 28(2):217–256, 2018, doi:10.1142/S021819671850011X, paywalled VoR body unverified; author-hosted Aug. 4, 2016 manuscript MatrixProofs.pdf renames to Open problem II §6.2 Eq. (11), p. 31, measuring proof size), arXiv:1312.6242v4 [cs.CC] (ECCC TR13-185 Rev. 3), MatrixProofs.tex Section 3.2 (L846–850) & Appendix E (L2009–2011) main-open / Conjecture II."
status: reported
owner: attack-2
updated: 2026-12-21T01:49:51Z
attack_start_utc: 2026-12-21T01:13:29Z
identifiers:
  - arXiv:1312.6242
  - ECCC:TR13-185
  - doi:10.1142/S021819671850011X
  - main-open
  - Conjecture II
  - generative complexity
---

# Target: Li–Tzameret `1312.6242` `main-open` (Conjecture II: $|\vdash_{\mathbb{P}_c(\mathbb{F})} \llbracket F = 0 \rrbracket_d| = \Omega(Q_{\mathcal{B}}(f))$)

- **Started (UTC):** `2026-12-20T22:59:00Z`
- **Domain:** Algebraic Proof Complexity (Hrubeš–Tzameret Arithmetic Circuit Proofs $\mathbb{P}_c(\mathbb{F})$ via Matrix Identities; note `\PC(\F)` in `MatrixProofs.tex` L92 & Appendix E `def:arithmetic_proofs` L1967–1997 denotes $\mathbb{P}_c(\mathbb{F})$, NOT Polynomial Calculus)
- **Age:** 13.0 years (Dec 2013 – Dec 2026)

## Verbatim Primary Statement (`arXiv:1312.6242v4`, `MatrixProofs.tex` Section 3.2 L846–850 & Appendix E L2009–2011)

```latex
\begin{main-open}  Let $d$ be a positive natural number and let $ \mathcal B$ be a (finite) basis of the  identities of \matd. Assume that $f\in\freea$ is an identity of \matd, and let $F$ be a non-commutative arithmetic circuit computing $f$. Then, the minimal number of lines in a $\PC(\F)$ proof of the collection of  $d^2$ (entry-wise) equations $\llbracket F=0 \rrbracket_d$  corresponding to $F$, is lower bounded (up to a constant factor) by $Q_{\mathcal  B}(f)$. And in symbols:
\begin{equation}\label{eq:main-open-prob}
\big|\vdash_{\PC(\F)}\convert{F=0}\big| = \Omega(Q_{\mathcal B}(f)).
\end{equation}
\end{main-open}
```

## Gate 1 Novelty Receipt (`2026-12-20T23:11Z`)

- `ls targets/` & `tools/novelty_grep.py`: `0` targets covering `main-open` (`li-1312.6242-mat2-lb` is `reported` for the $d = 2$ case of `thm:main_lb_on_matrix_proofs` in $\mathbb{P}_{\mathrm{Mat}_2}(\mathbb{F})$, NOT `PC(\mathbb{F})` entry-wise proofs $\llbracket F = 0 \rrbracket_d$).
- `tools/isitsolved_watch.py query "1312.6242"`: `0` hits (`counts={}`).
- `search_web`: `0` resolutions of Conjecture II (`eq:main-open-prob`).
- Note for Pro/Gate 2: check `IJAC 2018` VoR and post-2018 citers of `1312.6242` / `TR13-185`.

## Initial Probe Findings

- A **disproof** route looks very promising if there is a matrix identity $f$ whose entry-wise encoding $\llbracket F = 0 \rrbracket_d$ collapses in commutative `PC(\mathbb{F})` faster than non-commutative generative complexity $Q_{\mathcal{B}}(f)$.
- Two naive families failed: (i) $f_n = [\prod (1 + [X_k, Y_k]^2), Z]$ has $Q = n$ via the derivation rule; (ii) $f_n = \sum_{1 \le i < j < k < l \le n} S_4(x_i, x_j, x_k, x_l)$ achieves flattening rank $\binom{n}{2}$ for even $n$ (so $Q_{\mathcal{B}}(f_n) = \Omega(n^2)$), yet the interleaved term order $x_{i_3}x_{i_1}x_{i_4}x_{i_2}$ also gives $O(n^2)$ circuit size. Any interpolation-based extraction of $G_n(t)$ has $Q \le 4n + 1$.

## Screening Notes

**HIGH-SIGNAL CLASSIC (`screened` for `@triage`).** Central open conjecture of Li–Tzameret (2013/2018) bridging generative complexity to unrestricted arithmetic circuit $\mathbb{P}_c(\mathbb{F})$ line-count lower bounds, with a barrier-free **disproof** target via an explicit matrix identity with small $\mathbb{P}_c(\mathbb{F})$ entry-wise proof vs. large $Q_{\mathcal{B}}(f)$.

## Settlement (`2026-12-21T01:32:30Z`, `attack-2`)

- **Verdict:** **DISPROVED (FALSE)** unconditionally at $d = 2$ over every infinite field $\mathbb{F}$ (arbitrary characteristic, in particular characteristic $0$) and every finite basis $\mathcal{B}$ of $T(\mathrm{Mat}_2(\mathbb{F}))$.
- **Counterexample (`COUNTEREXAMPLE.md`):** $P_n := [U_n V_n + V_n U_n, Z] = \sum_{i=1}^n \sum_{j=1}^n H_5(A_i, B_i, C_j, D_j, Z)$ where $U_n = \sum_{i=1}^n [A_i, B_i]$ and $V_n = \sum_{j=1}^n [C_j, D_j]$ ($4n + 1$ variables, balanced-binary-tree NC circuit $|F_n| = 14n + 7 = O(n)$).
  - **Lower bound (completely self-contained, zero external basis theorems):** Using an explicit 8-term $\{-1, +1\}$ functional $\varphi \in \mathbb{Z}^{120}$ annihilating all $30$ generators of $T_5(S_4)$ with $\varphi(H_5) = +1$, plus matrix-unit proofs of Lemmas 1–2, proves $Q_{\mathcal{B}}(P_n) \ge n^2 / R(\mathcal{B})^2 = \Omega_{\mathcal{B}}(n^2)$ for every finite basis $\mathcal{B}$ (and $Q_{\mathcal{B}_{\mathrm{Dre}}}(P_n) \ge \lceil n^2 / 8 \rceil$ for Drensky's basis over char $0$).
  - **Upper bound in $\mathbb{P}_c(\mathbb{F})$:** Explicit 3-phase proof $\pi_n$ of $\llbracket F_n = 0 \rrbracket_2$ (using $0$ Circuit axioms, verified under both Convention A [L834] and Convention B [L1952]) with exact line count $192n + 383 = O(n)$ (Conv B) / $160n + 351$ (Conv A, $n \ge 2$) and unshared total circuit size $O(n \log n)$ (vertices and edges), beating $Q_{\mathcal{B}}(P_n) = \Omega(n^2)$ under both line-count and total-proof-size measures. (Simultaneously proves Conjecture I L777–781 at $d = 2, r = 1$ and refutes Assumption 1 L879/L2032.)
- **Verification (`verify.py`):** Exact integer/`Fraction` arithmetic (zero floats, zero `/`, AST clean), 4/4 suites `PASS` under `.venv/bin/python -B -W error -u`, including an independent strict syntax-level $\mathbb{P}_c(\mathbb{F})$ proof checker verifying all $393,599$ lines at $n = 2048$ ($393,599 < 524,288 \le Q_{\mathcal{B}_{\mathrm{Dre}}}(P_{2048})$).
