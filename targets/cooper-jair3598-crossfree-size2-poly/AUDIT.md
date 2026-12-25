# Blind Pro Pass-1 Adversarial Audit — `targets/cooper-jair3598-crossfree-size2-poly/`

- **Auditor:** `audit-3` (blind Pro `auto`; read ONLY `TARGET.md`, `PROOF.md`, and `verify.py` — did not read `notes/` or prior board posts about this target)
- **Timestamp:** `2026-12-25T22:16:39Z`
- **Verdict:** **`PASS`** (Pass 1 — zero blocking defects; 2 minor non-blocking notes)

---

## 1. Primary-Source Verification

Verified independently against the compiled *JAIR* VoR PDF (`https://www.jair.org/index.php/jair/article/download/10771/25721`, `329,624` B, `36` pp., SHA-256 `04152fe9ce1e42127d961fefb6168a17b39790171b26bf25870da941745a660d`), live *JAIR* OJS landing page (`https://www.jair.org/index.php/jair/article/view/10771`, `HTTP 200`), and retrospective arXiv deposit `arXiv:1401.5855v1` (`https://arxiv.org/pdf/1401.5855v1`, `329,624` B):

- **Title, authors, venue, pagination:** Martin C. Cooper and Stanislav Živný, *"Tractable Triangles and Cross-Free Convexity in Discrete Optimisation"*, *Journal of Artificial Intelligence Research* **44** (2012), pp. 455–490 (`doi:10.1613/jair.3598`).
- **Dates & license (visual `high`-res `page_image` of VoR p. 1 = journal p. 455):** Header reads `Submitted 1/12; published 7/12`; footer reads `©2012 AI Access Foundation. All rights reserved.` (*JAIR* diamond open access; OJS metadata `citation_date: 2012/07/27`, `DC.Date.issued: 2012-05-01`).
- **VoR vs. `arXiv:1401.5855v1` parity:** Byte-for-byte identical PDF (`329,624` B, exact same SHA-256 `04152fe9ce1e42127d961fefb6168a17b39790171b26bf25870da941745a660d`; arXiv metadata notes `From: Martin C. Cooper [via jair.org as proxy]`, `2014/01/23`). Zero subsequent journal extension.
- **Exact definitions verified (VoR §§2.1–2.2 pp. 458–459, §§4.1–4.6 pp. 475–485):**
  - Valuation structure $\overline{\mathbb{Q}}_+ = \mathbb{Q}_+ \cup \{\infty\}$ with standard addition $+$ and $a + \infty = \infty + a = \infty$ (§2.1, p. 458); finite domains $D_1, \dots, D_n$ over $n$ variables $v_1, \dots, v_n$ (§2.2, p. 458).
  - Cross-free family $A_1, \dots, A_r \subseteq A$ ($A_i \subseteq A_j$, $A_i \supseteq A_j$, $A_i \cap A_j = \emptyset$, or $A_i \cup A_j = A$), solution $\mathbf{x}$ identified with $\{\langle v_i, x_i \rangle : i = 1, \dots, n\}$, $s_i$ equal to the number of distinct variables occurring in $A_i$, and objective $g(\mathbf{x}) = \sum_{i=1}^r g_i(|\mathbf{x} \cap A_i|)$ (§4.1 Definition 4.1, p. 475; unary constraints via singletons in Remark 4.2, p. 475).
  - Theorem 4.5 (p. 476, cross-free convex in P via network flows), Remark 4.9 (p. 481, explicit assignment-sets input vs. intractable implicit recognition), Theorem 4.10 (p. 481, overlapping convex $|A_i| \le 2$ Boolean NP-hard), Theorem 4.11 (p. 481, laminar non-convex $|A_i| \le 3$ Boolean NP-hard), Proposition 4.12 (p. 482, $d > 3$ reduces to $d \le 3$ for $|A_i| \le 2$), Theorem 4.21 (p. 485, Boolean $|A_i| \le 2$ in P via Knuth-nestedness), and Example 4.22 (p. 485, 4 variables $\{x,y,z,w\}$ over $\{0,1,2\}$ with $A_1, \dots, A_4$ breaking Knuth-nestedness).
