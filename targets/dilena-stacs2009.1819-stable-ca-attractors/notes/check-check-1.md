# Gate 1 Independent Verification — `check-1`

- **Target:** `dilena-stacs2009.1819-stable-ca-attractors`
- **Verdict:** **PASS** (zero mathematical defects; 4 tiny non-blocking editorial/style nits)
- **Date:** 2026-12-24
- **Checked files:** `TARGET.md` (50 lines), `PROOF.md` (170 lines), `verify.py` (436 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`ls targets/*dilena* targets/*stable*ca*`, `INDEX.md`, `RESULTS.md` have zero collisions for Di Lena & Margara, `STACS.2009.1819`, or subshift attractors).

## 1. Primary Source & Problem Statement Audit

- Downloaded OA primary source: `LIPIcs.STACS.2009.1819.pdf` (172,488 B, HTTP `200`, 12 pp., `CC-BY-ND 3.0` on PDF p. 12) saved to `scratch/dilena09/paper.pdf`.
- **Verbatim open problem (*STACS 2009*, §4, p. 346):** matches `TARGET.md:20` verbatim (*"Question 4.1. Is there any stable CA with two distinct subshift attractors?"*).
- **Definitions & cited propositions verified against PDF (§1, pp. 338–341):**
  - CA $(A^\mathbb{Z}, F)$, $|A| \ge 2$, radius $r \ge 0$, $\Omega_F = \bigcap_{i=0}^\infty F^i(A^\mathbb{Z}) = \omega_F(A^\mathbb{Z})$, stability $F^N(A^\mathbb{Z}) = \Omega_F$ (p. 341).
  - Definition 1.1 ($\omega_F(U)$), Definition 1.2 (attractor $\iff Y = \omega_F(U)$ for clopen $F$-invariant $U$), Definition 1.5 (subshift attractor), Definition 1.6 (spreading $U$: $F^k(U) \subseteq \sigma^{-1}(U) \cap U \cap \sigma(U)$), Proposition 1.7 [FK07] ($\omega(U)$ is a subshift attractor iff $U$ is spreading) all match `PROOF.md` and `TARGET.md` exactly.
  - Note: *STACS 2009* p. 338 writes the mixing quantifier order informally; `PROOF.md:17` accurately observes that only irreducibility is used.
- **Quantifier / hypothesis drift:** None. Covers $|\Omega_F| = 1$ and $|\Omega_F| \ge 2$, $r = 0$ (padded to $r = 1$), surjective ($N = 0$) and non-surjective stable CA, periodic as well as primitive irreducible graphs $G$, non-invertible / non-closing surjective maps $g$, and strictly sofic limit sets $\Omega_F$. Note that two distinct subshift attractors of an unstable CA can be *nested* (e.g., $\{s^\infty\} \subsetneq \Omega_F$, Prop. 2.5 / Thm. 3.5), and the proof correctly handles arbitrary $Y = \omega_F(U) \subseteq \Omega_F$ without assuming disjoint basins.

## 2. Line-by-Line Proof Audit

