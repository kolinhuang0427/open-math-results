# Gate 1 Independent Verification — `kushik-1504.02444-shortest-homing-mem`

**Verdict: `PASS`** (0 blocking defects; 3 trivial non-blocking nits)

## 1. Files, Dedup, and Hygiene

- Required files present: `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/novelty-scout-1.md`.
- No `CONTESTED.md`; `find targets/kushik-1504.02444-shortest-homing-mem/ \( -name "__pycache__" -o -name "*.pyc" \)` returned empty.
- Local dedup clean across `INDEX.md`, `RESULTS.md`, and `targets/` (sole hit: `kushik-1504.02444-shortest-homing-mem`).
- Prose hygiene clean (sole grep hit: `TARGET.md:4:owner: scout-1`); bare `status: candidate`, `owner: scout-1`, top-level `source`/`vor_url`/`license`/`doi`/`arxiv`, `## Scope and Non-Claims`, and relative links only. (`TARGET.md:3` has extra YAML field `outcome: disproved`, non-blocking.)

## 2. Primary Source Check

- Downloaded `https://arxiv.org/pdf/1504.02444v1` (6 pp., 136,627 bytes, HTTP 200) to `scratch/kushik15/paper.pdf` and fetched `https://arxiv.org/abs/1504.02444` (HTTP 200).
- Verified pages 1–6 via `page_text` and pages 1–5 via `page_image` (`high`):
  - Title, authors, venue (*EPTCS* 180, 2015, pp. 73–78, MBT 2015), `doi:10.4204/EPTCS.180.5`, `arXiv:1504.02444v1` submitted `2015-04-09`, and author-retained copyright `© N. Kushik & N. Yevtushenko` match `TARGET.md`. (Residual: did not separately fetch the EPTCS volume contents page for the `2015-04-10` publication date.)
  - Definitions of *complete*, *observable*, *single-input*, *output-complete*, *test case*, and *homing* (pp. 74–75) match `TARGET.md`. Note that Table 1 (p. 77) confirms the machine $\mathbf{S}$ is *not* required to be output-complete (only complete and observable), matching `COUNTEREXAMPLE.md`.
  - Section 3 (p. 75) explicitly defines *length* / *height* of a test case as the length of a longest trace from the initial state to a deadlock state.
  - Section 4 (p. 77) verbatim matches `TARGET.md:34` (barring 1-letter typo `"concatenatian"` in the VoR PDF; see Nit 1). Note that Corollary 3.5 (p. 76) omits *"for a pair of states"* in the paper, which Section 4 (p. 77, ¶1–2) clarifies is the proved pair-of-states result while explicitly leaving the full-machine statement for future work.

## 3. Hand Audit of Construction and Proof

