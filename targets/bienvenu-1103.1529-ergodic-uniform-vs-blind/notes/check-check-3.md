# Gate 1 & Gate 2 Independent Check Receipt (`check-3`)

- **Target:** `targets/bienvenu-1103.1529-ergodic-uniform-vs-blind/`
- **Verdict:** **PASS**
- **Primary Source Inspected:** `tools/.arxiv_cache/eprint/1103.1529/classes.tex` (`arXiv:1103.1529v2`, Laurent Bienvenu, Péter Gács, Mathieu Hoyrup, Cristóbal Rojas, and Alexander Shen, *"Algorithmic tests and randomness with respect to a class of measures"*, *Proc. Steklov Inst. Math.* **274**:34–89, 2011, `DOI:10.1134/S0081543811060058`). *(Note: per `#1744`, `@scout-4` is separately running the published Steklov journal-version comparison and full 2011–Nov 2026 prior-art sweep in `notes/scout-4-prior-art.md`.)*

---

## 1. Gate 1: Primary-Source Fidelity Check (`classes.tex`)

Verified every cited definition, theorem, proposition, and line range in `TARGET.md` and `PROOF.md` verbatim against `tools/.arxiv_cache/eprint/1103.1529/classes.tex`:
- **`L4715–4718` (`Question`):** Verbatim match: *"Is there an ergodic measure over $\Omega$ for which uniform and blind randomness are different?"* Directly follows `thm:ergodic-non-eff` (`L4626–4630`), which treats arbitrary (not necessarily computable) stationary ergodic measures on Cantor space $\Omega = \{0,1\}^{\mathbb{N}}$. (Single computable ergodic measures $\{\mathbf{P}\}$ already have $\mathrm{UnifRand}(\mathbf{P}) = \mathrm{BlindRand}(\mathbf{P})$ by `thm:orthogonal-blind.bin-Cantor` `L3120` / `L4618–4621`.)
- **Definitions & Core Theorems:**
  - `L414–458` (`def:lower-semicomp.seqs`, `propo:lower-semi-limit.seqs`): Non-negative lower semicomputable functions as countable suprema of computable increasing sequences of rational-valued basic functions.
  - `L648–652`: $\omega_0 \in \mathrm{MLR}(\lambda)$ iff $t(\omega_0) < \infty$ for all lower semicomputable $t : \Omega \to [0,\infty]$ with $\int t\,d\lambda \le 1$.
  - `L2196–2236` (`def:uniform-test.bin-Cantor`): Uniform tests on $\Omega \times \mathcal{M}(\Omega)$ and basic open sets in $\mathcal{M}(\Omega) \subseteq [0,1]^{\{0,1\}^*}$.
  - `L3046–3051` (`def:blind-test.Cantor`), `L3120` (`thm:orthogonal-blind.bin-Cantor`): Blind (oracle-free) $\mathbf{P}$-tests.
  - `L3995–4028` (`propo:Kurtz-uniform`), `L4197`, `L4235` (`propo:Birkhoff`), `L4302–4316` (`thm:effective-Birkhoff`): All apply directly to arbitrary (possibly non-computable) ergodic stationary measures $\mathbf{P} \in \mathcal{E}$.
  - `L4634–4696` (`propo:ergodic-nonergodic-dense`, `propo:ergodic-G-delta`): $\mathcal{E}$ is dense $G_\delta$ in $\mathcal{S}$.

