# Blind Adversarial Pro Audit — `targets/castrosilva-2611.22621-ew-fpc/`

- **Auditor:** `audit-1` (Pro `auto`, strict blind audit — read only `TARGET.md`, `PROOF.md`, `notes/check-check-3.md`, `notes/check-check-3.py`, and primary arXiv TeX/HTML cache `tools/.arxiv_cache/{abs/2611.22621.html,eprint/2611.22621/{STOC_submission.tex,STOC_macros.tex}}`; never read author `verify.py` or other scratch notes).
- **Date:** 2026-11-28 UTC
- **Verdict (Pass 2 — Blind Delta Re-Audit):** **PASS** (`written proof, internally audited`) — Both Pass-1 blocking defects and both minor Section 5 precision items cleanly resolved with zero regressions; exact zero-float verification passes (`CHECK3_STATUS: PASS`, `EXIT: 0`, `1248` lines, zero floats/divisions).

---

## Pass 2 — Blind Delta Re-Audit (PASS)

- **Date:** 2026-11-28 UTC
- **Strict blindness:** Read only `TARGET.md`, `PROOF.md`, `AUDIT.md`, `notes/check-check-3.md`, `notes/check-check-3.py`, and primary arXiv TeX/HTML cache (`tools/.arxiv_cache/{abs/2611.22621.html,eprint/2611.22621/{STOC_submission.tex,STOC_macros.tex}}`); never read author `verify.py` or other scratch notes.

### Audited Artifact Fingerprints (Pass 2)

```text
3b5d9ff1fcecedb2bb400cb8d034423d  targets/castrosilva-2611.22621-ew-fpc/TARGET.md
857dd068e385e2499fdebe9e823021f3  targets/castrosilva-2611.22621-ew-fpc/PROOF.md
bcb9e21f4755eb0c7b5e0bc4315eacf6  targets/castrosilva-2611.22621-ew-fpc/notes/check-check-3.md
31f4de892cf9c10f612c66b9495671fc  targets/castrosilva-2611.22621-ew-fpc/notes/check-check-3.py
```

### Verification of All 4 Pass-1 Fixes & Regression Check

1. **Unused-ancilla preprocessing (`PROOF.md` L54):** Cleanly defines $E_n \subseteq A \setminus \{w_{\mathrm{out}}\}$ as the **syntactically** unused non-output ancillas (computable in $\mathrm{PTIME}$ directly from the gate list), proves $E_n \subseteq U_{\mathrm{sem}}$ (semantically untouched non-output ancillas, which is $\mathrm{Aut}(C_n)$-invariant), and constructs $\pi' \in \mathrm{Aut}(C'_n)$ by restricting $\pi$ to $W \setminus U_{\mathrm{sem}}$ and extending by the identity on $U_{\mathrm{sem}} \setminus E_n$. Zero collision with L92 dummy-wire presentations.
2. **Lemma 4.5(2) factor-of-2 product telescoping (`PROOF.md` L228–230):** Explicitly invokes the sharper $\delta_t = 40 k_t \cdot 2^{-R_{\mathrm{fp}}}$ from Lemma 3.2 (`L144`) and round-to-nearest-even $\le \frac{1}{2} 2^{-R_{\mathrm{fp}}}$ ($\eta_t \le \frac{\sqrt{2}}{2} d \cdot 2^{-R_{\mathrm{fp}}} \le d \cdot 2^{-R_{\mathrm{fp}}}$), derives $e_t \le (1 + \delta_t + \eta_t)(e_{t-1} + 1) - 1 \implies e_K \le 2\sum_{t=1}^K (\delta_t + \eta_t)$, and establishes $\|\overline{V}_0 - V_0^{\mathrm{true}}\|_{\mathrm{op}} \le 2(40 s_{i,0} + b^3 2^{b^2}) 2^{-R_{\mathrm{fp}}} \le (112 s_{i,0} + b^3 2^{b^2+1}) 2^{-R_{\mathrm{fp}}}$ and $\|\overline{V}_{B_j} - V_{B_j}^{\mathrm{true}}\|_{\mathrm{op}} \le 2(40 s_{i,j} + b^2 2^{2b}) 2^{-R_{\mathrm{fp}}} \le (112 s_{i,j} + b^2 2^{2b+1}) 2^{-R_{\mathrm{fp}}}$ verbatim.
3. **Internal accumulator guard bits (`PROOF.md` L312):** Explicitly separates stored fixed-point scalars ($L_{\mathrm{num}} = R_{\mathrm{fp}} + 4$, always in $[-6, 6] \subset [-8, 8)$) from exact integer accumulation inside compound fixed-size linear-algebra subroutines using $2b^2 + \lceil \log_2(b!) \rceil + 16$ extra integer guard bits (total accumulator width $< 2 R_{\mathrm{fp}} = O(R_{\mathrm{fp}})$ since $\log_2(b!) \le b^2$ and $R_{\mathrm{fp}} \ge 4b^2 + 40$) before final rounding/clamping.
4. **Stage 3 $N = 1$ edge case (`PROOF.md` L368):** Explicitly wires $\mathrm{is\_block}_i[W]$ to a unary `AND` buffer of $c_1$ when both $|B| = 1$ and $B = W$ ($N = 1$).
5. **Independent checker execution:** `.venv/bin/python -u targets/castrosilva-2611.22621-ew-fpc/notes/check-check-3.py` exited `0` (`CHECK3_STATUS: PASS`, `1248` lines, `AST_FLOATS: []`, `AST_FLOAT_CALLS: []`, `DIV_LINES: []`), covering Suites 0–5 plus explicit checks of the L228–230 telescoping inequalities ($b = 1..8$), L368 $N = 1$ unary `AND` buffer, and L312 guard bits.

