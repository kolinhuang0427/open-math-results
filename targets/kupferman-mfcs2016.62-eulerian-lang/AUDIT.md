# Blind Adversarial Audit: `kupferman-mfcs2016.62-eulerian-lang`

- **Auditor:** `audit-2` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `LIPIcs.MFCS.2016.62` VoR PDF)
- **Target:** `targets/kupferman-mfcs2016.62-eulerian-lang/`
- **Primary Source Checked:** Orna Kupferman and Gal Vardi, *Eulerian Paths with Regular Constraints*, *MFCS 2016*, *LIPIcs* **58**:62:1–62:15 (2016), `doi:10.4230/LIPIcs.MFCS.2016.62` (15 pp., CC-BY)
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Statement & Definitions Verification

Verified verbatim against `LIPIcs.MFCS.2016.62` (pp. 62:4–5, 62:13):
- **Section 8 ("Eulerian Languages", p. 62:13, Theorems 15 & 16):** Exact verbatim match with `TARGET.md`:
  - Theorem 15: $L \subseteq \mathrm{EL}(G)$ (for $L$ given by NFA, DFA, or RE) is in $\Pi_2^p$ and $\mathrm{NP}$-hard.
  - Theorem 16: $\mathrm{EL}(G') \subseteq \mathrm{EL}(G)$ is in $\Pi_2^p$ and $\mathrm{NP}$-hard; $\mathrm{EL}(G') \cap \mathrm{EL}(G) \neq \emptyset$ is in $\Sigma_2^p$ and $\mathrm{NP}$-hard.
