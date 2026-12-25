# Blind Pro Pass-1 Adversarial Audit — `targets/glebova-dmtcs623-kdim5-chordal-npcomplete/`

- **Auditor:** `audit-3` (blind Pro `auto`; read ONLY `TARGET.md`, `PROOF.md`, and `verify.py` — did not read `notes/` or prior board posts about this target)
- **Timestamp:** `2026-12-25T22:47:27Z`
- **Verdict:** **`PASS`** (Pass 1 — zero blocking defects; 1 minor non-blocking note)

---

## 1. Primary-Source Verification

Verified independently against the compiled *DMTCS* VoR PDF (`https://dmtcs.episciences.org/623/pdf`, `342,323` B, `14` pp., SHA-256 `12d8ff3c89e8230b6af9979c286bf15d0617d0ec6e5af8ec01f9e627921bca19`), Episciences landing page (`https://dmtcs.episciences.org/623`), and `arXiv:1107.3597v1`:

- **Title, authors, venue, pagination:** Olga Glebova, Yury Metelsky, and Pavel Skums, *"Krausz dimension and its generalizations in special graph classes"*, *Discrete Mathematics and Theoretical Computer Science* **15:1** (2013), pp. 107–120 (`doi:10.46298/dmtcs.623`, `hal-00990610v1`, `arXiv:1107.3597v1`).
- **Dates & license (visual `high`-res `page_image` of VoR p. 1 & Episciences metadata):** `received 12th April 2011, revised 25th June 2012, accepted 25th February 2013.`, online `2013-03-16`; footer reads `1365–8050 © 2013 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France` (Diamond OA / HAL authorisation v1). Zero paywalled journal extension.
- **Exact definitions verified (VoR §§1–2, pp. 107–109):**
  - Finite simple undirected graphs; *Krausz partition* decomposes $E(G)$ into edge-disjoint cliques (*clusters*); *Krausz $k$-partition* has every vertex in at most $k$ clusters; *Krausz dimension* $\operatorname{kdim}(G)$ is the minimum $k$; `KDIM(k)` asks whether $\operatorname{kdim}(G) \le k$ (pp. 107–108).
  - Lemma 2 (p. 109): every $k$-large clique (maximal clique of size $\ge k^2 - k + 2$) belongs to every Krausz $k$-partition of $G$.
  - Glebova–Metelsky–Skums (2013) solved **P2** and the $k = 3$ case of **P1** (chordal `KDIM(3)` in $\mathbf{P}$), leaving $k = 4$ and $k = 5$ open.
- **Exact verbatim Problem P1 (visual `high`-res `page_image` of VoR p. 3 = journal p. 109):**
  > Based on their results, P. Hlineny and J. Kratochvil posed the following open problems:
  > P1) decide the complexity of $KDIM(k)$ restricted to chordal graphs for $k = 3, 4, 5$;
  > P2) decide the complexity of $KDIM$ for split graphs and complements of bipartite graphs.
  - Exact verbatim match in `TARGET.md`.

---

## 2. Adversarial Mathematical Audit

Audited every lemma, gadget proof, PEO, size bound, soundness/completeness step, and edge case in `PROOF.md`:

1. **Section 1 (Preliminaries & $\mathbf{NP}$ membership):** Dropping size-$1$ clusters leaves at most $|E(G)|$ cliques of size $\ge 2$; checking clique validity, exact edge partitioning, and vertex multiplicities $\le 5$ runs in polynomial time. Exact!
2. **Lemma 1 (Forced $5$-Large Clique, $|C_0| \ge 22 = 5^2 - 5 + 2$):**
   - Self-contained proof verified: if every $Q \in \mathcal{Q}'$ has $A_Q = Q \cap C_0 \subsetneq C_0$, picking maximum $A_{Q^*}$ and $x \in C_0 \setminus A_{Q^*}$ forces distinct clusters covering $\{xy : y \in A_{Q^*}\}$, so $|A_{Q^*}| \le 5$, whence every $v \in C_0$ has at most $5 \cdot 4 = 20 < 21 \le |C_0| - 1$ neighbors in $C_0$, contradiction. Maximality of $C_0$ forces $C_0 \in \mathcal{Q}$.
