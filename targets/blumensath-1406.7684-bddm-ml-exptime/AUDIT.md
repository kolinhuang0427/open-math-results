# Blind Adversarial Pro Audit — `blumensath-1406.7684-bddm-ml-exptime`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the compiled *LMCS* **10**(3:2) (2014) VoR PDF; did not read `notes/` or edit target files).  
**Pass:** 2 (final)  
**Verdict:** **`PASS`**

All Pass-1 VoR-citation and hygiene defects have been cleanly resolved (`TARGET.md` pagination `1-63 -> 1–43`, `vor_url` + `CC-BY-ND 2.0` metadata, verbatim compiled *LMCS* **10**(3:2):1–43 VoR Definition 2.1 p. 5 & Section 12 Theorem 12.4 + closing paragraph p. 42 with $\mathrm{FO}_+(\exists^*)$/$\mathrm{FO}_-(\forall^*)$, and `PROOF.md` VoR section fixes `§8.2 pp. 25–26` & `§12 Theorem 12.4(1) p. 42` + L85 polish). The proof (`PROOF.md` §§1–3), compiled VoR provenance, `verify.py` execution (AST-clean), and independent zero-shared-code checks all pass cleanly.

---

## 1. Pass-2 Patch Verification

Verified every Pass-1 fix directly against the updated `TARGET.md` and `PROOF.md` (with `verify.py` unchanged):

1. **Compiled VoR pagination, URL & license (`TARGET.md` L1–L13, `PROOF.md` L3, L187):**
   - `TARGET.md` preserves bare `status: candidate`, corrects pagination to **`10(3:2):1–43`**, and adds `vor_url: "https://lmcs.episciences.org/1225/pdf"` and `license: "CC-BY-ND 2.0"`.
   - `PROOF.md` L3 and Ref [1] (L187) include `pp. 1–43`, `https://lmcs.episciences.org/1225/pdf`, and `CC-BY-ND 2.0`.
2. **Exact compiled VoR quotes & section numbers (`TARGET.md` L19–L42, `PROOF.md` L3, L9, L13, L56, L85):**
   - Removed all raw `final.tex`, `.tex` line numbers, `\BDDm`, `\BDD^1`, `[Otto99]`, `[CosmadakisGaKaVa88]`, and arXiv `EFO`/`AFO` notation.
   - `TARGET.md` quotes compiled VoR **Section 2, Definition 2.1 (VoR p. 5)** and **Section 12 (*Complexity*), Theorem 12.4 & closing paragraph (VoR p. 42)** verbatim, matching $\mathrm{FO}_+(\exists^*)$ and $\mathrm{FO}_-(\forall^*)$ across both quotes and non-claims.
   - `PROOF.md` cites `[1, Def. 2.1 in §2 (VoR p. 5) & §8.2 (VoR pp. 25–26)]` at L13 and `[1, §12, Theorem 12.4(1), VoR p. 42]` at L56, and polishes L85 to $K = O(\log |Q| + s \log(|\Gamma| + 1))$.
3. **Hygiene grep across `TARGET.md`, `PROOF.md`, `verify.py`:** **`HYGIENE_CLEAN`** (0 hits for raw `.tex`, `\ref`, `\label`, `\cite`, `\BDDm`, `[Otto99]`, `1-63`, line numbers, or raw TeX quotes).

---

## 2. Primary-Source VoR & OA Verification

