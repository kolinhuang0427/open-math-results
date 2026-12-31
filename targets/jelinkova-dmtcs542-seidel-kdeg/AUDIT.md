# Blind Adversarial Pro Audit: `jelinkova-dmtcs542-seidel-kdeg`

> **Pre-promotion addendum (`2026-12-30`):** `PROOF.md` promotes only the blind-Pro-audited `PASS` core (`Theorem 1 + Corollary 1 + Theorem 3`), removes the erroneous `arXiv:2612.10659v1` citation flagged in §2, and writes `O((k + 1)n + m)` in `Theorem 3`; `Theorem 2` and `Theorem 4` remain archived in `notes/`.


- **Auditor:** `audit-1` (strictly blind Pro pass)
- **Date:** `2026-12-30`
- **Audited Files:**
  - [`pro-attempt-audit-2-20261230.md`](file:///Users/kolin/Documents/open-math/targets/jelinkova-dmtcs542-seidel-kdeg/notes/pro-attempt-audit-2-20261230.md)
  - [`verify_audit2.py`](file:///Users/kolin/Documents/open-math/targets/jelinkova-dmtcs542-seidel-kdeg/notes/verify_audit2.py)
- **Independent Probe:** [`audit1_probe.py`](file:///Users/kolin/Documents/open-math/targets/jelinkova-dmtcs542-seidel-kdeg/notes/audit1_probe.py) (`RC=0`, `AST_ZERO_FLOAT_OK`)

## Verdicts Summary

| Component | Verdict | Summary |
|---|---|---|
| **Primary Source & Prior Art** | **CLEAR (1 bib error to fix)** | 0 prior resolutions found (`S2 17/17`, `CR 1`, `OCv2 0`, `OA W1576667471` `2026:4` holds for OA reset). **Caught erroneous citation in §2:** `arXiv:2612.10659v1` is actually an astro-ph paper (*Survival of Binary Black Hole Minidisks...*), NOT *"Ganz, Recognizing Bounded Perturbations of Sparse Graphs"* — must remove/correct before promotion. |
| **Theorem 1 + Corollary 1 (NP-c on split graphs + ETH)** | **`PASS`** | Claim 1.1 (balanced split + $K_{r,r}$ obstruction for arbitrary $S \cap W$), both directions, split-graph structure, and ETH Corollary 1 are completely airtight. |
| **Theorem 2 (General-graph $O(k^{k+4} 8^{k+2} n^{\max(3, \lfloor (k+3)/2 \rfloor)})$)** | **`FAIL` (1-line fixable proof defect)** | Lemmas 2.1–2.2, correctness, and the final big-$O$ bound are **true**, **but** the running-time proof asserts a **false** recursion-depth bound ($\le \lfloor k/2 \rfloor + 1$) and leaf bound ($\le (64k^2)^{\lfloor k/2 \rfloor + 1}$): Step 3 lacks the guard $r' \ge \lceil k/2 \rceil$, so it executes up to depth $k$ (witnessed explicitly on $\{v_0\} \sqcup 3K_7$ at $k = 3$ and producing $\sim 10^{12} \gg 1024^3$ leaves at $k = 4, n = |K| = 1000$). Exact 1-line fix given below. |
| **Theorem 3 (Split-graph kernel + linear FPT)** | **`PASS`** | Lemma 3.1 (False-Twin Reduction) and Theorem 3 kernel/FPT proof are completely airtight (minor nit: write $O((k+1)n + m)$ so $k = 0$ is formally covered). |
| **Theorem 4a (Component-Deletion Theorem)** | **`PASS`** | Every inequality and peeling-prefix preservation step is completely airtight. |
| **Theorem 4b (Bounded-degree log-exponent algorithm)** | **`FAIL` (1-line fixable recurrence + $M=0$ defect)** | Algorithm correctness, Case 1/Case 2 branching, and the asymptotic runtime for $k + \Delta \ge 1$ are **true**, **but** the recurrence proof drops the `+ 1` for the current root node ($T(r') \le 2M \cdot T(r'-1)$ instead of $1 + 2M \cdot T(r'-1)$, so the stated exact induction formula does not close as written), and the edge case $M = k + \Delta = 0$ makes the stated runtime $0$ / $0 \log 0$. Exact 1-line fix given below. |

---

## 1. Primary-Source & Scope Verification

Downloaded and inspected *DMTCS* **13**(2):19–42 (2011, `doi:10.46298/dmtcs.542`) directly from `https://dmtcs.episciences.org/542/pdf`:
- **§7 Open Problems (p. 40 / PDF p. 22) verbatim:**
  > "**Switching to a $k$-degenerated graph** An $O(n^{k+3})$-time algorithm for this problem follows from the results of Ehrenfeucht et al. [EHHR00a]. If $k$ is a part of the input, no polynomial time algorithm is known. The problem is also not known to be NP-complete. Fixed-parameter tractability would be a good alternative."
- **§1 Introduction (p. 20 / PDF p. 2):** confirms fixed-$k$ $O(n^{k+3})$ via [EHHR00a] and states fixed-parameter complexity parameterized by $k$ is open.
- **§2.2 Definition 2.2 (p. 21 / PDF p. 3):** $S(G, A) = (V_G, E_G \triangle \{xy : x \in A, y \in V_G \setminus A\})$, matching $G \triangleleft S$ verbatim.
- **Scope match:** Theorem 1 completely resolves the classical complexity question ("no polynomial time algorithm is known. The problem is also not known to be NP-complete"), strengthening it to split graphs and ETH (Corollary 1). The draft explicitly and honestly discloses in §1 that general-graph `FPT` vs. `W[1]`-hardness remains open, while delivering split-graph linear-time `FPT` + kernel (Theorem 3), general-graph exponent halving (Theorem 2), and bounded-degree logarithmic-exponent `XP` (Theorem 4b).

---

## 2. Independent Prior-Art Audit

- **Direct API & database checks:**
  - OpenAlex single-work `W1576667471`: `cited_by_count = 19`, `counts_by_year = [{2026: 4}, {2024: 1}, {2023: 1}, ...]`. (`filter=cites:` skipped per `429` budget; 1 of the 4 OA 2026 citers is not in S2 and remains an OA-reset residual.)
  - CrossRef (`10.46298/dmtcs.542`): `is-referenced-by-count = 1`.
  - OpenCitations v2: `0`.
  - Semantic Scholar (`DOI:10.46298/dmtcs.542/citations`): retrieved **all `17/17`** citing papers (`next: None`), including all 3 2026 citers (`2612.42550` dynamic Seidel switching on antiregular graphs, `2612.27647` dynamic Seidel switching modular rules, `2612.23172` quantum circuits), `2403.04263` (Antony et al., MFCS 2024 — hereditary $H$-free & minor-closed switching classes, not $k$-degenerate), `1804.10920` / *Algorithmica* 2020 (Fomin et al. — subgraph complementation, not Seidel switching, `XP` for $d$-degenerate), `2001.06867` (Crespelle et al. CSR 2023 edge-modification survey), `1910.01099` (Foucaud et al. signed/edge-colored homomorphisms), `1603.00254` (Jelínek–Jelínková–Kratochvíl — `SWITCH-FEW-EDGES`), `1408.4900` (Lindzey — speeding up graph algorithms via switching classes), and earlier papers.
  - Also inspected `1709.09985v3` (Gajarský–Král', *Recovering sparse graphs*) directly via `tools/arxiv_fetch.py`: recovers $d$-degenerate graphs up to $f(d, k)$ exceptional vertices, does not decide exact Seidel switching to $k$-degenerate graphs.
  - `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, arXiv queries, and `search_web`: `0` prior resolutions of `SWITCH-k-DEGENERATE`.
- **Concrete Bibliographic Defect Caught in Draft §2:**
  - The draft cites *"Ganz, Recognizing Bounded Perturbations of Sparse Graphs (`arXiv:2612.10659v1`, Dec 28, 2026)"* as "inspected directly via `tools/arxiv_fetch.py`."
  - Independent verification via `.venv/bin/python tools/arxiv_fetch.py abs 2612.10659` shows `arXiv:2612.10659` is actually *"Survival of Binary Black Hole Minidisks During Late Inspiral: Spiral Wave Driven Accretion and Tidal Expulsion"* (`astro-ph`), and searches for `"Recognizing Bounded Perturbations of Sparse Graphs"` on arXiv and web return zero matching papers (`2512.10659` is also unrelated: *"DCFO: Density-Based Counterfactuals for Outliers"*).
  - **Action required before promotion:** remove or correct this erroneous citation in §2 / `PROOF.md`.

---

## 3. Line-by-Line Mathematical Audit

### 3.1 Theorem 1 & Corollary 1 — **`PASS`**
- **NP membership:** Computing $G \triangleleft S$ and Matula–Beck greedy peeling runs in $O(|V|^2)$ time. Valid.
- **Construction & split-graph structure:** For $n \ge 1$ variables and $m \ge 0$ simplified clauses ($s_j \in \{1, 2, 3\}$ literals of pairwise distinct variables), $r = n + 3$, $k = r - 1 = n + 2$, $q = 2r - 1 = 2n + 5$. Clique $X$ has $2r = 2n + 6$ pairwise distinct vertices ($T_0, T_1, T_2, D_0, D_1, D_2, x_1, \bar{x}_1, \dots, x_n, \bar{x}_n$). Every $T \in \mathcal{F}$ has pairwise distinct vertices of size $2d$ with $d \in \{1, 2, 3\} < r$. Each block $W_T$ is an independent set of size $2r - 1$ joined completely to $T$ and to nothing else. Thus $G_\varphi$ is a simple split graph of size $2r + (2r - 1)(2 + n + m) = O(n(n + m))$.
- **Claim 1.1 (Balanced-Split Obstruction Lemma):**
  - Part (1): $H[X] = K_{|S_X|} \sqcup K_{|\bar{S}_X|}$ has no $K_{r+1}$, forcing $|S_X| = |\bar{S}_X| = r$. Airtight.
  - Part (2): Works for **arbitrary $S \cap W$** (even when $S$ splits $W_T$ or touches multiple blocks). By pigeonhole on $|W_T| = 2r - 1$, either $|W_T^-| \ge r$ (Case A) or $|W_T^+| \ge r$ (Case B). In Case A, $L = (S_X \setminus T) \cup (T \cap \bar{S}_X)$ has size $(r - d) + d = r$, $R = W_T^-$ has size $\ge r$, $L \cap R = \emptyset$, and every pair $(u, w) \in L \times R$ is an edge of $H$ (pairs with $u \in S_X \setminus T$ are non-edges across $S$; pairs with $u \in T \cap \bar{S}_X$ are edges both outside $S$). Extra edges inside $L$ or $R$ only increase degrees, so $\delta(H[L \cup R]) \ge r = k + 1$, contradiction. Case B is completely symmetric. Airtight.
- **($\Rightarrow$) & ($\Leftarrow$):**
  - ($\Rightarrow$): With $S = \{T_0, T_1, T_2\} \cup \{\text{true literals}\} \subseteq X$ ($|S| = r$, $S \cap W = \emptyset$), $W$ stays independent in $H$, and every $w \in W_T$ has $d_H(w) = r + 2d - 2|T \cap S| \le r - 2 < k$ (for all three block types, including $m = 0$ and $n = 1$). After peeling $W$, $H[X] = K_r \sqcup K_r$ has max degree $r - 1 = k$ and peels completely.
  - ($\Leftarrow$): W.l.o.g. $T_0 \in S_X$ by $S \leftrightarrow V \setminus S$ symmetry. $T^{(1)}, T^{(2)}$ force $T_1, T_2 \in S_X$; each $T^{\mathrm{var}}_i$ forces $|\{x_i, \bar{x}_i\} \cap S_X| \ge 1$; disjoint counting $r = |S_X| \ge 3 + n = r$ forces $|\{x_i, \bar{x}_i\} \cap S_X| = 1$ for every $i$ (and $D_0, D_1, D_2 \notin S_X$); each $T^{\mathrm{cl}}_j$ then forces at least one true literal in $C_j$. Airtight.
- **Corollary 1 (ETH):** Immediate from the Sparsification Lemma ($m = O(n) \implies N = O(n^2)$ and $k = n + 2 = \Theta(\sqrt{N})$). Airtight.
- **Minor optional polish:** Note explicitly that duplicate clauses are deduplicated (or $\mathcal{F}$ is a list/multiset of blocks).

### 3.2 Theorem 2 (General-Graph Exponent Halving) — **`FAIL` (1-line fixable proof defect)**
- **Lemma 2.1:** Airtight for all $n \ge 1$ (note $n = 0$ is trivially YES; worth stating $n \ge 1$ explicitly).
- **Lemma 2.2:** Re-derived every inequality from scratch.
  - Part (1): Airtight.
  - Part (2): $2r' - k + 1 \ge 1 \iff r' \ge \lceil k/2 \rceil$; $2k(N + r') \ge (k + 1 + 2r')(N - t) - 3E_{\mathrm{cross}}$ yields $3E_{\mathrm{cross}} \ge N - (5k^2 + k) \ge N - 6k^2 > \frac{3}{4}N$ for $N > 64k^2$ and $k \ge 1$; averaging gives $a \in A_{\mathrm{rem}}$ with $|N_{G'}(a) \cap (K \setminus B)| > \frac{N}{4k} - k > \frac{N}{8k}$, so $a \in H(K)$.
  - Size bound on $H(K)$: Correctly handles $X \cap Y \neq \emptyset$ because each edge of $G'[X \cup Y]$ contributes at most $2$ to $\sum_{u \in X} |N_{G'}(u) \cap Y|$, giving $|X|(\frac{N}{8k} - 4k) \le 4kN$ and $|X| < 64k^2$. Independently stress-tested in `audit1_probe.py` with **non-empty $B$** (`|B| = 1, r' = 2, k = 3, N > 576`), which `verify_audit2.py` had not tested. **Lemma 2.2 is 100% airtight.**
- **Concrete Proof Defect in Theorem 2 Running Time:**
  - The proof states: *"For fixed $(v_0, r)$, steps (3)–(4) execute at most $r - \lfloor (k - 1)/2 \rfloor \le \lfloor k/2 \rfloor + 1$ times along any root-to-leaf path, with branching factor $\le 64k^2$, producing at most $(64k^2)^{\lfloor k/2 \rfloor + 1} \le 8^{k+2} k^{k+2}$ leaves."*
  - **Refutation:** Step 3 (`If |K| <= 64k^2, branch on each a in K \ (B cup {v_0})`) has **no** guard requiring $r' \ge \lceil k/2 \rceil$. Consequently, whenever $|K| \le 64k^2$ persists at $r' \le \lfloor (k - 1)/2 \rfloor$, Step 3 keeps recursing all the way to $r' = 0$ (depth $r = k > \lfloor k/2 \rfloor + 1$).
    - Witnessed directly in `audit1_probe.py`: on the 22-vertex $6$-degenerate graph $G' = \{v_0\} \sqcup 3K_7$ ($k = 3, r = 3$), Step 3 reaches depth **$3 > 2 = \lfloor k/2 \rfloor + 1$**.
    - For $k = 4, r = 4, n = |K| = 1000 \le 64k^2 = 1024$, the recursion tree produces up to $\sim 10^{12}$ leaves, violating the claimed leaf bound $(64k^2)^3 = 1024^3 \approx 1.07 \times 10^9$ by nearly $1000\times$.
  - **Why the theorem's final big-$O$ bound still holds & exact 1-line fixes:**
    - **Fix A (1-line algorithm edit — cleanest):** Guard Step 3 by `r' >= ceil(k/2)` (equivalently move Step 5 to check `if r' <= floor((k - 1)/2)` *before* Step 3, regardless of $|K|$). Then steps (3)–(4) genuinely execute at most $\lfloor k/2 \rfloor + 1$ times and the entire written running-time proof becomes 100% verbatim true!
    - **Fix B (2-line proof edit keeping the algorithm unchanged):** Bound branching by $\le 64k^2$ on the first $\lfloor k/2 \rfloor + 1$ levels and by $|K \setminus (B \cup \{v_0\})| \le n$ on each extra Step-3 level $s \ge 1$; each extra level multiplies node count by $\le n$ while reducing the Step-5 budget $r'$ by $1$ (saving a factor $n$), so total work across all depths $j = 0, \dots, k$ still obeys $O(k^{k+4} 8^{k+2} n^{\max(3, \lfloor (k+3)/2 \rfloor)})$ (using $\sum_{s=0}^d n^s \le 2n^d$ for $n \ge 2$).
  - Also note the tiny edge case $n = 0$ (handle `if n == 0 or G is k-degenerate: return YES` before the `for v_0` loop, as `verify_audit2.py` already does).

### 3.3 Theorem 3 (Split-Graph Kernelization & Linear-Time FPT) — **`PASS`**
- **Lemma 3.1 (False-Twin Reduction):** Completely airtight for all $k \ge 0$ and arbitrary graphs (even non-split, verified directly against brute force on 75 non-split graphs in `audit1_probe.py`). Crucial steps verified: $H_1[W_T'] = K_{|W_T' \cap S_1|, |W_T' \setminus S_1|}$ avoids $K_{k+1, k+1}$, so w.l.o.g. $|Z| = |W_T' \setminus S_1| \ge k + 1$; setting $S = S_1$ gives $N_H(w^*) = N_{H_1}(u)$ for all $u \in Z$ with $w^* \notin S$ and $N_H(w^*) \cap Z = \emptyset$; the earliest $u^* \in Z$ in a $k$-degeneracy ordering of $H_1$ cannot have any preceding neighbor (else that neighbor has all $|Z| \ge k + 1$ later neighbors), so $d_H(w^*) = |N_{H_1}(u^*)| \le k$.
- **Theorem 3:** Hammer–Simeone partition in $O(n + m)$ time (bucket-sorting degrees); $|X| > 2k + 2 \implies K_{k+2}$ in $(G \triangleleft S)[X]$; lazy binary trie of depth $|X| \le 2k + 2$ groups false-twin classes without hashing in $O((k + 1)n + m)$ time; kernel has $\le (2k + 2) + (2k + 1) 2^{2k+2}$ vertices; symmetry $S \leftrightarrow V \setminus S$ restricts to $|S \cap W_{\mathrm{ker}}| \le k$; hockey-stick bound $\sum_{j=0}^k \binom{2^{2k+2} + j - 1}{j} = \binom{2^{2k+2} + k}{k} \le (2^{2k+2} + k)^k = 2^{2k^2 + O(k)}$; total time $2^{O(k^2)} + O((k + 1)n + m)$.
- **Minor notation nit:** write $O((k + 1)n + m)$ instead of $O(kn + m)$ so $k = 0$ is formally covered.

### 3.4 Theorem 4a (Component-Deletion Theorem) — **`PASS`**
- Hypothesis $|A_1| \ge |A_2| \ge 1$ ensures $A \neq \emptyset$, so $a^* \in A$ exists and $A \subseteq R$.
- Suffix bound $|R| \le d_G(a^*) + 2k$: every $w \in (R \setminus A) \setminus N_G(a^*)$ is adjacent to $a^*$ in $H[R]$, giving $|R \setminus A| \le d_G(a^*) + k$ and $|R| \le d_G(a^*) + 2k$. Airtight.
- Part (1): For $v \in V \setminus A$ and $U \supseteq A$, $H$ and $H^*$ agree on all edges between $v$ and $U \setminus (B_1 \cup A_2)$. Since no $\Gamma_A$-edge joins $B_1 \subseteq A_1$ to $A_2$, at most one of $N_G(v) \cap B_1$ and $N_G(v) \cap A_2$ is nonempty, so $|N_G(v) \cap (B_1 \cup A_2)| \le |A_2|$, whence $d_{H^*}(v, B_1 \cup A_2) \le |A_2| \le 2|A_2| - |N_G(v) \cap (B_1 \cup A_2)| = d_H(v, B_1 \cup A_2)$. Airtight.
- Part (2): Every $u_i \in P$ peels with remaining alive set $U_i \supseteq R \supseteq A$, so $d_{H^*[U_i]}(u_i) \le d_{H[U_i]}(u_i) \le k$, eliminating all of $P$ and trapping the $(k+1)$-core of $H^*$ inside $R$. Airtight.

### 3.5 Theorem 4b (Bounded-Degree Log-Exponent Algorithm) — **`FAIL` (1-line fixable recurrence + $M=0$ defect)**
- **Correctness & branching:** For $n > 2M + 2$ ($M = k + \Delta$), $\min(|S|, |V \setminus S|) \le M$ holds cleanly (else $\delta(H) \ge (M + 1) - \Delta = k + 1$). In Case 2 ($|K| > 2M$), a vertex $v \in K \cup A_{\mathrm{rem}}$ of degree $\le k$ in $H[K \cup A_{\mathrm{rem}}]$ cannot lie in $S = B \cup A_{\mathrm{rem}}$ (else $d_{H[K \cup A_{\mathrm{rem}}]}(v) \ge |K| - |S| - \Delta > 2M - M - \Delta = k$); hence $v \in K \setminus (B \cup A_{\mathrm{rem}})$, and exact 3-way partition of $(K \cup A_{\mathrm{rem}}) \setminus \{v\}$ confirms
  $$k \ge d_{H[K \cup A_{\mathrm{rem}}]}(v) = d_{G_B[K]}(v) + r' - 2|N_G(v) \cap (A_{\mathrm{rem}} \cap K)| - |N_G(v) \cap (A_{\mathrm{rem}} \setminus K)| \ge (k + 1) + r' - 2|N_G(v) \cap A_{\mathrm{rem}}|,$$
  forcing $|N_G(v) \cap A_{\mathrm{rem}}| \ge \lceil (r' + 1)/2 \rceil$ and remaining budget $r' - s \le \lfloor (r' - 1)/2 \rfloor$. **100% airtight.**
- **Concrete Proof Defects in Theorem 4b Complexity:**
  1. **Dropped `+ 1` for the root node in $T(r')$:** Defining $T(r')$ as the maximum number of *recursive nodes* rooted at budget $r'$ gives $T(r') \le \mathbf{1} + 2M \cdot T(r' - 1)$ in Case 1 and $T(r') \le \mathbf{1} + 2^\Delta n \cdot T(r'')$ in Case 2 (not $2M \cdot T(r' - 1)$ and $2^\Delta n \cdot T(r'')$). Without the `+ 1` absorbed, the stated induction $T(r') \le (2M)^{r'} (2^\Delta n)^{\lfloor \log_2(r' + 1) \rfloor}$ fails to close ($1 + (2M)^{r'} Z > (2M)^{r'} Z$).
     - **Exact 1-line fix (for $M \ge 1$ and $n > 2M + 2 \ge 2$):** Prove by induction $T(r') \le 2(2M)^{r'}(2^\Delta n)^{\lfloor \log_2(r' + 1) \rfloor} - 1$. Base $r' = 0$: $T(0) = 1 \le 2 - 1 = 1$. Since $c := 2M \ge 2$ (Case 1) and $c := 2^\Delta n \ge 2$ (Case 2), $1 + c(2X - 1) = 2cX - (c - 1) \le 2cX - 1$, closing both cases identically with the exact same big-$O$ bound!
  2. **Boundary case $M = k + \Delta = 0$:** When $k = \Delta = 0$ (edgeless graph, trivially YES in $O(n)$ time), the stated bound $O(M^2 (2M)^M \cdots)$ evaluates to $0$ and $2^{O((k+\Delta)\log(k+\Delta))}$ evaluates to $0 \log 0$.
     - **Exact 1-line fix:** Handle $k = \Delta = 0$ trivially in $O(n)$ time (or set $M := \max(1, k + \Delta)$ and write $2^{O((k + \Delta)\log(k + \Delta + 2))}$).

---

## 4. Verifier Audit (`verify_audit2.py` & `audit1_probe.py`)

- Ran `.venv/bin/python -B -W error -u targets/jelinkova-dmtcs542-seidel-kdeg/notes/verify_audit2.py` directly: **`RC=0`**, `AST_ZERO_FLOAT_OK`, all checks pass.
- **Code inspection notes on `verify_audit2.py`:**
  - Genuine, non-tautological exact-integer tests across all 5 theorems.
  - Gaps filled by our independent [`audit1_probe.py`](file:///Users/kolin/Documents/open-math/targets/jelinkova-dmtcs542-seidel-kdeg/notes/audit1_probe.py) (`RC=0`, `AST_ZERO_FLOAT_OK`):
    1. `verify_theorem_1` skipped `unsat_4var_php` (`if n <= 3:`) and `m = 0`; `audit1_probe.py` verified all `3,432` balanced $S_X$ partitions for `unsat_4var_php` plus `m = 0`.
    2. `verify_theorem_2` tested Lemma 2.2 only at `B = []`; `audit1_probe.py` verified Lemma 2.2 at **non-empty $B$** (`|B| = 1, r' = 2, k = 3, N > 576`, 5 trials) AND explicitly demonstrated the Step-3 depth bug on $\{v_0\} \sqcup 3K_7$ (`depth = 3 > floor(3/2) + 1 = 2`).
    3. `verify_theorem_3` rarely shrunk twin classes at $k = 2, 3$ during brute-force checks; `audit1_probe.py` directly brute-force-verified Lemma 3.1 on 75 arbitrary (non-split) graphs with $|W_T| = 2k + 2$ ($k \in \{0, 1, 2\}$).
    4. `audit1_probe.py` verified Theorem 4b edge cases ($n \in \{0, 1\}$; $k = 0, \Delta \in \{0, 1, 2\}$).
  - Optional tightening for `verify.py`: extend `check_ast_zero_float` to forbid `complex` literals/names as well as `float`.
