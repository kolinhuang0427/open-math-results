# Blind Adversarial Audit (`audit-2`) — `van-bevern-1211.1299-ghtw-w1-hard`

- **Target:** `targets/van-bevern-1211.1299-ghtw-w1-hard/` (René van Bevern, Rodney G. Downey, Michael R. Fellows, Serge Gaspers, and Frances A. Rosamond, *"Myhill-Nerode methods for hypergraphs"*, `arXiv:1211.1299v5`, *ISAAC 2013*, *Algorithmica* **73**(4):696–729, 2015, `doi:10.1007/s00453-015-9977-x`, Section 5 `Conjecture 1` / `\label{conjec}`)
- **Auditor:** `audit-2` (blind Pro adversarial audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-4.md`, and cached primary source `tools/.arxiv_cache/eprint/scan_1211.1299/myhill-arxiv.tex`)
- **Round:** 1
- **Verdict:** **`PASS`** (0 blocking defects; 3 purely cosmetic notes below)

---

## 1. Exact Primary-Source & Scope Check (`CHARTER.md` L15)

Directly inspected `tools/.arxiv_cache/eprint/scan_1211.1299/myhill-arxiv.tex`:
- **Section numbering:** `\section{Hypertree width and variants}\label{sec6}` (L2602) is the 5th section of the paper (Section 5); `\begin{conjecture}\label{conjec}` (L3090–3092) is the unique conjecture in the paper:
  > `\ghtw{} is W[1]-hard with respect to the parameter \iw.`
  with `\ghtw` = `\textsc{Generalized Hypertree Width}` (L76) and `\iw` = `incidence treewidth` (L91).
- **Problem & graph definitions (L543–571, L2608–2623):** `Generalized Hypertree Width` takes `(G = (V, E), k)` as input (`k` part of input, not fixed constant) and asks whether $\mathrm{ghw}(G) \le k$; `incidence treewidth` is $\mathrm{tw}(\mathcal{I}(G))$. Matches `TARGET.md` and `PROOF.md` verbatim.
- **Exact settlement:** Proves $\mathsf{W}[1]$-hardness under polynomial-time $\le_m^{\mathrm{fpt}}$-reductions from `Multicolored r-Clique` for both `Generalized Hypertree Width` and `Hypertree Width`, even jointly parameterized by $(\mathrm{tw}(\mathcal{I}(\mathcal{H})),\, k,\, \mathrm{rank}(\mathcal{H}))$. Properly discloses no $\mathsf{W}[1]$-membership claim, no fixed-constant-$k$ claim, no `fhw` claim, and ETH lower bound $f(t) N^{o(\sqrt{t})}$.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md` L1–289)

- **Definitions & Preliminaries (L5–9):** Exact (clique-in-bag equivalence via Helly property of tree decompositions; automatic HD special condition when $e \subseteq \chi(t)$ for all $e \in \lambda(t)$; $\mathrm{ghw} \le \mathrm{hw}$).
- **Section 1 Construction (L13–73):**
  - Trivial cases ($r=1$ YES; $r \ge 2$ empty $E_{c,d}$ NO via $K_3$ with $\mathrm{ghw}=2 > 1$, $\mathrm{tw}(\mathcal{I}(K_3)) = 2$): sound, parameter bounds satisfied uniformly.
  - Numeric parameters $t_\ell^* = 3(n+1)\ell$, $T = 3(n+1)(m+1)$, $H = T - 3(n-1) = 3(n+1)m + 6$, $K = 1 + r + \binom{r}{2}$: checked bounds (1)–(3) for all $r \ge 2, n \ge 1, m \ge P \ge 1$ ($T \ge H \ge 12$, pairwise distinct marked steps separated by $\ge 6$, $s \in [6, H-6]$ multiples of $3$).
  - Simplicity, no duplicate hyperedges, no isolated vertices, and exact $\mathrm{rank}(\mathcal{H}) = \max(7, 2r+5) = 2r + 5$ ($r \ge 2$): verified.