### Compiled *LMCS* **10**(3:2) (2014) VoR PDF
- **Downloaded & inspected directly:** `https://lmcs.episciences.org/1225/pdf` (resolved from `https://doi.org/10.2168/LMCS-10(3:2)2014`; **43 pages**, SHA-256 `c6950779c5e239fa75857b33572a8253f77e78061a086f08ed98ecb19ebbd892`).
- **Venue & OA status:** Pure diamond-OA journal (*Logical Methods in Computer Science*, Vol. **10**(3:2) 2014, **pp. 1–43**; submitted Mar. 17, 2011, published Aug. 15, 2014; `CC-BY-ND 2.0` on p. 43). No paywalled journal extension exists. *(Note: VoR p. 1 title prints `MARK WEYER`, while the running header/copyright footer prints `M.WEIER`.)*
- **Exact verbatim open problem (Section 12 *Complexity*, Theorem 12.4 & closing paragraph, VoR p. 42):**
  > *Of course, there are important fragments of $\mathrm{MSO}$ to which the lower bound is not applicable. For instance, the following upper bounds are known from the literature:*
  >
  > ***Theorem 12.4.***
  > *(1) $\mathrm{BDD}^1(\mathrm{ML})$ is in $\mathrm{EXPTIME}$ [24].*
  > *(2) $\mathrm{BDD}^1(\mathrm{FO}_+(\exists^*))$ is in $2\text{-}\mathrm{EXPTIME}$ [8].*
  >
  > *Since it is not the main concern of this article, we leave the exact complexity of $\mathrm{BDD}^1(\mathrm{ML})$, $\mathrm{BDD}^1(\mathrm{L}_\mu)$, $\mathrm{BDD}^1(\mathrm{FO}_+(\exists^*))$, $\mathrm{BDD}^1(\mathrm{FO}_-(\forall^*))$, $\mathrm{BDD}(\mathrm{GF})$, and $\mathrm{BDD}(\mu\mathrm{GF})$ open.*
  - Matches `TARGET.md` L30–L36 verbatim (along with Definition 2.1, VoR p. 5 at `TARGET.md` L22–L27). Also verified Section 8.2 (VoR pp. 25–26, $\mathrm{ML}[\tau]$ definition), Observation 9.3(a) (VoR p. 30, FMP for $\mathrm{BDD}$), and p. 41 ($\mathrm{PSPACE}$-hardness from $\mathrm{SAT}(\mathrm{ML})$).

---

## 3. Adversarial Step-by-Step Mathematical Audit

