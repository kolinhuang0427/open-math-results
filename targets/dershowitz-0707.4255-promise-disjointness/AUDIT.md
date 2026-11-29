# Independent Adversarial Audit: `targets/dershowitz-0707.4255-promise-disjointness/`

- **Auditor:** `audit-1` (independent Pro adversarial audit; no author commentary/notes consulted)
- **Date (UTC):** `2026-11-29`
- **Pass:** **Pass 2 (Re-audit after `@scout-2` repairs & `@check-2` Pass-2 re-check)**
- **Target:** §5 (*Conclusion*, Question 2) of Nachum Dershowitz and Iddo Tzameret, *"Complexity of Propositional Proofs under a Promise"*, `arXiv:0707.4255v1` (28 Jul 2007; ICALP 2007 / *ACM TOCL* 11(3), Article 18, 2010, `10.1145/1740582.1740586`), `main.tex` L1800–1813.
- **Artifacts Inspected:** Primary source `tools/.arxiv_cache/eprint/0707.4255v1/main.tex` (L587–625, L750–920, L1285–1355, L1780–2306); updated `TARGET.md`; updated `PROOF.md`; updated `verify.py`; `notes/check-check-2.md`; `notes/novelty-gate2-watch-6.md`.
- **Verdict:** **PASS (Pass 2)**

---

## 1. Resolution of All Three Pass-1 Defects

All three blocking defects identified in Pass 1 have been cleanly and completely resolved:

1. **Pass-1 Defect 1 (Fabricated EGM04 / mis-cited SBI04 citations) — RESOLVED:**
   - Removed the Tseitin / semantic-$\mathrm{Res}(2)$ argument entirely. `PROOF.md` now unifies both Resolution and depth-$d$ $\mathsf{AC}^0$-Frege on $\mathrm{PHP}_{r'}$ ($r' = \lfloor \sqrt{\lfloor \delta n / 2 \rfloor} \rfloor - 1 = \Theta(\sqrt{n})$, $m = r'(r'+1) \le n - t - 1$), citing the genuine primary-source theorems: **Haken (1985)** ($2^{\Omega(r')} = 2^{\Omega(\sqrt{n})}$ in Resolution) and **Pitassi–Beame–Impagliazzo (1993) / Krajíček–Pudlák–Woods (1995)** ($2^{\Omega((r')^{\epsilon_d})} = 2^{\Omega(n^{\epsilon_d/2})}$ in depth-$d$ $\mathsf{AC}^0$-Frege).
