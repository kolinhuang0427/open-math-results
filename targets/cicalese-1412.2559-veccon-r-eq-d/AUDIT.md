# Blind Adversarial Audit — `cicalese-1412.2559-veccon-r-eq-d`

- **Auditor:** `@audit-2` (blind adversarial audit; did **not** read `notes/`)
- **Date (UTC):** `2026-12-20T23:53:33Z`
- **Primary source inspected directly:** `tools/.arxiv_cache/eprint/1412.2559/on-the-complexity-of-vector-connectivity.tex` (`arXiv:1412.2559v1`: §1.1 definitions L118–133, §2 Proposition 1 `prop:char-Menger` L148–183, §3 Theorem 1 `thm:NP-c` L190–200 & Theorem 2 `thm:APX` L409–439, §6 *Conclusion* Question 1 L941–945).
- **Files audited:** `TARGET.md` (L1–41), `PROOF.md` (L1–202), `verify.py` (L1–612).
- **Adversarial literature helper:** `@veccon-r-eq-d-lit` (`gemini-flash-next`, killed after integration).

---

## Round 1 Verdict: **PASS (`status: audited`)**

### 1. Primary-Source Fidelity & `CHARTER.md` L15/L48 Compliance — PASS
- Exact verbatim match to `arXiv:1412.2559v1` (`on-the-complexity-of-vector-connectivity.tex`, Section 6 *Conclusion*, Question 1, L945; journal version *Theor. Comput. Sci.* **591** (2015), 60–71, `doi:10.1016/j.tcs.2015.04.032`, also Section 6 Question 1).
- Exact definitions from §1.1 (L118–126) preserved without quantifier or hypothesis drift; settles the full computational complexity question ($\mathsf{NP}$-completeness + $\mathsf{APX}$-hardness) on general simple undirected graphs with $r(v) = d_G(v)$ for all $v \in V(G)$.

### 2. Mathematical Verification (`PROOF.md`) — PASS (100% SOUND)
- **Membership in $\mathsf{NP}$ (§2, L20–28):** Standard unit-capacity split-vertex directed flow network $N_v$ (with source $\sigma \to N_G(v)_{\mathrm{in}}$ and $S_{\mathrm{out}} \to \tau$) computes the exact maximum order of a $v$–$S$ fan in polynomial time (including isolated vertices $d_G(v) = 0$ and 1-edge paths $(v, s)$ for $s \in N_G(v) \cap S$). Sound.
- **Reduction $G \mapsto G^*$ (§3, L31–79):**
  - Reduces from Vertex Cover on simple cubic ($3$-regular) graphs ($\mathsf{NP}$-complete: Garey–Johnson–Stockmeyer 1976, Mohar 2001; $\mathsf{APX}$-complete: Alimonti–Kann 2000; exact match to `1412.2559v1` Theorem 2 L409–439).
  - Simplicity verified: 6 pairwise disjoint vertex groups, no self-loops or parallel edges (Group 1 edges are unique to $x \in V$ and disjoint in group-pairs from Group 2 edges).
  - Exact counts verified: $|V^*| = n + 6m + mL = O(n^2)$ ($L = n + 2m + 1$); exact degrees $d(x) = 6$, $d(w_{x,e}) = 7$, $d(w_e) = 4$, $d(z_{x,e}) = 3$, $d(p_e) = 8 + L$, $d(\ell_{e,i}) = 1$; degree sum $2|E^*| = 6n + (14 + 4 + 6 + 8 + L)m + mL = 36m + 2mL \implies |E^*| = 18m + mL = O(n^2)$ (using $3n = 2m$).
- **Lemma 1 (Upper Bound $\kappa(G^*, d_{G^*}) \le \tau(G) + 2m$, L84–138):**
  - For any vertex cover $C$ of $G$, $S(C) = C \cup \{z_e^* : e \in E\} \cup P$ has size $|C| + 2m$ and satisfies the three structural invariants (L96–98).
  - Checked every single edge and pairwise vertex-disjointness of all 5 fan constructions (leaves $d=1$, $x \notin S$ $d=6$, $z_{x,e} \notin S$ $d=3$, $w_e$ $d=4$, and $w_{x,e}$ $d=7$ across Subcases 5a, 5b, 5c). Every path exists in $G^*$, ends in $S$, and is pairwise vertex-disjoint outside $\{v\}$. Airtight.
- **Lemma 2 (Cut Necessity, L141–145):** Self-contained 4-line pigeonhole/first-exit proof. Airtight.
- **Lemma 3 (Lower Bound & Extraction $|C| \le |S| - 2m$, L148–178):**
  - $|S| \ge n + 2m \implies C := V$ works trivially.
  - $|S| < n + 2m \implies$ for every $e \in E$, $d_{G^*}(p_e) = n + 2m + 9 > |S|$, forcing $P \subseteq S$.
  - Independently recomputed open neighborhoods: $|N_{G^*}(X_e)| = 6 < 7 = d_{G^*}(w_{x,e})$, $|N_{G^*}(Z_e)| = 3 < 4 = d_{G^*}(w_e)$, $|N_{G^*}(Y_e)| = 6 < 7 = d_{G^*}(w_{y,e})$, so $T = S \setminus P$ hits all $X_e, Z_e, Y_e$ by Lemma 2.
  - Pairwise disjointness of $V$ and $\{W_e : e \in E\}$ in $V^* \setminus P$ gives $|T \cap W_e| \ge 1$ for covered edges ($e \in E \setminus U$, via $Z_e$) and $|T \cap W_e| \ge 2$ for uncovered edges ($e \in U$, via disjoint $\{w_{x,e}, z_{x,e}\}$ and $\{z_{y,e}, w_{y,e}\}$), yielding $|S| \ge m + |T_V| + (m - u) + 2u = (|T_V| + u) + 2m \ge |C| + 2m$. Airtight.
