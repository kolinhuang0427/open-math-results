# Gate 1 Independent Verification — `rothe-cjtcs2000.001-dd-seq-approx-theta2p`

**Verdict: PASS** (zero blocking defects; 2 minor non-blocking nits noted below)

## 1. Files, Local Dedup & Primary Source

- Directory contains `TARGET.md` (55 lines), `PROOF.md` (162 lines), `verify.py` (541 lines), and `notes/novelty-gate2-watch-1.md`; no `CONTESTED.md`.
- Distinct open problem (`r > 1`, rational) from sibling `rothe-cjtcs2000.001-dd-seq-exact-color` (`r = 1`); no duplicate elsewhere in `targets/`, `INDEX.md`, or `RESULTS.md`.
- Primary source: `cj00-01.pdf` (`18` PDF pp., numbered pp. 1–16 + `i–ii` front matter, `doi:10.4086/cjtcs.2000.001`, OA research license). Numbered p. 14 / PDF p. 16 matches `TARGET.md` and `PROOF.md` verbatim:
  *"What about the recognition problem for approximating $\chi(G)$ within a fixed factor $r \geq 1$ ($r$ rational) of optimal?"*
- Scope explicitly restricted to `DD-SEQ` (decreasing-degree sequential coloring) with existential nondeterministic tie-breaking for all fixed rational $r = p/q > 1$.

## 2. Line-by-Line Proof Audit

- **Section 3.1 (Membership $\in \mathrm{P}^{\mathrm{NP}}_{\parallel}$):** Sound. $2n$ parallel $\mathrm{NP}$ queries recover exact $\chi(G)$ and $\mathrm{dd}(G)$; accept iff $q \cdot \mathrm{dd}(G) \le p \cdot \chi(G)$. Empty graph handled.
- **Lemma 1 (Forbidden-set isomorphism & greediness):** Sound. Order isomorphism $(\mathbb{Z}_{\ge 1}, <) \cong (\mathbb{Z}_{\ge 1} \setminus F, <)$ gives $\mathrm{SEQ}_F(G, \pi)(v) = f_{\mathrm{SEQ}(G, \pi)(v)}$, contiguous color intervals $\{1, \dots, |\mathrm{SEQ}(G, \pi)|\}$ / $\{m+1, \dots, m+|\mathrm{SEQ}(G, \pi)|\}$, and $|\mathrm{SEQ}_F(G, \pi)| \ge \mathrm{dd}(G)$ for $\pi \in \mathrm{DD}(G)$. Disjoint-union identities for $\chi$ and $\mathrm{dd}$ are exact.
- **Lemma 2 (Degree-separated join $G_1 \triangleright G_2$):** Sound. With $G_1, G_2$ nonempty non-isolated and $\ell = \max(0, |V(G_1)| + \Delta(G_2) + 1 - |V(G_2)|)$, every $u \in V(G_1)$ has degree $\ge |V(G_1)| + \Delta(G_2) + 2 > |V(G_1)| + \Delta(G_2) \ge \deg(v) \ge |V(G_1)| + 1 \ge 2 > 1 = \deg(\text{leaf})$. Constant degree shifts preserve $\mathrm{DD}(G_1)$ and $\mathrm{DD}(G_2)$; Lemma 1(2)–(3) gives exact $\mathrm{dd}(G_1 \triangleright G_2) = \mathrm{dd}(G_1) + \mathrm{dd}(G_2)$ and $\chi(G_1 \triangleright G_2) = \chi(G_1) + \chi(G_2)$. Right-to-left parenthesization across any fixed constant number of operands stays polynomial-size.
- **Lemma 3 & Corollary 4 (Exact $3/2$-amplifier $D_3(G)$ and $D_3^{\circ k}(G)$):** Sound (zero slack).
  - Core $V(G) \times \{1, 2, 3\} \times \{a, b\}$, internal copies $G_{i, c} \cong G$, cross-edges for $i \neq j$ and $c \neq c'$, and $L_i - 2n \ge 2$ pendant leaves per core vertex ($L_3 = 2n + 2$, $L_2 = L_3 + \Delta + 1$, $L_1 = L_2 + \Delta + 1$). Every core vertex has exact degree $L_i + \deg_G(u)$, yielding strict layer separation $1 > 2 > 3 > \text{leaves}$ and $|V(D_3(G))| = O(n^2)$.
  - $\chi(D_3(G)) = 2\chi(G)$ via induced $G_{1, a} \cup G_{2, b} \cong G \oplus G$ and 2-column coloring (leaves take colors in $\{1, 2\}$ since $2\chi(G) \ge 4$).
  - $\mathrm{dd}(D_3(G)) \ge 3\,\mathrm{dd}(G)$: under any $\pi \in \mathrm{DD}(D_3(G))$, Layer 1 yields $U_1 = \{1, \dots, a_1\}$, $V_1 = \{1, \dots, b_1\}$ ($a_1, b_1 \ge d$); Layer 2 sees only the opposite column of Layer 1, giving $U_2 = \{b_1+1, \dots, b_1+a_2\}$ and $V_2 = \{a_1+1, \dots, a_1+b_2\}$ ($a_2, b_2 \ge d$); WLOG $a_1 \le b_1$, so $a_1 + 1 \le b_1 + 1$ merges $F_B = V_1 \cup V_2$ into the gap-free interval $\{1, \dots, \max(b_1, a_1 + b_2)\}$ of size $\ge a_1 + b_2 \ge 2d$; Layer 3's $G_{3, a}$ avoids $F_B$, so $|F_B \cup U_3| = |F_B| + |U_3| \ge 3d$.
  - $\mathrm{dd}(D_3(G)) \le 3\,\mathrm{dd}(G)$ via paired interleaving $\sigma_i = ((u_1, i, a), (u_1, i, b), \dots, (u_n, i, a), (u_n, i, b))$ for optimal $\pi^* \in \mathrm{DD}(G)$ (leaves take colors in $\{1, 2\}$ since $3d \ge 6$).
  - Fixed $k$-fold iteration $D_3^{\circ k}(G)$ runs in polynomial time with size $|V(G)|^{O(2^k)}$, $\chi = 2^k \chi(G)$, and $\mathrm{dd} = 3^k \mathrm{dd}(G)$.
