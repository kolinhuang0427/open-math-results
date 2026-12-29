# Blind Adversarial Audit — `conitzer-cs0307003-randcup-destructive`

- **Auditor:** `n2-audit-19` (blind; prior `notes/` review/novelty files and board history were not read)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`PASS`** (0 blocking defects; 8 non-blocking nits)
- **Target:** `targets/conitzer-cs0307003-randcup-destructive/`

---

## 1. SHA-256 Hashes & Line Counts (Unmodified)

| File | Lines | SHA-256 |
| --- | ---: | --- |
| `TARGET.md` | 39 | `e58b9454775f0bd6e7dc326c104f1007e04c351469c5345350944a0179b0ad56` |
| `PROOF.md` | 176 | `108a575cf5b1c4d883aed51908a6ade3094e18a8b730d15ff52396a2f89c4d5f` |
| `verify.py` | 770 | `aca3957d2947ef77066084aae9d3be07a612c58ce43b318449f53d70f2c0535f` |

`PROOF.md` and `verify.py` line counts and SHA-256 digests match the receipts in `TARGET.md`. Neither `TARGET.md`, `PROOF.md`, nor `verify.py` was modified during this audit.

---

## 2. Verifier Execution (Verbatim Stdout & Exit Code)

**Command:**
```bash
.venv/bin/python -B -W error -u targets/conitzer-cs0307003-randcup-destructive/verify.py
```

**Exit code:** `0`

**Verbatim stdout:**
```text
AST_AUDIT_OK nodes=7070
M_LE_6_DOMINANCE_OK m3=0 m4=8 m5=3728 m6A=248310 m6B=248310
QR7_SYMMETRY_AND_TREES_OK trees=11 bf_5040=True orbits=True
M_GE_7_ALL_BALANCED_OK base_checked=7..2399 cert_gaps=[323592971932, 369091096340, 123154456656]
MCGARVEY_PARTITION_OK yes_m=7,8 no_profiles_checked=216 min_no_hw=736
ALL_CHECKS_PASSED
```

---

## 3. Verbatim Source Verification

Checked directly against cached `arXiv:cs/0307003v1` PDF (`tools/.arxiv_cache/pdf/cs_0307003v1.pdf`, 14 pp.) and abstract page (`cs_0307003v1.html`), Crossref metadata for `10.1145/1236457.1236461`, and the 33-page *J. ACM* 2007 PDF (`manipulationJACM07.pdf`):

- **Metadata (`cs/0307003v1`):** Submitted 2 Jul 2003 (`[cs.GT]`), authors Vincent Conitzer, Jérôme Lang, Tuomas Sandholm, title *"How many candidates are needed to make elections hard to manipulate?"*, TARK-03, pp. 201–214. Age ≈ 23.5 yr matches.
- **Definition of randomized cup (`cs/0307003v1`, p. 4):** *"The cup is defined by a balanced binary tree $T$ with one leaf per candidate, and an assignment of candidates to leaves (each leaf gets one candidate). Each non-leaf node is assigned the winner of the pairwise election of the node's children; the candidate assigned to the root wins. ... In the randomized cup protocol [4], the assignment of candidates to leaves is chosen uniformly at random after the voters have voted."* Matches `PROOF.md` §1.
- **Definition of destructive cw-manipulation (`cs/0307003v1`, Definition 2, p. 7):** Strict inequality $\Pr[\text{winner} = h] < r$ for $r \in [0, 1]$, given weighted votes $S$, open weights $T$ (with $w : V \to \mathbb{N}^*$ on p. 4), and hated candidate $h$. Matches `PROOF.md` §1.
- **Summary table (`cs/0307003v1`, p. 13):** The second (unnumbered) table, captioned *"Complexity of destructive cw-manipulation"*, has `randomized cup | P` (for `2`) and `?` (for `>= 3`), and it is the sole `?` cell.
- **Section 5 open problem (`cs/0307003v1`, p. 13):** *"Future research includes determining the complexity of destructively manipulating the randomized cup protocol with 3 or more candidates, and designing new voting protocols that are hard to manipulate according to our measure."* Matches.
- **Journal version (*J. ACM* 54(3), Article 14, June 2007, `doi:10.1145/1236457.1236461`):** Confirmed directly that it does **not** resolve destructive cw-manipulation for randomized cup — in fact, it drops the `randomized cup` row from its destructive-manipulation table (p. 27) and omits it from §4.2 and §6. Note also Footnote 4 (p. 6): *"“Balanced” means that the difference in depth between two leaves can be at most one."*

