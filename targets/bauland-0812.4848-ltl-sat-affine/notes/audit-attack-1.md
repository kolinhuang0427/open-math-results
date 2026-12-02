# Gate 3 Blind Adversarial Audit (Pass 1): `bauland-0812.4848-ltl-sat-affine`

- **Auditor:** `attack-1` (Pro, blind — `notes/check-check-1.md` was NOT read)
- **Date (UTC):** `2026-12-02`
- **Target:** `targets/bauland-0812.4848-ltl-sat-affine/` (`Bauland–Schneider–Schnoor–Schnoor–Vollmer`, *FoSSaCS 2007* / `arXiv:0812.4848v1` / *LMCS* **5**(1:1), 2009 — Generalized LTL Satisfiability over Affine Clones $\mathcal{L}$ and $\mathcal{L}_0$)
- **Verdict:** **FAIL (Pass 1 — 4 surgical blocking defects `B1–B4`; core theorems, all 26/60 complexity classifications, NP monotone-breakpoint/squaring algorithm, $\mathsf{3SAT}$ reductions, and 4-phase stutter-clock/`AND` PSPACE architecture are genuine and cleanly repairable)**

---

## 1. Executive Summary & Overall Assessment

The underlying mathematical breakthroughs in `PROOF.md` are **genuine, novel, and non-trivial**:
1. **Primary-source fidelity & novelty:** Verified directly against `tools/.arxiv_cache/eprint/0812.4848/` (`prelim.tex L50–86`, `intro.tex L116–124, L176–188`, `concl.tex L4–36`, `p.tex L270–302`, `pspace.tex L20–27`), `notes/watch-4-prior-art.md`, `notes/novelty-gate2-watch-6.md`, and `tools/.arxiv_cache/eprint/2603.05055/main.tex L2316–2320` (March 2026 survey still explicitly listing `Bauland2008:LTL` under Open Problem *"The 'affine' mystery and recurring classification gaps"*). The 26/60 cell count (`6` pure-future non-$\{\mathsf{X}\}$ over $\mathcal{L}$, `4` $\mathsf{F}$-containing pure-future over $\mathcal{L}_0$, `16` $\mathsf{U}$-containing over $\mathcal{L}$) and honest disclosure of the `34` remaining open cells comply with Charter L15.
2. **Sound core engines:**
   - Theorem 1.1's monotone breakpoint decomposition + $\mathbb{F}_2$-affine subspace projection & repeated squaring works cleanly (modulo one off-by-one bound and one cluster-offset bound in `B3`).
   - Theorem 1.2 ($\mathsf{3SAT} \le_p \mathrm{SAT}(\{\mathsf{F}\}, \{\oplus, 1\})$) and Theorem 1.3 ($\mathsf{3SAT} \le_p \mathrm{SAT}(\{\mathsf{F}\}, \{\oplus\})$ via $\Phi_{\mathrm{order}}(\mathrm{clk}, y_i)$) are mathematically airtight across all $\sup(\mathrm{clk})$ cases (modulo the $\mathcal{L}_0$ base-independence proof error `B4`).
   - Theorem 2.1's 4-phase stutter clock, plateau constancy, phase gating, and layered stutter-invariant `AND` gadget $(a\,\mathsf{U}\,c_2)$ are genuinely sound — **however**, Theorem 2.2 has a **fatal soundness loophole (`B1`)** that makes *every* compiled instance trivially satisfiable (reproduced live against `verify.py`!) and a **non-polytime `LFSR` primitive-polynomial dependency (`B2`)**.

All four blocking defects (`B1–B4`) have crisp, short, exact fixes detailed below.

---

## 2. Blocking Defects (`B1–B4`)

### `B1` (CRITICAL SOUNDNESS EXPLOIT): Unconstrained `is_acc` at phase $c_2$ makes every Theorem 2 reduced formula trivially satisfiable (`PROOF.md L93`, `verify.py L909`)

