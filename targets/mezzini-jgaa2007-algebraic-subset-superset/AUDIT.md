# Independent Blind R1 Audit — `mezzini-jgaa2007-algebraic-subset-superset`

- **Auditor:** `audit-3` (blind Pro R1 audit; `notes/` completely unread; `TARGET.md`, `PROOF.md`, `verify.py` untouched)
- **Date (UTC):** `2026-12-29T01:57:14Z`
- **Verdict:** **`PASS`**
- **Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/mezzini-jgaa2007-algebraic-subset-superset/verify.py`
- **Primary Source Checked Directly:** Mauro Mezzini, *"Finding a Nonempty Algebraic Subset of an Edge Set in Linear Time"*, *Journal of Graph Algorithms and Applications* (JGAA) **11**(1):239–257, 2007 (`doi:10.7155/jgaa.00144`; `jgaa:paper144`; `Zbl 1161.68687`), downloaded directly from VoR URL (`19` pp. == printed `pp. 239–257`, `220,004` B, SHA-256 `20476e4ee1e272a89cf8a3548cf71587e3606bc1901254c278894a9f61e93de1`, checked pp. 1–7 and 16–19 including visual check of §6 p. 255 / PDF p. 17).

## Audited File SHA-256 Hashes

- `TARGET.md`: `f273d98308cf6cb6e3f7b680b787c2067703e0db418e8821f88bd77be3d6e702`
- `PROOF.md`: `0e59c9e2254d4e7ccc89932e7dad02731812baff61a5b36325c342f9c86af7a1`
- `verify.py`: `abb79f2ed2b37e64c52b9233d52b52de71877020bcab06d6ac6d7b8327e025c0`
- Primary source VoR PDF (`jgaa:paper144/2825`): `20476e4ee1e272a89cf8a3548cf71587e3606bc1901254c278894a9f61e93de1`

---

## 1. Statement Fidelity Against Primary Source

- **Graph & algebraic-set definitions:** Verified verbatim against Mezzini (2007) §1 (p. 240) and §2 (pp. 241–243): finite undirected graphs without parallel edges where loops may exist; binary node–edge incidence matrix $M$ with $m_{v,e} = 1 \iff v \in e$ (giving $a((v,v)) = c_v$ on loops and $a((u,v)) = c_u + c_v$ on links, p. 243); $A \subseteq E(G)$ algebraic iff $\chi_A = \sum_{v \in V(G)} c_v m_v$ for $c \in \mathbb{R}^{V(G)}$; componentwise decomposition (p. 242).
- **Verbatim open problems (§6 Closing remarks, p. 255 / PDF p. 17):** Checked visually word-for-word against PDF p. 17:
  1. *"At this point it is an open problem how to find an algebraic superset of a given edge set when the graph contains loops."*
  2. *"Another open question is that of determining if there exists a polynomial time algorithm to solve the problem of finding a maximum algebraic subset of an edge set."*
- Both open problems are resolved completely across all variants (all four subset/superset strictness combinations for OP1; decision NP-completeness, polynomial-factor inapproximability, and the $F = E(G)$ looped cubic corollary for OP2).

---

## 2. Step-by-Step Mathematical Verification

### Part 1 — Open Problem 1 (Algebraic Superset with Loops)
1. **Lemma 1.1 (Integrality on looped components):** Airtight. Any loop $\{w\} \in E_C$ pins $c_w \in \{0, 1\}$, and path induction forces $c_v \in \mathbb{Z}$ for all $v \in V_C$.
2. **Lemma 1.2 (Shrinking maps $\mathrm{sh}, \mathrm{sh}_2$):** Airtight. Case-by-case verification confirms both maps fix $\{0, 1\}$, preserve every $1$-link ($x + y = 1$), keep every $0$-link ($x + y = 0$) in $\{0, 1\}$, and strictly decrease the nonnegative integer potentials $\Phi(c)$ (outside $\{0, 1\}^{V_C}$) and $\Psi(c)$ (outside $\{-1, 0, 1, 2\}^{V_C}$). For $e_0 = u_0 v_0$ with $c_{u_0} = a \ge 1, c_{v_0} = -a$, applying $\mathrm{sh}$ exactly $a - 1$ times reaches $(1, -1)$ while keeping $e_0$ at $0$, and iterating $\mathrm{sh}_2$ then reaches $\{-1, 0, 1, 2\}^{V_C}$ preserving $(1, -1)$ on $e_0$ and preserving every $1$-edge.
3. **Lemma 1.3 (Exact 2-SAT encoding):** Airtight. Monotone 3-bit encoding $c_v = -1 + p_1(v) + p_2(v) + p_3(v)$ bijects with $\{-1, 0, 1, 2\}$, and all unary/binary edge constraints ($c_u + c_v \le 1$, $\ge 1$, $\ge 0$) match their exact truth tables on all $16$ pairs in $\{-1, 0, 1, 2\}^2$.
4. **Theorem 1.4 (Strongly polynomial-time algorithms for all 4 variants):** Airtight.
   - Looped components: exact 2-SAT calls via Lemmas 1.1–1.3 in $O(|E_i|)$ (non-strict), $O(|E_i|^2)$ (proper, strict non-proper), and $O(|E_i|^3)$ (strict proper).
   - Loopless components: complementation via $\chi_{E_i} = \sum_v \frac{1}{2} m_v$ reduces proper ($F_i \subseteq B_i \subsetneq E_i$) to Mezzini's linear-time `FIND ALGEBRAIC SUBSET` plus a linear-time spanning-tree algebraicity check on $E_i \setminus F_i$ (handling any proper-vs-improper convention cleanly), and strict proper ($F_i \subsetneq B_i \subsetneq E_i$) to checking $(E_i \setminus F_i) \setminus \{e_1\}$ for each $e_1 \in E_i \setminus F_i$ in $O(|E_i|^2)$ time.
   - Cross-component combination (including $E = \emptyset$ and isolated vertices) and total runtime bounds $O(|V| + |E|)$, $O(|V| + |E|^2)$, $O(|V| + |E|^2)$, $O(|V| + |E|^3)$ are exact.
   - Minimality witness (`c = (-1, 0, 2, 1, 2)`) independently verified as the unique $\mathbb{Q}$-solution via exact `Fraction` Gaussian elimination.

### Part 2 — Open Problem 2 (`MAX-ALG-SUBSET`)
1. **Theorem 2.1(1) (NP membership):** Airtight. Certificate $d = 2c \in \mathbb{Z}^V$ with $|d_v| \le 3|V|$ holds on looped components ($|d_v| \le 2|V(C)|$), loopless non-bipartite components (odd-cycle alternating sum gives $|d_r| \le \ell + 1 \le |V(C)|$, spanning-tree propagation gives $|d_v| \le 3|V(C)| - 2$), and bipartite components (bipartition shift pins $d_r = 0$, $|d_v| \le 2(|V(C)| - 1)$). Independently stress-tested on $C_5$ + path tail ($n = 8$, all $256$ algebraic subsets have $2c \in \mathbb{Z}^8$ and $\max|2c_v| = 6 \le 24$).
2. **Theorem 2.1(2) (NP-completeness on simple, loopless, connected graphs):** Airtight. Triangle $\{x, y, z\}$ in $E \setminus F$ forces $c_x = c_y = c_z = 0$, edges $x u_{v,i} \in E \setminus F$ force $c_{u_{v,i}} = 0$, edges $v u_{v,i} \in F$ ($k_v = L - \deg_{G_0}(v) \ge 1$) force $c_v \in \{0, 1\}$, and $E_0 \subseteq F$ forces $I = \{v \in V_0 : c_v = 1\}$ to be independent with exact cardinality $|A| = \sum_{v \in I} (k_v + \deg_{G_0}(v)) = L \cdot |I|$ (and $A_I \subsetneq F$ automatically whenever $E_0 \neq \emptyset$). Graph size bounds $|V| \le n_0^2 + n_0 + 3 \le 2n_0^2$ ($n_0 \ge 3$) and $|E| \le 2n_0^2 + 3 \le 3n_0^2$ ($n_0 \ge 2$) are exact.
3. **Theorem 2.1(3) (Polynomial-factor inapproximability):** Airtight. Recovering $I = \{v \in V_0 : v u_{v, 1} \in A\}$ preserves approximation ratio exactly, and Zuckerman (2007) rules out $|V|^{1/2 - \varepsilon}$- and $|E|^{1/2 - \varepsilon}$-approximations unless $\mathrm{P} = \mathrm{NP}$.
4. **Corollary 2.2 ($F = E(G)$ on looped cubic graphs):** Airtight. Loops at every vertex of a simple cubic graph force $c \in \{0, 1\}^{V_0}$, $S = \{v : c_v = 1\}$ independent, $|A_S| = 4|S|$ (with $A_S \subsetneq E(G)$), giving NP-completeness (Garey–Johnson–Stockmeyer 1976) and APX-hardness (Alimonti–Kann 2000).

---

## 3. Blocking Defects vs. Minor Non-Blocking Nits

- **Blocking defects:** `0`.
- **Minor non-blocking exposition nits:**
  1. *Theorem 2.1(3) (line 138):* Writes *"for every $\varepsilon > 0$ choosing $\delta = \varepsilon$ gives $n_0^{1 - \varepsilon} > |V|^{1/2 - \varepsilon}$"* — implicitly assumes $\varepsilon \in (0, 1/2)$ (which is without loss of generality since for $\varepsilon \ge 1/2$ the approximation ratio is $\le 1$, already ruled out by NP-hardness in part (2)).
  2. *Corollary 2.2 (line 151):* *"maximum degree $4$ (including loops)"* counts each loop once (i.e., $|\mathrm{star}(v)| = 4$, matching Mezzini's `star(v)` convention on pp. 241, 244, rather than degree $5$ under the loop-counts-twice convention).

---

## 4. Computational Verification

Ran `.venv/bin/python -B -W error -u targets/mezzini-jgaa2007-algebraic-subset-superset/verify.py` (exit `0`, runtime `< 1s`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0
MEZZINI07_VERIFY_OK op1_hit12=[-1, 0, 2, 1, 2] op1_300x4_sat={'nonstrict': 240, 'proper': 184, 'strict_nonproper': 183, 'strict': 130} op2_exact=K1=1,K2=2,P3=6,C3=3,P4=6,C4=6,C5=6,K4=4,diamond=8,K13=12,disconnected=9 cubic_k4=4 cubic_k33=12 ALL_CHECKS_PASSED
```
Full code inspection confirms pure integer arithmetic (zero floats, division, modulo, power, shifts, bitwise ops, or `random` imports), exact Kosaraju 2-SAT solver, exhaustive 16-pair clause check, shrinking-map check, 300 connected looped graphs $\times$ 4 modes against independent backtracking over $[-3, 4]$, exact integer Gaussian elimination over $\mathbb{Q}$ on 11 OP2 graphs, and cubic looped checks on $K_4$ and $K_{3,3}$. Independent clean-room tests additionally confirmed the mixed loopless + looped cross-component `(1a)–(1d)` logic and the NP certificate bound on $C_5 + \text{path}$.

---

## 5. Disposition

**`PASS`** (`written proof, internally audited`) — ready for Gate 3 novelty check (disjoint from Gate 2 watcher `watch-1`, i.e., `watch-2`, `watch-3`, or `watch-4`) and publication upon Gate 3 pass.