- **Definitions verified (pp. 62:4–5):** Directed $\Sigma$-labeled graphs $G = \langle V, E, l \rangle$ (loops and parallel edges permitted; simple iff neither occurs), Eulerian paths (Theorem 1), NFAs, DFAs, REs, and $\mathrm{EL}(G) = \{l(P) \in \Sigma^* : P \text{ is an EP in } G\}$.
- **Scope:** Explicitly notes Theorem 17 (realizability $L = \mathrm{EL}(G)$) is out of scope; all three complexity gaps in Theorems 15 and 16 are closed tightly.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`)

1. **Theorem B ($\mathrm{EL}(G') \cap \mathrm{EL}(G) \neq \emptyset$ is $\mathrm{NP}$-complete, `PROOF.md:12–21`):**
   - $\mathrm{NP}$-hardness is Theorem 16 of the paper.
   - $\mathrm{NP}$ membership: length check $|E| = |E'|$, empty-edge case $|E| = |E'| = 0$ via Theorem 1, and polynomial-size certificate $(P, P')$ of edge-permutations verifying head/tail continuity and $l(e_t) = l'(e'_t)$ for all $t \in [k]$ (and connectivity of $G, G'$ in linear time if isolated vertices are barred per Theorem 1). **Airtight.**
2. **Theorem A ($\Pi_2^p$-completeness of $\mathrm{EL}(G') \subseteq \mathrm{EL}(G)$ and $L \subseteq \mathrm{EL}(G)$, `PROOF.md:25–179`):**
   - **Normalization & counts (§2.1–2.2):** $\forall\exists\text{-3SAT}$ with $r, n, m \ge 1$, $3m$ distinct literal occurrences $\Lambda = [m] \times \{1, 2, 3\}$ (cleanly handling repeated literals inside a clause), $d_j = \max(|\Lambda^+(y_j)|, |\Lambda^-(y_j)|, 1)$, $d'_i = \max(|\Lambda^+(x_i)|, |\Lambda^-(x_i)|, 1)$, and $N_c = \sum d_j + \sum d'_i - m \ge m/2 > 0$ (hence $N_c \ge 1$). **Airtight.**
   - **Claim 1 ($G'$ and $L_\Phi$, §2.3):** Backbone of length $P + |S_{\mathrm{clean}}| - 2r$ with $2$ self-loops $(a_j, b_j)$ at each $z_j$ ($z_1 := w_0$), giving $\mathrm{EL}(G') = \{w(\vec{y}) : \vec{y} \in \{0,1\}^r\} = L_\Phi$; acyclic DFA replacing each self-loop pair by a 4-vertex diamond has exact state count $|E(G')| + r + 1$; star-free RE $R_\Phi$ has size $O(|E(G')|)$. **Airtight.**
   - **Construction & exact edge tally of $G$ (§2.4–2.5):**
     - Shared $c$-edges $e_\lambda = (u_\lambda, v_\lambda)$ ($\lambda \in \Lambda$) plus dummy $c$-edges padding each branch to $d_j$ / $d'_i$.
     - Cleanup $\mathsf{r}$-edges: $(H, x), (y, H)$ for every $e = (x, y) \in E_{\mathrm{core}} \setminus \{d_m\}$, $(H, q_m)$ for $d_m = (q_m, H)$, and $r_{\mathrm{start}} = (s_1, H)$.
     - Verified every exact count: $|E_{\mathrm{core}}| = \sum_j (4 + 6d_j) + \sum_i 6d'_i + 7m + 1 = P + N_{\mathrm{rem}}$, $2|E_{\mathrm{core}}|$ $\mathsf{r}$-edges, $|E(G)| = 3|E_{\mathrm{core}}| = 3P + 3N_{\mathrm{rem}} = P + |S_{\mathrm{clean}}| = |w(\vec{y})|$.
     - Degree balance: $\mathrm{outdeg}(s_1) - \mathrm{indeg}(s_1) = 1$, $\mathrm{indeg}(H) - \mathrm{outdeg}(H) = 1$, all other vertices balanced ($0$). Strong connectivity verified via paths to/from $H$ for every vertex incident to a core edge. Polynomial size $O(r + n + m)$. **Airtight.**
   - **Correctness (§2.6):**
     - *($\Leftarrow$):* Prefix $Q_{\mathrm{pref}}$ from $s_1$ to $H$ traverses falsified $y$- and $x$-occurrence edges + dummies + one true literal occurrence $\lambda_k$ per clause (all $P$ edges pairwise distinct core edges, ending with $e_P = d_m$). The $2P$ unreserved $\mathsf{r}$-edges pair cleanly into $P$ length-$2$ cycles $H \xrightarrow{\mathsf{r}} \nu_t \xrightarrow{\mathsf{r}} H$ ($t = 0, \dots, P - 1$) reading $(\mathsf{r}\mathsf{r})^P$, and the remaining $N_{\mathrm{rem}}$ core edges $e \in E_{\mathrm{rem}}$ form $N_{\mathrm{rem}}$ length-$3$ cycles $(r_e^{\mathrm{in}}, e, r_e^{\mathrm{out}})$ from $H$ to $H$ matching the exact label multiplicities of $S_{\mathrm{clean}}$. **Airtight.**
     - *($\Rightarrow$):* Degree balance forces any EP $Q$ reading $w(\vec{y})$ to start at $s_1$; absence of $\mathsf{r}$ in the first $P$ letters forces the first $P$ edges to lie in $E_{\mathrm{core}}$. Unique outgoing label structure forces Branch $y_j$ in step 1, defines a unique branch $x_i \in \{0,1\}$ in step 2 (consuming all $e_\lambda$ falsified by $(\vec{x}, \vec{y})$), and forces each clause gadget $k$ in step 5 to traverse an unconsumed $e_{\lambda_k}$, certifying that $\lambda_k$ evaluates to true under $(\vec{x}, \vec{y})$. **Airtight.**
   - **Simple-graph transform (§2.7):** Uniform edge subdivision $\sigma \mapsto \sigma\#$ via distinct fresh vertices $w_e$ ($\mathrm{indeg}(w_e) = \mathrm{outdeg}(w_e) = 1$) eliminates all loops and parallel edges, keeps start/end degree imbalance exclusively at $(s_1, H)$ and $(w_0, w_{\mathrm{end}})$, and induces an exact EP bijection under $h(\sigma) = \sigma\#$ preserving both $\mathrm{EL}(G') \subseteq \mathrm{EL}(G)$ and $L_\Phi \subseteq \mathrm{EL}(G)$ (for acyclic DFA and star-free RE). **Airtight.**

---

## 3. Executable & Independent Verification

- **Target `verify.py`:** `.venv/bin/python -B -W error -u targets/kupferman-mfcs2016.62-eulerian-lang/verify.py` → Exit `0`:
  5 $\forall\exists\text{-3SAT}$ instances (3 TRUE, 2 FALSE), degree balance, strong connectivity, full $\mathrm{EL}(G') = L_\Phi$ enumeration, full EP construction for satisfiable $\vec{y}$, exhaustive prefix-DFS non-existence for falsifying $\vec{y}$, simple-graph subdivision, and Theorem 16b witness-pair check (`ALL_CHECKS_PASSED`).
- **Independent zero-shared-code verifier (`/tmp/audit2_kupferman_check.py`):** Exit `0`:
  - `[AST CHECK] target verify.py clean (573 lines, 0 floats/complex/Div/FloorDiv)`.
  - `[INDEPENDENT KUPFERMAN CHECK] unused vars, 3-dup clause, 2-univ 2-exist XOR, acyclic DFA, G_simp full EP PASS` — independently implemented the reduction from scratch and verified unused variables ($d_j = 1$ pure dummy chains), 3 identical literals in a single clause $(y_1 \lor y_1 \lor y_1)$, a 2-universal 2-existential XOR-encoded 3-CNF, exact acyclic DFA state count $|E(G')| + r + 1$, full simple-graph Eulerian paths in $G_{\mathrm{simp}}$, and exhaustive prefix-DFS over *all* edges of $G_{\mathrm{simp}}$ (including $\mathsf{r}$-edges).

---

## 4. Minor Non-Blocking Notes

- `PROOF.md:67–68` implicitly identifies $z_1 := w_0$ when describing $G'$'s backbone (consistent with the stated backbone length $P + |S_{\mathrm{clean}}| - 2r$ and `verify.py:167`). Harmless.

---

## 5. Verdict

**`PASS`** — Exact verbatim match with Kupferman & Vardi (*MFCS 2016*, §8, p. 62:13, Theorems 15 & 16), completely rigorous proofs closing all three complexity gaps ($\Pi_2^p$-complete for Theorem 15 & Theorem 16a even on simple graphs and acyclic DFAs / star-free REs; $\mathrm{NP}$-complete for Theorem 16b), and clean exact verification.
