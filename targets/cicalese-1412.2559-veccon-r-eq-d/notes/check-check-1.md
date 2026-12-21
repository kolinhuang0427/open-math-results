# Independent Check Report — `check-1`

- **Target:** `targets/cicalese-1412.2559-veccon-r-eq-d/`
- **Primary Source:** Ferdinando Cicalese, Martin Milanič, and Romeo Rizzi, *"On the complexity of the vector connectivity problem"*, `arXiv:1412.2559v1` (`tools/.arxiv_cache/eprint/1412.2559/on-the-complexity-of-vector-connectivity.tex`, §1.1 L116–134, §4 L409–430, §6 Question 1 L945; journal *Theor. Comput. Sci.* **591** (2015), 60–71, `doi:10.1016/j.tcs.2015.04.032`).
- **Checker:** `check-1` (independent of author `attack-1` and Gate 2 watcher `watch-3`).
- **VERDICT:** **PASS** (verbatim primary-source match, strict `CHARTER.md` L15 full settlement, airtight self-contained proof, clean-room exact max-flow check PASS, author `verify.py` exit `0` `PASS` zero-float/zero-`/`; 3 minor non-blocking nits noted).

## 1. Primary-Source Statement Match & `CHARTER.md` L15

- **Open question** (`on-the-complexity-of-vector-connectivity.tex` §6 *Conclusion*, item 1, L945): matches `TARGET.md` L25 and `PROOF.md` L9 verbatim.
- **Definitions** (§1.1, L118–132): $v$–$S$ fan of order $k$, vector connectivity set, $\kappa(G, r)$, simple undirected graphs, all match `PROOF.md` L12.
- **Cubic Vertex Cover $\mathsf{APX}$-completeness reference** (Theorem `thm:APX`, L415): matches `PROOF.md` L33.
- **`CHARTER.md` L15:** **PASS.** Completely settles `VecCon(r = d)` for all simple undirected graphs ($\mathsf{NP}$-complete and $\mathsf{APX}$-hard, no PTAS unless $\mathsf{P} = \mathsf{NP}$).

## 2. Independent Proof Audit (`PROOF.md`)

- **$\mathsf{NP}$ membership (§2):** Unit-capacity vertex-splitting flow network $N_v$ correctly enforces vertex-disjointness outside $v$ (direct edges $vs \in E$ for $s \in S$ correspond to $\sigma \to s_{\mathrm{in}} \to s_{\mathrm{out}} \to \tau$; capacity-1 $(u_{\mathrm{in}}, u_{\mathrm{out}})$ prevents reusing opposite arcs of the same edge; $v$ omitted from $N_v$).
- **Construction & exact degrees (§3.1–3.2):** For simple cubic $G$ ($n = |V|$, $m = |E| = 3n/2$, $L = n + 2m + 1$), $G^*$ is simple (distinct vertex groups; $w_{x,e}$ uniquely indexed by $(x, e)$; $x \neq y$ and distinct incident edges $e, f, g$). Verified $|V^*| = n + 6m + mL = O(n^2)$, exact degrees $d(x) = 6$, $d(w_{x,e}) = 7$, $d(w_e) = 4$, $d(z_{x,e}) = 3$, $d(p_e) = 8 + L$, $d(\ell_{e,i}) = 1$, and $|E^*| = 18m + mL = O(n^2)$.
- **Lemma 1 (Upper Bound):** $S(C) = C \cup \{z^*_e : e \in E\} \cup P$ has size $|C| + 2m$ and satisfies the three edge invariants. Checked all 5 uncovered vertex types ($\ell_{e,i}, x, z_{x,e}, w_e, w_{x,e}$ incl. exhaustive Subcases 5a, 5b, 5c): every edge exists, every endpoint lies in $S$, and all non-$v$ vertex sets are pairwise disjoint (not even using any internal vertex from $S$).
- **Lemma 2 (Cut Necessity):** First exit vertices outside $U$ give $d_H(v)$ distinct elements in $N_H(U)$, contradicting $|N_H(U)| < d_H(v)$. Airtight.
- **Lemma 3 (Lower Bound & Extraction):** If $|S| \ge n + 2m$, output $C = V$ ($|C| = n \le |S| - 2m$). If $|S| < n + 2m$, $d(p_e) = n + 2m + 9 > |S|$ forces $P \subseteq S$; exact open neighborhoods give $|N(X_e)| = 6 < 7$, $|N(Z_e)| = 3 < 4$, $|N(Y_e)| = 6 < 7$, forcing $T = S \setminus P$ to hit $X_e, Z_e, Y_e$. Disjoint blocks $V$ and $W_e$ give $|T \cap W_e| \ge 1$ on covered edges and $\ge 2$ on uncovered edges, so adding one endpoint per uncovered edge yields a vertex cover $C$ with $|C| \le |T_V| + u \le |S| - 2m$ in $O(n + m)$ time.
- **Main Theorem (§5):** $\kappa(G^*, d_{G^*}) = \tau(G) + 2|E(G)|$; $|E(G)| \le 3\tau(G)$ gives $\kappa \le 7\tau$ ($\alpha = 7$) and $|C| - \tau \le |S| - \kappa$ ($\beta = 1$). Sound $O(n^2)$ Karp and $L$-reduction from Cubic Vertex Cover.