---

## 4. Lemma-by-Lemma & Edge-Case Audit

- **Part 1 — Step 1 & Lemma 1 (Monotonicity in $h$):** Checked `K` boundary conditions ($D_S(u, h) > -W_T$, or $= -W_T$ with $\tau$ favoring $u$), $u \notin K$, and subtree invariance on $X \setminus \{h\}$. Valid for every fixed deterministic per-pair tie-breaking rule $\tau : \binom{X}{2} \to X$ and $W_T > 0$ (with $W_T = 0$ and $S = \emptyset$ valid).
- **Part 1 — Step 2 (Fixed vs. free pairs):** $P = F \sqcup V$ is a valid partition for $W_T > 0$; every $\{u, v\} \in F$ has its winner forced under all assignments to $T$, and every $\{u, v\} \in V$ is flipped strictly or to a $\tau$-favorable tie by unanimous $(L, h)$ according to $L$'s ordering of $\{u, v\}$.
- **Part 1 — Step 3 & Lemma 2 (Identical-vote dominance):** For $|V| \le 2$, $W|_V$ is an oriented graph with $\le 2$ edges, hence acyclic and extendable to a linear order $L$. For $|V| \ge 3$, equivalence of the $\min_L \le \min_W$ condition holds, and $S_5$-symmetry at $m = 6$ is valid because $\pi$ is uniform over all $m!$ bijections. Verified case counts analytically:
  - $m = 3$: $0$; $m = 4$: $8$; $m = 5$: $16 \sum_{v=3}^6 \binom{6}{v} 2^{6-v} = 16 \cdot 233 = 3728$; $m = 6$: $6 \sum_{v=3}^{10} \binom{10}{v} 2^{10-v} = 6 \cdot 41385 = 248310$ per shape.
  - Verified in `verify.py` that `all_bits` bit-indexing and `base_idx + pweights[...]` reconstruction are consistent, `win_counts_dp` correctly sums over all ordered child-subset splits (including symmetric children), and `tkey` matches `labeled_shape` for all 5 balanced trees.
