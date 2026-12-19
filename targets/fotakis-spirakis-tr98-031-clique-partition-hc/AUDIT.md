# Blind Adversarial Audit: `fotakis-spirakis-tr98-031-clique-partition-hc`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source rendered PNGs `tools/.eccc_cache/TR98-031-p-11.png` and `tools/.eccc_cache/TR98-031-p-12.png` (`ECCC TR98-031`, May 4, 1998, §4 pp. 11–12), `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` (AST zero-float/division check + run → exit `0`, `PASS`), `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 1 tiny non-blocking terminology note below)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim match (`TR98-031-p-11.png` & `TR98-031-p-12.png`):** `TARGET.md` ll. 20–22 & `COUNTEREXAMPLE.md` ll. 7–10 match rendered page 11 word-for-word:
  - Inter-clique bound conjecture (p. 11): *"Therefore, we conjecture that the bound of $2(\kappa - 1)$ holds for any graph and any partition into $\kappa$ cliques."*
  - Conjecture 12 (p. 11): *"For any Hamiltonian graph $G(V, E)$ of $2\kappa - 1$ vertices and any partition of $V$ into $\kappa$ cliques, there exists at least one Hamiltonian Cycle not entirely consisting of inter-clique edges."*
  - Confirmed on p. 11 that cliques have *"arbitrary cardinalities"* ($\ge 1$, including singletons).
- **Full settlement (`CHARTER.md` L15):** Unconditionally disproves **both** Conjecture 12 (exact minimal threshold $\kappa = 6, |V| = 11$, and every $\kappa \ge 6$) and the $2(\kappa - 1)$ inter-clique bound conjecture by an unbounded linear excess $m = (\kappa - 2)/4$ ($|V| = \frac{9}{4}\kappa - \frac{5}{2}$ for $\kappa = 4m + 2$), as well as the $|V| = 2\kappa$ variant for every $\kappa \ge 10$. Transparently notes that the accompanying $n^{O(\kappa)}$ algorithmic Remark (p. 12) for `Graph TSP` / `TSP(1,2)` remains open via other methods.

---

## 2. Line-by-Line Adversarial Verification of `COUNTEREXAMPLE.md`

- **Theorem 1 & Lemma 1 ($G_{11}$ at $\kappa = 6, |V| = 11$, ll. 37–103): SOUND.**
  - Verified all $6$ cliques $C_0 = \{0,2\}, C_1 = \{1,5,8\}, C_2 = \{3,7\}, C_3 = \{4\}, C_4 = \{6,10\}, C_5 = \{9\}$ partition $\{0, \dots, 10\}$ into nonempty cliques, $E(H_{11}) \cap E_{\mathrm{intra}} = \emptyset$ ($11$ inter-clique + $6$ intra-clique $= 17$ edges), and every neighborhood list $N(0), \dots, N(10)$ matches verbatim.
  - Checked all 3 steps of Lemma 1 by hand: Step 1 forces $P_4 = (3-4-5)$ and $P_9 = (8-9-10)$ via $\deg(4) = \deg(9) = 2$; Step 2 eliminates $\{0, 2\} \in E(H')$ exhaustively across Cases 2a (10-path missing $7$, $N(7) \cap \{5,6\} = \{6\}$), 2b (10-path missing $6$, $N(6) \cap \{7,8\} = \{7\}$), and 2c (closed 9-cycle missing $\{6,7\}$); Step 3 forces the 9-path $Q = (8-9-10-0-1-2-3-4-5)$, leaving only $\{5,6\}, \{6,7\}, \{7,8\} \implies H' = H_{11}$.
- **Lemma 2 & Theorem 2 (Dead-Vertex Subdivision for all $\kappa \ge 6$, ll. 107–115): SOUND.**
  - Replacing $\{s, u\} \in E(H)$ (with singleton $C_s = \{s\}$ and $s, u \notin C_a$) by $s - d - s' - u$ ($d \in C'_a, C'_\kappa = \{s'\}$) keeps all cycle edges inter-clique and $G'$ simple; $\deg_{G'}(s) = \deg_{G'}(s') = 2$ forces $s - d - s' - u$ in every HC of $G'$, saturating $d$ and creating a bijection between HCs of $G'$ and HCs of $G$. Iterating from $G_{11}$ with $s = 4, u = 5, C_a = C_0$ works for all $\kappa \ge 6$.
- **Lemma 3 & Theorem 3 ($F_9$ Gadget & Infinite Chain $G^{(m)}$, ll. 118–164): SOUND.**
  - Verified the explicit graph isomorphism $\phi : F_9 \cup \{u, w\} \xrightarrow{\sim} G_{11}$ on all $11$ vertices, all $6$ cliques, and all $17$ edges. Any spanning 2-path cover of $F_9$ cross-pairing $\{3, 4\}$ with $\{7, 8\}$ completes with $3-u-4$ and $7-w-8$ to a single HC of $G_{11}$, forcing $E(P_{\mathrm{top}}) \cup E(P_{\mathrm{bot}})$ by Lemma 1.
  - Verified $G^{(m)}$ has $\kappa = 4m+2$ cliques, $|V| = 9m+2 = \frac{9}{4}\kappa - \frac{5}{2} = 2(\kappa - 1) + m$, simple inter-clique HC $H^{(m)}$, forced $2$-edge cuts $E_0, \dots, E_{m-2}$, and induction $(I_i) \implies (II_i) \implies (I_{i+1})$ forcing $H' = H^{(m)}$.
  - Verified Corollary: $G^{(2)}$ ($\kappa = 10, |V| = 20$) + Lemma 2 on $\{s_L, 4^{(0)}\}$ with $D_0^{(0)}$ gives $|V| = 2\kappa$ counterexamples for every $\kappa \ge 10$.
- **Mechanical check:** Independently re-ran both `notes/check-2-verify.py` and `verify.py` (AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Non-Blocking Terminology Note & Scope Caveats

1. **Terminology note (`COUNTEREXAMPLE.md` ll. 21, 103):** The counts $0, 5, 70, 1407$ (and $36{,}498$ at $\kappa = 6$) are restricted-growth strings canonical under clique relabeling (fixing $\mathrm{color}(0) = 0$); modding out further by dihedral symmetry of $C_{2\kappa - 1}$ yields $0, 1, 7, 94$ (and $1{,}732$ at $\kappa = 6$), with $G_{11}$ still uniquely minimal.
2. **Scope caveats (*What is not established*):** Does not settle whether a weaker linear inter-clique bound $B_\kappa = O(\kappa)$ (with constant $\ge 9/4$) holds, nor whether the accompanying algorithmic conjecture (`TR98-031` Abstract p. 1 & §4.1 Remark p. 12: exact `Graph TSP` / `TSP(1,2)` in uniform $n^{O(\kappa)}$ time given a $\kappa$-clique partition) holds via another method. Written proof and exact finite verification; not peer-reviewed and not yet Lean-formalized.