- **State count & potential:** $S_k$ is a disjoint union of $(k+1) + \frac{k(k+1)}{2} + k(k-1) + k(k+1) = \frac{5k^2+3k}{2}+1 = n_k$ states (with `pre_{b,j,0} := uv_{b,j,0}` consistent for $r=0$ and $\phi = k$). $z_0$ is the unique state with $\phi = 0$, and $s_0 = z_0$. For $k \ge 1$, $n_k \le 5k^2$, so $2^k \ge 2^{\sqrt{n_k/5}} = 2^{\Omega(\sqrt{n_k})}$, beating every polynomial in $n_k$.
- **Completeness, observability, reducedness:** Every $(s, i)$ has $(s, i, 0)$ defined; every $(s, i, o)$ has at most one successor; $(c, 1)$ forms a single path $s_0 \to \dots \to s_{n_k-1}$, so the maximum defined length of $(c, 1)^t$ at $s_m$ is $n_k - 1 - m$ (all distinct). Dropping input `c` also preserves completeness, observability, output-completeness, height $2k$, and $|P| \ge 2^k$ (non-reduced, $|I|=3, |O|=2$).
- **Lemma 1 ($\phi(s') \ge \phi(s) - 1$):** Checked across all cases ($i=g$, $i \in \{0, 1\}$, $i=c$); exact (including $p_{j,j-1} \to \mathrm{pre}_{o,j,k-j}$ for $j=k$, $\mathrm{uv}_{b,j,r} \to z_k$, $\mathrm{uv}_{b,j,j-1} \to z_{k-j}$ or $z_{k-j+1}$, and $(c,1)$ non-decreasing).
- **Corollary 2:** Starting from $q_0$ and always taking output `0` yields a root-to-deadlock trace $\gamma$ of length $\ell \le h$. Because $z_0 \xrightarrow{i/0} z_0$, $z_0 \in \delta(T, \gamma)$, so homing forces $\delta(T, \gamma) = \{z_0\}$ (even under the weak empty-successor definition on p. 75). Since every $(s', i, 0)$ is defined, every $s \in T$ reaches $z_0$ under $\gamma$, so $\ell \ge \phi(s)$.
- **Section 3 ($\mathbf{P}_k$ and preset homing):** $\mathbf{P}_k$ has $(k+1)2^k$ states and $(k+1)2^{k+1}-2$ transitions, is initially connected, single-input, output-complete, observable, and acyclic, with every root-to-deadlock trace of exact length $2k$. Tracing $(g, y_1)\cdots(g, y_k)$ yields $A_y = \{z_0,\dots,z_k\} \cup \{\mathrm{uv}_{y_j,j,0} : 1 \le j \le k\}$ (all $j=1,\dots,k$, including $j=k$), and $(y_1, o_1)\cdots(y_k, o_k)$ takes every element of $A_y$ to $z_0$. Preset word $g^k 0^{k+1}$ sends every $A_y$ to $\{z_0, z_1\}$ after $0^k$ and to $\{z_0\}$ after one more $0$. With $\phi(p_{1,0}) = 2k$, Corollary 2 proves exact minimum height $2k$.
- **Section 4.1 (forced Phase 1):** Induction on $t \in \{0,\dots,k\}$ exact; $\phi(s_j(y)) = 2k - t$ in all three branches; for $t < k$, $s_1(y)$ is $p_{1,0}$ ($t=0$) or $\mathrm{pre}_{y_1,1,k-t}$ ($1 \le t < k$), both self-looping on $(0,0),(1,0),(c,0)$ alongside $z_0$, so any $i \ne g$ contradicts Corollary 2 on the $(i,0)$-successor (height $\le 2k-t-1 < 2k-t$). Note that the sub-test-case rooted at $q_y$ homes $A_y$ under both weak and strong definitions.
- **Section 4.2 (pairwise distinctness of $q_y$):** If $q_y = q_{y'}$ with $y_j \ne y'_j$, following output `0` from $q_y$ gives $\gamma = (i_1,0)\cdots(i_\ell,0)$ with $0 \le \ell \le k$ and $\delta(B_0, \gamma) \subseteq \{z_0\}$ for $B_0 = \{\mathrm{uv}_{0,j,0}, \mathrm{uv}_{1,j,0}\}$. Inequality ($*$) $\max_{s \in T_m} \phi(s) \le \ell - m \le k - m$ rules out $i_m = c$ (keeps $k-m+1$), $i_m = g$ (jumps to $k$), $\ell \le j-1$ (leaves $k-\ell \ge 1$), and $i_j \in \{0,1\}$ (choosing $b = 1 - i_j$ reaches $z_{k-j+1}$ with $\phi = k-j+1 > k-j$). Thus the $2^k$ states $q_y$ are pairwise distinct and non-deadlock ($z_0, \mathrm{uv}_{y_1,1,0} \in A_y$), each with $|O|=2$ outgoing transitions, yielding $|P| \ge 2^k$ and $|h_P| \ge 2^{k+1}$ for any acyclic DAG homing test case of height $2k$.

## 4. Clean-Room & `verify.py` Audit

- **Clean-room script** (`scratch/check_kushik15.py`, written and run before reading `verify.py`): verified $k = 1..5$ (state count, completeness, observability, reducedness, Lemma 1, $\mathbf{P}_k$ axioms, all $2^{2k}$ root-to-deadlock traces homing to $\{z_0\}$), preset homing $g^k 0^{k+1}$ for $k = 1..3$, exact minimax height $= 2k$ for $k = 1, 2$, and pairwise $A_y \cup A_{y'}$ unhomability in $\le k$ steps via output-`0` DFS for $k = 1..3$. Output (exit `0`):
  - `K=1_OK n=5 p_states=4 p_trans=6 traces=4`
  - `K=2_OK n=14 p_states=12 p_trans=22 traces=16`
  - `K=3_OK n=28 p_states=32 p_trans=62 traces=64`
  - `K=4_OK n=47 p_states=80 p_trans=158 traces=256`
  - `K=5_OK n=71 p_states=192 p_trans=382 traces=1024`
  - `CLEAN_ROOM_KUSHIK15_OK`
- **Finder `verify.py` (419 lines):** read in full; `min_height_memo` pruning (`m0 == mask or m1 == mask`, bound-capped memoization) is sound for minimum-height homing.
  - External AST audit: `IMPORTS: ['ast', 'pathlib', 'sys']`, `EXT_AST_HITS: [(11, 'import sys'), (64, 'call divmod')]` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Mod`/`Pow`/`pow`/`round`/`eval`/`exec`/`compile`/`__import__`).
  - Execution (`.venv/bin/python -B -W error -u targets/kushik-1504.02444-shortest-homing-mem/verify.py`): exit `0`, printing `AST_SELF_AUDIT=PASS`, `VERIFIED_K=1..6` (`exact_min_h=2k` for `k=1,2`, `proved_2k` for `k=3..6`), `ALL_CHECKS_PASSED`.

## 5. Minor Non-Blocking Nits

1. `TARGET.md:34`: quote writes `"concatenation"` while VoR p. 77 prints `"concatenatian"` (recommend `"concatenatian [sic]"`).
2. `TARGET.md:3`: extra YAML field `outcome: disproved` (harmless; `status: candidate` is bare).
3. `verify.py:11,64`: unused `import sys` and builtin `divmod` inside `idiv` (zero `/`/`//`/`**`/`pow`).