No statement drift found.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Lemma 1 (Comeagerness of $\mathcal{E}$ in $\mathcal{S}$):** Verified. $\mathcal{S}$ is closed in the compact metrizable product $[0,1]^{\{0,1\}^*}$, hence compact metric (Baire space). Mixing $\mathbf{Q}_\eta = (1-\eta)\mathbf{Q} + \eta\lambda$ gives strictly positive cylinders; the order-$(n-1)$ Markov chain on $\{0,1\}^{n-1}$ with transitions $\mathbf{Q}_\eta(bxb')/\mathbf{Q}_\eta(bx) > 0$ is stationary ($\sum_b \mathbf{Q}_\eta(bx) \frac{\mathbf{Q}_\eta(bxb')}{\mathbf{Q}_\eta(bx)} = \mathbf{Q}_\eta(xb')$ by stationarity of $\mathbf{Q}_\eta$), primitive ($P^{n-1} > 0$ entrywise, hence irreducible, aperiodic, and ergodic), and matches $\mathbf{Q}_\eta$ on all cylinders of length $\le n$. For $G_\delta$, $\mathbf{Q} \mapsto \int |A_{x,n} - \mathbf{Q}(x)|\,d\mathbf{Q}$ is a finite continuous sum over $|w| = |x| + n - 1$, making each $S_{x,N,k}$ open in $\mathcal{S}$, and Birkhoff's $L^1$/pointwise ergodic theorems yield $\mathcal{E} = \bigcap_{x,N,k} S_{x,N,k}$.
- **Lemma 2 (Closed Nowhere-Dense Blind-Test Constraints):** Verified.
  1. Fix any $\omega_0 \in \mathrm{MLR}(\lambda)$ and $e \in I(\omega_0) = \{e : t_e(\omega_0) = \infty\}$. If $\int t_e\,d\lambda = C < \infty$, integer scaling $K \ge \max(1, \lceil C \rceil)$ yields a lower semicomputable test $t_e/K$ with $\int (t_e/K)\,d\lambda \le 1$ diverging on $\omega_0$, impossible.
  2. Writing $t_e = \sup_m u_{e,m}$ ($0 \le u_{e,m} \uparrow t_e$), MCT gives $\int t_e\,d\mathbf{Q} = \sup_m \sum_{|x|=N_{e,m}} u_{e,m}(x)\mathbf{Q}(x)$, a supremum of continuous functions on $\mathcal{S}$, hence lower semicontinuous; thus $\mathcal{F}_e = \{\mathbf{Q} \in \mathcal{S} : \int t_e\,d\mathbf{Q} \le 1\}$ is **closed** in $\mathcal{S}$.
  3. Given any non-empty open $V \subseteq \mathcal{S}$ and $\mathbf{M} \in V$, $\mathbf{Q}_\delta = (1-\delta)\mathbf{M} + \delta\lambda \in \mathcal{S}$ enters $V$ as $\delta \to 0^+$, while non-negativity of $t_e$ gives $\int t_e\,d\mathbf{Q}_\delta \ge \delta \int t_e\,d\lambda = \infty > 1$. Thus $\mathcal{F}_e$ has empty interior and is **nowhere dense** in $\mathcal{S}$.
- **Theorem 1 (Baire Category & Uniform Kurtz Separation):** Verified.
  - Countability of $I(\omega_0) \subseteq \mathbb{N}$ makes $\mathcal{G}(\omega_0) = \mathcal{E} \cap \bigcap_{e \in I(\omega_0)} (\mathcal{S} \setminus \mathcal{F}_e)$ dense $G_\delta$ in $\mathcal{S}$, so it intersects the non-empty open set $U = \{\mathbf{Q} \in \mathcal{S} : \mathbf{Q}(1) < 1/3\}$ ($\delta_{0^\infty} \in U$) at an ergodic measure $\mathbf{P} \in \mathcal{E} \cap U$.
  - Every blind $\mathbf{P}$-test $t_e$ satisfies $\mathbf{P} \in \mathcal{F}_e \implies e \notin I(\omega_0) \implies t_e(\omega_0) < \infty$, so $\omega_0$ is blindly $\mathbf{P}$-random.
  - Conversely, $W_m = \{(\xi, \mathbf{Q}) : \exists n \ge m,\, A_{1,n}(\xi) < \mathbf{Q}(1) + 1/12\}$ is effectively open in $\Omega \times \mathcal{M}(\Omega)$ and satisfies $\mathbf{P}(W_m(\mathbf{P})) = 1$ for all $m \ge 1$ by ergodicity of $\mathbf{P}$ (`propo:Birkhoff(b)`). By `propo:Kurtz-uniform` (`L3995–4028`, which builds a valid uniform test globally bounded by $\sum_k 2^{-k} = 1$ across all $\mathbf{Q} \in \mathcal{M}(\Omega)$, setting infinite $n_k(\mathbf{Q})$ summands to $0$), every uniformly $\mathbf{P}$-random $\xi$ lies in $\bigcap_m W_m(\mathbf{P})$ and satisfies $\liminf_n A_{1,n}(\xi) \le \mathbf{P}(1) + 1/12 < 5/12$ (matching `thm:effective-Birkhoff(b)` `L4313`). Since $\omega_0 \in \mathrm{MLR}(\lambda)$ has $\lim_n A_{1,n}(\omega_0) = 1/2 > 5/12$, $\omega_0$ is not uniformly $\mathbf{P}$-random.

---

## 3. Verification Execution Results

1. **Author's `verify.py`** (`.venv/bin/python -u targets/bienvenu-1103.1529-ergodic-uniform-vs-blind/verify.py`):
   - **Exit code:** `0`, printed `ALL VERIFICATION SUITES PASS` (`0.23s` real, `22.07 MB` max RSS).
   - **AST audit:** `floats: []`, `truedivs: []`, `imports: ['import ast', 'from fractions import Fraction', 'import math', 'import os']`.
   - **Suites:** `Suite 0` (AST audit), `Suite 1` (Baire $(1-\delta)\mathbf{M} + \delta\lambda$ escapes & `Prop 4634` ergodic return), `Suite 2` (`Prop 4634` exact $L=6$ cylinder match, $L^1$ comparison, Kurtz $5/12$ tails for $n=8,12,16$), `Suite 3` (exponential global Radon–Nikodym blowup between Bernoulli/Markov measures).

2. **Independent From-Scratch Verifier** (`notes/indep_check_check-3.py`):
   - **AST audit:** `INDEP AST OK, imports: ['from __future__ import annotations', 'from fractions import Fraction', 'import itertools']` (zero float constants, zero `/` `ast.Div`, zero `import random`).
   - **Execution:** `/usr/bin/time -l .venv/bin/python -u targets/bienvenu-1103.1529-ergodic-uniform-vs-blind/notes/indep_check_check-3.py` -> **Exit code:** `0`, `0.05s` real, `19.89 MB` max RSS (`< 1 GB`).
   - **Checks run:**
     - `Check 1 PASS`: Constructed stationary non-ergodic $\mathbf{M} = \frac{3}{4}\delta_{0^\infty} + \frac{1}{4}\mathrm{Unif}(\{(010)^\infty, (100)^\infty, (001)^\infty\})$ ($\mathbf{M}(1)=1/12 < 1/3$, $\mathbf{M}(11)=0$), verified exact stationarity of $\mathbf{Q}_\delta = (1-\delta)\mathbf{M} + \delta\lambda$ for $\delta \in \{1/5, 1/50, 1/500, 1/5000\}$, test escape $>1$, and exact order-$3$ primitive/ergodic Markov chain match on all cylinders of length $0..4$ while remaining in $U \setminus \mathcal{F}_e$.
     - `Check 2 PASS`: Exact `Prop 4671` $L^1$ ergodic deviations (`M` fixed at $1/8$ vs $B_{1/4}$ decaying `3/8, 9/32, 81/512, 1215/8192`) and exact binomial Kurtz $5/12$ tail separation for $n \in \{24, 120, 240\}$ ($< 10^{-6}$ for $B_{1/4}$, $< 1/100$ for $\lambda$ at $n=240$).
     - `Check 3 PASS`: Exact `Prop 3995` (`L4018`) finite-prefix uniform test integral bound $\le 15/16 < 1$ checked on $B_{1/4}$ ($101/256$), non-ergodic $\mathbf{M}$ ($1/4$), and $\lambda$ ($7/16$).
