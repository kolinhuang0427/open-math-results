# Gate 3 Independent Adversarial Pro Audit — `calude-nlin0304019-cantor-randomness-unbounded`

- **Auditor:** `audit-1` (Pro blind audit; mathematical and primary-source audit completed before inspecting `notes/check-check-1.md` or `notes/indep_check_check-1.py`)
- **Target:** `targets/calude-nlin0304019-cantor-randomness-unbounded/` (`TARGET.md`, `PROOF.md`, `verify.py`)
- **Primary Source:** Cristian S. Calude, Ludwig Staiger, and Karl Svozil, *Randomness Relative to Cantor Expansions*, `arXiv:nlin/0304019v2` (`tools/.arxiv_cache/eprint/nlin_0304019.src`, gzipped single-file TeX `2003-rc.tex`, 878 lines; *Commun. Nonlinear Sci. Numer. Simul.* **10**(8):921–930, Dec 2005, `DOI:10.1016/j.cnsns.2004.05.003`)
- **Verdict:** **PASS** (0 blocking defects; 2 minor non-blocking cosmetic notes logged below)

---

## 1. Primary-Source Statement & Definition Fidelity

Audited verbatim directly from `gzip -dc tools/.arxiv_cache/eprint/nlin_0304019.src` (`2003-rc.tex`):

- **Counter & numbering (`L40–45`, `L146`, `L449`, `L459`, `L538`, `L554`, `L752`, `L776`):** All theorem-like environments share the `theo` counter, confirming Theorem 5 (`L554–559`), **Open Question 6** (`L752–754`: *"It is an open question whether the above result holds true for unbounded functions $f$."*), and Example 7 (`L776–780`, $f(i)=2^{i+2}$).
- **Definitions (`L115–165`, `L418–534`):** Computable base function $f:\mathbb{N}_{\ge 1}\to \mathbb{N}\setminus\{0,1\}$ with $b_i = f(i) \ge 2$, $X_i = \{0,\dots,b_i-1\}$, $X^{(f)} = \prod_{i=1}^\infty X_i \subseteq \mathbb{N}^\omega$, $\|w\| = \log_2 \prod_{i=1}^{|w|} b_i$, $\mu([w]_f) = \prod_{i=1}^{|w|} b_i^{-1}$, Cantor–random (`L479–483`), Cantor self-delimiting Turing machines & universal $U$ (`L486–508`), weakly Chaitin-Cantor–random (`L512–515`), Martin-Löf-Cantor–random (`L524–527`). All match `TARGET.md` and `PROOF.md` faithfully.
- **Forward direction check (`L554–556`, `L569–654`):** Audited the authors' proof of *Cantor–random $\implies$ weakly Chaitin-Cantor–random*: with $M_m = \lfloor \log_2(b_1\cdots b_m) \rfloor$ and $a_m = \lfloor \alpha(m) 2^{M_m} \rfloor$, $[\alpha(m),\alpha] \subseteq [a_m 2^{-M_m}, (a_m+2)2^{-M_m})$ requires only computability of $f$ (not boundedness). Thus `PROOF.md` proves the exact open converse (*weakly Chaitin-Cantor–random $\implies$ Cantor–random* for every computable $f$, bounded or unbounded) while bypassing the unproved auxiliary conjecture at `L757–768`.

---

## 2. Line-by-Line Blind Adversarial Mathematical Audit (`PROOF.md` `L1–116`)

Checked every deduction, quantifier, computability claim, and boundary/non-uniqueness edge case with **0 blocking defects**:

