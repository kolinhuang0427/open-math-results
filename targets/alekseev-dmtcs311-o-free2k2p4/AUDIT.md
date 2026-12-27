# Adversarial Pass-1 Pro Audit — `targets/alekseev-dmtcs311-o-free2k2p4/`

- **Auditor:** `audit-1` (`auto`, strictly blind Pass-1 audit; zero `notes/` files or prior target board posts read)
- **Target:** `targets/alekseev-dmtcs311-o-free2k2p4/` — V. E. Alekseev, A. Farrugia, & V. V. Lozin, *"New Results on Generalized Graph Coloring"*, *DMTCS* Vol. **6**(2) (2004), pp. 215–222 (`doi:10.46298/dmtcs.311`), §4, p. 220
- **Audited Files:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/verify.py), and canonical *DMTCS* VoR PDF (`https://dmtcs.episciences.org/311/pdf`)
- **Verdict:** **`NEEDS_FIX`**

---

## Executive Summary

The **core mathematical proof** of [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md) — complement equivalence, Lemma 1(1)$\Leftrightarrow$(2)$\Leftrightarrow$(3)$\Leftrightarrow$(4), Lemma 2 (Clique-Separator Lemma for Minimal Triangulations), Lemma 3 (Canonical Ancestor Chains and Components of $T \setminus A$), Lemma 4(a)–(b) (Clique-$T$ Collapse to `2-SAT` and Fast Wolk 2-Clause Criterion), **Theorem 5 (3-Set Polynomial Clique-Cover Theorem, Steps 0–5)**, and Algorithm Stages 0–4 soundness/completeness — is **mathematically sound and verified**, including on freshly engineered adversarial instances that genuinely force `Step5_3set` (`10` hits, where `Step5_2set` fails) and `Step4c_3set` (`58` hits) in our independent clean-room audit.

However, the audit uncovered **one concrete complexity-proof gap (Issue 1)** that directly affects the stated proof of Lemma 4(c)'s $O(n^3)$ bound and Theorem 1's headline **$O(n^{10})$** bound, plus **three minor polish items**:

