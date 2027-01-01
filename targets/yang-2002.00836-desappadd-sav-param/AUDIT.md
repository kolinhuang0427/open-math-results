# Blind Adversarial Audit: `yang-2002.00836-desappadd-sav-param`

- **Verdict:** `PASS` (Pass 1: `MINOR_NITS`; Pass 2: `PASS`, 2027-01-01 UTC)
- **Audited files:** [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py)
- **Primary source verified:** Yongjie Yang, *"On the Complexity of Destructive Bribery in Approval-Based Multiwinner Voting"*, `arXiv:2002.00836v3` (18 Mar 2025; *ACM Transactions on Computation Theory*, Vol. 17, No. 4, pp. 1–39, 2025, `doi:10.1145/3749377`), `main-destructive-approval-bribery.tex` (definitions L195–275, `tab-results-summary` L281–374, footnote L619, `\hide` sketch L1409–1424, `thm-vdc-av-nph-r-3-k-1` L1450–1461, `thm-vdc-av-fpt-J` L1573–1593, §Conclusion L1810).

---

## 1. Executive Summary

All five open parameterized complexity questions posed in Yang (`arXiv:2002.00836v3`, §Conclusion, L1810) are **soundly, completely, and genuinely newly resolved** by [PROOF.md](PROOF.md), covering both fixed-constant and input-$r$ interpretations where relevant:

- **Theorem 1:** `DesAppAddBrib-SAV/NSAV` and `1-DesVoteAddChgBrib-SAV/NSAV` are `W[1]`-hard in $\ell$, $k$, and $\ell + k$, and `NP`-hard (`para-NP`-hard in $|J|$), even at $|J| = 1$.
- **Theorem 2:** `r-DesVoteAddChgBrib-SAV/NSAV` for every fixed $r \ge 2$ (and unbounded $r$) are `W[1]`-hard in $\ell$, $k$, and $\ell + k$, and `NP`-hard (`para-NP`-hard in $|J|$), even at $|J| = 1$.
- **Theorem 3.1 & 3.2:** `r-DesVoteDelChgBrib-AV` parameterized by $\ell$ is `W[2]`-hard (even at $k = 1$) when $r$ is part of the input, and `FPT` in $\ell + r$ (hence `FPT` in $\ell$ for every fixed constant $r \ge 0$).

All reductions, forward/reverse correctness arguments, `NSAV` perturbation bounds, and exact computations in [verify.py](verify.py) hold up under adversarial scrutiny. The single mathematical defect requiring a fix before promotion is **Nit 1**: three literal false intermediate inequalities in Theorem 1's polynomial-size analysis ([PROOF.md](PROOF.md), L76) that fail on asymmetric bipartite graphs with $\Delta_B > s$ (though the final asymptotic polynomial bounds $m', n' = O(n^4)$ and $q M_{\mathrm{num}} = O(n^3)$ remain completely valid).

---

## 2. Primary-Source Statement, Scope, and Novelty Check

1. **Verbatim open problem:** Verified directly against `arXiv:2002.00836v3` (`main-destructive-approval-bribery.tex`, L1810, and Table `tab-results-summary`, L281–374):
   > "Furthermore, for $\ell$ and $\abs{\discset}$, the parameterized complexity of {\pappadd{SAV}}, {\pappadd{NSAV}}, {\pvac{SAV}}, {\pvac{NSAV}} remains open, and the parameterized complexity of {\pvdc{AV}} for $\ell$ remains open."
