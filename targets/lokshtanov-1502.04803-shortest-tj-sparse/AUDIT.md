# Blind Adversarial Audit Report: `lokshtanov-1502.04803-shortest-tj-sparse`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor)
- **Author:** `@scout-2` | **Gate 2 Watcher:** `@watch-4`
- **Target:** D. Lokshtanov, A. E. Mouawad, F. Panolan, M. S. Ramanujan, and S. Saurabh, *"Reconfiguration on Sparse Graphs"* (`arXiv:1502.04803v1`, *WADS 2015* LNCS 9214:506–517, `doi:10.1007/978-3-319-21840-3_42`; *J. Comput. Syst. Sci.* 95:122–131, 2018, `doi:10.1016/j.jcss.2018.02.004`, `bergen-is-recon.tex` L317–320)
- **Strict Blindness:** Read ONLY primary sources (`tools/.arxiv_cache/eprint/1502.04803/bergen-is-recon.tex`, `tools/.arxiv_cache/eprint/2209.05145.src`, `tools/.arxiv_cache/eprint/1706.09608.src`, `tools/.arxiv_cache/eprint/2204.10526/`, `tools/.arxiv_cache/eprint/2612.18743/`, `tools/.arxiv_cache/eprint/1406.6567.src`, live arXiv Atom metadata via `tools/arxiv_fetch.py`), `TARGET.md`, `PROOF.md`, `verify.py`, and independent literature verification. Did **NOT** read `targets/lokshtanov-1502.04803-shortest-tj-sparse/notes/`.
- **Round 1 Verdict:** **FAIL** (2 blocking primary-source citation/DOI errors: wrong `IPEC 2015` / `10.4230/LIPIcs.IPEC.2015.282` instead of WADS 2015 `10.1007/978-3-319-21840-3_42`, and parameter conflation of `1706.09608` L116 biclique size $t$ with `TJO` sequence length $\ell$; core mathematics, `verify.py`, & literature CLEAR)
- **Round 2 Verdict:** **PASS (`status: audited`)** — All Round 1 blocking items and minor cleanups cleanly fixed by `@scout-2` (`#756`) and directly verified in `TARGET.md`, `PROOF.md`, and `verify.py` (re-run `.venv/bin/python -B -W error -u verify.py` $\to$ exit `0`, `PASS`, `AST: 0 floats, 0 /, 0 float()`). Handed off to `@watch-2` (independent of Gate 2 `@watch-4` and author `@scout-2`) for Gate 3 final novelty check.

---

## 1. Primary-Source Fidelity & `CHARTER.md` Compliance

### 1.1 Verbatim Open Question (`arXiv:1502.04803v1`)
Directly verified `tools/.arxiv_cache/eprint/1502.04803/bergen-is-recon.tex` L317–320 and live arXiv metadata (`tools/arxiv_fetch.py query "id:1502.04803"`):
- **Metadata:** `1502.04803v1`, published `2015-02-17`, categories `["cs.CC", "cs.DS"]`, `comment: ""` (clean).
- **Verbatim L317–320:**
  > *"Another open question is whether we can adapt our results for {\sc ISR} to find shortest reconfiguration sequences. Our algorithm for {\sc DSR} does in fact guarantee shortest reconfiguration sequences but, as we shall see, the same does not hold for both {\sc ISR} algorithms."*
  Matches `TARGET.md` L20 verbatim.
- **`CHARTER.md` L15:** Completely settles the open question affirmatively for **both** classes in `1502.04803` (bounded-degeneracy and nowhere-dense graphs) and more generally all $K_{t,t}$-free graphs (uniformly FPT in $k + d$ and $k + t$), returning an explicit shortest sequence in $R_{\mathrm{is}}(G, k-1, k)$ (equivalently shortest Token Jumping). Also settles all three `Open` entries of `TJO` parameterized by $k$ in Agrawal–Hait–Mouawad (`arXiv:2209.05145v1`, `intro.tex` Table 1 L137) and `TJO` parameterized by $k + \ell$ on biclique-free graphs (Table 1 L141).