- **Location:** `PROOF.md L81–83, L89, L93` and `verify.py L815, L824, L831–835, L909`.
- **Defect:** The acceptance indicator `is_acc` ($g_{\mathrm{acc}}$) is an `AND`-gate variable constrained *only* by:
  1. plateau-constancy on $P_{\mathrm{cur}} := 1 \oplus c_2$ (`c_3 \lor c_0 \lor c_1`), and
  2. $(c_0 \implies \mathrm{is\_acc} = (a \mathbin{\mathsf{U}} c_2))$.
  Neither invariant constrains $\mathrm{is\_acc}(t)$ when $c_2(t) = 1$ (at $c_2(t) = 1$, $P_{\mathrm{cur}}(t) = 0$, so $P_{\mathrm{cur}} \oplus (w \mathbin{\mathsf{U}} (1 \oplus P_{\mathrm{cur}})) \oplus ((1 \oplus w) \mathbin{\mathsf{U}} (1 \oplus P_{\mathrm{cur}})) = 0 \oplus 1 \oplus 1 = 0$ holds vacuously for *any* value of $w(t)$!). Yet `PROOF.md L93` (and `verify.py L909`) adds ungated $\mathsf{G}\mathsf{F}(\mathrm{is\_acc})$ directly to $\mathrm{Cond}$.
- **Explicit counterexample / live exploit:** For **any** rejecting input $x \notin L$, construct the period-4 trace executing an honest 4-phase clock $c_0 c_1 c_2 c_3 \dots$, pinning `cur = buf = q_rej` permanently, setting all other `AND` gates to their honest values, and setting **`is_acc(t) = 1` at every $c_2$-state ($c_2(t) = 1$)** and `is_acc(t) = 0` at every $c_3, c_0, c_1$-state. Every invariant in `PROOF.md` and `verify.py` holds at all $t \ge 0$, and $\mathsf{G}\mathsf{F}(\mathrm{is\_acc})$ holds because $c_2$ holds infinitely often.
  - **Direct verification against `verify.py`:** Compiling the rejecting input `(0, 0)` with `verify.compile_2cell_dtm_to_U((0, 0))` and evaluating `verify.eval_ltl_lasso(phi_rej, cheat_trace, pref)[0]` returned **`1`** (SAT!).
  - *(Note: `verify.py` Suite 3 missed this because it evaluated the compiled LTL formula only on the accepting input `(1, 1)` (`L941–981`) and tested rejecting inputs only on an abstract Python transition simulator (`L985–1011`).)*
- **Surgical fix:**
  1. In `PROOF.md L93`, add the single phase-gating invariant $(c_2 \implies \mathrm{is\_acc} = 0)$, i.e. $((1 \oplus \mathrm{is\_acc}) \mathbin{\mathsf{U}} (1 \oplus c_2)) = 1$, to $\mathrm{Cond}$. Then $\mathsf{G}\mathsf{F}(\mathrm{is\_acc})$ forces infinitely many $t \ge T^*$ with $\mathrm{is\_acc}(t) = 1$ and $c_2(t) = 0$, hence inside $(1 \oplus c_2)$-plateaus (`c_3^+ c_0^+ c_1^+`), where plateau-constancy forces $\mathrm{is\_acc} = 1$ at $c_0$, forcing $q = q_{\mathrm{acc}}$. (For completeness, set $\mathrm{is\_acc}(t) = 0$ whenever $c_2(t) = 1$.)
  2. In `verify.py` Suite 3, add `invs.append(gate_eq0(c[2], g_acc))`, set `g_acc = 0` at `phase == 2` in the accepting witness trace, and add a negative regression check verifying that the `c_2`-cheat trace on rejecting input `(0, 0)` evaluates to `0`.

*(Audit check across all other variables/phases in Theorem 2: no other `cur`/`buf`/`AND`-gate variable is referenced in an ungated $\mathsf{G}\mathsf{F}(\cdot)$ or read during its unconstrained phase (`c_2` for `cur`/`g`, `c_0` for `buf`); fixing `is_acc` at `c_2` closes the phase-gating loophole completely.)*

---

### `B2` (NON-POLYTIME REDUCTION DEPENDENCY): `LFSR` primitive-polynomial construction in Theorem 2.2 (`PROOF.md L88, L92, L97`)