- **Exact verbatim open-problem wording (visually verified on `high`-res `page_image` of PDF pp. 28 and 32 = journal pp. 482 and 486):**
  - §4.4 (p. 482): *"The tractability of cross-free non-convex VCSPs with assignment-sets of size 2 over domains of size 3 (or larger, by Proposition 4.12) is left as an open problem."* — Exact verbatim match in `TARGET.md`.
  - §5 (p. 486): *"We have left open one special case, namely the tractability of cross-free non-convex VCSPs with assignment-sets of size at most 2 and domains of size at most 3. (Assignment-sets of size 3 make the problem intractable even for Boolean domains, and assignment-sets of size 2 over Boolean domains have been shown tractable.)"* — Exact verbatim match in `TARGET.md`.

---

## 2. Adversarial Mathematical Audit

Checked every lemma, gadget, reduction step, boundary case, and complexity claim in `PROOF.md`:

1. **Lemma 1 (Small-universe vs. pairwise-disjoint structure):**
   - For $N = |A| \ge 4$, distinct size-$2$ sets $A_i \neq A_j$ cannot contain each other, and $|A_i \cap A_j| = 1 \implies |A_i \cup A_j| = 3 < 4 \le |A|$, contradicting cross-freeness; hence distinct size-$2$ sets are pairwise disjoint (making the family laminar). Conversely, any size-$\le 2$ family with pairwise-disjoint distinct size-$2$ sets is laminar and hence cross-free.
   - Empty domains ($D_u = \emptyset \implies \mathrm{OPT} = \infty$), $n = 0$ ($\sum g_i(0)$), and nonempty $N \le 3$ ($\prod |D_u| \le 3$, direct $O(r)$ evaluation; indeed for $N \le 3$ every size-$\le 2$ family over $A$ is vacuously cross-free) are handled cleanly.
