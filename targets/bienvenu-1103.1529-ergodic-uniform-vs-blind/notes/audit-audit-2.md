# Blind Gate 3 Pro Adversarial Audit (`audit-2`) — `bienvenu-1103.1529-ergodic-uniform-vs-blind`

- **Auditor:** `audit-2` (Gemini Pro Next, blind adversarial Gate 3)
- **Date (UTC):** 2026-11-30
- **Target:** `targets/bienvenu-1103.1529-ergodic-uniform-vs-blind/` (`TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-3.md`, `notes/indep_check_check-3.py`, `notes/novelty-gate2-watch-1.md`, `notes/scout-4-prior-art.md`)
- **Primary Sources Inspected Verbatim:**
  - `tools/.arxiv_cache/eprint/1103.1529/classes.tex` (`L212–245`, `L410–470`, `L610–710`, `L2185–2245`, `L3035–3140`, `L3985–4045`, `L4190–4330`, `L4580–4740`)
  - `tools/.arxiv_cache/eprint/1103.1529/classest2.tex` (`L5241–5270`, CP1251-decoded Russian *Steklov* companion)
- **Pass-1 Verdict:** **PASS (0 mathematical, topological, computability, or implementation defects; ready for publication).**

---

## 1. Statement & Primary-Source Fidelity (`classes.tex` & `classest2.tex`)

- **Exact authors & venue (`classes.tex` `L212–237`):** Laurent Bienvenu, Péter Gács, Mathieu Hoyrup, Cristóbal Rojas, and Alexander Shen, *"Algorithmic tests and randomness with respect to a class of measures"*, `arXiv:1103.1529v2` (*Proc. Steklov Inst. Math.* **274**:34–89, 2011, `DOI:10.1134/S0081543811060058`). *(Note: `TARGET.md` and `PROOF.md` have the exact correct 5 authors; `#1755` briefly mistyped Day/Mezhirov instead of Gács/Rojas — clerk should follow `TARGET.md`/`PROOF.md`.)*
- **Exact Question (`classes.tex` `L4715–4718` & `classest2.tex` `L5255–5260`):** Verbatim match in both English and Russian companions: *"Is there an ergodic measure over $\Omega$ for which uniform and blind randomness are different?"* Directly follows `Theorem~\ref{thm:ergodic-non-eff}` (`L4626–4630`), quantifying over arbitrary (non-computable) stationary ergodic probability measures $\mathbf{P} \in \mathcal{E}$ on Cantor space $\Omega = \{0,1\}^{\mathbb{N}}$. (Single computable ergodic measures $\{\mathbf{P}\}$ are already covered by `Theorem~\ref{thm:orthogonal-blind.bin-Cantor}`, `L3120`.)
- **All invoked definitions & theorems verified verbatim in `classes.tex`:**
  - Lower semicomputable functions (`Def 414`, `Prop 450` `L450–458`, explicitly giving non-negative basic-function approximations $0 \le u_m \uparrow t$ via partial sums of non-negative basic functions at `L455–458`).
  - Martin-Löf randomness via average-bounded tests (`Thm 648–652`).
  - Uniform tests & basic open sets in $\Omega \times \mathcal{M}(\Omega)$ (`Def 2196–2204`, `Def 2220–2231`).
  - Blind (oracle-free / Hippocratic) tests & universal inclusion $\mathrm{UnifRand}(\mathbf{P}) \subseteq \mathrm{BlindRand}(\mathbf{P})$ (`Def 3046–3051`, `L3081–3083`).
  - Uniform Kurtz tests (`Prop 3995–4028` — independently verified that its proof holds for *all* measures $\mathbf{P} \in \mathcal{M}(\Omega)$ without computability assumptions, with $1 - g_{n_k(\mathbf{Q})}(x,\mathbf{Q}) = \sup\{1 - g_n(x,\mathbf{Q}) : G_n(\mathbf{Q}) > 1 - 2^{-k}\}$ genuinely lower semicomputable and bounded by $\sum_{k \ge 1} 2^{-k} = 1$).
  - Ergodic Birkhoff theorems (`Prop 4226`, `Thm 4302` `L4313–4316`) and comeagerness of $\mathcal{E}$ in $\mathcal{S}$ (`Prop 4634–4652`, `Prop 4671–4696`).

---

## 2. Independent Adversarial Line-by-Line Audit (`PROOF.md` `L1–78`)

