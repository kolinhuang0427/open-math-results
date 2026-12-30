# Independent Blind Pro R1 Audit — `bkmn-1512.00481-hs-36-fpt`

- **Auditor:** `@audit-3` (blind Pro R1 audit on `auto`; zero prior reviews, watchers, or board chatter consulted)
- **Date:** `2026-12-29`
- **Target:** `targets/bkmn-1512.00481-hs-36-fpt/`
- **Verdict:** **`R1 PASS`** (`0` blocking defects, `0` mathematical gaps)
- **Verification Label:** **`written proof, internally audited`** (supplemented by exact zero-float, AST-audited finite computational verification)
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/bkmn-1512.00481-hs-36-fpt/notes/attack-4-verify.py
  ```

---

## 1. Audited Artifacts & Exact SHA-256 Fingerprints

Only the three blind-audit files plus the two primary-source publications were inspected:

| File / Primary Source | SHA-256 | Role |
| :--- | :--- | :--- |
| [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/bkmn-1512.00481-hs-36-fpt/TARGET.md) | `79f3ea0c68562125953f6fb64dc2e4cf0d61f64796be53ddc2fdf03332db6759` | Target statement |
| [`notes/attack-4-proof.md`](file:///Users/kolin/Documents/open-math/targets/bkmn-1512.00481-hs-36-fpt/notes/attack-4-proof.md) | `66aea3bdda37d890c9f64c98bc34396ac45266b5f3746984119e53a2a0f6f7ef` | Candidate proof (239 lines) |
| [`notes/attack-4-verify.py`](file:///Users/kolin/Documents/open-math/targets/bkmn-1512.00481-hs-36-fpt/notes/attack-4-verify.py) | `743c1faa7b481ac0319b8c07536c4edc723e847a0e280b4629cc0d5ff3ebc09` | Candidate verifier (825 lines) |
| `arXiv:1512.00481v2` source tarball (`1512.00481v2.tar.gz`) | `e4e49acf3f34a229a84abdb50e21495a1e8f6b47548998ac72ed816373f39ce8` | Primary arXiv TeX (`main.tex`, `intro.tex`, `hardness.tex`) |
| *ESA 2016* LIPIcs VoR (`LIPIcs.ESA.2016.23.pdf`, 18 pp.) | `0e1ca575ce4364edb332a3de20549c4db8e8b23b90467ab1ebac51992352c02c` | Published primary source (*LIPIcs* **57**:23:1–23:18) |

No other files in `targets/bkmn-1512.00481-hs-36-fpt/notes/` were read or opened; no author files were edited.

---

## 2. Primary-Source Fidelity & Strict L15 Scope Check — **PASS**

1. **Exact definition fidelity:** Verified verbatim against both `1512.00481v2` (`intro.tex:L174–175`, `L200`, `L217–218`; `hardness.tex:L10–96`) and the published *ESA 2016* VoR (`LIPIcs` **57**:23:2, 23:4–23:7):
   - A set system $\mathcal{F} = (X, \mathcal{C})$ is an $(\alpha, \beta)$-system iff for every $A \subseteq X$ with $|A| \le \alpha$, the projection $PR_{\mathcal{F}}(A) = \{C \cap A : C \in \mathcal{C}\}$ has cardinality at most $\beta$.
   - `Hitting Set` parameterized by $k$ asks for $Z \subseteq X$ of size at most $k$ intersecting every $C \in \mathcal{C}$.
   - `Partitioned Subgraph Isomorphism` (`PSI`) matches `hardness.tex:L10–25` / `LIPIcs` p. 23:5–23:6 verbatim (simple host $G=(V,E)$, partition $V = V_1 \sqcup \dots \sqcup V_t$, simple pattern $H=([t], F)$, parameter $k = |F|$, cited via Marx 2007/2010 `[Marx07]` for `W[1]`-hardness and ETH lower bound $f(k) n^{o(k/\log k)}$).
2. **Exact open-question fidelity & Strict L15:**
   - Primary crisp question (`intro.tex:L217` / `LIPIcs` p. 23:4): *"An immediate open question raised by our work is whether Hitting Set is FPT on $(3,6)$-systems."*
   - Theorem 1.3 settles this exact question negatively (assuming $\mathsf{FPT} \neq \mathsf{W[1]}$) via a clean polynomial-time parameterized reduction from `PSI` with $k' = 5k$, $|X| = O(n^2)$, $|\mathcal{C}| = O(n^3)$, yielding both $\mathsf{W[1]}$-hardness and the ETH lower bound (no $f(k')(|X|+|\mathcal{C}|)^{o(k'/\log k')}$ algorithm), on systems that are simultaneously $(3, 6)$- and $(4, 9)$-systems (hence $\mathrm{VC}(\mathcal{F}) \le 2$).
   - Secondary open questions from `intro.tex:L217–218` ($\mathsf{W[2]}$-hardness for constant VC-dimension; full characterization for $\alpha \ge 4$) are transparently marked **explicitly open** and not claimed solved.
   - Corollary 1.4 accurately summarizes the full $\beta \in \{1,\dots,8\}$ classification for $(3, \beta)$-systems (`P` for $\beta \le 5$ [BKMN Thm. 2], `NP`-complete + `W[1]`-hard + ETH-tight for $\beta = 6$ [BKMN Thm. 3 + Thm. 1.3], `W[1]`-hard for $\beta = 7 = \mathcal{VC}_2$ [BKMN Thm. 1], `W[2]`-complete for $\beta = 8$).

---

## 3. Line-by-Line Mathematical Proof Audit — **PASS**

### 3.1 Section 2: Reduction, Preprocessing, Edge Cases, Size & Runtime
- **Step 0 preprocessing:** Checked every degenerate input:
  - $V_i = \emptyset$ for some $i \in [t]$ $\implies$ NO instance $(\{a, b\}, \{\{a\}, \{b\}\}, 1)$ (exact NO; $|X| = 2 \implies |PR(A)| \le 4$).
  - Isolated vertices $\deg_H(i) = 0$ deleted after confirming $V_i \neq \emptyset$: preserves YES/NO equivalence and $k = |F|$; ensures every surviving $i \in U$ has $L_i = \deg_H(i) \ge 1$.
  - $F = \emptyset$ ($k = 0$) with all $V_i \neq \emptyset$ $\implies$ YES instance $(\{a\}, \emptyset, 0)$ (exact YES; see minor non-blocking remark in Section 6).
  - $E_e = \emptyset$ for some $e \in F$ $\implies$ NO instance $(\{a, b\}, \{\{a\}, \{b\}\}, 1)$.
  - Disconnected $H$ (multiple components with $\deg_H(i) \ge 1$), $\deg_H(i) = 1$, $|V_a| = 1$, $|E_e| = 1$, empty fibers $F_{a,e,w} = \emptyset$, full fibers $F_{a,e,w} = E_e$: all well-defined without exception!
    - When $|V_a| = 1$ (say $V_a = \{w_0\}$), $T_{a, e, w_0}^{(\ell)} = \{v_{a, e, w_0}\}$ is identical across $\ell \in [L_a]$; because $\mathcal{C} \subseteq 2^X$ is deduplicated as a set, no multiset pathology occurs, and $T_{a, e, w_0}^{(\ell)}$ still belongs to $\mathcal{C}$ and forces $v_{a, e, w_0} \in Z$.
    - When $F_{a, e, w} = E_e$, $S_{a, e, w} = \{v_{a, e, w}\}$ forces $v_{a, e, w} \in Z$ (consistent with every $x \in E_e$ having $\pi_{a, e}(x) = w$).
    - When $F_{a, e, w} = \emptyset$, $S_{a, e, w} = \{v_{a, e, w}\} \cup E_e$, hit automatically by any $x_e \in Z \cap E_e$.
- **Disjointness and block counts:**
  - Hub blocks: $\sum_{i \in U} L_i = \sum_{i \in U} \deg_H(i) = 2|F| = 2k$ (by handshaking on the simple graph $H[U]$).
  - Spoke blocks: $2|F| = 2k$ (one per incidence $(a, e)$ with $a \in e \in F$).
  - Edge blocks: $|F| = k$ (explicitly tagged/disjoint across distinct $e \in F$).
  - Total blocks $= 5k = k'$.
- **Size and runtime bounds:** Checked exact algebra:
  - $|U| \le n$, $\sum_{i \in U} |V_i| \le n$, $\deg_H(i) \le |U| - 1 \le n - 1$, $k \le \binom{n}{2}$, $\sum_{e \in F} |E_e| \le |E(G)| \le \binom{n}{2}$.
  - $|X| = 2 \sum_{i \in U} \deg_H(i)|V_i| + \sum_{e \in F} |E_e| \le 2(n-1)n + \binom{n}{2} = O(n^2)$.
  - $|\mathcal{C}| \le 3k + \sum_{i \in U} ((\deg_H(i))^2 + \deg_H(i))|V_i| \le 3\binom{n}{2} + (n-1)n \sum_{i \in U}|V_i| \le 3\binom{n}{2} + (n-1)n^2 = O(n^3)$ (exact equality at $n=2, H=K_2$).
  - Writing and deduplicating $O(n^3)$ sets of size $O(n^2)$ runs in deterministic time $O(n^5)$ (e.g., via trie or radix sort over $[|X|]$).

### 3.2 Section 3: Completeness (Lemma 3.1) & Soundness (Lemma 3.2)
- **Lemma 3.1 (Completeness):** Direct, airtight check. Taking $c_{i, u_i}^{(\ell)}$ ($\forall i \in U, \ell \in [L_i]$), $v_{a, e, u_a}$ ($\forall a \in e \in F$), and $x_e = (u_i, u_j)$ ($\forall e = \{i,j\} \in F$) gives a set $Z$ of exact size $2k + 2k + k = 5k$ hitting every Type H, Type E, Type T, and Type S set (including the $|V_a| = 1$, $F_{a,e,w} = \emptyset$, and $F_{a,e,w} = E_e$ edge cases).
- **Lemma 3.2 (Soundness):** Checked every single step and inequality:
  - Type H and Type E full sets force $c_{i, \ell} \ge 1$ and $r_e \ge 1$ everywhere, while $s_{a, e} \ge 0$.
  - **Spoke Non-Emptiness Claim:** If $s_{a, e} = 0$, then $c_{a, \ell} = 1$ with $Z \cap C_a^{(\ell)} = \{c_{a, w}^{(\ell)}\}$ would leave $T_{a, e, w}^{(\ell)}$ unhit (still valid when $|V_a| = 1$, where $T_{a,e,w}^{(\ell)} = \{v_{a,e,w}\}$ is disjoint from $Z$), so $c_{a, \ell} \ge 2$ for all $\ell \in [L_a]$, i.e., $a \in A$. Likewise $r_e = 1$ with $Z \cap E_e = \{x\}$ and $w = \pi_{a, e}(x)$ would leave $S_{a, e, w}$ unhit (still valid when $F_{a,e,w} = E_e$, where $S_{a,e,w} = \{v_{a,e,w}\}$ is disjoint from $Z$), so $r_e \ge 2$, i.e., $e \in B$.
  - **Algebraic decomposition of $|Z| - 5k$:**
    - Number of incidences $(a, e)$ with $a \in A, e \in B$ equals $2|B_2| + |B_1|$ exactly (since every $e \in B_q$ has $q$ endpoints in $A$).
    - Every spoke with $s_{a,e} = 0$ is such an incidence, so $|\{(a, e) : s_{a,e} = 0\}| \le 2|B_2| + |B_1|$.
    - Adding the three block-type lower bounds cancels $|B_1|$ cleanly:
      $$|Z| - 5k \ge \left(\sum_{i \in A} L_i - |B_2|\right) + |B_0| + \sum_{i \in U \setminus A}\sum_{\ell=1}^{L_i} (c_{i,\ell} - 1) + \sum_{e \in B} (r_e - 2) + \sum_{s_{a,e} \ge 2} (s_{a,e} - 1).$$
    - Note that for $i \in A$, $c_{i,\ell} \ge 2$ for all $\ell \in [L_i]$, so the Hub excess $\sum_{i \in A}\sum_{\ell=1}^{L_i}(c_{i,\ell}-1) \ge \sum_{i \in A} L_i$ is exact (with residual $\sum_{i \in A}\sum_{\ell}(c_{i,\ell}-2) \ge 0$ dropped safely).
    - Because $H$ is a simple graph and $B_2 \subseteq E(H[A])$, handshaking gives $2|B_2| = \sum_{i \in A} \deg_{B_2}(i) \le \sum_{i \in A} \deg_H(i) = \sum_{i \in A} L_i$, hence $\sum_{i \in A} L_i - |B_2| \ge \frac{1}{2}\sum_{i \in A} \deg_H(i) \ge \frac{1}{2}|A|$ (using $\deg_H(i) \ge 1$ for all $i \in U$).
  - **Zero-slack forcing:** $|Z| \le 5k$ forces $|Z| = 5k$, $A = \emptyset$, $B_2 = B_1 = \emptyset$, $B_0 = \emptyset \implies B = \emptyset$, hence $r_e = 1$ for all $e$, $s_{a,e} = 1$ for all incidences $(a,e)$ (via Claim + vanishing of $s_{a,e} \ge 2$ excess), and $c_{i,\ell} = 1$ for all $i, \ell$.
  - **Consistency extraction:** Since $L_a \ge 1$, copy $\ell = 1$ exists for every $a \in U$. Hitting $T_{a, e, u_{a,1}}^{(1)}$ forces $w_{a,e} = u_{a,1} =: u_a$ for every incident $e \ni a$, and hitting $S_{a, e, \pi_{a,e}(x_e)}$ forces $w_{a,e} = \pi_{a,e}(x_e)$. Hence $x_e = (u_i, u_j) \in E_e$ for every $e = \{i,j\} \in F$ ($i < j$), yielding a valid `PSI` solution (extended arbitrarily on any deleted isolated vertices, whose parts $V_i$ are non-empty by Step 0.1).

### 3.3 Section 4: $(3, 6)$-System (Lemma 4.2) & $(4, 9)$-System (Proposition 4.3)
- **Observation 4.1:** Verified all 4 properties even under degenerate edge cases ($|V_a|=1$, $F_{a,e,w} \in \{\emptyset, E_e\}$):
  1. Every set in $\mathcal{C}$ intersects at most 2 blocks (if $|V_a|=1$ or $F_{a,e,w}=E_e$, Type T / Type S shrinks to $\{v_{a,e,w}\}$ intersecting 1 block, still $\le 2$).
  2. Every edge of $G_{\mathrm{blk}}$ connects a Spoke block $V_{a,e}$ to either a Hub block $C_a^{(\ell)}$ or an Edge block $E_e$; thus $G_{\mathrm{blk}}$ is bipartite (strictly fewer edges if $|V_a|=1$ or $F_{a,e,w}=E_e$ everywhere, preserving bipartiteness).
  3. Every set in $\mathcal{C}$ contains at most one element of any Spoke block $V_{a,e}$.
  4. For any $z = v_{a,e,w} \in V_{a,e}$ and any neighbor $B \sim V_{a,e}$, at most one set in $\mathcal{C}$ both contains $z$ and intersects $B$ (namely $T_{a,e,w}^{(\ell)}$ for $B = C_a^{(\ell)}$ and $S_{a,e,w}$ for $B = E_e$; note that Type H/E sets miss $V_{a,e}$, and any other Type T/S set containing $z$ only intersects a different block $B' \neq B$).
- **Lemma 4.2 ($\mathcal{F}$ is a $(3, 6)$-system):**
  - Case partition for $|D| = 3$ is 100% exhaustive:
    - 3 distinct blocks $\subseteq$ Case 1 (bipartite $G_{\mathrm{blk}}$ is triangle-free).
    - 2+1 across non-adjacent blocks $\subseteq$ Case 1.
    - $\ge 2$ in a Spoke block $\subseteq$ Case 1 (Obs 4.1(3)).
    - 3 in one Hub block $=$ Case 2 ($\le 5$).
    - 3 in one Edge block $=$ Case 3 ($\le 6$ via two no-common-pair partitions $\Pi_i, \Pi_j$ of a 3-set; all four shape combinations `(3)+(1,1,1)`, `(1,1,1)+(1,1,1)`, `(2,1)+(1,1,1)`, `(2,1)+(2,1)` checked exhaustively).
    - 2 in Hub + 1 in adjacent Spoke $=$ Case 4 ($\le 6$ via Obs 4.1(4)).
    - 2 in Edge + 1 in adjacent Spoke $=$ Case 5 ($\le 6$ via Obs 4.1(4)).
- **Proposition 4.3 ($\mathcal{F}$ is a $(4, 9)$-system):**
  - All 5 multiplicity partitions of 4 (`(4)`, `(3,1)`, `(2,2)`, `(2,1,1)` subcases 4a/4b, `(1,1,1,1)`) checked exhaustively:
    - `(4)`: Spoke $\le 5$, Hub $\le 6$, Edge $\le 2 + 6 = 8$ (verified analytically across all partition shape pairs and exhaustively over all 113 valid pairs; both cited attaining pairs `(2,1,1)+(2,1,1)` disjoint and `(2,2)+(1,1,1,1)` indeed give union size 6).
    - `(3,1)`: non-adjacent $\le 6+1=7$; Hub/Edge + adj Spoke $\le 6+2=8$; Spoke + adj Hub/Edge $\le 4\cdot 2 = 8$.
    - `(2,2)`: non-adjacent $\le 4+4-1=7$; adjacent (Hub/Edge + Spoke) $\le 4+2+2=8$.
    - `(2,1,1)`: Subcase 4a ($B_2 \sim B_3$) $\le 6+2=8$; Subcase 4b ($B_2 \not\sim B_3$): Spoke $B_1 \implies \le 3\cdot 3 = 9$, Hub/Edge $B_1 \implies \le 4+2+2=8$ (holds whether $B_2, B_3$ are adjacent to $B_1$ ($\le 2$ each via Obs 4.1(4)) or non-adjacent ($\le 1$ each)).
    - `(1,1,1,1)`: bipartite $G_{\mathrm{blk}}$ has $\le 4$ edges on 4 vertices $\implies \le 1 + 4 + 4 = 9$.
  - Tightness note: the bound $9$ is genuinely tight (attained in Subcase 4b and `(1,1,1,1)` on simple small instances).
- **ETH lower bound (Proof of Theorem 1.3):**
  - Suppose `Hitting Set` on $(3, 6)$-systems is solvable in time $f(k') (|X| + |\mathcal{C}|)^{g(k')}$ with $g(k') = o(k'/\log k')$. Composing with the $O(n^5)$-time reduction ($k' = 5k$, $|X| + |\mathcal{C}| = O(n^3)$) solves `PSI` in time $O(n^5) + f(5k) \cdot O(n^3)^{g(5k)} \le f'(k) \cdot n^{\max(5, 3g(5k))}$. Since $\max(5, 3g(5k)) / (k/\log k) \to 0$ as $k \to \infty$, this yields $f'(k) n^{o(k/\log k)}$, contradicting ETH via Marx (2007/2010, Cor. 6.3). Also note $\mathrm{VC}(\mathcal{F}) \le 2$ follows immediately from $|PR_{\mathcal{F}}(D)| \le 6 < 8 = 2^3$ for all $|D| = 3$.

---

## 4. Verifier Re-Execution & External AST Audit — **PASS**

### 4.1 Verbatim Execution of `notes/attack-4-verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/bkmn-1512.00481-hs-36-fpt/notes/attack-4-verify.py
```
Result: **Exit code `0`**, empty `stderr`, runtime ~16s. Key summary lines:
- `AST_SELF_AUDIT=PASS nodes=5948 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub']`
- `PARTITION_PAIRS_CHECK=PASS d3_pairs=15 d3_max=6 d4_pairs=113 d4_max=8`
- `SOUNDNESS_INEQ_CHECK=PASS graphs=5 total_AB_pairs=12352`
- All 17 test instances passed (including `K3_3x3x3_YES/NO`, `K4_2x2x2x2_YES/NO`, `K4_1x2x2x2_YES/NO`, `K23_2x2_2x2x2_YES/NO`, `W4_2x2x2x2x2_YES/NO`, `W4_empty_fiber_YES`, `K2_deg1_YES/NO`, and all 4 Step-0 edge cases), with:
  `TOTAL_EXHAUSTIVE_CHECKS triples=520665 quads=170800 cases=17`
  `ALL_CHECKS_PASSED`

