# Blind Adversarial Mathematical Audit — `havet-nisse-dmtcs21-ear-decomp-dichotomy`

- **Target:** `targets/havet-nisse-dmtcs21-ear-decomp-dichotomy/` ([TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py))
- **Primary Source Audited:** Frédéric Havet and Nicolas Nisse, *"Constrained ear decompositions in graphs and digraphs"*, *Discrete Mathematics and Theoretical Computer Science*, Vol. 21:4, #3, pp. 1–19, 2019 (received 28 May 2018, revised 16 Feb. 2019, accepted 12 Jul. 2019, published `2019-09-02`; `doi:10.23638/DMTCS-21-4-3`; compiled published VoR PDF, 19 pp., SHA-256 `2776400aeb27c9ecdcbe01513535ffd916c4bd24a0120fd597a1f6a6957a7be6`, CC BY 4.0)
- **Audit Mode:** Strictly blind independent mathematical and computational audit (only target files and the compiled published *DMTCS* VoR PDF consulted)
- **Verdict:** **`PASS`** (zero mathematical blockers; two minor non-blocking expository/test-comment nits logged in Section 5)

---

## 1. Executive Summary

[PROOF.md](PROOF.md) gives a completely rigorous, self-contained **disproof under $\mathcal{P} \neq \mathcal{NP}$ of both Conjecture 17 and Conjecture 18** of Havet and Nisse (*DMTCS* **21:4**, #3, Section 6, PDF p. 18) via every fixed singleton $\mathcal{A} = \{k\}$ ($k \ge 2$, headlining $k \ge 3$, especially $\mathcal{A} = \{3\}$). Every definition, complexity bound, peeling invariant, soundness/completeness/confluence step, and edge case was checked from scratch against the compiled VoR PDF and independently tested across exhaustive small graph, multigraph, and digraph families.

- **Genuine Refutation of Both Conjectures:** Neither Conjecture 17 nor Conjecture 18 imposes $1 \in \mathcal{A}$ or $|\mathcal{A}| \ge 2$, and Lemma 15(ii) ($k\overline{\mathcal{F}} \subseteq \mathcal{A} \subseteq \overline{k\mathcal{F}}$) applies only to infinite $\mathcal{A}$ when $\mathcal{F}$ is finite. For every fixed $k \ge 3$ (notably $\mathcal{A} = \{3\}$), $\{k\}$-EAR-DECOMPOSITION and $\{k\}$-HANDLE-DECOMPOSITION are nontrivial on all four graph/digraph classes (simple graphs, loopless multigraphs, simple digraphs, loopless multidigraphs) yet decidable in polynomial time via confluent bare-path peeling ($O(n^k m (n + m))$ on simple graphs/digraphs; $O(m^k m (n + m))$ on loopless multigraphs/multidigraphs). For $k = 2$, the undirected problem is trivial on simple graphs (accepting singletons only) and nontrivial yet polynomial-time on loopless multigraphs, simple digraphs (where directed $2$-cycles are permitted handles, VoR p. 3), and loopless multidigraphs.
- **Honest Scope:** The open restricted variants ($1 \in \mathcal{A}$, $|\mathcal{A}| \ge 2$, and open-only ear decompositions) are explicitly left open and not claimed.
- **Mechanized Verification:** [verify.py](verify.py) (`ee2cb4ab...`, `9194` AST nodes) is pure-integer, stdlib-only (`ast`, `signal`), guarded by `signal.alarm(30)`, passes its self-AST audit, exits `0` with byte-identical stdout across `PYTHONHASHSEED=1, 2` (`564/564` exact agreements), and leaves no `__pycache__`.

---

## 2. Primary-Source Alignment (Compiled *DMTCS* VoR PDF)

All metadata, definitions, lemmas, and verbatim quotes were verified directly against the compiled 19-page published VoR PDF (`2776400aeb27c9ecdcbe01513535ffd916c4bd24a0120fd597a1f6a6957a7be6`):

- **Metadata (`PROOF.md` L3; `TARGET.md` L1–27):** Authors (`Frédéric Havet`, `Nicolas Nisse`), title (*"Constrained ear decompositions in graphs and digraphs"*), venue (`Discrete Mathematics and Theoretical Computer Science`, `DMTCS vol. 21:4, 2019, #3`, pp. 1–19), dates (`received 28th May 2018`, `revised 16th Feb. 2019`, `accepted 12th July 2019`, published `2019-09-02`), DOI (`10.23638/DMTCS-21-4-3`), license (`CC BY 4.0`, PDF p. 1), and location (`Section 6`, *To go further*, PDF p. 18, with $\mathcal{P} \neq \mathcal{NP}$ explicitly stated on p. 17) all match the VoR PDF.
- **Conjectures 17 and 18 (`PROOF.md` L21–23; `TARGET.md` L33 vs. VoR PDF p. 18):**
  - Conjecture 17: *"Let $\mathcal{A}$ be a finite set of positive integers. $\mathcal{A}$-EAR-DECOMPOSITION is $\mathcal{NP}$-complete unless there is a positive integer $h$ such that $\mathcal{A} = \{1, \dots, h\}$."* — exact word-for-word and symbol-for-symbol match with PDF p. 18.
  - Conjecture 18: *"Let $\mathcal{A}$ be a set of positive integers. $\mathcal{A}$-HANDLE-DECOMPOSITION is $\mathcal{NP}$-complete unless there is a positive integer $h$ such that $\mathcal{A} = \{1, \dots, h\}$."* — exact word-for-word and symbol-for-symbol match with PDF p. 18.
- **Definitions and Lemma 15(ii) (`PROOF.md` L14–17 vs. VoR PDF pp. 2–3, 17):**
  - Undirected $F$-ear (open or closed), $v$-ear-decomposition, ear decomposition, ear length, and singleton $p^* = 0$ convention match Section 1.1 (p. 2) and p. 3 ($h = 1$ remark confirming $|E(H_1)| \in \mathcal{A}$ when $p^* \ge 1$).
  - Directed $F$-handle (open directed path or closed directed cycle, explicitly allowing directed $2$-cycles on p. 3), $v$-handle-decomposition, handle decomposition, handle length, and singleton $p^*(D) = 0$ match Section 1.2 (pp. 2–3).
  - Complement notation $\overline{\mathcal{A}} = \mathbb{N} \setminus \mathcal{A}$, scaling $k\mathcal{A} = \{k \times a \mid a \in \mathcal{A}\}$, and Lemma 15(ii) overlines ($k\overline{\mathcal{F}} \subseteq \mathcal{A} \subseteq \overline{k\mathcal{F}}$) match PDF p. 17 exactly.
  - Background references cited at `PROOF.md` L108 (Lovász 1972, Frank 1993, Sebő–Vygen 2014) match PDF p. 18.

---

## 3. Mathematical Audit of Theorems A and B

### 3.1 Theorem A: Undirected $\{k\}$-EAR-DECOMPOSITION $\in \mathcal{P}$ ($k \ge 2$, `PROOF.md` L27–66)
- **Step 1 & Step 2 Filters (`PROOF.md` L35–36):** Singletons ($n = 1, m = 0$) accept via the empty decomposition ($p^* = 0$); $n = 0$ rejects; any $m > 0$ with $m \bmod k \neq 0$, $n < k$, $(n - k) \bmod (k - 1) \neq 0$, or a self-loop is impossible in a $\{k\}$-ear-decomposition for $k \ge 2$ and is correctly rejected.
- **Maximal Degree-$2$ Walk & Condition (ii) (`PROOF.md` L37–47):**
  - Starting at an unvisited $v \in V(G') \setminus V(H_1)$ with $\deg_{G'}(v) = 2$, if the forward walk hits a stopping vertex ($u_R \in V(H_1)$ or $\deg_{G'}(u_R) \neq 2$), the backward walk cannot revisit $v$ or any forward internal vertex (every internal vertex already has both incident edges used on the forward walk), so the maximal trail $P = (u_0, e_1, u_1, \dots, e_{k'}, u_{k'})$ has pairwise distinct internal vertices $u_1, \dots, u_{k'-1} \notin V(H_1) \cup \{u_0, u_{k'}\}$ and pairwise distinct edges $e_1, \dots, e_{k'} \notin E(H_1)$ (including $k = 2$ closed parallel ears on loopless multigraphs).
  - Deleting $\{u_1, \dots, u_{k-1}\}$ deletes precisely $\{e_1, \dots, e_k\}$, reducing $\deg(u_0)$ by $1$ (if $u_0 \neq u_k$) or $2$ (if $u_0 = u_k$), so condition (ii) is exactly equivalent to $\deg_{G'}(u_0), \deg_{G'}(u_k) \ge 2$ ($u_0 \neq u_k$) and $\deg_{G'}(u_0) \ge 3$ ($u_0 = u_k$).
- **Soundness (`PROOF.md` L52):** Because $H_1$ is never modified, termination with $|E(G')| = |V(G')| = k$ forces $G' = H_1$ (eliminating both leftover edges in other components and isolated vertices). Reversing the peel steps builds $(H_1, P_r, \dots, P_1)$ where each $P_j$ has distinct internal vertices outside $V(F_j)$, distinct edges absent from $E(F_j)$ (since $k \ge 2$ implies every edge of $P_j$ hits an internal vertex), and endvertices $u_0, u_k \in V(F_j)$ guaranteed by condition (ii). Thus every $P_j$ is a valid open or closed $F_j$-ear of length $k$, and $\bigcup H_i = G$. Airtight.
- **Completeness & Confluence (`PROOF.md` L54–61):**
  - *Existence:* For $q \ge 2$, every vertex of $F = H_1 \cup \dots \cup H_{q-1}$ has $\deg_F \ge 2$ (by induction from $k$-cycle $H_1$), so the final ear $H_q$ has $k - 1 \ge 1$ degree-$2$ internal vertices outside $V(H_1)$ and stopping endvertices of degree $\ge 2$ in $G' - \{v_1, \dots, v_{k-1}\}$; thus `Peel` finds $H_q$ if no other valid peel step is taken first.
  - *Confluence:* For any valid peel step $P = (u_0, e_1, u_1, \dots, e_k, u_k)$, the unique ear $H_j$ ($j \ge 2$) including $u_1$ contains both $e_1, e_2$ (as $\deg_{G'}(u_1) = 2$). For $k = 2$, this immediately gives $E(H_j) = \{e_1, e_2\} = E(P)$. For $k \ge 3$, induction for $i = 2, \dots, k - 1$ shows $u_i$ cannot be an endvertex of $H_j$ (else $\deg_{G'}(u_i) \ge \deg_{H_1 \cup \dots \cup H_{j-1}}(u_i) + 1 \ge 3$), so $u_i$ is internal to $H_j$ and $e_{i+1} \in E(H_j)$. Since $|E(H_j)| = k$, $H_j = P$, no other ear touches $\{u_1, \dots, u_{k-1}\}$, and removing $H_j$ preserves a valid $\{k\}$-ear-decomposition of $G''$ starting at $H_1$. Airtight.
- **Running Time (`PROOF.md` L64):** At most $n^k$ seed $k$-cycles on simple graphs and $m^k$ on loopless multigraphs ($\binom{m}{2} \le m^2$ for $k = 2$); at most $(m - k)/k \le m$ peel iterations per seed, each $O(n + m)$ by visiting each degree-$2$ vertex outside $V(H_1)$ at most once. Total $O(n^k m (n + m))$ (simple) and $O(m^k m (n + m))$ (multigraph), strictly polynomial for fixed $k \ge 2$.

### 3.2 Theorem B: Directed $\{k\}$-HANDLE-DECOMPOSITION $\in \mathcal{P}$ ($k \ge 2$, `PROOF.md` L68–94)
- **Directed Maximal Walks & Condition (ii) (`PROOF.md` L75–82):** Forward walks through $(d^+, d^-) = (1, 1)$ vertices outside $V(H_1)$ cannot self-intersect except by closing into a pure $(1, 1)$-cycle returning to `start` (skipped), and backward walks cannot re-enter the forward path. All internal vertices and all $k$ arcs are distinct (including opposite arcs $(u_0, u_1), (u_1, u_0)$ for directed $2$-cycles in simple digraphs and parallel arcs in loopless multidigraphs).
- **Soundness (`PROOF.md` L86):** Reversing successful peel steps yields $(H_1, P_r, \dots, P_1)$ with $F_r = H_1$; condition (ii) ($d^+_{D''}(u) + d^-_{D''}(u) \ge 1$) ensures $u_0, u_k \in V(F_j)$, and $k \ge 2$ guarantees all $k$ arcs touch deleted internal vertices and are disjoint from $A(F_j)$. (In particular, any non-strongly-connected intermediate $D''$ cannot peel down to $H_1$.) Airtight.
- **Completeness & Confluence (`PROOF.md` L87–91):** Any $F = H_1 \cup \dots \cup H_{j-1}$ built from a directed $k$-cycle ($k \ge 2$) is strongly connected on $\ge 2$ vertices, so every $w \in V(F)$ has $d^+_F(w) \ge 1$ and $d^-_F(w) \ge 1$, giving $d^+_F(w) + d^-_F(w) \ge 2$. Any incident arc of a later handle forces $d^+_{D'}(w) + d^-_{D'}(w) \ge 3$, ruling out $(1, 1)$. Thus both existence of $H_q$ and confluence ($H_j = P$ and valid deletion of $H_j$) hold verbatim for all $k \ge 2$ on simple digraphs and loopless multidigraphs.
- **Running Time (`PROOF.md` L92):** $O(n^k m (n + m))$ on simple digraphs and $O(m^k m (n + m))$ on loopless multidigraphs, polynomial for fixed $k \ge 2$.

---

## 4. Mechanized Verification & Hygiene Receipts

1. **Deterministic Execution of [verify.py](verify.py):**
   - Command: `.venv/bin/python -u -B -W error targets/havet-nisse-dmtcs21-ear-decomp-dichotomy/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`.
   - Result: `RC=0` on both runs; byte-identical stdout (`SUITE1_ADV=PASS cases=44`, `SUITE2_UNDIR_K34=PASS yes=122 no=98 confluence=OK`, `SUITE3_MULTI_K2=PASS yes=82 no=38 confluence=OK`, `SUITE4_DIR_K23=PASS yes=91 no=89 confluence=OK`, `ALL_CHECKS_PASSED`; `564/564` total exact agreements matching [TARGET.md](TARGET.md) L49).
2. **AST, Purity, and Metadata Audit of [verify.py](verify.py):**
   - SHA-256 `ee2cb4ab064c3bd09105e740a8f4682900b44b0c692ee9f6245d8d3a7ce68c3a` and `9194` AST nodes match [TARGET.md](TARGET.md) L49 and [PROOF.md](PROOF.md) L108.
   - Imports: `['ast', 'signal']` only; zero `ImportFrom`, `Div`, `Pow`, `float`, `complex`, `pow`, or CLI flags; `signal.alarm(30)` active (L1034); self-AST audit runs in `main()` (L1035); zero `__pycache__` in target directory (`NO_PYCACHE=OK`).
3. **Independent Exhaustive Cross-Checks:**
   - Verified `peel_fwd == peel_rev == bruteforce` across **1,164 exhaustive instances**: all `210` simple graphs on $n = 5, m = 6$ ($k = 3$: `75` YES / `135` NO), all `15` loopless multigraphs on $n = 3, m = 4$ ($k = 2$: `6` YES / `9` NO), all `15` simple digraphs on $n = 3, m = 4$ ($k = 2$: `9` YES / `6` NO), and all `924` simple digraphs on $n = 4, m = 6$ ($k = 2$: `232` YES / `692` NO), plus additional disconnected Step-2-passing ($C_3 \sqcup (K_4 + \text{3-ear})$) and bridge Step-2-passing ($C_3$–bridge–diamond) traps. Zero discrepancies.
4. **Leak & Formatting Audit of [PROOF.md](PROOF.md):**
   - Zero internal pipeline/workspace leaks (`PROOF_LEAK_SCAN: {}`).
   - Balanced math delimiters (`0` display `$$`, `1038` inline `$`, 108 lines).

---

## 5. Non-Blocking Minor Editorial / Test-Comment Nits

Neither of the following two items affects mathematical validity or verification soundness:

1. **Test-case comment mismatch (`verify.py` L770):** Inside Suite 1's `# Undirected k = 3 simple` table, entry 9 (`# C_3-bridge-C_3`) is `(6, ((0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 5), (5, 3), (3, 0), (0, 4)), False)`, which contains parallel edges `(0, 3)` and `(3, 0)` rather than a simple bridge graph. The assertion `expected=False` is still valid and verified identically by both peeling and brute force.
2. **Expository edge-case summary (`PROOF.md` L66):** The parenthetical note on disconnected graphs illustrates rejection using a disjoint $C_k$ (whose vertices all have degree $2$), without explicitly mentioning disconnected components containing vertices of degree $\ge 3$; such graphs are nonetheless rigorously rejected because condition (ii) preserves at least one edge in every edge-bearing component and Soundness (`PROOF.md` L52) guarantees every accepted graph is connected to $H_1$.
