# Blind Audit Report: `ahlmrz-1609.01510-uds-akl04-boundary`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary sources `arXiv:1609.01510v1` and `arXiv:1506.00202v1` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against both primary sources:

1. **AbouEisha, Hussain, Lozin, Monnot, Ries, Zamaraev (`arXiv:1609.01510v1`, *Algorithmica* 80:2799–2817, 2018):**
   - Exact operator $\Phi(G)$ (called $Q(G)$ in `1609.01510v1` §4 L588–594): subdivision graph $S(G)$ with both $V(G)$ and $E(G)$ turned into cliques; $\Phi^*(X) = Q^*(X)$ is its hereditary closure.
   - Verified verbatim `lem:cw` (`main.tex` L619–645), `lem:gamma` (`main.tex` L936–949, finite $11$-graph characterization $\Phi^*(\mathcal{G}) = \mathrm{Free}(N)$), `thrm:boundary` (`main.tex` L1051–1078, $\Phi^*(\mathcal{S})$ is a boundary class for $\mathrm{UDS}$ assuming $\mathsf{P} \neq \mathsf{NP}$), and the open question in §Conclusion (`main.tex` L1348–1352): whether the other two `AKL04` boundary classes for $\mathrm{Minimum Dominating Set}$ can also be transformed via Lemma `lem:Q` into boundary classes for $\mathrm{Upper Dominating Set}$.
2. **Alekseev–Korobitsyn–Lozin (2004) / Malyshev (`arXiv:1506.00202v1` L186–201):**
   - Verified verbatim the definitions of $\mathcal{S}$ (forests with $\le 3$ leaves per component), $\mathcal{T}$ (line graphs of graphs in $\mathcal{S}$), $\mathcal{Q}_{\mathrm{DS}}$ (hereditary closure of $\{\Psi(H) : H \in \mathcal{S}\}$, split graphs with $V(H)$ a clique and $E(H)$ independent), and Malyshev's $\mathcal{Q}^*$ (hereditary closure of $\{Q_{\mathrm{M}}^*(H) : H \in \mathcal{S}\}$, contracting degree-$3$ vertices into triangles on incident edges).
