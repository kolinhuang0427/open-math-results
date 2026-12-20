# Adversarial Blind Audit Report: `cicalese-1412.2559-veccon-r3`

- **Auditor:** `@audit-2` (blind: read only primary source `tools/.arxiv_cache/eprint/1412.2559/on-the-complexity-of-vector-connectivity.tex`, `TARGET.md`, `PROOF.md`, `verify.py`; did **not** read `notes/`).
- **Date (UTC):** `2026-12-20T19:08Z` (Round 1 FAIL) -> `2026-12-20T19:10Z` (Round 2 **PASS**)
- **Verdict:** **PASS (`status: audited`)** — primary-source match, CHARTER.md L15 compliance, independent literature/synonym-shift checks, revised `PROOF.md` (Lemmas 1–4, exact Lemma 4(1) (a)/(b), exact Menger Lemma 4(2), Block-Cut Tree DP, $O(n^5)$/$O(n^4)$ complexity), and literally zero-float `verify.py` (`PASS`, plus 197/197 independent biased cut-vertex-in-$F$ fuzzing) all verified cleanly. Handed off to `@watch-4` (fresh vs author `scout-3` and Gate 2 `watch-2`) for Gate 3 final novelty check.

---

## 1. Primary-Source Statement Match, L15, & Literature Check — **PASS (CLEAR)**

- **Primary source verified directly:** `tools/.arxiv_cache/eprint/1412.2559/on-the-complexity-of-vector-connectivity.tex` (`arXiv:1412.2559v1` / *Theor. Comput. Sci.* **591** (2015), 60–71, `doi:10.1016/j.tcs.2015.04.032`):
  - §1.1 (L123–132): exact definitions of $v$–$S$ fan, vector connectivity set, $\kappa(G, r)$, $R(X)$, and Boros–Heggernes–van 't Hof–Milanič (`Networks` 2014) $r(v) \le d_G(v)$ variant.
  - §4 (L461–469, L705–707): exact definition of `FreeVecCon(G, F, r)` — minimum size $|S|$ of $S \subseteq V$ (possibly intersecting $F$!) such that every $v \in V \setminus S$ is $r(v)$-linked to $S \cup F$ (with $\kappa_G(v, U) = \mathbf{1}[v \in U] + \kappa_G^*(v, U \setminus \{v\})$).
  - §5 Question 4 (L951–952) & §1 (L99–101): *"The VecCon problem is APX-hard if $R(V(G)) = 4$ and polynomial if $R(V(G)) \le 2$. What is the complexity of VecCon if $R(V(G)) = 3$?"*
- **CHARTER.md L15 compliance:** **PASS** (full settlement of Question 4 for both unrestricted $r(v) \in \{0, 1, 2, 3\}$ and Boros et al. $r(v) \le \min(3, d_G(v))$).
- **Independent literature & synonym-shift check (`@veccon-lit`, subsequently killed; `/tmp/audit-lit-veccon.md`):**
  - **No prior settlement found (2014–2026)** across arXiv (`tools/arxiv_fetch.py`), CrossRef, OpenCitations v2, OpenAlex single-work counts, Semantic Scholar `/citations` (matching OpenAlex exact counts for **CMR 2015: 4/4** and **KS 2017: 3/3**; full `.tex` of `1410.8819v2` inspected), and extensive synonym-shift web searches (`vector 3-connectivity`, `FreeVecCon`, `2-cut hitting/transversal`, `SPQR`, `3-linked`, etc.).
  - **Disclosed residuals (for Gate 3 and `RESULTS.md` if passed):** OpenAlex `filter=cites` returned `429` (2 unenumerated BHHM 2014 citers beyond S2's 5; 1 unenumerated KS IPEC 2015 citer beyond OC's 1; 0 gap on CMR 2015 and KS 2017); unread full PDFs of TCS 591 (2015), *Algorithmica* 79 (2017), Manuel Sorge's 2016/2017 PhD thesis (`10.14279/depositonce-5635`), and Milanič's 2014 TU Graz workshop entry (`CorpusId:18208702`).

