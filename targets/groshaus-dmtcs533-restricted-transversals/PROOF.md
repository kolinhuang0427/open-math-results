# Proof of $\mathsf{NP}$-Completeness for Problem 7 (`groshaus-dmtcs533-restricted-transversals`)

- **Primary Source:** Marina Groshaus, Pavol Hell, Sulamita Klein, Loana Tito Nogueira, and Fábio Protti, *"Cycle transversals in bounded degree graphs"*, *Discrete Mathematics & Theoretical Computer Science* (DMTCS) **13**:1 (2011), pp. 45–66 (`doi:10.46298/dmtcs.533`), Section 1, Table and text on p. 46 (citing P. C. Fishburn, *Interval Orders and Interval Graphs*, Wiley, 1985).
- **Verdict:** **Proved $\mathsf{NP}$-complete** (unweighted simple interval graphs with strictly distinct integer endpoints) via a completely elementary, self-contained polynomial-time reduction directly from **`INDEPENDENT SET`** (Karp 1972), using **zero** external planarity or grid-embedding theorems.
- **Exact Verifier:** [verify.py](verify.py) — pure exact integer arithmetic (AST-enforced zero floats and zero `/` true-division), including completely blind unconstrained exact `RC2` MaxSAT optimality proofs directly on the compiled interval graphs $G(2K_1), G(K_2), G(P_3), G(K_3)$.