1. **Lemma 1 — Finite-Branching Prefix-Free Disjointification (`L37–48`):**
   - Uses only computability of $f$ and finiteness of every $X_i = \{0,\dots,b_i-1\}$ (no boundedness of $f$).
   - **Edge cases verified:**
     - Empty or finite $A_n$: standard effective enumeration yields $F_t = F_{t-1}$ once enumeration terminates, giving $\tilde{A}_n = \emptyset$ or finite $F_T$.
     - Empty prefix $w_t = e$: if $F_{t-1}=\emptyset$, emits $\{e\}$; otherwise $G_t$ complements $[F_{t-1}]_f$ at depth $L_t$.
     - Duplicate entries $w_t = w_s$ ($s<t$) or $w_t$ already covered by union of prior descendants $E_t$: produces $G_t = \emptyset$ and preserves prefix-freeness without double-counting.
     - Pairwise incomparability (`L46`): $v \in F_{t-1}\setminus E_t$ is strictly incomparable with $w_t$ (since $v \not\sqsubseteq w_t$ by Case 1 and $w_t \not\sqsubset v$ by $v\notin E_t$), hence incomparable with every $u \sqsupseteq w_t$; $v \in E_t$ satisfies $|v| \le L_t = |u|$ and $v \not\sqsubseteq u$, so incomparable with $u$; distinct $u, u' \in G_t$ share length $L_t$.
     - Set/measure identity (`L48`): every $\mathbf{z} \in [w_t]_f$ has prefix $\mathbf{z}(L_t)$ either extending some $v \in E_t$ or belonging to $G_t$, so $[F_t]_f = \bigcup_{s=1}^t [w_s]_f$, $[\tilde{A}_n]_f = [A_n]_f$, and countable additivity over pairwise disjoint cylinders gives $\sum_{u \in \tilde{A}_n} \mu([u]_f) = \mu([A_n]_f)$.

2. **Proposition 1 — Weakly Chaitin-Cantor $\implies$ Martin-Löf-Cantor (`L54–67`):**
   - Completely self-contained (does not rely on the unproved Theorem 4 at `2003-rc.tex` `L538–551`).
   - For $k \ge 1$ and $u \in \tilde{A}_{2k}$: $2^{-\|u\|} = \mu([u]_f) \le \mu(O_{2k}) \le 2^{-2k} \implies \|u\| \ge 2k \ge 2$, which automatically excludes the empty prefix $u = e$ and ensures $|u_k| \ge 1$ in `L67` (matching $\forall n \ge 1$ in the definition of weak Chaitin-Cantor randomness).
   - Integer ceiling $\lceil \|u\| \rceil = \min\{m \in \mathbb{N} : 2^m \ge \prod_{i=1}^{|u|} b_i\}$ is computable purely in integer arithmetic from $(u, f)$ and satisfies $\|u\| \le \lceil \|u\| \rceil < \|u\| + 1$.
   - Target length $\ell(u, k) = \lceil \|u\| \rceil - k + 1 \ge k + 1 \ge 2$ is a valid positive integer.
   - Repeated words $u$ across different levels $k$ are legally handled as distinct Kraft–Chaitin requests $(k, u)$ counted with multiplicity in the double sum $\sum_{k=1}^\infty \sum_{u \in \tilde{A}_{2k}} 2^{-\ell(u,k)} \le \sum_{k=1}^\infty 2^{k-1}\cdot 2^{-2k} = \sum_{k=1}^\infty 2^{-k-1} = \frac{1}{2} \le 1$.
   - Kraft–Chaitin produces a Cantor self-delimiting machine $C:\{0,1\}^* \rightharpoonup \mathrm{pref}(X^{(f)})$ (with standard effective encoding of $\mathrm{pref}(X^{(f)}) \subseteq \mathbb{N}^*$) satisfying $H_C(u) \le \ell(u,k)$, whence universality of $U$ (`L502–508`) gives $H_U(\mathbf{x}(|u_k|)) < \|\mathbf{x}(|u_k|)\| - k + 2 + c_C$ for arbitrarily large $k$, contradicting weak Chaitin-Cantor randomness.

