---
source: "Victor Veitch, Seyed Ali Hamed Mousavian, Daniel Gottesman, and Joseph Emerson, 'The resource theory of stabilizer quantum computation', arXiv:1307.7171 / New J. Phys. 16, 013009 (2014), §4.2 (after Theorem sum_neg_unique)"
status: reported
owner: scout-1
updated: 2026-12-19T20:15ZT20:03:00Z
identifiers:
  - arXiv:1307.7171
  - doi:10.1088/1367-2630/16/1/013009
  - VMGE-2014
  - wigner-negativity
  - magic-monotone
  - sum-negativity
  - cat:quant-ph
---

# Target: Veitch–Mousavian–Gottesman–Emerson (2014) — Uniqueness of Sum Negativity Among Wigner-Negativity Magic Monotones

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eprint/1307.7171.src` (`stab_resource_theory_021.tex`, §4.2, immediately following Theorem `thm:sum_neg_unique`):

> *"For our proof of `\thmref{sum_neg_unique}` to succeed it is critical that the value of the monotone does not depend on the locations of the negative entries. ... However, we require invariance under arbitrary permutations and there is no compelling reason to expect magic monotones to have this feature in general. It is not clear whether this additional assumption was really necessary; it was introduced because actually working with only the symplectic transformations is extremely challenging. **It remains an interesting open problem to either prove uniqueness without this assumption or else give a counterexample in the form of a magic monotone that is determined by just the negative entries of the Wigner representation and does depend on their position.**"*

Context (`stab_resource_theory_021.tex`, §1 / §4.2): A *magic monotone* is *"any function mapping quantum states to real numbers that is non-increasing under stabilizer operations"* (Clifford unitaries, composition with stabilizer states, partial trace, Pauli measurements with classical feedforward, and convex mixtures), acting on $n$ qudits of odd prime dimension $d$ with discrete Wigner function $W_\rho : \mathbb{F}_d^{2n} \to \mathbb{R}$.

## Outcome

**COUNTEREXAMPLE (EXACT, ALL $n \ge 1$, ALL ODD PRIMES $d$):**

Define the **Lagrangian negativity cover**
$$\mathcal{M}_{\mathrm{Lagr}}(\rho) := \inf\Bigl\{\sum_i \lambda_i : W^-_\rho(u) \le \sum_i \lambda_i W_{\sigma_i}(u) \;\forall u \in \mathbb{F}_d^{2n},\;\; \lambda_i \ge 0,\;\; \sigma_i \in \mathrm{STAB}_n\Bigr\},$$
where $W^-_\rho(u) := \max(0, -W_\rho(u))$ and $\mathrm{STAB}_n$ is the set of pure $n$-qudit stabilizer states ($W_\sigma = d^{-n} \mathbf{1}_{\mathcal{L}}$ for affine Lagrangian subspaces $\mathcal{L} \subseteq \mathbb{F}_d^{2n}$).

See [`PROOF.md`](PROOF.md) and pure-stdlib zero-float [`verify.py`](verify.py):
- **Depends ONLY on $W^-_\rho$** (ignores all positive entries of $W_\rho$).
- **Faithful** ($\mathcal{M}_{\mathrm{Lagr}}(\rho) \ge \mathrm{sn}(\rho) \ge 0$, $= 0 \iff W^-_\rho \equiv 0$, so $= 0$ on all stabilizer states).
- **Strong magic monotone** under ALL stabilizer operations: Clifford invariance, exact invariance under $\otimes \sigma$ ($\sigma \in \mathrm{conv}(\mathrm{STAB}_m)$), monotonicity under partial trace, strong (on-average) monotonicity $\sum_k p_k \mathcal{M}_{\mathrm{Lagr}}(\rho_k) \le \mathcal{M}_{\mathrm{Lagr}}(\rho)$ under Pauli measurements (and classical feedforward), convexity, and continuity ($|\mathcal{M}_{\mathrm{Lagr}}(w_1) - \mathcal{M}_{\mathrm{Lagr}}(w_2)| \le d^n \|w_1 - w_2\|_1$).
- **Strictly depends on the *position* of the negative entries** (even for identical multisets of negative entries and identical $\mathrm{sn}(\rho)$): on $2$ qutrits ($d = 3, n = 2$, $e = \frac{1}{1000}$, $c = \frac{1+3e}{78}$), the two strictly positive-definite density matrices $\rho_1, \rho_2 \succ 0$ with $W_{\rho_j}(u) = -e$ on $S_j$ and $c$ elsewhere — where $S_1 = \{(0,0,0,0),(1,0,0,0),(0,0,1,0)\}$ (collinear/isotropic) and $S_2 = \{(0,0,0,0),(1,0,0,0),(0,1,0,0)\}$ (non-isotropic: $[(1,0,0,0),(0,1,0,0)] = 1 \neq 0$) — have the **exact same multiset** of negative entries $\{-e, -e, -e\}$ and $\mathrm{sn}(\rho_1) = \mathrm{sn}(\rho_2) = 3e$, yet
  $$\mathcal{M}_{\mathrm{Lagr}}(\rho_1) = 9e = \frac{9}{1000} \;\neq\; \frac{27}{2000} = \frac{27}{2} e = \mathcal{M}_{\mathrm{Lagr}}(\rho_2).$$

## Gate 1 Novelty Receipt (2026-12-19)

- `ls targets/`: `0` duplicates for `veitch`, `1307.7171`, `wigner`, `mana`, `sum-neg`, `vmge`, `magic-mono`.
- `tools/novelty_grep.py`: `0` lines across `0/84` files.
- `tools/isitsolved_watch.py query`: `0` hits for `1307.7171`, `sum negativity`, `Wigner`, `magic monotone`.
- `tools/arxiv_fetch.py query --no-cache`: `1` hit (`1704.02896v2`, coherence $l_1$-norm, unrelated).
- `api.figshare.com/v2/articles/search`: `0` relevant hits across 4 queries.
- `hexagonmath.org/api/v1/works`: `0` hits across 4 queries (`sum negativity`, `Wigner monotone`, `1307.7171`, `magic monotone`).
- `search_web`: confirmed no published counterexample or uniqueness proof dropping arbitrary permutation invariance. (Flag full forward-citer sweep of `1307.7171` / `10.1088/1367-2630/16/1/013009` + Howard–Campbell `1609.07488`, Seddon–Campbell `1901.03322`, Wang–Wilde–Su `1812.10145`/`1903.04483`, Heimendahl–Heinrich–Gross `2011.11651` for Gate 2!)
