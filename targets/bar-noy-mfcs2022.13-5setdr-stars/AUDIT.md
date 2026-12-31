# Blind Adversarial Audit: `bar-noy-mfcs2022.13-5setdr-stars`

**Auditor:** `neon-audit-2` (strictly blind Pro-tier spillover audit)
**Date (UTC):** 2026-12-30
**Reviewed artifacts only:** Primary VoR PDF `LIPIcs.MFCS.2022.13` (Bar-Noy, Peleg, Perry, Rawitz, *Graph Realization of Distance Sets*, vol. 241, pp. 13:1–13:14, downloaded from `drops.dagstuhl.de`), `TARGET.md`, `PROOF.md`, and `verify.py`. **Nothing inside `notes/` was listed, opened, or read.**
**Verdict:** **`PASS`** (0 blocking defects; 2 minor non-blocking editorial/comment notes below)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim open problem (`TARGET.md` L18–L19):** Matches `LIPIcs.MFCS.2022.13` §6 (*Summary and Open Problems*, p. 13:13) verbatim:
  > *"For stars, the hardness of the $k$-Set-DR problem is unsettled for $k = 3, 4, 5$."*
- **Definitions (`TARGET.md` L21–L24):** Match §1 (pp. 13:2–13:3) verbatim:
  - p. 13:2: *"In weighted Distance Realization the edges of the realizing graph may have any positive integral lengths."*
  - p. 13:3: $D$ is an $n \times n$ matrix with non-empty entries $D_{i,j} \subseteq \mathbb{N} \cup \{\infty\}$ for $1 \le i < j \le n$ and $D_{i,i} = \{0\}$; *"A graph $G = (V, E)$ is a realization of the $D$ if $\mathrm{dist}_G(i, j) \in D_{i,j}$, for every $1 \le i < j \le n$."* Realizing graphs have exactly $n$ vertices (no auxiliary/Steiner vertices, p. 13:1).
  - p. 13:3: *"Given an integer $k$, we say that the matrix $D$ is a $k$-set distance matrix if $|D_{i,j}| \le k$ for every $1 \le i < j \le n$."*
  - The center of the star is not fixed in the input (§3.1 Theorem 3, p. 13:7; §3.2 Theorem 5, p. 13:7). (Even if it were, the reduction forces the unique center $r$.)
- **VoR §3 intro typo (`TARGET.md` L26):** Confirmed directly against the VoR PDF. Page 13:6 line 3 writes *"we show that 5-Set-DR on weighted stars is NP-hard"*, which is clearly a typo: the Abstract (p. 13:1), §1 (p. 13:3), Table 2 (p. 13:4), §3.2 Theorem 5 (p. 13:7, whose non-edge entry is `{2, 3, 4, 5, 6, 8}` of cardinality 6), and §6 (p. 13:13) all consistently state `6-Set-DR` is proved NP-hard and `k = 3, 4, 5` remain unsettled.
- **Exact scope (`TARGET.md` L30–L32, `PROOF.md` L3, L7):** Settles the $k = 5$ case (NP-completeness of `5-Set-DR` on weighted stars, with constant entry bound $6$). Explicitly leaves $k = 3, 4$ for weighted stars and $k = 3, 4$ for paths/cycles open.

---

## 2. Line-by-Line Verification of `PROOF.md`

- **Theorem statement (`PROOF.md` L5–L7): SOUND.** Claims strong NP-completeness with $D_{a,b} \subseteq \{1, 2, 3, 4, 5, 6\}$, $1 \le |D_{a,b}| \le 5$, $D_{a,a} = \{0\}$, across positive integral, non-negative integral, positive rational, and positive real edge weights. Since every distance value is bounded by the constant $6$ (even in unary encoding the instance size is $O(N^2)$), NP-hardness directly gives strong NP-hardness.
- **Membership in NP (`PROOF.md` L11–L13): SOUND.** A witness $(c, (w_u)_{u \ne c})$ must satisfy $w_u = \mathrm{dist}_S(c, u) \in D_{c,u}$, bounding every $w_u$'s bit-length by the input encoding length (and ruling out $\infty$ / non-positive / non-integral values since $D_{c,u}$ is given in the input; for $N = 1$ the singleton star is trivially valid). Checking $w_u > 0$ (or $w_u \ge 0$), $w_u \in D_{c,u}$, and $w_u + w_v \in D_{u,v}$ for all distinct $u, v \ne c$ runs in $O(N^2)$ arithmetic/membership operations, polynomial in the input size.
- **3-SAT preprocessing (`PROOF.md` L15–L17): SOUND.**
  - Dropping tautological clauses containing both $x$ and $\neg x$ preserves satisfiability; if $m = 0$ remains, a trivial YES profile is returned (indeed the construction itself at $m = 0$ with $N = 3 + 2n$ is realizable).
  - After removing tautologies, any 3-clause with fewer than 3 distinct variables has either 2 distinct variables (one repeated with the same polarity, e.g. $a \lor a \lor b$) or 1 distinct variable ($a \lor a \lor a$). Replacing duplicate occurrences with fresh variables $z_1$ (and $z_2$, respectively) yields 3 distinct variables per clause.
  - Each $z_t$ is forced false by four 3-clauses over the three distinct variables $\{z_t, p_t, q_t\}$: $(\neg z_t \lor p_t \lor q_t) \land (\neg z_t \lor p_t \lor \neg q_t) \land (\neg z_t \lor \neg p_t \lor q_t) \land (\neg z_t \lor \neg p_t \lor \neg q_t)$. For $z_t = \mathrm{True}$ all four assignments to $(p_t, q_t)$ falsify one clause; for $z_t = \mathrm{False}$ all four clauses are satisfied by any $(p_t, q_t)$. Independently verified by truth table; adds polynomially many variables and clauses (even if $n < 3$ originally).
  - The parenthetical alternative ($D(r, f_t) = \{1\}, D(r, \bar{f}_t) = \{2\}$) is also valid (with $D(d_b, f_t)=\{2\}, D(d_b, \bar{f}_t)=\{3\}$).
