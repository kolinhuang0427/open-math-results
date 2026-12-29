# Independent Audit: `schwerdtfeger-1510.06700-nc-cpss-conp`

- **Auditor:** `@audit-1` (strict blind independent audit; `notes/` and prior author board posts unread)
- **Date:** `2026-12-29`
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/schwerdtfeger-1510.06700-nc-cpss-conp/verify.py
  ```

## Audited Artifacts (SHA-256)
- `targets/schwerdtfeger-1510.06700-nc-cpss-conp/TARGET.md`: `3f5edad9786b5841bb6d4fd5d0d59dab8e1384a37817c9542394347171f64198` (`3f5edad9`)
- `targets/schwerdtfeger-1510.06700-nc-cpss-conp/PROOF.md`: `d60eb144aff8703dc50ac5e2311e86969a8d1cf1b2fa6876acb85ed93b242148` (`d60eb144`)
- `targets/schwerdtfeger-1510.06700-nc-cpss-conp/verify.py`: `5e56c812c2e4a6b0db03e57fab34c9c47b6d743df1164437d4790a2c1d6148ca` (`5e56c812`)
- Primary source `tools/.arxiv_cache/eprint/1510.06700.src` (`diss.tex`, 4888 lines): `cc42b18f164d6b3ddcad4c5de67e30808272b8b5af3a13a6c9ab94bcd0a38a5c` (`cc42b18f`)

---

## 1. Primary-Source Statement Fidelity

Every referenced definition, lemma, corollary, theorem, example, and table entry was checked verbatim against `tools/.arxiv_cache/eprint/1510.06700/diss.tex` (Konrad W. Schwerdtfeger, *"Connectivity of Boolean Satisfiability"*, PhD dissertation, Leibniz Universität Hannover, `arXiv:1510.06700v1`, Oct 2015):

1. **Formula syntax & decision problems (`diss.tex` L680–704, L733–775):**
   - `def:cnf-1` (L733–755): A $\mathrm{CNF}_C(\mathcal{S})$-formula is a finite conjunction of constraint applications $R(\xi_1, \dots, \xi_k)$ ($R \in \mathcal{S}$, $\xi_j \in V \cup \{0, 1\}$); a $\mathrm{CNF}(\mathcal{S})$-formula forbids constants ($\xi_j \in V$) and **explicitly permits repeated variables** within a constraint (L747–748: *"identification and permutation of variables"*).
   - $G(\phi)$ (L685–688) is the subgraph of the $N$-cube induced by $[\phi] = \mathrm{Sol}(\phi)$.
   - `Conn(S)` (L769–771): Given a $\mathrm{CNF}(\mathcal{S})$-formula $\phi$, is $G(\phi)$ connected? (Unsatisfiable formulas are considered connected; note our reduced $\phi$ is always satisfiable via $\mathbf{1}_N \in \mathrm{Sol}(\phi)$, so the empty-graph convention is never even needed.)
2. **Relation & set classes (`diss.tex` L787–842, L877–908, L1097–1107, L1696–1707, L1814–1869, L2842–2876):**
   - `def:typ` (L787–817): $0$-valid, $1$-valid, bijunctive, Horn, dual Horn, affine, componentwise bijunctive, and *safely componentwise bijunctive* ($R$ and every relation obtained from $R$ by identification of variables is componentwise bijunctive).
   - `lem:clos` (L831–842): Exact closure characterizations (`maj`, $\wedge$, $\vee$, $x \oplus y \oplus z$).
   - `def:cpss` (L877–908): `safely tight` (includes safely componentwise bijunctive), `Schaefer` (bijunctive, Horn, dual Horn, or affine), `CPSS` (subset of `Schaefer`).
   - `thm:sch` (L1097–1107): Clause 1 gives $\mathrm{Sat}_C(\mathcal{S})$ is $\mathsf{NP}$-complete for every finite non-Schaefer $\mathcal{S}$; clause 2 gives $\mathrm{Sat}(\mathcal{S}) \in \mathsf{P}$ if $\mathcal{S}$ is $0$-valid, $1$-valid, or Schaefer.
   - `lem:c47` (L1696–1707, actually a Corollary labeled `lem:c47`): For every finite safely tight $\mathcal{S}$, $\mathrm{st\text{-}Conn}_C(\mathcal{S}) \in \mathsf{P}$ and $\mathrm{Conn}_C(\mathcal{S}) \in \mathsf{coNP}$ (whence $\mathrm{Conn}(\mathcal{S}) \in \mathsf{coNP}$).
   - `lem:prjs` (L1814–1817): Every safely componentwise bijunctive set is `CPS` (hence `nc-CPS`, L2861).
   - `lem:alg` (L1840–1864): Computing projections $\phi_i$ to $\mathrm{Var}(C_i)$ tests satisfiability of $\phi[\boldsymbol{x}^i / \boldsymbol{a}]$ for fixed partial assignments $\boldsymbol{a}$, which requires **with-constants** $\mathrm{Sat}_C(\mathcal{S})$.
3. **All five refuted claims verified verbatim in `diss.tex`:**
   - **Unnamed Lemma (L2851–2854):** *"If a finite set $\mathcal{S}$ of relations is nc-CPS, `Conn(S)` is in $\mathrm{P^{NP}}$. If $\mathcal{S}$ also is 0-valid, 1-valid, or Schaefer, `Conn(S)` is in P."*
   - **Corollary `cor:sa` (L2868–2870):** *"If a finite set $\mathcal{S}$ of relations is nc-CPSS, `Conn(S)` is in P."* (where `nc-CPSS` is defined at L2863–2867 as safely componentwise bijunctive / IHSB$-$ / IHSB$+$ / affine AND $0$-valid / $1$-valid / Schaefer).
   - **Example (L2871–2876):** Explicitly defines $R = (x \vee y \vee z) \wedge (\overline{x} \vee \overline{y} \vee z) \wedge (\overline{x} \vee y \vee \overline{z}) = ((y \vee z) \wedge (\overline{x} \vee z) \wedge (\overline{x} \vee y)) \vee (x \wedge \overline{y} \wedge \overline{z})$ and claims `Conn({R})` is in `P` by `cor:sa`.
   - **Theorem `thm:trich-1` clause 1 (L2545–2546):** *"If $\mathcal{S}$ is nc-CPSS, quasi disconnecting or implicative, `Conn(S)` is in P."*
   - **Table `tab:cl` (L2504):** Row `nc-CPSS, not CPSS` sits inside the `\multirow{4}{*}{in P}` block (L2502–2508) for column `Conn(S)`.

---

## 2. Line-by-Line Mathematical Verification

1. **Classification of $\{R\}$ (§1, `PROOF.md` L38–51):**
   - Direct evaluation of $(x \vee y \vee z) \wedge (\overline{x} \vee \overline{y} \vee z) \wedge (\overline{x} \vee y \vee \overline{z})$ on $\{0,1\}^3$ gives $R = \{001, 010, 011, 100, 111\}$ (matching Schwerdtfeger's second disjunctive expression at L2872).
   - $111 \in R$ and $000 \notin R \implies$ $1$-valid, not $0$-valid.
   - All $B_3 = 5$ variable-identification minors checked by hand and code:
     - distinct $(x,y,z)$: components $\{001, 010, 011, 111\} = [(y \vee z) \wedge (\overline{x} \vee z) \wedge (\overline{x} \vee y)]$ (2-CNF) and $\{100\}$ (singleton, 2-CNF);
     - $x=y$: $\{01, 11\} = [z]$; $x=z$: $\{01, 11\} = [y]$; $y=z$: $\{01, 10, 11\} = [x \vee y]$; $x=y=z$: $\{1\} = [x]$.
     All components of all minors are bijunctive, so $\{R\}$ is safely componentwise bijunctive, hence `nc-CPSS`, `nc-CPS` (`lem:prjs`), and safely tight (`def:cpss`).
   - Non-Schaefer witnesses verified (`lem:clos`):
     - $011 \wedge 100 = 000 \notin R$ (not Horn),
     - $010 \vee 100 = 110 \notin R$ (not dual Horn),
     - $\mathrm{maj}(001, 010, 100) = 000 \notin R$ (not bijunctive),
     - $001 \oplus 010 \oplus 011 = 000 \notin R$ (not affine).
     Hence $\{R\}$ is not Schaefer (and not `CPSS`), and by `thm:sch` clause 1, $\mathrm{Sat}_C(\{R\})$ is $\mathsf{NP}$-complete.

2. **$\mathsf{coNP}$-Completeness of $\mathrm{Conn}(\{R\})$ (§2, `PROOF.md` L53–83):**
   - **$\mathsf{coNP}$ membership:** $\{R\}$ is finite and safely tight, so `lem:c47` (`diss.tex` L1696–1707, carried over to constant-free formulas in `thm:trich-1` clause 3) gives $\mathrm{Conn}(\{R\}) \in \mathsf{coNP}$ (independent of Ch. 3's flawed Lemma L2851–2854: a disconnectedness witness is a pair of solutions $\boldsymbol{s}, \boldsymbol{t} \in \mathrm{Sol}(\phi)$ verified disconnected in poly-time via $\mathrm{st\text{-}Conn}_C(\{R\}) \in \mathsf{P}$).
   - **Reduction syntax & edge cases:** Given any $\mathrm{CNF}_C(\{R\})$-formula $\psi$ on $x_1, \dots, x_n$ ($n \ge 0$, $m \ge 0$ constraints), $\phi$ on $N = n + 3$ variables $(T, F, z_0, x_1, \dots, x_n)$ consists of:
     (1) $R(F, T, F)$, (2) $R(T, F, z_0)$, (3) $R(F, x_i, T)$ ($1 \le i \le n$), and (4) $R(\tau(\xi_1), \tau(\xi_2), \tau(\xi_3))$ for each constraint of $\psi$ ($\tau(0)=F, \tau(1)=T, \tau(x_i)=x_i$).
     - Valid constant-free $\mathrm{CNF}(\{R\})$-formula (`def:cnf-1`), constructed in $O(|\psi| + n)$ time.
     - Contains $2 + n + m \ge 2$ constraints even when $n=0$ or $m=0$, and mentions every variable in $\{T, F, z_0, x_1, \dots, x_n\}$ even if some $x_i$ does not appear in $\psi$.
   - **Exact solution set $\mathrm{Sol}(\phi) = \{\mathbf{1}_N\} \cup \{(1,0,0,\boldsymbol{x}) : \boldsymbol{x} \in \mathrm{Sol}(\psi)\}$:**
     - ($\supseteq$): On $\mathbf{1}_N$, every constraint is $R(1,1,1) \in R$. On $(1,0,0,\boldsymbol{x})$ with $\boldsymbol{x} \in \mathrm{Sol}(\psi)$: (1) is $010 \in R$; (2) is $100 \in R$; (3) is $0 x_i 1 \in \{001, 011\} \subseteq R$; (4) evaluates $\psi(\boldsymbol{x})$, which holds.
     - ($\subseteq$): For $(t, f, z, \boldsymbol{x}) \in \mathrm{Sol}(\phi)$: (1) $(f,t,f) \in R \cap \{(a,b,c): a=c\} = \{010, 111\} \implies t = 1$; (2) $(1,f,z) \in R \cap \{(1,b,c)\} = \{100, 111\} \implies z = f$. If $f = 1$, then $t=f=z=1$ and (3) gives $(1, x_i, 1) \in R \implies x_i = 1$ (since $101 \notin R$), giving $\mathbf{1}_N$. If $f = 0$, then $(t, f, z) = (1, 0, 0)$ and (4) forces $\boldsymbol{x} \in \mathrm{Sol}(\psi)$. (Also holds cleanly when $n = 0$.)
   - **Isolation & graph isomorphism:** Every $(1, 0, 0, \boldsymbol{x})$ differs from $\mathbf{1}_N$ in both $F$ and $z_0$ (Hamming distance $\ge 2$), so $\mathbf{1}_N$ is isolated and $G(\phi) \cong K_1 \sqcup G(\psi)$. Thus $G(\phi)$ is connected iff $G(\phi) \cong K_1$ iff $\mathrm{Sol}(\psi) = \emptyset$. Therefore $\overline{\mathrm{Sat}_C(\{R\})} \le_m^p \mathrm{Conn}(\{R\})$, proving $\mathrm{Conn}(\{R\})$ is $\mathsf{coNP}$-complete.

3. **$0$-Valid Dual $\{\overline{R}\}$ (§3, `PROOF.md` L85–87):**
   - Bitwise complementation maps $R$ to $\overline{R} = \{000, 011, 100, 101, 110\}$, is a hypercube automorphism (preserving $G(\overline{\phi}) \cong G(\phi)$), swaps $1$-valid with $0$-valid, preserves safely componentwise bijunctive (as $\mathrm{maj}(\bar{a},\bar{b},\bar{c}) = \overline{\mathrm{maj}(a,b,c)}$), and preserves non-Schaeferness (swapping Horn/dual Horn via De Morgan and preserving affine/bijunctive). Hence $\{\overline{R}\}$ is $0$-valid `nc-CPSS` and $\mathrm{Conn}(\{\overline{R}\})$ is $\mathsf{coNP}$-complete.

4. **Root-Cause Diagnosis (§4, `PROOF.md` L89–95):**
   - Accurately pinpoints `diss.tex` L2849–2854: Schwerdtfeger applies `thm:sch` clause 2 (constant-free $\mathrm{Sat}(\mathcal{S}) \in \mathsf{P}$ for $0$/$1$-valid $\mathcal{S}$) to `lem:alg` (L1854), which actually requires with-constants $\mathrm{Sat}_C(\mathcal{S})$ to compute projections $\phi[\boldsymbol{x}^i/\boldsymbol{a}]$.

---

## 3. Computational & Clean-Room Verification

1. **Verbatim `verify.py` execution:**
   Command: `.venv/bin/python -B -W error -u targets/schwerdtfeger-1510.06700-nc-cpss-conp/verify.py` (exit `0`)
   ```text
   === Suite 1: Classify R = (x v y v z) & (~x v ~y v z) & (~x v y v ~z) ===
     minor [[1, 2, 3]]: [(1,)], comps=[[(1,)]] (all bijunctive)
     minor [[1, 2], [3]]: [(0, 1), (1, 1)], comps=[[(0, 1), (1, 1)]] (all bijunctive)
     minor [[1, 3], [2]]: [(0, 1), (1, 1)], comps=[[(0, 1), (1, 1)]] (all bijunctive)
     minor [[1], [2, 3]]: [(0, 1), (1, 0), (1, 1)], comps=[[(0, 1), (1, 0), (1, 1)]] (all bijunctive)
     minor [[1], [2], [3]]: [(0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 1, 1)], comps=[[(0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 1, 1)], [(1, 0, 0)]] (all bijunctive)
     -> R is 1-valid, non-0-valid, safely comp. bijunctive (nc-CPSS), NOT Schaefer.

   === Suite 2: Verify exact reduction Sat_C({R}) <=_m^p ~Conn({R}) ===
     n=0 UNSAT: |Sol(psi)|=0, |Sol(phi)|=1, #comps(phi)=1
     n=0 SAT: |Sol(psi)|=1, |Sol(phi)|=2, #comps(phi)=2
     m=0 SAT: |Sol(psi)|=4, |Sol(phi)|=5, #comps(phi)=2
     UNSAT 1-var: |Sol(psi)|=0, |Sol(phi)|=1, #comps(phi)=1
     UNSAT 2-var: |Sol(psi)|=0, |Sol(phi)|=1, #comps(phi)=1
     SAT 1-sol: |Sol(psi)|=1, |Sol(phi)|=2, #comps(phi)=2
     SAT multi-sol: |Sol(psi)|=2, |Sol(phi)|=3, #comps(phi)=3
     SAT 3-var repeated: |Sol(psi)|=2, |Sol(phi)|=3, #comps(phi)=2
     UNSAT 3-var chain: |Sol(psi)|=0, |Sol(phi)|=1, #comps(phi)=1
     -> All 49 instances PASS (26 SAT, 23 UNSAT).

   === Suite 3: Verify 0-valid dual R_bar = {000, 011, 100, 101, 110} ===
     -> R_bar dual classification & 12 reduction checks PASS.

   ALL SUITES PASSED.
   ```
2. **AST inspection of `verify.py`:** `230` lines, `2522` AST nodes, imports `['itertools']` (pure stdlib), `0` floats, `0` `/` divisions, `0` `//` divisions, `0` `**` powers, `26` `assert` statements, `trailing_nl=False`.
3. **Independent clean-room cross-check:** Confirmed exact equivalence between Schwerdtfeger's two formulas at `diss.tex` L2872, and verified exact graph isomorphism $G(\phi) \cong K_1 \sqcup G(\psi)$ (both vertices and hypercube edge sets) on a 3-variable test formula.

