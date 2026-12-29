# Independent Adversarial Counterexample Hunt (`audit-3`, Pro `auto`)

- **Target:** `cao-1403.1515-interval-editing-fpt` (`arXiv:1403.1515v2` / *SODA 2016* / *CSR 2023* `2001.06867v2`)
- **Blind inputs audited (did NOT read `audit-1` or any other `notes/` files):**
  - `TARGET.md` (`a786c257addbe9fd3f9178384d14383fe6ea76a64ec77f388998991f9e29bbfe`)
  - `notes/attack-1-proof.md` (`2434ebe1fb4f6de85e3f04fc5b2da105845cab2c9f6ce1f273b6733b24f03aa0`)
  - `notes/attack-1-verify.py` (`f44eb6358d99904ef3c85dbf7324454f7aeec2e5f2ac9645d41fafcb99371dfb`, re-run exit `0`)
  - Primary source `arXiv:1403.1515v2` (`5.decomp.tex`, `6.caws.tex`, `7.algs.tex` checked in scratch dir)
- **Date:** `2026-12-29`

## Verdict: **`ADV BREAK` (4 explicit concrete counterexamples `A1–A4` + 1 minor justification slip `A5`; ALL surgical/repairable — core FPT theorem & Theorems 1A, 1B', 2', 3A, 3A', and corrected 3B SURVIVED 2,200+ adversarial stress tests!)**

---

## 1. Explicit Concrete Counterexamples Found (`A1–A4`)