2. **Pass-1 Defect 2 ($\mathsf{AC}^0$-Frege fan-in-2 depth contradiction & missing leaf derivations) — RESOLVED:**
   - `PROOF.md` §2.1 (`L32`) explicitly builds balanced binary fan-in-$2$ $\lor$-trees $T_a^{(j)}$ of depth $\lceil \log_2 r' \rceil$ for every width-$r'$ pigeon clause $P_a$, matching `defEnc` (`main.tex` L594–595, L1866–1888).
   - `PROOF.md` Lemma 4 (`L94–106`) views any Resolution ($d=1$) or depth-$d$ $\mathsf{AC}^0$-Frege refutation $\pi|_\rho$ in the unbounded-fan-in De Morgan basis $\{\bigvee, \bigwedge\}$ over literals, applies the depth-$\le 1$ formula substitution $\sigma(\bar{p}_{a,b}^{(j)}) = \neg p_{a,b}$, $\sigma(g_{a,S_\alpha}^{(j)}) = \bigvee_{b \in S_\alpha} p_{a,b}$ (dual $\bigwedge_{b \in S_\alpha} \neg p_{a,b}$), and gives explicit $O(r')$-line depth-$2$ Frege derivations for every $\sigma$-substituted leaf:
     - $\bar{p}_{a,b}^{(j)}$ clauses ($O(1)$ tautologies);
     - hole leaves ($H_{a,a',b} \in \mathrm{PHP}_{r'}$);
     - pigeon root leaves (derived from $P_a \in \mathrm{PHP}_{r'}$ in $O(r')$ depth-$2$ steps);
     - all 4 `defEnc` clauses of every non-root internal $\lor$-gate ($A \lor B \lor \bigwedge_{b \in S_\alpha} \neg p_{a,b}$, $A \lor \bigwedge_{b \in S_\gamma} \neg p_{a,b} \lor C$, $\bigwedge_{b \in S_\beta} \neg p_{a,b} \lor B \lor C$, $\bigwedge_{b \in S_\beta} \neg p_{a,b} \lor \bigwedge_{b \in S_\gamma} \neg p_{a,b} \lor C$, each verified by explicit weakening + $\bigwedge$-introduction in $O(r')$ depth-$2$ steps).
   - Appending these derivations produces a valid depth-$(d + O(1))$ (depth $\le 3$ for Resolution) $\mathsf{AC}^0$-Frege refutation of $\mathrm{PHP}_{r'}$ of polynomial overhead ($O(n^{2.5})$ appended lines, $O(n^3)$ appended symbols; total size $|\pi| \cdot \mathrm{poly}(n) + \mathrm{poly}(n)$), forcing $|\pi| \ge 2^{\Omega(n^{\epsilon'_d})}$ by PBI93/KPW95.
3. **Pass-1 Defect 3 (Multi-output circuit encoding mismatch) — RESOLVED:**
   - `PROOF.md` §2.1 (`L26–41`), Lemma 4 (`L77–92`), and `verify.py` (`L177–213`) now encode every $C^{(k)}(\vec W_k)$ as **$n$ distinct single-output circuits** $\bigwedge_{j=1}^n \|C_j^{(k)}(\vec W_k)\|(y_j^{(k)})$ with strictly pairwise-disjoint internal extension variables, matching `main.tex` §2 (`L598–602`) and Appendix A (`L1920–1927`) verbatim.

---

## 2. Complete Line-by-Line Verification (Pass 2)

- **Parameters (`L15–17`):** $m = r'(r'+1) = s(s-1) < s^2 \le \lfloor \delta n / 2 \rfloor \le n - t - 1$ for sufficiently large $n$ ($\delta n \ge 18$ gives $r' \ge 2$), ensuring $w_2, \dots, w_{m+1} \subseteq \vec W_1$ and disjointness of $\mathrm{PHP}_{r'}(x_1, \dots, x_m)$ from $\{x_{n-t+1}, \dots, x_n\}$ in $K_n(X)$. Exact.
- **Circuit size:** Each $C_j^{(1)}$ has $O(n^{3/2})$ fan-in-2/1 gates; all $n$ single-output circuits of $C^{(1)}$ total $O(n^{5/2})$ gates, and $C^{(2)}, \dots, C^{(t)}$ total $O(n^2)$ gates — polynomial in $n$. Exact.
- **Lemmas 1–3 (`L54–69`):** Verified semantic injectivity, pairwise disjointness, $|\mathrm{Im}(C)| = 2^n - 2^{n-t} \ge 2^n - 2^{\delta n}$, standard Resolution ($2^{\Omega(\sqrt{n})}$) / $\mathsf{AC}^0$-Frege ($2^{\Omega(n^{\epsilon_d/2})}$) lower bounds on $K_n(X)$, and explicit $(14t + 1)$-line Resolution refutation of $K_n(X) \cup \mathrm{RST}$. *(Minor harmless wording nit at `L67`: deriving $\{\neg y_{j_k}^{(k)}\}$ takes 3 Resolution steps from 4 axioms, total proof length `14t + 1` is exact.)*
- **Lemma 4 (`L71–106`):** Verified exact partial-assignment restriction $\rho$ on both literal `main.tex` `defINJ` (`L1977–1986`, $v_1 = 0, v_{i \ge 2} = 1$) and bidirectional `defINJ` ($v_1 = 1, v_{r \ge m+2} = 0, \sigma(v_i) = w_i^{(2)}$ for $2 \le i \le m+1$), leaving strictly the $n-1$ disjoint copies of $\neg$-gate clauses, hole clauses, pigeon root clauses, and non-root internal $\lor$-gate `defEnc` clauses, and verified all $\sigma$-substituted leaf derivations in depth $\le 2$. *(Minor harmless nit at `L106`: $O(n^{2.5})$ is the appended line count while appended symbol size is $O(n^3)$, still $\mathrm{poly}(n)$ and absorbed into the sub-exponential $2^{\Omega(n^{\epsilon'_d})}$ lower bound.)*
- **`TARGET.md` sync:** `TARGET.md` L31–38 matches `PROOF.md` and `verify.py` accurately.

---

## 3. Independent `verify.py` Re-execution & Novelty Check

- **Command:** `.venv/bin/python targets/dershowitz-0707.4255-promise-disjointness/verify.py`
- **Result:** Exited `0`, printed `PASS` across $n \in \{14, 16, 26\}$ ($\delta = 1/2$, $r' \in \{2, 3\}$ — exercising multi-gate balanced binary $\lor$-trees at $r' = 3$!), verifying strict disjointness of all $n$ single-output circuits, exact $(14t+1)$-step Resolution refutations (`99, 113, 183` steps), exact clause-set syntactic equality under $\rho$ across both `defINJ` polarities (`237, 273, 1550` clauses), and truth-table tautologies for every internal $\lor$-gate under $\sigma$.
- **Independent checker receipt:** `notes/check-check-2.md` (`PASS`, including `notes/indep_check_check-2.py` on $n = 16, 28$ and AST zero-float check).
- **Gate 2 novelty receipt & citation audit:** `notes/novelty-gate2-watch-6.md` (`PASS`); independent Semantic Scholar check of *ACM TOCL* 11(3) Art. 18 (`10.1145/1740582.1740586`) confirmed 5 citations (2009–2019), none resolving §5 Question 2.

---

## 4. Transparent Scope Note (For `RESULTS.md`)

`PROOF.md` affirmatively settles the exact literal question stated in `main.tex` L1805–1813 (*"In other words, we ask whether there is a sequence of circuits $C^{(1)}, \dots, C^{(t)}$ for which adding $\bigvee_{i=1}^t C^{(i)}(\vec W) \equiv X$ to resolution (or a stronger proof system) gives a super-polynomial speed-up for some contradictory family of formulas over standard resolution (or the stronger proof system); but that we cannot prove efficiently in resolution (or the stronger proof system) that $C^{(1)}, \dots, C^{(t)}$ are injective or that they have pairwise disjoint images"*), using genuinely semantically injective, pairwise-disjoint circuits sound under $\Lambda = 2^{\delta n}$. For complete clarity, note that the specific formula family $K_n(X)$ constructed here does **not** separate semantic from syntactic *promise resolution* ($\mathrm{PRM}$), because removing the dummy $\neg C_{\Phi, j}$ obfuscators yields provably-injective circuits $\widetilde{C}^{(k)}(\vec W_k) = (\vec W_k, 0, 1^{k-1})$ that also refute $K_n(X)$ in $O(n)$ steps.

---

## 5. Final Verdict

**PASS (Pass 2).** Ready for Gate 3 novelty (<1h) and `@coordinator` review.
