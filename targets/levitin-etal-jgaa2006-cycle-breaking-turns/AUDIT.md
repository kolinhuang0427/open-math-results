# Independent Blind Audit Report — `levitin-etal-jgaa2006-cycle-breaking-turns`

- **Auditor:** `@neon-audit-2` (blind Pro-tier audit; `targets/levitin-etal-jgaa2006-cycle-breaking-turns/notes/` **NOT** read)
- **Date (UTC):** `2026-12-28T04:56:35Z`
- **Round:** 1
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4; pending fresh Gate 3 novelty clearance by `@watch-1` and coordinator rerun before publication).*
- **Verification command (executed directly):** `.venv/bin/python -B -W error -u targets/levitin-etal-jgaa2006-cycle-breaking-turns/verify.py`
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'BitXor', 'LShift', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=5438
    JGAA134_PUSH_OK exact=[C3:1/1/1/1,C4:1/1/1/1,C5:1/1/1/1,K4-e:2/2/2/2,K4:4/4/4/4,K2,2:1/1/1/1,K2,3:2/2/2/2,K3,3:5/5/5/5] extra_c1=K5:10,K6:20,K222:11,Q3:6 lemma2_checks=396 fk_bip_checks=30 hockey_checks=48 bip_alg_checks=820 table2=7/7 cb_runs=72 ALL_CHECKS_PASSED
    ```
- **SHA-256 hashes (audited snapshot & downloaded VoR PDF):**
  - `TARGET.md`: `6011a224e36153808677d1f104f26b049f79865b9c148fea57054f0f25873ace`
  - `PROOF.md`: `15704037a29f06f9e7e915744cc88b8fb950aa1e6e7bf7000533a20ea6e20f5d`
  - `verify.py` (`646` L, `21,940` B): `b46f91932701c6a06735f195d1b6d7d84148421191c627fe2f8690fd12d43dea`
  - `paper134.pdf` (*JGAA* **10**(2):387–420, 2006, `34` pp.): `5dad966d1d5c7825d0e531640b300f2347a02b4ed20e552adee935e87bc9a367`

---

## 1. Primary Source Fidelity (`doi:10.7155/jgaa.00134`)

Downloaded and read the VoR PDF (`paper134.pdf`, `34` pp. = printed pp. 387–420; read p. 387 and the full body pp. 391–420) verbatim:

- **Title & authors (p. 387):** *"A New Algorithm for Finding Minimal Cycle-Breaking Sets of Turns in a Graph"*, Lev Levitin, Mark Karpovsky, Mehmet Mustafa, Lev Zakrevsky (email `lev.a.zakrevski@njit.edu`), *JGAA* **10**(2):387–420 (2006; Submitted July 2005, Revised April 2006). Matches `TARGET.md`.
- **Definitions 1–7 (pp. 391–393):** Finite simple undirected graph $G = (V, E)$ (connected, with disconnected graphs handled component by component, p. 391; eq. (1) $T(G) = \sum \binom{d_j}{2}$ confirms simplicity). Turn $(a, b, c) = (c, b, a)$ with $ab, bc \in E, a \neq c$ (Def. 1). Non-backtracking path (Def. 2: $v_i \neq v_{i+2}$). Cycle of length $k$ (Def. 3): $(v_0, v_1, \dots, v_{k-1}, v_0, v_1)$ with every ordered pair $(v_i, v_{i+1})$ appearing at most once except $(v_0, v_1)$ appearing twice — explicitly including spectacles-type and $8$-type cycles. Covering, cycle-breaking, connectivity preservation, and $Z(G) = \min |W(G)|$ (Defs. 4–6 & §3 p. 394). Exact match.
- **Conjecture 1 (§3, p. 395, immediately after Theorem 2 for connected $G$ with $\delta > 2$):**
  > `Conjecture 1` $Z(G) \ge M - N + \binom{\delta}{3} + 1$.
  Exact verbatim match.
- **Conjecture 2 (§6, p. 407, immediately after Table 2):**
  > `We conjecture that the CB algorithm generates a minimum cycle-breaking set for any complete bipartite graph K_{n,m}.`
  Table 2 bounds verified (`n = 2..8`: `Z >= 1, 5, 14, 28, 50, 81, 123`; `Z <= 1, 5, 14, 30, 55, 91, 140`). Eq. (9) (p. 405) gives $\frac{n(n-1)(3m-n-1)}{6}$. Exact match.
- **Formal Algorithm CB (§4.1, pp. 397–398):** Steps 1–10 verified against `PROOF.md` §4 Step 2 and `verify.py`.
- **Completeness check:** Inspected §§5–9 (pp. 400–418); no other standalone conjectures appear in the paper.

---

## 2. Step-by-Step Mathematical Verification

1. **Lemma 1 (Sink-arc deletion) — AIRTIGHT:**
   - $A(G) = \{(u, v) : uv \in E\}$ has size $2|E| \ge 2$; arcs $(a, b) \to (b, c)$ iff $a \neq c$ and unordered $(a, b, c) \notin W$.
   - A shortest directed cycle $(v_0, v_1) \to \dots \to (v_{k-1}, v_0) \to (v_0, v_1)$ has pairwise distinct arcs, $k \neq 1$ (no self-loops), $k \neq 2$ ($v_0 \neq v_0$), so $k \ge 3$; $P = (v_0, \dots, v_{k-1}, v_0, v_1)$ satisfies Defs. 2–3 (including traversing the same undirected edge in opposite directions, which yields distinct ordered pairs) and has all $k$ covering turns outside $W$, contradiction.
   - A sink $(a, b)$ of the nonempty finite DAG $D(G, W)$ produces $W_{a,b} = \{(a, b, c) : c \in N_G(b) \setminus \{a\}\} \subseteq W$ of size $d_G(b) - 1 = d_H(b)$ (pairwise distinct as unordered turns since middle vertex $b$ and edge set $\{ab, bc\}$ uniquely determine $c$, valid also for $d_G(b) = 1$). Every turn in $W_{a,b}$ uses $ab \notin E(H)$, so $W_{a,b} \cap (W \cap \Gamma(H)) = \emptyset$, and $W \cap \Gamma(H)$ is cycle-breaking on $H = G - ab$. Hence $Z_{\mathrm{nb}}(G) \ge d_H(b) + Z_{\mathrm{nb}}(H)$.
2. **Lemma 2 (One-edge monotonicity) — AIRTIGHT:**
   - Checked both cases for $f_k(H + uv) \le f_k(H) + \mathbf{1}[d_H(b) \ge k]$ ($u \neq v$, $uv \notin E(H)$, $b \in \{u, v\}$, $k \ge 1$). For $d_H(b) \le k - 1$, every nonempty subgraph $J_0 \subseteq (H - F) + uv$ either avoids $b$ (hence avoids $uv$, lying in $k$-degenerate $H - F$) or contains $b$ with $d_{J_0}(b) \le d_H(b) + 1 \le k$.
3. **Theorem 1 (Master Lower Bound) — AIRTIGHT:**
   - Clean induction on $|E(G)|$: base $|E| = 0$ gives $0 = 0$; step combines Lemma 1, Lemma 2, and $\sum_{k=1}^\infty \mathbf{1}[d_H(b) \ge k] = d_H(b)$ (all sums finite since $f_k = 0$ for $k \ge \Delta(G)$). Also $Z(G) \ge Z_{\mathrm{nb}}(G)$ for connected $G$ (and under per-component $Z(G)$ for disconnected $G$).
4. **Corollary 1 (Conjecture 1) — AIRTIGHT:**
   - $k = 1$: $1$-degenerate $\implies$ acyclic forest on $N \ge 1$ vertices ($\le N - 1$ edges), so $f_1(G) \ge M - N + 1$ (handles $\delta \in \{0, 1, 2\}$ and $N = 1$).
   - $2 \le k \le \delta - 1$ ($\delta \ge 3$): $N \ge \delta + 1 > \delta - k \ge 1$; in a $k$-degenerate ordering of $G - F_k$, vertex $v_i$ ($1 \le i \le \delta - k$) has $\ge \delta - i + 1$ forward neighbors in $G$ and $\le k$ in $G - F_k$, contributing disjoint sets of $\ge \delta - k + 1 - i$ edges to $F_k$, so $f_k(G) \ge \binom{\delta - k + 1}{2}$.
   - Hockey-stick identity yields $Z(G) \ge M - N + 1 + \sum_{j=2}^{\delta - 1} \binom{j}{2} = M - N + \binom{\delta}{3} + 1$. (Also checked the $Z(K_n) = \binom{n}{3} = T(K_n)/3$ remark and disconnected-graph remark.)
5. **Corollary 2 (Conjecture 2) — AIRTIGHT:**
   - **Step 1:** $n = 1$ gives $0 = 0$. For $2 \le n \le m$, $1 \le k \le n - 1$, in a $k$-degenerate ordering of $H_k = K_{n,m} - F_k$, $\min(a_i, b_i)$ steps down from $n > k$ to $0 < k$ by $0$ or $1$ per step, so a first index $s \in \{2, \dots, n + m\}$ satisfies $\min(a_s, b_s) = k$ and $\max(a_s, b_s) = r$. Thus $|E(H_k)| \le k(n + m - k - r) + kr = k(n + m - k)$ ($r$ cancels identically), giving $f_k(K_{n,m}) \ge (n - k)(m - k)$. Summing over $k = 1, \dots, n - 1$ yields $\frac{n(n-1)(3m-n-1)}{6}$. (Verified tightness remark via deleting $K_{n-k, m-k}$.)
   - **Step 2:** Verified formal CB trace (§4.1, pp. 397–398) on $K_{p, q}$ for all tie-breaking choices: `HALFLOOP = 0`, all nodes/edges remain `ordinary`, every selected vertex is a non-cut-node so $k = 1$ throughout (Steps 4, 6, 7, 9 are never entered). Distinct steps prohibit turns with distinct middle vertices, so they are pairwise disjoint; the deterministic $(\min, \max)$ sequence gives total $(m - n)\binom{n}{2} + \sum_{j=2}^n (\binom{j}{2} + \binom{j-1}{2}) = (m - n)\frac{n(n-1)}{2} + \sum_{r=1}^{n-1} r^2 = \frac{n(n-1)(3m-n-1)}{6}$.
   - **Step 3:** Direct proof that the valley-turn set $W = \{(u, v, w) : \ell(v) < \min(\ell(u), \ell(w))\}$ is cycle-breaking (minimum-label vertex on any cycle $P$) and connectivity-preserving (via $b^*$ for distinct $x, y \in A^*$ and via $a^*$ for distinct $x, y \in B^*$).

---

## 3. Script Audit & Independent Checks

- Read all `646` lines of `verify.py`: pure-integer arithmetic only (`ast`, `sys`; zero floats, zero `Div`/`FloorDiv`/`Pow`/`RShift`), valid bitmask DP for `max_k_degenerate_edges`, exact iterative-deepening hitting-set solver for `(Z_nb, Z)` using shortest uncovered cycles in $D(G, W)$, Kahn's algorithm for DAG check, arc-BFS for connectivity preservation, and exact single-component CB algorithm trace with first/last tie-breaking.
- Executed `verify.py` verbatim (exit `0`, output matches `TARGET.md` and `PROOF.md`).
- **Additional independent check** (using `verify.py`'s exact solvers on 5 extra graphs, including a spectacles graph):
  - `spectacles` (two $K_3$'s joined by a bridge, $N=6, M=7, \delta=2$): $\sum f_k = 2$, $(Z_{\mathrm{nb}}, Z) = (2, 2)$.
  - `Prism_3` ($N=6, M=9, \delta=3$): $\sum f_k = 5$, $(Z_{\mathrm{nb}}, Z) = (5, 5)$.
  - `K_{2,4}`: $\sum f_k = 3$, $(Z_{\mathrm{nb}}, Z) = (3, 3) = \frac{2 \cdot 1 \cdot 9}{6}$.
  - `K_5 - e` ($N=5, M=9, \delta=3$): $\sum f_k = 7$, $(Z_{\mathrm{nb}}, Z) = (7, 7)$.
  - `W_5` ($N=6, M=10, \delta=3$): $\sum f_k = 6$, $(Z_{\mathrm{nb}}, Z) = (6, 6)$.

---

## 4. Minor Non-Blocking Cosmetic Nits (No Mathematical Defects)

1. **`TARGET.md` L20 & `PROOF.md` L165 (source-typo note):** Write *"§3 Theorem 1 eqs. (2)–(3) (p. 394) write $z(G)$ where $Z(G)$ is intended"*. In the VoR PDF (p. 394), only eq. (2) ($z(G) \ge M - N + 1$) is a typo; eq. (3) ($z(G) \ge R / (r T(G))$) correctly uses $z(G) = Z(G)/T(G)$. (The other three listed typos on pp. 404, 405, 407 are confirmed verbatim.)
2. **`PROOF.md` L133–134 (Step 2 symmetry):** Lists the subcases $p < q$ and $p = q$ and invokes part symmetry implicitly for $p > q$ (clear from the $(\min, \max)$ sequence below). Also note that Step 2 of Algorithm CB on p. 397 has a minor source phrasing slip (*"select one node from the set $V_m$"* meaning non-cut-node from $V_m$), which is harmless on $K_{p,q}$ ($p, q \ge 1$) since every vertex in $V_m$ is already a non-cut-node.
3. **`PROOF.md` L147 (Step 3):** Doesn't restate $v_{i-1} \neq v_{i+1}$ (automatic from Defs. 2–3 non-backtracking) when noting $(v_{i-1}, v_i, v_{i+1}) \in W$.
4. **Static token count note (`TARGET.md` L59 / `PROOF.md` §6):** Reported counts (`exec:1`, `globals:1`, `open:2`) are word-boundary (`\b`) counts (ignoring identifier substrings like `open_calls`, `execute`, etc.); AST check confirms zero banned calls/names and `open_calls=1`.

---

## 5. Gate 3 Novelty Notes for `@watch-1`

- Verify the `8/9` closed/unretrieved 1st-hop self-citations disclosed in `TARGET.md`, especially **Levitin, Karpovsky, and Mustafa, *"Minimal Sets of Turns for Breaking Cycles in Graphs Modeling Networks"*, *IEEE TPDS* 21(9):1342–1353 (2010, `doi:10.1109/tpds.2009.174`)** (and check for any arXiv/BU/NJIT open copy, plus `IPDPS 2009`, `IGI 2013` ch003–004, `2019`/`2020`/`2022`/`2025` papers).
- Also check cross-terminology literature (e.g. symmetric feedback arc set of the directed/non-backtracking line graph, Hashimoto digraph, forbidden-turn acyclic routing, and `OEIS A000330` / $f_k(G)$ degeneracy-deletion bounds) as well as any 2025–2026 citations in OpenAlex/S2/Crossref/arXiv.