## 3. Clean-Room Exact Verification (Before Reading `verify.py`)

Wrote and ran `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_veccon.py` (zero floats, zero `/`, independent construction & vertex-capacitated Edmonds–Karp max-flow):
- Verified simplicity, $|V^*|, |E^*|$, exact degrees of all 6 vertex types, and exact open neighborhoods/deficiencies of $X_e, Z_e, Y_e$ on $K_4$, $Y_3$, $K_{3,3}$, $Q_3$, Petersen $P_{10}$, and a bridged 10-vertex cubic graph (`Bridged10`).
- Verified feasibility of $S(C_{\text{opt}})$ and $S(V)$ for every vertex in $V^* \setminus S$, extraction $|C| - \tau \le |S| - \kappa$, and $\kappa \le 7\tau$.
- On $K_4$ and $K_{3,3}$, confirmed removing **any single vertex** from $S(C_{\text{opt}})$ breaks feasibility, and omitting $X_e$, $Z_e$, or $Y_e$ from $V^*$ breaks feasibility.
- Exit `0`, `CLEAN-ROOM VECCON CHECK: PASS`.

## 4. Author `verify.py` Audit & Execution

Read all 612 lines of `targets/cicalese-1412.2559-veccon-r-eq-d/verify.py` after clean-room PASS:
- AST self-audit confirms 0 float literals, 0 `/`, 0 `math`/`float` calls; zero shortcuts or tautologies.
- Executed `.venv/bin/python -B -W error -u targets/cicalese-1412.2559-veccon-r-eq-d/verify.py`: exit `0`, output:
  - `[OK] Test 0: AST self-audit passed (0 float literals, 0 '/', 0 math/float calls).`
  - `[OK] Tests 1 & 2: Exact degrees, minimal deficient triples, constructive fans, independent max-flow, and L-reduction verified on 8 cubic graphs.` (`K4`, `Prism_Y3`, `K33`, `Cube_Q3`, `Wagner_V8`, `Petersen_P10`, `Bridged_10`, `K4_disjoint_K4`)
  - `[OK] Test 3: Exact hitting-set lower bound (8/8 cubic graphs) and direct max-flow cut obstruction (18 maximal adversary sets on K_4*) verified.`
  - `PASS`

## 5. Minor Non-Blocking Nits Noted

1. `PROOF.md` L27: time per vertex should be written $O((d_G(v) + 1)|E|)$ (or $O(|V| + |E|)$) to account for isolated vertices ($d_G(v) = 0$).
2. `verify.py` L548 comment describes checking all subsets of size $\le 8$, while L580–599 checks the stronger 18 *maximal* adversary sets (valid and strictly stronger by monotonicity).
3. `verify.py` L552 uses `leaf_count=10` ($d(p_e) = 18 > 15$) for the $K_4^*$ obstruction test instead of $L = 17$ (valid since any $d(p_e) > 15$ forces $P \subseteq S$).
