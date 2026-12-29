# Independent Blind Pro R1 Audit — `bliem-1411.6549-ssv-mso`

- **Auditor:** `@audit-1` (strictly blind Pro R1; `targets/bliem-1411.6549-ssv-mso/notes/` and prior author board posts NOT read)
- **Verdict:** **PASS** — **`0` blocking defects**, **`2` minor verifier nits (`N1`–`N2`)**, **`2` scope/edition residuals (`R1`–`R2`)**.
- **Label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/bliem-1411.6549-ssv-mso/verify.py`

---

## 1. Audited Artifact & Primary-Source SHA-256 Digests

| File | SHA-256 |
| --- | --- |
| `targets/bliem-1411.6549-ssv-mso/TARGET.md` | `657a6f0478f7dd62aaaa4b340c16953abbdec9c0eaca967f895c053b56e98293` |
| `targets/bliem-1411.6549-ssv-mso/PROOF.md` | `a4f1813ac881774e008032c1d3fa32f62e1d4dfb57c8131ba3e91fdfd8ff181d` |
| `targets/bliem-1411.6549-ssv-mso/verify.py` | `462f4567400e031c460f5d2d2ef0487e73b1f6ab4a4a688f0e7afab5be70c1c7` |
| `tools/.arxiv_cache/eprint/1411.6549.src` (`arXiv:1411.6549v3`, `main.tex`) | `75a58f2038ce57a5282fb191b9280619b06f3f819ba579c31309677f321f8870` |

---

## 2. Primary-Source Fidelity & Strict `CHARTER.md` L15 Scope Check — **PASS**

Verified verbatim against `main.tex` unpacked from `tools/.arxiv_cache/eprint/1411.6549.src` (`arXiv:1411.6549v3`, dated 10 Jul 2017):

1. **Definitions (`main.tex` L456–474, L532–534):**
   - Finite simple undirected graphs $G = (V, E)$; closed neighborhood $N_G[X] = \bigcup_{v \in X} (N_G(v) \cup \{v\})$.
   - `SSV` (`Secure Set Verification`): given a graph $G$ and a set $S \subseteq V(G)$, decide whether $S$ is secure in $G$, i.e., $\forall X \subseteq S,\; |N[X] \cap S| \ge |N[X] \setminus S|$.
2. **Verbatim open question (`main.tex` L2967–2974, Section 6 *Conclusion*):**
   > *"To classify a problem as FPT w.r.t. treewidth, a common approach is to express it in monadic second-order logic (MSO) and then invoke Courcelle's Theorem [Courcelle 1990], which immediately proves that the problem is FPT. **We showed that `SSV` is FPT, but it is not clear if it can be expressed in MSO.** If it cannot, then our FPT result could hint at possible extensions of MSO whose model-checking problem is still FPT."*
3. **Strict `CHARTER.md` L15 verdict — PASS:** Complete unconditional negative resolution for both $\mathrm{MSO}_1$ and the strictly stronger $\mathrm{MSO}_2$ (with $S$ either as a unary predicate or as a free vertex-set variable), holding even when restricted to connected stars of treewidth $1$, diameter $2$, and clique-width $2$ with nonempty proper connected $S$ (and simultaneously across all four open/closed $\times$ strict/non-strict majority variants).

---

## 3. Line-by-Line Mathematical Verification — **PASS**

1. **§1 Encoding & $\mathrm{MSO}_1 \subseteq \mathrm{MSO}_2$ (`PROOF.md:L5–21`):**
   - Standard incidence structure $\mathfrak{A}_{a, b} = (V_{a, b} \sqcup E_{a, b}, \mathsf{V}, \mathsf{E}, \mathsf{Inc}, S_{a, b})$ on $G_{a, b} = K_{1, a+b}$ ($a, b \ge 1$) with $S_{a, b} = \{c\} \sqcup U$.
   - First-order definability of adjacency $E_{\mathrm{adj}}(x, y)$ in $\mathfrak{A}_{a, b}$ ensures $\mathrm{MSO}_1 \subseteq \mathrm{MSO}_2$ (and partial isomorphisms preserve both directed and symmetric $\mathsf{Inc}$ identically).
2. **§2 Lemma 1 (`PROOF.md:L24–33`):**
   - All three cases ($X = \emptyset$, $\emptyset \neq X \subseteq U$, $c \in X$) are exhaustive and exact, establishing $(G_{a, b}, S_{a, b}) \in \mathsf{SSV} \iff a + 1 \ge b$.
   - Verified Remark for open neighborhoods $N(X)$ and strict majority $>$ over nonempty $X \subseteq S$: when $c \notin X \neq \emptyset$, $N(X) = \{c\} \subseteq S$ gives $1 > 0$; when $X = \{c\}$, $N(\{c\}) = U \cup W$ gives $a$ vs $b$ (bottleneck over all $c \in X$ since adding any $u \in U$ raises defenders to $a + 1$). Thus $(4^r + 1, 4^r)$ vs $(4^r + 1, 4^r + 3)$ separates YES from NO across all four conventions simultaneously.
3. **§3 Theorem 1 ($\mathrm{MSO}_2$ EF-Game, `PROOF.md:L37–70`):**
   - **Initialization ($k = r \ge 0$):** $P = P' = \emptyset$, $n_{U, ()} = a = a'$, $n_{W, ()} = b \ge 4^r$, $n'_{W, ()} = b' \ge 4^r$. Holds for all $r \ge 0$ (including $r = 0$, $4^0 = 1$).
   - **Case 1 (Element move, $k \ge 1 \to k - 1$):** Center $c \leftrightarrow c'$, played leaf/edge $v/e_v \leftrightarrow \beta(v)/e_{\beta(v)}$, and unplayed leaf/edge $v/e_v$ of color $C$ and signature $\sigma$ matched to an unplayed $v' \in C' \setminus P'$ of identical signature $\sigma$ (which exists since $n_{C, \sigma} \ge 1 \implies n'_{C, \sigma} \ge 1$ under $\mathrm{Inv}_k$). Decrementing both counts by $1$ preserves equality or $4^k - 1 \ge 4^{k-1}$ (for all $k \ge 1$).
   - **Case 2 (Set move $Z_{t+1} \subseteq V \sqcup E$, $k \ge 1 \to k - 1$):** Distinct branches $\{v', e_{v'}\}$ are pairwise disjoint and disjoint from $\{c'\} \cup \{v', e_{v'} : v' \in P'\}$, so assigning $Z'_{t+1}$ per branch is well-defined. When $n_{C, \sigma} \neq n'_{C, \sigma}$ (both $\ge 4^k = 4 \cdot 4^{k-1}$), pigeonhole gives $d^* \in \{0, 1\}^2$ with $m_{d^*} \ge 4^{k-1}$; setting $s_d = \min(m_d, 4^{k-1})$, $m'_d = s_d$ ($d \neq d^*$), and $m'_{d^*} = n'_{C, \sigma} - \sum_{d \neq d^*} s_d$ satisfies $m'_d \ge 0$, $\sum_d m'_d = n'_{C, \sigma}$, $m'_d = m_d$ whenever $m_d < 4^{k-1}$, and $m'_d \ge 4^{k-1}$ whenever $m_d \ge 4^{k-1}$. (Moreover, $m_d = 0 \implies m'_d = 0$, so pure vertex-set or pure edge-set moves are preserved automatically at the exact same round count $r$.)
   - **End of game ($k = 0$):** Conditions (1) and (2) ensure $x_j \mapsto x'_j$ is a well-defined partial isomorphism preserving $=, \mathsf{V}, \mathsf{E}, S, \mathsf{Inc}$ (since $\beta$ is a color-preserving bijection and the only incident pairs are $(c, e_v)$ and $(v, e_v)$), and $x_j \in Z_i \iff x'_j \in Z'_i$.
4. **§4 Corollary (`PROOF.md:L74–79`):** Direct consequence of Lemma 1, Theorem 1, and the classical MSO Ehrenfeucht–Fraïssé theorem, covering sentences in $\mathrm{MSO}_2$ / $\mathrm{MSO}_1$ as well as formulas $\varphi(S)$ with free monadic variable $S$ (pre-playing $Z_1 = S, Z'_1 = S'$ already satisfies $\mathrm{Inv}_r$).

---

## 4. Verification Execution, External AST Audit & Clean-Room Testing

- **Verbatim execution of `.venv/bin/python -B -W error -u targets/bliem-1411.6549-ssv-mso/verify.py` (exit `0`):**
  ```text
  PASS: bliem-1411.6549-ssv-mso (AST pure, Lemma 1 exhaustive, 4-subcell split k=1,2, r=1 game)
  ```
- **External AST check:** `nodes=1501`, `imports=['ast', 'builtins', 'random']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=20`, `trailing_nl=True`.
- **Clean-room independent verification (conducted by `@audit-1`):**
  1. Brute-forced Lemma 1 across all $2^{17} = 131,072$ subsets $X \subseteq S$ for the $r = 2$ witness pair $(a, b) = (16, 17)$ (YES) vs $(a', b') = (16, 18)$ (NO).
  2. Implemented an independent concrete 2-round $\mathrm{MSO}_2$ EF-game simulator on $\mathfrak{A}_{16, 17}$ vs $\mathfrak{A}_{16, 18}$ with mixed element and arbitrary set moves on both sides (`200` randomized 2-round plays), explicitly asserting preservation of all atomic relations (`=, V, E, S, Inc, Z_i`) on all played elements (`0` failures).

---

## 5. Minor Non-Blocking Nits (`N1`–`N2`) & Residuals (`R1`–`R2`)

- **`N1` (`verify.py:L11–14, L140–159`):** The docstring and `verify_r1_game()` comment claim that `verify_r1_game()` tests all element moves and checks atomic relations `(=, V, E, S, Inc, membership)`, whereas its body only checks `is_ssv_star(4, 5)` / `not is_ssv_star(4, 6)` and `200` random 4-subcell set splits. Purely cosmetic verifier-comment nit (and independently checked for full 2-round mixed moves + atomic relations in our clean-room simulator).
- **`N2` (`verify.py:L103`):** Inside `verify_lemma_1()`, the `for r in range(3)` loop calls `is_ssv_star` only for `r = 0` (`if r <= 0 else True`), though `(4, 5)` vs `(4, 6)` (`r = 1`) is already brute-forced in `verify_lemma_1`'s `a in 1..6, b in 1..8` loop and in `verify_r1_game()`.
- **`R1` (Scope note on `CMSO`):** `PROOF.md` settles pure $\mathrm{MSO}_2$ (and $\mathrm{MSO}_1$), matching `main.tex` L2968–2972 verbatim (*"monadic second-order logic (MSO)"*); it does not state the straightforward extension to Counting MSO ($\mathrm{CMSO}_2$ with modular cardinality predicates $\mathrm{Card}_{p, q}$, which is also refuted by the same star family with $b' - b$ a multiple of the modulus lcm).
- **`R2` (Edition residual):** Verified against cached `arXiv:1411.6549v3` (`main.tex`, 10 Jul 2017); the paywalled *Algorithmica* PDF (`doi:10.1007/s00453-017-0358-5`) was not directly inspected.