- **Location:** `PROOF.md L88, L92, L97`.
- **Defect:** `L88` defines a $K$-bit `LFSR` step counter *"using a primitive polynomial over $\mathbb{F}_2$ of period $2^K - 1 > |Q| \cdot S \cdot 2^S$ ($K = O(S)$)"* inside a claimed **polynomial-time** reduction establishing $\mathbf{PSPACE}$-hardness. No deterministic polynomial-time algorithm is known to construct a *primitive* polynomial of arbitrary degree $K = \Theta(S(n))$ over $\mathbb{F}_2$ (testing primitivity of an irreducible degree-$K$ polynomial requires factoring $2^K - 1$; Shoup 1992 only gives deterministic polynomial-time construction of *irreducible* polynomials, whose periods can be proper divisors of $2^K - 1$). Thus the reduction as stated is not proved to run in polynomial time.
- **Surgical fix (100% deterministic $O(S)$-time using the already-built stutter-`AND` gates!):**
  Replace the $K$-bit `LFSR` with a standard **$K$-bit binary ripple-carry counter** ($K := \lceil \log_2(|Q| \cdot S \cdot 2^S + 2) \rceil = O(S)$):
  - Set $\mathrm{carry}_0 := 1$; for $j = 0, \dots, K-1$, compute $\mathrm{inc}_j := \mathrm{cnt}_j \oplus \mathrm{carry}_j$ and $\mathrm{carry}_{j+1} := \mathrm{cnt}_j \land \mathrm{carry}_j$ ($K$ layered stutter-`AND` gates, all plateau-constant on $1 \oplus c_2$ within the same single $c_0^+ c_1^+$ plateau!).
  - Define $\mathrm{ok\_cnt} := 1 \oplus \mathrm{carry}_K$ (which is $0$ iff $\mathrm{cnt} = 2^K - 1$) and reset $\mathrm{next\_cnt}_j := (1 \oplus \mathrm{is\_acc}) \land \mathrm{inc}_j$ ($K$ gates, giving $0^K$ whenever $q = q_{\mathrm{acc}}$ — note `is_acc` takes precedence over `carry_K`!).
  - For each non-halting $(q, a) \in (Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}) \times \{0, 1\}$, set $\mathrm{fire}_{q, a} := (\mathrm{is}_q \land \mathrm{ok\_cnt}) \land (\mathrm{sym} \oplus (1 \oplus a))$ where $\mathrm{sym} := \bigoplus_{i=0}^{S-1} (\mathrm{head}_i \land \mathrm{tape}_i)$, and set $\mathrm{is\_trap} := 1 \oplus \mathrm{is\_acc} \oplus \bigoplus_{q, a} \mathrm{fire}_{q, a}$. Because `is_acc` and all `fire_{q, a}` are mutually exclusive for every bit-vector `(s, head, tape, cnt)`, `is_trap = 1` iff $q = q_{\mathrm{rej}}$, invalid $s \ge |Q|$, or ($q \neq q_{\mathrm{acc}}$ and $\mathrm{cnt} = 2^K - 1$), cleanly trapping to $q_{\mathrm{rej}}$ forever. From any arbitrary starting state (even with corrupted `head`), `cnt` strictly increments until either $q_{\mathrm{acc}}$ is visited within $\le 2^K$ ticks (resetting to exact $(q_0, x, \mathrm{head}=e_0, \mathrm{cnt}=0^K)$) or `carry_K = 1` traps to $q_{\mathrm{rej}}$ forever.
  - Also update `verify.py` Suite 3 (or add a ripple-carry 2-cell DTM test) so `verify.py` matches the repaired counter construction.

---

### `B3` (OFF-BY-ONE CYCLE LENGTH BOUND + CLUSTER OFFSET BOUND): Theorem 1.1 (`PROOF.md L29, L30, L32`)

