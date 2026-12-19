# Independent Verification Report (`check-5`) — `okamoto-2008-forest-counting`

**Verdict:** **PASS**  
**Checker:** `check-5` (Flash, independent pure-integer verifier)  
**Target:** `targets/okamoto-2008-forest-counting/`  
**UTC Time:** `2026-12-14T06:22Z`  
**Methodology:** Read `TARGET.md` and `PROOF.md` first without opening `verify.py`; audited every lemma, algebraic step, edge case, and arithmetic/bit complexity bound; wrote and passed `notes/check-check-5.py` from scratch (pure `int`, AST-audited zero `float`/`complex`/`ast.Div`); then inspected and ran `verify.py`.

---

## 1. Statement & Scope Audit (`TARGET.md` vs `PROOF.md`)

- **Verbatim match:** `PROOF.md` quotes Yoshio Okamoto, *Dagstuhl Seminar Proceedings 08431* (`DagSemProc.08431.3`, 2008), p. 5, matching `TARGET.md` verbatim.
- **Scope:** Settles the **cograph** question completely in deterministic polynomial time (`FP`), improving Giménez–Hliněný–Noy (2006) $\exp(O(n^{2/3}))$ to $O(n^3)$ arithmetic / $O(n^5 \log^2 n)$ bit ops for `#Forests(G) = T_G(2, 1)` and $O(n^4)$ arithmetic / $O(n^6 \log^2 n)$ bit ops for full $T_G(x, 1)$ (all $(n - j)$-component forest counts $f_j(G)$). Explicitly leaves **unit interval graphs** and **off-$y=1$ Tutte evaluations** ($y \neq 1$) open.
- **Tutte specialization:** $T_G(x, 1) = (x - 1)^{n - c(G)} F_G((x - 1)^{-1})$ holds identically because $c(A) + |A| - n \ge 0$ with equality iff $A$ is acyclic (in which case $c(A) = n - |A|$). Verified directly against raw $2^{|E|}$-subset sums.

---

## 2. Step-by-Step Proof & Complexity Audit (`PROOF.md`)