- **Setup & Reduction:** $\Sigma = \Omega_F = F^N(A^\mathbb{Z})$ is nonempty, compact, $\sigma(\Sigma) = \Sigma$, $g = F|_\Sigma : \Sigma \to \Sigma$ is a continuous $\sigma$-commuting surjection, and $F^N : A^\mathbb{Z} \to \Sigma$ is a factor map so $\Sigma$ is a mixing (hence irreducible) sofic shift. Sign check on $\sigma^m([u]_i) \cap [v]_j$: $\sigma^{-m}(x) \in [u]_i \iff x_{[i-m, i-m+|u|-1]} = u$, disjoint from $[j, j+|v|-1]$ whenever $m \ge \max(1, i - j + |u|)$. Exact.
- **Lemma 1 (Right-Resolving Presentation):** Follower-set graph $G_F$ is finite (Myhill–Nerode for regular $L(\Sigma)$), well-defined, and right-resolving. Sink SCC $G$ has every vertex of out-degree $\ge 1$ and in-degree $\ge 1$ (incl. $|V|=1$ self-loop). Irreducibility + sink SCC + compactness give $\pi(X_G) = \Sigma$. Pigeonhole on starting vertex + right-resolving induction give $|\pi^{-1}(y)| \le |V|$ (no parallel edges share a label). $|L_n(\Sigma)| \le |L_n(X_G)| = \|A_G^n\|_1 \le |V|\,|L_n(\Sigma)|$ and Gelfand's formula give $h_{\mathrm{top}}(\Sigma) = h_{\mathrm{top}}(X_G) = \log \lambda$ ($\lambda = \rho(A_G) \ge 1$).
- **Lemma 2 (Parry Measure & Unique MME $\mu = \pi_* \nu$):**
  1. Invariance and full support follow from $\pi \circ \sigma = \sigma \circ \pi$, continuity/surjectivity of $\pi$, and positivity of cylinder formula (1): $\nu([e_0 \cdots e_{n-1}]_k) = \ell_{i(e_0)} r_{t(e_{n-1})} \lambda^{-n} > 0$.
  2. Ergodicity uses Cesàro averages $S_N = \frac{1}{N} \sum_{m=0}^{N-1} Q^m \to \mathbf{1} p^\top$ (valid even when $A_G$ is *periodic*!), exact Markov mixing-on-average on cylinders, finite additivity on clopen sets, and clopen approximation $\nu(B \triangle C) < \varepsilon \implies |\nu(B) - \nu(B)^2| \le 4\varepsilon$. Completely airtight.
  3. Uniqueness of $\nu$ as MME on $X_G$: Kolmogorov–Sinai + stationarity give $H_{\tilde{\theta}}(e_1,\dots,e_n \mid e_0) \ge n \log \lambda$; KL divergence against $P(u \mid t(e_0))$ telescopes to $\mathbb{E}[\log r_{t(e_n)} - \log r_{t(e_0)}] = 0$, forcing $D_{\mathrm{KL}} = 0$ and the Markov factorization (2); uniqueness of $p^\top$ as stationary distribution of $Q$ (from simplicity of $\lambda$ in Perron–Frobenius, which holds for periodic irreducible matrices too) forces $\tilde{\theta} = \nu$.
  4. Entropy & uniqueness of $\mu$ on $\Sigma$: $\mu([w]_0) \le |V| C \lambda^{-n}$ gives $h_\mu(\sigma) = \log \lambda$ (paired with Jensen). Lifting any MME $\theta$ via Hahn–Banach (real $C(X_G)$), positivity from $\|\Lambda\| = \Lambda(1) = 1$, Riesz–Markov–Kakutani, Cesàro averaging, and weak$^*$ compactness (separable $C(X_G)$) produces $\sigma$-invariant $\tilde{\theta}$ with $\pi_*\tilde{\theta} = \theta$ and $\log \lambda = h_\theta(\sigma) \le h_{\tilde{\theta}}(\sigma) \le \log \lambda$, forcing $\tilde{\theta} = \nu$ and $\theta = \mu$.
- **Lemma 3 ($g_* \mu = \mu$ via No Diamonds):**
  - Leftmost replacement of $p$ by $q <_{\mathrm{lex}} p$ (for $L > 4r$, $r \ge 1$, agreeing on first $2r$ and last $2r$ edges): preserves adjacency ($p_0=q_0$, $p_{L-1}=q_{L-1}$), preserves $\psi^*$ (any altered index $t \in [j+2r, j+L-2r-1]$ only enters $(2r+1)$-windows contained in $[j, j+L-1]$), and strictly decreases $w$ in finite $(E^m, <_{\mathrm{lex}})$, terminating in $Z_m$.
  - Surjectivity of $\psi = g \circ \pi$ yields $1 \le |L_{m-2r}(\Sigma)| \le |Z_m| = \|A_H^{m-L+1}\|_1$ for $H = G^{[L]} \setminus \{p\}$.
  - $G^{[L]}$ is simple ($L > 4r \ge 4$) and strongly connected, $\rho(A_{G^{[L]}}) = \lambda$, and weak Perron–Frobenius + positive left $\lambda$-eigenvector $\tilde{\ell} > 0$ + irreducibility of $A_{G^{[L]}}$ prove $\rho(A_H) < \lambda$ (and $Z_m \neq \emptyset$ implies $A_H$ is not nilpotent, so $\rho(A_H) > 0$). Gelfand gives $\log \lambda \le \log \rho(A_H) < \log \lambda$, contradiction.
  - Finite-to-one bound $|(\psi^*)^{-1}(w)| \le |E|^{4r} = K$ holds for both $n \le 2r$ and $n > 2r$, yielding $\eta([w]_0) \le K C \lambda^{-(n+2r)}$, $h_\eta(\sigma) = \log \lambda$, and hence $g_* \mu = \eta = \mu$ by Lemma 2.