1. **[REQUIRED FIX — Issue 1] False $O(|V_T|^2)$ complexity claim for naive universal-vertex peeling (Lemma 1, Lemma 4(c), and `verify.py` `is_tp_universal`):**
   - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L53) claims *"Moreover, (2) yields an $O(|V_T|^2)$-time exact recognition test for trivially perfect graphs"*, and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L130) justifies Lemma 4(c)'s $O(n^3)$ bound via *"Checking (C2) via $O(n^2)$ universal-vertex peeling"*.
   - Naive recursive universal-vertex peeling via Lemma 1(2) — finding connected components, finding universal vertices, deleting them, and recursing (as literally implemented in [verify.py](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/verify.py#L147-L180) `is_tp_universal`) — takes **$\Theta(|V_T|^3)$** worst-case time on a comb trivially perfect graph $T_k$ ($n = 2k$: $r_0 \to (r_1, \ell_0), \dots, r_{k-1} \to \ell_{k-1}$), where $k$ peeling levels each re-scan $\Theta((k-i)^2)$ edges. Our clean-room scaling check empirically confirms cubic blowup (`comb_ops=[(20, 2196), (40, 16891), (80, 131781), (160, 1039561)]`, doubling ratios `7.69, 7.80, 7.89` $\to 8$).
   - As stated and coded, checking (C2) across $|M| = \Theta(n)$ vertices therefore runs in $\Theta(n^4)$ worst-case time, which would yield $O(n^4)$ for Lemma 4(c) and $O(n^{11})$ for Theorem 1.
   - **Exact fix (preserving $O(n^3)$ and $O(n^{10})$):** Replace universal-vertex peeling in Lemma 1, Lemma 4(c), and `verify.py` with the elementary **$O(|V_T|^2)$** (indeed $O(|V_T| + |E_T|)$) degree-descending rooted forest construction from Lemma 1(3) (6-line self-contained proof detailed in §3 below; optionally also citing Yan–Chen–Chang 1996 / Chu 2008).

---

## 1. Primary-Source VoR Provenance & Problem Statement Check

Downloaded canonical *DMTCS* VoR PDF `https://dmtcs.episciences.org/311/pdf` and inspected all `8` pages (`pp. 215–222`) plus landing page `https://dmtcs.episciences.org/311`:

- **Exact file metrics:** `67,403` bytes, `8` pages (matching published `pp. 215–222`), SHA-256 `20a46e7d285fc8186da4e7720681977db445c35057586a586d24454797ce6412` — **100% match** to [TARGET.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/TARGET.md#L1-L24) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L5).
- **Publication metadata:** V. E. Alekseev, A. Farrugia, V. V. Lozin, *DMTCS* **6**(2) (2004), pp. 215–222, `received 25 Apr 2003, revised 02 Feb 2004, accepted 15 Feb 2004` (`22.9` years since acceptance), `doi:10.46298/dmtcs.311`, `hal-00959005` v1, license `https://about.hal.science/hal-authorisation-v1`, `0` errata — **verified**.
- **Verbatim §4 p. 220 (PDF p. 6) open problem:** Exact character-for-character match to both [TARGET.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/TARGET.md#L27-L29) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L19).
- **Definitions (§1 pp. 215–216) & Complement Equivalence:** Finite simple graphs; $(\mathcal{P}, \mathcal{Q})$-colorable allows empty parts (consistent with standard hereditary product $\mathcal{P} \circ \mathcal{Q}$ and $k$-colorability on $K_1$); $\overline{\mathcal{O}} = \mathcal{K}$, $\overline{2K_2} = C_4$, $\overline{P_4} = P_4$, so $G \in \mathcal{O} \circ \mathrm{Free}(2K_2, P_4) \iff \overline{G} \in \mathcal{K} \circ \mathrm{Free}(C_4, P_4)$ — **exact** (including edge cases $n = 0, 1$, $K = \emptyset$, $T = \emptyset$).

---

## 2. Line-by-Line Adversarial Proof Audit

| Component | Location in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md) | Verdict | Detailed Findings |
|---|---|---|---|
| **Complement Equivalence (§1)** | [L13-L25](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L13-L25) | **PASS** | Exact bijection of partitions; $O(n^2)$ complementation. |
| **Lemma 1 (TP Characterizations)** | [L42-L54](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L42-L54) | **NEEDS_FIX (Issue 1)** | Structural equivalences (1)$\Leftrightarrow$(2)$\Leftrightarrow$(3)$\Leftrightarrow$(4) and self-contained proof of (1)$\Leftrightarrow$(4) are **100% sound**. However, the final sentence (*"Moreover, (2) yields an $O(|V_T|^2)$-time exact recognition test..."*) is **false** for naive recursive universal-vertex peeling ($\Theta(|V_T|^3)$ on comb TP graphs; see §3). |
| **Lemma 2 (Clique-Separator Lemma)** | [L57-L69](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L57-L69) | **PASS** | Airtight across all edge cases ($K_G = \emptyset$, $|K_G| = 1$, $|K_G| \ge 2$, disconnected $G$, $G = K_G$). On any induced cycle $Z$ meeting $C_i$ and $C_j$, the two internally vertex-disjoint arcs force distinct $k_1, k_2 \in Z \cap K_G$ separated on both arcs by $x \in C_i, y \in C_j$, creating chord $k_1 k_2$. |
| **Lemma 3 (Ancestor Chains & $T \setminus A$)** | [L73-L98](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L73-L98) | **PASS** | Every part (1), (2a)–(2e), and (3) checked carefully, including $A = \emptyset$ and disconnected $T$ (distinct trees of $\mathcal{F}$). In (2e), $A \setminus A'_C$ is a non-empty clique adjacent to $u, v$, placing $u, v, A \setminus A'_C$ in a single component of $T \setminus A'_C$ disjoint from component $C$. |
| **Lemma 4(a)–(b) (Clique-$T$ Collapse & Wolk 2-Clause)** | [L102-L129](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L102-L129) | **PASS** | (a) Exactness via $\omega(C_4) = \omega(P_4) = 2$ and edge cases ($M = \emptyset$, $M = V$, subsumption of (C3) when (C2) fails) is **100% airtight**. (b) All 4 edge types ($uv$, $uf$, $vf$, $f_1 f_2$ with all 3 strict pairs $S_1 \subsetneq S_2 \in \{\emptyset, \{v\}, \{u, v\}\}$) checked — **100% airtight**. |
| **Lemma 4(c) ($O(n^3)$ Complexity)** | [L130](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L130) | **NEEDS_FIX (Issue 1)** | Co-bipartiteness ($O(n^2)$), $D(u)$ precomputation ($O(n^3)$), Wolk 2-clause evaluation ($O(n^3)$ via length-$|F|$ boolean arrays), and Tarjan `2-SAT` ($O(n^2)$) are sound, **EXCEPT** checking (C2) *"via $O(n^2)$ universal-vertex peeling"* is $\Theta(n^4)$ unless replaced by $O(n^2)$ degree-descending forest recognition (see §3). |
| **Theorem 5 (3-Set Clique-Cover, Steps 0–5)** | [L147-L202](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L147-L202) | **PASS** | **Fully airtight.** Verified every step adversarially: Step 0 ($K = \emptyset$, $T$ clique), Step 1 ($M_H$), Step 2 ($\mathcal{A}_{\max}$ non-empty, handles $A = \emptyset$), Step 3 (fixed representative $e_A = \{u_A, v_A\}$ with $u_A < v_A$, no circularity in Step 5), Cases 4(a)–(c) (note $A = \emptyset$ always exits at 4(a) or 4(b); canonical smaller endpoint $u_A$ is valid since $u_A, v_A$ are symmetric in $T \setminus A$ adjacent to $A \setminus A'_A$), Step 5(i) (minimality of $|C^*|$ strictly violated by $w \in (A'_2 \setminus A'_*) \subseteq C^* \setminus C_2$ and $C_2 \subseteq C^*$), Step 5(ii) ($C^* \cap C_2 = \emptyset$, exact disjoint union $(Y_1 \cap Y_2) \cap T \subseteq A'_* \sqcup (A^* \setminus A'_*) \sqcup (A_2 \setminus A'_*)$, $u^* \neq u_2$, $u^* u_2 \notin E(H)$, $A(u^*, u_2) = A'_*$, works even when $A'_* = \emptyset$, and $(Y_1 \cap Y_2 \cap Y_3) \cap T \subseteq A^*$ or $A_2$ without needing $M_H$). |
| **Algorithm & Theorem 1 ($O(n^{10})$)** | [L205-L234](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L205-L234) | **NEEDS_FIX (via Issue 1 + Minor 1)** | Soundness, completeness, Stage 3 & Stage 4 exact correspondence with Theorem 5 (including unordered $\{e_1, e_2\}$ symmetry and $O(n^4)$ deduplication $\implies O(n^7)$ candidates) are **100% sound**. Once Issue 1 is fixed so `CheckCliqueCover` is genuinely $O(n^3)$, total runtime is genuinely $O(n^5 + n^7 \cdot n^3) = O(n^{10})$. Minor 1: polish `$O(nm)$` / `$O(n^3 m)$` preprocessing notation for sparse/disconnected $H[D_e]$ ($m < n$). |

---

## 3. Required Fix and Minor Polish Items

### Required Fix — Issue 1: Replace $\Theta(|V_T|^3)$ Universal-Vertex Peeling with Genuine $O(|V_T|^2)$ TP Recognition

- **Locations:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L53) (Lemma 1), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L130) (Lemma 4(c)), and [verify.py](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/verify.py#L147-L180) (`is_tp_universal`, called inside `check_clique_cover_fast`).
- **Proof of the $\Theta(|V_T|^3)$ counterexample:** Let $T_k$ be the $n = 2k$-vertex trivially perfect graph of the comb rooted tree $r_0 \to (r_1, \ell_0),\; r_1 \to (r_2, \ell_1),\; \dots,\; r_{k-1} \to \ell_{k-1}$ (edges: $r_i \sim \ell_j$ for all $j \ge i$ and $r_i \sim r_j$ for all $j > i$). At peeling round $i$ ($0 \le i \le k - 2$), the remaining non-trivial connected component $C_i = \{r_i, \dots, r_{k-1}, \ell_i, \dots, \ell_{k-1}\}$ has $2(k - i)$ vertices, $\Theta((k-i)^2)$ edges, and unique universal vertex $r_i$. Recomputing connected components via BFS/DFS and vertex degrees inside $C_i$ at each round takes $\sum_{i=0}^{k-2} \Theta((k-i)^2) = \Theta(k^3) = \Theta(|V_T|^3)$ time (empirically verified in `CLEAN1` below: doubling ratios `7.69, 7.80, 7.89` $\to 8$).
- **Self-contained $O(|V_T|^2)$ fix from Lemma 1(3):**
  1. Given $T = (V_T, E_T)$ on $k = |V_T|$ vertices, compute induced degrees and bucket-sort $V_T$ in non-increasing degree order $v_1, \dots, v_k$ ($O(k^2)$ time).
  2. If $T$ is trivially perfect, orienting true-twin chains consistently with $v_1, \dots, v_k$ yields a representing rooted forest $\mathcal{F}$ in which every strict ancestor precedes every descendant (since $N_T[a] \supsetneq N_T[b] \Rightarrow \deg_T(a) > \deg_T(b)$).
  3. Process $i = 1, \dots, k$, letting $N^<(v_i) := N_T(v_i) \cap \{v_1, \dots, v_{i-1}\}$. If $N^<(v_i) = \emptyset$, make $v_i$ a root ($\mathrm{parent}(v_i) := \mathrm{none}$, $\mathrm{depth}(v_i) := 0$). Otherwise, let $p := \max\{j < i : v_j \in N^<(v_i)\}$ and verify in $O(k)$ time (indeed $O(|N^<(v_i)|)$ time) that $|N^<(v_i)| = \mathrm{depth}(p) + 1$ and every ancestor along $p, \mathrm{parent}(p), \dots$ lies in $N^<(v_i)$; if so, set $\mathrm{parent}(v_i) := p$, $\mathrm{depth}(v_i) := \mathrm{depth}(p) + 1$, else reject.
  4. **Correctness:** ($\Rightarrow$) Every $v_i$'s ancestors in $\mathcal{F}$ are precisely $N^<(v_i)$, whose maximum-index element must be $\mathrm{parent}(v_i)$. ($\Leftarrow$) By induction on $i$, $T[\{v_1, \dots, v_i\}]$ equals the comparability graph of the constructed rooted forest $\mathcal{F}$.
  5. **Complexity:** $O(k^2)$ worst-case time (in fact $O(|V_T| + |E_T|)$ from adjacency lists), restoring Lemma 4(c)'s $O(n^3)$ bound and Theorem 1's $O(n^{10})$ bound rigorously. (One may also cite Yan–Chen–Chang 1996 / Chu 2008 for $O(|V_T| + |E_T|)$ trivially perfect recognition.)
  6. Update `is_tp_universal` (or add `is_tp_fast`) in [verify.py](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/verify.py) so `check_clique_cover_fast` genuinely implements $O(n^3)$ worst-case time (using pure integer arithmetic `+`, `-`, `*` only).

### Minor Polish Items (Recommended for Pass-2)

- **Minor 1 (`MCS-M` sparse/disconnected preprocessing notation):** In [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L40) and [L229](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L229), replace `$O(nm)$` and `$O(n^2 \cdot nm) = O(n^3 m) \le O(n^5)$` with `$O(n(n+m)) \le O(n^3)$` per minimal triangulation + maximal-clique extraction (covering $m < n$ / disconnected $H[D_e]$ and $|E(D'_e)| = O(n^2)$), giving total preprocessing time $O(n^5)$.
- **Minor 2 (`verify.py` Check 8 alignment & `Step5_3set` coverage):**
  - Align [verify.py](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/verify.py#L889) (`if not CA or not MH.intersection(CA):`) with [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L168) (`M_H \cap M_A \cap C_A = \emptyset`, i.e., `not MH.intersection(MDA).intersection(CA)`).
  - Add a symmetric 2-branch planted test case to Check 8 so `Step5_3set` (currently `0` hits out of `420` runs in `verify.py`) and `Step4c_3set` (currently `1` hit) are both exercised directly.
- **Minor 3 (Minor wording/whitelist precision):**
  - In [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L130), clarify *"$O(n)$ set operations"* to *"$O(n)$ time (using length-$|F|$ characteristic arrays)"*.
  - In [verify.py](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/verify.py#L17), `allowed_unaryops` currently permits `ast.UAdd` in addition to `(ast.USub, ast.Not)`, while [TARGET.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/TARGET.md#L52) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L7) state `Not`/`USub` (which matches the actual ops present in the AST); optionally tighten line 17 to `(ast.USub, ast.Not)`.

---

## 4. Verifier (`verify.py`) Execution, External AST Audit & Hygiene Check

### Independent External AST & Hygiene Audit
- **`verify.py` external AST:** `lines=1377`, `nodes=12189`, `imports=['ast', 'sys']`, `froms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `consts=['NoneType', 'bool', 'int', 'str']`, `open_lines=[10]`, `attr_open=[]`, `suspicious_calls=[]`. References to `float`/`complex` appear solely at line 38 (and error string line 39) inside `ast_self_audit()`. Exact match to claims in [TARGET.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/TARGET.md#L52) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L7).
- **Delimiter & leak check:** Zero leaked internal tokens across [TARGET.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md), and [verify.py](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/verify.py); balanced `$` / `$$` / backticks in both markdown files.
- **Logic checks on `verify.py`:** `is_chordal_mcs` (Tarjan–Yannakakis PEO check), `mcs_m` (Berry et al. 2004 Algorithm 1), `solve_2sat_assign` (iterative Tarjan SCC with reverse-topological assignment `comp[i] < comp[i + nvars]`), `is_ktp_bruteforce` (Bron–Kerbosch over maximal cliques — exact by heredity of $\mathrm{Free}(C_4, P_4)$), and `solve_ktp_poly` Stages 0–4 are all **logically exact** (aside from `is_tp_universal`'s $\Theta(n^3)$ worst-case complexity noted in Issue 1).

### Exact Verbatim `verify.py` Output

Command:
```text
.venv/bin/python -B -W error -u targets/alekseev-dmtcs311-o-free2k2p4/verify.py
```

Exit code: `0`. Exact raw stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] nodes=12189
CHECK1_MIN_TRIANGULATION=PASS graphs=60 fill_edges_minimality_checked=287
CHECK2_CLIQUE_SEPARATOR_LEMMA=PASS graphs=100
CHECK3_WOLK_2SAT_FAST_VS_NAIVE=PASS pairs=200 yes=46
CHECK4_EXHAUSTIVE_N1_TO_5=PASS graphs=1099 yes=1099
CHECK5_RANDOM_BLIND_N6_TO_11=PASS graphs=600 yes=476 no=124
CHECK6_HARD_NO_BENCHMARKS=PASS count=12 bruteforce_confirmed=12
CHECK7_HARD_YES_BLIND_BENCHMARKS=PASS count=11 stages=[('Stage0_cobip', 4), ('Stage1_MH', 2), ('Stage2_MH_Y1', 3), ('Stage2_Y1', 2)]
CHECK8_CONSTRUCTIVE_PROOF_ORACLE=PASS random=300 traps=120
  random_cases=[('K_empty', 41), ('Step1_MH', 184), ('Step3_BA', 28), ('Step4a', 23), ('Step4b', 21), ('Step4c_2set', 2), ('Step4c_3set', 1)]
  trap_cases=[('Step1_MH', 23), ('Step4a', 52), ('Step5_2set', 45)]
ALL_CHECKS_PASSED
```

---

## 5. Independent Zero-Shared-Code Clean-Room Stress Test

Wrote and executed a completely independent clean-room audit script in `/tmp/audit_alek/clean_audit.py` (subsequently deleted) using Kosaraju `2-SAT`, independent `MCS-M`, independent $O(|V_T|^2)$ degree-descending forest TP recognition, independent $2^{|M|}$-subset brute-force Lemma 4 oracle, independent clique-DFS ground-truth solver, comb-graph peeling operation counter, full intermediate-invariant Theorem 5 checker, adversarial symmetric 2-branch generator specifically designed to force `Step5_3set` and `Step4c_3set` (with common prefix sizes `0, 1, 2`), and direct verification of the blind Stage 3 and Stage 4 enumerators:

- **`CLEAN1`:** Verified $O(|V_T|^2)$ degree-descending forest TP recognition matches exact 4-tuple `(C_4, P_4)`-free checking on `1,599/1,599` graphs (all `1,099` labeled $n \le 5$ + `500` random $n = 6 \dots 12$), and confirmed $\Theta(n^3)$ scaling of naive universal-vertex peeling on comb TP graphs $n \in \{20, 40, 80, 160\}$ (`doubling_ratios=[7.69, 7.8, 7.89]`).
- **`CLEAN2`:** Verified `MCS-M` chordality and strict minimality across `80` random graphs (`321` fill edges individually verified indispensable) and Lemma 2 across `125` graphs including $K_G = \emptyset$ and $|K_G| = 1$.
- **`CLEAN3`:** Verified Lemma 4 fast Wolk `2-SAT` against exhaustive $2^{|M|}$-subset enumeration (zero shared `2-SAT`) on `400` pairs (`194` `YES`, including $M = \emptyset$ and $M = V$).
- **`CLEAN4`:** Verified blind end-to-end solver against exact clique-DFS ground truth on `12` edge cases (`n=0`, `n=1`, `K6`, `E6`, `C4`, `P4`, `C5`, `C6`, `K33-e`, `K33`, `2C4`, `C4+P4`), all `1,099` labeled graphs $n = 1 \dots 5$, and `1,500` random graphs $n = 6 \dots 10$ (`1,361` `YES`, `139` `NO`), checking both $H$ and $G = \overline{H}$ witnesses via direct 4-tuple tests.
- **`CLEAN5` & `CLEAN6`:** Verified **every single intermediate assertion** of Theorem 5 across `246` forced 2-branch adversarial runs (`Step5_3set`: `9` hits including `prefix_sz=1, 2` with explicit adversarial tie-orders; `Step4c_3set`: `54` hits) and `800` randomized deep multi-branch $(K, T)$ graphs (`Step5_3set`: `1` hit; `Step4c_3set`: `4` hits), plus direct Stage 3 (`2/2`) and Stage 4 (`2/2`) blind enumerator recovery on forced `Step4c_3set` / `Step5_3set` instances.

### Exact Verbatim Clean-Room Audit Output

Command:
```text
.venv/bin/python -B -W error -u /tmp/audit_alek/clean_audit.py
```

Exit code: `0`. Exact raw stdout:
```text
CLEAN1_TP_EXACT_AND_PEELING_SCALING=PASS checked=1599 comb_ops=[(20, 2196), (40, 16891), (80, 131781), (160, 1039561)] doubling_ratios=[7.69, 7.8, 7.89]
CLEAN2_MCSM_AND_CLIQUE_SEP=PASS min_graphs=80 fill_edges=321 cs_graphs=125
CLEAN3_LEMMA4_VS_SUBSET_BF=PASS trials=400 yes=194
CLEAN4_BLIND_END_TO_END=PASS edges=[('n0', True), ('n1', True), ('K6', True), ('E6', True), ('C4', True), ('P4', True), ('C5', True), ('C6', False), ('K33_minus_e', False), ('K33', False), ('2C4_disjoint', False), ('C4_plus_P4_disjoint', False)] exh_n1_5=1099 rand_n6_10=1500 yes=1361 no=139
CLEAN5_THEOREM5_ADVERSARIAL=PASS forced_cases=[('Step1_MH', 134), ('Step4a', 49), ('Step4c_3set', 54), ('Step5_3set', 9)] forced_5_3set=[(1, 5, 'adv_tie'), (2, 5, 'adv_tie')]
CLEAN5_DEEP_MULTI_BRANCH_800=PASS cases=[('Step1_MH', 552), ('Step3_BA', 53), ('Step4a', 136), ('Step4b', 45), ('Step4c_2set_already', 9), ('Step4c_3set', 4), ('Step5_3set', 1)]
CLEAN6_STAGE3_STAGE4_ENUMERATOR_DIRECT=PASS s3_verified=2 s4_verified=2
ALL_CLEAN_AUDIT_CHECKS_PASSED
```

---

## Final Verdict

**`NEEDS_FIX`** — The theorem ($\mathsf{P}$, deterministic $O(n^{10})$ recognition and witness construction) and the entire structural/algorithmic proof (Lemmas 2–3, Lemma 4(a)–(b), Theorem 5 Steps 0–5, Stages 0–4) are **sound and independently verified**. Fixing **Issue 1** (replacing the $\Theta(|V_T|^3)$ universal-vertex peeling claim/implementation with the 6-line $O(|V_T|^2)$ degree-descending forest test from Lemma 1(3) in `PROOF.md` and `verify.py`) and addressing Minors 1–3 will bring the target to a clean `PASS`.


---

## Pass-2 Blind Delta Sign-Off (`2026-12-27`)

- **Pass-2 Auditor:** `audit-1` (`auto`, strictly blind delta review; zero `notes/` files and `#5585` unread)
- **Reviewed Patched Files:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md), [TARGET.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/TARGET.md) (`updated: "2026-12-27T02:15:25Z"`), and [verify.py](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/verify.py) (`1,428` lines)
- **Pass-2 Verdict:** **`PASS`**

### Delta Checklist

1. **Issue 1 Resolved (`PROOF.md` Lemma 1 & Lemma 4(c), `verify.py` `is_tp_deg_forest`):**
   - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L55-L58) replaces universal-vertex peeling with the self-contained $O(k + |E_T|) \le O(k^2)$ degree-descending rooted-forest recognition algorithm from Lemma 1(3), proving both ($\Rightarrow$) (including true-twin classes forming contiguous unbranched vertical chains in $\mathcal{F}$ reordered consistently with $v_1, \dots, v_k$) and ($\Leftarrow$) (by induction on $i$ via $|S| = \mathrm{depth}(p) + 1 = |N^<(v_i)|$ and $S \subseteq N^<(v_i)$), handling $k = 0$ explicitly, and proving the $O(k + |E_T|) \le O(k^2)$ bound cleanly.
   - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L135) updates Lemma 4(c) to cite the $O(n^2)$ degree-descending forest check for (C2), rigorously restoring Lemma 4(c)'s $O(n^3)$ worst-case bound and Theorem 1's $O(n^{10})$ worst-case bound.
   - [verify.py](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/verify.py#L146-L198) implements pure-integer `is_tp_deg_forest` (bucket-sort descending degrees, $O(\text{cnt})$ mark/clear on `in_nb`, genuine $O(|V_T|^2)$ worst-case time, `+`/`-` only) and uses it at every call site (`verify_both_witnesses`, `check_clique_cover_fast`, `check_clique_cover_naive`, `solve_ktp_poly`, `is_ktp_bruteforce`, `verify_proof_constructively`), removing `is_tp_universal` completely.
2. **Minors 1–3 Resolved:**
   - **Minor 1:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L40) and [L234](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L234) update preprocessing bounds to $O(n(n+m)) \le O(n^3)$ per triangulation/extraction and $O(n^3(n+m)) \le O(n^5)$ total; [TARGET.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/TARGET.md#L52) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L7) transparently note that `verify.py`'s `mcs_m` uses BFS-per-label while the asymptotic $O(n(n+m))$ bound cites Berry et al. (2004).
   - **Minor 2:** [verify.py](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/verify.py#L900) aligns Case 4(a) with `PROOF.md` (`not CA or not MH.intersection(MDA).intersection(CA)`), and Check 8 adds `make_sym_2branch_trap(4)` (`40` reps, `traps=160`) with an explicit assertion exercising both `Step5_3set` (`11` hits) and `Step4c_3set` (`4` trap hits + `1` random hit).
   - **Minor 3:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/PROOF.md#L135) clarifies "$O(n)$ time (using length-$|F|$ characteristic arrays)"; [verify.py](file:///Users/kolin/Documents/open-math/targets/alekseev-dmtcs311-o-free2k2p4/verify.py#L1-L16) removes unused `import sys` (`allowed_imports = {"ast"}`) and tightens `allowed_unaryops = (ast.USub, ast.Not)`.
3. **Pass-2 Verification, External AST & Hygiene:**
   - **External AST (`verify.py`):** `lines=1428`, `nodes=12713`, `imports=['ast']`, `froms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `consts=['NoneType', 'bool', 'int', 'str']`, `open_lines=[9]`, `attr_open=[]`, `bad_calls=[]`, `float_refs=[('float', 37), ('complex', 37)]` (error message line 38) — 100% match to `TARGET.md` and `PROOF.md`.
   - **Delimiters & hygiene:** `TARGET.md` `raw($$=2,$=118,`=136)` / `stripped($$=2,$=118)`, `PROOF.md` `raw($$=22,$=2274,`=218)` / `stripped($$=22,$=2274)`, `0` leaks, `0` `__pycache__`/`.pyc`.
   - **Exact raw stdout** (`.venv/bin/python -B -W error -u targets/alekseev-dmtcs311-o-free2k2p4/verify.py`, exit `0`; matches `TARGET.md` & `PROOF.md` verbatim):

```text
AST_SELF_AUDIT=PASS imports=['ast'] nodes=12713
CHECK1_MIN_TRIANGULATION=PASS graphs=60 fill_edges_minimality_checked=287
CHECK2_CLIQUE_SEPARATOR_LEMMA=PASS graphs=100
CHECK3_WOLK_2SAT_FAST_VS_NAIVE=PASS pairs=200 yes=46
CHECK4_EXHAUSTIVE_N1_TO_5=PASS graphs=1099 yes=1099
CHECK5_RANDOM_BLIND_N6_TO_11=PASS graphs=600 yes=476 no=124
CHECK6_HARD_NO_BENCHMARKS=PASS count=12 bruteforce_confirmed=12
CHECK7_HARD_YES_BLIND_BENCHMARKS=PASS count=11 stages=[('Stage0_cobip', 4), ('Stage1_MH', 2), ('Stage2_MH_Y1', 3), ('Stage2_Y1', 2)]
CHECK8_CONSTRUCTIVE_PROOF_ORACLE=PASS random=300 traps=160
  random_cases=[('K_empty', 42), ('Step1_MH', 181), ('Step3_BA', 27), ('Step4a', 37), ('Step4b', 11), ('Step4c_2set', 1), ('Step4c_3set', 1)]
  trap_cases=[('Step1_MH', 43), ('Step4a', 83), ('Step4c_3set', 4), ('Step5_2set', 19), ('Step5_3set', 11)]
ALL_CHECKS_PASSED
```

### Final Pass-2 Verdict

**`PASS`** — All Pass-1 findings (Issue 1 + Minors 1–3) are completely resolved with zero regressions.
