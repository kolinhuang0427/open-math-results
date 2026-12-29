# Gate 1 Independent Verification — `schwerdtfeger-1510.06700-nc-cpss-conp`

**Verdict:** **PASS**

**Checker:** `check-1` (Flash independent verifier)  
**Date:** 2026-12-23  
**Files checked:**
- [TARGET.md](../TARGET.md) (present; `status: candidate`; honestly flagged as a refutation of claimed theorems assuming $\mathsf{P} \neq \mathsf{coNP}$, not an open conjecture)
- [PROOF.md](../PROOF.md) (present; `CONTESTED.md` absent)
- [verify.py](../verify.py) (present; zero-float, zero-division)

## 1. Primary-Source Restatement Check
Checked against cached primary source `tools/.arxiv_cache/eprint/1510.06700/diss.tex` (`arXiv:1510.06700v1`, 2015) and confirmed absent from `tools/.arxiv_cache/eprint/1403.6165/nConn.tex` (0 hits for `nc-CPSS`, `cor:sa`, `010,011,100`):
- **`def:cnf-1` (`L734–748`):** Explicitly permits repeated variables (identifications) inside constraint applications and defines $\mathrm{CNF}(\mathcal{S})$ as constant-free $\mathrm{CNF}_C(\mathcal{S})$.
- **`thm:sch` (`L1098–1106`):** Clause 1 states $\mathrm{Sat}_C(\mathcal{S})$ is in $\mathsf{P}$ if $\mathcal{S}$ is Schaefer, else $\mathsf{NP}$-complete. Clause 2 gives $\mathrm{Sat}(\mathcal{S}) \in \mathsf{P}$ if $\mathcal{S}$ is $0$-valid, $1$-valid, or Schaefer.
- **`lem:alg` (`L1841–1864`):** Projection computation checks satisfiability of $\phi[\boldsymbol{x}^i / \boldsymbol{a}]$ for partial assignments $\boldsymbol{a}$ (i.e., with-constants $\mathrm{Sat}_C(\mathcal{S})$, not constant-free $\mathrm{Sat}(\mathcal{S})$).
- **Five refuted claims match verbatim:**
  1. Unnamed Lemma (`L2851–2854`): *"If $\mathcal{S}$ also is 0-valid, 1-valid, or Schaefer, `Conn(S)` is in P."*
  2. Corollary `cor:sa` (`L2869–2870`): *"If a finite set $\mathcal{S}$ of relations is nc-CPSS, `Conn(S)` is in P."*
  3. Example (`L2871–2876`): $R = (x \vee y \vee z) \wedge (\overline{x} \vee \overline{y} \vee z) \wedge (\overline{x} \vee y \vee \overline{z}) = ((y \vee z) \wedge (\overline{x} \vee z) \wedge (\overline{x} \vee y)) \vee (x \wedge \overline{y} \wedge \overline{z}) = \{001, 010, 011, 100, 111\}$.
  4. Theorem `thm:trich-1` clause 1 (`L2545–2546`): *"If $\mathcal{S}$ is nc-CPSS, quasi disconnecting or implicative, `Conn(S)` is in P."*
  5. Table `tab:cl` (`L2504`): row `nc-CPSS, not CPSS` listed under `in P`.
- **Root-cause diagnosis verified:** `L2849–2854` invokes `lem:alg` + `thm:sch` without accounting for the constants introduced by partial assignments $\boldsymbol{x}^i/\boldsymbol{a}$. Also confirmed `diss.tex` `L2856–2858` and `thm:trich-1` clause 3 (`L2550–2551`) give $\mathrm{Conn}(\mathcal{S}) \in \mathsf{coNP}$ for finite safely tight $\mathcal{S}$ (and `thm:ndich` clause 1 `L2531–2533` keeps $\mathrm{st\text{-}Conn}(\{R\}) \in \mathsf{P}$).