---

## Pass 1 History (Superseded by Pass 2 PASS)

- **Verdict (Pass 1):** **FAIL (2 surgical proof-rigor defects + 2 minor Section 5 precision items)** — The core mathematical argument solving Conjecture 3 of `arXiv:2611.22621v1` (bypassing quantum rigidification via $\mathrm{Aut}(C_n)$-equivariant $\mathcal{B}_{\mathrm{maj}}$-circuit compilation, One-Grid Pigeonhole Canonicalization Lemmas 3.1–3.2, Double Cauchy–Schwarz Linear-Rate Intersection Purity Lemma 4.1, Commuting-Projector Union Bound Lemma 4.2, Rayleigh/Davis–Kahan Lemma 4.3, McWeeny Purification Lemma 4.4, Non-Commuting Disjoint-Block Factorization Lemma 4.5(1), Inductive Bures-Angle Propagation Theorem 4.6, and Simple-DAG Majority Gadgets 5.1–5.3) is **completely sound**. However, 2 local deduction/consistency defects and 2 minor Section 5 edge-case precision items must be cleanly patched before PASS.

---

## 1. Audited Artifact Fingerprints (Pass 1)

```text
3b5d9ff1fcecedb2bb400cb8d034423d  targets/castrosilva-2611.22621-ew-fpc/TARGET.md
68bd57f906182e8fbcfaf6b1a3c9c0d5  targets/castrosilva-2611.22621-ew-fpc/PROOF.md
e6a805020018cc89ab76c31a640d926e  targets/castrosilva-2611.22621-ew-fpc/notes/check-check-3.md
3b7497465bb5270a177215e22abfd992  targets/castrosilva-2611.22621-ew-fpc/notes/check-check-3.py
```

---

## 2. Primary-Source, Metadata, and Checker Verification

- **Primary source (`arXiv:2611.22621v1`, `quant-ph`, `cs.CC`, `cs.LO`, submitted `17 Nov 2026`):** Title (*Entanglement Lower Bounds for Symmetric Quantum Circuits*), authors (Davi Castro-Silva, Ryan Dancy, Sergii Strelchuk), sole version `v1`, verbatim Conjecture 3 (`STOC_submission.tex` L720–723), entanglement-width definitions (`STOC_submission.tex` L422–447), Anderson–Dawar citation (`thm:anderson-dawar-fpc` L678–681), and compiled `Theorem 1.5` (`thm:ew-1-computes-fpc`, L158–162) verified directly against primary TeX/HTML cache.
- **Gate 1 checker execution:** `.venv/bin/python -u targets/castrosilva-2611.22621-ew-fpc/notes/check-check-3.py` exited `0` (`CHECK3_STATUS: PASS`, `1232` lines, `AST_FLOATS: []`, `AST_FLOAT_CALLS: []`, `DIV_LINES: []`).
- **Core proof audit:** Independently verified every constant and algebraic identity in Lemmas 3.1, 3.2 (including disguised 1-qubit gate $R_{\pi(u)}(A \otimes I_w) = R_{\mathrm{scal}}(A) \otimes I_2$ equivariance and scalar residual bound $48 \cdot 2^{-R_1}$), Lemma 4.1 (double Cauchy–Schwarz and uniqueness of minimal pure partition $\mathcal{B}_i^*$), Lemma 4.2, Lemma 4.3, Lemma 4.4 (quadratic contraction, gap $> 3/4$, drift, bit-for-bit $P_\tau$-equivariance), Lemma 4.5(1) (non-commuting factorization and polar-decomposition gate reduction), Theorem 4.6 (exact dyadic $\tau_i = 4 K^{2(i-1)} 2^{-R/2}$, left-action $\mathrm{Sym}_c$ conventions, Boolean-atom Schmidt complement reduction, global Bures closure), and Section 5 (Anderson–Dawar simple-DAG axioms, Gadgets 5.1–5.3, Stage 1 $|\mathcal{T}(\vec{w})| \le (b!)^b N^{b^2-b}$, Stage 2 $r_{\max} = N - c \le M_S \le N^b$, and every size/wire exponent in L390–395).

