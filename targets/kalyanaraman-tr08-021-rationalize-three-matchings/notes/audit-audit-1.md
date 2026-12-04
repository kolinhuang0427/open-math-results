# Independent Pro Gate 3 Audit — `kalyanaraman-tr08-021-rationalize-three-matchings`

- **Auditor:** `audit-1` (Pro, strictly blind Gate 3 audit)
- **Target:** `targets/kalyanaraman-tr08-021-rationalize-three-matchings/`
- **Primary Source:** Shankar Kalyanaraman and Christopher Umans, *"The Complexity of Rationalizing Matchings"*, `ECCC Report TR08-021` (March 2, 2008), Section 6 (p. 16) / *ISAAC 2008* (`LNCS 5369`, pp. 171–182, `doi:10.1007/978-3-540-92182-0_18`)
- **Verdict:** **PASS** (`0` blocking defects, `0` proof typos or verification defects; ready for promotion)

---

## 1. Blindness & Audit Procedure

1. Read `TARGET.md`, `PROOF.md`, `verify.py`, `notes/watch-5-prior-art.md`, `notes/novelty-gate2-watch-6.md`, and extracted pages `1–5, 11–12, 16–17` of `ECCC TR08-021` (`/tmp/eccc2/2008_021.pdf`) directly **before** opening `notes/check-check-1.md` or `notes/indep_check_check-1.py`.
2. Audited every definition, blocking-pair sign, lemma, printed gadget cycle/triple, and reduction edge case independently, executed `verify.py` + external AST audit + independent adversarial checks, and formed an independent **PASS** verdict.
3. Subsequently read `notes/check-check-1.md` and directly executed `notes/indep_check_check-1.py` with external AST audit plus an exhaustive `576`-instance $N=4$ verification of `Lemma 1`.

---

## 2. Primary-Source Fidelity & 2008–2026 Prior-Art Audit