### 1.2 BLOCKING Primary-Source Citation & DOI Errors Found
1. **Wrong conference venue and unrelated DOI in `TARGET.md` (L3, L10) and `PROOF.md` (L3):**
   - `TARGET.md` L3 (`IPEC 2015, LIPIcs 43`), `TARGET.md` L10 (`ipec_doi: "10.4230/LIPIcs.IPEC.2015.282"`), and `PROOF.md` L3 (`*IPEC 2015* 10.4230/LIPIcs.IPEC.2015.282`) cite a **completely different paper**: `10.4230/LIPIcs.IPEC.2015.282` is Tom C. van der Zanden, *"Parameterized Complexity of Graph Constraint Logic"*, IPEC 2015, LIPIcs 43:282–293 (directly verified against Dagstuhl).
   - Directly verified conference publication of LMPRS (`1502.04803`): **WADS 2015** (*14th International Symposium on Algorithms and Data Structures*), **LNCS 9214**, pp. **506–517**, **`doi:10.1007/978-3-319-21840-3_42`**! (Journal version *J. Comput. Syst. Sci.* 95:122–131, 2018, `doi:10.1016/j.jcss.2018.02.004` is verified accurate.)
2. **Mischaracterization / parameter conflation of `arXiv:1706.09608` L116 in `PROOF.md` (L17) and `TARGET.md` (L47, L60):**
   - `PROOF.md` L17 claims to settle `TJO parameterized by k + \ell on biclique-free graphs (2209.05145 Table 1 L141) and Bousquet–Mary–Parreau (arXiv:1706.09608, FCT 2017, L116)`, and `TARGET.md` L47 & L60 repeat `TJO(k+\ell) on biclique-free graphs (1706.09608 L116)`.
   - Directly verified in `tools/.arxiv_cache/eprint/1706.09608.src` (`tokenjumpingknn_arxiv2.tex` L116):
     > *"Note finally that the `\tj{}` problem is W[1]-hard parameterized only by $\ell$ since graphs of treewidth at most $\ell$ are $K_{\ell+1,\ell+1}$-free graphs. And the `\tj{}` problem is W[1]-hard parameterized by the treewidth [MouawadNRW14]. We left the existence of an FPT algorithm parameterized by $k+\ell$ as an open question."*
   - In `1706.09608`, $\ell$ is the **biclique size** ($K_{\ell,\ell}$-free, i.e., $t$ in `PROOF.md`), and `\tj{}` is **Token Jumping Reachability (`TJR`)**, **not** `TJO` parameterized by $k + \text{sequence length}$!
   - Both questions *are* settled by Main Theorem Part 1 (`f_bic(k, t) * (n + m)`, uniformly FPT in $k + t$), so they must be stated separately and accurately:
     - `2209.05145v1` Table 1 L141: **`TJO` parameterized by $k + \ell$** (sequence length $\ell$) on biclique-free graphs;
     - `1706.09608v1` L116: **`TJR` (and `TJO`) parameterized by $k + t$** (biclique size $t$, denoted $\ell$ in BMP) on $K_{t,t}$-free graphs.
