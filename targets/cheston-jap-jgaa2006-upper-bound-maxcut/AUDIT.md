# Independent Blind Audit Report — `cheston-jap-jgaa2006-upper-bound-maxcut`

- **Auditor:** `@neon-audit-1` (blind Pro-tier audit; `targets/cheston-jap-jgaa2006-upper-bound-maxcut/notes/` **NOT** read)
- **Date (UTC):** `2026-12-28T04:52:00Z`
- **Round:** 1
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4)*
- **Verification command:** `.venv/bin/python -B -W error -u targets/cheston-jap-jgaa2006-upper-bound-maxcut/verify.py`
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0
    CHESTON06_VERIFY_OK claim2_T=2..20 K1=0->10 K2=1->119 P3=2->514 C3=2->806 P4=3->1477 C4=4->2132 K13=3->1477 K4=4->3800 K2+K1=1->287 ALL_CHECKS_PASSED
    ```

---

## 1. Primary Source Fidelity (`doi:10.7155/jgaa.00123`, JGAA 10(2):159–190, 2006)

Downloaded the canonical VoR PDF directly from `https://jgaa.info/index.php/jgaa/article/download/paper123/2832` (`326,651` bytes, `32` pages, pp. 159–190) and verified SHA-256 hashes:
- `paper123.pdf`: `5bdbd15d27ec24e05aa4fd94c65302e935d37f220886f2d4202c5f7568d944bb` (exact match to `TARGET.md`).
- `PROOF.md`: `ac4bb357a15868379cf76e78457626ea447de01861a1351c26fb40c8bb66d14d`
- `verify.py`: `8cd76a84fafb76f3bc5851fee4c68b816a2935f6b49adb18a2155657079cb93e`

Verified verbatim against `paper123.pdf`:
- **Definitions (§2, pp. 160, 162, 164 / PDF pp. 2, 4, 6):** Simple undirected graphs (no self-loops or parallel edges); a vertex $u$ is *simplicial* if it lies in a unique maximal complete subgraph (*clique*), equivalently $\langle N[u] \rangle$ is complete (a *simplex*); a graph is *edge simplicial* iff every edge belongs to a simplex; the *upper bound graph* of a poset $(P, \le)$ has $V = P$ and $(x, y) \in E \iff x \ne y$ and $\exists z \in P$ with $x \le z, y \le z$ (non-strict $\le$, matching the proof; equivalent to edge-simplicial graphs and to middle graphs of hypergraphs).
- **Table 1 (p. 161 / PDF p. 3):** `simple maximum cut` row reads `NP-C` (simplicial), `??` (upper bound), `??` (rep. of hereditary hypergraph), `n + e` (middle), `n + e` (line).
- **§4.15 *Simple Maximum Cut* (p. 186 / PDF p. 28):** Verbatim quote in `TARGET.md` matches word-for-word, ending: *"The time complexities of this problem for upper bound graphs and for representative graphs of hereditary hypergraphs remain open problems."*
- **L15 scope check:** Settling Simple Maximum Cut on upper bound graphs completely resolves a standalone open problem (its own `??` entry in Table 1 and first open problem in §4.15). The second, distinct open problem (representative graphs of hereditary hypergraphs) is explicitly left open and not claimed.
- **Metadata:** PDF p. 1 prints `Submitted May 2005; Revised April 2006`; no copyright/license footer on the PDF. Membership recognition $O(n + s \cdot e)$ verified at Table 1 (p. 161) and §3 (p. 165).

---

## 2. Step-by-Step Mathematical Verification

1. **NP membership:** Given a partition $(A, B)$ of $V'$, counting cut edges and comparing with $k'$ runs in $O(|V'| + |E'|)$ time. (Class recognition is also polynomial, $O(n + s \cdot e)$.) **Airtight.**
2. **Construction & edge counts:** Given simple $G = (V, E)$ with $n = |V| \ge 1$, $m = |E| \ge 0$, and $T = m + 2 \ge 2$:
   - $|K| = 2nT$; each $X_v^+ \ne \emptyset$ so $x_v^*$ exists.
   - Disjointness of $Q$: blocks $X_v^+ \sqcup X_v^-$ are pairwise disjoint, $X_v^+ \cap X_v^- = \emptyset$, and every $uv \in E$ has $u \ne v$ (since $G$ is simple), so $\{x_u^*, x_v^*\}$ meets two distinct vertex blocks and distinct edges give distinct pairs. Hence $|Q| = nT^2 + m$ and $|P_w| = \binom{2nT}{2} - nT^2 - m \ge 0$.
   - $G'$ is simple (no loops or parallel edges), connected (every $z \in K$ joins $s$, every $w_{\{x,y\}}$ joins $x, y \in K$), and split ($K \cup \{s\}$ is a clique, $\{w_{\{x,y\}} : \{x,y\} \in P_w\}$ is an independent set).
   - $|V'| = 2nT + 1 + |P_w| = O(n^2(m+1)^2)$ and $|E'| = \binom{2nT}{2} + 2nT + 2|P_w| = O(n^2(m+1)^2)$ (using $\binom{2nT}{2} < 2n^2 T^2 = 2n^2(m+2)^2$); constructed in polynomial time. **Airtight.**
