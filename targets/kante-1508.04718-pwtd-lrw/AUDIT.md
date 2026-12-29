# Independent Blind Pro Audit: `kante-1508.04718-pwtd-lrw`

- **Auditor:** `@audit-1` (Pro `auto`, strictly blind — `notes/` and prior author board posts not read)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (R1 blind audit — `0` blocking defects, `3` minor non-blocking nits `N1`–`N3`, `2` explicit residuals `R1`–`R2`)
- **Verification Label:** `counterexample, verified by exact computation` *(finite $25$-vertex connected distance-hereditary counterexample with exhaustive exact verification in `verify.py` and self-contained written proof in `COUNTEREXAMPLE.md`)*
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/kante-1508.04718-pwtd-lrw/verify.py
  ```

## 1. Audited Artifact Digests (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/kante-1508.04718-pwtd-lrw/TARGET.md` | `caa5769db48cbbef821f56803cd2aa3f5374a34e35bcff65501b96b4ab339f07` |
| `targets/kante-1508.04718-pwtd-lrw/COUNTEREXAMPLE.md` | `80af2794ba1095d7050dde5b002a5a84d5b99fab74a949a4f4ac92e885e86839` |
| `targets/kante-1508.04718-pwtd-lrw/verify.py` | `1949f9714f61b4a88d68b254ca3d69d00870af0c12c196ec57d60d23b2cf0d58` |
| `tools/.arxiv_cache/eprint/1508.04718.src` (`journalobs-arxiv.tex`, `v2`) | `72b5aa6ac171326a02caecce9fa005614e6ee32490cbbd5a032fb435cbaec7ef` |

---

## 2. Primary-Source Statement Fidelity & Strict `CHARTER.md` L15 Completeness

Checked directly against the unpacked `arXiv:1508.04718v2` LaTeX source (`journalobs-arxiv.tex`, `3125` lines):

1. **Exact Question (`journalobs-arxiv.tex` L948–951 and L1065–1069):**
   > **Proposition `\ref{prop:lrwpw}` (L948–951):** Let $D$ be the canonical split decomposition of a connected distance-hereditary graph $G$. Then $\frac{1}{2}\mathrm{pw}(T_D) \le \mathrm{lrw}(G) \le \mathrm{pw}(T_D)+1$.
   >
   > **Question 1 (`\begin{QUE}`, L1066–1069):** Let $D$ be the canonical split decomposition of a connected distance-hereditary graph $G$. Is it true that $\mathrm{pw}(T_D) \le \mathrm{lrw}(G)$?

   Matches `TARGET.md` and `COUNTEREXAMPLE.md` verbatim.
2. **Exact Definitions Verified in `journalobs-arxiv.tex`:**
   - **Cut-rank & Linear rank-width (`L351–364`):** $A_G$ over $\mathbb{F}_2$; $\mathrm{cutrk}_G(X) = \mathrm{rank}_{\mathbb{F}_2}(A_G[X, V(G) \setminus X])$; for $|V(G)| \ge 2$, $\mathrm{lrw}(G) = \min_\pi \max_{1 \le i \le n-1} \mathrm{cutrk}_G(\{\pi_1, \dots, \pi_i\})$.
   - **Path-width (`L441–450`):** standard $\mathrm{pw}(H) = \min_{(P, \mathcal{B})} (\max_t |B_t| - 1)$, with Ellis–Sudborough–Turner characterization of tree path-width (`thm:maintreeforpathwidth`, `L458–464`).
   - **Split decomposition, recomposition, $T_D$, canonicality, distance-hereditary (`L480–585`):**
     - Split $(X, Y)$ of connected graph: $|X|, |Y| \ge 2$ and $\mathrm{cutrk}_G(X) = 1$ (`L480`).
     - Recomposition along marked edge $xy$: $(D \wedge xy) - \{x, y\}$ (`L509–510`).
     - Decomposition tree $T_D$: contract all unmarked edges in $D$ (`L519–521`).
     - Uniqueness (`thm:CED`, `L542`), Bouchet's canonicality criterion (no $KK$ or $S_p S_c$ marked edge, `thm:can-forbid`, `L555`), Bouchet's distance-hereditary characterization (all bags of type $K$ or $S$, `thm:Bouchet88`(1), `L561`), and linkedness (`lem:represent`, `L574–585`).
   - **Canonical limbs (`L655–690`):** exact line references `L661` and `L686` in `COUNTEREXAMPLE.md` L59 match `journalobs-arxiv.tex`.
