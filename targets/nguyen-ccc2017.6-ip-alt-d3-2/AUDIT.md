# Independent Blind Pro Audit — `nguyen-ccc2017.6-ip-alt-d3-2`

- **Auditor:** `audit-1` (blind Pro audit; `notes/` and prior author posts unread)
- **Date (UTC):** 2026-12-29
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/nguyen-ccc2017.6-ip-alt-d3-2/verify.py`

## Audited Artifacts & Verified SHA-256 Digests

| Artifact | SHA-256 (full) | Short |
|---|---|---|
| [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/nguyen-ccc2017.6-ip-alt-d3-2/TARGET.md) | `f5d06770c33c55fc2da03c00047189e311bd4d5b5f4b3fd4b15f80714d07155a` | `f5d06770` |
| [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/nguyen-ccc2017.6-ip-alt-d3-2/PROOF.md) | `ff694d47b8dab054f80f058153c9ad3b1347dc5aa73b2b36684d61e0daf3bb1c` | `ff694d47` |
| [`verify.py`](file:///Users/kolin/Documents/open-math/targets/nguyen-ccc2017.6-ip-alt-d3-2/verify.py) | `e6d12a5db67c4745e9b4d1d6938f620af76b9a8bc55ccb748f0de0b3c7412cf6` | `e6d12a5d` |
| `LIPIcs.CCC.2017.6.pdf` (CC-BY VoR fetched from DROPS) | `98789514271dd3a61ec0d48f7e0e1a81578552bfabdd213daa48cb3d76044e3a` | `98789514` |

## 1. Primary-Source Fidelity Check

Fetched and visually + textually inspected the open-access CC-BY VoR `LIPIcs.CCC.2017.6.pdf` (D. Nguyen and I. Pak, *The Computational Complexity of Integer Programming with Alternations*, *CCC 2017*, LIPIcs **79**:6:1–6:18), pages 1–8 and 15–18.

- **Verbatim open problem match (VoR §7.8, p. 6:16):**
  > *"Note that Theorem 9 was proved for dimensions $d_1 = 1, d_2 = 2$ and $d_3 = 3$. One can ask if the problem still remains NP-complete when some of these dimensions are lowered. In particular, it would be interesting to see if the following problem is still NP-complete:*
  > $$\exists x \in P \cap \mathbb{Z} \quad \forall y \in Q \cap \mathbb{Z}^2 \quad \exists z \in \mathbb{Z}^2 : (x, y, z) \in U,$$
  > *where $P \subset \mathbb{R}$, $Q \subset \mathbb{R}^2$ and $U \subset \mathbb{R}^5$ are convex polytopes."*
  Matches `TARGET.md` and `PROOF.md` verbatim.
- **Exact definition & scope fidelity:** Polyhedra/polytopes (bounded intersections of finitely many closed half-spaces, p. 6:4 §2), Kannan's polynomial-time $\forall\exists$ algorithm for fixed $(d_2, d_3)$ (Theorem 1, p. 6:1), and Lagarias's `NP`-complete `GSA` problem (Theorem 10, p. 6:7) match the VoR exactly. `PROOF.md` constructs full-dimensional, bounded convex polytopes $P \subset \mathbb{R}$, $Q \subset \mathbb{R}^2$, and $U \subset \mathbb{R}^5$ with explicit polynomial-size integer H-representations (and automatic bounding of $z \in [0, N] \times [0, 1]$), completely settling the displayed §7.8 open problem (`CHARTER.md` L15 full scope).

## 2. Independent Line-by-Line Mathematical Audit of `PROOF.md`

- **Part 1 — Membership in `NP` (`PROOF.md:18–26`):**
  - For bounded $P \subset \mathbb{R}$ given by a rational/integer H-representation, endpoints $p_{\min} \le p_{\max}$ (or $P = \emptyset$) are computable in polynomial time with polynomial bit-size. Any witness $x \in P \cap \mathbb{Z}$ has polynomial bit-length, substituting $x$ into $U$ and clearing each row's $\le 6$ denominators preserves polynomial bit-size, and Kannan's Theorem 1 decides $\forall y \in Q \cap \mathbb{Z}^2 \;\exists z \in \mathbb{Z}^2 : (y, z) \in U_x$ in deterministic polynomial time. Sound.
- **Part 2 — Degenerate cases & preprocessing (`PROOF.md:30–50`):**
  - $\varepsilon < 0$ or $N < 1$ (`NO`), $\varepsilon \ge 1/2$ (`YES`), and $N = 1$ (direct check) are resolved in polynomial time and mapped to explicit constant-size full-dimensional `YES`/`NO` instances ($P=[0,1], Q=[0,1]^2$, $U=[0,1]^5$ vs. $[2,3]\times[0,1]^4$).
  - For $N \ge 2$ and $0 \le \varepsilon < 1/2$: replacing $\alpha_k$ by $\alpha_k' = \alpha_k - \lfloor \alpha_k \rfloor = a_k / q_k \in [0, 1)$ preserves $\{\!\{x \alpha_k\}\!\}$ for all $x \in \mathbb{Z}$, and padding to $d \ge 4$ with zeros preserves truth identically (including $d = 0$). Sound.
- **Polytopes $P, Q, U$, polynomial size, boundedness, and full-dimensionality (`PROOF.md:52–92`):**
  - Checked every inequality count ($|P| = 2$, $|Q| = d + 2$, $|U| = 4d + 8$) and every algebraic equivalence: (U5) $\iff L_k(y_1, y_2) \ge 1 - z'$, and (U6$^+$)$\land$(U6$^-$) $\iff |\alpha_k' x - w| \le \varepsilon + M(1 - z') + M L_k(y_1, y_2)$ ($\star_k$), with all integer coefficients/RHS bounded by $O(d^2 q_{\max} s N)$ (bit-length polynomial in the input).
  - Boundedness: $Q \subseteq [1, d] \times [1, d^2]$ (from $1 \le y_1 \le d$, $y_2 \le (d+1)y_1 - d \le d^2$, and $k=1$ lower chord $y_2 \ge 3y_1 - 2 \ge 1$); hence $U \subseteq [1, N] \times [1, d] \times [1, d^2] \times [0, N] \times [0, 1]$.
  - Full-dimensionality: verified all $4d + 8$ inequalities hold **strictly** at $p_0 = (\frac{3}{2}, 2, \frac{51}{10}, \frac{1}{2}, \frac{1}{20})$ for all $N \ge 2, d \ge 4, 0 \le \alpha_k' < 1, \varepsilon \ge 0$ (specifically $y_2 - (2k+1)y_1 + k(k+1) = (k-1)(k-2) + \frac{11}{10} \ge \frac{11}{10} > 0$, $L_k(2, \frac{51}{10}) = (k-2)^2 + \frac{11}{10} \ge \frac{11}{10} > \frac{19}{20} = 1 - z'$, and RHS of ($\star_k$) $\ge \frac{41}{20}M > N > |\alpha_k'\cdot\frac{3}{2} - \frac{1}{2}|$). Sound.
- **Key Lattice-Point Lemma (`PROOF.md:94–113`):**
  - For $j \in \{1, \dots, d\}$: $(d+1)j - d - j^2 = (j-1)(d-j) \ge 0$ and $j^2 - (2k+1)j + k(k+1) = (j-k)(j-k-1) \ge 0$ for all $k \in \{1, \dots, d-1\}$, so $S = \{(j, j^2)\} \subseteq Q \cap \mathbb{Z}^2$.
  - For any $y = (y_1, y_2) \in Q \cap \mathbb{Z}^2$: $y_1 \in \{1, \dots, d\}$; the chord at $k = y_1$ (for $y_1 \le d-1$) or $k = d-1$ (for $y_1 = d$) gives $y_2 \ge y_1^2$. Hence $L_k(y) = (y_2 - y_1^2) + (y_1 - k)^2 \in \mathbb{Z}_{\ge 0}$, vanishing iff $y = (k, k^2)$, and $\ge 1$ otherwise. Sound.
- **Correctness of Reduction (`PROOF.md:115–140`):**
  - ($\Rightarrow$) Given $x \in [1, N] \cap \mathbb{Z}$ with $|\alpha_k' x - w_k| \le \varepsilon < \frac{1}{2}$, integrality forces $0 \le w_k \le N$. For $y = (j, j^2) \in S$, setting $z = (w_j, 1)$ satisfies (U1)–(U5), ($\star_j$) via $|\alpha_j' x - w_j| \le \varepsilon$, and ($\star_k$) for $k \neq j$ via $L_k(y) \ge 1 \implies \text{RHS} \ge M = N + 1 > N \ge |\alpha_k' x - w_j|$. For $y \in (Q \cap \mathbb{Z}^2) \setminus S$, setting $z = (0, 0)$ satisfies (U5) via $L_k(y) \ge 1 = 1 - 0$ and ($\star_k$) via $\text{RHS} \ge 2M > N > \alpha_k' x$.
  - ($\Leftarrow$) Given $x \in P \cap \mathbb{Z}$ satisfying $\forall y \in Q \cap \mathbb{Z}^2 \;\exists z \in \mathbb{Z}^2 : (x, y, z) \in U$: for every $k \in \{1, \dots, d\}$, testing $y = (k, k^2) \in Q \cap \mathbb{Z}^2$ yields $z = (w, z') \in \mathbb{Z}^2$ where (U4) gives $z' \in \{0, 1\}$ and (U5) at $k$ gives $1 - z' \le L_k(k, k^2) = 0 \implies z' = 1$; substituting into ($\star_k$) yields $|\alpha_k' x - w| \le \varepsilon$, hence $\{\!\{x \alpha_k'\}\!\} \le \varepsilon$. Sound.

## 3. Exact Verification & Clean-Room Checks

- **Verbatim execution of `verify.py` (exit `0`):**
  ```text
  Suite 1 PASS: 6 instances have exact sizes & strict interior points in P, Q, U
  Suite 2 PASS: Key Lattice-Point Lemma exhaustive on Q cap Z^2 for d=4..10
  Suite 3 PASS: 31 instances (15 YES, 16 NO) GSA <=> IP_(1,2,2) exact
  Suite 4 PASS: 7 degenerate instances verified
  ALL SUITES PASSED: PASS
  ```
- **Independent AST audit of `verify.py`:** `3973` AST nodes, `380` lines, `0` imports (`imports=[]`), `0` floats, `0` `/`, `0` `//`, `0` `**`, `32` assertions, `trailing_nl=True`.
- **Clean-room adversarial tests (all passed):**
  1. Boundary witness $w_k = N$: constructed $\alpha = (19/20, 1/3, 2/3, 0), N = 3, \varepsilon = 1/5$, verifying `GSA` = True for $N=3$ / False for $N=2$, unique valid witness $z = (3, 1)$ at $(x, y) = (3, (1, 1))$, and strict rejection of all out-of-box $x, w, z'$ values.
  2. Empty-vector edge case ($d = 0$): verified padding to $d = 4$ preserves `YES` identically.
  3. Exact 2D vertex enumeration of the H-representation of $Q$ over $\mathbb{Q}$ for $d = 4, \dots, 8$: confirmed the extreme points of $Q$ are literally $\{(k, k^2) : 1 \le k \le d\}$ with zero extraneous vertices.