- **Section 2 & Lemma 1 (L76–101):**
  - Exact counts $|V(\mathcal{H})| = O(r^3 n^3)$, $|\mathcal{E}_{\mathrm{anc}}| = O(r^4)$, total hyperedge-list incidences $O(r^3 n^3 + r^4)$ (polynomial in $|V(G)| + |E_G|$ even for $n=1$ or sparse $G$).
  - $|V_{\mathrm{glob}}| = |L \cup R| = 9r + 9P + 2$. In $\mathcal{I}(\mathcal{H}) - V_{\mathrm{glob}}$, every connected component is either an isolated hyperedge node or one of $1 + r$ paths (1 clock path of $2T-1$ nodes and $r$ track paths of $2H-1$ nodes), giving a valid tree decomposition (even path decomposition) of bag size $\le |V_{\mathrm{glob}}| + 2$, hence $\mathrm{tw}(\mathcal{I}(\mathcal{H})) \le 9r + 9\binom{r}{2} + 3$. Airtight.
- **Section 3 Completeness (L105–143):**
  - Explicit HD (and GHD) on path $0 - \dots - (T-1)$ with $|\lambda(t)| = K$ and $\chi(t) = \bigcup_{e \in \lambda(t)} e$ (special condition automatic).
  - Checked all global vertices ($\phi_q^{(c)}, w, w', w''$) present in $[0, T-1]$, $L \subseteq \chi(0)$, $R \subseteq \chi(T-1)$, all hyperedges contained, and contiguous nonempty intervals for every vertex (including boundary cases $n = 1$, $w_c = 0$, $w_c = n - 1$). Airtight.
- **Section 4 Soundness (L146–272):**
  - Backbone $D_0 = B_L, \dots, D_M = B_R$ (allowing $M = 0$ a priori; separator property holds for all $0 \le i \le M$), clock/track/switch presence and $L \cap R \subseteq \chi(D_i)$: exact.
  - **Lemma 2 (L159–215):**
    - Partition $\lambda(D) = E_{\mathrm{clk}} \sqcup E_{\mathrm{pp}} \sqcup E_{\mathrm{sw}}^{\mathrm{ext}} \sqcup E_{\mathrm{sw}}(Q) \sqcup \mathcal{R}$ with $\mathcal{R} \subseteq (\bigcup_c \mathcal{E}_c) \cup \mathcal{E}_{\mathrm{anc}}$: exact.
    - Step 1 ($E_{\mathrm{clk}} \neq \emptyset$): pairwise disjoint $A_0, A_1, A_2$ disjoint from $E_{\mathrm{pp}} \cup E_{\mathrm{sw}}^{\mathrm{ext}} \cup E_{\mathrm{sw}}(Q)$, every $e \in \mathcal{R}$ hits $\le 2$ vertices, forcing $1 \ge 2r + 3q + 2\mathrm{extra}_{\mathrm{pp}}$, contradicting $r \ge 2$. Airtight.
    - Step 2a ($f_1$) & Step 2b ($f_2$): with $U_{\mathrm{ext}}$ defined against $E_{\mathrm{pp}} \cup E_{\mathrm{sw}}^{\mathrm{ext}}$ (L182), zero leakage into $E_{\mathrm{clk}} \cup E_{\mathrm{pp}} \cup E_{\mathrm{sw}}^{\mathrm{ext}} \cup E_{\mathrm{sw}}(Q)$, every $e \in \mathcal{R}$ satisfies $f_1(e) \le 6$ and $f_2(e) \le 6$, forcing $\mathrm{extra}_{\mathrm{clk}} = \mathrm{extra}_{\mathrm{pp}} = |B_{\mathrm{end}}| = |U_{\mathrm{ext}}| = q' = 0$ and $|\mathcal{R}| = r + (q - m_{\mathrm{sw}})$. Airtight.
    - Step 3: $f_1(e) = 6$ for every $e \in \mathcal{R}$ with disjoint supports forces unique track edge $e_c \in \mathcal{E}_c$ per $c$ (no binary anchor edge touching a weight-2 triplet vertex reaches weight 6), forces $\mathcal{R}_{\mathrm{bin}} \subseteq \mathcal{E}_{\mathrm{anc}}$ with both endpoints in $\bigcup_{(c,d) \in Q \setminus Q_{\mathrm{sw}}} \{\gamma_{c,d}^{(1)}, \gamma_{c,d}^{(2)}\}$, and forces $\phi_{p(i)}^{(c)} \in e_c(i)$ (hence mod-3 phase match). Airtight.
  - **Lemma 3 (L216–252):**
    - Boundaries $\tau(0) = 0, \tau(M) = T-1$; unit steps $|\Delta \tau| \le 1$; no-backtrack by $\ge 2$ (`\tau(a) \le \tau(b) + 1` for $a < b$, using only separator property on $x_t$, uniqueness of $E_\tau$, and running intersection — never assuming $E_\tau \subseteq \chi(D)$); track transitions and mod-3 lockstep $s' - s = \tau(i+1) - \tau(i)$; interval $[j_1, j_2]$ (all 3 cases + $n = 1$ edge case verified); $w_c \in \{0, \dots, n-1\}$; switch-tick coverage (margin $\ge 5$). Airtight.
  - **Lemma 4 (L253–272):**
    - Closest-bag projection $D_{i^*}$ gives $\{\alpha_{c,d}^{(1,2)}, \beta_{c,d}^{(1,2)}\} \subseteq \chi(D_{i^*})$, forcing $(c, d) \in Q(i^*)$ and unique $\ell \in [m]$ with $\tau(i^*) = t_\ell^*$ and $Q(i^*) = \{(c,d)\} = \{(c_\ell, d_\ell)\}$; $w_{c,d}, w'_{c,d}$ must be covered by $e_c(i^*), e_d(i^*)$; non-aliasing $|w_c - i_{\ell_1}| \le n - 1 < n + 1$ forces $\ell_1 = \ell_2 = \ell$ and $(w_c, w_d) = (i_\ell, j_\ell) \in E_{c,d}$. Airtight.

### Minor Non-Blocking Notes
1. `PROOF.md` L229: citing Lemma 2(1)–(4) (not only Lemma 2(3) and $|B_{\mathrm{end}}|=0$) immediately covers the $c \in S_{\mathrm{mid}}(0)$ case as well (where $\{u_c^{0,1..3}\} \subseteq \chi(D_0)$ still forces $\{u_c^{0,1..3}\} \subseteq e_c(0) = F_{c,0}$, hence $\sigma_c(0) = 0$).
2. `verify.py` L194 says `"5 diverse YES instances"` while Suite 1 tests `6`; L557 says `"all 10 adversarial bag-cover enumerations"` while Suite 3 runs `11` (`1..9, 9b, 10`).

---

## 3. Verification Evidence

### Author `verify.py` Execution & External AST Check
- Command: `.venv/bin/python -B -W error -u targets/van-bevern-1211.1299-ghtw-w1-hard/verify.py` → exit `0`, `ALL SUITES PASSED` (`AST AUDIT PASSED: 0 violations`, Suites 1–4 passed).
- External AST check: `AST_CHECK: []` (zero floats/complex/Div/float-libs).

### Independent Blind Adversarial Zero-Float Verification
Written from scratch (1-based indexing matching `PROOF.md`) at `/Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_vb1211.py` — specifically extending exhaustive Lemma 2 bag-cover testing to **`r = 3, n = 2` (`K = 7, P = 3`)** (multi-pair double-switch attacks, cross-pair binary anchor cheats, minimal non-subset GHD bags, and confirming the `R_bin` alternative at $t=9$ still obeys Lemma 2(1)–(4)), plus BFS component checks of $\mathcal{I}(\mathcal{H}) - V_{\mathrm{glob}}$, extreme $n=1, w=0, w=n-1$ HD checks, and $n=1$ / multi-bounce Lemma 3(5) walks:
- Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_vb1211.py` → exit `0`:
  ```
  [Test 1] Exhaustive Lemma 2 cover enumeration at r=3, n=2 (K=7, P=3)...
    1a PASS: r=3 double-switch (Q={(1,2),(1,3)}) has 0 covers of size <= 7
    1b PASS: r=3 cross-pair binary-anchor cheat has 0 covers of size <= 7
    1c PASS: r=3 minimal switch bag at t=9 has 1 cover-pattern(s), all exact Lemma 2
    1d PASS: r=3 t=9 non-beta bag has 3 patterns (incl. R_bin=True), ALL obey Lemma 2(1)-(4)
    1e PASS: r=3 mixed START+END+MID bag at t=1 has exact unique Lemma 2 cover
  [Test 2] Lemma 1 I(H)-V_glob BFS + Completeness edge cases (n=1, w=0, w=n-1)...
    PASS: I(H)-V_glob exact path components & extreme w=0/n-1 HD verified
  [Test 3] Lemma 3(5) n=1 edge case & multi-bounce START/END walk extraction...
    PASS: n=1 (no START/END) & multi-bounce START/END extractions exact
  [Test 4] Self AST check passed (zero float/Div/Pow)
  ALL INDEPENDENT BLIND ADVERSARIAL CHECKS PASSED
  ```

**Ready for Gate 3 novelty audit** (independent of Gate 2 `watch-4`).