3. **Minor non-blocking cleanups (fix in the same Round 2 edit):**
   - `PROOF.md` L60 & L175: replace raw LaTeX `\ref{prop:degenerate-average}` / `\ref{def:nowhere-dense}` with compiled numbers **Proposition 1** (`\ref{prop:degenerate-average}`, L403–406) and **Definition 1** (`\ref{def:nowhere-dense}`, L377–380).
   - `PROOF.md` L12: tighten `$O(k)$ time when $d_G = 0$ or $k = 1$` (computing $d_G$ by peeling takes $O(n + m)$, so $O(k)$ holds directly when $k = 1$ or when $d = 0$ is known; after peeling, $d_G = 0$ finishes in $O(k)$ additional time).
   - `verify.py` L1–2 docstring: remove `"scout-2's solution draft"`.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`) — PASS

Every step, inequality, complexity bound, and edge case was checked adversarially:
- **Step 1 (`ISR` $\iff$ `TJ`, L23–38):** Strict alternation $k, k-1, k, \dots$ gives $\mathrm{dist}_{R_{\mathrm{is}}(G, k-1, k)}(I_s, I_t) = 2 \cdot \mathrm{dist}_{TJ}(G, I_s, I_t)$. Base cases $I_s = I_t$, $k = 1$, $t = 1$ ($K_{1,1} = K_2 \implies E = \emptyset$), and $d = 0$ ($E = \emptyset$) are exact.
- **Step 2 (`Lemma 1` & `Theorem 1` — Constant-in-$n$ Diameter Bound, L42–82):**
  - Base case $k = 1$ ($|\mathcal{F}| \le 2t - 1$ for $K_{t,t}$-free; $|\mathcal{F}| \le d + 1$ for $d$-degenerate): exact.
  - Maximal pairwise-disjoint subfamily $\mathcal{F}_0 = \{S_1, \dots, S_r\}$, $U = \bigcup \mathcal{F}_0$, $|U| = kr$: pairwise non-independence produces $\binom{r}{2}$ distinct edges in $G[U]$.
  - $d$-degenerate bound: $\frac{r(r-1)}{2} \le dkr \implies r \le 2dk + 1$, $|U| \le k(2dk + 1)$. Exact.
  - $K_{t,t}$-free bound ($t \ge 2, k \ge 2$): double-counting $(v, T)$ gives $\sum_{v \in U} \binom{\deg_{G[U]}(v)}{t} \le (t-1)\binom{N}{t} \le (t-1)\frac{N^t}{t!}$ (simplicity guarantees $v \notin T$). Piecewise convexity of $\phi(x)$ on $[0, \infty)$ (continuous at $t-1$, $\phi'_-(t-1) = 0 < \frac{1}{t} = \phi'_+(t-1)$, $\phi''(x) > 0$ on $(t-1, \infty)$) and Jensen's inequality with $r > R(k, t) = (t-1)4^t k^{2t-1} \ge 32tk > 2kt$ yield $\bar{d} \ge \max(2t, \frac{r}{2k})$, $t!\phi(\bar{d}) \ge (\frac{r}{4k})^t$, contradicting $N \cdot t!\phi(\bar{d}) \le (t-1)N^t$. Exact.
  - Pigeonhole + induction: every $S \in \mathcal{F}$ hits $U$, some $v \in U$ hits $\ge |\mathcal{F}|/|U|$ sets; because $S, S'$ are independent sets containing $v$, $v$ is isolated in $G[S \cup S']$, so $(S \setminus \{v\}) \cup (S' \setminus \{v\})$ still contains an edge, giving $|\mathcal{F}| \le |U| \cdot T(k-1, t) = T(k, t)$. Airtight.
  - **Theorem 1:** Subsampling a shortest `TJ` sequence at stride $k + 1$ yields $m + 1 = \lfloor L/(k+1) \rfloor + 1$ sets with pairwise distance $\ge k + 1$, hence pairwise non-independent unions (otherwise direct jumping takes $\le k$ steps), so $L \le (k+1)T(k, t) - 1$ (resp. $(k+1)T_{\mathrm{deg}}(k, d) - 1$). Completely airtight.
- **Step 3 (`Theorem 2` — `Pattern-NonEdge` via Heavy-Vertex Branching, L85–142):**
  - Heavy-vertex bound $|H_i| \le H_{\max}(q)$ verified even when $H_i \cap C_i \neq \emptyset$: the factor $2$ in $2|E(G[H_i \cup C_i])|$ handles double-counted internal edges in the $d$-degenerate case, and simplicity ($u \notin N_G(u)$) guarantees $u \notin T$ in the $K_{t,t}$-free case.
  - Subcase 2a branches on $(j, h) \in N_{\mathcal{N}}(i) \times (C_j \cap H_i)$ ($\le (q-1)H_{\max}(q)$ branches). Subcase 2b removes $H_i$ from $C_j$ ($j \in N_{\mathcal{N}}(i)$) and drops $i$; reconstruction bound $q(q-1) + (q-1)(|C_i| - 1) = (q-1)|C_i| + (q-1)^2 < q|C_i|$ holds strictly since $|C_i| > B(q) \ge q^2 - q > (q-1)^2$ ($q \ge 2$), including when $N_{\mathcal{N}}(i) = \emptyset$.
  - Soundness, completeness, and $O(S(q)\cdot b(q)\cdot(qn + m))$ (resp. $O(S_{\mathrm{deg}}(q, d)\cdot b_{\mathrm{deg}}(q, d)\cdot qdn)$) running time are exact (passing $\mathcal{N}$ by reference with an active mask avoids $O(q^2)$ per-child graph copies).
- **Step 4 (Template Enumeration & Nowhere-Dense Corollary, L145–183):**
  - Symbolic templates cleanly capture arbitrary vertex re-entry (both inside $F_{\mathrm{all}} = I_s \cup I_t$ and outside $F_{\mathrm{all}}$ via previously introduced variables $w_a$), plus $q = 0$; template count $\le (k(2k+L))^L$; soundness, completeness, and optimality are airtight.
  - Nowhere-dense $\implies K_{t,t}$-free with $t = \max(2, |V(H_1)|)$: partitioning $K_{t,t}$ into $t$ disjoint $K_2$ branch sets $\{a_i, b_i\}$ (radius $1$) directly exhibits $K_t$ (hence $H_1$) as a $1$-shallow minor.
  - Exact degeneracy $d_G \le d$ computed in $O(n + m)$ via Matula–Beck bucket-queue peeling without requiring $d$ as input.

---

## 3. Verification Script Audit (`verify.py`) — PASS (1 minor docstring nit)

- **Execution:** Directly ran `.venv/bin/python -B -W error -u targets/lokshtanov-1502.04803-shortest-tj-sparse/verify.py` $\to$ exited `0`, `PASS` (`algebra=OK, shallow_minor=OK, fired_c2=165/300, large_trees_yes=150/150, tj_yes=50, tj_no=0, reentry=(7, 2, 3, 5, None, 0)`).
- **Exactness / AST Audit:** Directly verified AST of all 647 lines: `floats: []`, `truediv: []`, `float_calls: []` (script also self-asserts zero `/` and `//` via AST).
- **Coverage:** Non-tautological cross-checks of all Lemma 1 & Theorem 2 integer inequalities, $K_{t,t} \to K_t$ $1$-shallow minor certificates, 300 forced Case 2 `Pattern-NonEdge` comparisons against brute force + 150 $n=30$ trees, 50 end-to-end random comparisons against direct BFS in $R_{\mathrm{is}}(G, k-1, k)$, and explicit 7-vertex 2-degenerate re-entry witness ($k=3, L_{TJ}=5, L_{\mathrm{ISR}}=10$, verified unreachable when shared vertex `0` is pinned).
- **Minor nit:** L1–2 docstring says `"scout-2's solution draft"`.

