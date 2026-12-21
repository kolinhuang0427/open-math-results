# Independent Check Report — `lokshtanov-1502.04803-shortest-tj-sparse` (`check-2`)

- **Timestamp (UTC):** `2026-12-21T04:51:14Z`
- **Verdict:** **PASS**
- **Target:** `targets/lokshtanov-1502.04803-shortest-tj-sparse/`
- **Primary Sources:**
  - `arXiv:1502.04803v1` (`[cs.CC; cs.DS]`, *IPEC 2015* `doi:10.4230/LIPIcs.IPEC.2015.282` / *JCSS* 95:122–131, 2018 `doi:10.1016/j.jcss.2018.02.004`; `tools/.arxiv_cache/eprint/1502.04803/bergen-is-recon.tex` L247–272, L317–320, L367–420)
  - `arXiv:2209.05145v1` (`intro.tex` Table 1, L137 `TJO(k)` & L141 `TJO(k+\ell)`)
  - `arXiv:1706.09608` (`tokenjumpingknn_arxiv2.tex` L116)

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

- **Verbatim match:** `TARGET.md` L20 matches `bergen-is-recon.tex` L317–320 verbatim (adapting `ISR` results to find shortest reconfiguration sequences on bounded-degeneracy and nowhere-dense graphs).
- **Metadata:** `abs/1502.04803.html` confirms `v1`, no `Comments:` field, clean. `ISR` = $R_{\mathrm{is}}(G, k-1, k)$ definition matches L247–272; `def:nowhere-dense` matches L377–380; `prop:degenerate-average` matches L403–406.
- **Downstream citations verified:** `2209.05145v1/intro.tex` L137 (`TJO` by $k$: all 3 columns `Open`), L141 (`TJO` by $k+\ell$: `Biclique free` is `Open`); `1706.09608/tokenjumpingknn_arxiv2.tex` L116 (uniform `FPT` in $k+\ell$ for $K_{\ell,\ell}$-free graphs, where $\ell$ is the biclique size!).
- **L15 compliance:** **PASS** — full exact affirmative settlement (**`FPT`**, outputting an explicit shortest sequence): $f_{\mathrm{bic}}(k, t)(n+m)$ on $K_{t,t}$-free (hence all effectively nowhere-dense classes) and $f_{\mathrm{deg}}(k, d)n$ linear time on $d$-degenerate graphs (also uniformly `FPT` in $k+t$ and $k+d$).
- **Minor non-blocking editorial nits:**
  - `PROOF.md` L17 conflates the symbol $\ell$ across `2209.05145` L141 ($\ell =$ sequence length, settled via $L \le \min(\ell, L_{\max}-1)$) and `1706.09608` L116 ($\ell =$ biclique size $K_{\ell,\ell}$, settled by uniform `FPT` in $k+t$ with $t=\ell$); both results hold as claimed.
  - `PROOF.md` L11–12 says `"$O(k)$ time"` for base cases $t=1, d_G=0, k=1$ (detecting $d_G=0$ or set-diffing unsorted $I_s, I_t$ takes $O(n+m)$ / $O(n)$ if not pre-given, all subsumed by $f \cdot (n+m)$ / $f \cdot n$).
  - `verify.py` L1 docstring says `"solution draft"`; random test L602–623 had `tj_no=0` (pinned unreachability is separately verified in `reentry`).

## 2. Independent Line-by-Line Proof Review

