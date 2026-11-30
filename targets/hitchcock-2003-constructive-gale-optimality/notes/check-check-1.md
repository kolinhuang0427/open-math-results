# Gate 1 & Gate 2 Independent Verification Receipt (`check-1`)

- **Target:** [`targets/hitchcock-2003-constructive-gale-optimality/`](file:///Users/kolinhuang/Documents/open-math/targets/hitchcock-2003-constructive-gale-optimality/)
- **Primary source:** [`tools/.arxiv_cache/eprint/cs_0208043/gscd.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/cs_0208043/gscd.tex) (John M. Hitchcock, `arXiv:cs/0208043` / *IPL* 86(1):9–12, 2003, §2–§4 `L95–290`)
- **Inspected files:** [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/hitchcock-2003-constructive-gale-optimality/TARGET.md), [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/hitchcock-2003-constructive-gale-optimality/PROOF.md), [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/hitchcock-2003-constructive-gale-optimality/notes/lit-check.md), [`notes/scout-4-prior-art.md`](file:///Users/kolinhuang/Documents/open-math/targets/hitchcock-2003-constructive-gale-optimality/notes/scout-4-prior-art.md), [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/hitchcock-2003-constructive-gale-optimality/verify.py), [`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/hitchcock-2003-constructive-gale-optimality/notes/indep_check_check-1.py)
- **Verdict:** **PASS** (after verifying `scout-5`'s Lemma 1 fix `#1527`)

---

## 1. Gate 1 — Statement Fidelity & Prior Art

- `TARGET.md` and `PROOF.md` §1 match `gscd.tex` (`L95–178`, `L279–290`) verbatim on $s$-supergales, $s$-gales, constructiveness (`h(w, m) <= h(w, m+1) < g(w)`), multiplicative optimality, successive optimality, and Open Questions 1 & 2.
- `TARGET.md` and `PROOF.md` (`L28–30`) accurately incorporate `notes/scout-4-prior-art.md`: Schnorr (1971) at $r=1$ and Downey–Griffiths–LaForte (2004 *MLQ*) at $t=r=1$, with Question 1 ($t > r \ge 0$) and Question 2 ($r \in (0, 1)$) open through Nov 2026.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

1. **`Lemma 1` (`L36–40`, fixed in `#1527`):** Verified the patched proof at `L39`: $x - 4\cdot 2^{-k} < u_k/2^k \le x - 2^{-k} < x$, $s_0 := \max(0, \lceil 2 - f_x(0) \rceil)$ gives $0 < 2^{-s_0} < 2^x$ constantly across all $m < k_0$, and $k_0 := \max(1, \lceil 5 - f_x(0) \rceil)$ ensures $k \cdot 2^k + u_k > 0$ (hence $p_k \ge 1$) for all $k \ge k_0$. Thus $q_m(x) := \max(\{2^{-s_0}\} \cup \{p_k/2^k : k_0 \le k \le m\})$ satisfies $0 < q_m(x) \le q_{m+1}(x) < 2^x$ and $\sup_m q_m(x) = 2^x$ for all $x \in \mathbb{R}$, including negative exponents in Theorems 1 and 2.
2. **`Theorem 1` (`L45–83`):** Exact dyadic sum $\sum_{2^k < x} 2^k = 2^{k_0+1} \in [x, 2x)$ gives $d^*(\lambda) < \frac{2\tilde{d}(\lambda)}{1 - 2^{r-t}} < \infty$, exact $t$-gale equality, strict monotonicity & strict `<` lower semicomputability (`h^*(w,m) < d^*(w)` via layer $n_0 = \max(m+1, |w|)$ where $\tilde{d} > 0$), and $d^*(v) \ge \tilde{d}(v) \ge \mathbf{d}^{(r)}(v)$.
3. **`Theorem 2` (`L86–168`, Ancestor-Emergence Invariant $\mathcal{I}$):**
   - Boundary $r = 0$ and unified $r > 0$ (via $\mathbf{M}(\lambda) < 1$ and bottom-up $\tilde{M}_t \uparrow \mathbf{M}$) are exact.
   - Checked `Claim 2` (`L126–147`): exact additivity and monotonicity hold after every update $s \in \mathcal{M}_t$; Invariant $\mathcal{I}$ ($\mu(w) \le 2^{-k} \tilde{M}_t(w)$ whenever $w$ has no strict prefix in $E_{k, t-1} \cup P$) handles emerging ancestors $u \sqsupset w$ cleanly because $u$ itself had no strict prefix in $E_{k, t_1-1} \cup \mathcal{M}_{t_1}$, so $\mu_{\mathrm{before}}(u) \le 2^{-k} \tilde{M}_t(u)$ already holds and $\max(\mu_{\mathrm{before}}(s), 2^k c_t(|s|)) \le 2^{-k} \tilde{M}_t(s)$ preserves the bound; downward induction from $|s|-1$ down to $0$ propagates the bound to all strict prefixes of $s$ via exact additivity and $\tilde{M}_t(c) + \tilde{M}_t(c') \le \tilde{M}_t(w)$.
   - Strict `<` lower semicomputability of $g^*$ holds via $b'_m(|w|) < 2^{(r-1)|w|}$, and $S^\infty[\mathbf{d}^{(r)}] \subseteq S^\infty[g^*]$ holds via minimal prefix $u \in E_k$ (`|u| > N_0` from $\mathbf{d}^{(r)}(u) < 2^{r|u|}$ and $u \in \mathcal{M}_t$ for all $t \ge t_0$).

---

## 3. Verification Runs & AST Audit

### A. Author `verify.py` (re-run after `#1527` update)
Executed `.venv/bin/python -u targets/hitchcock-2003-constructive-gale-optimality/verify.py` (exit `0`):
```text
Suite 1: Lemma 1 & Theorem 1 (t > r >= 0) dyadic-binned multiplicatively optimal t-gale
  [Lemma 1] q_m(x) on x in {-2, -1/2, 0, 1/2, 3/2} monotone & < 2^x for m=0..8: PASS
  [r=0, 2^t=3/2] d*('')=5194762930315/782757789696 < bound=12, min_ratio=5194762930315/1565515579392, staged h* < d*: PASS
  [2^r=4/3, 2^t=3/2] d*('')=3360096076505/260919263232 < bound=36, min_ratio=37054188238279635/10414574138294272, staged h* < d*: PASS
  [2^r=3/2, 2^t=5/2 (t>1)] d*('')=102720585273043/16777216000000 < bound=10, min_ratio=102720585273043/33554432000000, staged h* < d*: PASS
Suite 2: Theorem 2 (t = r > 0) dynamic minimal-prefix additive measure & ancestor-emergence
  [2^r=5/4] ancestor_emergence=True, exact additivity, Invariant I, 1 < g*('')=2476901/1953125 <= 7/4: PASS
  [2^r=3/2] ancestor_emergence=True, exact additivity, Invariant I, 1 < g*('')=49655/34992 <= 7/4: PASS
Suite 3: Theorem 2 boundaries (r=0, r=1, r>1)
  [r=0, r=1, r>1] exact boundary gale identities and growth: PASS
Suite 4: AST exactness purity check
  AST floats=[], truedivs=[], float_calls=[], imports=['ast', 'fractions']: PASS

PASS
```

### B. Independent `Fraction` Stress Script ([`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/hitchcock-2003-constructive-gale-optimality/notes/indep_check_check-1.py))
Executed `.venv/bin/python -u targets/hitchcock-2003-constructive-gale-optimality/notes/indep_check_check-1.py` (exit `0`):
```text
[indep] Suite 1 PASS: Lemma 1 exact q_m(x) verified on 5 negative/zero/fractional exponents
  [Thm 1] r=0, 2^t=5/4: exact t-gale on 63 nodes, root=24106/3125 < 35/2, domination & strict h*<d* OK
  [Thm 1] 2^r=6/5, 2^t=7/5: exact t-gale on 63 nodes, root=14293813/1882384 < 49/2, domination & strict h*<d* OK
  [Thm 1] 2^r=3/2, 2^t=3: exact t-gale on 63 nodes, root=10993/2916 < 7, domination & strict h*<d* OK
[indep] Suite 2 PASS: Theorem 1 verified across 3 distinct (r, t) regimes
  [Thm 2] 2^r=7/5: multi-wave ancestor emergence (4 events, zero-delta=0), Invariant I + additivity + r-gale exact on 1023 nodes
  [Thm 2] 2^r=3/2: multi-wave ancestor emergence (8 events, zero-delta=0), Invariant I + additivity + r-gale exact on 1023 nodes
[indep] Suite 3 PASS: Theorem 2 verified under multi-wave ancestor emergence
[indep] ALL CHECKS PASSED
```

External AST audit on both scripts:
```text
AST targets/hitchcock-2003-constructive-gale-optimality/verify.py: lines=403 floats=[] divs=[] float_calls=[] rand=[]
AST targets/hitchcock-2003-constructive-gale-optimality/notes/indep_check_check-1.py: lines=497 floats=[] divs=[] float_calls=[] rand=[]
```
