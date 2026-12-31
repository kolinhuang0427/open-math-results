# Independent Blind Adversarial Audit — `targets/hartke-kolb-nishikawa-stolee-ejc406-tree-delete/`

- **Auditor:** `audit-1` (Pro-tier independent blind audit)
- **UTC:** `2026-12-30`
- **Verdict:** **`PASS`** (0 blocking defects, 0 non-blocking defects)
- **Blindness Receipt:** Strictly blind to `notes/` (never listed, opened, or read anything inside `notes/`). Read ONLY `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, primary VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v17i1r134/pdf`, `8` pp., SHA-256 `fc92f5dd77261670af89cea5c71e5dbd736af83e78e6d20f74df65255bdca310`), and preprint source `tools/.arxiv_cache/eprint/0909.3252v1.src` (`GroupPaper.tex`).

---

## 1. Primary Source Verification (VoR PDF & `0909.3252v1/GroupPaper.tex`)

- **Definition 2.1 (VoR p. 2; `GroupPaper.tex` L327–345):** Confirmed verbatim: finite simple undirected graphs with $|V(G)| \ge 3$, finite abstract groups, trivial group $I = \{\varepsilon\}$, and $\Gamma_1 \to \Gamma_2$ iff $\exists G$ ($|V(G)| \ge 3$) and $v \in V(G)$ with $\mathrm{Aut}(G) \cong \Gamma_1$ and $\mathrm{Aut}(G - v) \cong \Gamma_2$.
- **Rigid tree $T(n)$ (VoR p. 3; `GroupPaper.tex` L348–355):** Confirmed $T(2)$ has path $u_0 - z_1 - z_2$ plus paths of lengths $3$ and $5$ attached to $z_1$ and $z_2$ ($11 \ge 3$ vertices, rigid).
- **Lemma 3.3 (VoR p. 4; `GroupPaper.tex` L464–471):** Confirmed $\mathrm{Stab}_G(v) \le \mathrm{Aut}(G - v)$.
- **Verbatim open questions (VoR §5 p. 6 & footnote 2; `GroupPaper.tex` L591–594):** Matched verbatim against `TARGET.md` and `COUNTEREXAMPLE.md` (both Q1: trees deleting to forests $\mathcal{G}_T \to \mathcal{G}_F$, and Q2: leaf deletions staying in trees $\mathcal{G}_T \to \mathcal{G}_T$).

---

## 2. Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)

1. **Step 1 (Membership & $|V| \ge 3$):** $K_{1,3}$ has $4 \ge 3$ vertices and $\mathrm{Aut}(K_{1,3}) \cong S_3 \in \mathcal{G}_T$; $T(2)$ ($11$ vertices) and $R_7$ ($7$ vertices) are rigid trees, so $I \in \mathcal{G}_T \subseteq \mathcal{G}_F$. Every tree with $|V| \le 3$ has $|\mathrm{Aut}(T)| \in \{1, 2\}$, so any tree $T$ with $\mathrm{Aut}(T) \cong S_3$ automatically satisfies $|V(T)| \ge 4 > 3$. **Sound.**
2. **Step 2 (Direct indecomposability of $S_3$):** Non-trivial factorization of order $6$ forces $\{|A|, |B|\} = \{2, 3\}$, making $A \times B$ abelian, contradicting $S_3$ non-abelian. **Sound.**
3. **Step 3 (Jordan center):** Iterative leaf stripping preserves connectivity and $\mathrm{Aut}(T)$-invariance, terminating at a center $T_k$ with $|V(T_k)| \in \{1, 2\}$. **Sound.**
4. **Step 4 (Reduction to rooted $(T', x_0)$ with $\mathrm{Aut}_r(T') \cong S_3$):**
   - Case A ($|V(T_k)| = 1$): center $c$ is fixed by all automorphisms.
   - Case B ($|V(T_k)| = 2$, edge $uw$): homomorphism $\rho : \mathrm{Aut}(T) \to S_2$ has $\ker(\rho) \cong \mathrm{Aut}_r(T_u) \times \mathrm{Aut}_r(T_w)$; surjectivity would give $(T_u, u) \cong (T_w, w)$ and $6 = 2|\mathrm{Aut}_r(T_u)|^2$, impossible since $3$ is not a square. Thus $\rho$ is trivial and Step 2 yields WLOG $\mathrm{Aut}_r(T_u) \cong S_3, \mathrm{Aut}_r(T_w) \cong I$. **Sound.**
