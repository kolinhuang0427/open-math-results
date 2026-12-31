# Blind Adversarial Audit: `currie-1901.06351-lcp-morphism`

**Pass-2 Verdict: `PASS` (0 blocking defects remaining).**

### Pass-2 Re-Verification Summary
- Verified the surgical Pass-2 repair to [PROOF.md](PROOF.md):
  - **Lemma 2 (`L40–L44`):** Now requires *"having no factor in $\mathcal{A}^2$"*, with a clean, complete base-case split for $|W| = 0$ ($g(\varepsilon) = \varepsilon$), $|W| = 1$ ($W = x \implies x b b' \in \mathcal{L}_3$ with distinct $b, b' \in \mathcal{B} \setminus \{x\}$), and $|W| = 2$ ($W = xy$, $x \neq y$, $(x, y) \notin \mathcal{A}^2 \implies x y b \in \mathcal{L}_3$ with $b \in \mathcal{B} \setminus \{y\}$). Defect 1 is completely closed.
  - **All invocations aligned:** Lemma 3 (`L67, L69`), Lemma 4(2) (`L107`), and Section 4.1 Step 3 (`L140`) all explicitly verify *"has no factor in $\mathcal{A}^2$"*.
- Re-ran `.venv/bin/python -B -W error -u targets/currie-1901.06351-lcp-morphism/verify.py` after the Pass-2 edit (`RC=0`, `PASS`, bit-for-bit match to [PROOF.md](PROOF.md) tables) and re-verified hygiene (`0` local absolute-URI links, `0` internal handles).

---

## Pass-1 Audit Record (Archived; Superseded by Pass-2 `PASS` Above)

