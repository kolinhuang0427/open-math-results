# check-1 Report: `eriksson-0401175-binary-polytope`

**Verdict: `PASS`**

## 1. Primary Source & Statement Fidelity

Checked verbatim against `tools/.arxiv_cache/eprint/math_0401175.src` (`phylogenetic-paper.tex`, `v1`, 2004-01-15):

- **Exact conjecture** (`phylogenetic-paper.tex`, `\newtheorem{conj}{Conjecture}` at L16 with independent counter, item #4 at **L810–814**):
  > There is a bound on the number of vertices of $P_T$, where $T$ ranges over all binary trees. However, for an arbitrary tree, the number of vertices of $P_T$ is unbounded.
  Matches `TARGET.md` L14 verbatim.
- **Definitions verified verbatim:**
  - Homogeneous binary Markov model & $P_T$ (`L136–171`): $p_{i_1\dots i_n} = \prod_{j=2}^n a_{i_{\rho(j)} i_j}$, columns indexed by $\{0,1\}^n$ with rows $(a_{00}, a_{01}, a_{10}, a_{11})$, $P_T = \operatorname{conv}(\mathcal{A}_T)$.
  - *Binary tree* (`L609–625`, Table 3 `L728–748` showing Wedderburn–Etherington counts `1, 1, 2, 3, 6, 11, 23, 46, 98, 207, 451` for odd $n=3..23$): full (proper) rooted binary tree where every non-leaf including the root has exactly $2$ children.
- **`CHARTER.md` L15:** Complete unconditional disproof (`FALSE`) via an explicit infinite family of full rooted binary trees $\{\widehat{T}_{2r}\}_{r \ge 1}$ (`|V(\widehat{T}_{2r})| = 20r^2 + 14r + 1`) satisfying $|\operatorname{vert}(P_{\widehat{T}_{2r}})| \ge r + 1 \to \infty$ (also confirming the second sentence of Conjecture 4 holds). Honest non-claims (`PROOF.md` §4) are appropriate.

## 2. Independent Zero-Float Verification (Written Before Reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_eriksson.py`
Command: `.venv/bin/python -B -W error -u .../check1_eriksson.py`
AST check: `lines=360`, `floats=[]`, `divs_pows=[]`, `imports=[(2,['Fraction'])]`. Exit status: `0`.

Checks passed:
- `BRUTE-FORCE DP & LEMMA 1`: exact enumeration over all `128` labelings of $C_2$ and `2,048` labelings of $U_1$ matches exact piecewise-linear DP $(A_S, B_S)$ at `t ∈ {2, 9/4, 5/2, 11/4, 3}`; exact enumeration over all `512` labelings of $S = (L, C_2)$ verifies Lemma 1 (`t=9/4`, all maximizers have $a_{11}=0, x(r_S)=0$, score $= 2q(1+M_{C_2}(t))$).
- `LEMMA 2`: exact PL segment-by-segment identity on $[2, 3]$ for $C_1, C_2, U_1, \dots, U_{10}$ (including full binary check and $|V(U_k)| = 10k+1$).
- `LEMMA 3`: exact PL segment-by-segment identity on $[2, 3]$ for $T_1, \dots, T_{10}$ and $M_{T_{2r}}$ for $r=1..5$, including $g_{T_{2r}}(t) \in [1, 2]$ and $g_{T_{2r+1}}(t) \ge t-2 \ge 0$.
- `THEOREM (r=1..5)`: full binary check, $|V(\widehat{T}_{2r})| = 20r^2 + 14r + 1$, exact scalar DP witness labelings at rational midpoints of all $r$ intervals $I_0, \dots, I_{r-1}$ achieving $a_{11}=0$, $x(r_S)=0$, $a_{10} = 2 s_j$ (`[14]`, `[44,50]`, `[90,96,106]`, `[152,158,168,182]`, `[230,236,246,260,278]`), strictly beating $x(r_S)=1$ and any $a_{11} \ge 1$, plus all-1 vertex $(0,0,0,|V|-1)$ (uniquely exposed by $(0,0,0,1)$).

Hand-checked every line of §1 (DP recurrence, Lemma 1 slope argument), §2 (tree sizes, Lemmas 2 & 3 affine sums and parity cancellation of $h_k$), and §3 (distinct slopes $s_0 < \dots < s_{r-1}$, vertex attainment on compact polytope); zero gaps. (Note: the maximizer vector $(a_{00},a_{01},a_{10},a_{11})$ on $I_j$ is in fact unique, because fixing $a_{11}=0$, $a_{10}=2s_j$, and $w\cdot a$ uniquely determines $a_{01}$ and $a_{00}$.)

## 3. Author `verify.py` Audit & Run

Command: `.venv/bin/python -B -W error -u targets/eriksson-0401175-binary-polytope/verify.py`
AST audit: `lines=390`, `floats=[]`, `divs=[]`, `imports=[(8,['ast']), (9,['Fraction'])]`, `bad_names=[16]` (benign `open(__file__, ...)` inside `run_ast_audit`). Exit status: `0`.

Output: `Suite 1 PASS` (AST self-audit), `Suite 2 PASS` (`C_1, C_2, U_1..U_10`), `Suite 3 PASS` (`T_1..T_12`), `Suite 4 PASS` (`r=1..8`, `n=35..1393`, `2..9` strictly exposed distinct vertices matching `check1_eriksson.py` identically for `r=1..5`), `Suite 5 PASS` (`C_2` brute-force `128` labelings, 4 slopes), `ALL 5 SUITES PASSED`.

## 4. Minor Non-Blocking Notes

1. `verify.py` L181 (`t_id`) is an unused dummy variable (harmless).