- **Location:** `PROOF.md L29, L30, L32`.
- **Defect 1 (hard counterexample to `< 2^D`):** `L30` claims that in the final tail $[b_q + 1, \infty)$ when $I_\infty = \emptyset$, a satisfying trace exists iff $S_{\text{cyc}}$ returns to itself in $1 \le \Delta_{\text{cyc}} < 2^D$ steps, and `L32` bounds all guessed gaps by $\Delta' < 2^D$.
  - **Explicit counterexample:** Let $\varphi := \mathsf{G}(x \oplus \mathsf{X} x)$ ($v = 1$, $d = 1$, $D = v d = 1$, $2^D = 2$, $I_\infty = \emptyset$). The transition graph $R_{\text{tail}} = \{(0, 1), (1, 0)\}$ on $\mathbb{F}_2^1$ is a single directed 2-cycle: **no** non-empty cycle of length $< 2^D = 2$ exists; the shortest cycle has length **$2 = 2^D$** (in general, a simple non-empty cycle in a $2^D$-vertex digraph can have length up to **$2^D$**, not $2^D - 1$).
  - **Direct verification against `verify.py`:** `verify.verify_np_certificate_FGX(G(x ^ X x), 1, [-1], (0, [], 1))` returns **`False`**, while `d_cyc = 2 == 2^D` returns **`True`**.
- **Defect 2 (within-cluster offset bound & `L29`/`L32` mismatch):**
  - `L32` states *"plus the cluster overlaps (integers $\le d$)"*, whereas `L25` merges $[0, 0]$ and $[\max(0, c_u - d + 1), c_u]$ whenever $a_{m+1} \le b_m + d + 1$: e.g., $c_1 = 0$ ($[0,0]$, $b_1 = 0$) and $c_2 = 2d$ ($[d+1, 2d]$, $a_2 = d + 1$) satisfy $a_2 \le b_1 + d + 1$, giving interval gap $a_2 - b_1 = d + 1 > d$ and cutoff separation $c_2 - c_1 = 2d > d$!
  - `L29` states $\Delta'_m < 2^D + d + 1$ while `L32` restricts gaps to $\Delta' < 2^D$, without explaining why a shortened gap $\Delta'_m < d$ (down to $0$) still reconstructs a valid trace.
