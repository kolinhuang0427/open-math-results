# Blind Adversarial Audit — `jain-fsttcs2019.18-digraph-bandwidth`

**Verdict:** **`PASS`** *(zero blocking mathematical, logical, computational, citation, or hygiene defects; ready for independent Gate 3 novelty check)*

**Blindness receipt:** Strictly blind audit. Read only `TARGET.md`, `PROOF.md`, `verify.py`, and the published diamond-OA VoR PDF `LIPIcs.FSTTCS.2019.18` (all 15 pages, `18:1–18:15`). Nothing inside `notes/` was listed, opened, or read.

---

## 1. Executive Summary

The proof in `PROOF.md` completely and rigorously settles the fixed-$b$ Digraph Bandwidth open problem posed in Section 7 of Jain, Kanesh, Lochet, Saurabh, and Sharma (*FSTTCS 2019*, *LIPIcs* **150**, pp. 18:1–18:15, `doi:10.4230/LIPIcs.FSTTCS.2019.18`): for every fixed integer $b \ge 2$, `$b$-Digraph Bandwidth` is $\mathsf{NP}$-complete, even when restricted to **strongly connected oriented graphs**. Combined with linear-time DAG recognition ($b = 0$) and the $O(n^2)$ algorithm for $b = 1$ (noted in `LIPIcs.FSTTCS.2019.18`, §7, and independently verified), this establishes the complete fixed-$b$ $\mathsf{P}$ vs. $\mathsf{NP}$-complete dichotomy.

Every lemma, edge case ($m = 1$, minimal $B = 3$, $b = 2$ vs. $b \ge 3$, arbitrary wall cyclic shifts, zero digons/loops/parallel arcs, strong connectivity), size formula, and constructive witness in `PROOF.md` has been audited line by line and independently verified from scratch.

---

## 2. Primary-Source Fidelity (`LIPIcs.FSTTCS.2019.18`, VoR PDF Inspected)

Inspected all 15 pages of the published diamond-OA Schloss Dagstuhl VoR PDF (`lipics-vol150-fsttcs2019/LIPIcs.FSTTCS.2019.18/LIPIcs.FSTTCS.2019.18.pdf`, *LIPIcs* **150**, Article 18, pp. 18:1–18:15):
- **Metadata (`PROOF.md` L4, `TARGET.md` L3):** Authors, title, conference, volume `150`, article `18`, pages `18:1–18:15`, and DOI `10.4230/LIPIcs.FSTTCS.2019.18` all match the VoR PDF verbatim.
- **Definitions (`PROOF.md` L10–15 vs. VoR pp. 18:1–18:3, 18:6, 18:12):** Simple digraph $D = (V, E)$, bijection $\sigma : V(D) \to [n]$, forward arc $\sigma(u) < \sigma(v)$, digraph bandwidth $\max_{(u, v) \in E(D),\, \sigma(u) < \sigma(v)} (\sigma(v) - \sigma(u))$ (0 on DAGs), and $b$-ordering ($\sigma(v) - \sigma(u) \le b$ for every $(u, v) \in E(D)$) match the VoR verbatim. Oriented graphs (simple digraphs with no antiparallel arcs) are a strict subclass of general digraphs, strengthening the hardness result.
- **Verbatim §7 quote (`PROOF.md` L20, `TARGET.md` L17–19 vs. VoR p. 18:13):** Matches the VoR PDF word-for-word.
- **Scope disclosure (`PROOF.md` L22, `TARGET.md` L49):** Explicitly discloses that the separate $2^{O(n)}$ general-$b$ open question from §7 is **not** addressed here and remains open.
- **Corollary 2 ($b = 1$ polynomial-time claim, `PROOF.md` L29):** Accurately cites `LIPIcs.FSTTCS.2019.18`, §7; independently verified that $1$-Digraph Bandwidth is solvable in $O(n^2)$ time (every nontrivial SCC $C$ must occupy a contiguous block ordered along a Hamiltonian path with all other arcs backward, so guessing the unique starting vertex of out-degree $1$ in $D[C]$ deterministically forces the entire SCC ordering, and SCCs are placed in reverse topological order).

---

## 3. Line-by-Line Mathematical Audit of `PROOF.md`