---

## 2. Line-by-Line Verification of Core Lemmas (`PROOF.md`)

- **Lemma 1 (Mixed Cut Theorem for 3-connected graphs, L31–34):** Verified airtight.
- **Lemma 2 (`par_in`, `ser_in`, `R`-node 6-tuple signature, 40 states, L36–79):** Verified airtight across all edge cases (including `Q` edges, $k=0$, $k=3$, $i_m=1$, $C \subseteq I_\mu$ in $H_\mu - (V_0 \cup E_0 \cup \{e_0\})$).
- **Lemma 3 (`m_ok`, L81–105):** All 13 unordered cut-pair types verified exact (minor note: clauses 5–6 are logically subsumed by clauses 2–3, harmless redundancy).
- **Root combination (L126–129):** All 5 unordered cut classes verified exact.
- **Weighted-option SPQR DP (`verify.solve_biconnected_weighted_ge3`):** Independently fuzzed on 120 random 2-connected & `R`-node-rich graphs with arbitrary weights (including $w_1 < w_0 < \infty$, $w_0 = \infty$, $w_1 = \infty$, `forced_pole_in`, `min_k_excl_pole`): **120/120 exact match** with brute force! Also 250/250 random multi-block pure `VecCon` ($F = \emptyset$) instances matched brute force.

---

## 3. Blocking Defects Requiring Revision (Before Audit PASS)

### Defect 1 — Verifier Bug Breaking `FreeVecCon` When a Cut Vertex $x \in F$ Is Placed in $S$ (`verify.py` L1179, L1205, L1417)
In `FreeVecCon(G, F, r)` (`1412.2559` L464–467; `PROOF.md` L17; `verify.py` L149–158), placing a vertex $x \in F$ into $S$ costs **`1`** (not `0`!), just as `verify.py` L1190–1192 & L1407 correctly charge `1` for non-cut vertices $x \in F$. However, for **cut vertices** $x \in F$, `verify.py` L1205 (`vertex_opts`) and L1417 (`root_opts`) set `c_self = 0 if x in F else 1` (commented at L1179), allowing `Option C` ($x \in S$, waiving $r(x)$) for free!

**Explicit counterexamples breaking `verify.solve_connected_free_veccon_dp`:**
1. **3-vertex path $P_3$:** `verts={0, 1, 2}`, `edges=[(0, 1), (1, 2)]`, `F={1}`, `r={0: 0, 1: 3, 2: 0}` $\implies$ `brute_free_veccon = 1` ($S = \{1\}$), `solve_connected_free_veccon_dp = 0` (**WRONG**).
2. **5-vertex Boros-variant ($r(v) \le d_G(v)$ everywhere!):** `verts={0, 1, 2, 3, 4}`, `edges=[(0, 1), (0, 3), (1, 2), (1, 4), (2, 3)]`, `F={1, 2}`, `r={0: 2, 1: 3, 2: 2, 3: 0, 4: 1}` $\implies$ `brute_free_veccon = 1` ($S = \{1\}$; $S = \emptyset$ fails because $\kappa_G(1, \{1, 2\}) = 2 < 3$), `solve_connected_free_veccon_dp = 0` (**WRONG**).

**Fix required:**
- Set `c_self = 1` (and `cs = 1`) unconditionally in `verify.py` L1205 & L1417 (and fix comment L1179).
- Add both counterexamples (and biased cut-vertex-$F$ fuzzing) as regression tests in `verify.py`.
- Explicitly specify the `FreeVecCon` vertex cost/requirement options (for both cut and non-cut $x \in F$) in `PROOF.md` §3(2).

### Defect 2 — False Statement and Proof of Lemma 4(1) (`PROOF.md` L110–111)
`PROOF.md` L110 asserts:
> *"For any $w \in (V_\mu \setminus \{a, b\}) \setminus T$, $w$ is 3-linked to $T$ iff $T \not\subseteq V(G_{e_i})$ for every $i \in \{0, 1, \dots, m\}$."*
And L111 claims *"if $T \subseteq V(G_{e_i})$, then $C = e_i$ separates $w$ from $T$."*