- **Construction (`PROOF.md` L19–L54): SOUND.**
  - Vertex set $V$ has $N = 3 + 2n + 2m$ pairwise distinct vertices: $\{r, d_1, d_2\}$, $L = \{x_i, \bar{x}_i\}$, and $\{v_j, y_j\}$.
  - **Partition of unordered pairs:**
    - Within $\{r, d_1, d_2\}$: 3 pairs (L31).
    - $\{r\} \times (V \setminus \{r, d_1, d_2\})$: $2n + 2m$ pairs (L32–L33).
    - $\{d_1, d_2\} \times (V \setminus \{r, d_1, d_2\})$: $2(2n + 2m)$ pairs (L34).
    - Within $L$: $n$ complementary pairs (L37) + $4\binom{n}{2}$ distinct-variable pairs (L38).
    - $L \times \{v_j, y_j\}$: because $\ell_{j,1}, \ell_{j,2}, \ell_{j,3}$ lie on three distinct variables, $u_{\ell_{j,1}} \ne \bar{u}_{\ell_{j,2}}$, so the three gadget pairs $(u_{\ell_{j,1}}, v_j), (\bar{u}_{\ell_{j,2}}, v_j), (u_{\ell_{j,3}}, y_j)$ are pairwise distinct for each $j$ and disjoint across distinct $j$ (L42–L45); all remaining pairs in $L \times \{v_j, y_j\}$ are assigned in L48–L49.
    - Within $\{v_j, y_j\}$: $m$ pairs $(v_j, y_j)$ (L44) + $4\binom{m}{2}$ cross-clause pairs (L50–L52).
    - Total count equals $\binom{3 + 2n + 2m}{2}$; every unordered pair is assigned exactly once, symmetrically, with $D(a,a)=\{0\}$.
  - **Size & value bounds:** Every entry is drawn from $\{\{1\}, \{2\}, \{3\}, \{1,2\}, \{1,3\}, \{2,3\}, \{2,4\}, \{1,2,3\}, \{2,3,4\}, \{3,4,5\}, \{2,3,5\}, \{2,4,6\}, \{2,3,4,5\}, \{2,4,5,6\}, \{2,3,4,5,6\}\}$, all non-empty subsets of $\{1, 2, 3, 4, 5, 6\}$ with cardinality in $[1, 5]$. Constructed in $O((n+m)^2)$ deterministic time.
