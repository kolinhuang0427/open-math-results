# Blind Adversarial Audit — `schwerdtfeger-1312.4524-non-schaefer-cps`

- **Auditor:** `audit-r2-1` (Pro, independent adversarial audit lane)
- **Date (UTC):** `2026-12-12T07:05:00Z`
- **Blind-audit boundary:** Read **only** the primary sources (`tools/.arxiv_cache/eprint/1312.4524/cspConn.tex` [`arXiv:1312.4524v6`] and `tools/.arxiv_cache/eprint/1510.06700/diss.tex` [`arXiv:1510.06700v1`]), `TARGET.md`, `PROOF.md`, and `verify.py`. Did **not** read any files in `notes/` or author commentary.
- **Verdict:** **PASS** (0 blocking defects)

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Compliance

- **Source verification (`arXiv:1312.4524v6` / *JSAT* 2014 & `arXiv:1510.06700v1`):**
  - Definition `dcp` (`cspConn.tex` lines 1493–1499), Lemma `lem:prjs b-1` (lines 1603–1606), and the open question (lines 1641–1645; reiterated verbatim in `diss.tex` Ch. 1 §8 lines 2402–2405) match `TARGET.md` and `PROOF.md` word-for-word.
  - All supporting definitions (`def:rel` L327–349, `def:cnf` L357–378, `def:typ` L429–457, `lem:cl` L470–492, `def:cpss` L537–565) match verbatim.
  - Checked citation dependency `lem:prjs b-1` (`cspConn.tex` L1603–1625): verified that constant substitution commutes with variable identification and preserves componentwise bijunctivity / IHSB$-$ / IHSB$+$ (every connected component of an IHSB$-$ / IHSB$+$ / bijunctive relation is itself closed under the corresponding polymorphism), and that every affine relation is safely componentwise bijunctive (each connected component is a subcube). The extension from finite $\mathcal{S}$ (`def:cnf` L366) to arbitrary (finite or infinite) $\mathcal{S}$ is valid because every $\mathrm{CNF}_{\mathrm{C}}(\mathcal{S})$-formula is finite and each necessity witness uses at most 3 relations from $\mathcal{S}$.
- **`CHARTER.md` L15 compliance:** Full unconditional exact-statement settlement — proves **NO** (a finite or infinite set $\mathcal{S}$ of Boolean relations is CPS if and only if every $R \in \mathcal{S}$ is safely componentwise bijunctive, every $R \in \mathcal{S}$ is safely componentwise IHSB$-$, or every $R \in \mathcal{S}$ is safely componentwise IHSB$+$), with zero complexity-theoretic assumptions.

---

## 2. Adversarial Line-by-Line Mathematical Verification

1. **Preliminaries (Lemma 1, Observations 2–3):**
   - Lemma 1: Subsets and minors (permutations, variable identifications, constant substitutions) preserve non-CPS-ness; verified that every remaining variable $x_1,\dots,x_m$ appears at least once in $\xi$, preserving $\mathrm{Var}(C'_i) = \mathrm{Var}(C_i)$ and $[\psi'] = [\psi]$ identically.
   - Observation 2 (projection connectivity monotonicity) and Observation 3 (sufficiency via `lem:prjs b-1`, including $\mathcal{S} = \emptyset$ and empty relations $R = \emptyset$) are exact.
   - Exhaustiveness of Cases 1, 2, 3 when (1), (2), (3) fail: since (1) = (T1), either $\mathcal{S}$ is not safely tight (Case 1), or (T2) holds while (2) fails (Case 2), or (T3) holds while (3) fails (Case 3). Exact.