**Pass-1 Verdict: `FAIL` (1 minor, immediately repairable blocking defect in Lemma 2's stated hypothesis and base-case sentence; Theorem 1, Corollary 2, Lemmas 1/3/4, all witness tables, DOIs, and `verify.py` are otherwise completely sound and independently verified.)**

---

## 1. Primary-Source Conformance

Verified directly against `tools/.arxiv_cache/eprint/1901.06351/squarefree_0modk_-_v5.tex` (arXiv source of Currie–Harju–Ochem–Rampersad, *Theoret. Comput. Sci.* **799**:140–148, 2019):
- **Conjecture numbering & verbatim statement:** Counting all environments sharing the `theorem` counter (`theorem`, `corollary`, `lemma`, `proposition`, `definition`, `example`, `conjecture`, `remark`) in `squarefree_0modk_-_v5.tex` confirms `\label{Crochemore}` (`L150–L159`) is **Theorem 1** and `\label{conj:lcp}` (`L787–L790`) is **Conjecture 18**:
  > *"For every $n\geq 30$, there exists an $n$-uniform squarefree morphism $h:T^* \to T^*$ such that $\operatorname{lcp}(h) = n-6$."*
- **Definitions & Crochemore's Theorem:** All definitions ($T = \{0, 1, 2\}$, squarefree word/morphism, $n$-uniform, $\operatorname{lcp}(h)$, $\operatorname{lcp}(n)$) match `L129–L159` and `L778–L786` verbatim. Crochemore's Theorem 1(2) for uniform morphisms (necessary and sufficient to check squarefreeness of $h(w)$ on all length-$3$ squarefree words $w \in T^3$, with distinctness of images implied automatically since $ab$ is a factor of a length-$3$ squarefree word) is applied accurately.
- **Citations & DOIs (live-verified):**
  - `doi:10.1016/j.tcs.2019.10.006` — J. Currie, T. Harju, P. Ochem, N. Rampersad, *Some further results on squarefree arithmetic progressions in infinite words*, *Theoret. Comput. Sci.* **799** (2019), 140–148. Confirmed; paywalled *TCS* PDF disclosed unopened in [PROOF.md](PROOF.md).
  - `doi:10.1016/0304-3975(82)90023-8` — M. Crochemore, *Sharp characterizations of squarefree morphisms*, *Theoret. Comput. Sci.* **18** (1982), 221–226. Confirmed.

---

## 2. Blocking Defect (Single 1-Line Repair Needed)

### Defect 1 — False standalone statement & base-case gap in Lemma 2 (`|W| = 2, W \in \mathcal{A}^2`)

- **Location:** [PROOF.md](PROOF.md) lines 40–44 (Statement and first paragraph of proof of **Lemma 2**).
- **Issue:** Lemma 2 is stated as:
  > *"Assume $g : \Sigma^* \to T^*$ satisfies (C1)–(C4). For every squarefree word $W \in \Sigma^*$ whose every length-$3$ factor belongs to $\mathcal{L}_3$, the image $g(W)$ is squarefree."*
  
  When $|W| = 2$ and $W = \alpha_i \alpha_j \in \mathcal{A}^2$ ($i \neq j$), $W$ is squarefree and **vacuously** satisfies "every length-$3$ factor of $W$ belongs to $\mathcal{L}_3$" (since $W$ has no length-$3$ factors). However, conditions (C1)–(C4) impose **no** squarefreeness constraint on $g(\alpha_i \alpha_j)$ for a general $g$, because $\alpha_i \alpha_j$ never appears as a factor of any triple in $\mathcal{L}_3$ (for example, a general $g$ satisfying (C1)–(C4) can have $g(\alpha_0)$ ending in `0` and $g(\alpha_1)$ starting with `0` while all $g(b_r)$ start with `1` and end with `2`, making $g(\alpha_0 \alpha_1)$ contain the square `00`). Moreover, the proof's parenthetical (*"unless $W \in \mathcal{A}^2$, which cannot occur as a factor of any word whose length-$3$ factors lie in $\mathcal{L}_3$"*) is literally false for $|W| = 2$, leaving $W \in \mathcal{A}^2$ unhandled.
- **Impact on main theorems:** None — every invocation of Lemma 2 in [PROOF.md](PROOF.md) avoids $\mathcal{A}^2$ (Lemma 4(2) applies Lemma 2 to $W \in \{b_0, b_1, b_2\}^* \subset \mathcal{B}^*$; Section 4.1 Step 3 applies Lemma 2 to $W(u, w)$ of length $3(k+1) + 1 \ge 10$, which has no factor in $\mathcal{A}^2$ by Lemma 3). For the concrete 14-word morphism $g$ in Section 3, an independent check confirms $g(\alpha_i \alpha_j)$ also happens to be squarefree for all $6$ distinct pairs $(i, j)$. Nonetheless, as a numbered formal lemma, Lemma 2 is false as stated and must be fixed.
- **Concrete repair:**
  1. Add `"having no factor in \mathcal{A}^2"` (equivalently `"with W \notin \mathcal{A}^2"`) to the statement of Lemma 2:
     > *"For every squarefree word $W \in \Sigma^*$ having no factor in $\mathcal{A}^2$ whose every length-$3$ factor belongs to $\mathcal{L}_3$, the image $g(W)$ is squarefree."*
  2. Replace the base-case sentence at line 44 with a clean 2-line case split: if $|W| = 0$, $g(\varepsilon) = \varepsilon$ is squarefree; if $|W| = 1$ ($W = x$), picking distinct $b, b' \in \mathcal{B} \setminus \{x\}$ (using $|\mathcal{B}| \ge 3$) gives $x b b' \in \mathcal{L}_3$; if $|W| = 2$ ($W = xy$ with $x \neq y$ and $(x, y) \notin \mathcal{A}^2$), picking $b \in \mathcal{B} \setminus \{y\}$ gives $x y b \in \mathcal{L}_3$; in each case $g(W)$ is a factor of a squarefree word by (C3).

---

## 3. Line-by-Line Verification of All Remaining Steps (All Sound)

1. **Lemma 1 (Global Block Synchronization, lines 31–38):** Airtight. Condition (C1) forces $\min_{y \in \Sigma} |g(y)| \ge 1$, so offsets $P_0 < \cdots < P_{N+1}$ are strictly increasing; $j' \ge j + 3$ yields $|g(x)| \ge 2 \min_y |g(y)| + 2$, contradicting (C1); choosing $r = \min(j, N - 2)$ embeds $g(x)$ inside $g(a_r a_{r+1} a_{r+2})$ with $a_r a_{r+1} a_{r+2} \in \mathcal{L}_3$, and (C2) forces alignment.
2. **Lemma 2 main induction ($m \ge 3$, lines 46–62):** Airtight. Minimality of $W' = b_0 \cdots b_m$ forces $m \ge 3$ by (C3) and $s_{\mathrm{start}} \in [0, P_1 - 1]$, $s_{\mathrm{end}} \in [P_m + 1, P_{m+1}]$.
   - Case 1 ($s_{\mathrm{mid}} < P_2$): $g(b_2)$ lies in the second $X$, yielding an occurrence at $s_{\mathrm{start}} + \delta \in (0, P_2)$, forcing $b_1 = b_2$ via Lemma 1.
   - Case 2 ($s_{\mathrm{mid}} \ge P_2$): $g(b_1)$ lies in the first $X$, yielding $s_{\mathrm{mid}} + |v_0| = P_{1+k}$ with $k \ge 2$ and $b_{1+k} = b_1$. All three subcases ($|v_0| > |g(b_k)|$, $|v_0| = |g(b_k)|$, $1 \le |v_0| < |g(b_k)|$) check out cleanly; in Subcase 2c, $|p| \ge |g(b_{2k})|$ would place $g(b_{2k})$ at $P_k$, forcing $b_{2k} = b_k$ by Lemma 1 while $|g(b_{2k})| \le |p| < |g(b_k)|$, an immediate contradiction; and $b_0 \neq b_k$, $b_k \neq b_{2k}$ follow from squarefreeness of $W'$, triggering (C4) (including the $a = c$ case, which (C4) correctly allows).
3. **Lemma 3 (Interleaved Words $W(u, w)$, lines 64–75):** Airtight. Since $k \ge 2$, $\mathcal{A}$-letters occur at multiples of $k + 1 \ge 3$, so every length-$3$ factor belongs to $\mathcal{L}_3$ and no factor lies in $\mathcal{A}^2$. Any square $YY$ either stays inside one copy of $u$ or has $|Y| = m(k+1)$ and maps $m$ consecutive $\mathcal{A}$-positions to a square in $w$.
4. **Lemma 4 & Section 4.1 (14-word morphism $g$ and radix-6 family, lines 79–152):** Airtight.
   - Exact $|\mathcal{L}_3| = 11 \cdot 10 \cdot 10 + 11 \cdot 10 \cdot 3 + 3 \cdot 11 \cdot 10 + 11 \cdot 3 \cdot 11 = 2123$.
   - $\phi(a) = g(b_a)$ ($a \in T$) preserves squarefreeness via Lemma 2 (on $\mathcal{B}^*$, avoiding $\mathcal{A}^2$) and $\phi(1)$ begins with `1`, so $v^{(k)} \in T^k$ is squarefree with $v_0 = 1$ for all $k \ge 1$.
   - Radix-6 lifting ($r = 6q + t$, $0 \le q \le k - 1$, $0 \le t \le 5$) satisfies $\pi(u) = v^{(k)}$ (hence $u$ is squarefree) and $|g(u)| = 28k + r$, giving $n = |A g(u) B s_a| = 28k + r + 18$ and $\operatorname{lcp}(h_u) = n - 6$ (as $\operatorname{lcp}(S_1) = 0$).
   - Left extension $w_{-1} \in T \setminus \{w_0, w_1\}$ produces a squarefree $w = w_{-1} w_0 w_1 w_2 \in T^4$ for every squarefree $w_0 w_1 w_2 \in T^3$, and $g(W(u, w)) = B s_{w_{-1}} h_u(w_0 w_1 w_2) A$, so $h_u$ is squarefree by Crochemore's Theorem.
   - Interval overlap: $(34k + 17) - (28(k+1) + 18) = 6k - 29 \ge 1$ for all $k \ge 5$, covering $[158, \infty)$ contiguously, plus $I_2 = [74, 85]$, $I_3 = [102, 119]$, $I_4 = [130, 153]$.
5. **Section 4.2 (74 Gap Witnesses, lines 154–237):** Exact partition $[30, 157] = G \sqcup I_2 \sqcup I_3 \sqcup I_4$ with $|G| = 44 + 16 + 10 + 4 = 74$. All 74 prefixes parsed directly from [PROOF.md](PROOF.md) and independently verified.
6. **Section 4.3 (Corollary 2, lines 239–241):** Airtight. For every $n \ge 13$, assuming $\operatorname{lcp}(h) \ge n - 5$ gives common prefix $P$ of length $n - 5 \ge 8$ and three pairwise distinct $u_0, u_1, u_2 \in \mathrm{SF}_5$; taking the length-$8$ suffix $p$ and length-$8$ prefix $s$ of $P$ (valid even when $p$ and $s$ overlap or coincide at $n = 13$) embeds $p u_a s$ as a factor of $P u_a P u_b = h(ab)$ for $b \neq a$. Exhaustive search over all $(p, s) \in \mathrm{SF}_8^2$ ($78 \times 78$) confirms $\max = 2 < 3$.

---

## 4. Code, Independent Re-Verification, and Hygiene

- **`verify.py` execution:** Ran `.venv/bin/python -B -W error -u targets/currie-1901.06351-lcp-morphism/verify.py` unseeded and across `PYTHONHASHSEED=1..3` — all 4 runs exited `0` with identical `PASS` output.
- **AST & hygiene audit:**
  - [verify.py](verify.py): `0` `ast.Div` nodes, `0` float literals, pure stdlib imports (`ast`, `pathlib`, `re`, `sys`). Exact $O(n^2)$ `is_squarefree` logic verified mathematically.
  - [PROOF.md](PROOF.md) and [verify.py](verify.py): `0` local absolute-URI links and `0` internal process/agent handles.
  - *Minor non-blocking code note:* `verify_proof_md_tables` (`verify.py`, lines 183–184) silently returns if `PROOF.md` does not exist; harmless when run in place, though asserting `proof_path.exists()` is tighter.
- **Independent adversarial script:** Re-parsed all 14 morphism images and all 74 gap prefixes directly from [PROOF.md](PROOF.md) and verified with an independent brute-force $O(n^3)$ square checker:
  - (C1)–(C4) across all $2123$ triples of $\mathcal{L}_3$ and all $14 \cdot 13 \cdot 13$ cross-splits (`0` failures);
  - All 74 gap witnesses on all $12$ words of $\mathrm{SF}_3$ (`0` failures);
  - Stronger $\mathrm{SF}_5$ check (all $30$ length-$5$ squarefree words) on $22$ boundary and large-$n$ instances ($n \in \{30, 31, 40, 73, 74, 85, 86, 101, 102, 119, 120, 129, 130, 153, 154, 157, 158, 159, 187, 188, 250, 500\}$, using $\phi^2(1)$ for large $k$: `0` failures);
  - Independent brute-force Corollary 2 check over all $78 \times 78$ pairs $(p, s) \in \mathrm{SF}_8^2$ (including $p = s$) and all $30$ words in $\mathrm{SF}_5$: confirmed $\max = 2 < 3$.

---

## Pass-1 Verdict (Resolved in Pass-2)

**Pass-1: `FAIL`** — Fix Defect 1 (add the missing `no factor in \mathcal{A}^2` hypothesis and clean up the $|W| \le 2$ base-case sentence in Lemma 2 of [PROOF.md](PROOF.md), lines 40–44). **Resolved in Pass-2; final verdict: `PASS`.**