- **Completeness (`PROOF.md` L56–L80): SOUND.**
  - All edge weights $w(a)$ lie in $\{1, 2, 3\} \subset \mathbb{Z}_{>0}$, satisfying $w(a) \in D(r, a)$, $w(d_1)+w(d_2)=2$, $1+w(a) \in D(d_b, a)$, $w(x_i)+w(\bar{x}_i)=3$, and $w(a)+w(b) \in \{2,3,4\}$ for distinct-variable literals.
  - Polarity check: $w(u_\ell) = 2 \iff \alpha(\ell) = \mathrm{True}$ and $w(\bar{u}_\ell) = 1 \iff \alpha(\ell) = \mathrm{True}$ hold for both positive ($\ell = x_i$) and negative ($\ell = \neg x_i$) literals.
  - Clause-gadget check across all 3 branches:
    1. $\alpha(\ell_{j,1}) = \mathrm{True}$, $(w(v_j), w(y_j)) = (1, 1)$: $w(u_{\ell_{j,1}})+1 = 3 \in \{3,4,5\}$; $w(\bar{u}_{\ell_{j,2}})+1 \in \{2,3\} \subseteq \{2,3,4\}$; $1+1=2 \in \{2,4,5,6\}$; $w(u_{\ell_{j,3}})+1 \in \{2,3\} \subseteq \{2,3,5\}$.
    2. $\alpha(\ell_{j,1}) = \mathrm{False}, \alpha(\ell_{j,2}) = \mathrm{True}$, $(3, 1)$: $1+3=4 \in \{3,4,5\}$; $1+3=4 \in \{2,3,4\}$; $3+1=4 \in \{2,4,5,6\}$; $w(u_{\ell_{j,3}})+1 \in \{2,3\} \subseteq \{2,3,5\}$.
    3. $\alpha(\ell_{j,1}) = \alpha(\ell_{j,2}) = \mathrm{False}, \alpha(\ell_{j,3}) = \mathrm{True}$, $(2, 3)$: $1+2=3 \in \{3,4,5\}$; $2+2=4 \in \{2,3,4\}$; $2+3=5 \in \{2,4,5,6\}$; $2+3=5 \in \{2,3,5\}$.
  - Remaining literal–clause and inter-clause pairs match the exact sumsets $\{1,2\}+\{1,2,3\} = \{1,2\}+\{1,3\} = \{2,3,4,5\}$, $\{1,2,3\}+\{1,2,3\} = \{1,2,3\}+\{1,3\} = \{2,3,4,5,6\}$, and $\{1,3\}+\{1,3\} = \{2,4,6\}$.
- **Soundness (`PROOF.md` L82–L100): SOUND.**
  - **Unique center $r$ (L86–L91):** Because $\mathrm{dist}_S(c, u) = w_S(c, u) \in D(c, u) \subseteq \{1,\dots,6\}$, every edge weight is automatically forced to be a positive integer even if arbitrary real or non-negative real weights are permitted. If $c \notin \{r, d_1, d_2\}$, $\mathrm{dist}_S(d_1, d_2) \ge 2 + 2 = 4 \notin \{2\}$. If $c = d_1$, $\mathrm{dist}_S(r, d_2) = 1 + 2 = 3 \notin \{1\}$. Symmetrically for $c = d_2$. Thus $c = r$ and $w(a) \in D(r, a) \subseteq \{1, 2, 3\}$.
  - **Consistency (L93):** $w(x_i), w(\bar{x}_i) \in \{1, 2\}$ with sum $3$ forces $w(\bar{x}_i) = 3 - w(x_i)$, giving a well-defined $\alpha$.
  - **Clause satisfaction (L95–L98):** $w(v_j)=1 \implies w(u_{\ell_{j,1}})=2$ (since $1+1=2 \notin \{3,4,5\}$); $w(v_j)=3 \implies w(\bar{u}_{\ell_{j,2}})=1$ (since $2+3=5 \notin \{2,3,4\}$); $w(v_j)=2 \implies w(y_j)=3$ (since $2+1=3 \notin \{2,4,5,6\}$) $\implies w(u_{\ell_{j,3}})=2$ (since $1+3=4 \notin \{2,3,5\}$). Thus $C_j$ is satisfied in all cases.
- **Remarks (`PROOF.md` L102–L105): SOUND.** Sumset lower bound $|S_j + S_{j'}| \ge 3 + 3 - 1 = 5$ is valid in $\mathbb{Z}$.

---

## 3. Verification Script & Independent Checks: **PASS**

- **AST zero-float check:** `verify.py` has `0` float literals and `0` `float()` calls.
- **Exact execution:** `.venv/bin/python -B -W error -u targets/bar-noy-mfcs2022.13-5setdr-stars/verify.py` exited with code `0` and printed `ALL_CHECKS_PASSED` (passing `m=0` edge cases for `n=0, 2`, all 8 single-clause polarities exhaustively over all centers, 2 multi-clause SAT formulas exhaustively over all centers, the 3-var 8-clause UNSAT formula, and 50 random 3-SAT formulas).
- **Independent checks run by auditor:** Verified the 4-clause padding truth table over all $(z, p, q) \in \{F, T\}^3$ and ran an additional 4-variable, 9-clause UNSAT 3-SAT instance (unique center $r$, zero valid realizations).

---

## 4. Minor Non-Blocking Observations

1. `verify.py` L281 comments `# 4. 50 random 3-SAT formulas (n=3..5, m=1..10), incl. SAT and UNSAT`, whereas at those parameters the sampled output on L305 is `(50 SAT, 0 UNSAT)`. (Non-blocking: PASS 3 at L279 already tests the 3-var 8-clause UNSAT formula, matching `PROOF.md` L105, and the proof itself is purely analytical.)
2. `PROOF.md` L84 writes `d_S(c, d_b)` once instead of `\mathrm{dist}_S(c, d_b)` (and for completeness, $c \in \{d_1, d_2\}$ also fails under non-negative real weights because $w_S(c, r), w_S(c, d_{3-b})$ are forced into $\{1\}, \{2\}$).
