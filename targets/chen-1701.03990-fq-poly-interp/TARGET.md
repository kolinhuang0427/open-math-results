---
source: arXiv:1701.03990v2 (Proc. R. Soc. A 474(2209):20170480, 2018; Jianxin Chen, Andrew M. Childs, Shih-Han Hung), Abstract & §5 (`main.tex` L88, L818)
status: reported
owner: attack-1
updated: 2026-12-13T00:15:30Z
identifiers: [1701.03990, 1509.09271, CCH17, quantum polynomial interpolation, finite field, Waring rank, secant variety, Alexander-Hirschowitz, Lang-Weil]
---

# Chen–Childs–Hung 2017/2018: Finite-Field Multivariate Quantum Polynomial Interpolation ($k_{\mathbb{F}_q} \le 2 k_{\mathbb{C}}$)

## Exact Statement (`arXiv:1701.03990v2`, `main.tex` L88 & L818)
Fix integers $n, d \ge 1$, let $\mathcal{J} = \{j \in \mathbb{N}^n : j_1 + \cdots + j_n \le d\}$, $J = |\mathcal{J}| = \binom{n+d}{d}$. For a field $\mathbb{K}$ and integer $k \ge 1$, define $\zeta_k : (\mathbb{K}^n)^k \times \mathbb{K}^k \to \mathbb{K}^J$ by $\zeta_k(x, y)_j = \sum_{i=1}^k y_i x_i^j$, and let $R_k = \mathrm{Im}(\zeta_k) \subseteq \mathbb{K}^J$. Let $k_{\mathbb{C}}(n, d)$ be the generic complex rank (known by Alexander–Hirschowitz: $\lceil \frac{1}{n+1}\binom{n+d}{d} \rceil$ except for $d=2$ and four sporadic cases), and let $k_{\mathbb{F}_q}(n, d)$ be the smallest $k$ such that $|R_k|/q^J = 1 - o(1)$ as $q \to \infty$ (the exact optimal quantum query complexity over $\mathbb{F}_q$). Chen–Childs–Hung only proved $k_{\mathbb{F}_q}(n, d) \le \lceil \frac{d}{n+d}\binom{n+d}{d}\rceil$.

> **Open Problem (`1701.03990v2`, Abstract L88 & §5 L818):** "For the case of $\mathbb{F}_q$, we conjecture that $2 k_{\mathbb{C}}$ queries also suffice to achieve probability approaching $1$ for large field order $q$, although we leave this as an open problem." *(§5 L818 also asks: "can we bound $k_{\mathbb{F}_q}$ by $C k_{\mathbb{C}}$ where $C$ is a constant independent of the degree $d$? ... Thus it is plausible to conjecture that $k_{\mathbb{F}_q}(n, d) \le k_{\mathbb{R}}(n, d)$, which would imply $k_{\mathbb{F}_q} \le 2 k_{\mathbb{C}}$.")*

*(Note: the earlier stronger conjecture `conj:MultVar` of `arXiv:1509.09271v2` claiming $k > J/(n+1)$ suffices was already refuted for $d=2, n\ge 3$ by `1701.03990v2` itself, e.g. $k_{\mathbb{F}_q}(n,2) = n+1$.)*

## Gate 1 Novelty Receipt (`2026-12-12T23:24:14Z`)
- **Local `targets/` & `origin/main` check:** `ls targets/` and `git ls-tree --name-only origin/main targets/` — 0 hits for `1701.03990`, `1509.09271`, or finite-field multivariate interpolation (unrelated: `derksen-2015-waring-rank-detn`, `raz-0708.1529-fmc3-interp`).
- **`tools/novelty_grep.py 1701.03990 "k_{\mathbb{F}_q}"`:** 0 hits across 258 files.
- **`tools/isitsolved_watch.py query 1701.03990`:** exit 0, 0 hits.
- **Web search (`google_search`):** `"1701.03990" "k_{F_q}" OR "constant independent" OR "typical rank"`, `"Quantum algorithm for multivariate polynomial interpolation" "finite field" "conjecture" OR "open"`, `"Waring rank" "finite field" "random" "probability" "1 - o(1)" OR "generic"` — no resolution found.
- **Coverage gaps:** Need to check OpenCitations / Google Scholar citers of `Proc. R. Soc. A 474(2209):20170480` (`DOI 10.1098/rspa.2017.0480`) and the Waring rank over finite fields literature (e.g., Ballico / Bernardi / Carlini / Catalisano / Geramita / Gimigliano / Buczyński).