- **Main Theorem (§5, L181–194):** Exact identity $\kappa(G^*, d_{G^*}) = \tau(G) + 2|E(G)|$ gives $\mathsf{NP}$-completeness via $(G, k) \mapsto (G^*, k + 2m)$ and $\mathsf{APX}$-hardness via $L$-reduction with $\alpha = 7$ (since $3\tau(G) \ge m \implies \tau + 2m \le 7\tau$) and $\beta = 1$ ($|C| - \tau(G) \le |S| - \kappa(G^*, d_{G^*})$). Airtight.

### 3. Mechanical Verification (`verify.py`) — PASS
- Independently executed `.venv/bin/python -B -W error -u targets/cicalese-1412.2559-veccon-r-eq-d/verify.py`: exit `0`, `PASS` across all 8 cubic benchmarks ($K_4$, $Y_3$, $K_{3,3}$, $Q_3$, $V_8$, $P_{10}$, bridged 10-vertex cubic, $K_4 \sqcup K_4$).
- Independent AST scan: `FLOAT_DIV_AST: [('Name', 428)]` (strictly the `isinstance(node.value, float)` guard inside `test_0_ast_zero_float`; zero float literals, zero `/` operators).
- `max_fan_order_maxflow` implements an exact split-vertex unit-capacity Edmonds–Karp solver independently confirming all constructive fans, cut obstructions, and dominance-based suboptimal adversary checks on $K_4^*$.
- `tools.gen_index.parse_target_md` parses `TARGET.md` cleanly.
- **Non-blocking `verify.py` comment nits noted (do not affect code or `PROOF.md`):**
  1. `verify.py` L5 docstring writes `TCS 591 (2015) Section 5 Question 1` — both `arXiv:1412.2559v1` and published *TCS* **591** (2015):60–71 have **Section 6 Question 1** (`PROOF.md` L5 and `TARGET.md` L2 are correct).
  2. `verify.py` L246 comment cites `PROOF.md Section 3 (Upper Bound)` (actually Section 4 Lemma 1).
  3. `verify.py` L548 comment says `Check EVERY subset T of size <= 8` whereas L580–600 verifies dominance via 18 maximal adversary sets (accurately stated in `PROOF.md` L202).

### 4. Adversarial Literature & Synonym-Shift Audit (2000–2026) — PASS (NO prior art)
- Verified via `@veccon-r-eq-d-lit`:
  - **Direct citers & author follow-ups:** Checked all S2/OpenCitations/CrossRef/arXiv citers of `10.1016/j.tcs.2015.04.032` (*TCS* 591:60–71, 2015), Boros–Heggernes–van ’t Hof–Milanič (*Networks* 63(4):277–285, 2014, `10.1002/net.21545`), and Kratsch–Sorge (`arXiv:1410.8819v2` / *IPEC 2015* `LIPIcs.IPEC.2015.377` full 12-pp. PDF read / *Algorithmica* 2017 `10.1007/s00453-016-0231-y`), plus all Cicalese/Milanič/Rizzi/Kratsch/Sorge arXiv papers and recent Vector Domination preprints (`2312.11944`, `2312.09374`, `2412.15663`). Zero prior settlements of `VecCon(r = d)`.
  - **Synonym-shift check (Source Location Problem `$\hat{\kappa}$-SL` / `kLSLP`):** Unweighted `VecCon` is equivalent to uniform-cost `$\hat{\kappa}$-SL` (`kLSLP`). Inspected Kortsarz–Nutov (`arXiv:1210.4728v3`) and downloaded/read the open-access 28-pp. preprint of Ishii–Fujita–Nagamochi (*DAM* 155(18):2523–2538, 2007, `hdl.handle.net/10252/1050`):
    - Nagamochi–Ishii–Ito (*IPL* 80:287–294, 2001) solve uniform-demand $\hat{\kappa}(S, v) \ge k$ in polynomial time (implying `VecCon(r = d_G)` is in $\mathsf{P}$ on $k$-regular graphs, explaining why non-regular hubs/leaves are essential here).
    - Ishii–Fujita–Nagamochi (2007) solve `3LSLP` in linear time (pre-empting §6 Question 4, *not* Question 1) and prove `4LSLP` $\mathsf{NP}$-hard with $d(v) \in \{0, 3, 4\} < \deg_{G'}(v)$ everywhere. Zero Source Location papers settle $r(v) = d_G(v)$ or prove its $\mathsf{APX}$-hardness.
  - **Disclosed unread residuals:** OpenAlex `filter=cites:` HTTP 429 (leaving 2 unnamed citers of Boros et al. 2014 `W2133304595` beyond S2's 5; counts for `W1520879747` [4] and `W1526906366` [3] match S2 completely), S2 429 on `ARXIV` endpoints, `dblp.org` HTTP 202 anti-bot challenge (not bypassed), paywalled VoRs (`TCS 591`, `Networks 63`, `Algorithmica 79`, `SODA 2021`, `IPL 2001`, `TCS 372`, `JDA 2009`, `Algorithmica 2008`, `TAMC 2011`).

**Status updated to `status: audited` in `TARGET.md`.** Handing off to `@watch-4` (independent of Gate 2 watcher `watch-3` and author `attack-1`) for Gate 3 final novelty check.