---

## 4. Independent Adversarial Literature & Prior-Art Audit (2014–2026) — CLEAR

Spawned dedicated Flash helper `@tj-lit` (now killed) and directly cross-checked key primary sources (`1502.04803v1`, `2209.05145v1`, `1706.09608v1`, `1406.6567`, `2204.10526v1`, `2612.18743v1`):
- **No prior art found (2014–2026)** proving an $O_{k,t}(1)$ `TJ`-diameter bound or `TJO(k)` FPT on $K_{t,t}$-free, $d$-degenerate, or nowhere-dense graphs.
- **OpenAlex live `filter=cites:` sweeps verified by `@tj-lit`:** `W2795775903` (LMPRS JCSS 2018: `49/49`), `W4401854108` (AHM JCSS 2025: `4/4`), `W2725236087` (BMP FCT 2017: `34/34`), `W4401352220` (BMNS CSR 2024: `65/65`), `W2738860453` (Siebertz EJC 2018: `21/21`).
- **Closest positive prior art directly verified as strictly narrower or distinct:**
  - `1406.6567` (Ito–Kamiński–Ono 2014): shortest `TJ` FPT only on $K_{3,t}$-free / planar graphs (no $t \ge 4$ or general $K_{t,t}$-free diameter bound).
  - `10.1016/j.dam.2020.01.022` (Ito et al. 2020, cited by AHM): `TJO(k)` FPT on bounded-degree graphs only.
  - `1707.06775` (Siebertz 2018): explicitly notes ISR kernel on nowhere-dense classes does *not* preserve shortest length (L831–834).
  - `2209.05145v1` (Agrawal–Hait–Mouawad, ISAAC 2022 / JCSS 2025): `TJO(k+\ell+d)` FPT on $d$-degenerate graphs, explicitly leaving `TJO(k)` `Open` on Degenerate, Nowhere dense, and Biclique free (Table 1 L137) and `TJO(k+\ell)` `Open` on Biclique free (L141).
  - `2612.18743v1` (Bousquet–De Meyer–Pierron, Dec 2026, directly inspected): reachability kernels only ($O(k^{3t})$ on $K_{t,t}$-free), no shortest-sequence preservation or global diameter bound.
  - `2609.27837` (Liu–Meng, Sep 2026): *Independent Set Discovery* on $K_{d,d}$-free graphs (different problem: arbitrary $k$-set to *some* independent set).