2. **Case 1 ($\mathcal{S}$ not safely tight — Lemmas 2, 3, 4 & $\psi$):**
   - Lemma 2: Distinct-variable, constant-free $\mathrm{CNF}(\mathcal{S}')$-formula $\psi$ guarantees $[\psi_j] \subseteq R_j$ and that edges of $G(\psi_j)$ are edges of $G(R_j)$. Disjoint auxiliary tuples $\boldsymbol{y}_1,\dots,\boldsymbol{y}_m$ yield exact projection $[\pi_j] = \{(\boldsymbol{a},\boldsymbol{w}) : \boldsymbol{a} \in [\psi_j] \wedge (\boldsymbol{a},\boldsymbol{w}) \in [\varphi_j]\}$, preserving connectivity of every constraint projection while keeping $G(\varphi)$ disconnected. Airtight.
   - Lemma 3 (composition of structural expressions): Verified all three structural-expressibility conditions under disjoint fresh variables $\boldsymbol{y}_t$ and distinct-variable conjuncts $C_t(\boldsymbol{u}_t)$.
   - Lemma 4 (Steps 1–5):
     - Step 1: $\mathrm{OR}, \mathrm{NAND}, (x), (\bar{x})$ as single constraints of $\mathcal{S}$, and implication $(x_1 \vee \bar{x}_2) \equiv \exists y\,(x_1 \vee y)\wedge(\bar{y}\vee\bar{x}_2)$ verified by hand on all 4 assignments and 2 edges.
     - Step 2: Expanding-distance relation $Q$ via minimal $\mathrm{Maj}$-violation $(\boldsymbol{a},\boldsymbol{b},\boldsymbol{c}) \in C^3$ and distinct-variable 2-clauses $C_{ij}$ on disjoint nonempty sets $U \cap W$ and $U \cap V$; verified shortest paths $\boldsymbol{a}\to\boldsymbol{c}\to\boldsymbol{b}$ stay in $Q$ while no first step in $U$ stays in $Q$.
     - Step 3: Minimal expanding pair $(\boldsymbol{a},\boldsymbol{b})$ of distance $L = r + 2$ ($r \ge 2$); verified each $j \in U$ flips once, unique $i \notin U$ flips first and last, $\boldsymbol{u}^j \oplus e_{r+1} \notin Q$ for $1 \le j \le r-1$, constant substitution $x_t = a_t$ ($t \ge r+2$) turns fixed $C_{ij}$ into tautologies or unary constraints of $\mathcal{S}$, and conjoining $D_{pq}$ isolates $T = \{\boldsymbol{a},\boldsymbol{u}^0,\dots,\boldsymbol{u}^r,\boldsymbol{b}\}$.
     - Step 4: Quantifying out $x_3,\dots,x_r$ yields $P(x_1, x_{r+1}, x_2) = M(l_1, l_2, l_3)$ with connected path fibers and shared edge witnesses; literal sign mapping verified on all 5 tuples.
     - Step 5: Both negation gadgets for $l_1$ and $l_2$ (plus $(l_1, l_3)$-symmetry of $M$) verified by hand across all 8 triples and all distinct-variable conjuncts.
   - Completion: $\psi(u,v,w,x,y,z) = M(u,\bar{v},\bar{w}) \wedge M(x,\bar{y},\bar{z}) \wedge (y \vee \bar{w}) \wedge (v \vee \bar{z})$ has no constants and no repeated variables in any conjunct, 11 solutions with isolated $111111$ and $000000 \in [\psi]$, and connected projections on all 4 constraint scopes. Airtight.
3. **Case 2 ($\mathcal{S}$ safely OR-free, some $R \in \mathcal{S}$ not safely componentwise IHSB$-$ — Lemmas 5 & 6):**
   - Lemma 5: Explicit non-CPS witnesses $F_i$ ($i \in \{1, 3, 4\}$, 4 variables, isolated $(1,1,c,c)$ vs $(0,0,0,0)$, full connected $B_i$ projections), $T$ ($i = 2$, 6 variables, 11 solutions), and $B_5$-substitution into $T$ ($i = 5$, $B_2(x,y,z) \equiv B_5(y,z,x) \wedge B_5(x,x,z)$) all verified directly.
   - Lemma 6:
     - Base cases $n = 1, 2, 3$: True and exhaustively verified (`verify.py` + independent audit script; see minor prose erratum in §4 below).
     - Inductive step ($n \ge 4$): Assuming all proper minors are safely componentwise IHSB$-$, $R$ itself has a connected component $C$ not closed under $f(a,b,c) = a \wedge (b \vee c)$.
     - Claim A (unique minimum $\mathbf{m}_C$ & monotone descent via sum-of-weights minimization + OR-freeness peak elimination) and Claim B ($\mathbf{m}_C = \mathbf{0}$, every $0$-slice $C_i^0$ is an entire connected component of $R|_{x_i=0}$, hence IHSB$-$ and Horn): both airtight.
     - Subcase 2.1 ($C$ not Horn): Minimal $|u|+|v|$ pair with $u \wedge v \notin C$ forces $X \cup Y \cup Z = [n]$, $X, Y, Z \neq \emptyset$, downward neighbors $u' = u \setminus \{k\}, v' = v \setminus \{\ell\} \in C$ with $k, \ell \in X$, and **$u \wedge v \notin R$** (adjacent to $w_1 \in C$). Both $k = \ell$ (3-ary minor $R_3 \in \{B_1, B_4\}$) and $k \neq \ell$ (4-ary minor $R_4$, 3-branch case split yielding $B_1, B_4, B_2, B_3$) verified line-by-line.
     - Subcase 2.2 ($C$ Horn): Irredundant conjunction $\phi_C$ of prime implicates (every prime implicate of a Horn relation is Horn) contains a multi-implication $c^* = x \vee \bar{y}_1 \vee \cdots \vee \bar{y}_r$ ($r \ge 2$). Verified $s = \mathrm{cl}_C(Y) = \mathbf{1} \in C$ (using $d = s \wedge (t^{(1)} \vee t^{(2)}) \notin C$ and Claim B), existence of neighbor $\mathbf{1} \setminus \{y\} \in C$ with $y \in Y$, exact partition $\{x\}, \{y\}, Z_0, U, V, W$ of $[n]$ (carefully checking $x \notin V$ via $\psi_C = \phi_C \setminus \{c^*\}$ irredundancy — works cleanly even when any of $U, V, W$ is empty!), well-defined 3-ary minor $R_3(x,y,z)$ containing $\{000, 010, 001, 101, 111\}$ and omitting $011$ (unique preimage $q = p_z \oplus e_y \notin C$ is adjacent to $p_z \in C$, hence $q \notin R$), leaving via OR-freeness exactly $B_2$, $B_3$ (order $(y,x,z)$), or $B_5$ (order $(y,z,x)$). Airtight.
4. **Case 3 ($\mathcal{S}$ safely NAND-free, some $R \in \mathcal{S}$ not safely componentwise IHSB$+$):** Global bit-flip bijection $x \mapsto 1 - x$ (flipping constants $0 \leftrightarrow 1$ in constraints) preserves $\mathrm{Var}(C_i)$, hypercube connectivity, and CPS while swapping safely NAND-free $\leftrightarrow$ safely OR-free and safely componentwise IHSB$+$ $\leftrightarrow$ safely componentwise IHSB$-$. Reduces identically to Case 2. Airtight.

---

## 3. Exact Zero-Float Verification (`verify.py` & Independent Exhaustive Checks)

- Executed `.venv/bin/python -B -W error -u targets/schwerdtfeger-1312.4524-non-schaefer-cps/verify.py`: exited `0`, printed `PASS`.
- AST scan of `verify.py`: `0` floating-point literals, `0` true-division (`/`) operators, stdlib imports only (`collections.deque`, `itertools.{permutations, product}`).
- **Independent exhaustive $n = 4$ audit check:** Wrote an independent script scanning all $2^{16} = 65{,}536$ $4$-ary Boolean relations (beyond `verify.py`'s $n \le 3$ check): found `15,945` safely OR-free $4$-ary relations, of which `7,960` are not safely componentwise IHSB$-$, and **all `7,960 / 7,960`** have a $3$-ary minor permutation-equivalent to one of $\{B_1, B_2, B_3, B_4, B_5\}$ (`0` counterexamples, `0` minimal $4$-ary obstructions). Also confirmed `15` safely OR-free $2$-ary relations, all `15 / 15` safely componentwise IHSB$-$.

---

## 4. Minor Non-Blocking Erratum

- In `PROOF.md` line 158 (Lemma 6 base case $n = 2$), the prose enumeration *"Every OR-free subset of $\{0,1\}^2$ is either $\emptyset$, a singleton, a pair ..., or $\{00,01,10\}$ (NAND)"* omits three trivial IHSB$-$ subsets of $\{0,1\}^2$: $\{00, 01, 11\}$ ($\bar{x}_1 \vee x_2$), $\{00, 10, 11\}$ ($\bar{x}_2 \vee x_1$), and $\{00, 01, 10, 11\} = \{0,1\}^2$. All $15$ OR-free subsets of $\{0,1\}^2$ are trivially safely componentwise IHSB$-$ and are exhaustively verified by `verify.py` lines 233–237 (as well as the independent audit script). Non-blocking.

---

## 5. What Is NOT Established

- **No-constants variant (`nc-CPS`):** This proof settles the *with-constants* constraint-projection separation property (`dcp` of `arXiv:1312.4524v6` §6 / `diss.tex` Ch. 1 §8). The *no-constants* variant (`nc-CPS`, `arXiv:1510.06700v1` Ch. 2 §1.2) is a distinct notion and is not settled here.
- **Formalization & peer review:** This is a written proof with exact computational verification of finite base cases ($n \le 3$ in `verify.py`, $n = 4$ in independent audit) and all finite gadgets; it is **not** yet formalized in Lean 4 and has **not** undergone external peer review.
- **Novelty scope:** Novelty is outside the blind mathematical audit boundary and remains subject to Gate 2 / Gate 3 (`<1h` freshness) receipts.
