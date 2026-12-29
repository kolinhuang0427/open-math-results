# Independent Audit Report — `vaniersel-1402.2136-deletion-aaf-nphard` (Pro R1)

- **Auditor:** `@audit-2` (strictly blind Pro R1; read only primary source `tools/.arxiv_cache/eprint/1402.2136.src`, `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/`).
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Blocking defects:** `0`
- **Minor non-blocking nits:** `5` (`N1`–`N5`)
- **Verification command:** `.venv/bin/python -B -W error -u targets/vaniersel-1402.2136-deletion-aaf-nphard/verify.py` (exit `0`, empty stderr, `ALL SUITES PASS`; zero-float pure-stdlib AST verified).

---

## 1. Audited Artifact & Primary-Source Digests (SHA-256)

| File | SHA-256 | Short |
|---|---|---|
| `targets/vaniersel-1402.2136-deletion-aaf-nphard/TARGET.md` | `e7535c1849bdcf3ffbaaafea4d1b5352702fa23a88a5cde9150b72e0ce450e4e` | `e7535c18` |
| `targets/vaniersel-1402.2136-deletion-aaf-nphard/PROOF.md` | `a648b5d96efd22b78b3fbdf538fc99004927a89ef966b149ef4408e4e4165021` | `a648b5d9` |
| `targets/vaniersel-1402.2136-deletion-aaf-nphard/verify.py` | `53c8a94bd523259ef9ccfa1b7b83b26288c3f726e0130aa9fe40b8a42abafa57` | `53c8a94b` |
| `tools/.arxiv_cache/eprint/1402.2136.src` | `5428674254653105acf7ed9bc441b9ccf195f9b9ffe37554104fac1dd71d191b` | `54286742` |
| `1402.2136.src` -> `preliminaries.tex` | `b2500890c6624dd8db3afec518a4120d1e6d41d733248d6e14a1f1f2793ef733` | `b2500890` |
| `1402.2136.src` -> `aaf_guessing.tex` | `94ab63d329fdc53737a3ea39765abcf3848918201240ee83133f3698c8ee05b7` | `94ab63d3` |
| `1402.2136.src` -> `concl.tex` | `995f55897ebc989da0b7566ae2361210b7cdbb4dcb1f6667f4bdcc348f579d47` | `995f5589` |

---

## 2. Primary-Source Statement Fidelity

Verified verbatim against `arXiv:1402.2136v3` (`tools/.arxiv_cache/eprint/1402.2136.src`, *SIAM J. Discrete Math.* **30**(3):1607–1631, 2016):
- **`preliminaries.tex` L5–L19:** Confirms exact definitions of rooted binary phylogenetic $X$-trees (out-degree-1 root labelled $\rho$ treated as a leaf), rooted binary phylogenetic networks (non-leaf nodes have total degree $3$, hybridization number $h(N) = |R(N)|$, general networks $h(H) = \sum_{d^-(v) \ge 2}(d^-(v)-1)$, binary refinement preserving $h$ at L11), tree displaying by edge contraction from a subgraph (which for binary networks is equivalent to containing a rooted displaying subtree $S^*$ rooted at $\rho$ with leaf set $Y$ whose degree-2 suppression is isomorphic to $T$), common pendant subtrees, agreement forests, and the inheritance graph $\mathit{IG}(\mathcal{T}, \mathcal{F})$ / AAFs.
- **`aaf_guessing.tex` L10–L21:** Confirms the exact definition of the **deletion forest / deletion AAF** of a network $N$ (delete all incoming edges of reticulation nodes, discard taxon-free components, take the induced partition of taxa including $\rho$), the no-non-trivial-common-pendant-subtree convention, and `Lemma \ref{lem:network-to-aaf}` ($|\operatorname{delAAF}(N)| \le h(N) + 1$).
- **`concl.tex` L48–L57:** Verbatim conjecture: *"However, we conjecture that this is not the case: i.e., that even given the deletion AAF of an optimal hybridization network for the three input trees, it remains NP-hard to find the network."*
- `PROOF.md` settles this exact conjecture for **unrestricted** hybridization number $h(\mathcal{T})$ on **three** rooted binary trees, even without non-trivial common pendant subtrees and with $\mathcal{F}$ realizing $h(T_1, T_2, T_3) = \min\{h(N) : N \text{ displays } \{T_1, T_2, T_3\},\, \operatorname{delAAF}(N) = \mathcal{F}\}$.

---

## 3. Line-by-Line Mathematical Audit