3. **Proposition 2 — Martin-Löf-Cantor $\implies$ Cantor (`L73–105`):**
   - **Boundary $\alpha^{\mathbf{x}} = 1$ (`L77`):** Verified directly that $\alpha^{\mathbf{x}} = 1 \iff \forall i \ge 1,\, x_i = b_i - 1$ (any $x_k \le b_k - 2$ forces $\alpha^{\mathbf{x}} \le 1 - (b_1\cdots b_k)^{-1} < 1$), and $O_n = [(b_1-1)\cdots(b_n-1)]_f$ is uniformly c.e. with $\mu(O_n) = \prod_{i=1}^n b_i^{-1} \le 2^{-n}$.
   - **Uniformly c.e. pullback $A_n$ (`L79–87`):** All interval endpoints $q_j \pm 2^{-n-j-2}$, $\mathrm{val}(u)$, $\mathrm{val}(u)+2^{-|u|}$, $\alpha(w)$, and $\alpha(w)+\mu([w]_f)$ are exact rationals computable from $(f, q_j, u, w)$, so strict rational inequalities are decidable and $(A_n)_{n \ge 1}$ is uniformly c.e.
   - **Disjointness of $\mathrm{int}(I_w)$ across prefix-free $\tilde{A}_n$ (`L90–92`):** Telescoping identity $\sum_{t=r+1}^{|w|} \frac{b_t-1}{b_1\cdots b_t} + \frac{1}{b_1\cdots b_{|w|}} = \frac{1}{b_1\cdots b_r}$ holds identically for both $r < |w|$ and $r = |w|$, giving $\alpha(w) + \mu([w]_f) \le \alpha(w')$ whenever $w_r < w'_r$, hence $\mathrm{int}(I_w) \cap \mathrm{int}(I_{w'}) = \emptyset$.
   - **Containment & measure bound (`L93–97`):** Every $w \in \tilde{A}_n$ extends some $w_t \in A_n$ by Lemma 1, so $I_w \subseteq I_{w_t} \subset U_n$ and $\mathrm{int}(I_w) \subseteq U_n$. Even when $(q_j - 2^{-n-j-2}, q_j + 2^{-n-j-2})$ extends into $(-\infty, 0)$ (at $q_j = 0$) or $(1, \infty)$, its Lebesgue measure on $\mathbb{R}$ is still exactly $2\cdot 2^{-n-j-2}$. Moreover, even if $B_{n+1}$ is not prefix-free, $\mathrm{Leb}\bigl(\bigcup_{u \in B_{n+1}} (\mathrm{val}(u), \mathrm{val}(u)+2^{-|u|})\bigr) = \lambda(V_{n+1}) \le 2^{-n-1}$ (since the binary map is a measure-preserving bijection outside the countable null set $\mathbb{Q}_2$). Hence $\mu(O_n) = \sum_{w \in \tilde{A}_n} \mathrm{Leb}(\mathrm{int}(I_w)) \le \mathrm{Leb}(U_n) \le \sum_{j=1}^\infty 2^{-n-j-1} + 2^{-n-1} = 2^{-n}$.
   - **Capture & non-uniqueness edge cases (`L99–103`):** For every $\mathbf{x} \in X^{(f)}$ (including non-canonical expansions ending in $(b_i-1)^\infty$ as well as $\alpha^{\mathbf{x}} = 0$), $\alpha^{\mathbf{x}} \in I_{\mathbf{x}(m)}$ and $\mathrm{diam}(I_{\mathbf{x}(m)}) \le 2^{-m}$.
     - If $\alpha^{\mathbf{x}} = q_j \in \mathbb{Q}_2 \cap [0,1)$: for $m = n+j+3$, $\mathrm{diam}(I_{\mathbf{x}(m)}) \le 2^{-m} < 2^{-n-j-2}$ implies strict inequalities $q_j - 2^{-n-j-2} < \alpha(\mathbf{x}(m))$ and $\alpha(\mathbf{x}(m)) + \mu([\mathbf{x}(m)]_f) < q_j + 2^{-n-j-2}$ even when $q_j$ is an endpoint of $I_{\mathbf{x}(m)}$ (e.g., $q_j = 0$ with $\mathbf{x} = 0^\infty$, or $q_j$ approached from below by $(b_i-1)^\infty$).
     - If $\alpha^{\mathbf{x}} \in [0,1)\setminus\mathbb{Q}_2$: $\alpha^{\mathbf{x}}$ has a unique binary expansion $\mathbf{y} \in [u]$ ($u \in B_{n+1}$) and lies strictly inside $(\mathrm{val}(u), \mathrm{val}(u)+2^{-|u|})$, so $\varepsilon > 0$ and $2^{-m} < \varepsilon$ strictly places $I_{\mathbf{x}(m)} \subset (\mathrm{val}(u), \mathrm{val}(u)+2^{-|u|})$, capturing $\mathbf{x}$ even if $\alpha^{\mathbf{x}}$ is a non-dyadic Cantor rational with two Cantor expansions.

---

## 3. Direct Verification & External AST Audit

Executed directly in `.venv/bin/python`:

- **Target verifier (`targets/calude-nlin0304019-cantor-randomness-unbounded/verify.py`):** `exit 0`
  - `[Suite 0] AST audit PASS (lines=388, floats=[], divs=[], bad_calls=[], bad_imports=[])`
  - `[Suite 1] Cantor geometry PASS (f_factorial 120 leaves, f_pow2 1024 leaves, Ex.7 prod > 1/2)`
  - `[Suite 2] Lemma 1 disjointification PASS (10/10 adversarial orders exact)`
  - `[Suite 3] Proposition 1 Kraft-Chaitin PASS (online binary trie allocation strictly prefix-free)`
  - `[Suite 4] Proposition 2 pullback PASS (mu <= 1/2; alpha in {0, 1/2, 1/3} captured under f1, f2)`
  - `ALL VERIFICATION SUITES PASS`
- **Independent checker script (`notes/indep_check_check-1.py`):** `exit 0`
  - `[indep] Suite 1 (Cantor geometry for 3 unbounded bases & Lemma 1 disjointification) PASS`
  - `[indep] Suite 2 (Proposition 1 exact ceil(||u||), Kraft <= 1/2, binary trie allocator) PASS`
  - `[indep] Suite 3 (Proposition 2 boundary alpha=1, pullback mu<=2^-n, capture 0, 1/2, 1/3) PASS`
  - `[indep] ALL CHECKS PASSED`
- **External AST audit (both scripts):**
  - `targets/calude-nlin0304019-cantor-randomness-unbounded/verify.py`: `floats=[] truedivs=[] float_calls=[] rands=[]`
  - `targets/calude-nlin0304019-cantor-randomness-unbounded/notes/indep_check_check-1.py`: `floats=[] truedivs=[] float_calls=[] rands=[]`

---

## 4. Minor Non-Blocking Cosmetic Notes

1. **Primary-source filename alias (`TARGET.md` `L3, L9, L23`, `PROOF.md` `L4`):** Cited as `main.tex`, whereas the gzip header name inside the single-file archive `tools/.arxiv_cache/eprint/nlin_0304019.src` is `2003-rc.tex`. All cited line ranges (`L125–134`, `L418–560`, `L554–559`, `L569–654`, `L579–583`, `L706–747`, `L752–768`, `L777–780`) match `2003-rc.tex` verbatim.
2. **Disjunctive assertion in `verify.py` `L273`:** `assert (1 << L) < (1 << (2 - k if 2 - k >= 0 else 0)) * prod_u or (1 << clen) < 2 * prod_u` lets the weaker left disjunct short-circuit for $k \ge 3$ (the exact integer equivalent of $L < \|u\| - k + 2$ is simply `(1 << (L + k - 2)) < prod_u`, i.e., `(1 << clen) < 2 * prod_u`, which already holds by the `ceil_log2_prod` loop invariant and is verified directly in `indep_check_check-1.py` `L199`).

---

## 5. Final Verdict

**PASS.** `targets/calude-nlin0304019-cantor-randomness-unbounded/` rigorously and unconditionally resolves Open Question 6 of Calude–Staiger–Svozil (`arXiv:nlin/0304019`, *CNSNS* 2005) in the affirmative for every computable base function $f : \mathbb{N}_{\ge 1} \to \mathbb{N} \setminus \{0, 1\}$, with zero mathematical gaps and clean exact zero-float verification.