> **Scope Note:** This proof settles **Problem 7 ONLY** of Table 1 (p. 46) of Groshaus–Hell–Klein–Nogueira–Protti (*DMTCS* **13**:1, 2011): $K_{1,3}$-TRANSVERSAL on interval graphs (equivalently, *Proper/Unit Interval Vertex Deletion on interval graphs*, *Claw-Free Vertex Deletion on interval graphs*, and Fishburn's 1985 *maximum semiorder in an interval order*), together with its immediate Corollary 1 (`chordal -> unit interval` vertex deletion of Cao–Ke–Otachi–You 2018). Problems 6, 8, 9, and 10 of Table 1 are outside scope (Problems 6 and 9 are known polynomial-time cases, and Problems 8 and 10 are addressed elsewhere).

---

## 0. Prior-Art & Openness Confirmation (Through 2026)

Problem 7 remained open through April 2026 under all standard aliases (*proper/unit interval vertex deletion on interval graphs*, *claw-free vertex deletion on interval graphs*, *maximum indifference subgraph*, *maximum semiorder in an interval order*):
- **Cao, Ke, Otachi, and You** (*FSTTCS 2017* / *Theor. Comput. Sci.* **745**:75–86, 2018, `doi:10.1016/j.tcs.2018.05.039`, `arXiv:1707.08690v2` L258–259) explicitly list `\problem{interval}{unit interval}` (alongside `\problem{chordal}{cluster}` and `\problem{chordal}{unit interval}`) as open.
- **Bonomo-Braberman, Nascimento, Oliveira, Souza, and Szwarcfiter** (*COCOON 2020* / *Int. Trans. Oper. Res.* **31**(1):296–315, 2024, `doi:10.1111/itor.13100`, `arXiv:2004.05672v1` L181–186) explicitly describe Claw-Free Vertex Deletion on interval graphs (equivalent by Roberts' theorem to `interval -> unit interval`) as *"a long standing open problem"*.
- **Subsequent citing works through April 2026:** **Otachi–Suzuki–Tamura** (*SWAT 2024*, `arXiv:2405.15492`) solve Induced Cluster/Polar/Split Subgraph on mim-width-1 graphs (not Unit Interval), and **Yixin Cao** (*Cluster Vertex Deletion on Chordal Graphs*, `arXiv:2604.20457`, April 2026) resolves `chordal -> cluster` while leaving `interval -> unit interval` and `chordal -> unit interval` open.

---

## 1. Main Theorem and Overview

**Theorem 1 (Resolution of Problem 7 / Fishburn 1985).**
*Given a finite simple interval graph $G = (V, E)$ (even with an explicit interval model having pairwise distinct integer endpoints) and an integer $\ell \ge 0$, deciding whether there exists a vertex subset $T \subseteq V$ with $|T| \le \ell$ such that $G - T$ is $K_{1,3}$-free (equivalently, a proper interval / unit interval / indifference graph) is **$\mathsf{NP}$-complete**.*

**Corollary 1.** *Equivalently, computing a maximum-size induced semiorder of an interval order (Fishburn 1985), Claw-Free Vertex Deletion on interval graphs, and `chordal -> unit interval` vertex deletion (Cao–Ke–Otachi–You 2018, since every interval graph is chordal) are all $\mathsf{NP}$-complete.*

### Proof Roadmap
Membership in $\mathsf{NP}$ is immediate: given $T \subseteq V$, verify $|T| \le \ell$ and check that $G - T$ has no induced $K_{1,3}$ in polynomial time ($O(|V|^4)$ directly, or linear time via Roberts' proper-interval recognition).

For $\mathsf{NP}$-hardness, we reduce from **`INDEPENDENT SET`** (Karp 1972): given a finite simple graph $H = (V_H, E_H)$ and integer $K$, decide whether $\alpha(H) \ge K$. Our reduction has four completely self-contained components:
1. **Multi-layer parallel wire grid (Lemma 1):** Using $k$ parallel tracks across $R + 1$ layers with stride $M = 8k + 16$ and forced intervals $a_{i, c}, u_{i, c}$, the optional segments $s_{i, c}$ on each track behave as independent paths $P_{R+1}$ (no two consecutive segments $s_{i, c}, s_{i, c+1}$ can coexist, while any non-consecutive selection across all $k$ tracks simultaneously is claw-free, proved by mod-8 arithmetic and explicit two-point hitting certificates). Omitting $s_{i, c}$ splits a track into independent horizontal **bars**, and a simple 2-endpoint weight lock forces every bar $b$ to carry a single constant Boolean bit $x_b \in \{0, 1\}$ (all-even vs. all-odd segments).
2. **Exact 2-variable adjacent-row gate intervals (Lemma 2):** At any interior even layer $c$, for any adjacent tracks $(i, i + 1)$ and any target bit pair $(a, b) \in \{0, 1\}^2$, a single optional interval $g_{i, c}^{(a, b)}$ can be added without creating a claw **if and only if** track $i$ has bit $a$ and track $i + 1$ has bit $b$ (completely independent of all other $k - 2$ tracks, and with zero interference across gates spaced by $\ge 4$ layers). Thus any adjacent-row bar-visibility 2-CSP with arbitrary non-negative integer edge tables compiles directly into a vertex-weighted interval graph.
3. **Explicit 4-row `XOR` and `SWAP` gadgets (Lemma 3):** Using the elementary identity $10 - (x + y + z - 2w)^2$ decomposed over the $6$ edges of $K_4$ with weights in $\{0, 1, 2, 3\}$, we embed a reusable 4-row gadget `xor_03_to_2` ($y = x \oplus z$) and compose it three times into a 4-row wire-crossing gadget `swap_03` ($(a, b) \mapsto (b, a)$). Bubble-routing brings each edge $\{u, v\} \in E_H$ to adjacent main tracks and applies a 4-row `NAND` gadget.
4. **Polynomial-size unweighted realization with distinct endpoints (Lemma 4):** Replacing each weighted template interval by $w(v)$ true twins preserves both interval-graph structure and maximum claw-free size identically, with strictly polynomial total vertex count $O(n^4 m^2 + n^2)$ (and $O(n^6)$ from cubic `INDEPENDENT SET`), and a 1-line perturbation $[D\ell_v - t, D r_v + t]$ yields $2|V|$ pairwise distinct integer endpoints.

---

## 2. Multi-Layer Parallel Wire Grid (Lemma 1)

Fix integers $k \ge 2$ and $R \ge 2$. Define the **layer stride** $M := 8k + 16$ and the grid anchor coordinates
$$P(c, i) := M c + 8 i \qquad (c \in \mathbb{Z},\; 0 \le i \le k - 1).$$
Note two immediate arithmetic properties used throughout:
- **(P1) Congruence mod 8:** Since $M = 8(k + 2)$, we have $P(c, i) \equiv 0 \pmod 8$ for all $(c, i)$.
- **(P2) Uniqueness & adjacent-track step:** Since $0 \le 8 i \le 8(k - 1) < M$, the map $(c, i) \mapsto P(c, i)$ is injective on $\mathbb{Z} \times \{0, \dots, k - 1\}$, and $P(c, i) + 8 = P(c, i + 1)$ whenever $0 \le i \le k - 2$. Moreover, $P(c + 1, i) - P(c, i) = M$.

For every $i \in \{0, \dots, k - 1\}$ and every $c \in \{0, 1, \dots, R\}$, define two **forced** closed intervals and one **optional wire-segment** closed interval:
$$a_{i, c} := [P(c - 1, i),\; P(c, i)], \qquad u_{i, c} := [P(c, i) - 2,\; P(c + 1, i) + 4],$$
$$s_{i, c} := [P(c, i) + 2,\; P(c + 1, i)].$$
Observe their exact lengths: $|a_{i, c}| = M$, $|u_{i, c}| = M + 6$, and $|s_{i, c}| = M - 2$. Set $\mathcal{F} := \{a_{i, c}, u_{i, c} : 0 \le i < k,\; 0 \le c \le R\}$.

Recall that by Helly's property for closed intervals on $\mathbb{R}$, an interval $I$ in a family $\mathcal{S}$ is **not** the center of an induced claw $K_{1,3}$ in the intersection graph of $\mathcal{S}$ if and only if there exist two real points $p_I, q_I \in \mathbb{R}$ (**two-point hitting certificate**) such that every interval $J \in \mathcal{S}$ intersecting $I$ contains either $p_I$ or $q_I$.

**Lemma 1 (Parallel Wire Grid).**
1. *(Claw-freeness of non-consecutive selections)* For each $i \in \{0, \dots, k - 1\}$, let $C_i \subseteq \{0, 1, \dots, R\}$ contain no two consecutive integers (i.e., $\{c, c + 1\} \not\subseteq C_i$ for all $c$). Then the family
   $$\mathcal{S} := \mathcal{F} \cup \{s_{i, c} : 0 \le i < k,\; c \in C_i\}$$
   induces a **claw-free** interval graph.
2. *(Consecutive blocking claws)* For every $0 \le i < k$ and $0 \le c \le R - 1$, the four intervals $\{u_{i, c};\; a_{i, c},\; s_{i, c},\; s_{i, c + 1}\}$ induce a claw $K_{1, 3}$ with center $u_{i, c}$.

**Proof.**
**Part 2:** Since $P(c, i) - 2 < P(c, i) < P(c, i) + 2 < P(c + 1, i) < P(c + 1, i) + 2 < P(c + 1, i) + 4$, the center $u_{i, c} = [P(c, i) - 2,\; P(c + 1, i) + 4]$ intersects all three of $a_{i, c} = [P(c - 1, i), P(c, i)]$, $s_{i, c} = [P(c, i) + 2, P(c + 1, i)]$, and $s_{i, c + 1} = [P(c + 1, i) + 2, P(c + 2, i)]$, while those three leaves are strictly ordered and pairwise disjoint.

**Part 1:** We exhibit an explicit two-point hitting certificate $(p_I, q_I)$ for every $I \in \mathcal{S}$. Note that across $\mathcal{S}$, every left endpoint satisfies $\ell_J \equiv 0, 2, 6 \pmod 8$, every right endpoint satisfies $r_J \equiv 0, 4 \pmod 8$, and every interval has length $\ge M - 2$.

- **Case 1: $I = s_{i, c} = [P(c, i) + 2,\; P(c + 1, i)]$.** Set $(p_I, q_I) := (P(c, i) + 2,\; P(c + 1, i))$. Since $q_I - p_I = M - 2$ and every $J \in \mathcal{S}$ has length $\ge M - 2$, no $J \in \mathcal{S}$ can lie strictly inside $(p_I, q_I)$, so every neighbor of $I$ contains $p_I$ or $q_I$.

- **Case 2: $I = a_{i, c} = [P(c - 1, i),\; P(c, i)]$.** Set $(p_I, q_I) := (P(c - 1, i),\; P(c, i))$ (gap $M$). Any $J \in \mathcal{S}$ lying strictly inside $(p_I, q_I)$ must have length $< M$, hence $J = s_{j, t} = [P(t, j) + 2,\; P(t + 1, j)]$. This requires $P(c - 1, i) < P(t, j) + 2$ and $P(t, j) + M = P(t + 1, j) < P(c - 1, i) + M$, i.e., $-2 < P(t, j) - P(c - 1, i) < 0$, which is impossible since $P(t, j) - P(c - 1, i) \equiv 0 \pmod 8$ by (P1). Hence every neighbor of $I$ contains $p_I$ or $q_I$.

- **Case 3: $I = u_{i, c} = [P(c, i) - 2,\; P(c + 1, i) + 4]$.** First determine all $J \in \mathcal{S}$ lying strictly inside $(P(c, i) - 2,\; P(c + 1, i) + 4)$:
  - $J = u_{j, t}$ has length $M + 6$, impossible.
  - $J = a_{j, t} = [P(t - 1, j), P(t, j)]$ requires $-2 < P(t - 1, j) - P(c, i) < 4$; by (P1)–(P2), the unique solution is $P(t - 1, j) = P(c, i)$, i.e., $J = a_{i, c + 1}$ (which contains $P(c, i)$).
  - $J = s_{j, t} = [P(t, j) + 2, P(t + 1, j)]$ requires $-4 < P(t, j) - P(c, i) < 4$; by (P1)–(P2), the unique solution is $J = s_{i, c}$.

  Next observe that no $J \in \mathcal{S}$ intersecting $I$ can lie strictly to the left of $P(c, i)$, because that would require $r_J \in \{P(c, i) - 2,\; P(c, i) - 1\} \equiv \{6, 7\} \pmod 8$, contradicting $r_J \equiv 0, 4 \pmod 8$. Now split on $c \in C_i$:
  - **Subcase 3a ($c \notin C_i$, so $s_{i, c} \notin \mathcal{S}$):** Set $(p_I, q_I) := (P(c, i),\; P(c + 1, i) + 4)$. No neighbor lies left of $p_I$, no neighbor lies right of $q_I = r_I$, and the only interval of $\mathcal{S}$ strictly inside $(\ell_I, r_I)$ is $a_{i, c + 1}$, which contains $p_I = P(c, i)$.
  - **Subcase 3b ($c \in C_i$, so $c + 1 \notin C_i$ and $s_{i, c + 1} \notin \mathcal{S}$):** Set $(p_I, q_I) := (P(c, i),\; P(c + 1, i))$. No neighbor lies left of $p_I$; no interval of $\mathcal{S}$ lies strictly inside $(p_I, q_I)$ (by Case 2; note $a_{i, c+1}$ and $s_{i, c}$ both contain $q_I = P(c + 1, i)$); and any neighbor strictly right of $q_I$ must satisfy $\ell_J \in \{P(c + 1, i) + 1,\; \dots,\; P(c + 1, i) + 4\}$. Since $\ell_J \equiv 0, 2, 6 \pmod 8$, the unique possible value is $\ell_J = P(c + 1, i) + 2$, which by (P2) belongs exclusively to $s_{i, c + 1} \notin \mathcal{S}$.

Thus every $I \in \mathcal{S}$ has a two-point hitting certificate, proving $\mathcal{S}$ is claw-free. $\blacksquare$

---

## 3. Exact 2-Variable Adjacent-Row Gate Intervals (Lemma 2)

For any track $i \in \{0, \dots, k - 2\}$, any **even** interior layer $c \in \{2, 4, \dots, R - 2\}$, and any bit pair $(a, b) \in \{0, 1\}^2$, define the **gate interval**
$$g_{i, c}^{(a, b)} := \big[P(c, i) + \delta_a,\; P(c + 1, i) + \gamma_b\big], \qquad \delta_1 := -3,\ \delta_0 := +1,\quad \gamma_1 := +6,\ \gamma_0 := +10.$$
Observe that $|g_{i, c}^{(a, b)}| \in \{M + 5, M + 9, M + 13\}$, and since $i \le k - 2$, (P2) gives $P(c + 1, i) + 8 = P(c + 1, i + 1)$.

**Lemma 2 (Exact Adjacent-Row Gate Lemma).** *Let $\mathcal{S} = \mathcal{F} \cup \{s_{j, t} : 0 \le j < k,\; t \in C_j\}$ satisfy the non-consecutive hypothesis of Lemma 1, and let $\mathcal{G}_S$ be a set of gate intervals $g_{i, c}^{(a, b)}$ ($0 \le i \le k - 2$, $c \in \{2, 4, \dots, R - 2\}$ even) whose layers are pairwise separated by $|c - c'| \ge 4$.*
1. *(Soundness / Prohibition Claws)* For any single gate $g = g_{i, c}^{(a, b)}$:
   - if $a = 1$ and $c \in C_i$, then $\{g;\; a_{i, c},\; s_{i, c},\; u_{i + 1, c + 1}\}$ is a claw in $\mathcal{S} \cup \{g\}$;
   - if $a = 0$ and $c - 1 \in C_i$, then $\{u_{i, c - 1};\; a_{i, c - 1},\; s_{i, c - 1},\; g\}$ is a claw in $\mathcal{S} \cup \{g\}$;
   - if $b = 1$ and $c + 2 \in C_{i + 1}$, then $\{u_{i + 1, c + 1};\; g,\; a_{i + 1, c + 2},\; s_{i + 1, c + 2}\}$ is a claw in $\mathcal{S} \cup \{g\}$;
   - if $b = 0$ and $c + 1 \in C_{i + 1}$, then $\{g;\; u_{i, c - 1},\; a_{i + 1, c + 1},\; s_{i + 1, c + 1}\}$ is a claw in $\mathcal{S} \cup \{g\}$.
2. *(Completeness / Exact Compatibility)* If every $g_{i, c}^{(a, b)} \in \mathcal{G}_S$ satisfies
   $$a = 1 \implies c \notin C_i, \qquad a = 0 \implies c - 1 \notin C_i, \qquad b = 1 \implies c + 2 \notin C_{i + 1}, \qquad b = 0 \implies c + 1 \notin C_{i + 1},$$
   then $\mathcal{S} \cup \mathcal{G}_S$ induces a **claw-free** interval graph.

**Proof.**
**Part 1:** Direct endpoint check (using $P(c + 1, i + 1) = P(c + 1, i) + 8$ and $P(c, i + 1) = P(c, i) + 8$):
- ($a = 1, c \in C_i$): $g = [P(c, i) - 3,\; P(c + 1, i) + \gamma_b]$ ($\gamma_b \ge 6$) intersects $a_{i, c} = [P(c - 1, i), P(c, i)]$, $s_{i, c} = [P(c, i) + 2, P(c + 1, i)]$, and $u_{i + 1, c + 1} = [P(c + 1, i) + 6, P(c + 2, i + 1) + 4]$, which are pairwise disjoint ($P(c, i) < P(c, i) + 2 < P(c + 1, i) < P(c + 1, i) + 6$).
- ($a = 0, c - 1 \in C_i$): $u_{i, c - 1} = [P(c - 1, i) - 2,\; P(c, i) + 4]$ intersects $a_{i, c - 1}$ (ends at $P(c - 1, i)$), $s_{i, c - 1} = [P(c - 1, i) + 2, P(c, i)]$, and $g = [P(c, i) + 1, P(c + 1, i) + \gamma_b]$, pairwise disjoint.
- ($b = 1, c + 2 \in C_{i + 1}$): $u_{i + 1, c + 1} = [P(c + 1, i + 1) - 2,\; P(c + 2, i + 1) + 4]$ intersects $g$ (ends at $P(c + 1, i) + 6 = P(c + 1, i + 1) - 2$), $a_{i + 1, c + 2} = [P(c + 1, i + 1), P(c + 2, i + 1)]$, and $s_{i + 1, c + 2} = [P(c + 2, i + 1) + 2, P(c + 3, i + 1)]$, pairwise disjoint.
- ($b = 0, c + 1 \in C_{i + 1}$): $g = [P(c, i) + \delta_a,\; P(c + 1, i + 1) + 2]$ ($\delta_a \le 1$) intersects $u_{i, c - 1}$ (ends at $P(c, i) + 4$), $a_{i + 1, c + 1} = [P(c, i) + 8, P(c + 1, i + 1)]$, and $s_{i + 1, c + 1} = [P(c + 1, i + 1) + 2, P(c + 2, i + 1)]$, pairwise disjoint ($P(c, i) + 4 < P(c, i) + 8 < P(c + 1, i + 1) < P(c + 1, i + 1) + 2$).

**Part 2:** First observe that any two distinct gates $g, g' \in \mathcal{G}_S$ with $c(g') \ge c(g) + 4$ satisfy
$$\ell_{g'} - r_g \ge \big(M(c + 4) - 3\big) - \big(M(c + 1) + 8(k - 2) + 10\big) = 3M - 8k + 3 = 16k + 51 > M + 13.$$
Since every interval in $\mathcal{S} \cup \mathcal{G}_S$ has length at most $M + 13$, no interval in $\mathcal{S} \cup \mathcal{G}_S$ intersects two distinct gates of $\mathcal{G}_S$. Thus it suffices to verify a two-point hitting certificate for every interval in $\mathcal{S} \cup \{g\}$ for a single gate $g = g_{i, c}^{(a, b)}$.

**(i) Center $g$:** Define
$$p_g := \begin{cases} P(c, i) & \text{if } a = 1, \\ P(c, i) + 4 & \text{if } a = 0, \end{cases} \qquad q_g := \begin{cases} P(c + 1, i) + 6 & \text{if } b = 1, \\ P(c + 1, i) + 8 & \text{if } b = 0. \end{cases}$$
Check all three regions of $g$ for any neighbor $J \in \mathcal{S}$:
- *Left of $p_g$ ($r_J \in [\ell_g, p_g - 1]$):* For $a = 1$, $[\ell_g, p_g - 1] \equiv \{5, 6, 7\} \pmod 8$; for $a = 0$, $[\ell_g, p_g - 1] \equiv \{1, 2, 3\} \pmod 8$. Neither contains $0$ or $4 \pmod 8$, so no $J \in \mathcal{S}$ lies strictly left of $p_g$.
- *Right of $q_g$ ($\ell_J \in [q_g + 1, r_g]$):* Empty if $b = 1$; if $b = 0$, $[q_g + 1, r_g] = \{P(c + 1, i + 1) + 1,\; P(c + 1, i + 1) + 2\}$, whose only left endpoint in $\mathcal{S}$ is $s_{i + 1, c + 1}$, which is absent since $b = 0 \implies c + 1 \notin C_{i + 1}$.
- *Strictly inside $(p_g, q_g)$:* Subtracting $P(c, i)$ and using $P(t, j) \equiv 0 \pmod 8$ and (P2):
  - $J = a_{j, t}$ requires $P(t - 1, j) - P(c, i) \in (p_g - P(c, i),\; q_g - P(c + 1, i)) \subseteq (0, 8)$, impossible mod $8$.
  - $J = u_{j, t}$ (length $M + 6$) requires $2 < P(t, j) - P(c, i) < 4$ (when $a = 1, b = 0$) or has length $\ge q_g - p_g$ (all other cases), impossible mod $8$.
  - $J = s_{j, t}$ requires $P(t, j) - P(c, i) \in (p_g - P(c, i) - 2,\; q_g - P(c + 1, i))$: for $a = 0$ this is contained in $(2, 8)$ (impossible mod $8$); for $a = 1$ this is contained in $(-2, 8)$, whose unique mod-$8$ solution is $P(t, j) = P(c, i)$, i.e., $J = s_{i, c}$, which is absent since $a = 1 \implies c \notin C_i$.

Hence $(p_g, q_g)$ hits every neighbor of $g$ in $\mathcal{S}$.

**(ii) Centers $I \in \mathcal{S}$:** Since $|g| \ge M + 5 > M + 4$, $g$ can never lie strictly inside the hitting gap $(p_I, q_I)$ of Lemma 1 for any $I \in \mathcal{S}$ (whose gaps have length $M - 2, M,$ or $M + 4$). Thus $g$ already hits $\{p_I, q_I\}$ whenever $g$ intersects $a_{j, t}$ or $s_{j, t}$ (where $p_I = \ell_I, q_I = r_I$). For $I = u_{j, t} = [P(t, j) - 2,\; P(t + 1, j) + 4]$:
- *$g$ strictly left of $p_I = P(t, j)$:* Requires $r_g \in \{P(t, j) - 2,\; P(t, j) - 1\} \equiv \{6, 7\} \pmod 8$. This is impossible if $b = 0$ ($r_g \equiv 2 \pmod 8$). If $b = 1$, $r_g = P(c + 1, i + 1) - 2$, so by (P2) this occurs solely at $(j, t) = (i + 1, c + 1)$. Here $c + 2 \notin C_{i + 1}$, so we replace $(p_I, q_I)$ by $(p'_I, q'_I) := (P(c + 1, i + 1) - 2,\; P(c + 2, i + 1))$: $p'_I = \ell_I$ hits $g$ (and nothing lies left of $\ell_I$); nothing lies strictly right of $q'_I$ because $s_{i + 1, c + 2} \notin \mathcal{S}$; and no $J \in \mathcal{S}$ lies strictly inside $(p'_I, q'_I)$ (gap $M + 2$: $|u| = M + 6 > M + 2$, while $a_{j', t'}$ and $s_{j', t'}$ would require $P(\cdot) - P(c + 1, i + 1) \in (-4, 0)$, impossible mod $8$).
- *$g$ strictly right of $q_I$:* Only possible in Subcase 3b ($q_I = P(t + 1, j)$ and $t \in C_j$), requiring $\ell_g \in \{P(t + 1, j) + 1,\; \dots,\; P(t + 1, j) + 4\} \equiv \{1, 2, 3, 4\} \pmod 8$. Impossible if $a = 1$ ($\ell_g \equiv 5 \pmod 8$). If $a = 0$, $\ell_g = P(c, i) + 1$, so by (P2) this occurs solely at $(j, t) = (i, c - 1)$ — contradicting $t = c - 1 \in C_i$, since $a = 0 \implies c - 1 \notin C_i$.

Therefore every interval in $\mathcal{S} \cup \mathcal{G}_S$ has a two-point hitting certificate, so $\mathcal{S} \cup \mathcal{G}_S$ is claw-free. $\blacksquare$

---

## 4. Bar-Visibility 2-CSP Compilation, 4-Row `XOR`/`SWAP` Gadgets, and Weights (Lemmas 3 & 4)

### 4.1 Bar-Visibility 2-CSP and Weight Locking
An **adjacent-row bar-visibility 2-CSP** $\mathcal{I} = (k, R_{\text{final}}, \mathcal{B}, \mathcal{E})$ consists of:
- tracks $\{0, \dots, k - 1\}$ and an odd horizon $R_{\text{final}} \ge 5$;
- a finite set $\mathcal{B}$ of **bars**, where each bar $b \in \mathcal{B}$ occupies a track $r(b) \in \{0, \dots, k - 1\}$, an interval $[L(b), R(b)] \subseteq [0, R_{\text{final}}]$ with $L(b)$ even, $R(b)$ odd, $2M_b := R(b) - L(b) + 1 \ge 4$, and a unary bonus $u_b \in \{0, 1\}$, such that consecutive bars on the same track are separated by at least $2$ empty layers ($L(b_2) \ge R(b_1) + 3$);
- a finite set $\mathcal{E}$ of **gates**, where each gate $e \in \mathcal{E}$ couples two bars $u_e, v_e \in \mathcal{B}$ on adjacent tracks ($r(v_e) = r(u_e) + 1$) at a dedicated even layer $c_e \in [L(u_e) + 2, R(u_e) - 3] \cap [L(v_e) + 2, R(v_e) - 3]$ via a non-negative integer table $f_e : \{0, 1\}^2 \to \mathbb{Z}_{\ge 0}$, with distinct gates satisfying $|c_e - c_{e'}| \ge 4$.

Its optimal 2-CSP objective is
$$\mathrm{OPT}(\mathcal{I}) := \max_{x \in \{0, 1\}^{\mathcal{B}}} \left(\sum_{e \in \mathcal{E}} f_e(x_{u_e}, x_{v_e}) + \sum_{b \in \mathcal{B}} u_b x_b\right).$$

**Compilation to a weighted interval graph $G_w(\mathcal{I})$:** Set $R := R_{\text{final}} + 2$, $U_{\text{tot}} := \sum_{b \in \mathcal{B}} u_b$, $W_{\text{gates}} := \sum_{e \in \mathcal{E}} \sum_{(a, b) \in \{0, 1\}^2} f_e(a, b)$, and
$$W_{\text{lock}} := W_{\text{gates}} + U_{\text{tot}} + 1, \qquad W_{\text{seg}} := 2 W_{\text{lock}} + 2, \qquad W_{\text{forced}} := W_{\text{seg}} + W_{\text{lock}} + W_{\text{gates}} + U_{\text{tot}} + 2.$$
Create the weighted interval graph $G_w(\mathcal{I})$ with:
1. All $|\mathcal{F}| = 2k(R + 1)$ forced intervals $a_{i, c}, u_{i, c}$ ($0 \le i < k, 0 \le c \le R$), each of weight $W_{\text{forced}}$;
2. For each bar $b \in \mathcal{B}$ (on track $i = r(b)$, layers $L(b) \le c \le R(b)$), the $2M_b$ wire segments $s_{i, c}$ with weights:
   $$w(s_{i, c}) := \begin{cases} W_{\text{seg}} + W_{\text{lock}} + u_b & \text{if } c = L(b) + 1, \\ W_{\text{seg}} + W_{\text{lock}} & \text{if } c = R(b) - 1, \\ W_{\text{seg}} & \text{otherwise} \end{cases}$$
   *(well-defined since $2M_b \ge 4 \implies L(b) + 1 < R(b) - 1$)*;
3. For each gate $e \in \mathcal{E}$ and each $(a, b) \in \{0, 1\}^2$ with $f_e(a, b) > 0$, the gate interval $g_{r(u_e), c_e}^{(a, b)}$ of weight $f_e(a, b)$.

Set the baseline constant $B_0 := |\mathcal{F}| W_{\text{forced}} + \sum_{b \in \mathcal{B}} (M_b W_{\text{seg}} + W_{\text{lock}})$.

**Lemma 3 (Exact Compilation Equivalence).**
$$\max\big\{w(S) : S \subseteq V(G_w(\mathcal{I})),\; G_w(\mathcal{I})[S] \text{ claw-free}\big\} \;=\; B_0 + \mathrm{OPT}(\mathcal{I}).$$

**Proof.**
**($\ge$):** Given any $x \in \{0, 1\}^{\mathcal{B}}$, take $S(x)$ consisting of all forced intervals $\mathcal{F}$, all wire segments $s_{r(b), c}$ with $L(b) \le c \le R(b)$ and $c \equiv x_b \pmod 2$ for each $b \in \mathcal{B}$, and for each gate $e \in \mathcal{E}$ with $f_e(x_{u_e}, x_{v_e}) > 0$ the single gate interval $g_{r(u_e), c_e}^{(x_{u_e}, x_{v_e})}$. Because consecutive bars on a track have $\ge 2$ empty layers between them, no two consecutive segments on any track are chosen, and at every gate layer $c_e$ the segments on tracks $r(u_e), r(v_e)$ agree with $(x_{u_e}, x_{v_e})$ across $[c_e - 1, c_e + 2]$. By Lemmas 1 and 2(2), $S(x)$ is claw-free; its weight is exactly $B_0 + \sum_e f_e(x_{u_e}, x_{v_e}) + \sum_b u_b x_b$. In particular, the all-zero baseline $S(\mathbf{0})$ has weight $\ge B_0$.

**($\le$):** First observe a property of the path $P_{2M}$ ($M \ge 2$) on vertices $\{0, 1, \dots, 2M - 1\}$ with weights $W_{\text{seg}} + W_{\text{lock}} + u_b$ on vertex $1$, $W_{\text{seg}} + W_{\text{lock}}$ on vertex $2M - 2$, and $W_{\text{seg}}$ elsewhere:
- Any independent set $I$ of size $\le M - 1$ has weight $\le (M - 1) W_{\text{seg}} + 2 W_{\text{lock}} + u_b \le M W_{\text{seg}} - 1$ (since $W_{\text{seg}} = 2 W_{\text{lock}} + 2$ and $u_b \le 1$).
- Any independent set $I$ of size $M$ cannot contain **both** $1$ and $2M - 2$ (otherwise $0, 2, 2M - 3, 2M - 1 \notin I$, leaving at most $M - 3$ vertices inside $\{3, \dots, 2M - 4\}$, so $|I| \le M - 1$). Moreover, if $1 \in I$ (resp. $2M - 2 \in I$) and $|I| = M$, deleting its closed neighborhood $\{0, 1, 2\}$ (resp. $\{2M - 3, 2M - 2, 2M - 1\}$) leaves the odd path $P_{2M - 3}$, which has a unique maximum independent set of size $M - 1$, forcing $I = \{1, 3, \dots, 2M - 1\}$ (resp. $I = \{0, 2, \dots, 2M - 2\}$). Thus the weight of $I$ is $M W_{\text{seg}} + W_{\text{lock}}$ if $I = \{0, 2, \dots, 2M - 2\}$ (constant $0$), $M W_{\text{seg}} + W_{\text{lock}} + u_b$ if $I = \{1, 3, \dots, 2M - 1\}$ (constant $1$), and $M W_{\text{seg}}$ for any other size-$M$ independent set (which omits both $1$ and $2M - 2$).

Now let $S \subseteq V(G_w(\mathcal{I}))$ be any optimal claw-free subset (so $w(S) \ge w(S(\mathbf{0})) \ge B_0$).
- **Claim A ($\mathcal{F} \subseteq S$):** Suppose $S$ omits $d \ge 1$ intervals of $\mathcal{F}$. By Lemma 1(2), each consecutive pair $\{s_{i, c}, s_{i, c + 1}\}$ inside a bar is blocked by the claw $\{u_{i, c}; a_{i, c}, s_{i, c}, s_{i, c + 1}\}$, whose forced elements $\{a_{i, c}, u_{i, c}\}$ are disjoint across distinct pairs $(i, c)$. Thus $S$ can contain both endpoints of at most $d$ consecutive bar pairs. Deleting one endpoint from each such pair removes at most $d$ segments (weight $\le d(W_{\text{seg}} + W_{\text{lock}} + 1)$) and leaves an independent set on every bar $b$ (weight $\le M_b W_{\text{seg}} + W_{\text{lock}} + u_b$). Adding at most $W_{\text{gates}}$ from all gate intervals gives
  $$w(S) - B_0 \le d\big(W_{\text{seg}} + W_{\text{lock}} + 1 - W_{\text{forced}}\big) + W_{\text{gates}} + U_{\text{tot}} = -d(W_{\text{gates}} + U_{\text{tot}} + 1) + (W_{\text{gates}} + U_{\text{tot}}) \le -1,$$
  contradicting $w(S) \ge B_0$. Hence $\mathcal{F} \subseteq S$.
- **Claim B (Every bar is constant $0$ or $1$):** Since $\mathcal{F} \subseteq S$, Lemma 1(2) ensures the chosen segments on each bar $b$ form an independent set of $P_{2M_b}$. If any bar $b^*$ fails to choose either the all-even ($0$) or all-odd ($1$) set, then $b^*$ loses at least $W_{\text{lock}}$ compared to $M_{b^*} W_{\text{seg}} + W_{\text{lock}}$, while all remaining bars plus all gates exceed their baseline by at most $U_{\text{tot}} + W_{\text{gates}} < W_{\text{lock}}$, contradicting $w(S) \ge B_0$.
- **Claim C (Exact gate decoding):** Let $x_b \in \{0, 1\}$ be the unique constant bit of each bar $b \in \mathcal{B}$. At every gate $e \in \mathcal{E}$ (layer $c_e$, bars $u_e, v_e$ alive on $[c_e - 1, c_e + 2]$), Lemma 2(1) forbids every gate interval $g_{r(u_e), c_e}^{(a, b)}$ with $(a, b) \neq (x_{u_e}, x_{v_e})$. Thus $S$ collects at most $f_e(x_{u_e}, x_{v_e})$ at each gate $e$, yielding $w(S) \le B_0 + \sum_e f_e(x_{u_e}, x_{v_e}) + \sum_b u_b x_b \le B_0 + \mathrm{OPT}(\mathcal{I})$. $\blacksquare$

### 4.2 Explicit 4-Row `XOR`, `SWAP`, and `NAND` Modules
We write $\mathrm{EQ}(u, v; W)$ for the gate table $\{(0, 0): W, (1, 1): W\}$ and $\mathrm{NAND}(u, v; W)$ for $\{(0, 0): W, (0, 1): W, (1, 0): W\}$. All modules below are laid out sequentially from left to right using a global monotone layer clock `next_c` (initialized to $2$): each gate on live adjacent-track bars $(u, v)$ is placed at the smallest even layer $c_e \ge \max(\text{next\_c}, L(u) + 2, L(v) + 2)$ and advances $\text{next\_c} \leftarrow c_e + 4$; each finished bar ends at odd layer $R := c_{\text{last}} + 3$ (ensuring $R - L + 1 \ge 6 \ge 4$ and $c_e \in [L + 2, R - 3]$); and any subsequent bar reusing that track starts at even layer $L_{\text{next}} \ge R + 3$ (guaranteeing $\ge 2$ empty layers between consecutive bars on the same track and $|c_e - c_{e'}| \ge 4$ between distinct gates). For any base track $r_0$ and weight scale $W \ge 1$, all modules below act strictly inside the 4-track strip $\{r_0, r_0 + 1, r_0 + 2, r_0 + 3\}$ (with $r_0 + 1, r_0 + 2$ free before and after each module):

1. **`NAND` across rows $(r_0, r_0 + 3)$ (`add_nand_03`):** Given live bars $a$ on $r_0$ and $b$ on $r_0 + 3$, introduce temporary bars $a_1$ on $r_0 + 1$ and $a_2$ on $r_0 + 2$ with $\mathrm{EQ}(a, a_1; W)$, $\mathrm{EQ}(a_1, a_2; W)$, and $\mathrm{NAND}(a_2, b; W)$, then end $a_1, a_2$.
   - *Exact energy:* Each of the $3$ gates contributes $\le W$, so the module contributes $\le 3W$, with equality **if and only if** $a = a_1 = a_2$ and $\neg(a = 1 \land b = 1)$ (any violation gives $\le 2W$).

2. **4-row `XOR` (`xor_03_to_2`, computing $y = x \oplus z$ on $r_0 + 2$):** Observe the exact algebraic identity over $\{0, 1\}^4$:
   $$(2 - 2xy) + (2 - 2yz) + (2 - 2xz) + (2 + 4xw - x - 2w) + (1 + 4yw - y - w) + (1 + 4zw - z - w) \;=\; 10 - (x + y + z - 2w)^2, \tag{1}$$
   where every edge term takes values in $\{0, 1, 2, 3\}$. Its maximum over $w \in \{0, 1\}$ is $10$ iff $x \oplus y \oplus z = 0$ (attained at $w = \lfloor (x + y + z)/2 \rfloor$) and $\le 9$ whenever $x \oplus y \oplus z = 1$.
   Given live bars $x$ on $r_0$ and $z$ on $r_0 + 3$, build $K_4(x, y, z, w)$ on the 4-row strip in four sequential phases (leaving 2-layer gaps before reusing $r_0 + 1$ or $r_0 + 2$):
   - *Phase 1:* Temporary bars $x_1$ ($r_0 + 1$), $x_2$ ($r_0 + 2$); gates $\mathrm{EQ}(x, x_1; 4W)$, $\mathrm{EQ}(x_1, x_2; 4W)$, and $(x_2, z) \mapsto W(2 - 2x_2 z)$; end $x_1, x_2$.
   - *Phase 2:* Bars $w$ ($r_0 + 1$), $w_2$ ($r_0 + 2$); gates $\mathrm{EQ}(w, w_2; 4W)$, $(x, w) \mapsto W(2 + 4xw - x - 2w)$, and $(w_2, z) \mapsto W(1 + 4w_2 z - w_2 - z)$; end $w_2$ (keep $w$ live).
   - *Phase 3:* Output bar $y$ ($r_0 + 2$); gates $(w, y) \mapsto W(1 + 4wy - w - y)$ and $(y, z) \mapsto W(2 - 2yz)$; end $w$.
   - *Phase 4:* Temporary bar $x_3$ ($r_0 + 1$); gates $\mathrm{EQ}(x, x_3; 4W)$ and $(x_3, y) \mapsto W(2 - 2x_3 y)$; end $x_3$.
   - *Exact energy:* In any assignment to $(x, z, y, w, x_1, x_2, w_2, x_3)$, if $x_2 \neq x$ then at least one of $\mathrm{EQ}(x, x_1; 4W), \mathrm{EQ}(x_1, x_2; 4W)$ is broken (loss $\ge 4W$), while flipping $(x_1, x_2) \to (x, x)$ loses at most $2W$ on $(x_2, z)$, strictly increasing total weight by $\ge 2W$. Identically, flipping $w_2 \to w$ gains $\ge 4W - 3W = W$ whenever $w_2 \neq w$, and flipping $x_3 \to x$ gains $\ge 4W - 2W = 2W$ whenever $x_3 \neq x$. Hence every optimal internal assignment satisfies $x_1 = x_2 = x_3 = x$ and $w_2 = w$, where the $4$ equalities contribute $16W$ and the $6$ edges of $K_4$ sum by (1) to $W(10 - (x + y + z - 2w)^2)$. Therefore `xor_03_to_2` contributes **at most $26W$**, with equality **if and only if** $y = x \oplus z$ (and $\le 25W$ whenever $y \neq x \oplus z$).

3. **4-row `SWAP` (`swap_03`, swapping $(a, b)$ on $(r_0, r_0 + 3)$ to $(c_0, d_3) = (b, a)$):** Compose `xor_03_to_2` three times using $4W$-equality transfers:
   - Call `xor_03_to_2`$(a, b \to m_2)$, end $b$ on $r_0 + 3$, start $m_3$ on $r_0 + 3$ with $\mathrm{EQ}(m_2, m_3; 4W)$, end $m_2$.
   - Call `xor_03_to_2`$(a, m_3 \to c_2)$, end $a$ on $r_0$, start $c_1$ ($r_0 + 1$) and $c_0$ ($r_0$) with $\mathrm{EQ}(c_2, c_1; 4W), \mathrm{EQ}(c_1, c_0; 4W)$, end $c_2, c_1$.
   - Call `xor_03_to_2`$(c_0, m_3 \to d_2)$, end $m_3$ on $r_0 + 3$, start $d_3$ on $r_0 + 3$ with $\mathrm{EQ}(d_2, d_3; 4W)$, end $d_2$.
   - *Exact energy:* Summing individual upper bounds across the $3$ XOR modules ($\le 26W$ each) and $4$ transfer equalities ($\le 4W$ each), `swap_03` contributes **at most $94W$**, with equality **if and only if** $m_3 = m_2 = a \oplus b$, $c_0 = c_1 = c_2 = a \oplus m_3 = b$, and $d_3 = d_2 = c_0 \oplus m_3 = a$ (any violation gives $\le 93W$).

### 4.3 True Twins and Strictly Distinct Integer Endpoints (Lemma 4)
**Lemma 4 (Unweighted Simple Interval Realization).** *Given a vertex-weighted closed-interval family $\{(I_v, w_v) : v \in V\}$ with integer endpoints $I_v = [\ell_v, r_v]$ and positive integer weights $w_v \ge 1$ ($N_{\text{tot}} := \sum_v w_v$), replace each $v$ by $w_v$ copies and index all $N_{\text{tot}}$ resulting vertices globally by $t \in \{1, \dots, N_{\text{tot}}\}$. Setting $D := 2 N_{\text{tot}} + 2$, the closed intervals*
$$I'_t := \big[D\ell_{v(t)} - t,\; D r_{v(t)} + t\big] \qquad (t = 1, \dots, N_{\text{tot}})$$
*have $2 N_{\text{tot}}$ **pairwise distinct** integer endpoints, define the exact true-twin expansion graph $G$ (an unweighted simple interval graph), and satisfy*
$$\max\big\{|S| : S \subseteq V(G),\; G[S] \text{ claw-free}\big\} \;=\; \max\big\{w(U) : U \subseteq V,\; G_w[U] \text{ claw-free}\big\}.$$

**Proof.** Left endpoints satisfy $(D\ell - t) \bmod D = D - t \in [N_{\text{tot}} + 2, 2N_{\text{tot}} + 1]$ and right endpoints satisfy $(Dr + t) \bmod D = t \in [1, N_{\text{tot}}]$, so all $2N_{\text{tot}}$ endpoints are pairwise distinct. If $I_u, I_v$ intersect ($\max(\ell_u, \ell_v) \le \min(r_u, r_v)$), then $D\ell_u - t_u < D\ell_u \le D r_v < D r_v + t_v$ and symmetrically, so $I'_{t_u} \cap I'_{t_v} \neq \emptyset$. If $I_u, I_v$ are disjoint ($r_u + 1 \le \ell_v$), then $D r_u + t_u \le D r_u + N_{\text{tot}} < D(r_u + 1) - N_{\text{tot}} \le D\ell_v - t_v$, so $I'_{t_u} \cap I'_{t_v} = \emptyset$. Thus $G$ is the exact true-twin expansion of $G_w$. Finally, replacing each vertex $v \in U$ of a claw-free $U \subseteq V$ by its entire twin-clique $Q_v$ preserves claw-freeness (three non-adjacent leaves of a claw must lie in distinct twin-cliques, and any common neighbor must lie in a fourth distinct twin-clique, lifting back to a claw in $G_w[U]$); conversely, projecting any claw-free $S \subseteq V(G)$ to $U := \{v : S \cap Q_v \neq \emptyset\}$ picks one representative per $v \in U$ as an induced subgraph of $G[S]$, so $G_w[U]$ is claw-free with $w(U) \ge |S|$. $\blacksquare$

---

## 5. Proof of Theorem 1 (Full Reduction from `INDEPENDENT SET`)

Given an `INDEPENDENT SET` instance $(H, K)$ with $n = |V(H)|$, $m = |E(H)|$:
- Handle trivial edge cases immediately: if $K \le 0$ or ($n \le 1$ and $K \le n$), output $(K_1, \ell = 0)$ (distinct-endpoint interval $[0, 1]$); if $K > n$, output $(K_{1, 3}, \ell = 0)$ (distinct-endpoint intervals $[0, 11], [1, 2], [4, 5], [7, 8]$).
- Assume $n \ge 2$ and $1 \le K \le n$. Label $V(H) = \{0, 1, \dots, n - 1\}$ and set $W_{\text{hard}} := n + 1$, $k := 3n - 2$. Initialize a bar-visibility 2-CSP $\mathcal{I}(H)$ on $k$ tracks with $n$ initial main bars on tracks $0, 3, 6, \dots, 3(n - 1)$ starting at layer $0$, tracking the current slot permutation $\pi$ of $V(H)$:
  - For each edge $\{u, v\} \in E(H)$, let $s_u < s_v$ be the current slots of $u, v$. Repeatedly apply `swap_03` on strip $\{3s_u, 3s_u + 1, 3s_u + 2, 3s_u + 3\}$ with scale $W_{\text{hard}}$ (updating $\pi$ and advancing $s_u \leftarrow s_u + 1$) until $s_u = s_v - 1$. Then apply `add_nand_03` on strip $\{3s_u, 3s_u + 1, 3s_u + 2, 3s_u + 3\}$ with scale $W_{\text{hard}}$.
  - Let $N_{\text{swaps}} \le (n - 2)m$ be the total number of `swap_03` calls. Choose odd $R_{\text{final}} \ge \text{next\_c} + 3$, set $u_b := 1$ on each of the $n$ final main bars, and end all $n$ main bars at $R_{\text{final}}$ (all other bars have $u_b := 0$).
- Compile $\mathcal{I}(H)$ via Lemma 3 to $G_w(\mathcal{I}(H))$ and expand via Lemma 4 to the unweighted simple distinct-endpoint interval graph $G(H)$ with $N_{\text{tot}}$ vertices. Output $(G(H),\; \ell := N_{\text{tot}} - (B_0 + M_{\text{hard}} + K))$, where $M_{\text{hard}} := (94 N_{\text{swaps}} + 3m) W_{\text{hard}}$.

**Correctness:** By Lemmas 3 and 4, the maximum size of a claw-free induced subgraph of $G(H)$ equals $B_0 + \mathrm{OPT}(\mathcal{I}(H))$. Summing module upper bounds over all $N_{\text{swaps}}$ swap modules ($\le 94 W_{\text{hard}}$ each) and $m$ NAND modules ($\le 3 W_{\text{hard}}$ each), together with $\sum_b u_b x_b \le n < W_{\text{hard}}$:
- If an assignment $x \in \{0, 1\}^{\mathcal{B}}$ violates even one swap or NAND module, its 2-CSP score is at most $(M_{\text{hard}} - W_{\text{hard}}) + n = M_{\text{hard}} - 1 < M_{\text{hard}}$.
- If $x$ satisfies every swap and NAND module, then every $v \in V(H)$ propagates a single consistent bit $x_v \in \{0, 1\}$ to its final main bar, every edge $\{u, v\} \in E(H)$ satisfies $\neg(x_u = 1 \land x_v = 1)$ (so $I = \{v : x_v = 1\}$ is an independent set of $H$), and the 2-CSP score is $M_{\text{hard}} + |I|$.
- Conversely, every independent set $I$ of $H$ extends uniquely to an assignment satisfying every swap and NAND module with score $M_{\text{hard}} + |I|$.

Hence $\mathrm{OPT}(\mathcal{I}(H)) = M_{\text{hard}} + \alpha(H)$, so $G(H)$ admits a $K_{1, 3}$-transversal of size $\le \ell$ if and only if $\alpha(H) \ge K$.

**Polynomial size and running time:** We have $k = O(n)$, $N_{\text{swaps}} \le (n - 2)m = O(nm)$, $R_{\text{final}} = O(N_{\text{swaps}} + m + 1) = O(nm + 1)$, $|\mathcal{F}| = O(k R_{\text{final}}) = O(n^2 m + n)$, $|\mathcal{E}| = O(nm)$, and $W_{\text{gates}} = O(nm \cdot W_{\text{hard}}) = O(n^2 m)$. Consequently $W_{\text{lock}}, W_{\text{seg}}, W_{\text{forced}} = O(n^2 m + n)$, and the total unweighted vertex count of $G(H)$ is
$$N_{\text{tot}} = O\big((n^2 m + n) \cdot (n^2 m + n)\big) = O(n^4 m^2 + n^2) = O(n^8)$$
(and $O(n^6)$ when reducing from `INDEPENDENT SET` on cubic graphs, where $m = \frac{3}{2} n$). Construction of the distinct-endpoint interval model takes polynomial time in $n$. $\blacksquare$

---

## 6. Mechanical Verification Receipt

Command executed:
```bash
.venv/bin/python -B -W error -u targets/groshaus-dmtcs533-restricted-transversals/verify.py
```
Exit code: **`0`**. Raw stdout:
```text
CHECK_1_AST_ZERO_FLOAT_AND_ZERO_DIV_PASS
CHECK_2_LEMMA1_PASS: k4R4_16_states_2pt_certs + blocking_claws + k3R5_wire_breaks
CHECK_3_LEMMA2_PASS: verified=512 gate checks (2pt certs + Claim 2B explicit claws)
CHECK_4_LEMMA3_PASS: K4_XOR_16 + xor_03_to_2_exact(26) + swap_03_exact(94)_and_compiled
CHECK_5_LEMMA4_PASS: twin_perturbation_exact(n=15, distinct_pts=30)
CHECK_6_END_TO_END_PASS: blind_RC2=[2K1(ivs=76,alpha=2,cuts=10), K2(ivs=271,alpha=1,cuts=84), P3(ivs=744,alpha=2,cuts=198), K3(ivs=4795,alpha=1,cuts=1391)] + larger=[C4(ivs=12092,alpha=2), K4-e(ivs=12511,alpha=2), K4(ivs=33394,alpha=1)]
ALL_GROSHAUS_DMTCS533_PROB7_CHECKS_PASSED
```