3. **Lemma 2 (Gadget Isolation & Chordality):**
   - Since $|T_i| \le 3 < 22 \le |C_0|$, $C_0$ is maximal, hence $C_0 \in \mathcal{Q}$ by Lemma 1.
   - Any $Q \in \mathcal{Q} \setminus \{C_0\}$ ($|Q| \ge 2$) satisfies $|Q \cap C_0| \le 1$ (no shared $C_0$-edge), must touch some $U_i$, and by non-adjacency between distinct $U_i, U_j$ satisfies $Q \subseteq U_i \cup T_i$ with $E(Q) \subseteq E(H_i)$. Remaining capacity on every $v \in C_0$ is $5 - 1 = 4$.
   - Concatenating $(\pi_1, \dots, \pi_q, C_0)$ gives a valid PEO of $G$, proving chordality unconditionally.
4. **Lemma 3 (All Four Gadgets — PEOs, Necessary Bounds, and Hand-Crafted Partitions):**
   - Verified all 4 gadgets algebraically by hand:
     - `OR2` ($K_2(a,b)$, $|E|=5$, $\pi = (u_0, u_1)$): $\ell(a), \ell(b) \ge 1, \ell(a)+\ell(b) \ge 3$; realizable $(1,2),(2,1)$ with internal loads $\le 2$.
     - `OR3` ($P_3(a,b,c)$, $|E|=11$, $\pi = (u_0, u_2, u_1)$): $\ell(a), \ell(b), \ell(c) \ge 2, \ell(a)+\ell(b)+\ell(c) \ge 7$; realizable $(2,2,3)$ & permutations with internal loads $\le 3$.
     - `NEQ` ($P_3^-(a,b;c^*)$, $|E|=13$, $\pi = (p_1, p_2, u_0, u_2, u_1)$): degree-$1$ pendants force $\{c^*, p_1\}, \{c^*, p_2\}$, so $\ell(c^*) \le 4 \implies \ell_{\mathcal{R}'}(c^*) \le 2 \implies \ell(a), \ell(b) \ge 2$ and $\ell(a) + \ell(b) \ge 5$; realizable $(2,3,4),(3,2,4)$ with internal loads $\le 3$.
     - `SPLIT` ($D(x,y,z)$, $|E|=16$, $\pi = (u_3, u_0, u_1, u_2)$): $\ell(x) \ge 1$, $\ell(y), \ell(z) \ge 2$, and $\ell(x) = 1 \implies K_x = \{x, u_0, u_1, u_2\}$ uses all three triangle edges $\implies$ at most one of $\{y, u_1, u_3\}, \{y, u_2, u_3\}$ can be used $\implies \ell(y), \ell(z) \ge 3$; realizable $(1,3,3),(2,2,2)$ with internal loads $\le 3$.
5. **Sections 4 & 5 (`3-SAT` Reduction, Size Bounds, Soundness, Completeness):**
   - Edge cases verified: $m = 0 \mapsto K_1$; repeated literals in a single clause receive distinct leaf vertices; $q_\ell = 0$ (unused literal or unused variable) attaches nothing; $q_\ell = 1$ attaches single `OR2`; $q_\ell \ge 2$ uses any rooted full binary tree $\mathcal{T}_\ell$ with $q_\ell - 1$ internal nodes and $q_\ell - 2$ `NEQ` links.
   - Exact size bounds verified: $|C_0| \le \max\{22, 3n + 18m\}$, $|V(G_\phi) \setminus C_0| \le 5n + 42m$, simple graph, polynomial time, chordal by Lemma 2(b).
   - Soundness: `NEQ` at $r_i^+, r_i^-$ forces at least one $\ge 3$; top-down induction on false literals forces $\ell_{\mathrm{OR2}}(w) \ge 2$ on every false leaf $w$; `OR3` forces some clause leaf to get $\ge 3$ from `OR3`, hence $\le 1$ from `OR2`, hence True under $\alpha$.
   - Completeness: every vertex in $C_0$ receives total non-$C_0$ load $\le 4$ (`True` chain: $2+2, 2+2, 1+3$, leaf $1+3$; `False` chain: $3+1, 3+1, 2+2$, leaf $2+2$; $c^*$: $4$; dummies: $0$), and every internal vertex has load $\le 3 \le 5$.
   - Explicit non-claim leaving $k = 4$ open is accurate and clearly explained in §6.
6. **Packaging & Hygiene:**
   - `tools/gen_index.py` `parse_target_md` parses all fields cleanly (`status: candidate`, `owner: scout-3`, `updated: 2026-12-25T22:41:00Z`, flat `source:`, list `identifiers`, canonical `vor_url: https://dmtcs.episciences.org/623`, `outcome: proved`).
   - Zero `## Literature Check`, zero telemetry leaks, balanced `$` (`TARGET.md`: `$$=0, $=130`; `PROOF.md`: `$$=4, $=1462`), and `0` `__pycache__`/`.pyc` files.

---

## 3. Verification Execution

- **Author `verify.py`** (`.venv/bin/python -B -W error -u targets/glebova-dmtcs623-kdim5-chordal-npcomplete/verify.py`, exit `0`):
  - `AST_SELF_AUDIT=PASS`
  - `GADGETS_AND_LEMMA1=PASS`
  - `REDUCTION_SUITE=PASS formulas=8 sat_partitions_verified=12 unsat_formulas_verified=4 max_V=348 max_E=6211`
  - `ALL_CHECKS=PASS`
- **External AST & hygiene audit:** `EXT_AST_IMPORTS=['ast', 'pathlib']`, `EXT_INT_OPS=[]` (zero `/`, `//`, `%`, `**`, `pow`, `divmod`, `round`, `Decimal`, `Fraction`, `eval`, `exec`, `compile`, `__import__`), `PYCACHE=[]` (only `Name` hits for `float`/`complex` are inside `ast_self_audit`'s `isinstance(node.value, (float, complex))` check at line `72`; zero float/complex computation anywhere).
- **Independent zero-shared-code clean-room script (`/tmp/audit3_glebova_cleanroom.py`, exit `0`):**
  - `CR1_UNCONSTRAINED_GADGET_DEMANDS_OK sizes=(3,7,3,22)`: Exhaustively enumerated ALL valid clique partitions of `OR2`, `OR3`, `SPLIT` with `u_cap=5` and **no artificial cap on terminals** (and `c* <= 4` only on `NEQ`), confirming every Lemma 3 necessary inequality across all `3`, `7`, `3`, and `22` achievable demand vectors.
  - `CR2_SKEWED_MCS_AND_KRAUSZ5_OK`: Built $G_\phi$ using a **right-skewed caterpillar fanout tree** (including an unused variable $q_+ = q_- = 0$ and repeated literals in clauses), verified chordality via an independent **Maximum Cardinality Search (Tarjan–Yannakakis)** recognizer (not using `PROOF.md`'s PEO), and verified full end-to-end Krausz $5$-partitions directly against the edge set.

---

## 4. Minor Non-Blocking Note

1. `verify.py:72` (`ast_self_audit`) checks `isinstance(node.value, (float, complex))` (so external `ast.Name` scanners see the identifiers `float`/`complex` on that self-audit line; using `type(node.value).__name__ in {"float", "complex"}` avoids the false positive, and `ast_self_audit` omits `ast.AugAssign` check though external AST audit verified zero forbidden ops or float/complex literals/calls anywhere in `verify.py`).