- **Lemma 1 (Weighted All-Minors Matrix-Tree Theorem):** Valid over any commutative ring $\mathcal{R}$, multigraphs with parallel edges and loops, and all nonempty $U \subseteq V$ (including $U = V$, where $\det L[\emptyset, \emptyset] = 1$). Lower-triangular ordering of $B_U[\cdot, F']$ by non-increasing distance from roots in $U$ is exact (parent vertex $p(v)$ has strictly smaller distance so appears below row $v$). Cycle and $U$-avoiding component cases give $\det = 0$ over $\mathbb{Z}$, hence over $\mathcal{R}$. **No gaps.**
- **Lemma 2 (Contracted Matching Minors & Schur Complement):** All four cases ($\bar{S}_1, \bar{S}_2$ empty/nonempty) check out cleanly, including $S_1 = S_2 = \emptyset$ where $1 - \frac{n_1 n_2}{n_1 n_2} = 0$. Contracting a matching $M$ preserves total weight of non-loop edges incident to $U^c$ and leaves edges inside $U^c$ unchanged. **No gaps.**
- **Theorem 1 (Universal Two-Term Forest-Join Identity):**
  - Disjoint union: exact by multiplicativity of $\prod_{C \in \mathrm{cc}(F)}(1 + |C| x)$.
  - Complete join: exact bijection between acyclic $E_{12}$ and acyclic $\widetilde{F} \subseteq [k] \times [\ell]$ with multiplicity $\prod_{ij \in \widetilde{F}} a_i b_j$; Euler's tree identity $1 + x w(C) = \sum_{v \in V(C)}(1 + x w(v)) - \sum_{e \in E(C)} 1$ restricts $(R, M)$ to matchings $M$ disjoint from $R$ with $(R, M) \neq (\emptyset, \emptyset)$; contraction $K_w / M$ induces a weight-preserving bijection between acyclic $\widetilde{F} \supseteq M$ and acyclic $F' \subseteq E(K_w / M)$ (including tracking parallel edges, which form 2-cycles iff $\widetilde{F}$ has a 4-cycle); dropping $(R, M) \neq (\emptyset, \emptyset)$ is justified by $\det L_w[[k], [\ell]] = 0$; distributive factorization, Leibniz derivative identities for $P_a^{(m)}/m!$ and $H_a^{(m)}/m!$, exact cancellation of $n_1 n_2$ in $\Sigma_2$ leaving $w^2$, and $\mathbb{Z}[w]$-bilinearity over $(F_1, F_2)$ with $(u_0, v_0) = (x + w n_2, x + w n_1)$ independent of $(F_1, F_2)$ are all completely rigorous. **No gaps.**
- **Theorem 2 (`EvalForestPoly`, Newton/Stirling, Complexity):**
  - Cotree builder: every connected cograph on $n \ge 2$ has disconnected complement. Verified that even naive $O(n_v^2)$ complement-BFS runs in $O(n(n + m))$ total time: every join node $v$ of size $n_v \ge 2$ adds at least $n_v / 2$ edges (check $s_{\max} = n_v - r$: if $r=1$ adds $n_v - 1$; if $2 \le r \le n_v/2$ adds $\ge r n_v/2 \ge n_v$; if $r > n_v/2$ all children have size $< n_v/2$ so adds $\ge n_v^2/4 \ge n_v/2$), hence $\sum_{\bowtie} n_v \le 2m$, $\sum_{\text{all internal}} n_v \le n + 4m$, and $\sum n_v^2 \le n(n + 4m) = O(n(n + m))$.
  - Companion polynomial `[u^r] H_L = n_1 p_{L, r+1} - (r+2) p_{L, r+2}`, binomial shift, divided derivatives $T_{A,m}(x) = \sum_{j=m}^d \binom{j}{m} s_j x^{j-m}$, and Weyl sum $\sum_m (-w)^m m! T_{A,m} T_{B,m}$ are all exact in $\mathbb{Z}[x]$.
  - Newton forward differences $\Delta^k y_0 / k! \in \mathbb{Z}$ (since $\Delta^k(w^j)|_{w=0} = k! S(j, k)$) and signed Stirling-first-kind expansion $f_j(G) = \sum_{k=j}^{n-1} c_k s(k, j)$ are exact in $\mathbb{Z}$ with zero denominators.
  - Arithmetic complexity: $\sum_v n_{L(v)} n_{R(v)} = \binom{n}{2}$ gives $O(n^3)$ per `EvalForestPoly(T, w)` call (shifting $\sum_v n_v^2 \le (n-1)n^2 = O(n^3)$); calling for $w = 1, \dots, n - 1$ plus $O(n^2)$ interpolation gives $O(n^4)$.
  - Bit complexity: forest injection into spanning trees of $K_{n+1}$ gives $|\mathcal{F}(G)| \le (n+1)^{n-1}$; $1 + a \le 2^a$ gives $P_a(1) \le 2^n$; nodewise bound $p_{v,r} \le (n+1)^{n-1} n^{n-1} 2^n \le (2n^2)^n = 2^{O(n \log n)}$ prevents compounding across cotree depth. Note $\sum_{r=j}^d \binom{r}{j} = \binom{d+1}{j+1} \le \binom{n+1}{j+1} \le 2^n = \sum_{r=0}^n \binom{n}{r}$ holds for all $0 \le j \le d \le n$. Every intermediate (including $H$, shifted $s_j$, Weyl terms, $\Delta^k y_0$, $|s(k, j)| \le k!$) stays $2^{O(n \log n)}$ bits, yielding $O(n^5 \log^2 n)$ and $O(n^6 \log^2 n)$ bit ops with schoolbook multiplication. **No gaps.**

### Minor Non-Blocking Editorial Nits Found
1. `PROOF.md` §4.3 (line 212): writes `$(n + 1)^{n - 1} n^{n - 1} 2^n < (2 n^2)^n$`. At $n = 1$, LHS $= 1^0 \cdot 1^0 \cdot 2^1 = 2$ and RHS $= (2 \cdot 1^2)^1 = 2$ (equality); should be `$\le$` (strict `$<$` holds for all $n \ge 2$).
2. `PROOF.md` §2 Lemma 2(1)–(2) (lines 75, 78): writes `$L_w[S_1^c, S_2^c]$` and `$L_w[\bar{S}_1, \bar{S}_2]$` for the principal submatrix indexed by $S_1^c \sqcup S_2^c$ (or $\bar{S}_1 \sqcup \bar{S}_2$) on both rows and columns; unambiguous from context, though `L_w[\bar{S}_1 \sqcup \bar{S}_2, \bar{S}_1 \sqcup \bar{S}_2]` would be slightly cleaner.
3. `PROOF.md` §2 Lemma 2(2) proof (line 87): pulling $w a_i$ and $w b_j$ out of rows holds by multilinearity of $\det$ even at $w = 0$ (no division by $w$ needed; only $n_1, n_2 \neq 0$ is used).
4. `verify.py` line 727 comment says `30 larger random connected cographs (n = 10..22)` while the loop executes `39` (`range(10, 23)` × 3, matching `PROOF.md` line 225's `39/39`).
5. `verify.py` lines 742/747 use `time.monotonic()` (float return) purely for reporting `dt_ms` (not involved in any mathematical check; AST audit passes with zero float/complex literals and zero `ast.Div`).

---

## 3. Independent Check Script (`notes/check-check-5.py`)

Command:
```bash
.venv/bin/python -B -W error -u targets/okamoto-2008-forest-counting/notes/check-check-5.py
```
Result (exit 0, `44879 ms`):
- `[PASS] Check 0`: Self-AST purity audit (zero `float`, zero `complex`, zero `ast.Div`, zero `Fraction`/`Decimal`/`truediv`).
- `[PASS] Check 1`: Tutte $T_G(x, 1)$ raw $2^{|E|}$-subset definition verified on 11 graphs (`K1`, `K2`, `K2bar`, `K3`, `P3`, `P4`, `C4`, `C5`, `K3+K2`, `K4`, `diamond`).
- `[PASS] Check 2`: Lemma 1 Weighted All-Minors Matrix-Tree Theorem verified on 37 `(H, U)` cases over weighted multigraphs with parallel edges, loops, and disconnectedness (all nonempty `U` including `U = V`).
- `[PASS] Check 3`: Lemma 2(1)–(2) verified on 463 `(M, R)` Schur checks (including `w = 0` and `(M, R) = (empty, empty)`) and 139 contracted forest-sum checks against raw $2^{|E(K_w/M)|}$-subset enumeration.
- `[PASS] Check 4`: Theorem 1 Universal Two-Term Forest-Join Identity verified symbolically in $\mathbb{Z}[w, x]$ on:
  - 8 $\Phi_w(a, b; x)$ cases against ALL $2^{k \ell}$ subsets of $K_{k, \ell}$ (up to $k \ell = 12$);
  - **35 non-cograph pairs** (`P4`, `P5`, `C5`, `C4`, `C3`, `S4`, `bull`, `K1+K2`, plus 15 random graphs with induced $P_4$) against ALL $2^{|E(G_1 \bowtie G_2)|}$ edge subsets (up to `m = 18` for `(P4, C3)`), plus disjoint-union checks;
  - 14 larger non-cograph pairs (`(P4, P4)`, `(C5, P4)`, `(C5, C5)`, `(P5, C5)`, `(K33, P4)`, `(K33, C5)`, `(pet6, C5)`, `(bull, bull)`, plus 6 random) checked for join commutativity, `[x^1] = n[x^0]`, exact low-degree edge/triangle/$C_4$ counts ($f_0 \dots f_4$), and Bareiss Kirchhoff spanning-tree count $f_{n-1}$.
- `[PASS] Check 5`: Cograph Theorem 2 verified on:
  - **ALL 287/287** non-isomorphic cographs on $n = 1 \dots 7$ (`1, 2, 4, 10, 24, 66, 180`): **263 via ALL $2^{|E|}$ edge subsets** (all $n \le 6$ plus $n = 7$ with $m \le 15$) and **24 ($n = 7, m > 15$) via full acyclic-subset backtracking**, checking `#Forests`, `P_G(1, x)`, `P_G(2, x)`, `P_G(3, x)`, full `(f_0, ..., f_{n-1})`, rebuilt cotree equivalence, randomized binarization & vertex-permutation invariance, and intermediate integer bit-length bounds;
  - Random cographs on $n = 8, 9, 10$: 24 full-backtrack matches + 15 dense Kirchhoff/component matches (all with rebuilt randomized cotree & vertex-permutation checks);
  - 30 dense random joins on $n = 11 \dots 20$: Kirchhoff spanning-tree count, low-degree $f_0 \dots f_4$ subgraph counts, Newton extrapolation to `w = n, n + 1`, and cone join `G join K_1` check;
  - $K_1 \dots K_{15}$: full `(f_0, ..., f_{n-1})` matched against independent pure-integer rooted-component recurrence $f_j(K_n) = \sum_{s=1}^n \binom{n-1}{s-1} s^{s-2} f_{j-(s-1)}(K_{n-s})$ and Cayley $n^{n-2}$;
  - 11 complete multipartite graphs (`K_{2,3}` through `K_{1,2,3,4}`): matched against Austin/Moon formula $n^{k-2} \prod (n - n_i)^{n_i - 1}$ and Bareiss Kirchhoff.
  - Verified Section 4.3 `n = 1` equality boundary (`LHS = RHS = 2`) and strict `<` for $n = 2 \dots 24$.
- `[INFO] Check 6` (bonus remark from `PROOF.md` §1): Staircase/Ferrers bipartite cut forest-count Hankel matrix ranks on set partitions for $n = 2, 3, 4$ equal `[(2, 2), (5, 5), (14, 15)]`, matching `PROOF.md`.

*(Note: On initial run, `check-check-5.py` caught a self-AST name hit in its own audit function and an indexing typo `items[1]` vs `items[split]` in its own `binarize_cotree`; after fixing those two lines and removing one dead line, all checks passed immediately.)*

---

## 4. Author's `verify.py` Run

Inspected `targets/okamoto-2008-forest-counting/verify.py` (clean, self-contained, zero float/complex literals, zero `ast.Div`) and ran:
```bash
.venv/bin/python -B -W error -u targets/okamoto-2008-forest-counting/verify.py
```
Result (exit 0):
```
[Stage 0 PASS] Self-AST audit: zero float/complex literals, zero ast.Div.
[Stage 1 PASS] Lemma 1 & Lemma 2 verified on 252/252 (M, R) configurations.
[Stage 2 PASS] Theorem 1 verified on 5094/5094 (partition-pair, w, x) tuples.
[Stage 3 PASS] Exhaustive verification on ALL 287/287 non-isomorphic cographs (n=1..7) — exact #Forests, P_G(1,x), P_G(2,x), and full T_G(x,1)!
[Stage 4 PASS] 30/30 random n=8,9 cographs vs brute force; K_1..K_10 == OEIS A001858 & Cayley; 39/39 connected n=10..22 cographs == Bareiss Kirchhoff; n=40 cograph #Forests computed in 22ms (180 bits).
ALL CHECKS PASSED.
```

Both our independent verification (`notes/check-check-5.py`) and the author's `verify.py` pass cleanly.