- **Surgical fix:**
  1. In `L30` and `L32`, change the tail cycle bound to **$1 \le \Delta_{\text{cyc}} \le 2^D$** when $I_\infty = \emptyset$ (still $D + 1 = O(D)$ bits in binary; $\Delta_{\text{cyc}} \in [0, 2^D - 1]$ when $I_\infty \neq \emptyset$).
  2. In `L29` and `L32`, unify between-cluster gaps to $\Delta'_m \in [0, 2^D - 1]$ (noting in 1–2 sentences that even when $\Delta'_m < d$, placing $B_{m+1}$ at $a'_{m+1} := b_m + 1 + \Delta'_m$ keeps $b_m + d \le a'_{m+1} + d - 1 \le c'_{\text{next}}$, so shift-consistency of $R_{\text{gap}, m}^{\Delta'_m}$ forces overlapping extended windows to agree and preserves $y_s(t + j) = 1$ on $B_m$), and replace *"cluster overlaps (integers $\le d$)"* in `L32` with within-cluster consecutive cutoff differences $c_{u+1} - c_u \in \{1, \dots, 2d\}$ (equivalently $a_{m+1} - b_m \le d + 1$).

---

### `B4` (FALSE POST-LATTICE CLAIM): Base independence for $\mathcal{L}_0$ (`PROOF.md L9`)

- **Location:** `PROOF.md L9`.
- **Defect:** `L9` claims: *"For any finite $B$ with $[B] = \mathcal{L}_0$, every $f \in B$ is $x_1 \oplus \dots \oplus x_r$ ($r \ge 1$) and at least one $g \in B$ has even essential arity $k \ge 2$ (as $B \not\subseteq \mathcal{L}_2$)."*
- **Explicit counterexample:** Let $B := \{x \oplus y \oplus z, \; \mathbf{0}\}$. Clearly $[B] = \mathcal{L}_0$ (since $g(x, y, \mathbf{0}) = x \oplus y$ and $g(x, x, x) = x$), yet $B$ contains the $0$-ary constant $\mathbf{0}$ ($r = 0$, violating $r \ge 1$) and **zero** functions of even essential arity $k \ge 2$! (`B \not\subseteq \mathcal{L}_2` only yields a function in $B$ of *even* essential arity $k \ge 0$, which may be $k = 0$, i.e. constant $\mathbf{0}$.)
- **Surgical fix (2-case proof):** Every $f \in B \subseteq \mathcal{L}_0$ has the form $x_{i_1} \oplus \dots \oplus x_{i_r}$ ($r \ge 0$), and since $[B] = \mathcal{L}_0 \not\subseteq \mathcal{I}_0$, $B$ contains some $g \in B$ of essential arity $k \ge 2$.
  - *Case 1:* Some $g \in B$ has **even** essential arity $k \ge 2$. Identifying $k - 1$ essential coordinates with $y$ (and any dummy coordinates with $x$) yields $\mathrm{xor}_B(x, y) := g(x, y, \dots, y) \equiv x \oplus y$ ($1$ copy of $x$, $k - 1$ copies of $y$). Substituting $\mathrm{xor}_B$ into each $E$-node of the depth-$\lceil \log_2 m \rceil$ balanced tree $\mathrm{Tree}_E(\Psi_1, \dots, \Psi_m)$ (whose leaves $\Psi_j$ have $O(1)$ size) multiplies child occurrences by at most $k^3$ per level, giving total size $O_B(m^{1 + 3\log_2 k}) = \mathrm{poly}(m)$.
  - *Case 2:* Every $g \in B$ of essential arity $\ge 2$ has **odd** essential arity $k \ge 3$. Since $B \not\subseteq \mathcal{L}_2$, $B$ must contain a function of even essential arity $0$, namely the constant $\mathbf{0}$! Plugging $\mathbf{0}$ into $k - 2$ essential coordinates (and dummy coordinates) of $g$ yields $\mathrm{xor}_B(x, y) := g(x, y, \mathbf{0}, \dots, \mathbf{0}) \equiv x \oplus y$ in which $x$ and $y$ each occur **once** (linear blowup!).

---

## 3. Non-Blocking Polish Notes (`N1–N5`, recommended for Pass 2)

1. **`N1` (`PROOF.md L8`, $\mathcal{L}$ base independence $k=2, c=1$ case):** Explicitly note that if the essentially $\ge 2$-ary $g \in B$ has $k = 2, c = 1$ (e.g. $B = \{x \oplus y \oplus 1, \mathbf{0}\}$), there are no extra coordinates to plug constants into; instead $\mathrm{xor}_B(x, y) := \neg_B(g(x, y))$ (where single-occurrence $\neg_B(z)$ always exists for $[B] = \mathcal{L}$, e.g. $g(z, \mathbf{0}_B)$) gives single-occurrence $x \oplus y$.
2. **`N2` (`PROOF.md L19`):** Add one sentence noting that for arbitrary finite $[B] \subseteq \mathcal{L}$, expanding each connective $f \in B$ into its $\mathbb{F}_2$-affine sum $x_{i_1} \oplus \dots \oplus x_{i_r} \oplus c$ translates $\varphi$ to $\mathrm{L}(\{\mathsf{F}, \mathsf{G}, \mathsf{X}\}, \{\oplus, 1\})$ in linear time $O_B(|\varphi|)$.
3. **`N3` (`PROOF.md L69–72`):** Briefly clarify that $\mathsf{G}\alpha_j$ is monotone non-decreasing (equal to $0^\omega$ iff $\alpha_j = 0$ i.o., in which case $\Psi_j \equiv 0^\omega$), so $(S, 0) \models \mathsf{F}\Psi_j$ forces $\mathsf{G}\alpha_j \not\equiv 0^\omega$, i.e. $\exists T_j, \forall t \ge T_j,\, \alpha_j(t) = 1$, and taking $T^* := \max_j T_j$ yields the stated tail invariant.
4. **`N4` (`PROOF.md L89, L96`):**
   - In `L89`, clarify that the list `Cond` has $O(S)$ invariants of total size $O(S)$ and balanced `Tree_E` produces $\Phi_{\mathrm{master}}$ of polynomial size **$O(S^2)$** (not $O(S)$).
   - In `L96`, align `prefix=60, period=12` with `verify.py` Suite 3's actual output (`pref=108, period=12` when `n_conds=92`, or whatever `pref` results after `B1`/`B2` fixes).
5. **`N5` (`verify.py` hygiene):**
   - `verify.py L257–261` contains a dead no-op loop (`for bits in range(...): pass`) inside Suite 1's UNSAT branch — replace with an actual exhaustive small-trace UNSAT check of `phi_L` and `phi_L0` for `nv=2, m=2` or remove the dead code.
   - Add a `Suite 2` regression test on $\mathsf{G}(x \oplus \mathsf{X} x)$ confirming `d_cyc = 2 == 2^D` succeeds while `d_cyc = 1` fails.

---

## 4. Direct Verification Log

All scripts executed directly under `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`:
1. **External AST audit of `verify.py`:** `1121` lines, `0` floats, `0` `/` or `//`, `0` `random`, imports only `ast`, `itertools` (`open` used only in Suite 0 self-AST audit).
2. **Direct execution of `verify.py`:** `2.88s` real (`2.01s` user, `0.19s` sys), exit `0`, `ALL VERIFICATION SUITES PASS` (Suites `0–4`).
3. **Adversarial counterexample & exploit verification:**
   - `B1` exploit on rejecting input `(0, 0)` in `verify.compile_2cell_dtm_to_U((0, 0))`: `eval_ltl_lasso(phi_rej, cheat_trace, pref)[0] = 1` (**PASSES compiled formula despite rejecting input!**).
   - `B3` counterexample on $\mathsf{G}(x \oplus \mathsf{X} x)$ ($D = 1, 2^D = 2$): `verify_np_certificate_FGX(..., d_cyc=1) = False`, `verify_np_certificate_FGX(..., d_cyc=2) = True`.


---

# Gate 3 Adversarial Audit (Pass 2): `bauland-0812.4848-ltl-sat-affine`

- **Auditor:** `attack-1` (Pro)
- **Date (UTC):** `2026-12-02`
- **Target revision reviewed:** `#2455` (`PROOF.md` `114`L, `verify.py` `1,098`L)
- **Verdict:** **PASS (all Pass-1 blocking defects `B1–B4` verified resolved; 2 explicit 1-line pre-promotion hygiene edits `P1–P2` flagged below)**

## 1. Resolution of Pass-1 Blocking Defects (`B1–B4`) & Nits (`N1–N5`)

- **`B1` (RESOLVED):** `PROOF.md L94, L97–98` and `verify.py L824, L938–939` added the phase-gating invariant $(c_2 \implies \mathrm{is\_acc} = 0)$ (`gate_eq0(c[2], g_acc)`) and zeroed `g_acc` at `phase == 2` on the accepting witness trace.
  - *Independent adversarial verification:* Stress-tested `verify.compile_2cell_dtm_to_U(inp)` across all 3 rejecting inputs `(0,0), (0,1), (1,0)` × all 4 cheat phases `0,1,2,3` using an **honest 4-step ripple-carry counter cycle** (`per = 16`, `cnts = [(0,0),(1,0),(0,1),(1,1)]`) so that every non-`c_2` invariant holds identically: **`12/12` exploits rejected (`eval_ltl_lasso == 0`)**.
- **`B2` (RESOLVED):** `PROOF.md L90–93, L97–98` and `verify.py L770–990` replaced the `LFSR` primitive-polynomial counter with a deterministic $O(S)$-gate $K$-bit binary ripple-carry counter ($K := \lceil \log_2(|Q| \cdot S \cdot 2^S + 2) \rceil = O(S)$, $\mathrm{carry}_0 := 1$, $\mathrm{inc}_j := \mathrm{cnt}_j \oplus \mathrm{carry}_j$, $\mathrm{carry}_{j+1} := \mathrm{cnt}_j \land \mathrm{carry}_j$, $\mathrm{ok\_cnt} := 1 \oplus \mathrm{carry}_K$, `is_acc` taking priority and resetting `next_cnt = 0^K`, `is_trap` mutually exclusive with `is_acc` and all `fire_{q,a}`). Eliminates all non-polytime algebraic dependencies cleanly.
- **`B3` (RESOLVED):** `PROOF.md L31–32, L34` and `verify.py L758–760` corrected the tail cycle bound to $1 \le \Delta_{\mathrm{cyc}} \le 2^D$ for $I_\infty = \emptyset$ (with explicit $\mathsf{G}(x \oplus \mathsf{X} x)$ regression check), unified interior gaps to $\Delta'_m \in [0, 2^D - 1]$ with the exact shift-consistency & earliest-cutoff proof ($c'_{\text{next}} = a'_{m+1} + d - 1 \ge b'_m + d$), and corrected within-cluster cutoff differences to $c_{u+1} - c_u \in \{1, \dots, 2d\}$.
- **`B4` (RESOLVED):** `PROOF.md L9–11` replaced the false even-arity claim for $\mathcal{L}_0$ with the complete 2-case proof (even essential arity $k \ge 2 \implies O_B(m^{1 + 3\log_2 k})$; else $\mathbf{0} \in B$ and odd $k \ge 3 \implies$ linear $g(x, y, \mathbf{0}, \dots, \mathbf{0})$).
- **`N1–N5` (RESOLVED):** Linear base expansion added at `L21`, monotone non-decreasing $\mathsf{G}\alpha_j$ note added at `L72`, `O(S^2)` master-formula size & `period=12` aligned at `L91, L97`, dead no-op loop in `verify.py` Suite 1 replaced by `256` actual `nv=2, m=2` trace checks (`L257–268`).