3. **Scope Honesty:** `TARGET.md` L41–44 explicitly excludes other boundary classes for $\mathrm{UDS}$ outside $\Phi^*(\mathcal{G})$, non-`lem:Q` reductions, and the separate first open question of `1609.01510v1` L1342–1346 (recently settled by Hussain `arXiv:2612.09553v1`, confirmed via web search).

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §2 Lemma 1 (`L29–36`) | $F \subseteq G \implies \Phi(F) \subseteq_{\mathrm{ind}} \Phi(G)$ | **PASS.** Exact: taking $A = V(F) \sqcup E(F) \subseteq V(\Phi(G))$ preserves both cliques and all vertex-edge incidences. |
| §3 Theorem 1 (`L42–71`) | $\Phi^*(\mathcal{S}) \subsetneq \Phi^*(\mathcal{T})$ and $\Phi^*(\mathcal{S}) \subsetneq \Phi^*(\mathcal{Q}_{\mathrm{DS}}) = \Phi^*(\mathcal{Q}^*) = \Phi^*(\mathcal{G})$; hence none of $\Phi^*(\mathcal{T}), \Phi^*(\mathcal{Q}_{\mathrm{DS}}), \Phi^*(\mathcal{Q}^*)$ is a boundary class for $\mathrm{UDS}$ (assuming $\mathsf{P} \neq \mathsf{NP}$) | **PASS.** Part 1: $P_1 \cong L(P_2)$, $P_\ell \cong L(P_{\ell+1})$, and deleting $\{e_1, e_2\}$ from $L(S_{a,b,c+1})$ leaves $S_{a,b,c}$ centered at $e_3$ with arms $a, b, c$; Lemma 1 yields $\Phi^*(\mathcal{S}) \subseteq \Phi^*(\mathcal{T})$. Part 2: $\Delta(P_n) \le 2$ gives $K_n = \Psi(P_n)[V(P_n)] = Q_{\mathrm{M}}^*(P_n)[V(P_n)] \in \mathcal{Q}_{\mathrm{DS}} \cap \mathcal{Q}^*$, and $G \subseteq K_{|V(G)|}$ with Lemma 1 gives $\Phi^*(\mathcal{Q}_{\mathrm{DS}}) = \Phi^*(\mathcal{Q}^*) = \Phi^*(\mathcal{G})$. Strictness: $K_3 = L(K_{1,3}) \in \mathcal{T}$, $\overline{\Phi(K_3)} \cong 3K_2$, so every $2$-clique partition $(U, W)$ splits the $3$ non-edges ($|U|=|W|=3$) and induces cross-edge graph $C_6$, impossible in the forest $S(F)$ ($F \in \mathcal{S}$). Thus $\Phi(K_3) \in \Phi^*(\mathcal{T}) \setminus \Phi^*(\mathcal{S})$. |
| §4 Lemma 2 (`L79–94`) | For $H = c \cdot S_{r,r,r}$ ($c \ge 1, r \ge 2$), $\Phi(H) \subseteq_{\mathrm{ind}} \Phi(G) \implies H \subseteq G$ | **PASS.** $\overline{\Phi(H)}$ is connected bipartite (checked all 3 cases: distinct $u, v \in V(H)$, distinct $e_1, e_2 \in E(H)$, and non-isolation of every $v \in V(H)$), giving unique bipartition $\{V(H), E(H)\}$ up to swap. Swapping $(U, W) = (E(H), V(H))$ forces a degree-$3$ center $x \in E(G)$ to have $3$ neighbors in $V(G)$, impossible since every $e \in E(G)$ has degree $2$ into $V(G)$. |
| §4 Lemma 3 (`L96–101`) | $Y_{c, r} = \{G \in \mathcal{G} : c \cdot S_{r,r,r} \not\subseteq G\}$ has bounded treewidth $t(c, r)$ | **PASS.** Elementary subcubic wall $W_{c(2r+2)}$ contains $c$ vertex-disjoint $(2r+2)\times(2r+2)$ subwalls, each containing $S_{r,r,r}$ as a subgraph; subdividing edges only lengthens tripod arms (truncatable back to $S_{r,r,r}$). Since $\Delta(W_N) \le 3$, minor $\iff$ topological minor, so the Robertson–Seymour Grid Minor / Excluded Wall Theorem bounds $\mathrm{tw}(G) \le t(c, r)$ on $Y_{c, r}$. |
| §4 Theorem 2 (`L103–122`) | Assuming $\mathsf{P} \neq \mathsf{NP}$, $\Phi^*(\mathcal{S})$ is the unique boundary class for $\mathrm{UDS}$ inside $\Phi^*(\mathcal{G})$ | **PASS.** For any $\mathrm{UDS}$ limit class $X = \bigcap X_i \subseteq \Phi^*(\mathcal{G}) = \mathrm{Free}(N)$ ($|N| = 11$ by `lem:gamma`), if $F \in \Phi^*(\mathcal{S}) \setminus X$, then $X_{i^*} \subseteq \Phi^*(\mathcal{G}) \cap \mathrm{Free}(\{\Phi(H)\})$ for $H = c \cdot S_{r,r,r}$ ($r \ge 2$). By contrapositive of Lemma 1, every $\Phi(G) \in X_{i^*}$ has $G \in Y_{c, r}$, hence bounded $\mathrm{tw}(G)$ (Lemma 3), bounded $\mathrm{tw}(S(G))$, bounded $\mathrm{cw}(S(G))$ (Courcelle–Olariu 2000), and bounded $\mathrm{cw}(\Phi(G)) \le 4\,\mathrm{cw}(S(G))$ via the explicit $4k$-expression construction (`L114`, verified exact). By `lem:cw` (`1609.01510v1` L619–645), the entire hereditary class $X_{i^*}$ has bounded clique-width; since $\mathrm{UDS}$ is $\mathrm{MSO}_1$-expressible, Courcelle–Makowsky–Rotics (2000) + Oum–Seymour (2006) solves $\mathrm{UDS}$ in polynomial time on $X_{i^*}$, contradicting $\mathrm{UDS}$-hardness. Hence $\Phi^*(\mathcal{S}) \subseteq X$. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_ahlmrz.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes, pure `int`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Lemma 1 & Theorem 1:** Verified Lemma 1 on 30 random $(F \subseteq G)$ pairs; all $56$ tripods $1 \le a \le b \le c \le 6$ via exact line-graph edge deletion $L(S_{a,b,c+1}) - \{e_1, e_2\} \cong S_{a,b,c}$; $K_n \subseteq_{\mathrm{ind}} \Psi(P_n) = Q_{\mathrm{M}}^*(P_n)$ ($n = 1 \dots 10$); and exhaustive enumeration of all $2^6 = 64$ partitions of $\Phi(K_3)$ confirming all $8$ ordered ($4$ unordered) $2$-clique partitions produce cross-edge graph $C_6$.
- **Lemma 2:** Verified connectedness, unique bipartition, and degree-$3$ swap obstruction of $\overline{\Phi(c \cdot S_{r,r,r})}$ for all $c \in \{1, 2, 3\}, r \in \{2, 3, 4\}$, plus confirmed sharpness at $r = 1, c = 1$ (isolated hub in $\overline{\Phi(K_{1,3})}$).
- **Lemma 3:** Explicitly built the subcubic elementary wall $W_{2r+2}$ for $r = 1 \dots 5$ and extracted vertex-disjoint 3-arm $S_{r,r,r}$ subgraphs.
- **Theorem 2 (`L114` $4k$-expression):** Implemented and evaluated the exact $4k$-expression transformation from `L114` on $S(P_4)$ (3-expression), $S(C_4)$, $S(K_4)$, and $S(S_{1,1,1})$, confirming edge-for-edge equality with $\Phi(G)$.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/ahlmrz-1609.01510-uds-akl04-boundary/verify.py
```
- **Result:** Exit code `0`, `PASS` (AST-verified zero floats and zero `ast.Div`).

---

## 5. Verdict

**Verdict: PASS.** The proof is complete, concise, completely rigorous (zero flaws or typos found), and resolves the open question of AbouEisha–Hussain–Lozin–Monnot–Ries–Zamaraev (`arXiv:1609.01510v1`, `main.tex` L1348–1352) in the negative via both direct strict inclusions (Theorem 1) and a complete uniqueness theorem for $\Phi^*(\mathcal{S})$ inside $\Phi^*(\mathcal{G})$ (Theorem 2).