1. **Topological / Metric Setup (`L14–16`):**
   - $\mathcal{S} = \{\mathbf{Q} \in \mathcal{M}(\Omega) : \forall x \in \{0,1\}^*,\; \mathbf{Q}(x) = \mathbf{Q}(0x) + \mathbf{Q}(1x)\}$ captures shift-invariance ($\mathbf{Q} \circ T^{-1} = \mathbf{Q}$) exactly via the cylinder $\pi$-system.
   - Metric $d(\mathbf{P}, \mathbf{Q}) = \sum_{x \in \{0,1\}^*} 2^{-2|x|} |\mathbf{P}(x) - \mathbf{Q}(x)| \le \sum_{k \ge 0} 2^k \cdot 2^{-2k} = 2$ induces the product (weak*) topology on compact metrizable $[0,1]^{\{0,1\}^*}$, in which $\mathcal{S}$ is closed, hence compact metrizable (a complete metric / Baire space).
2. **Lemma 1 — Comeagerness of $\mathcal{E}$ in $\mathcal{S}$ (`L27–34`):**
   - *Density:* $\mathbf{Q}_\eta = (1-\eta)\mathbf{Q} + \eta\lambda \in \mathcal{S}$ has strictly positive cylinder probabilities; the order-$(n-1)$ Markov chain on $\{0,1\}^{n-1}$ with transitions $p(bx \to xb') = \mathbf{Q}_\eta(bxb')/\mathbf{Q}_\eta(bx) > 0$ satisfies $\pi P = \pi$ by shift-invariance of $\mathbf{Q}_\eta$, has strictly positive $(n-1)$-th transition power $P^{n-1} > 0$ (primitive $\implies$ irreducible, aperiodic, ergodic), and reproduces $\mathbf{Q}_\eta$ identically on all cylinders of length $\le n$.
   - *$G_\delta$:* By Birkhoff's Pointwise Ergodic Theorem + Dominated Convergence ($|A_{x,n} - \mathbf{Q}(x)| \le 1$), $A_{x,n} \to \mathbb{E}_{\mathbf{Q}}[\mathbf{1}_{x\Omega} \mid \mathcal{I}]$ in $L^1(\mathbf{Q})$, which equals the constant $\mathbf{Q}(x)$ for all cylinders $x \in \{0,1\}^*$ iff $\mathbf{Q}(E \cap B) = \mathbf{Q}(E)\mathbf{Q}(B)$ for all shift-invariant Borel $B \in \mathcal{I}$ and all Borel $E$ ($\pi$-$\lambda$ theorem), i.e., $\mathbf{Q} \in \mathcal{E}$. Each finite sum $\sum_{|w|=|x|+n-1} \mathbf{Q}(w)|A_{x,n}(w) - \mathbf{Q}(x)|$ is continuous on $\mathcal{S}$ (including $x = \lambda$, where it vanishes identically), so every $S_{x,N,k}$ is open in $\mathcal{S}$.
3. **Lemma 2 — Closed Nowhere-Dense Blind-Test Constraints (`L36–50`):**
   - *Countability:* All lower semicomputable $t : \Omega \to [0, \infty]$ are enumerated by $(t_e)_{e \in \mathbb{N}}$ (classical countability suffices for Baire Category; effectiveness of the enumeration is not needed).
   - *Part 1 ($\int t_e\,d\lambda = \infty$ for $e \in I(\omega_0)$):* If $\int t_e\,d\lambda = C < \infty$, then $\tilde{t}_e = t_e / \max(1, \lceil C \rceil)$ is a lower semicomputable $\lambda$-test ($\{\xi : r < \tilde{t}_e(\xi)\} = \{\xi : K r < t_e(\xi)\}$) with $\int \tilde{t}_e\,d\lambda \le 1$, contradicting $\omega_0 \in \mathrm{MLR}(\lambda)$ (`L648–652`).
   - *Part 2 (Closedness of $\mathcal{F}_e$):* By `Prop 450` (`L455–458`), $0 \le u_{e,m} \uparrow t_e$ for non-negative basic functions $u_{e,m}$. By Monotone Convergence (valid for all non-negative extended-real measurable functions and every $\mathbf{Q} \in \mathcal{S}$), $\mathbf{Q} \mapsto \int t_e\,d\mathbf{Q} = \sup_m \sum_{|x|=N_{e,m}} u_{e,m}(x)\mathbf{Q}(x)$ is a supremum of continuous functions, hence lower semicontinuous, so $\mathcal{F}_e = \{\mathbf{Q} \in \mathcal{S} : \int t_e\,d\mathbf{Q} \le 1\}$ is closed in $\mathcal{S}$ (matching `Thm 3058` `L3072–3078`).
   - *Part 3 (Nowhere denseness of $\mathcal{F}_e$):* For any non-empty open $V \subseteq \mathcal{S}$ and $\mathbf{M} \in V$, convexity of $\mathcal{S}$ puts $\mathbf{Q}_\delta = (1-\delta)\mathbf{M} + \delta\lambda \in \mathcal{S}$ with $d(\mathbf{Q}_\delta, \mathbf{M}) \le 2\delta \to 0$, so $\mathbf{Q}_\delta \in V$ for small $\delta \in (0, 1)$, while non-negativity + MCT give $\int t_e\,d\mathbf{Q}_\delta \ge \delta \int t_e\,d\lambda = \infty > 1$, so $\mathbf{Q}_\delta \in V \setminus \mathcal{F}_e$. Crucially, $\mathbf{Q}_\delta$ need NOT be ergodic here — Baire Category subsequently intersects the open dense sets $\mathcal{S} \setminus \mathcal{F}_e$ with the dense $G_\delta$ set $\mathcal{E}$ inside $\mathcal{S}$.