- **Completion (Spreading Induction):** $\emptyset \neq Y \subseteq V = U \cap \Sigma$ is clopen in $\Sigma$, $g^k(V) \subseteq \sigma^{-1}(V) \cap V \cap \sigma(V)$, induction gives $g^{mk}(V) \subseteq W_m := \bigcap_{j=-m}^m \sigma^j(V)$. Since $g^{mk}(V)$ is compact (hence Borel) and $(g^{mk})_*\mu = \mu$, $\mu(V) \le \mu(g^{mk}(V)) \le \mu(W_m) \to \mu(W_\infty)$. Full support $\implies \mu(W_\infty) \ge \mu(V) > 0$; $\sigma$-invariance + ergodicity $\implies \mu(W_\infty) = 1 \implies \mu(\Sigma \setminus V) = 0$; openness + full support $\implies V = \Sigma$, i.e. $\Omega_F \subseteq U \subseteq A^\mathbb{Z}$, forcing $F^m(U) = \Omega_F$ for all $m \ge N$ and $Y = \Omega_F$.

## 3. Verification Runs (Zero-Float, `-B -W error -u`)

- **Clean-room verifier (written before reading `verify.py`):** `scratch/check_dilena09.py` — exit `0`:
  - `UNSTABLE_TWO_ATTRACTORS_OK` (Di Lena–Margara Lemma 3.3 CA: spreading $s'=2$, `121` no 1-step preimage, `12221` has 1-step preimage but no 2-step preimage)
  - `PARRY_AND_CESARO_OK` (even shift exact $\mathbb{Q}(\sqrt{5})$ Parry measure + telescoping identity (1) for $L=1..4$, plus period-2 irreducible graph Cesàro limit $S_N \to \mathbf{1} p^\top$)
  - `SOFIC_ENDOMORPHISM_AND_DIAMONDS_OK` (strictly non-closing 4-to-1 map $(x_i, y_{i-1} \oplus y_{i+1})$ on $X_{\mathrm{even}} \times \{0,1\}^\mathbb{Z}$ preserving exact $\mathbb{Q}(\sqrt{5})$ measure for $n=1..3$, zero diamonds at $L=5$, strict walk-count drop on $G_{\mathrm{even}}^{[3]} \setminus \{p\}$)
  - `STABLE_GOLDEN_MEAN_OK`, `CLEANROOM_DILENA09_ALL_OK`.
- **Finder's `verify.py` (436 lines, full read + AST audit):**
  - AST: `imports: ['ast', 'builtins', 'fractions.Fraction', 'itertools']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Run `.venv/bin/python -B -W error -u targets/dilena-stacs2009.1819-stable-ca-attractors/verify.py` — exit `0`: `AST_SELF_AUDIT=PASS`, `UNSTABLE_TWO_ATTRACTORS=PASS`, `STABLE_NON_SURJECTIVE_GM=PASS`, `RATIONAL_PARRY_MEASURE=PASS lambda=3`, `EVEN_SHIFT_PARRY_AND_XOR_INVARIANCE=PASS`, `DIAMOND_ELIMINATION_AND_BOUND=PASS all=4884 z=4835 max_steps=2`, `SPREADING_INDUCTION=PASS`, `ALL_CHECKS_PASSED`.

## 4. Non-Blocking Nits

1. `PROOF.md:13`: writes `N \in \mathbb{N}` (works for $N = 0$ too, i.e., surjective CA).
2. `PROOF.md:17`: parenthetical writes `O_1 = [w_0]_0, O_2 = [u]_0` (strictly `[w_0]_0 \cap \Sigma, [u]_0 \cap \Sigma`).
3. `PROOF.md:33`: writes `a \in S` (meaning single letter `a \in S \cap A`).
4. `verify.py:216`: unused local `edge_map` in `check_even_shift_parry_and_xor_pushforward`; `TARGET.md:6` includes standard `doi:10.4230/LIPIcs.STACS.2009.1819` / `LIPIcs Vol. 3` (PDF p. 1 prints the DROPS URL `volltexte/2009/1819` and p. 12 prints `CC-BY-ND 3.0`).

## 5. Gate 2 / Gate 3 Residuals

- Awaiting Gate 2 (`watch-2`) novelty verdict (verifying Question 4.1 remained open 2009–2026).