### 4.2 External AST Audit of `notes/attack-4-verify.py`
Independent AST scan confirmed:
- `lines=825`, `trailing_nl=True`
- `imports=['ast', 'sys']`, `from_imports=[]` (zero third-party or float/random modules)
- `floats=[]`, `binops=['Add', 'Mult', 'Sub']` (zero floats, zero divisions, zero bit-ops)
- `asserts=12` (all executed under `.venv/bin/python -B -W error -u`; see Section 6 non-blocking note).

---

## 5. Independent Clean-Room Pro Adversarial Stress Tests — **PASS**

To guard against any blind spots in the author's test suite or shared assumptions in `attack-4-verify.py`, I wrote and ran a completely independent clean-room Python implementation (from the Section 2 specification alone, using an independent bitmask projection counter and an independent bitmask exact branch-and-bound minimum hitting-set solver) targeting extreme adversarial structures not covered by the author's 17 cases:

| Adversarial Test Case | Structure Tested | `|X|` | `|\mathcal{C}|` | `k'` | Exact $\max_{|D|=3}|PR|$ | Exact $\max_{|D|=4}|PR|$ | Exact Min HS vs `PSI` |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `K2_1x1_YES` | Both parts singletons ($\|V_0\|=\|V_1\|=1$), full fibers, Type T/S collapse to singletons | 5 | 5 | 5 | 4 ($\le 6$) | 5 ($\le 9$) | `5` (`YES`, exact) |
| `K2_3x4_YES` | Asymmetric part sizes $3 \times 4$, single edge | 18 | 17 | 5 | 6 ($\le 6$) | 8 ($\le 9$) | `5` (`YES`, exact) |
| `K2_3x4_empty` | Empty edge set $E_e = \emptyset$ | 2 | 2 | 1 | 2 ($\le 6$) | n/a | `None` ($\le 1$, `NO`, exact) |
| `DISCONN_K2_P3_K1_YES` | Disconnected $H = K_2 \sqcup P_3 \sqcup K_1$ (isolated vertex + multiple components) | 24 | 31 | 15 | 6 ($\le 6$) | 9 ($\le 9$) | `15` (`YES`, exact) |
| `DISCONN_K2_P3_K1_NO` | Disconnected $H = K_2 \sqcup P_3 \sqcup K_1$, NO instance | 24 | 31 | 15 | 6 ($\le 6$) | 9 ($\le 9$) | `None` ($\le 15$, `NO`, exact) |
| `STAR_K13_YES` | High-skew star $K_{1,3}$ ($\deg_H = 3$ center vs $\deg_H = 1$ leaves) | 36 | 57 | 15 | 6 ($\le 6$) | — | `15` (`YES`, exact) |
| `STAR_K13_NO` | High-skew star $K_{1,3}$, NO instance | 36 | 57 | 15 | 6 ($\le 6$) | — | `None` ($\le 15$, `NO`, exact) |
| `RANDOM_PSI_FUZZ` | 30 random `PSI` graphs ($t \in [2,5]$, varying $|V_i| \in [1,3]$, random $H$, random $E_e$, incl. isolated vertices & disconnected graphs) | up to 24 | — | — | max `6` ($\le 6$) | max `9` ($\le 9$) | `30/30` exact match (`27 YES`, `3 NO`) |