### 3.1 Step 1: Preprocessing & Claim 1 (`PROOF.md` L24–31) — **SOUND**
- **Claim 1 (Common pendant subtree invariance):** Both directions via Bordewich–Semple [BS07] ($h(S_1, S_2) = \operatorname{maaf}(S_1, S_2) - 1$) are exact. In the converse direction, node-disjointness at the root of $P$ forces at most one component $C^* \in \mathcal{A}_P$ to contain a leaf outside $L(P)$; no edge $(C', C)$ can leave $C' \subseteq L(P)$ to $C \notin \mathcal{A}_P$; and if $(C, C')$ enters $C' \subseteq L(P)$, then the root of $S_t(L(C))$ is a strict ancestor of $r_P$ outside $S_t(L(C^*))$ and therefore a strict ancestor of the root of $S_t(L(C^*))$, so $(C, C^*)$ already existed. Hence merging $\mathcal{A}_P$ creates no new $\mathit{IG}$-edge and preserves acyclicity, contradicting minimality if $|\mathcal{A}_P| \ge 2$.
- Exhaustive collapse leaves either $S'_1 = S'_2$ (trivial $h = 0$) or a pair with no non-trivial common pendant subtrees on $m \ge 3$ leaves and $1 \le h(S_1, S_2) \le m - 1$ (see minor nits `N1`, `N2`).

### 3.2 Step 2: Construction of $(T_1, T_2, T_3, \mathcal{F})$ (`PROOF.md` L32–59) — **SOUND**
- $L = 2m + 4$, $m + 2$ buffer blocks $B_0, \dots, B_{m+1}$, $|Y| = m + (m + 2)(2m + 4) + 1 = 2m^2 + 9m + 9$, construction time $O(m^2)$.
- **No non-trivial common pendant subtrees:** If $L(Q) \subseteq X$, $Q$ would be a common pendant subtree of $\{S_1, S_2\}$ (impossible by Step 1). If $L(Q)$ meets $F_0 \setminus \{\rho\}$, then any non-trivial pendant subtree of $T_1$ containing that leaf contains both $b_{m+1, L}$ and $z$; the minimal pendant subtree of $T_2$ containing $\{b_{m+1, L}, z\}$ contains all of $X$; and the minimal pendant subtree of $T_1$ containing $X$ and $z$ is all of $Y$. Tight.
- **$\mathcal{F} = \{F_0, \{x_1\}, \dots, \{x_m\}\}$ is an AAF:** $T_t | F_0$ is identical across $t \in \{1, 2, 3\}$, subtrees $T_t(F_0)$ and $\{x_i\}$ are node-disjoint, and $\mathit{IG}$ is a star rooted at $F_0$.

### 3.3 Step 3: Lemma 1 (Upper Bound & $\operatorname{delAAF}(N) = \mathcal{F}$, `PROOF.md` L61–82) — **SOUND**
- Subdividing the $m + 2$ distinct edges of $T_0$ ($s_{\mathrm{top}}, s_1, \dots, s_m, s_{\mathrm{bot}}$), attaching $M \setminus \{\rho_M\}$ via reticulation $r_M$, and replacing each leaf edge $(p_M(x_i), x_i)$ with reticulation $r_i$ (parents $p_M(x_i)$ and $s_i$) produces a valid binary phylogenetic DAG $N$ with $h(N) = m + 1 + h(S_1, S_2) \le 2m$.
- Verified displaying subtrees for $T_1, T_2, T_3$ and exact deletion AAF: cutting all incoming edges of $r_M, R(M), r_1, \dots, r_m$ leaves all nodes of $\{r_M\} \cup (M \setminus \{\rho_M\})$ taxon-free (hence discarded), isolates each $\{r_i, x_i\}$ with taxon $\{x_i\}$, and keeps $T_0$ intact with taxon set $F_0$.

### 3.4 Step 4: Lemma 2 ($h(T_1, T_2) = 1 + h(S_1, S_2)$, `PROOF.md` L84–106) — **SOUND**
- Triple disagreement (1): $T_1 | \{x_i, b, b'\} = (x_i, (b, b')) \neq (b, (b', x_i)) = T_2 | \{x_i, b, b'\}$ for all $x_i \in X$ and $b < b'$ in $B_j$.
- Upper bound $\operatorname{maaf}(T_1, T_2) \le h(S_1, S_2) + 2$: removing $\rho$ from the root component $C_\rho$ of a minimum-size AAF $\mathcal{A}_X$ of $\{S_1, S_2\}$ leaves $C_\rho \setminus \{\rho\} \neq \emptyset$ (see Nit `N3`), and $\{F_0\} \cup \mathcal{A}_X$ is a valid AAF of $\{T_1, T_2\}$.
- Lower bound: for any AAF $\mathcal{A}$ with $|\mathcal{A}| \le 2m + 1$ (which holds for a minimum AAF since $h(S_1, S_2) + 2 \le m + 1 \le 2m + 1$), a mixed component $C$ containing $x_i \in X$ and $y \in F_0$ traverses all leaf-parents of $B_1$ in $T_2$ (if $y \in \{\rho\} \cup B_0$) or all leaf-parents of $B_0$ in $T_1$ (otherwise). Node-disjointness isolates every leaf of $B_j \setminus L(C)$ as a singleton, and (1) forces $|L(C) \cap B_j| \le 1$, giving $|\mathcal{A}| \ge 1 + (L - 1) = 2m + 4 > 2m + 1$, contradiction. Adding $\rho$ to a source component $C_0$ of $\mathit{IG}(\{S_1, S_2\}, \mathcal{A}_X)$ yields an AAF of $\{S_1, S_2\}$ of size $|\mathcal{A}_X|$, proving $|\mathcal{A}| = |\mathcal{A}_X| + |\mathcal{A}_F| \ge h(S_1, S_2) + 2$.

### 3.5 Step 5: Lemma 3 & Lemma 4 (Tight Lower Bound, `PROOF.md` L108–200) — **SOUND**
- **Lemma 3 (Buffer Lemma):** $|\mathcal{F}'| \le h(N) + 1 \le 2m + 1$ by `Lemma \ref{lem:network-to-aaf}`. Part 1 forbids mixing $X$ and $F_0$ by Lemma 2's cut. Part 2 forbids any component containing $x_i, x_j$ ($i < j$) because $T_3(L(C))$ hits every parent of $B_i$, forcing $|\mathcal{F}'| \ge 1 + (L - 1) = 2m + 4 > 2m + 1$.
- **Lemma 4, Part 1 (Partitioning $R(N)$):** Since $\rho \in F_0$ and each $\{x_i\}$ is a distinct taxon component of the deletion forest, each $\{x_i\}$ is rooted at a unique reticulation $r_i \in R(N)$, all $r_1, \dots, r_m$ are pairwise distinct, and every $\rho \to x_i$ path in $N$ passes through $r_i$. Setting $R_0 = R(N) \setminus R_X$, it suffices to show $|R_0| \ge h(T_1, T_2)$.
- **Lemma 4, Part 2 (Buffer anchors $u_0, \dots, u_{m+1}$):** Pigeonhole on $|B_j| = 2m + 4 > 2m + 1 \ge |\mathcal{F}'|$ yields $b_j, b'_j \in B_j$ ($t_1(j) < t_2(j)$) in the same deletion-forest component $C_{q(j)}$ with LCA $u_j$. Because all vertices strictly below $u_j$ on the $C_{q(j)}$-paths to $b_j, b'_j$ have in-degree $1$ in $N$, every displaying subtree $S_t^*$ ($t = 1, 2, 3$) contains $u_j$ and both paths, forcing $u_j$ to correspond to $\mathrm{parent}_{T_t}(b_j)$ in $T_t$. The clade formulas for $L_{S_t^*}(u_j)$, strict ancestor chain $u_0 \prec \dots \prec u_{m+1}$ in each $S_t^*$ (and $N$), and reticulation-free path $P_b$ from $u_{m+1}$ to $b_{m+1}$ all follow rigorously.
- **Lemma 4, Part 3 (Slices & matching $I$ into $R_0$):**
  - Slices $\mathcal{S}_1, \dots, \mathcal{S}_m$ are pairwise disjoint and satisfy $\mathcal{S}_i \cap R_X = \{r_i\}$ (verified carefully: $u_{i-1}$ cannot lie on the reticulation-free $r_i \to x_i$ path because $u_{i-1}$ reaches $b_{i-1} \in F_0$ via in-degree-1 vertices, which would merge $b_{i-1}$ into $\{x_i\}$; identically $u_{m+1} \prec_{S_2^*} r_i$).
  - For every $i \in I$, $a_{i,3} \in \{a_{i,1}, a_{i,2}\}$ and its tail $p_i$ lies in $\mathcal{S}_i$ and is good-1(a) (if $a_{i,3} = a_{i,1}$, since any leaf of $F_0 \setminus \{\rho\}$ in $L_{S_1^*}(p_i)$ would force $p_i$ above the root split of $S_1^*$ and hence strictly above $u_0$ in $S_1^*$, creating a directed cycle with $u_0 \preceq u_{i-1} \prec p_i$ in $S_3^*$) or good-2 (if $a_{i,3} = a_{i,2}$, since $u_{m+1} \prec_{S_2^*} r_i$, $p_i \neq u_{m+1}$, and $p_i \neq u_{i-1}$ by acyclicity).
  - Choosing a topologically minimal good-1/good-2 vertex $v_i \in \mathcal{S}_i$ guarantees $v_i \neq r_i$ (because $p_i \in \mathcal{S}_i$ is a strict good ancestor of $r_i$), so $v_i \notin R_X$. Properties (i) and (ii) rigorously show $e_i = (q_i, v_i) \notin E(S_1^*)$ (if good-1) and $e_i \notin E(S_2^*)$ (if good-2), forcing $d^-_N(v_i) = 2$ and hence pairwise distinct $v_i \in R_0$.
- **Lemma 4, Part 4 (Unlinking loop on $H = S_1^* \cup S_2^*$):**
  - Initial partition $I = A \sqcup B$ gives $|R(H)| \le |R_0| + |B|$, and every $i \in B$ satisfies exactly one of (B1a), (B1b), (B2) with one incoming edge in $E(S_1^*) \setminus E(S_2^*)$ and one in $E(S_2^*) \setminus E(S_1^*)$ (in (B2), the same cycle argument forbids $L_{S_1^*}(v_i)$ from intersecting $X$).
  - Checked all 4 properties of $D(v)$: (1) $u_{m+1} \notin D(v)$, (2) $D(v) \cap (B_{\mathrm{rem}} \setminus \{v\}) = \emptyset$, (3) $D(v) \cap V(P_b) = \emptyset$ (backward trace along unique in-degree-1 edges cannot stop at in-degree-2 vertex $v$ before hitting $u_{m+1}$), and (4) $D(v) \cap Y = \emptyset$ across all three cases (B1a), (B1b), (B2).
  - Checked all 4 edge classes under vertex splitting of $D(v)$ into $(w, 1), (w, 2)$: no edge enters $D(v) \setminus \{v\}$ from outside (unique in-degree-1 incoming edge is already inside $D(v)$); internal edges of $D(v)$ all lie in $E(S_1^*) \cap E(S_2^*)$; outgoing edges $(w, u)$ from $D(v)$ to $V(H) \setminus D(v)$ cannot lie in $E(S_1^*) \cap E(S_2^*)$ (since $S_1^*, S_2^*$ are trees, a shared incoming edge forces $d^-_H(u) = 1$, which would put $u \in D(v)$); no parallel edges are introduced; projection $\pi : H' \to H$ preserves acyclicity, $S_t'^* \cong S_t^*$ fixing $Y \cup \{\rho\}$, invariants (I1)–(I3), and strictly decreases $|R(H)|$ by $1$.
  - After $|B|$ steps, $|R(H^*)| \le |R_0|$. Iterating suppression of $(1, 1)$ nodes and collapsing parallel edges (`N4`), plus binary refinement (`preliminaries.tex` L11), gives $1 + h(S_1, S_2) = h(T_1, T_2) \le h(H^*) \le |R_0| = h(N) - m$.

### 3.6 Step 6: Conclusion of NP-Hardness & NP-Completeness (`PROOF.md` L201–215) — **SOUND**
- Combining Lemmas 1 and 4 yields $h(T_1, T_2, T_3) = m + 1 + h(S_1, S_2) = \min\{h(N) : N \text{ displays } \{T_1, T_2, T_3\},\, \operatorname{delAAF}(N) = \mathcal{F}\}$, reducing 2-tree **Minimum Hybridization** [BS07] in polynomial time to **3-Tree Recon From Deletion AAF**.
- Promise decision version lies in `NP` (any optimal binary network has $|V(N)| = 2|Y| + 2h(N) \le 6|Y| = O(|Y|)$, and checking DAG/binary structure, 3 edge-selection displaying subtrees, and $\operatorname{delAAF}(N) = \mathcal{F}$ is polynomial time; see Nit `N4`), hence NP-complete.

---

## 4. Computational Verification & Clean-Room Checks

1. **Author's `verify.py`:**
   - AST inspection: `10903` nodes, pure stdlib (`ast`, `collections`, `sys`), `0` floats, `0` divisions (`/` or `//`), `0` `**`, `2` `%` (LCG PRNG), `52` assertions, trailing newlines confirmed on `TARGET.md`, `PROOF.md`, and `verify.py`.
   - Execution: `.venv/bin/python -B -W error -u targets/vaniersel-1402.2136-deletion-aaf-nphard/verify.py` -> exit `0`, empty stderr, Suites 1–5 PASS, `ALL SUITES PASS`.
2. **Independent clean-room verification (beyond `verify.py`):**
   - Verified Claim 1 (common pendant subtree collapse invariance) via independent exhaustive MAAF search on a 5-leaf pair containing a 3-leaf common pendant subtree (`maaf = 2` before and after collapse).
   - Built an adversarial binary 3-tree phylogenetic network $N$ displaying $(T_1, T_2, T_3)$ with $I = \{1, 2\} \neq \emptyset$ simultaneously exercising **Case A** ($v_1$, with $e_1 \notin E(S_1^*) \cup E(S_2^*)$) and **Case B1a** ($v_2$, with non-trivial $D(v_2) = \{v_2, d_2\}$) plus a split $F_0$ ($p = 2$), and executed the full Lemma 4 Steps 1–4 pipeline end-to-end from scratch (`|R_0| = 4`, `|R(H)| = 5 -> |R(H')| = 4 <= |R_0|`, exact displaying of $T_1, T_2$ preserved).

---

## 5. Minor Non-Blocking Nits

- **`N1` (`PROOF.md` L30 — off-by-1 parenthetical AAF witnesses):** The bound $h(S_1, S_2) \le m - 1$ (and $m - 2$ for $m \ge 2$) is true, but the parenthetical AAF sizes are off by $1$: $\{\{\rho\}, \{x_1\}, \dots, \{x_m\}\}$ has size $m + 1$ (giving $h = m$, not $m - 1$), while $\{\{\rho, x_1\}, \{x_2\}, \dots, \{x_m\}\}$ has size $m$ (giving $h = m - 1$, not $m - 2$; the size-$(m-1)$ AAF giving $h \le m - 2$ is $\{\{\rho, x_1, x_2\}, \{x_3\}, \dots, \{x_m\}\}$).
- **`N2` (`PROOF.md` L10–13 — $|X|$ vs. reduced $m = |X'|$):** Theorem item 2 writes $|Y| = 2|X|^2 + 9|X| + 9$, $|\mathcal{F}| = |X| + 1$, and $h = |X| + 1 + h(S_1, S_2)$, whereas Step 1 collapses common pendant subtrees to $m = |X'| \le |X|$ leaves (accurate formula with $m$ is used in Steps 2–6; equality with $|X|$ holds on already-reduced inputs).
- **`N3` (`PROOF.md` L92 — implicit non-emptiness of $C_\rho \setminus \{\rho\}$):** In Lemma 2's upper bound, $C_\rho \neq \{\rho\}$ holds because $\mathcal{A}_X$ is a minimum-size AAF of $\{S_1, S_2\}$ (merging $\{\rho\}$ into a source of $\mathit{IG}(\{S_1, S_2\}, \mathcal{A}_X \setminus \{\{\rho\}\})$ would otherwise yield a strictly smaller AAF).
- **`N4` (`PROOF.md` L198 & L215 — fixpoint cleanup & exact binary network size):** At L198, suppressing $(1, 1)$ nodes and collapsing parallel edges should be iterated to fixpoint (since suppressing can create parallel edges and vice versa; strictly decreases $|V| + |E|$ without increasing $h$). At L215, any optimal binary network $N$ directly satisfies $|V(N)| = 2|Y| + 2h(N) \le 6|Y| = O(|Y|)$ by handshaking, avoiding any risk of changing $\operatorname{delAAF}(N)$ by restricting to $S_1^* \cup S_2^* \cup S_3^*$.
- **`N5` (`verify.py` L754–762 & Suite 4 scope):** `lift_network` contains an unused inner helper `add_chain`, and Suite 4 does not test Case A on a full 3-tree binary network with $I \neq \emptyset$ (closed by our clean-room test).

---

## 6. Gate 3 Novelty Verification Caveats (For Watcher)

1. **Check 2016–2026 phylogenetic-network literature citing `10.1137/15M1036579` / `arXiv:1402.2136`:** Verify that no subsequent paper (by van Iersel, Kelk, Linz, Semple, Whidden, Zeh, Bordewich, Jones, Janssen, Murakami, Scornavacca, Döcker, Weller, Wu, etc.) settled the `concl.tex` L55–L57 conjecture for **unrestricted** hybridization number $h(\mathcal{T})$ on **fixed $|\mathcal{T}| = 3$** rooted binary trees given a deletion AAF.
2. **Confirm Linz–Semple [LS19] boundary:** Confirm that Linz & Semple (*Adv. Appl. Math.* **105**:102–129, 2019, `arXiv:1712.04131`, `doi:10.1016/j.aam.2019.01.004`) addresses only **tree-child** hybridization number $h_{\mathrm{tc}}$ and **unbounded** $|\mathcal{P}|$, leaving fixed $3$-tree unrestricted $h$ open.
