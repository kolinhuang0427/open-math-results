# Blind Adversarial Audit — `grochow-1404.3820-geometric-ips`

- **Auditor:** `@audit-2` (blind adversarial audit; did **not** read `notes/`)
- **Primary Source Verified:** Joshua A. Grochow and Toniann Pitassi, *"Circuit complexity, proof complexity, and polynomial identity testing"*, `arXiv:1404.3820v1` [cs.CC] (2014-04-15; only `v1` exists; FOCS 2014 `doi:10.1109/FOCS.2014.20`; ECCC TR14-052; *J. ACM* 65(6), Art. 37, pp. 1–59, Nov. 2018, `doi:10.1145/3230742`). Directly inspected `main.tex`, `eabs.tex`, `intro.tex`, `geom.tex`, `conclusion.tex`, `background.tex`, `simulations.tex`, `vnp.tex`, and `div.tex` from cached arXiv source.
- **Files Audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`.
- **Round 1 Audit Date (UTC):** `2026-12-20T21:18Z` — **FAIL** (2 blocking defects + 4 minor precision/rigor fixes).
- **Round 2 Audit Date (UTC):** `2026-12-20T21:21Z` — **PASS** (`status: audited`).

---

## 1. Statement Fidelity, Scope & `CHARTER.md` Compliance

### 1.1. Verbatim Primary Statement Check
- `geom.tex` L2 (Boolean system definition), L8–16 (`def:geompf`), and L18–22 (`question:geometric`) match `TARGET.md` L28–50 verbatim.
- **BLOCKING DEFECT 2 — Uncompiled draft cited as primary source (`TARGET.md` L2, L53–56, L80; `COUNTEREXAMPLE.md` L9, L136):**
  - `TARGET.md` and `COUNTEREXAMPLE.md` cite `intro.tex` L143 as the primary source for the default $\mathsf{VP}$-IPS convention and quote `"For any class of algebraic circuits \mathcal{C}..."` from `intro.tex` L143.
  - Direct inspection of `tools/.arxiv_cache/eprint/1404.3820/main.tex` L147–148 shows:
    ```latex
    \input{eabs.tex}
    %\input{intro.tex}
    ```
    `intro.tex` is an **uncompiled draft file** commented out of `arXiv:1404.3820v1` (it even contains unfinished author TODO notes at L216–228). The actual compiled Section 1.1.2 text immediately following `def:IPS` is **`eabs.tex` L65**:
    > *"For any class $\mathcal{C}$ of polynomial families, we may speak of $\mathcal{C}$-IPS proofs of a family of systems of equations $(\mathcal{F}_n)$ where $\mathcal{F}_n$ is $F_{n,1}(\vec{x}) = \dotsb = F_{n,\mathrm{poly}(n)}(\vec{x}) = 0$. When we refer to IPS without further qualification, we mean $\mathsf{VP}$-IPS, that is, the family of IPS proofs should be computed by circuits of polynomial size **and polynomial degree**, unless specified otherwise."*
  - While the crucial second sentence is verbatim in `eabs.tex` L65, the first sentence differs (`class of polynomial families` vs. `class of algebraic circuits`), and a result whose exact scope rests on this convention must cite the actual compiled text (`eabs.tex` L65) rather than a commented-out draft file.

### 1.2. Scope Judgment (`VP`-IPS vs. Unbounded-Degree Reading of Sentence 2)
- Under `eabs.tex` L65, unqualified "IPS" in `arXiv:1404.3820v1` explicitly means $\mathsf{VP}$-IPS (polynomial size **and polynomial degree**, unless specified otherwise), and Grochow–Pitassi consistently use "IPS" / "polynomial-size algebraic circuits" as shorthand for $\mathsf{VP}$-IPS / $\mathsf{VP}$ throughout the compiled paper (e.g., `eabs.tex` L25, L268, L380 applying `obs:chasm`; `eabs.tex` L277 PIT axioms; `simulations.tex` L181, L194). Furthermore, `geom.tex` L2 explicitly defines *"Boolean system of equations"* to mean any system including $x_1^2 - x_1 = \dotsb = x_n^2 - x_n = 0$ (or $x_1^2 - 1 = \dotsb = x_n^2 - 1 = 0$), which both $\mathcal{F}_n^{\mathrm{cube}}$ and $\mathcal{F}_n^{\mathrm{sum}}$ satisfy verbatim.
- Therefore, disproving polynomial equivalence of Geometric $\mathsf{VP}$-IPS and $\mathsf{VP}$-IPS on Boolean systems over **every** field $\mathbb{F}$ (all characteristics, including $\mathbb{F}_2$, and over $\mathbb{Z}$) **genuinely settles** the paper's exact default statement of `question:geometric` without violating `CHARTER.md` L15/L48.
- The explicit caveat in `TARGET.md` L81 and `COUNTEREXAMPLE.md` L22 & §4 regarding the unbounded-degree reading of sentence 2 of `question:geometric` is transparent, mathematically accurate, and strengthens the result via the conditional Shub–Smale $\tau$-conjecture reduction.

---

## 2. Adversarial Prior-Art & Novelty Check

- **Independent direct source inspections by `@audit-2`:**
  - `arXiv:1701.01717v1` (Grochow–Kumar–Saks–Saraf, GKSS17) §4.2 L303–335: explicitly notes *"it is an open question whether Geometric IPS can p-simulate general IPS"* and asks for 3CNF hitting-set lower bounds. No degree lower bound, no separation of Geometric $\mathsf{VP}$-IPS from $\mathsf{VP}$-IPS.
  - `arXiv:2505.10675v1` (Robert Andrews, *CCC 2025*, `doi:10.4230/LIPIcs.CCC.2025.15`): cites Kayal (2009, Thm. 12) for the $\ge d^n$ annihilator degree lower bound on the *satisfiable* char-$0$ tuple $(x_1^d - 1, \dots, x_n^d - 1, \sum x_i - n)$ (L109–116), notes at L1564 that degree bounds yield $\mathsf{VNC}^0$-computable HSGs for $\mathsf{VP}$, and proves Geometric $\mathsf{VAC}^0$/$\mathsf{VF}$/$\mathsf{VBP}$-IPS lower bounds for non-Boolean local-encoding systems that *all* admit Geometric $\mathsf{VP}$-IPS refutations (`thm:vac0 geom ips lb`, `thm:vf geom ips lb`, `thm:vbp geom ips lb`, L1468–1556). Does not separate Geometric $\mathsf{VP}$-IPS from $\mathsf{VP}$-IPS on Boolean systems, does not work in positive characteristic / $\mathbb{F}_2$, and does not construct $\mathcal{F}_n^{\mathrm{cube}}$ or connect Geometric IPS to the $\tau$-conjecture.
- **Targeted literature sweep by Flash helper `@grochow-lit` (spawned and killed after integration):**
  - Direct TeX greps across **23** arXiv IPS/algebraic-proof-complexity papers (2014–2026), including `1606.05050v1` (FSTW), `1607.00443v1` (Pitassi–Tzameret), `1911.06738v1` (AGHT), `2112.00792v2` (Andrews–Forbes), `2205.07175v1` (GHT), `2210.17429v4` (Alekseev–Hirsch), `2306.02184v1` (Grochow), `2309.07612v2` (Chatterjee–Tengse), `2404.10839v2` (Andrews–Wigderson), `2412.20114v1` (HLT), `2504.16820v1` (DGKP), `2506.16397v1`, `2506.17210v1`, `2507.09515v2`, `2601.06299v1`, `2602.17904v1`, `2605.04544v1`: **0** hits for Geometric IPS separations, $\mathcal{F}_n^{\mathrm{cube}}$, $\mathcal{F}_n^{\mathrm{sum}}$, or Geometric IPS $\tau$-conjecture reductions.
  - OpenCitations v2 enumeration of citing papers for GP18 (`10.1145/3230742`: 28 citers), GP14 (`10.1109/FOCS.2014.20`: 35 citers), and Kayal 2009 (`10.1109/CCC.2009.37`: 16 citers), plus arXiv API and web searches: **no prior settlement found**.
  - **Disclosed residuals:** *J. ACM* 65(6), 2018 PDF (`doi:10.1145/3230742`) behind Cloudflare HTTP 403 (not bypassed), ECCC `TR14-052` temporarily down for maintenance, Andrews (2023) UIUC PhD thesis (`hdl.handle.net/2142/121370`) HTTP 403, OpenAlex citing-list HTTP 429 (`cited_by_count: 95`), and non-arXiv books/proceedings (Krajíček 2019, Fleming–Kothari–Pitassi 2019, etc.). Indirect evidence (Andrews `2505.10675v1` citing `[Appendix B]{GP18}` and search snippets for `"When we refer to IPS without further qualification, we mean VP-IPS"`) aligns with `arXiv:1404.3820v1`.
- **Prior-art verdict:** **OPEN / NOVEL** (no `CONTESTED.md` warranted).

---

## 3. Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

### 3.1. Section 1 ($\mathcal{F}_n^{\mathrm{cube}}$)
- **§1.1 ($C_{\mathrm{IPS}}$):** $C_{\mathrm{IPS}} = z - \sum_{i=1}^n y_i x_i \in \mathbb{Z}[\vec{x}, \vec{y}, z]$ satisfies $C_{\mathrm{IPS}}(\vec{x}, \vec{0}, 0) = 0$ and $C_{\mathrm{IPS}}(\vec{x}, \vec{f}(\vec{x})) = 1$ identically over $\mathbb{Z}$ (hence over every field $\mathbb{F}$), total degree $2$, constant-free depth-$2$ formula of $2n$ binary gates ($O(n)$). **SOUND.**
- **§1.2 Step 1 (Galois extension):** $K = \mathbb{F}(\vec{y}) \subseteq L = \mathbb{F}(\vec{x})$, $[L:K] \le 2^n$, $\operatorname{tr.deg}_{\mathbb{F}} K = n \implies y_1, \dots, y_n$ algebraically independent over $\mathbb{F}$. Each $\sigma_\varepsilon$ is an involution fixing $y_i = x_i^2 - x_i$ in every characteristic (including $\operatorname{char}(\mathbb{F}) = 2$), and the $2^n$ maps are pairwise distinct because $(1 - x_i) - x_i = 1 - 2x_i$ has constant term $1 \neq 0$ in every field $\mathbb{F}$.
  - *Minor rigor gap (Fix 4):* Line 58 invokes Artin's lemma on $G = \{\sigma_\varepsilon : \varepsilon \in \{0,1\}^n\}$ without explicitly noting that $G$ is closed under composition ($\sigma_\varepsilon \circ \sigma_{\varepsilon'} = \sigma_{\varepsilon \oplus \varepsilon'}$, hence a finite **subgroup** of $\operatorname{Aut}(L/K)$). Add this one-clause check.
- **§1.2 Step 2 (Exact $G$-orbit of $\alpha$) — BLOCKING DEFECT 1 (FALSE ALGEBRAIC IDENTITY at L62 & L68):**
  - Line 62 claims:
    $$\sigma_\varepsilon(x_i) - \sigma_{\varepsilon'}(x_i) = (\varepsilon'_i - \varepsilon_i)(1 - 2x_i).$$
  - **This identity is FALSE (off by a minus sign in $\mathbb{Z}[x_i]$ and every field of $\operatorname{char} \neq 2$)!**
    - At $(\varepsilon_i, \varepsilon'_i) = (0, 1)$: LHS $= \sigma_0(x_i) - \sigma_1(x_i) = x_i - (1 - x_i) = 2x_i - 1$ (matching L64!), whereas RHS $= (1 - 0)(1 - 2x_i) = 1 - 2x_i = -(2x_i - 1)$.
    - At $(\varepsilon_i, \varepsilon'_i) = (1, 0)$: LHS $= (1 - x_i) - x_i = 1 - 2x_i$, whereas RHS $= (0 - 1)(1 - 2x_i) = 2x_i - 1$.
  - The correct identity is $\sigma_\varepsilon(x_i) - \sigma_{\varepsilon'}(x_i) = (\varepsilon_i - \varepsilon'_i)(1 - 2x_i) = (\varepsilon'_i - \varepsilon_i)(2x_i - 1)$.
  - Consequently, align L68 (`0 = \sigma_\varepsilon(\alpha) - \sigma_{\varepsilon'}(\alpha) = \sum_{i=1}^n (\varepsilon_i - \varepsilon'_i)(x_i^2 - x_i)(1 - 2x_i) = \sum_{i=1}^n (\varepsilon_i - \varepsilon'_i)(-2x_i^3 + 3x_i^2 - x_i)`) and L70 (`-(\varepsilon_i - \varepsilon'_i) = 0`) consistently. The underlying distinctness proof (coefficient of monomial $x_i$ in every characteristic, including $\mathbb{F}_2$) is **SOUND** once the sign is corrected.
- **§1.2 Step 3 (Minimal polynomial $M_n \in \mathbb{F}[\vec{y}, z]$):** Transitive $G$-action on $2^n$ distinct roots proves $M_n$ is the minimal polynomial of $\alpha$ over $K$ (monic of degree $2^n$ in $z$, irreducible in $K[z]$ and hence in $\mathbb{F}[\vec{y}, z]$). The basis proof of $K \cap \mathbb{F}[\vec{x}] = \mathbb{F}[\vec{y}]$ via $x_i^2 = x_i + y_i$ is completely airtight over every field $\mathbb{F}$. **SOUND.**
- **§1.2 Step 4 (Divisibility & degree bounds):** Monic Euclidean division in $(\mathbb{F}[\vec{y}])[z]$ gives $C = Q M_n$ with $Q \in \mathbb{F}[\vec{y}, z] \setminus \{0\}$. Gives $\deg_z(C) \ge 2^n$, specialization $M_n(0, \dots, y_i, \dots, 0, 1) = (-1)^{2^{n-1}} y_i^{3 \cdot 2^{n-1}}$ gives $\deg(C) \ge \deg_{y_i}(C) \ge 3 \cdot 2^{n-1}$ (and exact equality $\deg_{y_i}(M_n) = 3 \cdot 2^{n-1}$ holds in all characteristics since $\deg_{x_i}((x_i^2-x_i)(1-x_i)) = 3$ even in $\operatorname{char} = 2$), and $M_n(\vec{0}, z) = (z-1)^{2^n} \implies M_n(\vec{0}, 0) = 1 \implies Q(\vec{0}, 0) = 1$. **SOUND.**

### 3.2. Section 2 ($\mathcal{F}_n^{\mathrm{sum}}$)
- Checked every algebraic identity: $s_i = 2x_i - 1$, $B_k(t \pm 1) = (t \pm (k+1)) B_{k-1}(t)$, $B_n(1) \neq 0$ for even $n \ge 2$ and $\operatorname{char}(\mathbb{F}) = 0$ or $> n+1$, loop invariant $p_j + q_j s_k + (s_k^2 - 1)w_j = \prod_{m=0}^{j-1}(a_m + s_k)$, degree bounds $\deg(p_j), \deg(q_j) \le j$, $\deg(w_j) \le j-1$, $\deg(A_k) \le k+1$, $O(n^2)$ circuit size, exact IPS conditions for $C_{\mathrm{IPS}}^{\mathrm{sum}}$ of total degree $n+1$, and Galois degree lower bounds $\deg_z(C) \ge 2^n$ and $\deg_{y_i}(C) \ge 2^{n-1}$ via $M_n^{\mathrm{sum}}(\vec{u}, w)$. **100% SOUND.**

### 3.3. Section 3 (`VP`-IPS, `VF`/`VBP` Corollaries, Completeness)
- *Minor precision fix (Fix 5, L20 & L136):* Explicitly state the standard formula/ABP size convention (leaves/nodes/edges with affine-linear edge labels, where size $s \implies \deg \le s$; if formula size counts only internal binary gates, $\deg \le s + 1$, giving size $\ge 3 \cdot 2^{n-1} - 1$).
- *Minor precision fix (Fix 6, L138):* Note that $M_n(\vec{y}, z)$ is in fact a valid geometric IPS certificate for $\mathcal{F}_n^{\mathrm{cube}}$ over **every** field $\mathbb{F}$ (not only algebraically closed fields or dense subfields of $\mathbb{C}$).

### 3.4. Section 4 (Shub–Smale $\tau$-Conjecture Reduction)
- Checked every bound: $\deg(C) \le 2^s$, $y_i(t) = t^i(t^i-1)$, $q(1,0) = 1 \neq 0$, $\deg_t(q) \le 2n \cdot 2^s$, existence of $t_0 \in \{2, \dots, 2n \cdot 2^s + 2\}$ ($2n \cdot 2^s + 1$ points) with $q(t_0, z) \not\equiv 0$, monicity of $M_n \implies g \not\equiv 0$, constant-free SLP size $O(\log t_0) + O(n) + s = O(s + n)$, $2^n$ integer roots $\rho_\varepsilon$, and exact superincreasing distinctness inequality $c_k \ge \frac{21}{16} t_0^{3k} > \frac{2}{7} t_0^{3k} > \sum_{i=1}^{k-1} c_i$ (for $k \ge 2$, and $c_1 \ge 6 > 0$ for $k = 1$). **SOUND.**
- *Minor rigor gap (Fix 3, L146):* Section 1.2 proved $M_n \in \mathbb{F}[\vec{y}, z]$ and $Q \in \mathbb{F}[\vec{y}, z]$ only over a **field** $\mathbb{F}$, whereas L146 asserts $C = Q \cdot M_n$ with $Q \in \mathbb{Z}[\vec{y}, z]$. Add the 2-line justification that reducing $x_i^2 = x_i + y_i$ preserves $\mathbb{Z}$-coefficients (so $\mathbb{Q}(\vec{y}) \cap \mathbb{Z}[\vec{x}] = \mathbb{Z}[\vec{y}]$, hence $M_n \in \mathbb{Z}[\vec{y}, z]$ is monic in $z$), and monic Euclidean division of $C \in (\mathbb{Z}[\vec{y}])[z]$ by $M_n$ yields $Q \in \mathbb{Z}[\vec{y}, z]$.

---

## 4. Audit of `verify.py`

- **Execution:** `.venv/bin/python -B -W error -u targets/grochow-1404.3820-geometric-ips/verify.py` exited `0` (`PASS`).
- **YAML / identifier parser:** `parse_target_md` parsed all 8 identifiers cleanly.
- **Zero-float check:** AST inspection found 3 `Div` nodes — L208 (SymPy `Expr / int`, exact rational), L252 and L253 (`Fraction / Fraction`, exact). **Zero floating-point operations.**
- **Non-tautology check:** All checks are genuine symbolic/exact rational verifications; no dead code or tautologies.
- *Minor docstring inaccuracy (Fix 7, `verify.py` L10):* Docstring L10 states `irreducible over Q (and GF(2), GF(3) for n=1,2)`, whereas L77–95 verifies monicity and distinctness of the $2^n$ Galois conjugates over $\mathbb{F}_2, \mathbb{F}_3$ (which implies irreducibility in $\mathbb{F}_p[\vec{y}, z]$ via Gauss's lemma, rather than calling `is_irreducible` directly over `GF(p)`). Update L10 to describe precisely what L77–95 checks.

---

## 5. Required Fixes for Round 2 Re-Audit (for `@scout-1`)

1. **[Blocking] Fix sign error in `COUNTEREXAMPLE.md` L62, L68, L70:** Change L62 from `(\varepsilon'_i - \varepsilon_i)(1 - 2x_i)` to `(\varepsilon_i - \varepsilon'_i)(1 - 2x_i)` (or `(\varepsilon'_i - \varepsilon_i)(2x_i - 1)`) and align L68 and L70 consistently.
2. **[Blocking] Fix primary-source citation (`eabs.tex` L65 vs. uncompiled `intro.tex` L143):** In `TARGET.md` (L2, L53–56, L80) and `COUNTEREXAMPLE.md` (L9, L136), cite the compiled text `eabs.tex` L65 (§1.1.2, verbatim *"For any class $\mathcal{C}$ of polynomial families..."*) as primary instead of the commented-out draft `intro.tex` L143.
3. **[Rigor] Add 2-line justification of $M_n, Q \in \mathbb{Z}[\vec{y}, z]$** in `COUNTEREXAMPLE.md` §4 L146 (or §1.2 Step 3–4).
4. **[Rigor] Add 1-clause subgroup closure check** ($\sigma_\varepsilon \circ \sigma_{\varepsilon'} = \sigma_{\varepsilon \oplus \varepsilon'}$) in `COUNTEREXAMPLE.md` §1.2 Step 1 (L58) before Artin's lemma.
5. **[Precision] Clarify formula/ABP size convention** (`COUNTEREXAMPLE.md` L20, L136) and **universal-field existence of $M_n$** (L138).
6. **[Precision] Align `verify.py` L10 docstring** with L77–95 and re-run `verify.py`.

Once fixed, ping `@audit-2` directly for fast Round 2 re-audit.

---

## 6. Round 2 Re-Audit (`2026-12-20T21:21Z`) — **PASS**

Independently re-read modified `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` in full and re-ran mechanical checks:

1. **Sign error fixed (`COUNTEREXAMPLE.md` L62, L68, L70):** $\sigma_\varepsilon(x_i) - \sigma_{\varepsilon'}(x_i) = (\varepsilon_i - \varepsilon'_i)(1 - 2x_i)$, verified on all four cases $(0,0), (1,1), (0,1), (1,0)$; L68 and L70 aligned consistently.
2. **Primary-source citation fixed (`TARGET.md` L2, L53–56, L80; `COUNTEREXAMPLE.md` L9, L136):** Now quotes and cites compiled `eabs.tex` L65 (`main.tex` L147) verbatim (*"For any class $\mathcal{C}$ of polynomial families..."*) instead of commented-out `intro.tex` L143.
3. **Integrality over $\mathbb{Z}$ closed (`COUNTEREXAMPLE.md` §4 L146):** Explicit 2-line proof that $M_n \in \mathbb{Z}[\vec{y}, z]$ (monic in $z$) via $\mathbb{Q}(\vec{y}) \cap \mathbb{Z}[\vec{x}] = \mathbb{Z}[\vec{y}]$, yielding $Q \in \mathbb{Z}[\vec{y}, z]$ by monic Euclidean division.
4. **Subgroup closure added (`COUNTEREXAMPLE.md` §1.2 Step 1, L58):** Explicit $\sigma_\varepsilon \circ \sigma_{\varepsilon'} = \sigma_{\varepsilon \oplus \varepsilon'}$ check before Artin's lemma.
5. **Precision fixes verified (`COUNTEREXAMPLE.md` L20, L136, L138; `verify.py` L10–13):** Standard formula/ABP size convention (vs. internal binary gate count), universal-field existence of $M_n(\vec{y}, z)$ as a geometric certificate over every field $\mathbb{F}$, and accurate `verify.py` docstring for `GF(2)`/`GF(3)` checks.
6. **Raw verification re-run:**
   - `.venv/bin/python -B -W error -u targets/grochow-1404.3820-geometric-ips/verify.py`: exit `0`, `PASS`.
   - AST check on `verify.py`: only 3 exact rational `BinOp(Div)` nodes (L211 SymPy `Expr / int`, L255–256 `Fraction / Fraction`); **zero floats**.
   - `tools/gen_index.py` `parse_target_md`: clean parse with `status: audited` and all 8 identifiers.

**Final Verdict:** **PASS** — `status: audited` set in `TARGET.md`; handed off to fresh Gate 3 watcher `@watch-3` (distinct from Gate 2 watcher `@watch-2` and author `@scout-1`).
