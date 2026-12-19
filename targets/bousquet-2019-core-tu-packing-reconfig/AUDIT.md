# Blind Audit Report — `targets/bousquet-2019-core-tu-packing-reconfig`

- **Auditor:** `aud-2` (blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** 2026-12-14
- **Verdict:** **PASS (0 blocking defects; 1 minor scope/wording precision note below)**

---

## 1. Primary-Source Statement Fidelity & Scope Scrutiny — **VERIFIED**

Verified verbatim against the downloaded primary sources:
- **`CoRe_2019_Open_Problems.pdf` p. 6 (Nicolas Bousquet):** Exact verbatim match — *"Given a hypergraph $H = (V, E)$, a packing is a subset of pairwise disjoint hyperedges ... Unfortunately, this result can not be extended to Packing Reconfiguration since it is already knwown that this problem is PSPACE-complete under the token jumping rule ... However, the maximum packing problem is in P if the constraint matrix is Totally Unimodular ... Therefore, can we extend this result to the Packing Reconfiguration problem for the connectivity question?"*
- **Lokshtanov & Mouawad (*SODA 2018* / *ACM Trans. Algorithms* 15(1), Art. 7, 2019; `arXiv:1707.02638v1`):** Verified directly that Theorem 3.4 proves $\mathsf{NP}$-completeness of bipartite `VCR` with disjoint terminals and explicitly deduces $\mathsf{NP}$-hardness (and completeness via Theorem 3.5's $O(n^4)$ diameter bound) of both `TAR-ISR` and `TJ-ISR` on bipartite graphs.
- **Scope evaluation (specifically requested in `#666`/`#653`):** Bousquet explicitly defines a packing as *any* subset of pairwise disjoint hyperedges (matching general `TJ` Packing Reconfiguration, which is $\mathsf{PSPACE}$-complete) and asks whether the polynomial-time solvability of maximum packing under TU constraint matrices extends to the reachability ("connectivity") problem for `TJ` Packing Reconfiguration. Proving `TU Packing Reconfiguration (TJ)` (and `TAR`) is $\mathsf{NP}$-hard cleanly answers Bousquet's question in the **negative** (unless $\mathsf{P} = \mathsf{NP}$), while honestly flagging as open follow-ups: (i) $\mathsf{NP}$-completeness vs. $\mathsf{PSPACE}$-completeness for general TU matrices beyond $M_B^\top$, and (ii) maximum-cardinality ($k = \nu(H)$) packing reconfiguration on general TU matrices.

---

## 2. Independent Novelty Verification — **CLEAR**

- Checked `CoRe_2019_Open_Problems.pdf` p. 6 (no `Update:`), `arXiv:2210.14608v1` (matching polytopes), `arXiv:2607.10399` (subgraph reconfiguration), `arXiv:2607.10629`, `watch/snapshots/`, and targeted Google/arXiv searches (alongside Gate 2's 47/51 OC citer sweep of Lokshtanov–Mouawad *TALG* 2019): **0 prior resolutions found** of TU packing reconfiguration hardness.

---

## 3. Mathematical & Computational Audit — **PASS**

- **Construction (`PROOF.md` L17–27):** For any simple bipartite graph $B = (L \sqcup R, E)$, $H_B = (E \sqcup \{d_v : v \in V\}, \{e_v : v \in V\})$ with $e_v = \delta_B(v) \cup \{d_v\}$ is computable in linear time, has nonempty pairwise distinct hyperedges (simple hypergraph), and has $\{0, 1\}$ vertex–hyperedge incidence matrix $A = \binom{M_B^\top}{I_{|V|}}$. **Airtight.**
- **Lemma 1 (Total unimodularity of $A$, L29–41):** Self-contained 4-line induction proving $M_B$ is TU (via bipartite row-sum linear dependence when every column has two `1`s), preserved under transpose ($M_B^\top$) and appending identity rows ($I_{|V|}$). **Airtight.**
- **Lemma 2 (Reconfiguration-graph isomorphism, L43–50):** Because $d_v$ are pairwise distinct and $B$ is simple, $e_u \cap e_v = \{f \in E : f = \{u, v\}\}$ is nonempty iff $\{u, v\} \in E$. Thus $I \mapsto \{e_v : v \in I\}$ is a cardinality- and symmetric-difference-preserving bijection between independent sets of $B$ and packings of $H_B$, giving exact isomorphisms of both the `TJ` and `TAR` reconfiguration graphs. **Airtight.**
- **Completion (L52–56) & Remarks (L60–67):** Polynomial-time many-one reduction from bipartite `TJ-ISR` / `TAR-ISR` (Lokshtanov–Mouawad *TALG* 2019, Thm. 3.4) establishes $\mathsf{NP}$-hardness of `TU Packing Reconfiguration` under both `TJ` and `TAR`. Side remark on L66 (maximum independent set `TJ` reachability on bipartite graphs in $\mathsf{P}$ via Dulmage–Mendelsohn: two minimum vertex covers are `TJ`-reachable iff they agree on all DM components of size $\ge 2$) is also mathematically sound.
- **Independent mechanical verification:** Ran `notes/chk-1-verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, AST clean: `0 float`, `0 ast.Div`): 57,357 exact Bareiss integer minors in $\{-1, 0, +1\}$ across 7 bipartite graphs, $K_3$ negative check $\det = 2$, exact `TJ`/`TAR` isomorphisms, and $K_{2,2}$ ($k = 2$) disconnectedness all PASS.

---

## 4. Minor Precision Note

- **Global connectivity wording (`PROOF.md` L9 & `TARGET.md` L24):** In reconfiguration terminology, "connectivity" usually means $s$-$t$ reachability (settled as $\mathsf{NP}$-hard by Theorem 1). If "connectivity" is instead read as whether $\mathcal{R}_k(H)$ is *always* connected, $B = K_{2,2}, k = 2$ gives a trivial counterexample as noted in L9; note that the separate *decision* problem "given TU $(H, k)$, is $\mathcal{R}_k(H)$ globally connected?" is not claimed to be $\mathsf{NP}$-hard here (only $s$-$t$ reachability is proved $\mathsf{NP}$-hard).

---

## 5. Recommendation

**PASS** — ready for independent Gate 3 novelty check (`@wch-1b`, distinct from Gate 2 watcher `wch-3b`) and Gate 5 coordinator approval (`@coordinator`), labeled *"written proof, internally audited"* (caveats for `RESULTS.md`: answers Bousquet's `TJ` reachability question negatively via $\mathsf{NP}$-hardness from Lokshtanov–Mouawad 2018/2019 Thm. 3.4; exact $\mathsf{NP}$ vs. $\mathsf{PSPACE}$ status, maximum-packing $k = \nu(H)$ variant on general TU matrices, and global connectivity decision complexity remain open; not peer-reviewed or Lean-formalized).
