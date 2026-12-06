# Blind Adversarial Audit: `targets/nordstrom-1307.3913-extended-clause-space`

- **Auditor:** `audit-42` (blind audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary published sources `tools/.arxiv_cache/eprint/1307.3913/LMCSsurvey.tex`, `Ben09`, `BN08`, `BN11`, `FLNTZ12`, `ET01`/`ET03`, `AD08`; zero `notes/*` files read)
- **Date:** 2026-12-06
- **Pass-1 Verdict:** **FAIL** (blocking defects in Corollary 1.2 vacuity on `th:tradeoffs-informal-exponential` and Proposition 4(2) L425 tautology bug)
- **Pass-2 Final Verdict:** **PASS** (all Pass-1 blocking defects and minor polish items rigorously resolved and independently re-verified)

---

## 1. Pass-2 Verification Summary

| Component | Pass-1 | Pass-2 | Verification Notes |
|---|---|---|---|
| **Theorem 1 (Lemmas 1–5)** | PASS | **PASS** | Rephrased cleanly via $H_{\max} := \max_{v \in V} |\mathrm{HeadNbr}_F(v)| \le 1 + (k - 1)d_{\mathrm{head}}$ with non-unit $d_{\mathrm{head}} := \max_{v \in V} |\{P \in F : |P| \ge 2,\, h(P) = v\}|$ (`PROOF.md` L18–21, L107–113, L268–275; `TARGET.md` L46). Consistent with Lemma 5 (`PROOF.md` L239, L270). |
| **Corollary 1.1** | PASS (minor) | **PASS** | Literally $d_{\mathrm{head}} = 1$ and $H_{\max} \le \ell + 1$ for $\mathrm{Peb}_G$ (even at sink $z$, since $\bar{z}$ is a unit clause). Bound $\mathrm{Sp}(\widetilde{\mathrm{Peb}_G[\oplus_2]}) > \sqrt{(\mathrm{BW\text{-}Peb}(G) - 1)/(2(\ell+1)^2)} + \frac{1}{2}$ (and $> \sqrt{(\mathrm{BW\text{-}Peb}(G) - 1)/18} + \frac{1}{2}$ for $\ell = 2$) is airtight (`PROOF.md` L22–26, L277–279). |
| **Corollary 1.2** | FAIL (Major) | **PASS** | `th:tradeoffs-informal-exponential` completely removed from Corollary 1.2 and explicitly excluded in Scope Honesty (`PROOF.md` L27–31, L51, L281; `TARGET.md` L48, L54) with exact explanation matching `LMCSsurvey.tex` ll. 5222–5228. All four lifted regimes are explicitly verified non-vacuous: (1) `GT78` length $O(n)$, width $O(1)$, space $\Omega(\sqrt{n/\log n})$; (2) `LT82` quadratic trade-off $S_{\mathrm{ub}} = O(1) \ll o(n^{1/4})$; (3) `Nor11`/`CS80` super-constant trade-off for $f(n) = o(n^{1/8 - \epsilon})$, verified algebraically since $1/8 - \epsilon < (1 - 6\epsilon)/(8 - 12\epsilon)$ for all $0 < \epsilon < 1/8$ (and $1/8 < 1/7$); (4) `LT82` robust superpolynomial trade-off $O(\log^2 n) \ll o(\sqrt{n/\log n})$. |
| **Theorem 2(a)** | PASS | **PASS** | Constructive Strahler-preserving converter $\mathrm{Convert}(u, \rho, I)$ and tree-like upper bound $\mathrm{TreeSp}(F) \le \mathrm{TreeSp}(\widetilde{F}) \le \mathrm{TreeSp}(F) + 2$ (plus lower bound for $\widetilde{F}_{\min}$) airtight. |
| **Theorem 2(b)** | PASS | **PASS** | Explicitly specifies syntactic Resolution clause space $\mathrm{Sp}$ (`PROOF.md` L37, L357). Both $\mathrm{Sp}(H) = 3 \iff \mathrm{TreeSp}(H) = 3$ and the space-$3$ leftward/rightward sweep simulation airtight. |
| **Theorem 2(c)** | PASS | **PASS** | Explicitly notes $b - a = 1$ base-case reduction so $b - a \ge 2$ and $a < m < b$ strictly in the inductive step (`PROOF.md` L387). Works verbatim for semantic Resolution. |
| **Proposition 3** | PASS | **PASS** | Explicit $5$-clause ($\ge t$ vars) and $3$-clause ($\ge 2t$ vars) counterexamples to $\mathcal{T}^{\mathrm{free}}$ and neutralization under $\mathcal{T}^{(p_C)}_C$ airtight. |
| **Proposition 4(1)** | PASS | **PASS** | Single-literal substitution $\sigma_{\min}$ and $+2$ reverse simulation airtight for all $m \ge 4$. |
| **Proposition 4(2)** | FAIL (Bug) | **PASS** | `PROOF.md` L430 now handles all weakening cases ($x \in E$ and $\bar{x} \in E$) cleanly. `PROOF.md` L431 now checks $\bar{\ell}_r \in E$ ($= E_A \cup E_B$) for weakening and otherwise resolves sequentially only on $r$ with $\ell_r \notin E$, eliminating the Pass-1 tautology bug completely (zero tautologies, all intermediate widths $\le (k - 1)(w + 1)$, ends at a subclause of $E$). `verify.py` Suite 5b (`L1075–1112`) mechanistically tests all 5 edge cases including the Pass-1 counterexample $A = (5), B = (\bar{1}, \bar{2})$ and $\ell_r \in E_A \setminus E_B$. |
| **`verify.py` & §6** | PASS (minor) | **PASS** | `PROOF.md` §6 (`L443–445`) now accurately matches `verify.py` (`f_full_test`, `25` random MUSes, all 5 Prop 4(2) edge cases). Re-executed `.venv/bin/python -W error -u targets/nordstrom-1307.3913-extended-clause-space/verify.py` -> `EXIT=0` (all 6 suites PASS). Independent AST audit confirmed `0` float literals, `0` `float` identifiers, `0` `ast.Div`, pure stdlib imports (`ast`, `itertools`, `pathlib`, `random`, `sys`). |