### `A1` (Blocking proof bug): Fact 2.1(4) (`attack-1-proof.md:L71`) $\to$ Theorem 3B Step 1(iii) (`L208`)
- **Faulty claim:** Processing $s \in SI(Q)$ in **nondecreasing order of $(\max_{v \in N_Q(s)} \mathrm{left}(v),\, \min_{v \in N_Q(s)} \mathrm{right}(v))$** (copied from Cao `6.caws.tex:L138`) guarantees the very first module $s$ placed in $SP(Q)$ has no $s' \in SP(Q) \setminus \{s\}$ with $[\mathrm{left}(s'), \mathrm{right}(s')] \subsetneq [\mathrm{left}(s), \mathrm{right}(s)]$.
- **Why it breaks:** $[3, 7] \subsetneq [1, 10]$, yet $(1, 10) < (3, 7)$ in nondecreasing lexicographic order!
- **Explicit minimal counterexample (`TEST_B_ORDER_BUG`, $n = 18$):** Interval model on bags $[-1, 12]$ with $b_i = [i, i+1]$ ($i = -1, \dots, 11$), $c_1 = [1, 10]$, $u_{\mathrm{in}} = [3, 7]$, $x_{\mathrm{brk}} = [2, 4]$, plus two pendant simplicial vertices $s_1$ ($N_Q(s_1) = \{c_1\} \implies [\mathrm{left}(s_1), \mathrm{right}(s_1)] = [1, 10]$) and $s_2$ ($N_Q(s_2) = \{c_1, u_{\mathrm{in}}\} \implies [\mathrm{left}(s_2), \mathrm{right}(s_2)] = [3, 7]$).
  - Mechanically verified: `n=18`, `prime=True`, `chordal=True`, `c45=None`, `(1, 10) < (3, 7) == True`, and `s2` is adjacent to `u_in`!
  - Under Fact 2.1(4)'s literal order, $s_1$ is placed into $SP(Q)$ **before** $s_2$, leaving $s_2 \in SP(Q) \setminus \{s_1\}$ adjacent to $u_{\mathrm{in}} \in IN(F_1)$ — directly violating Theorem 3B Step 1(iii) and Zero Leakage Claim (1)/(2).
- **Surgical fix:** Sort $SI(Q)$ by **nondecreasing cyclic bag-interval span** $|\bigcap_{v \in N_Q(s)} \mathrm{bags}(v)|$ (equivalently, on a caterpillar, nonincreasing $\mathrm{left}(s)$ then nondecreasing $\mathrm{right}(s)$), which genuinely forbids $[\mathrm{left}(s'), \mathrm{right}(s')] \subsetneq [\mathrm{left}(s), \mathrm{right}(s)]$ in linear time (bucket sort by span length $1 \dots |\mathcal{C}|$).

### `A2` (Blocking algorithm/proof bug): Fact 2.1(3) (`L70`) & Step 2.3 (`L354`) omit `rising sun`
- **Faulty claim:** When $Q$ is chordal, $Q - SI(Q)$ is a single clique, and $Q$ is not an interval graph, $Q$ contains an induced **`net` or `sun`** ($6$ modules, $15$ branched pairs).
- **Explicit minimal counterexample (`TEST_A_rising_sun`, $n = 7$, $12$ edges):** The **`rising sun`** graph: $K_4$ on $\{1, 2, 4, 5\}$ plus three simplicial vertices $0 \sim \{1, 4\}$, $3 \sim \{2, 5\}$, $6 \sim \{4, 5\}$.
  - Mechanically verified: `prime=True`, `chordal=True`, `interval=False`, `SI=[0, 3, 6]`, `non_SI=[1, 2, 4, 5]`, `Q_minus_SI_is_clique=True`, and **`has_net_or_sun=False`**!
  - Exhaustive enumeration of all minimal split non-interval graphs on $\le 7$ vertices confirms **exactly 3** exist: `net` ($n=6, m=6$), `sun` ($n=6, m=9$), and **`rising sun`** ($n=7, m=12$).
- **Surgical fix:** Change `"net or sun"` (size $6$, $15$ pairs) in Fact 2.1(3) and Step 2.3 to **`net`, `sun`, or `rising sun`** ($\le 7$ modules, $\le 21$ pairs, $O(n^7)$ or $O(n^3)$ AT-based detection — leaves $B(k) \le 400(k+2)^2$ unchanged).

### `A3` (Blocking proof bug): Theorem 3B Step 4 Splicing Rule (4) (`attack-1-proof.md:L316`) wrong $\eta$-bound
- **Faulty claim:** For $M_i \in U_{\mathrm{mid}} \cap SI(Q)$ at bag $\ell_i = \ell_{\mathrm{use}}$ with $M_i \in X_{\mathrm{use}}$, set center $\rho_i = \xi - 2\epsilon - \eta$ *"for tiny $\eta > 0$ smaller than the gap between $\xi - 2\epsilon$ and $\phi_L(\ell_{\mathrm{use}} - \tfrac{2}{3})$"* (and symmetrically for $Y_{\mathrm{use}}$).
- **Why it breaks:** By Rule (3), any clique module $w \in X_{\mathrm{use}} \cup Z_{\mathrm{use}}$ with $\mathrm{left}(w) = \ell_{\mathrm{use}}$ has left endpoint $\ell_w = \phi_L(\ell_{\mathrm{use}} - \tfrac{1}{3}) > \phi_L(\ell_{\mathrm{use}} - \tfrac{2}{3})$. Picking $\eta$ between $(\xi - 2\epsilon) - \phi_L(\ell_{\mathrm{use}} - \tfrac{1}{3})$ and $(\xi - 2\epsilon) - \phi_L(\ell_{\mathrm{use}} - \tfrac{2}{3})$ places $\rho_i < \ell_w$, **deleting uncut edges between $M_i$ and $w$**!
- **Explicit minimal counterexample (`TEST_C_ETA_BUG` & `TEST_4_DDAG_SPLICE`):** On an explicit $\ddag_d$ instance ($c_1 \neq c_2$, $W = 7 > \#s = 5$, $\ell_{\mathrm{use}} = 5$) with $u = [3,5]$ ($w=10$), $z = [4,7]$ ($w=1$), $m_x = [5,6]$ ($w=1$, $\mathrm{left}(m_x) = 5 = \ell_{\mathrm{use}}$), $y_r = [6,7]$ ($w=2$), and simplicial $M_i = C_4$ ($w=4$) at bag $5$: the unique optimal bag-5 tripartition has $X = \{u, m_x, M_i\}, Y = \emptyset, Z = \{z\}$ (cost $9$, total with $C_4$ fix $= 10$).
  - Using $\rho_i = \tfrac{1}{2}(\phi_L(5 - \tfrac{2}{3}) + \phi_L(5 - \tfrac{1}{3}))$ (strictly satisfying the proof's stated $\eta$-bound!) drops all $4$ edges $M_i \times m_x$, inflating `sym_diff(G, G'')` from `10` to **`14`**!
  - Using fixed $\eta < (\xi - 2\epsilon) - \phi_L(\ell_{\mathrm{use}} - \tfrac{1}{3})$ (and symmetrically $\eta < \phi_R(\ell_{\mathrm{use}} + \tfrac{1}{3}) - (\xi + 2\epsilon)$ for $M_i \in Y_{\mathrm{use}}$) recovers exact `is_interval(G'') == True` and `sym_diff(G, G'') == 10`!

### `A4` (Blocking verifier bug): `attack-1-verify.py` False Negative on Long-Hole Olive-Ring (`L2158–2230`) + Non-Minimal `whipping top` (`L2319`)
- **Explicit counterexample (`BREAK_VERIFY_PY_STEP3_OLIVE_RING`, $N = 76$, $k = 2$):** Prime non-chordal olive-ring consisting of a $26$-cycle $0, \dots, 25$ (module sizes $3$ everywhere except modules $2, 13, 14$ of size $1$) plus a $\dagger_3$ caw ($c$ of size $3$ adjacent to $\{1, 2, 3\}$, shallow terminal $s$ of size $1$ adjacent only to $c$). Shortest hole length is $25 \ge 8k + 8 = 24$, and true $\mathrm{opt}(G) = 2$ (delete $(13, 14)$ + **add** $(s, 2)$ — verified `is_interval(sol2) == True`).
  - `attack-1-verify.py`'s `fpt_interval_editing(adj, 2)` returns **`None` (FALSE NEGATIVE)** because `L2158` only enters Step 3 when `hole is None` and jumps directly to Step 4.2 (pure deletion) whenever `len(hole) >= 8k + 8`, even when $SP(Q) \neq \emptyset$! *(Note: `attack-1-proof.md` §7 correctly runs Step 3 whenever $SP(Q) \neq \emptyset$ before Step 4; this bug is in `attack-1-verify.py`'s implementation.)*
- **Non-minimal `whipping top` (`attack-1-verify.py:L2319`):** Deleting vertex `4` from the hardcoded 7-vertex graph at `L2319` leaves a non-interval 6-vertex graph (`net`), so `L2319` does not test the true minimal `whipping top`.

### `A5` (Minor proof justification slip): Theorem 3B Step 3 (`attack-1-proof.md:L250`)
- `L250` asserts `"every v in N_G(s) covers [\pi_L, \pi_R] (since v ~_{G'} u_0 and v ~_{G'} v_0)"`. Touching $I^*_{u_0}$ and $I^*_{v_0}$ alone does not force $[\pi_L, \pi_R] \subseteq I^*_v$ if $\pi_L < \ell^*_v \le r^*_{u_0}$ or $\ell^*_{v_0} \le r^*_v < \pi_R$.
- **True justification (already proved in Step 2!):** $I^*_v \supseteq [r^*_{b_{p+2}}, \ell^*_{b_{q-2}}]$, and since $r^*_{b_{p+2}} < r^*_{b_{p+3}} < \ell^*_{u_0} < \pi_L < \pi_R < r^*_{v_0} < \ell^*_{b_{q-3}} < \ell^*_{b_{q-2}}$, we indeed get $[\pi_L, \pi_R] \subset (r^*_{b_{p+2}}, \ell^*_{b_{q-2}}) \subseteq I^*_v$.

---

## 2. Adversarial Stress-Test Summary Across All 5 Pillars (All Passed!)

Executed via three independent scratch scripts (`adv_hunt_1.py`, `adv_hunt_2.py`, `adv_hunt_3.py` in conversation scratch dir; repo untouched):

| Pillar | Adversarial Stress Suite | Result |
|---|---|---|
| **Theorem 1A** (Unconditional clique module preservation) | `273` random graphs ($n \le 7$, $C_4$-containing, $1$–$2$ blown-up cliques of size $2$–$3$) checked against exact B&B `opt` for **both** Part 1 (every opt preserves clique modules as cliques) and Part 2. | **`PASS` (`0/273` breaks)** |
| **Lemma 1B'** (Conditional non-clique module preservation) | `274` adversarial graphs with disconnected ($2K_2$), $\overline{K_2}$, $C_4$, $C_5$, and `net` modules $M$ + simultaneous external clique module $M'$, forced edits touching $N_G(M)$ while $N_G(M)$ remains a clique. | **`PASS` (`0/274` breaks)** |
| **Theorem 2'** (NHCAG long-hole editing) | `50` genuinely **non-proper** NHCAGs ($C = 18$, nested/contained arcs `(1,4) > (2,3)` & `(8,11) > (9,10)`, simplicial $C_4$ & $\overline{K_2}$ modules) + exact B&B check on non-proper $n=12, g=9$ NHCAG + full analytical audit of hole-triangulation lower bound and zero double-counting of simplicial internal edits. | **`PASS` (`0/50` breaks in proof; `A4` caught in `verify.py` only)** |
| **Theorem 3A + Cor 3A'** (10-term identity $\Sigma \le 0$ & single-bag min-cut) | `1,443` extreme skewed-weight interval graphs ($n \in [5, 10]$, $w \in \{1, \dots, 10^4\}$, $W \in \{1, \dots, 5\cdot 10^4\}$, disconnected & deeply nested intervals): verified single-bag min-cut == global min-cut == $3^{n-2}$ brute force (for $n \le 8$) with **zero** discrepancies. | **`PASS` (`0/1443` breaks)** |
| **Theorem 3B & E2E FPT** ($\dag_d$/$\ddag_d$, splicing, $W$-branching, runtime) | Audited every index bound ($p \le 14k+3, L_{\mathrm{end}} = 14k+11, |R_0| \le 28k+27, d > 28k+26$), all $10$ partition-pair adjacencies in $G''$, Subcases 2a/2b, exact branching bound $B(k) \le 400(k+2)^2 \implies 2^{O(k\log k)} n^{O(1)}$, plus `202` E2E B&B head-to-head graphs (`rising sun`, true `whipping top`, $n = 6..7$ random) and exact $\ddag_d$ splicing (`W = 7 > #s = 5`, simplicial $C_4$ at $\ell_{\mathrm{use}}$). | **Core architecture `PASS` once `A1–A5` are patched** |

### Re-Execution of `notes/attack-1-verify.py`
Command: `.venv/bin/python -B -W error -u targets/cao-1403.1515-interval-editing-fpt/notes/attack-1-verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS nodes=22368 | REC_VS_LB=307 | THM1A_CLIQUE_MODS=25 | LEM1BP_COND_MODS=106 | THM2P_NHCAG_MODELS=40 BB=6 | THM3A_IDENTITY_AND_MINCUT=388 | THM3B_CAW_MIXED=8<add=10<del=104 RAND=100 | PI_SPLICE=13<=15(W=7) | E2E_FPT_VS_BB=88 | ALL_CHECKS_PASSED
```