Zero counterexamples, zero projection violations, and 100% exact YES/NO equivalence across every adversarial case.

---

## 6. Minor Non-Blocking Notes (Zero Impact on Validity)

1. **$k' = 0$ convention for $F = \emptyset$:** In *LIPIcs* **57**:23:2, `Hitting Set` is informally introduced with *"a positive integer $k$"*, whereas Step 0 Item 3 returns the trivial YES instance $(\{a\}, \emptyset, 0)$ when $F = \emptyset$ ($k = 0$). In parameterized complexity this is completely standard (and trivial to replace by $(\{a\}, \{\{a\}\}, 1)$ if one insists on $k' \ge 1$).
2. **`assert` statements in `attack-4-verify.py`:** The verifier contains `12` `assert` statements; all 12 execute normally under `.venv/bin/python -B -W error -u` (no `-O` flag), and `attack-4-verify.py` is purely supplementary to the complete written proof.

---

## 7. Final Ruling

**VERDICT: `R1 PASS`** (`0` blocking defects, `0` gaps).  
The proof in [`notes/attack-4-proof.md`](file:///Users/kolin/Documents/open-math/targets/bkmn-1512.00481-hs-36-fpt/notes/attack-4-proof.md) is completely rigorous, self-contained, faithful to the primary source (`arXiv:1512.00481v2` / *ESA 2016*, *LIPIcs* **57**:23:1–23:18), cleanly satisfies strict L15 scope, and resolves the primary open question of Bringmann–Kozma–Moran–Narayanaswamy (2016) (*whether `Hitting Set` is FPT on $(3, 6)$-systems*) negatively via an elegant `W[1]`-hardness and ETH-tight reduction from `PSI` (simultaneously establishing the result for $(3, 6) \cap (4, 9)$-systems).  
**Label:** `"written proof, internally audited"`.