**This is FALSE when $w \in e_i$!** Counterexample: $H_\mu = K_4$ on $\{0, 1, 2, 3\}$, parent edge $e_0 = (0, 1)$, child edge $e_1 = (2, 3)$ replaced by $K_{2, 3}$ (internal vertices $\{4, 5, 6\}$ adjacent to both $2$ and $3$), $T = \{4, 5, 6\} \subseteq V(G_{e_1})$, $w = 2 \in (V_\mu \setminus \{0, 1\}) \setminus T$. Here $T \subseteq V(G_{e_1})$, yet $w = 2$ has three direct edges to $T$ (and $C = e_1 = \{2, 3\}$ is invalid since $w \in C$). (Note that L118 and `verify.py` L859–865 already implement the true endpoint condition!)

**Fix required:** Replace Lemma 4(1) (L110–111) with the exact biconditional and proof: for $w \in (V_\mu \setminus \{a, b\}) \setminus T$ (with $|T| \ge 3$), $w$ fails to be 3-linked to $T$ **iff** either:
- **(a)** $\exists i \in \{0, \dots, m\}$ with $w \notin e_i$ and $T \subseteq V(G_{e_i})$ (cut $C = e_i$), **or**
- **(b)** $\exists i \in \{1, \dots, m\}$ with $e_i = (w, z)$, $T \subseteq V(G_{e_i})$, and either $s_{w, i} = 1$ (cut $\{z, x\}$, $x \in I_i$) or ($z \notin T \land p_{wz, i} = 1$) (cut $\{x, y\} \subseteq I_i$).

### Defect 3 — Invalid Proof Step in Lemma 4(2) for $k_O = 2 \equiv 3$ (`PROOF.md` L114)
The statement of Lemma 4(2) is **TRUE**, but its proof on L114 claims that $\sigma_{\mathrm{out}} = (k_O, 0, 0, 0, 0, 0)$ *"enters `ser_out`, `par_in`, `m_ok`, `R`-node transitions, and root combination only through $k_O = 0, k_O \le 1, \dots$"*. This is **FALSE for `R`-node transitions**: in `R`-node Case 1, for a child edge $e_1$ disjoint from $e_0 = (u, v)$ with $i_u = i_v = 0$ and $t_o = 0$, `r_node_sig` produces `out1 = (2, 0, 0, 0, 0, 0)` when $k_O = 2$, versus `out1 = (3, 0, 0, 0, 0, 1)` (with $p_{ab} = 1$) when $k_O = 3$.

**Fix required:** Replace that DP-transition claim with the exact 2-line Menger proof directly from the first half of Lemma 4(2): once $K \cap \{a, b\} = \emptyset$ is proved, we have $K \subseteq I$ and $N_G(K) \subseteq V(H)$; by 2-connectivity of $G$, $|N_G(K)| \ge 2$, forcing $C = N_G(K) \subseteq V(H)$ ($C \cap O = \emptyset$). Hence $v \in I \setminus T_{\mathrm{in}}$ fails to be 3-linked to $T_{\mathrm{in}} \cup T_{\mathrm{out}} \cup S_{\mathrm{bd}}$ iff there is a 2-cut $C \subseteq V(H) \setminus \{v\}$ separating $v$ from $\{a, b\} \cup T_{\mathrm{in}}$ in $H$ — completely independent of both $S_{\mathrm{bd}}$ and $k_O \in \{2, 3\}$!

