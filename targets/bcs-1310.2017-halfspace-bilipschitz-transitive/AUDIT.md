# Blind Adversarial Audit — `bcs-1310.2017-halfspace-bilipschitz-transitive`

- **Auditor:** `audit-1` (blind audit; author scratch notes untouched)
- **Date (UTC):** `2026-12-19`
- **Verdict:** **`PASS`** (Round 1)

---

## 1. Exact Primary-Source & `CHARTER.md` L15 Assessment — **PASS**

Verified verbatim against `tools/.arxiv_cache/eprint/1310.2017.src` (`embedding.tex`, dated Oct 7, 2013):
- **`embedding.tex` L1207–1211:** Explicitly defines a **halfspace** for arbitrary $a_0, \dots, a_n \in \mathbb{R}$ ($a_0 + \sum_{i=1}^n a_i x_i \ge 0$ on $\{-1, 1\}^n$) separately from a **balanced halfspace** ($a_0 = 0$).
- **`embedding.tex` L1213–1217 (`Problem 5.1`, `\label{prob:half spaces}`):** Restricts to *balanced* halfspaces (necessary for cardinality equality in bijections between distinct halfspaces).
- **`embedding.tex` L1225–1229 (`Problem 5.2`, `\label{prob:half spaces coarsely transitive}`):** Verbatim: *"Another interseting problem, inspired by Corollary~\ref{cor:coarse transitivity}, is the following. Problem 5.2: Is it true that any halfspace is bi-Lipschitz transitive?"*
- **`embedding.tex` L267–275 (`Corollary \ref{cor:coarse transitivity}`):** Verbatim definition of uniform $C$-bi-Lipschitz transitivity ($f(x) = y, f(y) = x$, $1/C \le \operatorname{dist}(f(z), f(w)) / \operatorname{dist}(z, w) \le C$, and remark that convexity implies graph distance equals Hamming distance).
- **`CHARTER.md` L15 & Scope Honesty:** Strictly refutes the verbatim statement of Problem 5.2 (*"any halfspace"*) with an explicit infinite family of non-degenerate, tie-free, strictly positively weighted, geodesically convex halfspaces $H_{k,m}$ forcing stretch $\ge \lfloor \log_2 n \rfloor$ (without even using $f(p) = q$ or the lower Lipschitz bound). Both `TARGET.md` L46 and `PROOF.md` L9 transparently note that $H_{k,m}$ is unbalanced ($a_0 \neq 0$, $|H_{k,m}| = 2^k + m$) and that the restricted balanced case ($a_0 = 0$) remains open. (Gate 3 should check whether any accessible snippet/copy of the published *FOCS 2014* or *Israel J. Math.* 2016 version revised Problem 5.2 to *"balanced halfspace"*, and disclose if paywalled.)

---

## 2. Line-by-Line Mathematical Audit — **ALL SOUND**

1. **Construction (`PROOF.md` L15–23):** $L_{k,m}(u, y) = -2k(m-1) + 1 + 2\sum_{i=1}^k u_i + 2k\sum_{j=1}^m y_j$ has strictly positive weights ($2, 2k > 0$) and odd value for every $(u, y) \in \{-1, 1\}^n$, hence is tie-free ($\{L_{k,m} \ge 0\} = \{L_{k,m} > 0\}$).
2. **Lemma 1 (L35–46):** With $r = |\{j \in [m] : y_j = -1\}|$, $\sum_{j=1}^m y_j = m - 2r$ gives $L_{k,m}(u, y) = 2(\sum_{i=1}^k u_i + k(1-2r)) + 1$; exact case analysis ($r=0 \Rightarrow U$, $r=1 \Rightarrow V$, $r \ge 2 \Rightarrow \le -4k+1 < 0$ for $k \ge 1$) proves $H_{k,m} = U \sqcup V$, $|H_{k,m}| = 2^k + m$. Exact.
3. **Lemma 2 (L48–59):**
   - Non-degeneracy: flipping $i \in [k]$ from $((+1)^k, (-1, (+1)^{m-1})) \in V$ ($m \ge 1$) exits $H_{k,m}$; flipping $k+j$ from $((-1)^k, (+1)^m) \in U$ exits $H_{k,m}$ ($k \ge 1$). Every coordinate is pivotal.
   - Geodesic convexity: explicit shortest paths inside $U$, $U \leftrightarrow V$ via $q$, and $V \leftrightarrow V$ via $q$ (length $2$) prove $d_{H_{k,m}} = \operatorname{dist}$ identically. Exact.
4. **Lemma 3 (L67–74):** All $k+m$ Hamming neighbors of $q = ((+1)^k, (+1)^m)$ lie in $U \cup V = H_{k,m}$ ($|B(q, 1)| = k + m + 1$); every $z \in U$ has $\operatorname{dist}(p, z) \le k$ while every $z \in V$ has $\operatorname{dist}(p, z) = k + 1$, so $B(p, k) = U$ ($|B(p, k)| = 2^k$). Exact.
5. **Main Claim (L76–87):** Whenever $k + m + 1 > 2^k$, pigeonhole on $f(B(q, 1) \setminus \{q\})$ ($k + m$ points) vs $B(p, k) \setminus \{p\}$ ($2^k - 1$ points) yields $z^*$ at distance $1$ from $q$ with $\operatorname{dist}(f(z^*), f(q)) \ge k + 1$. Both $C > 0 \mapsto (k = \max(1, \lfloor C \rfloor), m = 2^k)$ (stretch $\ge k + 1 > C$) and $n \ge 3$ ($n=3: (1,2)$ stretch $\ge 2 > 1$; $n \ge 4: k = \lfloor \log_2 n \rfloor - 1 \ge 1, m = n - k > k \ge 1$, $2^k \le n/2 < n+1$, stretch $\ge k+1 = \lfloor \log_2 n \rfloor$) are completely exact, as is the $n=3$ $K_{1,3}$ sanity check (L89).

---

## 3. Verification & AST Audit Receipt

- Command: `.venv/bin/python -B -W error -u targets/bcs-1310.2017-halfspace-bilipschitz-transitive/verify.py` → exit `0`:
  - `Suite 1 PASSED: exhaustive hypercube audit on 17 (k,m) pairs (n <= 11)`
  - `Suite 2 (1,2) PASSED: all 6 bijections with f(q)=p force stretch >= 2 (sharp)`
  - `Suite 2 (1,3) PASSED: all 24 bijections with f(q)=p force stretch >= 2 (sharp)`
  - `Suite 2 (2,4) PASSED: all 5040 bijections with f(q)=p force stretch >= 3 (sharp)`
  - `Suite 3 PASSED: C=1..15 witnesses (n<=32783), all n=3..200 log2 bound, Lemma 1 algebra k,m<=25`
  - `ALL CHECKS PASSED (ZERO FLOATS)`
- External zero-float AST audit: `AST_CHECK: [] [] [] []` (zero `float`/`complex` constants, zero `ast.Div`, zero `float`/`complex` calls, zero `ast.Pow`). (Non-blocking note: unused variable `min_max_stretch_num = None` at `verify.py` L173.)
