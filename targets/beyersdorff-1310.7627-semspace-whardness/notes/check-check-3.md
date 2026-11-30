# Gate 1 Independent Check Receipt (`check-3`)

- **Target:** `targets/beyersdorff-1310.7627-semspace-whardness/`
- **Verdict:** **PASS**
- **Primary Source:** `tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex` (Beyersdorff, Galesi, Lauria, *A Lower Bound for the Pigeonhole Principle in Tree-like Resolution by Asymmetric Prover-Delayer Games*, arXiv:1310.7627v2)

---

## 1. Statement Faithfulness Check

Checked `TARGET.md` and `PROOF.md` against `2013_PHP_arxiv2.tex` verbatim:

1. **Definitions (§2 & §6–§9 of primary source):**
   - `def:whd` (`L2021–2027`): Asymmetric resolution tree width $\mathrm{whd}(T)$ using $\min(|C(w_1)|, |C(w_2)|)$ at internal nodes and $0$ at leaves. Matches `PROOF.md` §2 verbatim.
   - `sec:extmeasures` (`L1973–1978`): Restriction-monotone extension $h(\top) := \min_{G \in \mathcal{USAT}} h_0(G)$ and $h(F) := \max_{\varphi * F \in \mathcal{USAT}} h_0(\varphi * F)$. Matches `PROOF.md` §2 verbatim.
   - `def:spaceres` (`L2081–2092`), `def:spaceresprop` (`L2201–2212`), and `lem:semspspc` (`L2176–2182`): Semantic space $\mathrm{ss}(F)$, resolution space $\mathrm{rs}(F)$, and $\mathrm{ss}(F) \le \mathrm{rs}(F) \le \mathrm{ts}(F) = \mathrm{hd}(F) + 1$ match verbatim.
   - `def:kconsis` & Remark 1 (`L2646–2662`): $k$-consistency of $\mathcal{P}$ matches verbatim, including the precision note on `L2647` vs Remark 1 (`L2651–2660`) regarding downward closure.
   - `def:php` (`L2938–2953`), `cor:upofhpwhardness` (`L3014–3016`), `cor:whdofphp` (`L3022–3024`), `cor:spacephp` (`L3027–3029`): All four PHP variants (`PHP`, `FPHP`, `OPHP`, `OFPHP`) for $m > k \ge 0$ match verbatim.
2. **Open Questions & Conjectures Checked:**
   - `con:improvesslb` (`L2817–2829`): Items 1–2 (`\mathrm{whd}(F) + 1 \le \mathrm{ss}(F)`) and non-uniform part of item 3 (`\mathrm{ss}(F) = 3 \implies \mathrm{rs}(F) = 3`) are proved unconditionally; item 3(c) (polytime constructive translation for semantic $3$-sequences) is explicitly marked **open** in `TARGET.md` and `PROOF.md`.
   - `que:conssemsp` (`L2782–2787`): Settled positively by Theorem 1 (`\mathrm{whd}(F) + 1 \le \mathrm{ss}(F)`, with $k$-consistency giving $\ge k+2$).
   - `que:spacephp` (`L3031–3033`): Settled completely for all $m > k \ge 0$ across all four variants (`\mathrm{ss}(F) = \mathrm{rs}(F) = \mathrm{ts}(F) = k + 1`).
   - `con:ss3` (`L2239–2247`) & `que:relssts` (`L2283–2289`): $\mathrm{ss}(F) = 3 \iff \mathrm{rs}(F) = 3 \iff \mathrm{ts}(F) = 3$ is proved completely; `que:relssts` for general $k \ge 4$ is explicitly left **open** (`Proposition 4` gives the local $k=4$ non-re-download obstruction).

No statement drift found.

---

## 2. Independent Mathematical Audit Summary