- **Part 1 — Step 4 (Polynomial-time algorithm):** Sound for constant $m \in \{2, 3, 4, 5, 6\}$ and all $r \in [0, 1] \cap \mathbb{Q}$ (including $r = 0$ and $r = 1$).
- **Part 2 — $\mathsf{NP}$ membership:** Valid for fixed $m \ge 7$ (assuming polynomial-time computable tie-breaking; automatic for any fixed pairwise or constant-$m$ rule).
- **Part 2 — Lemma 3 ($\mathrm{QR}_7$ and orbits):** Manually checked all $\binom{7}{2} = 21$ edges against $\phi = (1, 2, 4, 5, 3, 6, 0)$ and $\mathrm{QR}_7$ differences $\{1, 2, 4\} \pmod 7$; checked all 8 orientations of $\{a, b, c\}$ partition into $W_{C_1}, W_{C_2}, \mathcal{O}_1, \mathcal{O}_2$ with $|\mathcal{O}_1| = |\mathcal{O}_2| = 3$; checked translation transitivity ($7!/7 = 720$ on every 7-leaf tree) and the $x \mapsto 2x \pmod 7$ automorphism $(a,b,c)(d,e,f)(h)$.
- **Part 2 — Lemma 4 (Dummy contraction):** Structural induction on subtrees and the bijection count $(m - 7)! \sum_{T'} N_m(T') w_{T'}(W|_C, h)$ with $7 \mid m!$ and $(m - 7)! \binom{m}{7} \cdot 720 = m!/7$ are exact.
- **Part 2 — Lemma 5 (Strict minimality on $T_m$, $m \ge 7$):**
  - Exact integer DP recurrence for $N_n(t)$ on $T_n$ ($x = \lfloor n/2 \rfloor, y = \lceil n/2 \rceil$) and canonical `wedderburn_keys` ordering (1, 1, 1, 2, 3, 6, 11) are exact; base positivity verified for $7 \le m \le 1199$ and total counts checked against $\binom{m}{7}$.
  - Hypergeometric split bounds for $n \ge N_0 = 1200$ checked step by step: numerator lower bound (all factors $N_0 - 2i - 1 \ge 1189 > 0$), numerator upper bound ($4xy \le n^2$ and $0 < 2x - 2i, 2y - 2i \le n - 1$ for $i \ge 1$, requiring $a, b \ge 1$), falling-factorial upper bound $x^{\underline{k}} + y^{\underline{k}} < 2(n/2)^k$ for $k \ge 2$ (both even and odd $n$, with $y(y-1) = t^2 - \frac{1}{4} < t^2$), and denominator upper bound (all $N_0 - 2r - 1 \ge 1187 > 0$). Also $d_{\mathrm{lo}}(k), d_{\mathrm{hi}}(k) > 0$, matching `verify.py` lines 501–525.
  - Strong induction on $n \ge N_0$: base interval $[1200, 2399] = [N_0, 2N_0 - 1]$ covers all children of $n = 2400$ and $2401$; for $n \ge 2400$, $1200 \le \lfloor n/2 \rfloor \le \lceil n/2 \rceil < n$. Convex-combination identity and cross-multiplied integer closure checks (with $0 \le L_{\mathrm{cert}}^{(k)}(t) \le U_{\mathrm{cert}}^{(k)}(t)$ verified on line 487) are exact.
  - Strict positivity of $\sum_{T'} \Delta_{W_j}(T') P_m^{(7)}(T')$ yields $w_{T_m}(W, h) \ge m!/7 + 1$ for all $m \ge 7$ and $W \neq W_{C_1}$.
- **Part 2 — §3.3 (`PARTITION` reduction):**
  - Parity: $D_S(u, v)$ odd for all pairs, $w_i = 2k_i$ even ($W_T = 4K$), so $D_{S \cup T}(u, v)$ is odd (nonzero) for all pairs and all assignments to $T$. Fixed edges satisfy $D_{S \cup T}(u, v) \ge 4K + 1 - 4K = +1$.
  - McGarvey: $\le 1 + m(m-1)$ weighted ballots, each weight a positive integer $\le 2K + 1$ (polynomial bit-length in binary); achieves exact target margins.
  - Threshold: $r = (m!/7 + 1)/m! = 1/7 + 1/m! \in (0, 1)$, polynomial bit-length.
  - ($\Rightarrow$) and ($\Leftarrow$) directions are exact, including $t = 1$ (no partition possible; handled cleanly since $A \cap C' = \emptyset$ forbids both $w_T(A) \ge 2K$ and $w_T(C') \ge 2K$).

---

## 5. Independent Clean-Room Sanity Checks

An independent script using `itertools`, `math`, `fractions.Fraction`, and bitmask DP (no code shared with `verify.py`) confirmed:

1. **Balanced-tree enumeration ($m = 2 \dots 10$):** Size-balanced count is `1` for all $m$; leaf-depth-balanced count is `1` for $m \in \{2,3,4,5,7,8,9\}$ (matching $T_m$), `2` for $m = 6$ (matching $T_6^{(A)}, T_6^{(B)}$; AVL count is also `2` at $m=6$), and `3` for $m = 10$.
2. **Brute-force $7! = 5040$ permutations on all 11 unlabeled 7-leaf trees:** Verified `win_counts_dp` matches full permutation enumeration on all 11 trees for $W_{C_1}, W_{T_1}, W_{T_2}, W_{C_2}$ and verified orbit equality across all 8 tournaments. On $T_7$, $\Delta = (+16, +32, +48)$ (giving $720, 736, 752, 768$). Several unbalanced 7-leaf trees have negative $\Delta$ (e.g., $(-40, -38, +6)$ on the caterpillar and $(-16, -48, -96)$ on $(0, ((1,2), ((3,4), (5,6))))$), confirming the induction is essential.
3. **Independent `m <= 6` dominance check:** Exhaustively verified `fails=0` for $m = 3, 4, 5$ (all trees) and for $m = 6$ shapes $T_6^{(A)}, T_6^{(B)}$ (all 6 canonical killer-set sizes plus extra non-canonical masks `0b10101`, `0b01100`). Also found that the unbalanced 6-leaf tree `(0, (1, ((2, 3), (4, 5))))` fails identical-vote dominance (`fails=1`), confirming the balance hypothesis is nontrivial.
4. **Independent Lemma 5 DP & certificate:** Recomputed $N_n(t)$ for $n = 1 \dots 2399$ (all $m \in [7, 2399]$ strictly positive), verified $q_{\mathrm{lo}} \le q_n \le q_{\mathrm{hi}}$ with `Fraction` up to $n = 10^6 + 1$, and constructed/verified a fresh outward-rounded `Fraction` certificate from scratch — reproducing the exact gap vector `[323592971932, 369091096340, 123154456656]`. Also computed the exact $(1/2, 1/2)$ limiting gaps $\approx (0.8602, 1.4091, 1.6467)$.
5. **Reduction edge cases:** Verified exact McGarvey margins, zero ties (odd margins), and expected YES/NO outcomes on `t=1` NO `[2]` ($m=7$), `t=2` NO `[1, 3]` ($m=7$), `t=4` NO `[2, 2, 2, 4]` ($m=7$, all $6^4 = 1296$ core profiles), `t=2` YES `[5, 5]` ($m=9$, exact $1/7 < r$), and huge binary weights `[10**30, 10**30]` ($m=7$).
6. **AST call-set audit of `verify.py`:** Confirmed every `ast.Call` in `verify.py` is restricted to local functions, AST/IO (`open`, `.read`, `.parse`, `.walk`), and integer/container primitives — zero `float`, `complex`, `divmod`, `pow`, `round`, `eval`, `exec`, `__import__`, or `getattr`.
7. **Supplementary non-size-balanced check (informational, not claimed by theorem):** All leaf-depth-balanced trees for $m = 10$ (3 trees), $11$ (3), $12$ (5), and $13$ (3) yielded strictly positive gaps, as did $(2^h, 2^{h+1})$ for $h = 2, 3, 4$ and the $(1/3, 2/3)$ limit with complete subtrees ($\approx (0.8083, 1.0063, 0.5941)$).
8. **Local novelty grep:** `.venv/bin/python tools/novelty_grep.py` returned `0` hits for both `"randomized cup"` and `"0307003"`.

---

## 6. Blocking Defects

None.

---

## 7. Non-Blocking Nits

1. **Unbundled `"beyond finite checks"` phrasing (`PROOF.md:21`, `TARGET.md:16`):** States arbitrary leaf-depth-balanced trees for $m \ge 10$ are not claimed "beyond finite checks," but `verify.py` only checks size-balanced $T_m$ and performs no finite checks of non-size-balanced trees for $m \ge 10$. (Independent check above confirmed $m = 10 \dots 13$ are indeed positive.)
2. ***J. ACM* 2007 bibliographic details (`TARGET.md:7`, `PROOF.md:3`):** Omits that `doi:10.1145/1236457.1236461` has a different title (*"When Are Elections with Few Candidates Hard to Manipulate?"*) and author order (Conitzer, Sandholm, Lang), merges AAAI-02 and TARK-03, drops `randomized cup` from its destructive table (p. 27), and explicitly defines "balanced" as leaf-depth difference $\le 1$ (Footnote 4, p. 6).
3. **Unnumbered table & quote truncation (`TARGET.md:8`, `PROOF.md:3`):** The two tables on p. 13 of `cs/0307003v1` are unnumbered (the second is captioned *"Complexity of destructive cw-manipulation"*). The quoted Section 5 sentence truncates the trailing clause *", and designing new voting protocols that are hard to manipulate according to our measure."*
4. **`"per-match rules"` wording (`PROOF.md:16`):** Given the preceding definition (*"whenever $D(x, y) = 0$, a fixed rule determines which of $x, y$ advances"*), this denotes arbitrary fixed per-pair functions $\tau : \binom{X}{2} \to X$ (possibly non-transitive), not bracket-node-dependent or left/right-child-slot-dependent rules; calling them "per-pair rules (independent of bracket position and profile)" would avoid ambiguity.
5. **Minor prose omissions in Part 1:** Line 27 delegates $m = 2$ to plurality without writing the 1-line check that $(a, h)$ unanimously is dominant; line 27 cites $O(m!)$ time for $W_T = 0$ (omitting margin summation over $S$ and weight bit-lengths, and lines 60/68 similarly state arithmetic-operation counts rather than bit complexity); line 60 assumes $r = p/q$ with $q > 0$ implicitly; line 68 ($\mathsf{NP}$ membership) tacitly assumes the tie-breaking rule is polynomial-time computable (automatic for any fixed pairwise rule at constant $m$).
6. **Minor prose omissions in Lemma 5:** Line 124 does not explicitly state $0 \le L_{\mathrm{cert}}^{(k)}(t) \le U_{\mathrm{cert}}^{(k)}(t)$ (non-negativity is needed to multiply lower bounds; asserted in `verify.py:487`); line 118 does not explicitly state $d_{\mathrm{lo}}(k) > 0$ (asserted in `verify.py:513`); line 133 says *"each of the three terms lies in $[L/S, U/S]$"* where the three convexly averaged quantities (before multiplying by $\alpha_n, \beta_n, 1 - \alpha_n - \beta_n$) are meant; `U_cert[2]` and `U_cert[3]` slightly exceed $S$ (valid loose upper bounds on probability $1$).
7. **Minor prose omissions in §3.3:** Trivial `PARTITION` inputs ($t = 0$ or $K = 0$, plus odd $\sum k_i$ if permitted) should be explicitly mapped to fixed constant-size YES/NO instances. Also, McGarvey can emit identical ballot rankings across distinct added pairs (valid since $S$ is a set of weighted voters; if deduplicated by summing weights, $|S|$ shrinks and weights remain polynomially bounded in bit-length).
8. **`verify.py` hygiene:** Unused `import sys` (line 11), unused `sset` (line 134), unused `cyc` (line 306), and dead `val = 0` overwritten on line 203. `audit_self()` does not explicitly check `ast.Call` names (verified clean externally in §5.6).

---

## 8. Scope & Non-Claims

The following are **not** proved by `PROOF.md` (and are consistent with its scoped Main Theorem and remarks):

1. **Arbitrary leaf-depth-balanced trees for $m \ge 10$:** Part 2 is proved for the size-balanced tree $T_m$ (which is the unique balanced tree at $m = 7, 8, 9$ and is leaf-depth-balanced for all $m$). Non-size-balanced leaf-depth-balanced trees (cf. *J. ACM* 2007, Footnote 4) for $m \ge 10$ are **not** proved in general, nor are non-size-balanced AVL trees at $m \ge 8$.
2. **Non-fixed-pairwise tie-breaking in Part 1 ($m \le 6$):** Part 1 covers fixed deterministic pairwise tie-breaking rules $\tau : \binom{X}{2} \to X$ only. It does **not** prove tractability under global adversarial tie-breaking, randomized (e.g., 50/50) pairwise tie-breaking, bracket-node- or left/right-position-dependent tie-breaking, or profile-dependent tie-breaking. (Part 2 holds under *all* tie-breaking rules because no pairwise tie ever occurs.)
3. **Unbalanced trees for $m \in \{4, 5, 6\}$:** Not claimed (and at $m = 6$, identical-vote dominance fails for the unbalanced tree `(0, (1, ((2, 3), (4, 5))))`).
4. **Unbounded $m$ / uniform-in-$m$ complexity:** Part 2 establishes $\mathsf{NP}$-completeness for each *fixed* constant $m \ge 7$ (note: with $m$ part of the input, evaluating randomized-cup win probability is itself non-trivial).
5. **External literature novelty (post-2007):** Beyond verifying `cs/0307003v1`, *J. ACM* 2007, and local `tools/novelty_grep.py`, this blind audit did not exhaustively sweep all post-2007 citations of Conitzer–Sandholm–Lang; external novelty rests on the separate Gate 1/Gate 2 checks.