## 2. Direct Pass-2 Verification Log

- **Direct execution (`verify.py` `1,098`L):** `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/bauland-0812.4848-ltl-sat-affine/verify.py` -> `exit 0`, `4.22s` real (`3.00s` user, `0.31s` sys), `31,195,136` B (`~29.8 MiB`) max RSS, Suites `0–4` `ALL VERIFICATION SUITES PASS`.
- **External AST & hygiene audit:** `lines=1098`, `floats=[]`, `divs=[]`, `fdivs=[]`, `imports=[(8, 'ast'), (9, 'itertools')]`, `pycache_hits=[]`.
- **Independent adversarial check:** `12/12` honest-counter phase-cheat traces across `(0,0), (0,1), (1,0)` × phases `0..3` rejected (`0`).

## 3. Two Tiny Pre-Promotion Hygiene Edits (`P1–P2`, non-blocking — 1-line each)

1. **`P1` (`PROOF.md L8` — $k \ge 3, c = 1$ wording slip):** `L8` currently says *"if $k \ge 3$ or $c = 0$, plug $\mathbf{0}_B$ into all extra essential (and dummy) coordinates to obtain $x \oplus y$ directly, while if $k = 2, c = 1$ ..., set $\mathrm{xor}_B(x, y) := \neg_B(g(x, y))$."* When $k \ge 3$ and $c = 1$ (e.g. $x_1 \oplus x_2 \oplus x_3 \oplus 1$), plugging $\mathbf{0}_B$ gives $x \oplus y \oplus 1$, not $x \oplus y$. Clean 1-line replacement:
   > For any essentially $\ge 2$-ary $g(x_1,\dots,x_k) = x_1 \oplus \dots \oplus x_k \oplus c \in B$, set $\neg_B(z) := g(z, \mathbf{1}_B, \mathbf{0}_B, \dots, \mathbf{0}_B)$ if $c = 0$ and $g(z, \mathbf{0}_B, \dots, \mathbf{0}_B)$ if $c = 1$; then set $\mathrm{xor}_B(x, y) := g(x, y, \mathbf{0}_B, \dots, \mathbf{0}_B)$ if $c = 0$, and $\neg_B(g(x, y, \mathbf{0}_B, \dots, \mathbf{0}_B))$ (or $g(x, y, \mathbf{1}_B, \mathbf{0}_B, \dots, \mathbf{0}_B)$ when $k \ge 3$) if $c = 1$.
2. **`P2` (`verify.py L957` — tighten `c_2`-cheat negative trace):** `build_dtm_trace((0, 0), [(1, 1, 1, 1)], cheat_acc_at_c2=True)` uses a length-1 constant-counter sequence where `bk0 = nk0` also fails; changing `[(1, 1, 1, 1)]` to the honest 4-step counter cycle `[(1, 1, 0, 0), (1, 1, 1, 0), (1, 1, 0, 1), (1, 1, 1, 1)]` cleanly isolates `gate_eq0(c[2], g_acc)` (already independently verified returning `0` above).