- **Section 3 — Circulant Regular Tournament $T_{2b+1}$ & Lemma 1 (`L35–68`):** **PASS.**
  - For distinct $r, r' \in \{0, \dots, 2b\}$, exactly one of $(r' - r) \bmod (2b + 1)$ and $(r - r') \bmod (2b + 1)$ lies in $[b]$, confirming $T_{2b+1}$ is a $b$-regular strongly connected tournament.
  - Proof of Lemma 1 handles all $b \ge 1$ cleanly: WLOG $\sigma(w_0) = p$ is minimal via cyclic-shift automorphism; Step 1 pins $\sigma(A) = [p+1, p+b]$ via bijection $\pi$; Step 2 forces $\sigma(U) \ge p+b+1$; Step 3 notes $2 \le x + s \le 2b$ (no wrap-around) so $U_x = \{w_{b+1}, \dots, w_{b+x}\}$ injects into $[p+b+1, p+b+\pi(x)]$, forcing $x \le \pi(x)$ and hence $\pi = \mathrm{id}$ by summing over $x \in [b]$; Step 4 inductively pins $\sigma(w_{b+x}) = p + b + x$ from $U_x \setminus U_{x-1} = \{w_{b+x}\}$. Zero gaps, zero handwaving.
- **Section 4 — Reduction & Proposition 3 (`L72–141`):** **PASS.**
  - $\mathsf{NP}$ membership (`L75`) is immediate and exact.
  - 3-PARTITION strong $\mathsf{NP}$-completeness (Garey–Johnson 1975/1979 `[SP15]`, $m \ge 1$, $B \ge 1$, $B/4 < a_i < B/2$, $\sum a_i = mB$) with scaling by $3$ (`B' = 3B >= 3`, `a'_i = 3a_i >= 3`) guarantees $B' - 1 \ge 2$ interior spine vertices (no direct spine arc from $W_{j-1}$ to $W_j$, and distinct $s_{j,1}, s_{j,B'-1}$) and cycle lengths $L_i = (b-1)a'_i \ge 3$ for every $b \ge 2$ (preventing loops and 2-cycle digons even at the smallest possible 3-PARTITION instance $m = 1, B = 3, a = [1, 1, 1]$).
  - Checked all pairwise interactions among $W_0, \dots, W_m$, $S^{\mathrm{int}}_1, \dots, S^{\mathrm{int}}_m$, and $V(C_1), \dots, V(C_{3m})$: zero self-loops, zero parallel arcs, zero antiparallel pairs (specifically, $m \ge 1 \implies W_0 \cap W_m = \emptyset$, and omitting $(s_{j,1}, w_{j-1,2b})$ and $(w_{j,0}, s_{j,B'-1})$ removes the only two would-be digons).
  - Strong connectivity holds for all $m \ge 1$, and exact closed-form $|V(D_b)| = m(bB' + 2b) + 2b + 1$ and $|E(D_b)| = (2b+1)(m(3b+1)+b) + bmB' + 2m((2b+1)(bB'-1)-1) = O(mB)$ verified algebraically.
- **Section 5.1 — Completeness: Lemmas 2, 3, 4 (`L147–206`):** **PASS.**
  - **Lemma 2 (`L151–156`):** Disjoint contiguous wall blocks $[p_j, p_j+2b]$ cannot invert ($p_j + 2b < p_{j-1}$ produces a wall-lock arc of forward stretch $\ge 4b + 1 > b$). Exact.
  - **Lemma 3 (`L162–183`):** Omitting at most 1 vertex from $W_{j-1}$ leaves a vertex at position $\ge p_{j-1} + 2b - 1$, trapping $s_{j,t} > p_{j-1} + 2b$ (stretch $\ge 2b > b$ if left of $W_{j-1}$); symmetrically $s_{j,t} < p_j$. The telescoping bound $p_j - (p_{j-1} + 2b) \le \sigma(s_{j,B'}) - \sigma(s_{j,0}) \le bB'$ holds uniformly for **all** cyclic shifts of $W_{j-1}$ and $W_j$ (and non-canonical shifts strictly tighten $|I_j|$), yielding $|I_j| \le bB' - 1$ and at most $(b-1)B'$ non-$S^{\mathrm{int}}_j$ vertices in $I_j$. Exact.
  - **Lemma 4 (`L185–206`):** Item locks trap every $v \in V(C_i)$ in $\bigsqcup_{j=1}^m I_j$ (including $m = 1$, where the union of intermediate walls is empty). Strong connectivity of $C_i$ forces an arc crossing $W_{j_1}$ with stretch $\ge 2b + 2 > b$ if $V(C_i)$ spans two bins. Dividing by $b - 1 \ge 1$ and summing over $j \in [m]$ forces exact equality $\sum_{i \in S_j} a_i = B$. Exact.
- **Section 5.2 — Soundness: Lemma 5 & Proof of Theorem 1 (`L210–246`):** **PASS.**
  - All 6 arc classes verified: wall arcs $\le b$ (wrap-around arcs strictly backward since $s \le b < 2b+1$), wall locks backward, all $B'$ spine arcs have exact stretch $(b-1) + 1 = b$, bin locks backward, item cycle closing arcs backward and forward arcs have stretch $1$ (within $X_{j,t}$) or $2 \le b$ (across a single spine vertex $s_{j,t}$, valid since $b - 1 \ge 1$ ensures no empty sub-block), and item locks backward. Note also $\mathrm{dbw}(D_b) \ge \mathrm{dbw}(T_{2b+1}) = b$, so $\sigma$ achieves exact digraph bandwidth $b$ (both as ordering bandwidth and graph bandwidth).

---

## 4. Verifier Audit & Independent From-Scratch Verification

- **Execution of `verify.py`:**
  ```bash
  .venv/bin/python -B -W error -u targets/jain-fsttcs2019.18-digraph-bandwidth/verify.py
  ```
  **Exit code:** `0`. **Verbatim summary output:**
  ```text
  [PASS] 1. AST (zero floats, zero '/') and hygiene checks
  [PASS] 2. Lemma 1 exhaustive rigidity & zero-gap check (b = 1, 2, 3; up to 8! = 40,320 perms)
  [PASS] 3-4. Proposition 3 & Lemma 5 verified on 16 scaled 3-PARTITION instances (b = 2..5)
  [PASS] 5a. Exact solver audited against brute-force 6! on 75 (graph, b) pairs
  [PASS] 5b. Proof-agnostic exact solver verified all 10 YES/NO instances (b = 2, 3, 4)
  ALL CHECKS PASSED
  ```
- **Code audit of `verify.py`:** Pure integer arithmetic (`ast`, `itertools`, `pathlib`, `re`, `sys` only; zero floats, zero `/`, zero `//`, zero `eval`/`exec`). Audited every pruning condition in `solve_exact_b_ordering` (`L313–335`): the cumulative horizon bound `|forced_set| <= k` (and equality intersection `must_now`) and the out-degree bound `rem_out <= b` are all 100% sound necessary conditions (cannot cause false negatives).
- **Independent from-scratch audit probe** (written in scratch outside the repo):
  1. Independently verified Lemma 1 rigidity and zero-gap property for $b \in \{1, 2, 3, 4\}$, extending to $T_9$ ($9$ cyclic $4$-orderings) and $T_9 \sqcup \{x\}$ ($18$ orderings, $0$ internal gaps).
  2. Independently rebuilt $D_b$ verbatim from `PROOF.md` §4 and verified orientedness, strong connectivity, Proposition 3 $|V|, |E|$ formulas, and Lemma 5 exact stretch $b$ on boundary 3-PARTITION instances including the minimal possible instance $m = 1, B = 3, [1, 1, 1]$ (scaled to $B' = 9, [3, 3, 3]$, $n = 27, |E| = 231$ at $b = 2$) for all $b \in \{2, 3, 4, 5\}$.
  3. Exhaustively verified Lemma 3 bin capacity across all $(2b+1)^2$ cyclic shift pairs of $(W_0, W_1)$ for $b \in \{2, 3, 4\}$: the maximum $|I_1| = bB' - 1$ is uniquely attained at the canonical shift $(0, 0)$ and strictly smaller for all other shifts.
  4. Independently ran an exhaustive exact $b$-ordering enumerator on the $b = 2$ tight NO instance $m = 2, B' = 4, [3, 5]$ ($n = 29, |E| = 232 \implies 0$ valid $2$-orderings) and YES instance $m = 2, B' = 3, [3, 3]$ ($n = 25, |E| = 188 \implies$ exact $18 = 2 \cdot 3 \cdot 3$ valid $2$-orderings, confirming zero extraneous degrees of freedom).

---

## 5. Hygiene & Non-Blocking Editorial Note

- **Hygiene:** Zero `file://` URLs, zero swarm worker names, and zero `notes/` references in `PROOF.md` and `verify.py`. `TARGET.md` uses relative links only and has no stale pre-resolution triage text.
- **Minor non-blocking editorial nit:** In `PROOF.md` line 251 (Section 6 informal summary of `verify.py`), the parenthetical writes `where \sum L_i = m(b-1)B` rather than `m(b-1)B'` (Section 4–5 of the proof itself uses `B'` consistently everywhere). Not a mathematical defect and does not block `PASS`.