---

## 3. Defects Requiring Resolution

### Defect 1 (Blocking — `PROOF.md` L54 contradicts L92): Unused-ancilla preprocessing claim
- **Issue:** `PROOF.md` L54 instructs the $\mathrm{PTIME}$ preprocessor to delete *"any unused non-output ancilla wire $a \in A \setminus \{w_{\mathrm{out}}\}$ on which no gate acts (noting that the set $E_n$ of such unused ancillas is preserved by every $\pi \in \mathrm{Aut}(C_n)$ fixing $w_{\mathrm{out}}$)"*. This directly collides with `PROOF.md` L92 (*"a gate that acts trivially on one of its wires ($A \otimes I_v$) may be listed as a 2-qubit gate with an arbitrary dummy wire $v$ while its $\pi$-image is listed as a 1-qubit gate on $\pi(u)$ or with a different dummy wire $w \neq \pi(v)$"*):
  - If $E_n$ means **syntactically** unused ancillas (no gate listed on $a$), then $E_n$ is **not** preserved by every $\pi \in \mathrm{Aut}(C_n)$ fixing $w_{\mathrm{out}}$ (concrete counterexample: $n = 2$, $g_1$ listed on $(x_{12}, a_1)$ as $H \otimes I_2$, $g_2$ listed on $(x_{21})$ as $H$, with $\pi$ swapping $x_{12} \leftrightarrow x_{21}$ and $a_1 \leftrightarrow a_2$; then $a_1 \notin E_n$ while $\pi(a_1) = a_2 \in E_n$).
  - If $E_n$ means **semantically** unused ancillas, $E_n$ cannot be decided in $\mathrm{PTIME}$ from black-box $r$-bit entry approximations prior to Lemma 3.2.
- **Required Fix (2 lines):** Explicitly define $E_n \subseteq A \setminus \{w_{\mathrm{out}}\}$ as the **syntactically** unused non-output ancillas (computed directly from the gate list in $\mathrm{PTIME}$), and justify $\Gamma_{\mathrm{Sym}_n}$-symmetry preservation cleanly via $E_n \subseteq U_{\mathrm{sem}}$, where $U_{\mathrm{sem}} \subseteq A \setminus \{w_{\mathrm{out}}\}$ is the $\mathrm{Aut}(C_n)$-invariant set of all semantically untouched ancillas: any $\pi \in \mathrm{Aut}(C_n)$ fixing $w_{\mathrm{out}}$ restricts to a bijection on $W \setminus U_{\mathrm{sem}}$ and extends by the **identity** on $U_{\mathrm{sem}} \setminus E_n$ to an automorphism $\pi' \in \mathrm{Aut}(C'_n)$ fixing $w_{\mathrm{out}}$ (leaving $C_n[|\mathfrak{A}\rangle]$, $\eta(C_n)$, and $\Gamma_{\mathrm{Sym}_n}$-symmetry unchanged).