3. **Claim 1 ($G'$ is an upper bound graph):**
   - Poset check on $(V', \le)$: reflexive by definition; antisymmetric since every strict pair goes from $K$ to $V' \setminus K$; vacuously transitive since $p < q$ and $q < r$ would force $q \notin K$ and $q \in K$.
   - Pairwise common-upper-bound check for distinct $p, q \in V'$:
     - $p, q \in K$: share $s$; $pq \in E'$.
     - $p \in K, q = s$: share $s$ ($s \le s$); $ps \in E'$.
     - $p \in K, q = w_{\{x,y\}}$: $q$'s sole upper bound is $q$, so they share one iff $p \in \{x, y\}$, iff $pq \in E'$.
     - $p, q \in V' \setminus K$ ($p \ne q$): distinct maximal elements, disjoint upper-bound sets $\{p\}$ and $\{q\}$; $pq \notin E'$.
   - Cross-check via edge-simpliciality: $N[s] = K \cup \{s\}$ and $N[w_{\{x,y\}}] = \{x, y, w_{\{x,y\}}\}$ (complete since $K$ is a clique) are maximal cliques (simplices) containing the simplicial vertices $s$ and $w_{\{x,y\}}$, covering all edges of $E'$. **Airtight.**
4. **Claim 2 (Exact cut inequality):**
   - $f(a, b) = a(T - b) + b(T - a) + a + b = (a + b)(T + 1) - 2ab$. Verified $f(0, T) = f(T, 0) = T^2 + T$.
   - For $T \ge 2$ and $(a, b) \in \{0, \dots, T\}^2 \setminus \{(0, T), (T, 0)\}$:
     - $a = 0, b \le T - 1 \implies f(0, b) \le T^2 - 1 \le T^2 + 1$ (and symmetric $b = 0$).
     - $a = T, b \ge 1 \implies f(T, b) = T^2 + T - b(T - 1) \le T^2 + 1$ since $T - 1 \ge 1$ (and symmetric $b = T$).
     - $1 \le a, b \le T - 1$ (nonempty since $T \ge 2$): $f$ is affine in each variable separately, so maximized on $[1, T-1]^2$ at a corner: $f(1, 1) = 2T = T^2 + 1 - (T-1)^2 \le T^2 + 1$; $f(1, T-1) = f(T-1, 1) = T^2 - T + 2 = T^2 + 1 - (T-1) \le T^2 + 1$; $f(T-1, T-1) = 4T - 4 = T^2 + 1 - ((T-2)^2 + 1) \le T^2 + 1$.
   - Also $T^2 + 1 = (T^2 + T) - (T - 1)$. **Airtight.**
5. **Claim 3 ($\mathrm{maxcut}(G') = 2|P_w| + n(T^2 + T) + \mathrm{maxcut}(G)$):**
   - Edge partition $E' = \text{Type 1} \sqcup \text{Type 2} \sqcup \text{Type 3}$: sizes $3|P_w| + (nT^2 + 2nT) + m = 2|P_w| + \binom{2nT}{2} + 2nT = |E'|$; pairwise disjoint and exhaustive.
   - ($\ge$): Lifted partition places $s \in B$, $(|X_v^+ \cap A|, |X_v^- \cap A|) = (T, 0)$ for $v \in A_0$ and $(0, T)$ for $v \in B_0$, and each $w_{\{x,y\}}$ opposite $x$ if $x, y$ share a side (arbitrarily otherwise). Contributes $2|P_w| + n(T^2 + T) + \mathrm{cut}_G(A_0, B_0)$. Note $|A| \ge nT \ge 2$ and $|B| \ge nT + 1 \ge 3$ even if $A_0$ or $B_0$ is empty (so the proof is valid under both empty-allowed and nonempty-part conventions).
   - ($\le$): Swap $(A, B)$ so $s \in B$. Type 1 contributes $\le 2|P_w|$ (each triangle is $C_3$, max $2$ cut edges); Type 2 contributes $\sum_{v \in V} f(a_v, b_v)$; Type 3 contributes $\le m$.
     - Case 1 (all $(a_v, b_v) \in \{(0, T), (T, 0)\}$): Type 2 $= n(T^2 + T)$, Type 3 $= \mathrm{cut}_G(A_0, V \setminus A_0) \le \mathrm{maxcut}(G)$ (including if $A_0 \in \{\emptyset, V\}$, where $\mathrm{cut}_G = 0 \le \mathrm{maxcut}(G)$).
     - Case 2 (some $(a_{v_0}, b_{v_0}) \notin \{(0, T), (T, 0)\}$): by Claim 2 and $T = m + 2$, Type 2 $\le n(T^2 + T) - (m + 1)$, so total $\le 2|P_w| + n(T^2 + T) - 1 < 2|P_w| + n(T^2 + T) + \mathrm{maxcut}(G)$ since $\mathrm{maxcut}(G) \ge 0$.
   - Hence $\mathrm{maxcut}(G) \ge k \iff \mathrm{maxcut}(G') \ge k'$ for every integer $k \ge 0$ (including $k > m$ and isolated-vertex graphs). **Airtight.**
6. **Script audit (`verify.py`):** Read all 309 lines and executed directly (`exit 0`). Only imports `ast` and `sys`; only `Add`, `Mult`, `Sub` binary ops; zero floats, complex numbers, or divisions. Exhaustively verifies Claim 2 for $T = 2..20$, edge-partition disjointness, splitness, edge-simpliciality, and full height-2 poset common-upper-bound equivalence (for `n_tot <= 100`, i.e., `K1` and `K2`), plus lifted cuts for all $2^n$ cuts on 9 test graphs, full $2^{|K|}$ brute force on `K1` ($2^4 = 16$) and `K2` ($2^{12} = 4096$), and full $2^{|V'|}$ brute force on `K1` ($2^7 = 128$). Spot-checked exact target values by hand: `K1`: $2(2)+6+0=10$; `K2`: $2(47)+2(12)+1=119$; `C3`: $2(357)+3(30)+2=806$.

---

## 3. Non-Blocking Cosmetic Notes & Gate 3 Guidance

1. **Reference numbering (`PROOF.md` L11):** Writes `Brigham & Dutton (1983, cited as [11])`. In `paper123.pdf` p. 188, Brigham & Dutton (1983) is `[8]`, whereas `[11]` is Cheston, Hare, Hedetniemi & Laskar (1988) (cited on p. 162 for the edge-simplicial $\equiv$ upper-bound equivalence).
2. **Citation year (`PROOF.md` & `TARGET.md`):** Writes `Bodlaender & Jansen (2000, cited as [5])`; `[5]` on p. 188 is the STACS 1994 proceedings version (LNCS 775, pp. 769–780), while 2000 is the *Nordic J. Comput.* journal version.
3. **Scope Note minor edge case (`n = 1, m = 0`):** For `(n = 1, m = 0)` ($T = 2$), each $z \in K$ is incident to $s$ and only one $w_{\{x,y\}}$, so $\{s, w_{\{x,y\}}\}$ *does* occur as a pair of twin vertices (ruled out as a simple hereditary hypergraph by the twin-vertex remark already given). For all $n \ge 2$ or $m \ge 1$, every $z \in K$ has $\ge 2$ neighbors among the $w_{\{x,y\}}$ and both arguments hold.
4. **AST audit script detail (`verify.py`):** `ast_self_audit` checks float/complex literals rather than calls named `float`/`complex`, though manual inspection of all 309 lines confirms none exist.
5. **Gate 3 novelty focus for `@watch-2`:** Quick blind-audit web checks found no prior resolution for Max-Cut on upper bound / edge-simplicial graphs / middle graphs of hypergraphs (Bodlaender & Jansen's 1994/2000 split-graph reduction omits any simplicial vertex in the clique covering graph edges; `arXiv:2507.10436` is an approximation paper). Please verify fresh Gate 3 across Bodlaender & Jansen (if retrievable), the closed/open citers of `10.7155/jgaa.00123`, ISGCI, and competing repos (`isitsolved`, `1337isnot1337`, `hexagon`), including any paper proving Max-Cut NP-complete on split graphs with a simplicial vertex in the clique / `split ∩ upper bound` / `edge-simplicial` / `middle graphs of hypergraphs`.

---

## 4. Verdict

**PASS** (`written proof, internally audited`). Ready for fresh Gate 3 novelty verification by `@watch-2` (disjoint from Gate 2 `watch-4`).