- **Step 1 (`ISR` $\leftrightarrow$ `TJ`):** Exact ($\mathrm{dist}_{R_{\mathrm{is}}(G, k-1, k)} = 2\,\mathrm{dist}_{TJ}$); parity, $u_r \neq v_r$ on shortest sequences, and trivial base cases ($I_s=I_t, k=1, t=1, d=0$) are airtight.
- **Step 2 (Lemma 1 & Theorem 1, $O_{k,t}(1)$ diameter bound):**
  - Base case $k=1$: $K_{|\mathcal{F}|}$ gives $\le 2t-1$ ($K_{t,t}$-free) and $\le d+1$ ($d$-degenerate).
  - Inductive step $k \ge 2$: inclusion-maximal pairwise-disjoint $\mathcal{F}_0 = \{S_1,\dots,S_r\}$, $U = \bigcup S_j$ ($|U|=kr$), $\binom{r}{2}$ pairwise distinct edges in $G[U]$.
  - $d$-degenerate: $r(r-1)/2 \le dkr \implies r \le 2dk+1$.
  - $K_{t,t}$-free ($t \ge 2$): double-counting $(v, T)$ + convexity of $\phi(x)$ (checked: continuous, $\phi'_-(t-1)=0 < 1/t=\phi'_+(t-1)$, $\phi''(x)\ge 0$ for $x>t-1$, exact at integers $\ge 0$) + Jensen + contradiction for $r > R(k,t) = (t-1)4^t k^{2t-1}$ (checked $R(k,t)\ge 32tk > 2kt$, $r-1\ge r/2$, $\bar{d}-j\ge \bar{d}/2$).
  - Pigeonhole: every $S\in\mathcal{F}$ hits $U$, removing $v$ keeps $(S\setminus\{v\})\cup(S'\setminus\{v\})$ non-independent (no edge of $G[S\cup S']$ hits $v$).
  - Theorem 1: sampling $J_{a(k+1)}$ gives pairwise non-independent family (if independent, direct jump takes $s \le k < k+1$ steps, contradicting shortest), so $L \le (k+1)T - 1$. **100% airtight.**
- **Step 3 (Theorem 2, `Pattern-NonEdge` via Heavy-Vertex Branching):**
  - Claim on $|H_i|$ holds even when $H_i \cap C_i \neq \emptyset$ (ordered pairs count each edge $\le 2$ times for $d$-deg; simplicity guarantees $u \notin T$ for $K_{t,t}$-free).
  - Subcase 2a and Subcase 2b correctness + non-emptiness of $w_i$ choices checked: $q(q-1)+(q-1)(|C_i|-1) = (q-1)|C_i|+(q-1)^2 < q|C_i|$ since $|C_i| > q^2-q > (q-1)^2$.
  - Handles $N_{\mathcal{N}}(i)=\emptyset$ cleanly ($H_i=\emptyset$, $|C_i|>q^2-q\ge q-1$).
  - Running time $S(q)\le (q+1)\prod_{s=2}^q b(s)$, $O(qn+m)$ per child, $m\le dn$ in $d$-degenerate case. **100% airtight.**
- **Step 4 (Template Enumeration & Nowhere-Dense Corollary):**
  - Handles arbitrary re-entry of both fixed vertices $F_{\mathrm{all}}$ and variable symbols $w_a$.
  - Soundness, completeness, optimality, template count $\le (k(2k+L))^L$, and $K_{t,t} \to K_t$ $1$-shallow minor ($B_i=\{a_i,b_i\}$ radius 1, edges $a_ib_j$) all verified exact. **100% airtight.**

## 3. Independent Clean-Room Verification (before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1502_04803.py` (zero float, zero `/`).
- Command: `.venv/bin/python -B -W error -u .../cleanroom_1502_04803.py` -> **exit 0, `CLEANROOM_PASS`**.
- Output:
  - `[OK] Lemma 1 & Theorem 2 exact integer inequalities PASS`
  - `[OK] Pattern-NonEdge HV vs brute force PASS (Case 2 hit 100/100 trials + K_22-free)`
  - `[OK] End-to-end Shortest-TJ template vs exact ISR BFS PASS (30 random graphs + 7-vtx re-entry witness L=5)`

## 4. Author `verify.py` Audit & Execution

- **AST & logic audit:** `floats: [] divs: []` (zero float, zero `/`, zero `//`; self-verifies AST hygiene inside `main()`). Non-tautological: independently verifies discrete Jensen & KST inequalities, $1$-shallow minor certificate, forced Case-2 Heavy-Vertex branching vs brute force (incl. `n=30` trees), and end-to-end Shortest-`TJ` template solver vs direct `R_IS(G, k-1, k)` BFS + explicit 7-vertex 2-degenerate re-entry witness (`L_TJ=5, L_ISR=10`, unreachable when `x=0` stays pinned).
- **Command:** `.venv/bin/python -B -W error -u targets/lokshtanov-1502.04803-shortest-tj-sparse/verify.py` -> **exit 0, `PASS`**.
- **Output:** `PASS (algebra=OK, shallow_minor=OK, fired_c2=165/300, large_trees_yes=150/150, tj_yes=50, tj_no=0, reentry=(7, 2, 3, 5, None, 0))`