## 4. Defects, Nits, and Residuals

### Blocking Defects
- **None (0 blocking defects).**

### Minor Non-Blocking Nits
- **N1 (`PROOF.md:20`):** In Part 1, the parenthetical notes that for an integer system $A x \le b$ ($x \in \mathbb{R}$) each endpoint is $b_i / a_i$ for some row with $a_i \neq 0$; trivially assumes any vacuous row $0 \cdot x \le b_i$ with $b_i < 0$ is first checked (yielding $P = \emptyset$ and immediate rejection).
- **N2 (`TARGET.md:17, 34`):** Line 17 cites `arXiv:1702.08662v4` §8.8 while line 34 writes §7.8 (in the *CCC 2017* VoR `LIPIcs.CCC.2017.6`, it is §7.8, p. 6:16).

### Residuals & Caveats
- **R1 (Other lowered-dimension triples in §7.8):** Settles the specific displayed `(1, 2, 2)` open problem of §7.8 completely and unconditionally (`NP`-complete, with $Q \subset \mathbb{R}^2$ a convex $d$-gon polytope matching §7.8's exact statement); other lowered-dimension triples such as `(1, 1, 2)` or `(1, 2, 1)` (or restricting $Q$ to an axis-parallel box in `(1, 2, 2)`) remain open.
- **R2 (External literature / Gate 3 novelty):** Blind Pro audit verified mathematical soundness and exact fidelity to `LIPIcs.CCC.2017.6.pdf` without reading `notes/` or external post-2017 literature (including the *Math. Oper. Res.* 2020 journal version `10.1287/moor.2018.0988`); external novelty rests on Gate 2 / Gate 3 watcher verification.
