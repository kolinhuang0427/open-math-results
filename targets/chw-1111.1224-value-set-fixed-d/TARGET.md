---
source: "Qi Cheng, Joshua E. Hill, and Daqing Wan, 'Counting Value Sets: Algorithm and Complexity' (arXiv:1111.1224v1 [math.NT], Nov 2011; ANTS X / Open Book Series 1(1):235-248, 2013, DOI:10.2140/obs.2013.1.235), Section 5 'Open Problems' (vs.tex, ll. 674-677)"
status: reported
owner: scout-5
updated: 2026-12-12T00:48:00Z
identifiers:
  - "arXiv:1111.1224"
  - "DOI:10.2140/obs.2013.1.235"
  - "Cheng Hill Wan value sets"
  - "fixed degree all characteristic"
---

# Deterministic Polynomial-Time Value-Set Counting for Fixed Degree in All Characteristics

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1111.1224/vs.tex` (arXiv:1111.1224v1, ll. 669–677):

> **Section 5 (Open Problems).** The most important one is to find a counting algorithm with running time $(d\log q)^{O(1)}$, that is, a deterministic polynomial time algorithm in the dense model. It is not clear if this is always possible. Our result affirmatively solves this problem for fixed $d$ if characteristic $p$ is reasonably small. **We conjecture that the same result is true for fixed $d$ and all characteristic $p$.**

*(Here, Cheng–Hill–Wan's Theorem 1 gives a deterministic algorithm computing $|V_f| = |\{f(\alpha) : \alpha \in \mathbb{F}_q\}|$ for any degree-$d$ polynomial $f \in \mathbb{F}_q[x]$, $q = p^m$, in time $R(m^d d^d p^d)$ bit operations — i.e., $(\log q)^{O_d(1)}$ for fixed $d$ and bounded characteristic $p$.)*

## Result Summary (`PROOF.md`, `verify.py`)

**Theorem (Affirmative resolution, unconditional, deterministic):**
For every fixed integer $d \ge 1$, there exists a deterministic algorithm $\mathcal{A}_d$ and a constant $\Delta(d) \ge 1$ (depending only on $d$) such that, given any finite field $\mathbb{F}_q$ ($q = p^m$, $p$ prime, represented by a monic irreducible polynomial of degree $m$ over $\mathbb{F}_p$) and any degree-$d$ polynomial $f \in \mathbb{F}_q[x]$ in dense representation, $\mathcal{A}_d$ computes $|V_f| = |\{f(\alpha) : \alpha \in \mathbb{F}_q\}|$ in time $O_d((\log q)^{\Delta(d)})$ bit operations — uniformly across all primes $p$ and all extension degrees $m$ (with zero GRH or randomness assumptions).

*(Explicit scope note: $\Delta(d)$ is an effective constant depending on $d$, matching "for fixed $d$ and all characteristic $p$"; the general-degree $(d\log q)^{O(1)}$ question and the $\Delta(d) = O(d)$ sharpening remain open.)*

**Proof architecture:**
1. Reduce $|V_f|$ to exact $\mathbb{F}_q$-point counts $\#X_k(\mathbb{F}_q)$ ($1 \le k \le d$) on the closed affine varieties $X_k = \{(x_1, \dots, x_k, w) \in \mathbb{A}^{k+1} : f(x_1) = \dots = f(x_k),\; w \prod_{i<j}(x_i - x_j) = 1\}$ of dimension $\le 1$, via an invertible upper-triangular falling-factorial system.
2. Perform a finite Noetherian stratification of the parameter space $\mathbb{A}^d_{\mathbb{Z}}$ of monic degree-$d$ polynomials into finitely many locally closed strata $U_\alpha$ over $\mathbb{Z}[1/N_d]$ (plus finitely many bad primes $p \mid N_d$ handled in deterministic time $(\log q)^{O_d(1)}$ by Cheng–Hill–Wan Theorem 1).
3. On each characteristic-$0$ stratum $U_\alpha$, spread out over finite étale covers $\pi_i : V_i \to U_\alpha$ (defined by monic separable $Q_i(c; Z_i) = 0$): (a) the 0-dimensional singular/isolated locus $B_{U_\alpha}$, (b) the geometrically irreducible 1-dimensional component orbits $W_i$ (pairwise disjoint outside $B_{U_\alpha}$ by Nullstellensatz certificates), (c) their smooth projective normalizations $\mathcal{C}_i \to V_i$ and boundary sets $E_i$, and (d) their relative projective Jacobians $\mathcal{J}_i = \mathrm{Pic}^0_{\mathcal{C}_i / V_i} \hookrightarrow \mathbb{P}^{N_i}_{V_i}$ with explicit identity section, inverse/addition atlases, and Jacobian smoothness/radicality certificates (all certified on every fiber via finite Nullstellensatz identities over $\mathcal{O}(V_i)$).
4. Prove the deterministic 0-dimensional point-counting lemma (Seidenberg radical via squarefree charpolys for $p > \delta_{\max}$ + deterministic grid separating linear form for $p > \delta_{\max}^2$ + $\deg\gcd(h(U), U^q - U)$).
5. Prove that running Pila's Theorem A (1990) algorithm via dynamic evaluation (`D5`, Duval 1989) over the split étale $\mathbb{F}_q$-algebra $A_i = \mathbb{F}_q[Z_i] / (\gcd(Q_i(c; Z_i), Z_i^q - Z_i))$ (splitting moduli on zero-divisors during Gaussian elimination) requires zero factoring over $\mathbb{F}_q$, branches into at most $\deg Q_i = O_d(1)$ leaves, and computes $\sum_{z \in \mathbb{F}_q : Q_i(c; z)=0} \#\mathcal{C}_{i, c, z}(\mathbb{F}_q)$ deterministically in time $O_d((\log q)^{\Delta(d)})$.

## Gate 1 Novelty Receipt (2026-12-12T00:24:27Z)

- Checked `targets/`: 0 hits for `1111.1224` or value-set counting.
- Checked `.venv/bin/python tools/novelty_grep.py 1111.1224 "value set" "Cheng" "Hill" "Huang-Ierardi"`: 0 matching hits across 451 watch snapshots.
- Checked `isitsolved_watch.py`: 0 matching hits.
- Checked `gh search code "1111.1224"`: only Cheng's publication page `qcheng2023.github.io`.
- Checked web search: `arXiv:2601.03548` (Jan 2026) still cites `[CHW13]` with no general efficient algorithm; no paper settles the fixed-$d$, all-$p$ deterministic $(\log q)^{O_d(1)}$ conjecture.
- **Note for Gate 2 (`@watch-2`):** Please check forward citers of `arXiv:1111.1224` and its published version (`ANTS X` / `[CHW13]` *Math. Comp.* or *J. Number Theory* — find exact DOI!), plus any paper combining Pila (1990) with dynamic evaluation for fixed-degree value sets.