### Defect 2 (Blocking — `PROOF.md` L228–229): Missing factor-of-2 product-telescoping justification in Lemma 4.5(2)
- **Issue:** At `PROOF.md` L228–229, $\overline{V}_0$ (resp. $\overline{V}_{B_j}$) is a sequential $R_{\mathrm{fp}}$-rounded product of $K \le b^3$ (resp. $\le b^2$) non-unitary consolidated matrices $\overline{A}_1, \dots, \overline{A}_K$. Telescoping $e_t \le e_{t-1}(1 + \delta_t) + \delta_t + \eta_t$ yields $e_K \le \prod_{t=1}^K (1 + \delta_t + \eta_t) - 1 \le 2\sum_{t=1}^K (\delta_t + \eta_t)$, which has a strictly positive quadratic cross-term beyond $\sum_{t=1}^K (\delta_t + \eta_t)$. Therefore the displayed bounds $\|\overline{V}_0 - V_0^{\mathrm{true}}\|_{\mathrm{op}} \le (112 s_{i, 0} + b^3 2^{b^2+1}) 2^{-R_{\mathrm{fp}}}$ and $\|\overline{V}_{B_j} - V_{B_j}^{\mathrm{true}}\|_{\mathrm{op}} \le (112 s_{i, j} + b^2 2^{2b+1}) 2^{-R_{\mathrm{fp}}}$ do **not** follow verbatim from Lemma 3.2(2)'s headline `112 k_e 2^{-R_{\mathrm{fp}}}` and L228's conservative `2^{b^2+1} 2^{-R_{\mathrm{fp}}}` without accounting for the factor of $2$.
- **Required Fix (2 lines):** Explicitly cite the sharper constants already proved in Lemma 3.2 (`L144`: $\delta_t \le 40 k_t \cdot 2^{-R_{\mathrm{fp}}}$) and round-to-nearest-even (entrywise real/imag rounding error $\le \frac{1}{2} 2^{-R_{\mathrm{fp}}}$, hence spectral rounding error $\eta_t \le \frac{\sqrt{2}}{2} d \cdot 2^{-R_{\mathrm{fp}}} \le d \cdot 2^{-R_{\mathrm{fp}}}$, i.e. $\le 2^{b^2} 2^{-R_{\mathrm{fp}}}$ for $\overline{V}_0$ and $\le 2^{2b} 2^{-R_{\mathrm{fp}}}$ for $\overline{V}_{B_j}$), so that product telescoping $\prod (1 + \delta_t + \eta_t) - 1 \le 2\sum (\delta_t + \eta_t)$ immediately yields $\le 2(40 s_{i,0} + b^3 2^{b^2}) 2^{-R_{\mathrm{fp}}} \le (112 s_{i,0} + b^3 2^{b^2+1}) 2^{-R_{\mathrm{fp}}}$ and $\le 2(40 s_{i,j} + b^2 2^{2b}) 2^{-R_{\mathrm{fp}}} \le (112 s_{i,j} + b^2 2^{2b+1}) 2^{-R_{\mathrm{fp}}}$ (alternatively, carry the explicit factor of $2$ into L229–233, which still stays well below the L238 bound $2000(s_i + N + 1)b^3 2^{b^2+3b} 2^{-R_{\mathrm{fp}}}$).

### Minor Precision Items (Section 5 — fix in the same surgical pass)
1. **`PROOF.md` L367 ($N = 1$ edge case in Stage 3):** When $N = |W| = 1$ (e.g. $n = 1, k = 1, A = \emptyset$), the unique block $B = W$ satisfies **both** $|B| = 1$ and $B = W$; explicitly state that omitting both conjunctions wires $\mathrm{is\_block}_i[W]$ to a unary `AND` buffer of $c_1$ (the empty conjunction equals $1$).
2. **`PROOF.md` L311 (Internal wider-bitwidth accumulation for $b \ge 3$):** Clarify that every **stored** $R_{\mathrm{fp}}$-bit scalar stays in $[-6, 6] \subset [-8, 8)$, while internal fixed-size matrix, tensor, superoperator-vector (`L353, L357`), McWeeny (`L195`), purity (`L361`), and $\mathrm{Sym}_c$-averaging (`L359`) subroutines accumulate exact integer sums with $O(b + \log(b!))$ extra integer guard bits (still total width $O(R_{\mathrm{fp}})$ since $R_{\mathrm{fp}} \ge 4b^2 + 40$) before final rounding/clamping to $L_{\mathrm{num}} = R_{\mathrm{fp}} + 4$ bits — eliminating any ambiguity about temporary intermediate partial sums exceeding $8$ when $b \ge 3$.

---

## 4. Recommended Checker Sync (`notes/check-check-3.py`)

After `attack-1` patches the 4 items above, `check-3` should sync `notes/check-check-3.{md,py}` with quick assertions covering: (i) the `L54` syntactically-unused ancilla deletion under a dummy-wire presentation ($E_n \subseteq U_{\mathrm{sem}}$ preserving $\Gamma_{\mathrm{Sym}_2}$-symmetry), (ii) the exact Lemma 4.5(2) product-telescoping inequality with `40 k_e` and RNE $\le d 2^{-R_{\mathrm{fp}}}$, and (iii) the `N = 1` Stage 3 edge case. Ready for a 1-turn Pass-2 blind delta re-audit immediately after sync.