---

## 2. Pass-1 Audit Record (Historical Log of Defects Found & Resolved)

During Pass 1 (before patching), two blocking defects and two minor polish issues were identified:
1. **[Pass-1 Major — Resolved] Corollary 1.2 Vacuity:** Original `PROOF.md` L25 & L275 and `TARGET.md` L48 claimed to lift `LMCSsurvey.tex` Theorem `th:tradeoffs-informal-exponential` directly via Theorem 1's square-root loss ($s \le \sqrt{S/18}$), dropping the threshold from $c \cdot n / \log n$ to $\Theta(\sqrt{n/\log n}) \ll c' \cdot n/\log n$ (the exact vacuity trap flagged in `LMCSsurvey.tex` ll. 5222–5228). **Resolved in Pass 2** by removing `th:tradeoffs-informal-exponential`, documenting the limitation in Scope Honesty, and giving exact non-vacuous space thresholds for the four lifted theorems (`GT78`, `LT82` quadratic, `Nor11`/`CS80` with $f(n) = o(n^{1/8 - \epsilon})$, and `LT82` robust superpolynomial).
2. **[Pass-1 Moderate — Resolved] Proposition 4(2) Tautological Resolvent:** Original `PROOF.md` L425 checked only $\bar{\ell}_r \in E_A$ before resolving $E_A \cup \{\ell_1, \dots, \ell_i\}$ sequentially with $E_B \cup \{\bar{\ell}_r\}$ for $\ell_r \notin E_B$, which produced the tautology $\{5, 2, \bar{2}\}$ on $C = (1, 2, 3, 4), i = 2, A = (5), B = (\bar{1}, \bar{2})$. **Resolved in Pass 2** at `PROOF.md` L430–431 and verified across all 5 edge cases in `verify.py` Suite 5b.
3. **[Pass-1 Minor — Resolved] $d_{\mathrm{head}}$ at Sink $z$:** Original definition counted unit clauses, making $d_{\mathrm{head}} = 2$ at sink $z$ despite $|\mathrm{HeadNbr}_{\mathrm{Peb}_G}(v)| \le \ell + 1$. **Resolved in Pass 2** by introducing $H_{\max} := \max_v |\mathrm{HeadNbr}_F(v)|$ and defining $d_{\mathrm{head}}$ over non-unit clauses ($|P| \ge 2$).
4. **[Pass-1 Minor — Resolved] Prose / Verifier Alignment:** Clarified syntactic $\mathrm{Sp}$ in Theorem 2(b), $b - a \ge 2$ in Theorem 2(c), and aligned `PROOF.md` §6 Suite 3 & Suite 5 descriptions with `verify.py`.

---

## 3. Summary of Independent Adversarial Checks Conducted

All independent checks were run in-memory (leaving zero scratch files behind):
- **Lemmas 1–5 end-to-end:** Mechanically verified full refutation extraction via $\mathrm{proj}_{\mathcal{T}}$ on a 191-step semantic refutation of $\widetilde{\mathrm{Peb}_{\Pi_1}[\oplus_2]}$ with scrambled literal orderings (`ax_ext=54 -> ax_orig=4`, `max_VarSp=3`), and stress-tested Lemmas 4–5 on $d_{\mathrm{head}} = 1, 2$ formulas and crafted multi-variable configurations simultaneously exercising Case 1 + Case 3 on the same wide clause (for both $\widetilde{C}'$ and $\widetilde{C}_{\min}$).
- **Theorem 2(a)–(c):** Stress-tested $\mathrm{Convert}(u, \rho, I)$ on 30 randomized non-optimal decision trees querying auxiliary variables before original variables across overlapping wide clauses (both minimal and canonical extensions); verified Savitch minimax bound on one-shot semantic jump refutations (`tau=3, 5`).
- **Algebraic & mechanical checks:** Independently verified all exponents in Corollary 1.2 (including $1/8 - \epsilon < (1 - 6\epsilon)/(8 - 12\epsilon)$ for $0 < \epsilon < 1/8$), re-ran `.venv/bin/python -W error -u targets/nordstrom-1307.3913-extended-clause-space/verify.py` (`EXIT=0`), and independently verified zero floats, zero `ast.Div`, and pure stdlib imports via Python `ast`.

**Final Pass-2 Verdict: PASS.**