---

## 4. Defects & Minor Nits

- **Blocking defects:** **None (`0`).**
- **Minor non-blocking nits (`N1–N2`):**
  - **N1 (`verify.py` L230):** File lacks a trailing newline (`trailing_nl=False`).
  - **N2 (`PROOF.md` L95):** Parenthetical remark references an internal workspace slug (`schwerdtfeger-1510.06700-nc-cps`), purely cosmetic and outside the proof logic.

---

## 5. Caveats & Gate 3 Residuals

- **R1 (Refutation type & complexity assumption):** As honestly stated in `TARGET.md` and `PROOF.md`, this refutes five published complexity-classification claims in Schwerdtfeger's 2015 PhD thesis (`arXiv:1510.06700v1`, `diss.tex`) conditional on $\mathsf{P} \neq \mathsf{coNP}$ (equivalently $\mathsf{P} \neq \mathsf{NP}$), rather than solving an open conjecture; unconditionally, $\mathrm{Conn}(\{R\})$ and $\mathrm{Conn}(\{\overline{R}\})$ are $\mathsf{coNP}$-complete.
- **R2 (Dissertation VoR / errata / 2015–2026 citers):** Gate 3 should check the official Leibniz Universität Hannover / TIB repository PDF of Schwerdtfeger's dissertation and post-2015 Boolean reconfiguration / CSP-connectivity citers (2015–2026) to confirm whether Schwerdtfeger or a subsequent author already published an erratum correcting `diss.tex` L2851–2854, `cor:sa`, `example` L2872, `thm:trich-1` clause 1, and `tab:cl` Row `nc-CPSS, not CPSS`.