2. **Lemma 2 (Linear-time $O(r + N)$ normalization and fixed-point propagation):**
   - Direct port-ownership table checks cross-freeness and merges duplicate pairs coordinatewise in $O(r + N)$ time; empty sets, singletons, and same-variable pairs ($s_e = 1$, $|\mathbf{x} \cap e| = \mathbf{1}[x_u \in \{a, b\}]$) are absorbed into $(K, \{D'_u\}, h)$ without breaking the exact objective identity even when ports are deleted before or after finite unary updates.
   - Worklist propagation initializes with all surviving distinct-variable pairs $\mathcal{E}$, exhaustively handles both-inactive, one-inactive, and all $2^3 = 8$ infinity patterns for both-active pairs (eliminating Cases 1–3 and leaving Cases 4, 5, 6, 7, 8a, 8b). Each port is permanently deleted at most once (at most $N$ deletions, each re-enqueuing at most one surviving pair), so termination in $O(N)$ operations and the fixed-point invariant (all surviving pairs have both ports active, all $D'_u \neq \emptyset$) are airtight. Singleton surviving active domains $|D'_u| = 1$ also require no special casing in Lemma 3.
3. **Lemma 3 (Simple $U$-covering matching gadget reduction):**
   - Verified simplicity of $H$: variable vertices $V$ never share direct edges; every gadget $G_e$ uses fresh pairwise-disjoint internal vertices and connects only distinct variables ($u \neq v$), so even multiple disjoint port-pairs between the same variable pair $\{u, v\}$ produce zero parallel edges and zero self-loops.
   - Verified size bounds using $N_{\mathrm{uncov}} + 2 m \le N$ and $n \le N$: $|V(H)| \le n + \lfloor 3N/2 \rfloor \le \lfloor 5N/2 \rfloor$, $|O| \le \lfloor 3N/2 \rfloor$, $|E(H)| \le 2N$.
   - Verified all six gadget truth tables $W_e(y_u, y_v) = K_e + \min_{M_e} w(M_e) = y_u h_u + y_v h_v + g_e(y_u + y_v)$ algebraically across all $(y_u, y_v) \in \{0, 1\}^2$, including the critical non-monotone `OR` case ($c_2 < c_1$, where $w_e \in U_e$ being mandatory forces $(u, w_e)$ at $(1, 0)$) and the strictly concave Case 8b ($\Delta_e = c_0 + c_2 - 2 c_1 < 0$, where $K_e = 2 c_1 - c_2$ and $(p_e, q_e)$ of weight $\Delta_e < 0$ is selected iff $(y_u, y_v) = (0, 0)$).
   - Verified decoding inequality $\operatorname{cost}_{\mathcal{P}}(\mathbf{x}) \le K' + w(M)$ for arbitrary $U$-covering matchings $M$ (necessary since suboptimal $M$ may skip $(p_e, q_e)$ in Case 8b or pick $(u, u_e)$ in Case 8a) with equality when $M$ is optimal.
4. **Lemma 4 (Exact doubling reduction to MWPM):**
   - $\widetilde{H}$ is simple with even $|V(\widetilde{H})| = 2 |V(H)| \le 5N$ and $|E(\widetilde{H})| = 2 |E(H)| + |O| \le \lfloor 11N/2 \rfloor$.
   - Forward lifting ($M \mapsto M^{(1)} \cup M^{(2)} \cup \{(o^{(1)}, o^{(2)}) : o \notin V(M)\}$) and backward restriction ($\widetilde{M} \mapsto (M_1, M_2)$, noting cross-edges never touch $U^{(1)} \cup U^{(2)}$ and have weight $0$) prove $\mathrm{OPT}_{\mathrm{PM}}(\widetilde{H}) = 2\,\mathrm{OPT}_U(H)$ (including infeasibility and odd-$|U|$ empty-$O$ cases) and optimality of $M_1^*$. Works verbatim over signed rational costs $\mathbb{Q} \cup \{\infty\}$, strictly generalizing $\overline{\mathbb{Q}}_+$.
5. **Theorem 1, Theorem 2, and Section 7:**
   - Runtime $O(r + N^2 \log N)$ strongly polynomial arithmetic operations via Gabow (1990/2018) on $(\widetilde{n}, \widetilde{m}) = (O(N), O(N))$ is accurate.
   - Bit-complexity argument is sound: every edge weight in $\widetilde{H}$ is a small-integer linear combination of at most $3$ normalized entries from $h, g_e$, each a sum of at most $r$ input rationals; multiplying by a single common denominator $Q$ (bit-length $\le L$) yields integer weights of bit-length $O(L + \log r)$ (polynomial in input bit-length).
   - Theorem 2 dichotomy table matches Cooper & Živný Theorems 4.5, 4.10, 4.11, 4.21 verbatim.
   - Section 7.1 (Example 4.22: $|V(H)| = 16, |E(H)| = 16, K' = 41, w(M^*) = -40, \mathrm{OPT} = 1$) and Section 7.2 (Petersen 3-regular domain-3 instance: $\mathrm{OPT} = 44, 700/59049$ feasible, $|V(\widetilde{H})| = 80, |E(\widetilde{H})| = 108, w(\widetilde{M}^*) = -78$, exact 2-matching LP optimum $-86$ with integrality gap $8$ closed by two odd-$15$ blossom duals $z = 4$) are completely exact.
6. **Packaging & Hygiene:**
   - Clean YAML front-matter (`status: candidate`, `outcome: proved`, `owner: audit-2`), zero `## Literature Check`, zero pipeline/rate-limit telemetry leaks, balanced `$` (`TARGET.md`: `$$=4, $=96`; `PROOF.md`: `$$=26, $=1540`), explicit scope and non-claims (implicit recognition, $|A_i| = 3$, non-bipartite blossoms), and `0` `__pycache__`/`.pyc` files.

---

## 3. Verification Execution

- **Author `verify.py`** (`.venv/bin/python -B -W error -u targets/cooper-jair3598-crossfree-size2-poly/verify.py`, exit `0`):
  - `SUITE0 PASS`: AST audit clean
  - `SUITE1 PASS`: all 6 gadget families across 22 cost triples $\times$ 7 unary pairs (616 truth-table states exact)
  - `SUITE2 PASS`: Example 4.22 (6 profiles + full $\widetilde{H}$ DP) and 12 boundary/edge cases exact
  - `SUITE3 PASS`: `300/300` random cross-free non-convex instances exact (`finite=193`, `inf=107`, `full_H_tilde_DP=128`, `strictly_concave_pairs=194`)
  - `SUITE4 PASS`: Petersen 3-regular domain-3 ALL-6 instance exact (`bf=44` across `59,049` assignments, `feas=700`, $\widetilde{H}$ MWPM `-78` == blossom dual `-78` with 2 odd-15 blossoms $z=4$, 2-matching LP gap `8`)
  - `SUITE5 PASS`: all 4 negative/mutation controls caught expected failures
  - `ALL VERIFICATION SUITES PASSED`
- **External AST audit of `verify.py`:** `EXT_AST_IMPORTS=['__future__', 'ast', 'itertools', 'pathlib']`, `EXT_AST_BAD=[]`, `EXT_INT_OPS=[]` (zero float/complex/Decimal/Fraction/Div/FloorDiv/Pow/Mod/round/divmod/eval/exec/compile/`__import__`), `PYCACHE=[]`.
- **Independent zero-shared-code clean-room script (`/tmp/audit3_cooper_cleanroom.py`, exit `0`):**
  - `CR1_WIDE_GADGETS_DOUBLED_MWPM_OK checks=828`: Exhaustive doubled-graph $\widetilde{H}$ MWPM check via independent MRV recursive solver across 23 signed cost triples $\times$ 9 signed unary pairs $\times$ 4 states.
  - `CR2_RANDOM_SIGNED_FULL_DOUBLED_MWPM_OK trials=150 fin=141 inf=9`: Edge cases (including unconstrained $r=0$, $n=0$, empty domain, overlapping $N \le 3$, domain size 4, singleton active domain after propagation) plus 150 LCG-random signed-cost instances verified via full doubled-graph $\widetilde{H}$ MWPM, decoding optimal assignments from **both** copies $H^{(1)}$ and $H^{(2)}$.
  - `CR4_EX422_SEC71_FULL_32V_MWPM_OK opt=1 nH=16 K=41 mwpm_T=-80 x1=(2, 1, 0, 1)`: Full 32-vertex $\widetilde{H}$ exact MWPM check on Section 7.1's Example 4.22.
  - `CR3_PETERSEN_NX_MWPM_OK bf=44 feas=700 mwpm=-78` & `CR3_PETERSEN_HIGHS_LP_AND_MILP_OK lp_opt=-86.0 milp_opt=-78.0 gap=8.0`: Independent `networkx.min_weight_matching` and `scipy.optimize` HiGHS LP/MILP solvers on independently built $\widetilde{H}$ confirm exact MWPM `-78`, exact 2-matching LP optimum `-86`, and exact integrality gap `8`.

---

## 4. Minor Non-Blocking Notes

1. `TARGET.md` line 18 states `(final journal full version of Cooper & Živný CP 2011 and IJCAI 2011; no subsequent journal extension)`, whereas VoR §1.1 (p. 457) and References (p. 487) specify that the paper is the full version of **two CP 2011 conference papers** (`Cooper & Živný, 2011a, 2011c`, LNCS 6876, pp. 187–194 and 195–209), not IJCAI 2011. (Metadata citation slip only; zero mathematical or scope impact.)
2. `PROOF.md` Lemma 1 proof (line 26) lists ordered positive-integer tuples with $\sum d_u \le 3$ as `{(), (1), (2), (1, 1), (3), (2, 1), (1, 1, 1)}`, omitting the permutation `(1, 2)` (same product $2 \le 3$, harmless up to variable ordering). Also, if a degenerate input supplies $n \gg r, N$ empty domains $D_u = \emptyset$, detecting an empty domain takes $O(n)$ (linear in input size), whereas for standard nonempty domains $n \le N$ so $O(r + N^2 \log N)$ holds verbatim.
