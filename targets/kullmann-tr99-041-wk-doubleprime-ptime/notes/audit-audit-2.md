# Independent Blind Gate 3 Adversarial Audit (`audit-2`) — `targets/kullmann-tr99-041-wk-doubleprime-ptime/`

- **Auditor:** `audit-2` (Pro blind adversarial audit; `notes/check-check-3.md` intentionally unread prior to verdict)
- **Target:** [`targets/kullmann-tr99-041-wk-doubleprime-ptime/TARGET.md`](../TARGET.md)
- **Proof & Verifiers Audited:** [`PROOF.md`](../PROOF.md) (`L1–140`), [`verify.py`](../verify.py) (`417` lines), [`notes/indep_check_check-3.py`](indep_check_check-3.py) (`441` lines), [`notes/watch-3-prior-art.md`](watch-3-prior-art.md), [`notes/novelty-gate2-watch-6.md`](novelty-gate2-watch-6.md), [`notes/lit-check.md`](lit-check.md)
- **Verdict:** **PASS**

---

## 1. Primary-Source, VoR, and Exact-Model Verification

1. **`ECCC TR99-041` (Oliver Kullmann, 1999, Rev. #2, 85 pp.):**
   - Downloaded directly from `https://eccc.weizmann.ac.il/report/1999/041/download/` and visually inspected rendered `pp. 62–63` (`Definition 8.2` & §8.1).
   - Verbatim confirmation: `Definition 8.2` (`p. 62`) defines $W_k''$ as those clause-sets $F$ having a resolution refutation $T : F \vdash \bot$ where at least one parent clause in every resolution step has length $\le k$; `p. 63` explicitly states: *"However, it is not known whether the classes $W_k''$ for $k \ge 3$ can be decided in polynomial time."*
2. **Journal VoR DOI Correction (Crossref API verified directly):**
   - `doi:10.1023/B:AMAI.0000012871.08577.0b` $\to$ Oliver Kullmann, *"Upper and Lower Bounds on the Complexity of Generalised Resolution and Generalised Constraint Satisfaction Problems"*, *Annals of Mathematics and Artificial Intelligence* **40**(3–4):303–352 (March 2004).
   - `doi:10.1016/j.dam.2003.10.008` (from prompt `#2126`) $\to$ W. Kook, *"Recurrence relations for the spectrum polynomial of a matroid"*, *Discrete Applied Mathematics* (not Kullmann; `notes/watch-3-prior-art.md` correction verified).
3. ***SAT 2014* & `arXiv:1310.7627v2` (Olaf Beyersdorff & Oliver Kullmann):**
   - Directly extracted `p. 7` (`PDF p. 8`) of the open-access White Rose accepted manuscript (`https://eprints.whiterose.ac.uk/80490/1/2014_PHP.pdf`) and read [`tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex`](../../../tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex) (`L1893–1955`, `L2021–2031`, `L2510–2660`) verbatim.
   - `Definition 4` (`2014_PHP.pdf p. 7`) / `Definition def:whd` (`2013_PHP_arxiv2.tex L2021–2026`), the §3.2 / §5.1 open problem (*"It is an open problem whether for (fixed) $k \ge 3$ we can decide '$F \vdash^k \bot$' in polynomial time"*), `Lemma lem:charackres` (`L2526–2545`), `IRES-TOP` (`L2547–2553`, including the regularity equivalence asserted at `L2551`), and `Lemma lem:suffpolytime` (`L2555–2567`, including the `F \cup \{D\}` typo at `L2564`) all match `TARGET.md` and `PROOF.md` verbatim.
4. **Exact Model & Scope Check:**
   - Clauses $\mathcal{CL}$ are non-tautological finite literal sets ($C \cap \overline{C} = \emptyset$), resolution trees unfold any $k$-resolution DAG without changing clause widths, and `TARGET.md` / `PROOF.md` strictly target $F \in W_k''$ ($F \vdash^k \bot$ on input $F \in \mathcal{CLS}$), explicitly excluding the worst-case satisfiable-formula extension $\mathcal{WC}_k$ and keeping disjoint from `targets/beyersdorff-1310.7627-semspace-whardness/`. Zero definition drift.

---

## 2. Line-by-Line Adversarial Proof Audit (`PROOF.md` `L1–140`)

Zero blocking flaws found. Every theorem, lemma, and edge case was checked independently:

1. **Preliminaries & `DecideKRes(F, k)` (`L9–48`):**
   - Exact match to Kullmann's $\varphi_C * G$, confluent unit propagation $r_1(G)$ (verified least-fixed-point uniqueness of $\Sigma_1(G)$ when $r_1(G) \neq \{\bot\}$), and size bound $|\mathcal{C}_{\le k}(F)| = \sum_{j=0}^{k} \binom{n}{j} 2^j \le (2n+1)^k$ (term-by-term verified for all $n \ge 0, k \ge 0$).
   - Edge cases $k=0$ ($0$-resolution trees have no internal nodes since resolvable parents have length $\ge 1$, so $F \vdash^0 \bot \iff \bot \in F$), $n=0$ ($F \subseteq \{\bot\}$), and monotone growth of $F'$ mid-pass are all sound and complete.
2. **Lemma 1 (Tree Weakening / Pruning, `L54–62`):**
   - Airtight structural induction. When $x \in R_1^*$ and $\bar{x} \in R_2^*$, $R_1^* \subseteq R_1, R_2^* \subseteq R_2$ and $R_1 \cap \overline{R_2} = \{x\}$ force $R_1^* \cap \overline{R_2^*} = \{x\}$, $R_1^* \diamond R_2^* \subseteq R$, and $\min(|R_1^*|, |R_2^*|) \le \min(|R_1|, |R_2|) \le k$.
3. **Lemma 2 (Backwards Unit-Propagation Lifting, `L66–81`):**
   - Verified across all 4 variable partitions ($\mathrm{var}(C)$, $\{\mathrm{var}(u_1), \dots, \mathrm{var}(u_{r-1})\}$, $\mathrm{var}(u_r)$, outside) that at $r = \max\{s : \bar{u}_s \in S \setminus C\}$, the unique clash is $S \cap \overline{H_r} = \{\bar{u}_r\}$, preserving $S' \cap \overline{C} = \emptyset$ and $S' \setminus C \subseteq \{\bar{u}_1, \dots, \bar{u}_{r-1}\}$.
   - Even when $|S| > k$ (Case (2), $S_0 = D \in F_{>k}$), every step resolves against $H_r \in F'$ with $|H_r| \le k$, satisfying $\min(|S|, |H_r|) \le k$. Handles $t = 0$ / $S_0 \subseteq C$ cleanly, terminates in $\le t$ steps, and resolves strictly decreasing unit variables (confirming regularity in the $r_1(G) \neq \{\bot\}$ regime).
4. **Proposition 3 (Soundness, `L85–88`):**
   - Airtight induction over insertions into $F'$ via Lemma 2 + Lemma 1 (including $D \in F_{>k}$ as a 1-leaf tree $T_D : F \vdash^k D$).
5. **Proposition 4 (Completeness, `L92–118`):**
   - Minimal counterexample tree $T : F \vdash^k C$ with $|C| \le k$ and $\forall E \in F'_{\mathrm{end}},\; E \not\subseteq C$ ensures $C \in \mathcal{C}_{\le k}(F) \setminus F'_{\mathrm{end}}$ and ensures the optional subsumption shortcut (line 36) **never** skips $C$ in the final pass.
   - Checked all three $>k$-spine termination cases (`L98–104`): (a) root has both parents $\le k$ ($m=1$, $S_0, P_1$ proper nodes $\le k$), (b) walk stops at leaf in $F_{>k}$ ($m \ge 1$, $S_0 \in F_{>k}$), (c) walk stops at internal node with both parents $\le k$ ($m \ge 2$, $S_0$ proper node $\le k$). Zero off-by-one bugs.
   - Backward induction (`L107–113`): both Case 1 ($E_r \cap \overline{C} \neq \emptyset \implies \bar{x}_r \in \overline{C} \implies x_r \in C$) and Case 2 ($E_r \cap \overline{C} = \emptyset \implies E_r' \in G$; $\bar{x}_r \notin E_r'$ would falsify all of $E_r'$, contradicting $r_1(G) \neq \{\bot\}$, so $\bar{x}_r \in E_r' \setminus C$ is forced into $\Sigma_1$) are completely airtight, including strict subsumption $E_r \subsetneq P_r$ and non-regular spines.
   - Contradiction at $r=0$ (`L115–117`) cleanly closes both $|S_0| \le k$ ($E_0' \subseteq \overline{\Sigma_1}$ contradicts $r_1(G) \neq \{\bot\}$) and $S_0 = D \in F_{>k}$ (contradicts termination with $C \notin F'_{\mathrm{end}}$).
6. **Section 4 (Polynomial Runtime Analysis, `L121–131`):**
   - Verified deterministic RAM implementation: at most $N_k + 1$ passes $\times$ $N_k$ candidates; per candidate, subsumption check (line 36), restriction $G = \varphi_C * F'$, and counter/adjacency-list $r_1(G)$ all fit in $O(n + k N_k) = O(k N_k)$ (since $k \ge 1 \implies N_k \ge 2n+1$), and scanning $F_{>k}$ takes $O(\ell(F))$, giving $O(N_k^2(k N_k + \ell(F))) = O(n^{3k} + n^{2k}\ell(F))$ deterministic time and $O(k N_k + \ell(F)) = O(n^k + \ell(F))$ space for fixed $k \ge 1$.
7. **Section 5 (`arXiv:1310.7627v2` §5.1 `IRES-TOP` Remark, `L134–140`):**
   - Verified by hand on $F = \{\{-4\}, \{3,4,5\}, \{-3\}, \{1,-5,-3\}, \{-1\}, \{3\}\}$, $C = \{-4\}$: unrestricted chain $\{-4\} \to \{3,5\} \to \{5\} \to \{1,-3\} \to \{-3\} \to \bot$ uses $C$ only once at the top (resolving variable $3$ twice), whereas every regular path from $\{-4\}$ is uniquely forced through pivots $4, 3, 5, 1$ to $\{-3\}$ and then blocked from resolving $3$ again, proving zero regular input refutations with top clause $\{-4\}$ exist (refuting `L2551` when $r_1(F \setminus \{C\}) = \{\bot\}$).
   - Verified both directions of the collapse `IRES-TOP(G \cup \{D'\}, D')` $\iff D' \subseteq \overline{\Sigma_1(G)}$ (and regularity) whenever $r_1(G) \neq \{\bot\}$.

---

## 3. Direct Verifier Execution, AST Purity, and Independent Stress Testing

1. **Direct execution:**
   - `.venv/bin/python -u targets/kullmann-tr99-041-wk-doubleprime-ptime/verify.py`: exited **`0`** (`Suite 1`: `950` formulas / `147` YES trees verified; `Suite 2`: `PHP(3,2)`, `PHP(4,3)`, `D cap ~C`, multi-round long-clause; `Suite 3`: `L2551` counterexample; `PASS`).
   - `.venv/bin/python -u targets/kullmann-tr99-041-wk-doubleprime-ptime/notes/indep_check_check-3.py`: exited **`0`** (`INDEP_CHECK_3_KULLMANN_TR99_041_PASS`).
2. **Independent AST purity audit:**
   - `verify.py` (`417` lines): `imports=[(17,'collections'), (18,'itertools')]`, `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`.
   - `notes/indep_check_check-3.py` (`441` lines): `imports=[(18,'ast'), (19,'itertools')]`, `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`.
3. **Independent adversarial stress tests (`audit-2` ephemeral runs, 100% pass):**
   - Edge cases $n=0$ ($F = \emptyset$ and $F = \{\bot\}$) for $k = 0, 1, 2, 3$.
   - Explicit Case 1 spine formula ($E_1 \cap \overline{C} \neq \emptyset$ along a non-regular $>2$-spine) and explicit $W_3'' \setminus W_2''$ instance requiring a 3-CNF core + depth-3 unit propagation + length-5 top clauses (`k=2` NO, `k=3` YES with verified tree).
   - `230` UNSAT-rich formulas (`k=1,2,3`, `n=3,4`) confirming `decide_kres_with_witness` (with line 36 subsumption shortcut) `==` `decide_no_shortcut` (without line 36) `==` `kres_bruteforce` (`yes=83`, `no=147`, `long_needed=8`, 100% of YES trees verified by `verify_kres_tree`).

---

## 4. Non-Blocking Editorial Nits

1. `PROOF.md L67, L69`: Lemma 2 writes "$F' \subseteq \mathcal{CLS}_{\le k}$" (technically $F' \in \mathcal{CLS}_{\le k}$ / $F' \subseteq \mathcal{CL}_{\le k}$) and "$D \in F$" without introducing $F$ in Lemma 2's header (the statement holds for any $D \in \mathcal{CL}$).
2. `PROOF.md L92–95`: Proposition 4 jumps straight into the $k \ge 1$ Step 3 loop (for $k = 0$, $F \vdash^0 \bot \iff \bot \in F$ is immediate because every resolution step needs parent lengths $\ge 1$).
3. `PROOF.md L127, L130`: `L127` omits explicit mention of the $O(k N_k)$ cost of the optional line 36 subsumption shortcut (absorbed into the existing $O(k N_k)$ term); `L130` space bound is $O(k N_k + \ell(F)) = O(n^k + \ell(F))$ for fixed $k$; `Theorem 1` (`L5`) assumes $n \ge 1$ in $O(n^{3k} + n^{2k}\ell(F))$ (with $n=0$ handled in $O(1)$ at `L123`).
4. `verify.py L246–250, L316`: `all_n3` and `C_target` are unused variables (so Suite 1 tests `950` LCG formulas on `n=4,5,6` rather than an exhaustive `n=3` sweep as described in the docstring; `indep_check_check-3.py` and our independent stress tests cover `n=3,4` and edge cases).

---

## 5. Mandatory `RESULTS.md` Disclosures

- **Non-peer-review disclosure:** Internal mathematical audit and computational verification only; not external peer review.
- **Paywall / VoR disclosure:** Paywalled publisher PDFs (Elsevier *TCS* 1993, Springer *AMAI* 1996, Springer *AMAI* 2004, Springer LNCS *SAT 2014*, Elsevier *JCSS* 2023) were not directly downloaded; open-access `ECCC TR99-041` (`pp. 62–63`), White Rose accepted manuscript of *SAT 2014* (`2014_PHP.pdf`, `p. 7`), and `arXiv:1310.7627v2` TeX source were verified verbatim. Journal VoR of `TR99-041` is *AMAI* **40**(3–4):303–352 (2004), `doi:10.1023/B:AMAI.0000012871.08577.0b` (not `10.1016/j.dam.2003.10.008`, which is W. Kook 2004).
- **Scope disclosure:** Decides $F \in W_k''$ ($F \vdash^k \bot$ on $F \in \mathcal{CLS}$); polynomial-time decidability of the worst-case satisfiable-formula extension $\mathcal{WC}_k$ remains outside scope.