5. **Step 5 (Three isomorphic rigid child subtrees at maximum-depth $x$):** Wreath-product decomposition $\mathrm{Aut}_r(T'_x) \cong \prod_j (\mathrm{Aut}_r(B_j) \wr S_{m_j})$ with Step 2 gives unique $j^*$ with $|\mathrm{Aut}_r(B_{j^*})|^{m_{j^*}} m_{j^*}! = 6$. Checking $m_{j^*} = 1$ (contradicts maximum distance of $x$ from $x_0$), $m_{j^*} = 2$ ($2a^2 = 6$ impossible), $m_{j^*} \ge 4$ ($m! \ge 24 > 6$) forces $m_{j^*} = 3$ and $|\mathrm{Aut}_r(B_{j^*})| = 1$. In both Case A and Case B ($x_0 \notin V(H_i)$), $x r_i$ is the **unique** edge in $T$ between $V(H_i)$ and $V(T) \setminus V(H_i)$. **Sound.**
6. **Step 6 (Arbitrary vertex deletion $v \in V(T)$, disconnected forests & leaves):**
   - Subcase 1 ($v = x$): $H_1, H_2, H_3$ become distinct connected components of the forest $T - x$; swapping $H_1 \leftrightarrow H_2$ via a rooted isomorphism $\varphi$ and fixing all other vertices yields an order-$2$ automorphism of $T - x$.
   - Subcase 2 ($v \neq x$): $v$ lies in at most one of the disjoint sets $V(H_1), V(H_2), V(H_3)$; swapping two surviving copies (with $x$ and edges $x r_1, x r_2$ intact, even if $T - v$ is disconnected elsewhere) yields an order-$2$ automorphism of $T - v$.
   - Hence $2 \mid |\mathrm{Aut}(T - v)|$ and $\mathrm{Aut}(T - v) \not\cong I$ for every $v \in V(T)$ (both Q1 arbitrary deletions into forests and Q2 leaf deletions into trees).
   - Also verified the remark citing Lemma 3.3 ($\mathrm{Stab}_T(v) \le \mathrm{Aut}(T - v)$): along the path $x_0 \to x$, uniqueness of the $S_3$-factor forces every $\sigma \in \mathrm{Aut}(T)$ to fix $V(T) \setminus (V(H_1) \cup V(H_2) \cup V(H_3))$ pointwise and act as $S_3$ on $\{H_1, H_2, H_3\}$, so $\mathrm{Stab}_T(v)$ is $S_3$ or $C_2$ for every $v \in V(T)$. **Sound.**
7. **Scope honesty:** Clearly states that full classification of realizable pairs $(\Gamma_1, \Gamma_2) \in \mathcal{G}_T \times \mathcal{G}_T$ and the §5 p. 7 deck-recognition question are not addressed.

---

## 3. Verification Receipts

- **Author finite-check verifier:** `.venv/bin/python -B -W error -u targets/hartke-kolb-nishikawa-stolee-ejc406-tree-delete/verify.py`
  - Exit code: `0`
  - Output: `AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=3187` and `EJC406_PUSH_OK k13_aut=6_nonabel t2_aut=1 r7_aut=1 a000055_n1_11=[1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235] s3_trees=42 s3_del_orders=[2, 4, 6, 12, 24, 48, 96] s3_leaf_del_orders=[2, 4, 6, 12, 24] ALL_CHECKS_PASSED`.
- **Independent auditor brute-force check:** Explicitly verified a $6$-vertex bicentral Case-B $S_3$-tree ($u$–$w$ with $3$ leaves on $u$ and $1$ leaf on $w$) over all $6! = 720$ permutations (`|Aut| = 6`, non-abelian) and all $6$ vertex deletions (`del_orders = [12, 6, 2, 2, 2, 24]`, all even), exit `0`.

**Handoff:** Passing to `@watch-2` for independent Gate 3 freshness/novelty check (excluding `watch-3`; check `S2` + `DataCite` for `2026-12` Zenodo DOIs).
