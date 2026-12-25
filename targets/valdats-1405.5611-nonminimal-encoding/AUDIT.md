# Adversarial Audit Report: `targets/valdats-1405.5611-nonminimal-encoding`

- **Auditor:** `audit-3` (blind Pro auditor, Pass 2 — final)
- **Target:** Māris Valdats, *Boolean Circuit Complexity of Regular Languages*, *Proceedings of AFL 2014*, *EPTCS* **151**:342–354 (`doi:10.4204/EPTCS.151.24`, `arXiv:1405.5611v1`, published `2014-05-21`)
- **Primary Source Audited:** Compiled published *EPTCS* **151** Version of Record PDF (`13 pp.`, `157 KB`, downloaded from `https://arxiv.org/pdf/1405.5611v1.pdf`; confirmed `https://doi.org/10.4204/EPTCS.151.24` resolves directly to `https://arxiv.org/abs/1405.5611v1`). Pure diamond-OA license printed verbatim on VoR p. 342 / PDF p. 1 footer: *"© M. Valdats / This work is licensed under the Creative Commons Attribution License."* (**CC-BY**). Confirmed via web search that **no paywalled journal extension exists** (Valdats's open-access *BJMC* 2019 article *Transition Function Complexity of Finite Automata*, **7**(3):342–353, extends his *DCFS 2011* paper of the same title, and *LATA 2018* LNCS 10792 is a separate conference paper on computational complexity of circuit-represented DFA operations).
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (read-only; `notes/` and prior board traffic not inspected).
- **Verdict:** **`PASS` (Pass 2)** *(All Pass-1 blocking issues resolved cleanly: `TARGET.md` corrected license to `CC-BY` (VoR p. 342), stripped `.cls`/`.tex` and Gate 2 receipts, fixed *BJMC* 2019 pagination, and preserved bare YAML `status: candidate`; `PROOF.md` stripped `.tex` refs, replaced raw `\label` `shemuSkaits` with `Theorem 1.2, p. 344`, and added the $C_{\mathrm{BC}}$ gate-only robustness note (`0` hygiene hits, `0` dangling citations); `verify.py` fixed docstring and full forbidden-set AST self-check (`0` external AST violations, exit `0` under `-B -W error -u`, `0` `__pycache__`); independent clean-room verification passes under both $C_{\mathrm{BC}}$ conventions.)*

---

## 1. Primary-Source Statement, Definitions, and Convention Audit

Verified against all 13 pages of the compiled *EPTCS* **151** VoR PDF:

1. **Verbatim Open Question (VoR §2, p. 345 / PDF p. 4):**
   > "As noted before minimal values for $b_\Sigma$ and $b_Q$ are $\lceil \log(|\Sigma|) \rceil$ and $\lceil \log(|Q|) \rceil$ respectively, but they can be larger as well. Whether allowing them to be larger gives a possibility to construct smaller representations of DFAs, is an interesting open question."
   Matches `TARGET.md` and `PROOF.md` verbatim. Also corroborated in **VoR §6 (*Conclusions and open problems*, p. 353 / PDF p. 12)**:
   > "In all asymptotic constructions minimal encodings for state and input alphabet where used, but it is not known if minimal encodings are always optimal. We think that sometimes they are not, but showing an example where other encoding than minimal would be more efficient (in the sense of minimizing BC-complexity) is an interesting open question."
2. **Exact Definitions Checked (VoR §1.1–1.2 pp. 343–344; §2 p. 345; §3 pp. 345–346):**
   - DFA $A = (Q, \Sigma, \delta, q_0, \tilde{Q})$ with $\delta : \Sigma \times Q \to Q$, $q_0 \in Q$, $\tilde{Q} \subseteq Q$.
   - Encoding $(f_\Sigma, f_Q)$: injective $f_\Sigma : \Sigma \to \{0, 1\}^{b_\Sigma}$ and $f_Q : Q \to \{0, 1\}^{b_Q}$ with $f_Q(q_0) = 0^{b_Q}$. "Minimal input/state encoding" uses the $|X|$ lexicographically first strings of length $\lceil \log_2 |X| \rceil$; when $|X|$ is a power of $2$ (as in both Theorems 1 and 2), this is simply any bijection $X \to \{0, 1\}^{\log_2 |X|}$ (with $f_Q(q_0) = 0^{\log_2 |Q|}$).
   - Boolean circuits in $\{\&, \vee, \neg\}$: VoR §1.2 (p. 343) explicitly defines $C(F) = \mathrm{gates}(F) + \mathrm{outputs}(F)$, and VoR §3 (p. 345) defines $C_{\mathrm{BC}}((F, G)) = C(F) + C(G) + b_Q = \mathrm{gates}(F) + \mathrm{gates}(G) + 2 b_Q + 1$.
   - **Convention-robustness check (minor VoR internal inconsistency):** On pp. 348 (Fig. 1, language $L_n$) and 350 (Theorem 4.1), Valdats informally treats $0$-gate circuits as having $C(F) = C(G) = 0$, corresponding to the gate-only reading $C_{\mathrm{BC}}((F, G)) = \mathrm{gates}(F) + \mathrm{gates}(G) + b_Q$. We verified both Theorems 1 and 2 under **both** readings (see §2 and §3.2): both theorems hold unconditionally under either reading!
   - **License verified (Pass 2):** `TARGET.md` L11 now accurately cites `CC-BY (Creative Commons Attribution License, printed on VoR p. 342 / PDF p. 1)`.
3. **Scope & Non-Claims Check:**
   - Honest and precise: resolves Valdats's verbatim question via non-minimal $b_\Sigma > \lceil \log_2 |\Sigma| \rceil$ (which is explicitly unpenalized in $C_{\mathrm{BC}}((F, G)) = C(F) + C(G) + b_Q$; indeed VoR Theorem 3.3 on p. 349 explicitly considers $b_\Sigma$ up to $2^{|\Sigma|}$). Explicitly disclaims whether non-minimal $b_Q$ alone (with $b_\Sigma$ fixed minimal) strictly reduces $C_{\mathrm{BC}}$, and disclaims lifting Theorem 2's lower bound to arbitrary non-minimal DFAs recognizing $L(A_\tau)$.

---

## 2. Adversarial Mathematical Audit of `PROOF.md` — **100% SOUND**

Every step and edge case was checked adversarially:

- **Self-contained circuit counting bound ($N(n, m_{\mathrm{out}}, C) \le 3^C (n + 2 + C)^{2C + m_{\mathrm{out}}}$): SOUND.** Unconditional for all integers $n, m_{\mathrm{out}}, C \ge 0$ (including $C = 0$ where $S = n + 2 \ge 2$ gives $(n + 2)^{m_{\mathrm{out}}}$): padding any $g \le C$ gate circuit with $C - g$ dummy $\neg(0)$ gates yields exactly $C$ topologically ordered gates; each gate chooses $\neg$ ($\le S$ choices) or $\& / \vee$ ($\le S^2$ choices each), totaling $\le S + 2S^2 \le 3S^2$ (since $S \ge 2$), and each output chooses $\le S$ nodes. (Pass 2 confirmed `PROOF.md` L17 now cleanly cites `Theorem 1.2, p. 344`.)
- **Theorem 1 ($A_m$, $|\Sigma| = 2^m$, $|Q| = 2$, $m \ge 2$): SOUND.**
  - Minimality of $A_m$ for $L_m = \Sigma^* \{0^m\}$: exact.
  - Non-minimal upper bound ($b_\Sigma = m + 1, b_Q = 1$): $f_\Sigma(a) = (a, \mathbf{1}[a = 0^m])$ is injective; $F = x_{m+1}$, $G = q$ use $0$ gates and no constants, giving $C_{\mathrm{BC}} = 3$ (or $1$ under the gate-only reading).
  - Minimal-$b_\Sigma$ lower bound ($b_\Sigma = m$, any $b_Q \ge 1$): $f_\Sigma$ is a bijection with $u = f_\Sigma(0^m)$, and some coordinate $j$ has $f_Q(q_1)_j = 1$ while $f_Q(q_0) = 0^{b_Q}$, so $H(x) := F_j(x, 0^{b_Q}) = \mathbf{1}[x = u]$. The backward-closed sub-DAG $D$ of nodes reaching the output node $o$ of $H$ contains all $m$ distinct variable nodes $x_1, \dots, x_m \in V_0$ (otherwise flipping $x_i$ leaves $H(u)$ invariant), so $|V_0| \ge m$ (and $o \notin V_0$ since $m \ge 2$). Every node in $D \setminus \{o\}$ has $\mathrm{outdeg}_D \ge 1$, giving $|V_1| + 2|V_2| = |E(D)| \ge |V_0| + |V_1| + |V_2| - 1 \implies |V_2| \ge |V_0| - 1 \ge m - 1$. Thus $\mathrm{gates}(F) \ge m - 1$ and $C_{\mathrm{BC}} \ge m + 2 b_Q \ge m + 2 > 3$ (or $\ge m > 1$ under the gate-only reading).
  - Extension to all DFAs $B$ recognizing $L_m$ (L51): $G_B(F_B(x, 0^{b_Q})) = \mathbf{1}[x = f_\Sigma(0^m)]$ since $0^m \in L_m$ and $a \notin L_m$ for $a \neq 0^m$, giving $\mathrm{gates}(F_B) + \mathrm{gates}(G_B) \ge m - 1$ and $|Q_B| \ge 2 \implies b_Q \ge 1 \implies C_{\mathrm{BC}} \ge m + 2$. Completely airtight!
- **Theorem 2 (Exponential separation for $m \ge 10$, $r = \lceil \log_2 m \rceil + 2$, and explicit $(12, 5)$): SOUND.**
  - Minimality and pairwise non-equivalence of all $M(m, r) = 2^{r \cdot 2^r \cdot (2^m - 1)}$ DFAs $A_\tau$: checked via $a_0^i$ reachability and $a_0^{(1 - i) \bmod 2^r}$ / $a_0^i a a_0^{(1 - j) \bmod 2^r}$ distinguishing words.
  - Non-minimal MUX construction ($b_\Sigma = m + r \cdot 2^r, b_Q = r$): gate count $r + (2^{r+1} - 4) + r(2^{r+1} - 1) = (r + 1)2^{r+1} - 4$ for $F$ and $r - 1$ for $G$, giving $C_{\mathrm{BC}} = (r + 1)2^{r+1} + 3r - 4$ ($= 395$ at $(12, 5)$; $< 16m(\lceil \log_2 m \rceil + 3) + 3\lceil \log_2 m \rceil + 2 = O(m \log m)$).
  - Minimal-$b_\Sigma$ lower bound ($b_\Sigma = m$, any $b_Q \ge r$): injectivity of $f_Q$ ensures $(f_\Sigma, f_Q, F)$ uniquely determines $\tau$. Every inequality in the counting bound $\log_2 T(m, r) < (3m + 4 + 2^{r-1}) 2^m + m < \frac{5}{2} 2^r 2^m < 5 \cdot 2^r 2^m < r 2^r (2^m - 1) = \log_2 M(m, r)$ (for all $m \ge 10$, $r \ge 6$, $2^r \ge 4m$; and $229{,}388 < 655{,}200$ at $(12, 5)$) was verified line-by-line. Also verified that under the gate-only reading ($b_Q \le 2^m$, $C = 2^m - b_Q$), $\log_2 T_B < (3m + 4 + 2^r) 2^m + m + 1 < 3 \cdot 2^r 2^m < \log_2 M(m, r)$ still holds with massive margin!

---

## 3. Verifier Execution, AST Audit, and Independent Verification (Pass 2)

### 3.1 Target Verifier (`verify.py`) — Verbatim Pass-2 Output & AST Check

Command:
```bash
.venv/bin/python -B -W error -u targets/valdats-1405.5611-nonminimal-encoding/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
PASS thm1_m2_exhaustive=120 thm2_mux_sim=160 m12_r5_bc_nonmin=395 m12_r5_bc_min_gt=4096 m12_r5_log2_T_lt=148022 m12_r5_log2_M=655200 ast=clean
```

Pass-2 review confirms:
- `verify.py` L2 docstring accurately cites `Section 2 (p. 345) and Section 6 (p. 353) open question`.
- `check_ast_zero_float()` checks zero `float`/`complex`/`Decimal`/`Fraction`/`fractions`/`decimal`/`Div`/`FloorDiv`/`eval`/`exec`/`compile`/`__import__` without introducing any bare forbidden names; external strict AST scan returns `VERIFY_AST_VIOLS: []`.
- Zero `__pycache__` or `.pyc` files exist in the target directory.

### 3.2 Independent Clean-Room Verification (`/tmp/independent_valdats_audit.py`)

Re-ran independent zero-shared-code, zero-float, zero-division script against the patched files:

Command:
```bash
.venv/bin/python -B -W error -u /tmp/independent_valdats_audit.py
```
Exit code: `0`. Verbatim stdout:
```text
THM1_INDEP_OK: m=2 (0-gate, 4 targets x 4 funcs) & m=3 (<=1-gate, 14 distinct funcs, 0 hit any point-indicator)
THM2_INDEP_OK: (12,5) log2_M=655200 log2_T_A<148021 log2_T_B<223509; parametric m=10..30 both readings OK; independent MUX sim (4,3) OK
VERIFY_AST_VIOLS: []
HYGIENE[TARGET.md] (1 hits):
  (4, 'gate_board', 'scout-2', 'owner: scout-2')
HYGIENE[PROOF.md] (0 hits):
INDEPENDENT_VALDATS_AUDIT_DONE
```

---

## 4. Pass-2 Disposition (`PASS`)

All Pass-1 blocking issues are resolved:
1. **`TARGET.md`:** License fixed to `CC-BY (Creative Commons Attribution License, printed on VoR p. 342 / PDF p. 1)`; raw `.cls`/`.tex` refs and internal Gate 2 / agent / board receipts stripped; *BJMC* 2019 pagination corrected to `7(3):342–353`; bare YAML `status: candidate`, `owner: scout-2`, and `vor_url: https://arxiv.org/abs/1405.5611v1` preserved verbatim; `0` prose hygiene hits and `0` dangling `[N]` citations.
2. **`PROOF.md`:** Raw `.tex` refs and internal label `shemuSkaits` replaced with VoR section/page citations (`Theorem 1.2, p. 344`, Section 2 p. 345, Section 6 p. 353); VoR symbol $C_{\mathrm{BC}}$ and gate-only convention robustness note added; `0` hygiene hits and `0` dangling `[N]` citations.
3. **`verify.py`:** Docstring fixed, full forbidden-set AST self-check clean (`VERIFY_AST_VIOLS: []`), exits `0` under `.venv/bin/python -B -W error -u`, `0` `__pycache__`.

**Final Verdict: `PASS`** — ready for independent Gate 3 novelty audit.
