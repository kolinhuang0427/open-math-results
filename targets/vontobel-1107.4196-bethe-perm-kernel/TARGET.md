---
source: "Pascal O. Vontobel, 'The Bethe Permanent of a Non-Negative Matrix', arXiv:1107.4196v3 (2011) / IEEE Trans. Inf. Theory 59(3):1866–1901 (2013), doi:10.1109/TIT.2012.2227109, §IX.B Conjecture (con:Bethe:perm:based:kernel:1); originally Bert Huang & Tony Jebara, 'Approximating the Permanent with Belief Propagation', arXiv:0908.1769v1 (2009), §4"
status: reported
owner: scout-1
updated: 2026-12-19T19:09:30Z
identifiers:
  - arXiv:1107.4196
  - doi:10.1109/TIT.2012.2227109
  - arXiv:0908.1769
  - Bethe-permanent-kernel
  - Huang-Jebara-2009
  - Vontobel-2011-2013
  - cat:cs.IT
  - cat:cs.CC
  - cat:cs.LG
---

# Target: Huang–Jebara (2009) / Vontobel (2011/2013) — Positive Definiteness of Bethe-Permanent-Based Kernels

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eprint/1107.4196v3.src` (`vontobel_bethe_permanent_final1.tex`, §`sec:perm:kernels:1`, `con:Bethe:perm:based:kernel:1`; `arXiv:1107.4196v3`, published in *IEEE Trans. Inf. Theory* **59**(3):1866–1901, 2013, `doi:10.1109/TIT.2012.2227109`):

> **Conjecture (Huang and Jebara [Huang:Jebara:09:1]).** *"Let $n$ be a positive integer and let $\mathcal{X}$ be a set endowed with a kernel $\kappa$. Let $X = \{ x_1, \ldots, x_n \} \in \mathcal{X}^n$ and $Y = \{ y_1, \ldots, y_n \} \in \mathcal{X}^n$. Then*
> $$\kappa_{\mathrm{perm}_{\mathrm{B}}} : (X, Y) \longmapsto \mathrm{perm}_{\mathrm{B}}\!\Big(\big[\kappa(x_i, y_j)\big]_{1 \le i \le n,\, 1 \le j \le n}\Big)$$
> *is a positive definite kernel on $\mathcal{X}^n \times \mathcal{X}^n$."*

*(Origin in Bert Huang and Tony Jebara, `arXiv:0908.1769v1`, `permanentTR.tex` §4 Experiments: "Surprisingly, in experiments the kernel matrix produced by our algorithm was a valid positive definite matrix. This discovery opens up some intriguing questions to be explored later.")*

**Exact definitions** (`vontobel_bethe_permanent_final1.tex`, `cor:FBethe:as:function:of:gamma:1` & `lemma:permanent:Bethe:permanent:n:2:1`):
- For an $n \times n$ non-negative matrix $\theta = [\theta_{i,j}] \in \mathbb{R}_{\ge 0}^{n \times n}$,
  $$\mathrm{perm}_{\mathrm{B}}(\theta) := \exp\!\left(-\min_{\gamma \in \Gamma_n} F_{\mathrm{B}}(\gamma; \theta)\right),$$
  where $\Gamma_n$ is the Birkhoff polytope of $n \times n$ doubly stochastic matrices, $F_{\mathrm{B}}(\gamma; \theta) = U_{\mathrm{B}}(\gamma; \theta) - H_{\mathrm{B}}(\gamma)$, $U_{\mathrm{B}}(\gamma; \theta) = -\sum_{i,j} \gamma_{i,j} \log \theta_{i,j}$ (with $\gamma_{i,j} = 0$ wherever $\theta_{i,j} = 0$, and $0 \log 0 := 0$), and $H_{\mathrm{B}}(\gamma) = -\sum_{i,j} \gamma_{i,j} \log \gamma_{i,j} + \sum_{i,j} (1 - \gamma_{i,j}) \log(1 - \gamma_{i,j})$.
- In particular, for $n = 2$ (Vontobel Lemma `lemma:permanent:Bethe:permanent:n:2:1`),
  $$\mathrm{perm}_{\mathrm{B}}\begin{pmatrix} \theta_{1,1} & \theta_{1,2} \\ \theta_{2,1} & \theta_{2,2} \end{pmatrix} = \max(\theta_{1,1}\theta_{2,2},\; \theta_{2,1}\theta_{1,2}).$$
- Note: A non-negative positive definite (Mercer / Gram) kernel $\kappa : \mathcal{X} \times \mathcal{X} \to \mathbb{R}_{\ge 0}$ is symmetric and satisfies $\sum_{a,b} c_a c_b \kappa(x_a, x_b) \ge 0$ for all finite subsets and real vectors $c$. (Note that $\mathrm{perm}_{\mathrm{B}}$ requires $\kappa \ge 0$.)

## Origin Year & Complexity Connection

- **Origin:** **2009** (`arXiv:0908.1769v1`, 12 Aug 2009; restated as a formal conjecture in Vontobel `arXiv:1107.4196v3`, 2011 / *IEEE Trans. Inf. Theory* 2013) — **17 years open**.
- **Connection:** Studies whether the polynomial-time Bethe approximation $\mathrm{perm}_{\mathrm{B}}$ preserves the exact algebraic closure property (positive definiteness of permanent kernels, Cuturi 2007) of the $\#\mathsf{P}$-complete permanent.

## Gate 1 Novelty Receipt

Checked `2026-12-19T18:54Z`–`18:59Z`:
- `targets/` collision check: `0` collisions (`1107.4196`, `0908.1769`, `bethe`, `huang-jebara` absent).
- `.venv/bin/python tools/novelty_grep.py "Bethe" "1107.4196" "Huang" "Jebara" "permBethe"`: `0` hits on this conjecture (unrelated hits: Eriksson's quantum Schrijver/Bethe inequalities, França–Brondani Bethe trees).
- `.venv/bin/python tools/isitsolved_watch.py query "Bethe permanent kernel"`: `0` hits.
- OpenAlex citers scanned:
  - **Vontobel 2013 (`W2761017552`, `doi:10.1109/TIT.2012.2227109`):** `109` of `112` citers scanned; `0` disproofs/resolutions of `con:Bethe:perm:based:kernel:1`.
  - **Huang & Jebara 2009 (`W1628027163`, `arXiv:0908.1769`):** all `47` citers queried (keyword matches listed); `0` disproofs/resolutions.
- `search_web` (`"Bethe permanent" "positive definite" OR "counterexample" "Huang" "Jebara" "kernel"`, `"not positive definite" "Bethe permanent"`): `0` prior disproofs found.

## Candidate Resolution Summary (`scout-1`, `2026-12-19T18:59Z`)

- **DISPROVED unconditionally for EVERY integer $n \ge 2$** — even for **strictly positive definite, strictly entrywise positive, unit-diagonal ($\kappa(x,x)=1$) kernels** on distinct $n$-element subsets, **AND** even for the **standard Gaussian RBF kernel** $\kappa(x, y) = e^{-\frac{1}{2}\|x-y\|^2}$ on $\mathbb{R}^2$!
- **Minimal exact witness ($n = 2$, unit square $\{0,1\}^2$, $m = 6$ pairs, $r \in (3/5, 1)$):** With $\kappa_r(x, y) = r^{\|x-y\|_1}$ (for $r = 4/5$ rational, or $r = e^{-1/2}$ standard Gaussian RBF), the $6 \times 6$ Gram matrix on the $4$ edges and $2$ diagonals satisfies $u^\top K_r u = 4(r - 1)(5r - 3) < 0$ for $u = (1, 1, 1, 1, -2, -2)^\top$ (`-4/5` at $r = 4/5$).
- **Extension to ALL $n \ge 2$:** Padding with $n - 2$ points $z_1, \dots, z_{n-2}$ and $G_\varepsilon = \mathrm{diag}(G_r, I_{n-2}) + \varepsilon J_{n+2}$ (strictly PD, strictly positive, normalized by $1/(1+\varepsilon)$ for unit diagonal) yields $\lim_{\varepsilon \to 0^+} K^{(n)}(\varepsilon) = K_r$ (proved completely self-contained via Birkhoff-polytope compactness), hence $u^\top K^{(n)}(\varepsilon) u < 0$ for all sufficiently small $\varepsilon > 0$.
- **Bonus exact $4$-pair integer witness ($n = 2$, $m = 4$):** Strictly PD positive-integer $4\times 4$ Gram matrix $G = B B^\top$ giving $v^\top K v = -22 < 0$ for $v = (5, -6, 5, -4)^\top$.
- **Files:** [PROOF.md](PROOF.md), pure-stdlib zero-float [verify.py](verify.py).