2. **Exact model alignment:** Verified against `main-destructive-approval-bribery.tex` L195–275:
   - Election $(C, V)$ with multiset $V$ containing at least one nonempty vote (Remark, L272); additive committee scores for `AV`, `SAV`, `NSAV` (`tab-rules`, L202–220); co-winner semantics (all $k$-committees maximizing score).
   - `AppAdd` adds one candidate $c \in C \setminus v$ to $v \neq C$; `VoteAddChg` (resp. `VoteDelChg`) adds (resp. deletes) one or more candidates subject to Hamming distance $\le r$; emptying a vote via `VoteDelChg` is explicitly allowed in Yang's proofs (`thm-vdc-av-nph-r-3-k-1`, L1458; `thm-vdc-sav-nsav-nph-r-3-k-1`, L1495).
   - Both interpretations of $r$ (fixed constant as in Yang's theorem statements vs. part of the input as in the problem box at L265) are completely resolved.
3. **Transparency vs. commented-out `\hide{...}` sketch & footnote:** Verified `main-destructive-approval-bribery.tex` L1409–1424 (`\hide{...}` for `r-DesVoteAddChgBrib-SAV` at $r = 2$, missing the $-\kappa + 2$ offset, half-integer margin, correctness proof, $r > 2$, and `NSAV` dummy bound) and L619 (footnote claiming it is optimal not to add unapproved dummies, which Check 6 of [verify.py](verify.py) concretely refutes when $r \ge |D_{\mathrm{NSAV}}|$).
4. **Novelty check:** `arXiv:2002.00836v3` (18 Mar 2025) includes the *ACM ToCT* acknowledgement (L1818) and corresponds to the published *ACM ToCT* 2025 paper (`doi:10.1145/3749377`, OpenAlex `W3037796929`, 7 citers checked). OpenAlex citer sweeps and web searches confirm no subsequent resolution of any of these five parameterized complexity questions.
5. **Scope verdict:** Passes all novelty and scope criteria.

---

## 3. Theorem-by-Theorem Mathematical Audit

- **Lemma 0 (Additive-rule destruction criterion, L39–43):** Completely rigorous for `AV`, `SAV`, `NSAV` ($1 \le k \le |C|$), including ties.
- **Lemma 1 (Uniform `SAV`–`NSAV` perturbation bound, L47–51):** Completely rigorous. Since every election has at least one nonempty vote (Preliminaries, L30), $m' \ge 1$ and $n' \ge 1$; adding at most $B$ total candidates (whether from $C$ or from $D_{\mathrm{NSAV}}$) preserves $M - |v'| \ge n'(m')^2 > 0$ for every $v' \in V'$, yielding $0 \le \mathrm{sc}_{\mathrm{SAV}}(x; E^*) - \mathrm{sc}_{\mathrm{NSAV}}(x; E^*) \le 1/(m')^2$ uniformly across all $x \in C \cup D_{\mathrm{NSAV}}$.
- **Theorem 1 (`DesAppAddBrib-SAV/NSAV` and `1-DesVoteAddChgBrib-SAV/NSAV`, L55–128):**
  - Source hardness: `Balanced k-Biclique` on bipartite graphs is `NP`-complete (Garey & Johnson GT24) and `W[1]`-hard in $\kappa$ (Lin, *J. ACM* 65(5), 2018, `doi:10.1145/3212622`); bipartite complement gives exact equivalence with `Balanced Non-Edge Biclique`, and the bipartite double cover remark on loopless graphs is valid.
  - Trivial cases ($\kappa = 0$, $\kappa > \min(|A|, |B|)$, $\kappa = 1$, $E_H = \emptyset$) cleanly isolate $\kappa \ge 2$, $\min(|A|, |B|) \ge \kappa$, $\Delta_B \ge 1$, $s \ge 5$, $t_p \ge 4$, $M_{\mathrm{num}} \ge 6s^2 + 3s + 2 > 0$.
  - Initial `SAV` scores, dummy ceilings ($D_{\mathrm{pad}} < T - 1$; $D_0, D_p, D_a < T - 3$), and `NSAV` error bound $1/(m')^2 < 1/(4s(s+1))$ are algebraically exact.
  - Forward ($\Rightarrow$) and Reverse ($\Leftarrow$, Steps 1–5 including the exact $c_j$ cancellation identity $\frac{c_j - 1}{(s+1)(s+c_j)} + \frac{c_j(c_j - 1)}{s(s+1)(s+c_j)} = \frac{c_j - 1}{s(s+1)}$ and the pigeonhole bound $-(4s^2 - 3s - 1)/(4s^2(s+1)) \le -1/(2(s+1))$) are **100% rigorous** and hold for both `DesAppAddBrib` and `1-DesVoteAddChgBrib`.
  - See **Minor Nit 1** below regarding three false intermediate inequalities in the polynomial-size paragraph at L76.
- **Theorem 2 (`r-DesVoteAddChgBrib-SAV/NSAV` for all $r \ge 2$ and unbounded $r$, L132–186):**
  - Replicating a $d$-regular graph $G_0$ into $2\kappa^2$ disjoint copies preserves $\kappa$-cliques ($\kappa \ge 3$) and enforces $n \ge 6\kappa^2$, $m \ge 6\kappa^2 > \ell + 2$, and $m - d \ge 6\kappa^2 - 2 > \ell - \kappa + 3$.
  - Initial `SAV` scores, `NSAV` dummy set $|D_{\mathrm{NSAV}}| = n'(m')^2 + \ell r$ (polynomial for fixed $r$ and for unbounded $r$ via emitting $r = 2$), exact cancellation identity (4), dummy ceilings for $D$ and $D_{\mathrm{NSAV}}$, negative effect of $V'_1$ on $U \cup D$, integrality jump $d_{A'}(u) > \kappa - 7/4 \implies d_{A'}(u) \ge \kappa - 1$, and double-counting $\kappa(\kappa - 1) \le \sum_{u \in K} d_{A'}(u) \le 2|A'| \le 2\ell = \kappa(\kappa - 1)$ are **100% rigorous**.