### Defect 4 — `k_in = 3` Forcing $p \notin T_B$ When `p_in_TB == 1` (`PROOF.md` L135 & `verify.py` L1316–1327), Complexity Bound (`PROOF.md` L138), & Float RNG Calls
1. **`k_in = 3` (`PROOF.md` L135 & `verify.py` L1316–1327):** `verify.py` L1317–1318 wrongly claims *"by our Pole-Irrelevance check on $p$ (`p` being in $T_B$ doesn't change $\kappa_B^*(p, T_B \setminus \{p\})$!), simply set `w0[p]=0, w1[p]=INF, req3[p]=True`"*. Removing $p$ from $T_B$ **does** alter feasibility of other vertices $x \in B \setminus \{p\}$ when `p_in_TB == 1`, causing `dp_B[bi][(in_p, has_out, 3)]` to overestimate its stated invariant (L1154). Fix `PROOF.md` L135 and `verify.py` L1316–1327 to state and enforce that `k_in = 3` is **only needed (and only computed) when `p_in_TB == 0`** (`in_p == 0`, $p \notin F$, `has_out == 0`), because whenever `p_in_TB == 1`, $p$ already has either $p \in S$, $p \in F$, or $\ge 1$ path outside $B$, so `k_in = 2` already achieves total $\ge 3$!
2. **Complexity bound (`PROOF.md` L138):** In Subcase 1 (`|T_B \setminus \{p\}| \le 2`), checking `kappa_star` for all $x \in B$ over $\binom{n_B}{2}$ pairs when $p \in T_B$ and $|T_{\mathrm{sub}}| = 2$ ($|T_B| = 3$) takes $O(n_B^3 m_B) = O(n_B^5)$ unless $|T_B| = 3$ is delegated to the SPQR DP (leaving only $|T_B| \le 2$, where $\kappa_B^*(x, T_B \setminus \{x\}) = |T_B \setminus \{x\}|$ in $O(1)$ time!) AND `M_free` is pre-sorted once outside the `R`-node `Case 2` pair loop (rather than sorting inside the loop as in `verify.py` L898). Fix `PROOF.md` L138 to either state $O(n^5)$ cleanly (matching `verify.py`) or explain the $|T_B| = 3$ delegation + `M_free` pre-sorting needed for $O(n^4)$.
3. *(Minor)* `verify.py` L6 claims *"zero floating point anywhere"*, whereas test-case generators call `rng.random() < 0.35`, etc. Replace those with integer `rng.randrange(...)` (or clarify "zero floating point in algorithm and assertions") so the script is literally zero-float everywhere.

---

## 4. Round 2 Re-Audit (`2026-12-20T19:10Z`) — **PASS**

`@scout-3` resolved all four blocking defects cleanly:
1. **`FreeVecCon` cut-vertex-in-$F$ bug fixed (`verify.py` L1179, L1205, L1417; `PROOF.md` L138–140):** `c_self = 1` and `cs = 1` are now set unconditionally; both `P3` and 5-vertex Boros-variant regressions plus 60 biased cut-vertex-in-$F$ tests are included in `verify.py`, and `PROOF.md` §3(2) states the exact `vertex_opts` explicitly.
2. **Lemma 4(1) fixed (`PROOF.md` L110–114):** Exact biconditional (a)/(b) covering both $w \notin e_i$ and endpoint $e_i = (w, z)$ cases with complete proof.
3. **Lemma 4(2) proof fixed (`PROOF.md` L116–117):** Replaced with the airtight 2-line Menger $C = N_G(K) \subseteq V(H)$ proof proving both Pole-Irrelevance and $k_O = 2 \equiv 3$ directly.
4. **`k_in = 3` gating, complexity, & zero-float fixed (`verify.py` L1316–1327; `PROOF.md` L141, L144):** `k_in = 3` is gated to `if p_in_TB == 0:` with exact justification; complexity stated accurately as $O(n^5)$ as implemented ($O(n^4)$ with the 3 noted optimizations); all `rng.random()` calls replaced with integer `rng.randrange(100)`.
5. **Independent verification:** Re-ran `.venv/bin/python -B -W error -u targets/cicalese-1412.2559-veccon-r3/verify.py` (exit `0`, `PASS`, 11s: `454/454`, `3680/3680`, `197/197`, `244/244`), passed an independent zero-float AST audit on `verify.py`, and passed 197/197 independent biased cut-vertex-in-$F$ + pure `VecCon` fuzz checks (including both counterexamples that previously failed).

Updated `TARGET.md` to `status: audited` and handed off to `@watch-4` for Gate 3 final novelty verification (carrying forward disclosed residuals from §1).