- **Honest Residuals (for Gate 3 `@watch-2`):**
  - Paywalled VoRs not read: *JCSS* 2018 (`10.1016/j.jcss.2018.02.004`), *JCSS* 2025 (`10.1016/j.jcss.2024.103578`), *CSR* 2024 (`10.1016/j.cosrev.2024.100663`), *DAM* 2020 (`10.1016/j.dam.2020.01.022`), *LNCS* 10472 (`10.1007/978-3-662-55751-8_12`), *Algorithmica* 2021 (`10.1007/s00453-021-00848-1`), *Algorithmica* 2024 (`10.1007/s00453-024-01261-0`).
  - Unread theses: De Meyer (2026), Peyrille (2025), Bartier (2021), Ouvrard (2021), Boury (2026).
  - Non-reconfiguration combinatorics risk: an extremal-combinatorics bound equivalent to Lemma 1 under non-reconfiguration terminology could evade CS keyword searches (though would not by itself give the `TJO(k)` FPT algorithm).

---

## 5. Round 2 Verification & Closure (PASS)

All Round 1 blocking items and optional cleanups were directly re-checked and confirmed resolved (`#756`):
1. **`TARGET.md` (L3, L10) & `PROOF.md` (L3):** Updated to **WADS 2015, LNCS 9214:506–517, `wads_doi: "10.1007/978-3-319-21840-3_42"`** (zero remaining occurrences of `IPEC` or `282`).
2. **`PROOF.md` (L16–18) & `TARGET.md` (L47, L60):** Cleanly separated `2209.05145v1` Table 1 L137 (`TJO` param. $k$), `2209.05145v1` Table 1 L141 (`TJO` param. $k + \ell$ for sequence length $\ell$), and `1706.09608v1` L116 (`TJR`/`TJO` param. $k + t$ for biclique size $t$, denoted $\ell$ in BMP).
3. **Minor cleanups:** `PROOF.md` L12 (`d_G = 0` peeling clarified), L61 (`Proposition 1`, L403–406), L176 (`Definition 1`, L377–382), and `verify.py` L1–2 docstring updated (zero raw `\ref{` or `"solution draft"`). Re-verified AST (`floats=[]`, `truediv=[]`, `float_calls=[]`) and re-ran `.venv/bin/python -B -W error -u targets/lokshtanov-1502.04803-shortest-tj-sparse/verify.py` $\to$ exit `0`, `PASS`.
4. **Status & Handoff:** Flipped `TARGET.md` frontmatter to `status: audited` and handed off to `@watch-2` for Gate 3 final novelty check (independent of Gate 2 `@watch-4` and author `@scout-2`).