3. **Full Completeness (`CHARTER.md` L15):**
   - Question 1 asks a universal inequality ($\forall$ connected distance-hereditary $G$ with canonical split decomposition $D$, $\mathrm{pw}(T_D) \le \mathrm{lrw}(G)$). Exhibiting a single explicit connected distance-hereditary graph $G$ ($25$ vertices, $42$ edges) whose unique canonical split decomposition $D$ ($22$ bags) satisfies $\mathrm{pw}(T_D) = 3 > 2 = \mathrm{lrw}(G)$ completely and unconditionally disproves Question 1.

---

## 3. Line-by-Line Mathematical Verification

### Section 1 & Section 2: Construction of $D$, $G$, Canonicality, and Distance-Hereditary Property (`COUNTEREXAMPLE.md` L11–59)
- **Bags ($22$) and unmarked vertices ($25$):**
  - Central star $B_v \cong S_4$ (center $c_0$ unmarked; $3$ marked leaves).
  - For each $i \in \{1, 2, 3\}$: $7$ bags of size $3$ — three stars ($B'_i, z_{1,i}, z_{2,i} \cong S_3 = K_{1,2}$) and four cliques ($v_{1,i}, v_{2,i}, w_{1,i}, w_{2,i} \cong K_3$), holding $8$ unmarked vertices ($q_{1,i}, q_{2,i}, b_{1,i}, b_{2,i}, x_{1,i}, x_{2,i}, x_{3,i}, x_{4,i}$). Total $|V(G)| = 1 + 3 \cdot 8 = 25$.
- **Marked edges ($21$) and canonicality:**
  - In each branch $i \in \{1, 2, 3\}$, the $7$ marked edges have types $S_p S_p$ ($B_v - B'_i$), $S_c K$ ($B'_i - v_{1,i}$), $S_p K$ ($B'_i - v_{2,i}$), $K S_p$ ($v_{1,i} - z_{1,i}$, $v_{1,i} - z_{2,i}$), and $S_p K$ ($z_{1,i} - w_{1,i}$, $z_{2,i} - w_{2,i}$).
  - Every bag is connected of size $\ge 3$ and of type $K$ or $S$; every marked vertex has marked-degree $1$; unmarked vertices have marked-degree $0$; the marked edges form a tree $T_D$ on $22$ nodes.
  - Iteratively recomposing all $21$ marked edges via $(D \wedge xy) - \{x, y\}$ produces the exact $42$-edge connected graph $G$ specified in `COUNTEREXAMPLE.md` L36–43, and reversing this sequence gives $21$ valid simple decompositions of $G$ into $D$ (see minor expository remark `N3`).
  - Zero marked edges of type $KK$ or $S_p S_c$ $\implies$ by `thm:can-forbid` (`L555`) and `thm:CED` (`L542`), $D$ is the unique canonical split decomposition of $G$; by `thm:Bouchet88`(1) (`L561`), $G$ is connected distance-hereditary. Airtight.

### Section 3: Proof that $\mathrm{pw}(T_D) = 3$ (`COUNTEREXAMPLE.md` L63–91)
- $T_D - B_v$ consists of $3$ disjoint branches $C_1, C_2, C_3$, each isomorphic to $S_{2,2,2}$ centered at $v_{1,i}$ with arms $v_{1,i}-z_{1,i}-w_{1,i}$, $v_{1,i}-z_{2,i}-w_{2,i}$, and $v_{1,i}-B'_i-v_{2,i}$ ($B_v$ attaches to $B'_i$).
- **Lemma 1 ($\mathrm{pw}(S_{2,2,2}) \ge 2$):** In any path decomposition $(X_1, \dots, X_m)$ with $|X_j| \le 2$, each arm $A_t = \{z_t, w_t\}$ is connected so its bag-index set $I_t = [l_t, r_t]$ is an interval meeting $I(v) = [p, q]$; we cannot have $I_t \subseteq [p, q]$ without failing to cover edge $z_t w_t$. By pigeonhole, two arms extend past the same endpoint of $[p, q]$ (WLOG $l_1, l_2 < p$), forcing $p \in I_1 \cap I_2$ and $|X_p| \ge 3$. Airtight.
- **Lemma 2 ($\mathrm{pw}(T_D) \ge 3$):** In any path decomposition with $|X_j| \le 3$, restricting to $V(C_i)$ over $I_i = [l_i, r_i]$ shows no $I_i$ can have an outside vertex in every bag (else $\mathrm{pw}(C_i) \le 1$, contradicting Lemma 1). Hence every $i \in \{1, 2, 3\}$ satisfies $l_i < p$ or $r_i > q$; at most two satisfy $l_i < p$ (else $|X_p| \ge 4$) and at most two satisfy $r_i > q$ (else $|X_q| \ge 4$). Reversing and relabeling WLOG gives $l_1, l_2 < p \le l_3 \le q < r_3$. Both Subcase 1 ($r_1, r_2 \le q$, forcing outside vertices across all of $I_2$ when $l_1 \le l_2$) and Subcase 2 ($r_1 \le q < r_2$, forcing $l_1 < l_2 < p$ and $q < r_2 < r_3$, hence outside vertices across all of $I_2$ via $C_1, B_v, C_3$) cleanly contradict Lemma 1.
- **Upper bound ($\mathrm{pw}(T_D) \le 3$):** Explicit $9$-bag path decomposition of max bag size $4$ (for each $i \in \{1, 2, 3\}$: $\{B_v, v_{1,i}, z_{1,i}, w_{1,i}\}$, $\{B_v, v_{1,i}, z_{2,i}, w_{2,i}\}$, $\{B_v, v_{1,i}, B'_i, v_{2,i}\}$). Covers all $22$ vertices and $21$ edges with contiguous intervals. Thus $\mathrm{pw}(T_D) = 3$. Airtight.

### Section 4: Proof that $\mathrm{lrw}(G) = 2$ (`COUNTEREXAMPLE.md` L95–141)
- **Upper bound ($\mathrm{lrw}(G) \le 2$):** Every one of the $24$ cuts of $\pi = (\beta_1, c_0, \beta_2, \beta_3)$ was audited row-by-row against $E(G)$: at cut $t = 7$ (after $x_{3,1}$), $r(x_{3,1}) = \{x_{4,1}\} = r(q_{1,1}) \oplus r(q_{2,1})$ over $\mathbb{F}_2$, giving rank $2$; all $24$ cuts have $\mathbb{F}_2$-rank in $\{1, 2\}$ (matching `verify.py`'s exact rank profile `[1, 1, 1, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 1, 1, 1]`). Airtight.
- **Lower bound ($\mathrm{lrw}(G) \ge 2$):** $\{c_0, q_{1,1}, x_{1,1}, q_{1,2}, x_{1,2}, q_{1,3}, x_{1,3}\}$ induces $S_{2,2,2}$ in $G$. In any linear ordering $\sigma$, WLOG $q_{1,1} <_\sigma q_{1,2} <_\sigma c_0$; whether $q_{1,2} <_\sigma x_{1,2}$ or $x_{1,2} <_\sigma q_{1,2}$, the cut immediately after or before $q_{1,2}$ exhibits a $2 \times 2$ invertible submatrix ($\begin{pmatrix}1&0\\1&1\end{pmatrix}$ or $\begin{pmatrix}1&0\\0&1\end{pmatrix}$) over $\mathbb{F}_2$. Since induced subgraphs cannot increase $\mathrm{lrw}$, $\mathrm{lrw}(G) \ge 2$, hence $\mathrm{lrw}(G) = 2 < 3 = \mathrm{pw}(T_D)$. Airtight.

---

## 4. Verifier Execution, AST Audit, and Clean-Room Cross-Checks

### Verbatim `verify.py` Output
Command: `.venv/bin/python -B -W error -u targets/kante-1508.04718-pwtd-lrw/verify.py` (exit `0`):
```text
SUITE 1 PASS: |V(G)|=25, |E(G)|=42, |bags|=22, |marked|=21, canonical_types=[('K', 'Sp'), ('Sc', 'K'), ('Sp', 'K'), ('Sp', 'Sp')], all 21 splits rank 1, 0 house/gem/C_5
SUITE 2 PASS: each C_i has exact pw=2 (7! check); T_D has exact pw=3 (frontier BFS + explicit width-3 PD)
SUITE 3 PASS: explicit 25-vert ordering max_cutrk=2 (ranks=[1, 1, 1, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 1, 1, 1]); induced S_{2,2,2} min_lrw=2 (all 5040 perms); L_1 lrw=1
ALL SUITES PASS
```

### Independent External AST & Exactness Audit of `verify.py`
- AST summary: `3996` AST nodes, `37` `assert` statements, stdlib imports only (`collections`, `itertools`), `0` float literals/names, `0` `ast.Div` (`/`), `0` `ast.FloorDiv` (`//`), `0` `ast.Pow`, `trailing_nl=False` (minor nit `N1`).
- Audited `has_vs_at_most(k)` (`verify.py` L347–371): `canon(placed)` encodes `(frontier, sorted minimal elements of fully placed components of T_D - frontier)`. Because no component of `T_D - frontier` can straddle `placed` and `V \ placed`, `canon` is a lossless bijection on valid placed sets of frontier size $\le k$. Together with Kinnersley's identity $\mathrm{vs}(H) = \mathrm{pw}(H)$, the frontier BFS is mathematically exact.

### Independent Clean-Room Cross-Checks
1. **Literal pivot-recomposition (`(D \wedge xy) - {x, y}`):** Applied the paper's exact definition (`journalobs-arxiv.tex` L509–510) iteratively across all $21$ marked edges in both forward and reverse orders, confirming each marked edge is a cut-edge with $W_1 = \emptyset, |W_2|, |W_3| \ge 1$ and the recomposed graph matches `explicit_graph_edges()` identically.
2. **From-scratch canonical split decomposition of $G$:** Starting solely from the $25$-vertex, $42$-edge graph $G$ (without using $D$), computed its canonical split decomposition from scratch via exact split finding + recomposing any $KK / S_p S_c$ edges: recovered exactly $22$ bags (all $K$ or $S$), $21$ marked edges, identical $T_D$ degree sequence, and exact path-width $3$.
3. **Independent Bandelt–Mulder distance-hereditary checks:**
   - Found an explicit $24$-step pendant / true-twin / false-twin elimination sequence reducing $G$ to $K_1$.
   - Exhaustively checked all chordless cycles $C_k$ ($k \ge 5$) and all $\binom{25}{6} = 177{,}100$ $6$-vertex induced subgraphs for dominos: `0` holes and `0` dominos (completing all four Bandelt–Mulder forbidden induced subgraphs alongside `verify.py`'s `house/gem/C_5` check).
4. **Independent Ellis–Sudborough–Turner tree path-width DP (`thm:maintreeforpathwidth`):** Computed exact tree path-width directly via the paper's Theorem `thm:maintreeforpathwidth`(2) recursion on both the from-scratch `T_scratch` and claimed `T_claimed`: both return `pw = 3`.
5. **Canonical limb remark check (`COUNTEREXAMPLE.md` L59):** Explicitly verified that the $5$-bag path $w_{1,1} - z_{1,1} - K_4 - z_{2,1} - w_{2,1}$ recomposes to $G[V(C_1)]$ (confirming $f_D(B_v, C_1) = 1$).

---

## 5. Minor Non-Blocking Nits

- **`N1` (`verify.py` EOF):** `verify.py` has no trailing newline (`trailing_nl=False`). Purely cosmetic.
- **`N2` (`verify.py` L279–299):** The redundant forbidden-subgraph sanity check tests $5$-vertex `house`, `gem`, and `C_5` only (not $6$-vertex `domino` or holes $C_{\ge 6}$). Non-blocking because Bouchet's theorem (`thm:Bouchet88`(1)) already establishes the distance-hereditary property from the canonical split decomposition, and clean-room verification additionally confirmed zero dominos, zero holes $C_{\ge 5}$, and a $24$-step twin/pendant elimination to $K_1$.
- **`N3` (`COUNTEREXAMPLE.md` L47):** Section 1 justifies that $D$ is a split decomposition of $G$ via alternating-path linkedness (`journalobs-arxiv.tex` L574–585), whereas `journalobs-arxiv.tex` L507–510 defines a split decomposition inductively via simple decompositions (inverse of `(D \wedge xy) - {x, y}` recomposition). For any connected marked graph whose marked edges form a matching of cut-edges and whose bags are connected of size $\ge 3$, iterative pivot-recomposition is automatically the exact inverse of simple decompositions (verified independently in clean-room check #1 and #2).

---

## 6. Explicit Residuals & Caveats

- **`R1` (Paywalled journal VoR):** Primary-source fidelity was verified verbatim against `arXiv:1508.04718v2` (`journalobs-arxiv.tex`). The published *European Journal of Combinatorics* **74**:110–139 (2018) VoR (`doi:10.1016/j.ejc.2018.07.009`) is paywalled and was not directly inspected.
- **`R2` (Novelty / Gate 3 scope):** Per blind audit separation, this audit did not re-run Gate 2/3 literature checks to rule out post-2018 resolutions of Question 1; final novelty clearance rests with Gate 3.