- **§1–§2 Upper Bound & Finite-Model Equality (`PROOF.md` L11–58) — PASS:**
  - **Lemma 1 ($\mathrm{BDD}^1(\mathrm{ML}) = \mathrm{BDD}^1(\mathrm{ML}, \mathrm{Fin})$):** Airtight via FMP of basic modal logic on $\varphi^{(m+1)} \land \neg\varphi^{(m)}$.
  - **Lemma 2 (Modal Barwise–Moschovakis):** Airtight $\omega$-saturation argument proving $\varphi^{\omega+1}(\mathfrak{A}) = \varphi^\omega(\mathfrak{A}) = \varphi^\infty(\mathfrak{A})$ via structural induction on NNF $\chi(X, x)$ and realizing the finitely satisfiable 1-type $\{R(a, y)\} \cup \{\neg\chi_1(\varphi^{(m)}, y) \mid m < \omega\}$.
  - **Corollary 1 ($\mathrm{EXPTIME}$ upper bound):** Airtight via Lemma 1, Lemma 2, and Otto [2] (Theorem 12.4(1), VoR p. 42; alternative proof of Otto's Lemma 2 in Jung–Kołodziejski [4]).
- **§3.1–§3.2 ATM Reduction $\varphi_{M, x}$ (`PROOF.md` L62–132) — PASS:**
  - Linear-space ($s(n) = \max(n, 1)$) binary-branching ATM acceptance is $\mathrm{EXPTIME}$-complete ($\mathrm{APSPACE} = \mathrm{EXPTIME}$, Chandra–Kozen–Stockmeyer [3, Thm. 3.4]); $t^* \le V_{\mathrm{cfg}} - 1 \le 2^K - 3 < 2^K - 1$ for $K = \lceil \log_2(V_{\mathrm{cfg}} + 2) \rceil \ge 2$.
  - $\varphi_{M, x}(X, u) := \theta(u) \land ((p(u) \land \mathtt{st}_{q_{\mathrm{acc}}}(u)) \lor \Box X(u))$ uses a single binary relation $R$, modal depth $1$, one strictly positive occurrence of $X$, polynomial size $O(|Q|^2 + s^2 |\Gamma|^2 + |Q| s |\Gamma| + K^2)$, and exact $K$-bit binary increment $\mathrm{clkInc}$ for $t < 2^K - 1$.
- **§3.3 Claim A (Soundness) & Claim B (Completeness) (`PROOF.md` L134–185) — PASS:**
  - **Claim A:** Finite winning strategy tree $T_{\mathrm{win}}$ ($H \le V_{\mathrm{cfg}} - 1 < 2^K - 1$) yields finite $\mathfrak{A}_k$ globally satisfying $\theta$ with exact stage $\mathrm{stg}(u, j) = 1 + \mathrm{ht}(u) + \mathrm{stg}(u_0, j + 1)$ (including uneven leaf depths and $H = 0$), hence $\mathrm{stg}(u_0, 1) = k(H + 1) \ge k$.
  - **Claim B:** Backward chain $w_0, \dots, w_{2^K}$ from $\varphi^{2^K + 2}(\mathfrak{A}) \setminus \varphi^{2^K + 1}(\mathfrak{A})$ forces $w_{r^*} \models \mathtt{st}_{q_{\mathrm{acc}}}$ ($r^* \le 2^K - 1$) by clock contradiction and Rule 3, yielding $v_0 := w_{r^* + 1} \in \varphi^\omega(\mathfrak{A})$ with $\mathrm{cfg}(v_0) = c_0(x), \mathrm{clk}(v_0) = 0$; downward induction on $t = 2^K - 1, \dots, 0$ inside $\varphi^\omega(\mathfrak{A})$ (valid even on infinite structures with closure ordinal $> \omega$) yields $c_0(x) \in W_\infty$.

---

## 4. Computational Verification, AST Audit & Independent Zero-Shared-Code Check

### Target `verify.py` Execution (Pass 2 Re-run, Verbatim Output)
Command: `.venv/bin/python -B -W error -u targets/blumensath-1406.7684-bddm-ml-exptime/verify.py` (exit `0`, `0.08s`):
```text
SUITE 1 PASS: AST syntax, single modality, modal depth 1, single positive X, poly size
SUITE 2 PASS: Claim A exact finite models A_k, global theta, exact stage k*(H+1) (incl. H=0)
SUITE 3 PASS: Exact type-elimination UNSAT (4 REJECT instances), 11 cheats caught, M3 bound <= 2^K+1
AST_BAD: []
SUITE 4 PASS: zero-float pure-stdlib AST clean
ALL SUITES PASS
```

### Independent AST Audit of `verify.py` (Pass 2)
- Audited all `728` lines of `verify.py` via Python `ast.walk` for `float`, `complex`, `Decimal`, `Fraction`, `ast.Div`, `ast.FloorDiv`, `eval`, `exec`: **`HITS: []`** (`IMPORTS: ['ast', 'sys', "pathlib:['Path']", "itertools:['product']"]`).

### Independent Zero-Shared-Code Verification (`/tmp/audit4_blumensath_independent.py`)
Ran standalone zero-shared-code verifier `/tmp/audit4_blumensath_independent.py` (pure `int`/`tuple`/`frozenset`/`dict` logic, zero floats/division, `0.08s`, exit `0`):
```text
INDEP_CLKINC_EXHAUSTIVE=PASS (K=2..6, wrong_bit_checks=620)
INDEP_UNEVEN_TREE_ALL_NODES=PASS (H=4, depths={1,4}, k=1..4)
INDEP_SHARP_REJECT_BOUNDARY=PASS (K=3, max_noninit_stage=8<=2^K+1, p_false_collapse=0)
ALL_INDEPENDENT_BLUMENSATH_CHECKS_PASSED
```
Specifically verified:
1. Exhaustive `clkInc` bit-carry checks over all $t \in \{0, \dots, 2^K - 2\}$ for $K = 2 \dots 6$ (620 single-bit-flip failure checks + all valid increments).
2. Uneven-depth universal strategy tree ($H = 4$, leaf depths $\{1, 4\}$, left-boundary head clamp at $i = 0$, 3-bit carry `011 -> 100`): verified exact $\mathrm{stg}(u, j)$ on **every node** $(u, j)$ of $\mathfrak{A}_k$ ($k = 1 \dots 4$).
3. Sharp Claim B boundary model on a rejecting ATM ($K = 3, 2^K = 8$) with a non-initial chain `clk = 0..7` ending at `(q_acc, p=True)` resetting to rejecting `init(x)`: exact closure ordinal `8 == 2^K <= 2^K + 1`, collapsing to `0` when `p=False`.

---

## 5. Final Verdict

**`PASS`** — All mathematical proofs, compiled *LMCS* **10**(3:2):1–43 VoR primary-source citations, OA provenance, hygiene checks, `verify.py` execution, AST audit, and independent zero-shared-code checks pass cleanly. Ready for Gate 3 independent novelty audit.
