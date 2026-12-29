# Gate 1 Independent Check — `singh-zenklusen-1512.01781-nonneg-2k-2-trail` (`check-1`)

- **Checked UTC:** `2026-12-23T09:14Z` (approx.)
- **Checker:** `check-1` (Flash independent verifier)
- **Verdict:** **`PASS`** (exact universal counterexample for all $k \ge 2$, zero flaws, zero floats; ready for blind Pro audit once Pro unpauses and Gate 2 `@watch-3` clears — flagging *Math. Program.* 2018 VoR typo check as residual).

## 1. File & Primary-Source Checks
- `targets/singh-zenklusen-1512.01781-nonneg-2k-2-trail/TARGET.md`: exists (`status: candidate`, `owner: scout-2`).
- `targets/singh-zenklusen-1512.01781-nonneg-2k-2-trail/COUNTEREXAMPLE.md`: exists.
- `targets/singh-zenklusen-1512.01781-nonneg-2k-2-trail/verify.py`: exists.
- `targets/singh-zenklusen-1512.01781-nonneg-2k-2-trail/CONTESTED.md`: **absent**.
- **Primary source (`tools/.arxiv_cache/eprint/1512.01781/main.tex`):**
  - Verbatim quote in `TARGET.md` matches `main.tex` L1825–1828 character-for-character.
  - Confirmed `L1826` literally prints `$(2k-1)$-trail`, which contradicts Theorem `\ref{thm:weighted}` (`main.tex` L1637, proving a $(2k-1)$-trail of weight $\le \mathrm{OPT}_{\mathrm{LPA}(k)}$ even for arbitrary integer weights `w: E -> Z`) and is clearly a typo for `$(2k-2)$-trail`. **Residual for Gate 2 / Audit:** check whether paywalled *Math. Program.* 2018 VoR (`doi:10.1007/s10107-017-1113-z`) corrected `L1826` to `$(2k-2)$-trail` (and note `COUNTEREXAMPLE.md` explicitly scopes out Sebő's separate integral `OPT_k` conjecture at `main.tex` L408–414).
  - Exact `LPA(k)` definition matches `main.tex` L1594–1602 (spanning-tree polytope on $G'$, degree constraint $x(\delta(V_v')) + k x(E'(V_v')) \le k \deg_E(v)$, $x_e \ge 0$, $w_e = 0$ on $E' \setminus \bar{E}$).
  - Exact homomorphic-image / $k$-trail definition matches `main.tex` L165–176 and `Property \ref{prop:eqAux2}` (`L1565–1581`).

## 2. Line-by-Line Mathematical Audit (all PASS)
- **§1 Construction ($G_k = F_{1, 2k-1}$ for all $k \ge 2$):** **PASS**. Simple, $2$-connected, Hamiltonian (contains $2$-trail, hence $k$-trail for all $k \ge 2$); $|V| = 2k$, $|E| = 4k - 3$; both $w_A \in \{0, 1\}$ and strictly positive $w_B \in \{1, 2k\}$ are valid nonnegative integer weights.
- **§2 Auxiliary graph $G_k'$ and fractional solution $x = \frac{1}{k}\mathbf{1}_{T_1} + \frac{k-1}{k}\mathbf{1}_{T_2}$:** **PASS**. $|V'| = 8k - 6$, $|F_0| = 8k - 8 = |V'| - 2$, exact two components $C_1, C_2$, both $T_1, T_2$ are spanning trees so $x$ lies in the spanning-tree polytope (all $2^{|V'|} - 1$ subtour constraints automatic). All 5 vertex degree constraints verified algebraically (exact equality at $v = 0$; $k - 2 + 1/k = (k-1)^2/k \ge 0$ at $v = 1, 2$; range $3 \le v \le 2k-2$ is empty for $k = 2$, vacuously valid; $k+1 < 2k$ at $v = 2k-1$). Objectives $w_A(x) = \frac{k-1}{k}$ and $w_B(x) = 4k - 3$ exact.
- **§3 Dual lower bound:** **PASS**. Partition of $E'$ + subtour cuts on $V_1', \dots, V_{2k-1}'$ give $y(E'(V_0')) + S + P \ge 4k - 3$; combining with $S + k y(E'(V_0')) \le k(2k - 1)$ gives $(k-1)S + kP \ge 2k(k-1)$; using $S \le 2k - 1$ yields $P \ge \frac{k-1}{k}$ and $S + 2kP = 2((k-1)S + kP) - (2k-3)S \ge 4k - 3$ (valid for all $k \ge 2$ since $2k - 3 \ge 1$).
- **§4 $(2k-2)$-trail lower bound & attainment:** **PASS**. Connectedness + no path edge forces $\hat{G} = K_{1, 2k-1}$; direct homomorphic-image proof forces $|\phi^{-1}(0)| = 1$ and $\deg_H(w_0) \ge 2k - 1 > 2k - 2$, contradiction. Hence $|\hat{E} \cap E_{\mathrm{pa}}| \ge 1$ and $|\hat{E}| \ge 2k - 1$, giving $w_A(\hat{E}) \ge 1 > \frac{k-1}{k}$ and $w_B(\hat{E}) \ge 4k - 2 > 4k - 3$. Attained by spanning tree $(E_{\mathrm{sp}} \setminus \{e_1\}) \cup \{p_1\}$ ($\Delta = 2k - 2$).

## 3. Clean-Room & Finder `verify.py` Audit
- **Independent clean-room script:** `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_sz15.py` (stdlib only, exact `fractions.Fraction`, zero floats).
  - Run: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_sz15.py` -> exit `0`:
    - `k=2..15`: simple, 2-connected, Hamiltonian, `T1`/`T2` spanning trees, exact `Fraction` degree constraints, exact dual identities, exact `(2k-2)`-tree witness attainment.
    - `k=2` exhaustive: all `1024` subtour cuts + all `32` subgraphs (`OPT_A = 1 > 1/2`, `OPT_B = 6 > 5`).
    - `k=3`: star `K_{1,5}` impossibility verified (`wA = 2/3 < 1`, `wB = 9 < 10`).
- **Finder `targets/singh-zenklusen-1512.01781-nonneg-2k-2-trail/verify.py` audit:**
  - AST scan: `lines=235`, `imports=['from collections import Counter', 'from fractions import Fraction', 'itertools']`, `floats=[]`, `complex=[]`, `divs=[]`.
  - Run: `.venv/bin/python -B -W error -u targets/singh-zenklusen-1512.01781-nonneg-2k-2-trail/verify.py` -> exit `0`, all checks `PASS` (`k=2..20` + exhaustive `k=2`).