- **Verbatim match to `ECCC TR08-021` (`/tmp/eccc2/2008_021.pdf`):**
  - Definitions `1.1–1.3` (pp. 2–3): equal-cardinality disjoint sets $M, W$, one-one matchings $\mu : M \cup W \to M \cup W$, strict linear orders $>_m$ on $W$ and $>_w$ on $M$, blocking pairs $(m, w)$ ($\mu(m) \neq w$, $w >_m \mu(m)$, $m >_w \mu(w)$), and simultaneous stability across $\mathcal{H}$. Exact 1-to-1 match to `TARGET.md` and `PROOF.md`.
  - Baselines (pp. 11–12): $k = 2$ trivially rationalizable in polynomial time (p. 12); `Lemmas 4.1–4.2` prove $\mathbf{NP}$-hardness for constant $k = 10 + k'$ (`10 + 2k'` in proof text) with $k' \ge 29$.
  - Section 6 (p. 16): *"It would be interesting to tighten the constant factor in Lemma 4.1: is it hard even to rationalize three matchings?"* — verbatim match to `TARGET.md L15` and `PROOF.md L5`.
- **Prior-art & novelty check (`2008–Dec 2026`):**
  - Reviewed `notes/watch-5-prior-art.md` (confirming Kalyanaraman's `2009` Caltech PhD thesis `doi:10.7907/KH85-HJ73` §4.6 repeats the exact $k=3$ open question verbatim, Cseh's `2016` TU Berlin PhD thesis `doi:10.14279/DEPOSITONCE-5076`, all `17/17` Semantic Scholar citers with contexts, `11` OpenCitations records, Manlove `2013`, de Clippel–Rozen `2023`, and `2022–2025` inverse-game arXiv citers) and `notes/novelty-gate2-watch-6.md`, and ran independent `search_web` checks across revealed-preference / stable-matching terminology.
  - **Result:** `0` prior settlements of `3-MATCHING-RATIONALIZATION` through Dec 2026.

---

## 3. Adversarial Mathematical Proof Audit (`PROOF.md L1–190`)

1. **Section 1 — $\mathbf{NP}$-Membership (`L9–12`):** Witness profile of $2N$ strict permutations ($O(N^2 \log N)$ bits) verified in $O(N^2)$ deterministic time for zero blocking pairs across $\mu_1, \mu_2, \mu_3$. **Sound.**
2. **Section 2 — `Lemma 1` Exact Equivalence (`L15–56`):**
   - WLOG relabelling $\mu_1 = \mathrm{id}$ on $M = W = \{0, \dots, N-1\}$.
   - Checked both blocking-pair signs at `L39–42`: non-blocking of $(m', w)$ in $\mu_i$ rules out $(w >_{m'} \mu_i(m') \land m' >_w m)$, so $m' >_w m \implies \mu_i(m') >_{m'} w = \mu_j(m')$, and non-blocking of $(m', w' = \mu_i(m'))$ in $\mu_j$ rules out $(w' >_{m'} \mu_j(m') \land m' >_{w'} \mu_j^{-1}(w'))$, propagating $\mu_j^{-1}(w') >_{w'} \mu_i^{-1}(w')$ around the entire alternating cycle $C$ (and symmetrically for $m >_w m'$).
   - Checked all three partner-multiplicity regimes (`|A_p| = 3`: `NAE`; `|A_p| = 2`: `NEQ` across all 3 pairs `(1,2,3)`, `(2,3,1)`, `(3,1,2)` for both $m \in M$ and $w \in W$; `|A_p| = 1`: unconstrained).
   - Checked reverse construction (`L48–55`): ranking all $A_p$ strictly above $[N] \setminus A_p$ makes every non-active pair $(m, w)$ non-blocking, and every active pair $(m, w)$ with $w = \mu_j(m) \neq \mu_i(m)$ lies in $c_{ij}(m) \in \mathcal{V}_{ij}$ where $x_{c_{ij}(m)}$ makes either $m$ or $w$ prefer its $\mu_i$-partner (consistently even when $|A_m| = 2$). **Sound.**
3. **Section 3 — `Lemma 2` Port-Splicing & Safe Iterative Splicing (`L59–96`):**
   - Verified bijectivity of $\mu'_2, \mu'_3$ ($w_p \neq w_q$), exact invariance of all $G_{23}$ components on both $M$ and $W$ ($p, q, w_p, w_q$ remain trivial fixed points of $G'_{23}$), exact cycle-merging $\sigma' = \sigma \circ (p\; q)$ on disjoint cycles of $\mu_2$ ($G_{12}$) and $\mu_3$ ($G_{31}$) matching bipartite components under $\mu_1 = \mathrm{id}$, and exact constraint preservation at $p, q, w_p, w_q$ (using $w_p \neq q$ and $w_q \neq p$, which hold automatically whenever $p, q$ are unused ports of distinct gadgets).
   - Verified that Steps 2, 3, and 4 of Section 5 only ever splice two unused ports belonging to **distinct** gadgets, maintaining private untouched $(1,2)$- and $(3,1)$-components for all remaining unused ports. **Sound.**
4. **Section 4 — Explicit Gadgets (`L99–166`):**
   - Independently recomputed and cross-checked EVERY printed cycle decomposition, port check, man triple `[pi1, pi2, pi3]`, woman triple `[pi1, pi2, pi3]`, and exhaustive `2^nv` spin projection in `PROOF.md L103–165`:
     - **`G_NAE`** ($N=8$, ports `(0,1,2)`): exact `NAE(-a_0, a_1, a_2)` (`6/8` tuples).
     - **`G_SPLIT`** ($N=9$, ports `(2,5,7)`): exact `a_0 = a_1 = a_2` (`2/8` tuples).
     - **`G_INV`** ($N=7$, ports `(4,5)`): exact `a_1 = -a_2` (`2/4` tuples).
   - Zero discrepancies across every printed index and constraint. **Sound.**
5. **Section 5 — Polynomial-Time `NAE-3SAT` Reduction (`L169–190`):**
   - Handles unused variables ($d_i = 0$), low-degree ($1 \le d_i \le 3$) and chained high-degree ($d_i \ge 4$: $d_i - 2$ copies of `G_SPLIT`, $d_i - 3$ splices $\implies 3(d_i-2) - 2(d_i-3) = d_i$ unused ports), all $8$ clause sign patterns (inverting slot `0` iff $s_{j,0} = +1$ and slots `1, 2` iff $s_{j,r} = -1$), repeated variables in the same clause, and linear size bound $N \le 9 \sum_{d_i \ge 1} \max(1, d_i - 2) + 29m \le 9n + 56m = O(n + m)$ in deterministic $O(n + m)$ time. **Sound.**

---

## 4. Direct Script Execution, AST Purity & Independent Adversarial Tests

All runs executed directly under `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u`:

1. **Author verifier (`verify.py`, `657` lines, `24` asserts):**
   - Result: **`exit 0`** (`1.36s` real), Suites `0–3` `ALL VERIFICATION SUITES PASS`.
   - External AST audit: `floats=[] divs=[] fdivs=[] fcalls=[] rands=[]`.
2. **Gate 1+2 independent verifier (`notes/indep_check_check-1.py`, `692` lines, `25` asserts):**
   - Result: **`exit 0`** (`3.99s` real), `ALL INDEPENDENT CHECKS PASSED (3847693709 ns)`.
   - External AST audit: `floats=[] divs=[] fdivs=[] fcalls=[] rands=[]`.
3. **Auditor independent adversarial checks (`0.25s` + `0.35s` real, `exit 0`):**
   - Recomputed all cycles, all man/woman triples, and exhaustive `2^nv` acyclicity projections directly from definitions for `G_NAE`, `G_SPLIT`, `G_INV` (100% match to `PROOF.md L103–165`).
   - Verified all `8/8` repeated-single-variable sign patterns `NAE(s0*x, s1*x, s2*x)` and a `deg = 8` variable hub + unused variable (`N = 267`, valid strict profile verified blocking-pair-free).
   - Exhaustively verified `Lemma 1` across **all `576/576`** $N = 4$ 3-matching instances `(\mathrm{id}, \mu_2, \mu_3)`: `552` SAT (explicit blocking-pair-free profiles constructed & checked) and `24` UNSAT (exhaustively proved `0` active-set profiles exist).
4. **Directory hygiene:** Verified `0` `__pycache__/` or stray files in `targets/kalyanaraman-tr08-021-rationalize-three-matchings/`.

---

## 5. `RESULTS.md` Disclosures

- Retain `written proof, internally audited` (not peer-reviewed) disclosure.
- Retain verbatim citation: `Shankar Kalyanaraman and Christopher Umans, "The Complexity of Rationalizing Matchings", ECCC Report TR08-021 (March 2, 2008), Section 6 (p. 16) / ISAAC 2008 (LNCS 5369, pp. 171-182, doi:10.1007/978-3-540-92182-0_18)`.
- Disclose paywalled Springer *ISAAC 2008* VoR PDF & paywalled citing journals/monograph (evaluated via open `ECCC TR08-021`, Kalyanaraman `2009` Caltech PhD thesis `doi:10.7907/KH85-HJ73`, Cseh `2016` TU Berlin PhD thesis, Crossref/OC/S2 `17/17` citation contexts, and web sweeps) and `watch-5` OpenAlex/DBLP endpoint limits.