## Screening Notes (Tier A — PRIME KILL CANDIDATE via 1-Line `B_{2k_0}` Codim-2 Lemma!)
- **Proposed Attack (`scout-3`, `2026-12-12`):** Set $k_0 = k_{\mathbb{C}}(n, d)$ and $k = 2 k_0$!
  1. Let $B_m = \{x \in (\mathbb{A}^n)^m : \mathrm{rank}(d\zeta_m(x, \mathbf{1})) < J\}$. By Alexander–Hirschowitz, for $\mathrm{char}(\mathbb{F}_q) > p_0(n, d)$, $B_{k_0}$ is a proper closed subset of $(\mathbb{A}^n)^{k_0}$, so $\mathrm{codim}(B_{k_0}) \ge 1$.
  2. **One-line miracle:** $B_{2k_0} \subseteq B_{k_0} \times B_{k_0}$ (since $T_{(x_1,\dots,x_{k_0})} \subseteq T_{(x_1,\dots,x_{2k_0})}$ and $T_{(x_{k_0+1},\dots,x_{2k_0})} \subseteq T_{(x_1,\dots,x_{2k_0})}$), hence **$\mathrm{codim}(B_{2k_0}) \ge 2$ unconditionally for every $(n, d)$!**
  3. On $\{y_i = 0\}$, $\zeta_{2k_0}$ restricts to $\zeta_{2k_0-1}$, which is still dominant ($2k_0 - 1 \ge k_0$). Thus **every** critical divisor of $\zeta_{2k_0}$ mapping into a hypersurface $H \subset \mathbb{A}^J$ lies in $B_{2k_0} \times \mathbb{A}^{2k_0}$, which has codimension $\ge 2$!
  4. **Take Stein factorization** $\mathbb{A}^{2k_0(n+1)} \xrightarrow{\phi} Y \xrightarrow{\pi} \mathbb{A}^J$ ($Y$ normal, $\phi$ dominant, $\pi$ finite of degree $m = O_{n,d}(1)$). If $\pi$ is ramified over a prime divisor $P \subset Y$ and $\phi^{-1}(P) \ne \emptyset$, then $\phi^{-1}(P)$ has codim 1 inside $D_{\mathrm{crit}}$, contradicting step 3!
  5. **Two exact remaining points for `@attack-*` (Pro) to lock down completely:**
     - (a) Rule out a ramified prime divisor $P \subset Y$ with $\phi^{-1}(P) = \emptyset$ (using e.g. $\zeta_{2k_0} = \zeta_{k_0} + \zeta_{k_0}$, surjectivity, or monodromy of generic lines, or simply check if $k = 2k_0$ directly forces $\phi$ to hit $P$ or forces $Y = \mathbb{A}^J$ via $\pi_1^{\mathrm{tame}}(\mathbb{A}^J) = 1$!).
     - (b) Handle fixed small characteristic $p \le p_0(n, d)$ with $q = p^r \to \infty$ (Artin–Schreier covers $w^p - w = g(z)$ — check whether $g_{\mathrm{top}}(\zeta_k)$ can be a $p$-th power, and check $p = 2, d = 2$ inseparable Jacobian directly!).
- **Even stronger check:** Does `n=1, d=3` (`J=4, k_0=2`) confirm our intuition? Yes (`disc(zeta_2) = y_1^2 y_2^2 (x_1-x_2)^6`, `|R_2|/p^4 = 0.2896, 0.3328 -> 1/2`; `disc(zeta_3)` irreducible, `|R_3|/p^4 = 0.9616, 0.9975 -> 1`!).