- **Theorem 1 (`Lemmas 3.2, 3.3`):** Verified. Asymmetric $k$-resolution closure ($\min(|C_1|, |C_2|) \le k$) guarantees that if $|\alpha| \le k$ falsifies no clause of width $\le k$ in $\{C : F \vdash^k C\}$ while both $\alpha \cup \{x=0\}$ and $\alpha \cup \{x=1\}$ falsify $C_0, C_1$ of width $\le k$, then $C_0 \diamond C_1 \subseteq \overline{\alpha}$ is a valid $\vdash^k$-resolvent of width $\le k$ falsified by $\alpha$. Strong induction on invariant $(*)$ over semantic $(k+1)$-sequences handles erasures, axiom downloads, and semantic inferences cleanly.
- **Theorem 2 (`Proof 1` & `Proof 2`):** Verified. Both the Theorem 1 + `cor:whdofphp`/`cor:spacephp` deduction and the direct full-matching invariant $(\alpha_t, I_t)$ for $\mathrm{OFPHP}^m_k$ ($m > k \ge 0$, including $k=0$ and extraneous-variable restriction) hold without gaps.
- **Theorem 3 (`Lemmas 5.1, 5.2` & strict resolution-3 simulation):** Verified.
  - `Lemma 5.1`: UNSAT sets of $\le 3$ clauses have resolution refutations within those clauses in space $\le 3$.
  - `Lemma 5.2`: Any prime implicate $D$ of a satisfiable $3$-clause set $G$ with support $s(D)=3$ forces $|K(G)|=2$, uniquely determines $D = \{\ell \in C_1 \cup C_2 \cup C_3 : \mathrm{var}(\ell) \notin K(G)\}$, and admits at most one such $D$.
  - `Steps 1–3`: Rules `(R1)–(R4)` eliminate redundant/self-subsumed clauses before simulation (`c(F_i) \le 2` after inference whenever a semantic step changes the state or reaches space $3$), and all $c(G) \in \{1,2,3\}$ simulation cases synthesize $M' \setminus M = \{R\}$ with $|M'| \le 3$ in $\le 3$ resolution steps without axiom downloads. Satisfiable extension follows via §2.3.
- **Proposition 4:** Verified. Exact $k=4$ obstruction pair $(G, H)$ requires an axiom re-download in clause space $4$.

---

## 3. Verification Execution Results

1. **Author's `verify.py`** (`.venv/bin/python targets/beyersdorff-1310.7627-semspace-whardness/verify.py`):
   - **Exit code:** `0`, printed `PASS` (`Suites 1–6 PASS`: exhaustive $n=4$ triples `82160` [`360` UNSAT, `81800` SAT, `10752` support-3, `229784` strict res-3 transitions]; `Lemma 3.2`, `Lemma 3.3`, `Theorem 1`; `Theorem 2` & full-matching invariant; end-to-end res-3 compile & `Prop 4` `2360` states; satisfiable extension & sharpness; AST audit).
   - **AST audit:** `floats: []`, `truedivs: []`, deterministic stdlib-only imports (`ast`, `deque`, `itertools`, `pathlib`).

2. **Independent From-Scratch Verifier** (`notes/indep_check_check-3.py`):
   - **AST audit:** `INDEP AST OK` (zero float constants, zero `/` `ast.Div`, zero randomness; uses `itertools` + exact integer/DPLL/BFS logic).
   - **Command:** `/usr/bin/time -l .venv/bin/python targets/beyersdorff-1310.7627-semspace-whardness/notes/indep_check_check-3.py`
   - **Exit code:** `0`, `1.91 real`, peak RSS `36,618,240` bytes (~35 MB < 1 GB).
   - **Checks run:**
     - `Check 1 PASS`: Theorem 1, asymmetric $k$-resolution closure (`min(|C1|,|C2|) <= k`), $k$-consistency (`P_0`), Remark 1 (`A_3 \cup \{\{4\}\}`), `A_1..A_3` exact $\mathrm{whd}=n$, $\mathrm{ss}=n+1$, and `exp:semspaceeqwhard` (`F_exp`: $\mathrm{whd}=3$, $2$-consistent $P_0$, verified $4$-space refutation).
     - `Check 2 PASS`: Theorem 2 across all 4 variants (`PHP`, `FPHP`, `OPHP`, `OFPHP`) at $(m,k) \in \{(1,0),(2,1),(3,2)\}$ plus $\mathrm{OFPHP}^4_2$: exact $\mathrm{whd}=k$, $(k-1)$-consistency, $\mathrm{ss}(F^2_1)=2$, explicit space-$(k+1)$ resolution refutations, and explicit Proof 2 full-matching invariant checks on $\mathrm{OFPHP}^3_2$ and $\mathrm{OFPHP}^4_2$.
     - `Check 3 PASS`: Exhaustive check of all $\binom{26}{3} = 2600$ $n=3$ triples (`unsat=96`, `sat=2504`, `support3_primes=336`, `strict_sims=2148`) verifying `Lemma 5.1`, `Lemma 5.2` structural invariants (`|K(G)|=2`, non-pivot literal equality, uniqueness), and strict $\le 3$-step space-$\le 3$ resolution simulation, plus 5-variable support-3 cases (including shared-polarity pivot).
     - `Check 4 PASS`: Exact resolution-4 BFS over `2360` states from `G` confirming `H` is unreachable without axiom re-downloads, plus verified explicit resolution-4 sequence reaching `H` with one re-download of $C_4$.