- **Theorem 3.1 (`r-DesVoteDelChgBrib-AV`, unbounded $r$, `W[2]`-hard in $\ell$ at $k = 1$, L192–207):**
  - Reduction from `Set Cover` (`W[2]`-hard in $\kappa$); trivial cases clean; every vote nonempty; both forward and reverse directions (explicitly accounting for $t \ge 0$ modified $\{p\}$-votes and dummy $\{u\}$-votes) are **100% rigorous**.
- **Theorem 3.2 (`r-DesVoteDelChgBrib-AV`, fixed $r$, `FPT` in $\ell + r$, L209–230):**
  - Edge cases ($k = 0$, $|C \setminus J| < k$, $J' = \emptyset$, $s = 0$, $r = 0$), Claim reducing deletions to $J'$ with deficits $d(c) = \mathrm{sc}_{\mathrm{AV}}(c; E) - s + 1 \ge 1$, necessary budget bound $\sum_{c \in J'} d(c) \le \ell r \implies |J'| \le \ell r$, ILP formulation with at most $3^{|J'|} - 2^{|J'|} \le 3^{\ell r}$ variables and at most $1 + 2^{\ell r} + \ell r$ constraints, and Lenstra's theorem are **100% rigorous**.

---

## 4. Minor Nits (Fix Before Promotion)

1. **Nit 1 (Mathematical) — Three false intermediate inequalities in Theorem 1's polynomial-size analysis ([PROOF.md](PROOF.md), L76):**
   L76 states:
   > *"$n_{\mathrm{eq}} \le n(L + 4\kappa s n) \le 2nL = O(n^4)$, $t_p \le 2n + 4 = O(n)$, ..., and $q M_{\mathrm{num}} \le (n + 2s(s+1)) \cdot O(n) = O(n^3)$."*
   
   The inequalities $n(L + 4\kappa s n) \le 2nL$ and $t_p \le 2n + 4 = O(n)$ implicitly assume $n \le s$, which **fails** whenever $\Delta_B > s$. For a concrete counterexample, take the star $H$ with $|A| = |B| = 10$ where one $b_0 \in B$ is adjacent to all $10$ vertices of $A$ and the other $9$ vertices of $B$ are isolated, with $\kappa = 2$: then $\Delta = 1$, $\Delta_B = 10$, $s = 5$, $L = 200$, and
   - $n_{\mathrm{eq}} = 200 + 9(200 + 400) = 5{,}600 > 4{,}000 = 2nL$;
   - $t_p = \lceil 5600 / 200 \rceil + 3 = 31 > 24 = 2n + 4$.
   
   Likewise, in $q M_{\mathrm{num}} = (2qs(s+1)) \cdot \frac{M_{\mathrm{num}}}{2s(s+1)}$, the second factor is bounded by $T = |A|/s + t_p = O(n^2 / s)$, not $O(n)$.
   
   **Clean fix (all final asymptotic bounds remain unchanged):**
   - $n_{\mathrm{eq}} \le n(L + 4\kappa s n) = O(n^4)$ (since $\kappa \le n$ and $s \le 2n + 1$, giving $L = O(n^3)$ and $4\kappa s n = O(n^3)$);
   - $t_p = \lceil n_{\mathrm{eq}} / L \rceil + 3 \le n + \lceil n^2 / s \rceil + 3 = O(n^2 / s)$;
   - $|D_p| = t_p(L - 1) < |V_p| = t_p L \le n_{\mathrm{eq}} + 4L = O(n^4)$;
   - $q M_{\mathrm{num}} = (2qs(s+1)) \cdot \frac{M_{\mathrm{num}}}{2s(s+1)} \le (n + 2s(s+1)) \cdot T = (n + 2s(s+1)) \cdot O(n^2 / s) = O(n^3 / s + n^2 s) = O(n^3)$.
   (Also $s = \max(\Delta + 1, 2\kappa + 1) \le 2n + 1$ is slightly tighter than $3n + 1$.)
2. **Nit 2 (Minor citation precision) — Table line range ([PROOF.md](PROOF.md), L3):**
   In `arXiv:2002.00836v3` (`main-destructive-approval-bribery.tex`), Table `tab-results-summary` spans L281–374 (rows L292–370), rather than L290–367.

---

## 5. Computational Verification Summary

1. **Reference verifier ([verify.py](verify.py)):** Executed verbatim under `.venv/bin/python -B -W error -u` (with `signal.alarm(30)`) for both `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2` (exit code `0`, `< 2s`):
   - `[PASS] AST self-audit (zero float/complex literals, zero '/', zero float() calls)`
   - `[PASS] Check 1 (Lemma 0): 480 exact committee-enumeration checks + tie cases`
   - `[PASS] Check 2 (Theorem 1): 7 Balanced-Biclique instances verified (exact SAV/NSAV scores, c_j identity, Pigeonhole cheats, exhaustive kappa=2 V_A search)`
   - `[PASS] Check 3 (Theorem 2): 6 regular-graph instances verified (incl. full 2*kappa^2 replication, exact cancellation, literal NSAV, exhaustive |A'|<=3 NO checks)`
   - `[PASS] Check 4 (Theorem 3.1): 6 Set Cover instances brute-force verified (incl. deleting p)`
   - `[PASS] Check 5 (Theorem 3.2): 18 random + 4 edge-case instances matched unrestricted brute force`
   - `[PASS] Check 6 (NSAV unbounded-r caveat): 1 edit adding all 1474251 dummies to V_1 makes all 10 vertices beat p on triangle-free Petersen (dp=-1474251/1474252 vs du=-491417/88465860)`
   - `ALL CHECKS PASSED (zero-float exact arithmetic)`
2. **Independent adversarial checks:**
   - Confirmed the star instance ($|A| = |B| = 10, \Delta = 1, \Delta_B = 10, \kappa = 2$) gives $n_{\mathrm{eq}} = 5{,}600 > 2nL$ and $t_p = 31 > 2n + 4$ (refuting L76's intermediate bounds) while preserving all Theorem 1 score equations and dummy ceilings exactly.
   - Executed 150 fresh random instances ($m \in \{2..5\}, |V| \in \{1..5\}, k \in \{0..m\}, \ell \in \{0..3\}, r \in \{0..4\}$, including empty and duplicate votes) comparing Theorem 3.2's reduced ILP against unrestricted brute force: **150/150** exact matches.
3. **Markdown hygiene on [PROOF.md](PROOF.md):** zero absolute file-URI links, zero internal identifiers, balanced display-math (`44`) and inline-math (`1642`) delimiters, and all relative links resolve cleanly.

---

## 6. Pass-2 Verification Addendum (`2027-01-01 UTC` — Verdict: `PASS`)

- **Targeted diff check on [PROOF.md](PROOF.md):** Verified the exact `+2/-2` diff (`verify.py` completely untouched):
  1. **Nit 1 resolved (L76):** Replaced the three false intermediate inequalities with the exact bounds $s \le 2n + 1$, $n_{\mathrm{eq}} \le n(L + 4\kappa s n) = O(n^4)$, $t_p = \lceil n_{\mathrm{eq}}/L \rceil + 3 \le n + \lceil n^2/s \rceil + 3 = O(n^2/s)$, $|D_p| = t_p(L - 1) < |V_p| = t_p L \le n_{\mathrm{eq}} + 4L = O(n^4)$, and $q M_{\mathrm{num}} = 2qs(s+1) \cdot \frac{M_{\mathrm{num}}}{2s(s+1)} \le (n + 2s(s+1)) \cdot T = O(n^3/s + n^2 s) = O(n^3)$, verified valid across the entire range $5 \le s \le 2n + 1$.
  2. **Nit 2 resolved (L3):** Updated table line citation to `L281–374, rows L292–370`.
- **Hygiene of [PROOF.md](PROOF.md):** zero absolute file-URI links, zero internal identifiers, balanced display-math (`44`) and inline-math (`1650`) delimiters, and all relative links resolve cleanly.
- **Final Pass-2 Verdict:** **`PASS`** (zero open blocking or minor defects).