- **Lemma 5 (Forced crown gadget $C_s^{\mathrm{forc}} \triangleright G_0$):** Sound for all $s \ge 3$ and nonempty non-isolated $G_0$. Degree tiers $M_0 + s > \dots > M_0 + 1 > M_0 \ge \deg(v) \ge 2s + 1 > 1$ force $\{a_i, b_i\}$ in pairs in order $i = 1, \dots, s$ (each receiving color $i$ because $\{a_i, b_i\}$ is a non-edge and both see colors $\{1, \dots, i-1\}$), followed by $G_0$ avoiding $\{1, \dots, s\}$. Exact $\chi = \chi(G_0) + 2$ and $\mathrm{dd} = \mathrm{dd}(G_0) + s$.
- **Section 3.2 (Diophantine matching & reduction):** Sound.
  - Constants $k \ge 1$ minimal with $q \cdot 3^k \ge p \cdot 2^k$, $M = 3^k - 2^k \ge 1$, $a = p - q \ge 1$, $b = q \cdot 3^k - p \cdot 2^k \ge 0$, $s = \lfloor 2p/q \rfloor + 1 \ge 3$ satisfy $a \cdot 2^k + b = qM$, $a \cdot 3^k + b = pM$, and $2p < qs \le 2p + q$.
  - $B_0^{\mathrm{eq}}$ is always non-isolated (even for $d = 1$) because leaf-equalization adds $\Delta(B_0) - \deg(v)$ leaves ($\Delta(B_0) \ge 2$), giving $\chi = \mathrm{dd} = X \ge 3$. Likewise $A_0^{\mathrm{good}}$ has $\chi = \mathrm{dd} = qMY + 2$ ($Y \ge 3$).
  - Case $t$ even ($Y = X$): $\chi(H) = qMX + 2$, $\mathrm{dd}(H) = pMX + s$, and $q\,\mathrm{dd}(H) = pqMX + qs > pqMX + 2p = p\,\chi(H)$.
  - Case $t$ odd ($Y = X + 1$): $\chi(H) = qM(X + 1) + 2$; both $q(qMY + 2) < p(qMY + 2)$ and $q(pMX + s) \le pqMX + 2p + q \le pqMX + pqM + 2p = p\,\chi(H)$ (using $p \ge 2, M \ge 1 \implies q \le pqM$).
  - Inherits monotone 3-CNF tuple (Wagner's Lemma) and 6-vertex-per-clause `3-SAT → 3-COLOR` gadget $F_i$ from verified sibling `rothe-cjtcs2000.001-dd-seq-exact-color` (Gate 1 PASS, `#1055`).

## 3. Clean-Room Zero-Float Verification

Wrote and ran independent verifier `scratch/check_rothe00_approx.py` **before** reading `verify.py` (`.venv/bin/python -B -W error -u`, exit `0`):
- `LEMMA1_OK`: order isomorphism, contiguous intervals, and forbidden-set counts across all permutations of a 4-vertex graph and 4 forbidden sets.
- `LEMMA2_AND_LEMMA5_OK`: exact $\chi$ and exact $\mathrm{dd}$ (via full DD-tier permutation enumeration with leaf collapse) on `ordered_join` (`K_2, P_3, C_4, C_3`) and `build_crown_forc` for `s = 3, 4, 5` with exact degree-tier checks.
- `LEMMA3_D3_OK min=6 max=9`: exact $\chi(D_3(K_2)) = 4$ and exact $\mathrm{dd}(D_3(K_2)) = 6$ over all `13,824` DD-orderings; randomized DD-orderings + optimal interleaving on `P_3, K_3, C_4`; exhaustive interval-algebra verification on $[1..5]^4$; and `400` random DD interleavings of `D_3(C_3)` (`min = 6 = 3·dd(C_3)`, `max = 9`).
- `DIOPHANTINE_AND_PARITY_OK ratios=11`: exact Diophantine identities, bounds, and acceptance iff $t$ odd across `11` ratios (`3/2` through `101/100`, `11/2`, `17/5`), `d = 1..3`, and all `t = 0..2d`.
- `CLEANROOM_ROTHE00_APPROX_ALL_OK`.

## 4. Audit of Finder's `verify.py`

- AST check: `lines=541`, `imports=['ast', 'itertools', 'math', 'pathlib', 'random']`, `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`.
- Executed `.venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-dd-seq-approx-theta2p/verify.py` (exit `0`):
  `AST_CLEAN_OK`, `LEMMA1_FORB_ISOMORPHISM_OK`, `LEMMA2_ORDERED_JOIN_OK`, `LEMMA3_D3_AMPLIFIER_OK bases=4 asym_p6=64 intervals=d2..5`, `LEMMA5_CROWN_AND_D3_ITER2_OK s=3..5 d3_iter2_dd=18`, `RATIONAL_RATIOS_OK count=9 e2e_3_2_t=0..2`, `ALL_CHECKS_PASSED`.
- Read in full (lines 1–541); matches `PROOF.md`.

## 5. Non-Blocking Nits

1. **`PROOF.md:128`:** Leaf-equalization sentence says *"every $v \in V(G)$ has equal degree $\Delta(G) \ge 2$"* under hypothesis $\Delta(G) \ge 1$; if $\Delta(G) = 1$, $G$ is a union of $K_2$'s (no leaves added, still $\chi = \mathrm{dd} = 2$). All invocations in §3.2 have $\Delta(G) \ge 2$.
2. **`verify.py:372–373`:** Minor unused variables `pi_bad`, `pi_worse` (superseded by `P_6`).

## 6. Residuals

- Gate 2 (`watch-1`, `#1083`) **PASS**; Gate 3 residuals carried from `notes/novelty-gate2-watch-1.md` (variant-title OA/S2 re-check + GRRW'10 Ch. 7 paywalled book check).