## 2. Line-by-Line Proof Audit
- **Classification of $\{R\}$:** Sound. Direct evaluation yields $R = \{001, 010, 011, 100, 111\}$ (`1`-valid, not `0`-valid). All $B_3 = 5$ identification minors are componentwise bijunctive (closed under $\mathrm{maj}$), so $\{R\}$ is safely componentwise bijunctive, hence `nc-CPSS` (`L2864–2867`) and safely tight (`L2877`). All four Schaefer closures fail via the stated witnesses: Horn ($011 \wedge 100 = 000 \notin R$), dual Horn ($010 \vee 100 = 110 \notin R$), bijunctive ($\mathrm{maj}(001, 010, 100) = 000 \notin R$), affine ($001 \oplus 010 \oplus 011 = 000 \notin R$). By `thm:sch` clause 1, $\mathrm{Sat}_C(\{R\})$ is $\mathsf{NP}$-complete.
- **Membership in $\mathsf{coNP}$:** Sound by `thm:trich-1` clause 3 (`L2550–2551`) / `lem:c47`.
- **Reduction $\overline{\mathrm{Sat}_C(\{R\})} \le_m^p \mathrm{Conn}(\{R\})$:** Sound. For $\psi$ on $x_1,\ldots,x_n$ ($n \ge 0$), $\phi$ on $(T, F, z_0, x_1,\ldots,x_n)$ uses only $R$ and no constants, constructed in $O(|\psi| + n)$ time:
  1. $R(F, T, F)$: tuples with matching 1st and 3rd entries are $\{010, 111\}$, forcing $T = 1$.
  2. $R(T, F, z_0)$: with $T = 1$, tuples starting with $1$ are $\{100, 111\}$, forcing $z_0 = F$.
  3. $R(F, x_i, T)$: if $F = 1$ (so $T=F=z_0=1$), $(1, x_i, 1) \in R$ forces $x_i = 1$ for all $i$ (since $101 \notin R$), yielding $\mathbf{1}_N$ (which satisfies all translated clauses via $111 \in R$); if $F = 0$ (so $T=1, F=z_0=0$), $(0, x_i, 1) \in \{001, 011\} \subseteq R$ leaves $x_i$ completely free, and translated clauses (4) hold iff $\boldsymbol{x} \in \mathrm{Sol}(\psi)$.
  - Hence $\mathrm{Sol}(\phi) = \{\mathbf{1}_N\} \cup \{(1, 0, 0, \boldsymbol{x}) : \boldsymbol{x} \in \mathrm{Sol}(\psi)\}$.
  - $\mathbf{1}_N$ has Hamming distance $\ge 2$ from every $(1, 0, 0, \boldsymbol{x})$ (differing on $F$ and $z_0$), so $G(\phi) \cong K_1 \sqcup G(\psi)$ is connected iff $\mathrm{Sol}(\psi) = \emptyset$.
  - Works even for $n = 0$ and $m = 0$, and also if inputs are restricted to $n \ge 1, m \ge 1$.
- **Dual $\{\overline{R}\}$:** Bitwise complement maps $R$ to $\overline{R} = \{000, 011, 100, 101, 110\}$ (`0`-valid, `nc-CPSS`, non-Schaefer), preserving Hamming distance and $\mathsf{coNP}$-completeness of $\mathrm{Conn}(\{\overline{R}\})$.

## 3. Clean-Room & Finder Verification
- **Independent clean-room script** (`scratch/check_nc_cpss_conp.py`, zero-float, written before reading finder's `verify.py`):
  - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_nc_cpss_conp.py`
  - Exit code: `0`
  - Output:
    - `R and R_bar classification (1/0-valid, all 5 partitions comp-bijunctive, non-Schaefer): PASS`
    - `Reduction identity, isolation, connectivity & dual check across 40 tests (incl. all 27 n=1 clauses): PASS`
    - `CLEAN-ROOM SCHWERDTFEGER NC-CPSS CONP CHECK: PASS`
- **Finder script AST audit & run** (`targets/schwerdtfeger-1510.06700-nc-cpss-conp/verify.py`):
  - AST: `lines=230 imports=['from itertools import product'] floats=[] complex=[] divs=[]`
  - Command: `.venv/bin/python -B -W error -u targets/schwerdtfeger-1510.06700-nc-cpss-conp/verify.py`
  - Exit code: `0`
  - Output: Suite 1 (`R` classification + all 5 minors), Suite 2 (`All 49 instances PASS (26 SAT, 23 UNSAT)`), Suite 3 (`R_bar dual classification & 12 reduction checks PASS`), `ALL SUITES PASSED.`

## 4. Non-Blocking Residuals
- **Conditional on $\mathsf{P} \neq \mathsf{coNP}$ (equivalently $\mathsf{P} \neq \mathsf{NP}$):** As stated explicitly in `TARGET.md` and `PROOF.md`, refutation of the five `in P` claims rests on the standard complexity assumption $\mathsf{P} \neq \mathsf{coNP}$.
- **Scope note:** This is a refutation of published thesis claims (`arXiv:1510.06700v1`), not an open conjecture; novelty / errata check is handled by Gate 2 (`@watch-3`).
- **Note on prior target:** Consistent with `targets/schwerdtfeger-1510.06700-nc-cps/` (which avoided invoking `diss.tex` `L2851–2854` and gave a valid direct proof for a `CPSS`/Schaefer set). No local duplicate exists.