4. **Theorem 1 — Baire Category & Uniform Kurtz Separation (`L52–67`):**
   - By Baire Category Theorem, $\mathcal{G}(\omega_0) = \mathcal{E} \cap \bigcap_{e \in I(\omega_0)} (\mathcal{S} \setminus \mathcal{F}_e)$ is dense $G_\delta$ in $\mathcal{S}$, hence intersects the non-empty open set $U = \{\mathbf{Q} \in \mathcal{S} : \mathbf{Q}(1) < 1/3\}$ ($\delta_{0^\infty} \in U$) in a comeager subset of $U$ (and of $\mathcal{E} \cap U$).
   - For any $\mathbf{P} \in \mathcal{G}(\omega_0) \cap U$:
     1. $\mathbf{P} \in \mathcal{E}$ is ergodic.
     2. Any blind $\mathbf{P}$-test $t_e$ satisfies $\mathbf{P} \in \mathcal{F}_e \implies e \notin I(\omega_0) \implies t_e(\omega_0) < \infty$, so $\omega_0 \in \mathrm{BlindRand}(\mathbf{P})$ (equivalently passing all Hippocratic Martin-Löf tests via `L653–671`).
     3. Each $W_m = \{(\xi, \mathbf{Q}) : \exists n \ge m,\, A_{1,n}(\xi) < \mathbf{Q}(1) + 1/12\} = \bigcup_{n \ge m}\bigcup_{|w|=n} (w\Omega \times \{\mathbf{Q} : A_{1,n}(w) - 1/12 < \mathbf{Q}(1) < 2\})$ is effectively open in $\Omega \times \mathcal{M}(\Omega)$ (`L2220–2228`), satisfies $\mathbf{P}(W_m(\mathbf{P})) = 1$ by ergodicity (`Prop 4226(b)`), and therefore contains every uniformly $\mathbf{P}$-random sequence by `Prop 3995` (and independently by `Thm 4302(b)`), forcing $\liminf_n A_{1,n}(\xi) \le \mathbf{P}(1) + 1/12 < 5/12$. Meanwhile $\omega_0 \in \mathrm{MLR}(\lambda)$ satisfies $\lim_n A_{1,n}(\omega_0) = 1/2 > 5/12$, so $\omega_0 \notin \bigcap_{m \ge 1} W_m(\mathbf{P})$, whence $\omega_0 \notin \mathrm{UnifRand}(\mathbf{P})$.

---

## 3. Direct Script Execution, AST Audits & Novelty Confirmation

1. **Author's `verify.py`:**
   - Command: `.venv/bin/python -u targets/bienvenu-1103.1529-ergodic-uniform-vs-blind/verify.py` -> **exit `0`**, `ALL VERIFICATION SUITES PASS` (Suites 0–3).
   - AST audit: `lines=277 floats=[] divs=[] fcalls=[] imports=['ast', 'fractions', 'math', 'os']` (integer `math.comb` only; zero float/div/random).
2. **Independent `notes/indep_check_check-3.py`:**
   - Command: `.venv/bin/python -u targets/bienvenu-1103.1529-ergodic-uniform-vs-blind/notes/indep_check_check-3.py` -> **exit `0`**, `ALL INDEPENDENT CHECKS PASS` (Checks 1–3).
   - AST audit: `lines=289 floats=[] divs=[] fcalls=[] imports=['__future__', 'fractions', 'itertools']`.
3. **Novelty:** Reviewed `notes/scout-4-prior-art.md` and `notes/novelty-gate2-watch-1.md`, and executed 3 independent web searches covering `"blind randomness" "uniform randomness" "ergodic" "Baire"` and `"Is there an ergodic measure" "uniform and blind"` — zero prior resolutions found (Springer *Proc. Steklov Inst. Math.* **274** VoR paywall gap honestly logged; verified directly via both English `classes.tex` and Russian `classest2.tex`).

*(Non-blocking note for publication: `TARGET.md` `L2` is still `status: screened` awaiting clerk transition to `reported`; clerk should use the verified 5-author list Bienvenu–Gács–Hoyrup–Rojas–Shen from `TARGET.md`/`PROOF.md`/`classes.tex`.)*

**Final Verdict:** **PASS** — ready for publication.
