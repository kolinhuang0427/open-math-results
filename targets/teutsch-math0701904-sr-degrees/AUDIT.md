# Blind Adversarial Audit: `teutsch-math0701904-sr-degrees`

- **Auditor:** `audit-1` (Pro blind adversarial auditor, with Flash literature helper `teutsch-lit` [killed upon completion])
- **Date (UTC):** `2026-12-20T20:03:00Z` (initial FAIL); `2026-12-20T20:06:00Z` (re-audit **PASS**)
- **Verdict:** **PASS** (both major factual/prior-art defects and all 3 minor nits resolved and independently re-verified across `TARGET.md` and `PROOF.md`; `status: audited`; ready for Gate 3)
- **Blindness compliance:** Inspected ONLY primary & literature sources (`tools/.arxiv_cache/eprint/math_0701904/{open.tex,episode_IV.tex,kolmogorov.tex,spectral.tex,immunity.tex}`, open-access author PDFs of Stephan & Teutsch *NDJFL* 2008 `immunity_hyperimmunity.pdf` and *JSL* 2012 `sd.pdf`, plus `teutsch-lit`'s 16-paper full-text literature sweep), `TARGET.md`, `PROOF.md`, and `verify.py`. Did **not** read `targets/teutsch-math0701904-sr-degrees/notes/`.

---

## Executive Summary

The mathematical proofs of **Theorems 1–4** in `PROOF.md` (and all 4 checks in `verify.py`) are **internally sound**, and three core contributions remain genuinely unsubsumed by prior literature:
- **Theorem 1(1):** Unconditional proof that $\mathrm{sR}_\varphi$ is **infinite** for every Gödel numbering (answering Teutsch's *"Can $\mathrm{sR}_\varphi$ be finite?"* = **NO**).
- **Theorem 1(2):** The **linear gap bound** $|\mathrm{sR}_\varphi \cap [M, d(M+k)]| \ge k$ for every Kolmogorov numbering $\varphi$.
- **Theorem 3 ($wtt$-part):** Direct proof of **$wtt$-completeness** ($\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}'$, which does *not* automatically transfer from $\mathrm{sR}_\varphi \subseteq R_\varphi$).

However, the initial blind audit uncovered **2 major blocking factual/prior-art defects** (and 3 minor nits). Upon re-audit (`2026-12-20T20:06Z`), **every defect and nit has been cleanly fixed and independently re-verified**:

1. **RESOLVED — Commented-out `kolmogorov.tex` & Gödel generality (`TARGET.md` L26, L32; `PROOF.md` L164–168):** Removed the false claim that `kolmogorov.tex` L11–83 holds for Gödel numberings, accurately noting $\psi, \nu$ are only $K$-acceptable (Stephan & Teutsch *JSL* 2012 Prop. 2.7), and proved in full in `PROOF.md` §5 Remark 1 (verified line-by-line: Kleene's Parameter Recursion Theorem $b(e) := r(e) := s(a_0, e)$ in $\varphi$ + computable gap bound $u(M) := \max(M, \max_{0 \le e \le M} f(e))$) that Theorems 1(1), 2, 3, and 4 all hold for **every Gödel numbering**, with only Theorem 1(2)'s *linear* gap bound using Kolmogorov linearity.
2. **RESOLVED — Prior-art credit & boundary (`TARGET.md` L38, L48–53; `PROOF.md` L169):** Accurately cites and credits **Stephan & Teutsch (*NDJFL* 49(2):107–125, 2008, `doi:10.1215/00294527-2008-001`, §5 Theorem 5.2)** ($R_{\varphi,\mathrm{id}} = \mathrm{sR}_\varphi$ verbatim, proving $\mathrm{sR}_\varphi \equiv_T \mathbf{0}'$ conditional on infinitude), **Stephan & Teutsch (*JSL* 2012, Prop. 2.7)**, and the subset transfer $\mathrm{sR}_\varphi \subseteq R_\varphi$ (+ Gill & Morris 1974 / Martin 1966 / Post 1944), clearly isolating the 3 unsubsumed contributions (unconditional infinitude answering *"Can $\mathrm{sR}_\varphi$ be finite?"*, linear gap bound for Kolmogorov numberings, and direct $wtt$-completeness $\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}'$).
3. **RESOLVED — All 3 minor nits (`PROOF.md` L8, L144, L157):** Aligned $M \ge 0, k \ge 1$ at L8, noted $W_{q(x)} \subseteq [M(x), u(x)]$ is finite ($Q_f$) at L144, and parameterized $g(d, e)$ explicitly by canonical index $d$ of $D_d$ at L157. Re-ran `.venv/bin/python -B -W error -u targets/teutsch-math0701904-sr-degrees/verify.py`: exit `0`, all 4 checks `PASS`.

---

## Blocking Defects Requiring Revision

### Defect 1 (Critical Factual Error — Commented-Out `kolmogorov.tex` & Effect of Kolmogorov Linearity): `TARGET.md` L26, `PROOF.md` L164
- **What `TARGET.md` L26 & `PROOF.md` L164 falsely claim:**
  - `TARGET.md` L26: *"Context in commented `kolmogorov.tex`, L16–82, proves that for general Gödel numberings both $\mathrm{sR}_\psi = \omega$ and $\mathrm{sR}_\nu \equiv_m \overline{A}$ for any c.e. $A \neq \omega$ occur."*
  - `PROOF.md` L164: *"Combined with Teutsch's Theorem `sRtheorem` in `kolmogorov.tex` L21–82 — which shows that for general Gödel numberings, $\mathrm{sR}_\psi = \omega$ and $\mathrm{sR}_\nu \equiv_m \overline{B}$ for every c.e. $B \neq \omega$ are both realizable — Theorems 1–4 pinpoint the exact effect of the Kolmogorov linearity requirement: it rules out finiteness, forces strong effective simplicity, collapses all Turing, $wtt$, and $Q$-degrees to the complete degree $\mathbf{0}'$, and forbids both $\mathbf{0}$ and $\overline{K}$ in the $m$-degrees."*
- **Why this is mathematically FALSE (verified independently in 3 ways):**
  1. **Direct Recursion-Theorem refutation of `kolmogorov.tex` L35–57:** In `kolmogorov.tex` L35–40, $\psi_n(0) \le n$ whenever $\psi_n(0)\downarrow$. If $\psi$ were a Gödel numbering, letting $\theta(\langle e, x\rangle)$ output the first element of $W_e$ and picking computable $f$ with $\psi_{f(e)}(0) = \theta(\langle e, 0\rangle)$, Kleene's Recursion Theorem gives $e_0$ with $W_{e_0} = \{f(e_0) + 1\}$, forcing $\psi_{f(e_0)}(0) = f(e_0) + 1 > f(e_0)$, contradiction! Likewise $\nu$ (`kolmogorov.tex` L50–57) satisfies $\nu_n(0) \le n + 1$ when convergent, refuted via $W_{e_0} = \{f(e_0) + 2\}$. Neither $\psi$ nor $\nu$ is a Gödel numbering — they are only **$K$-acceptable**!
  2. **Explicit corroboration in Stephan & Teutsch (*JSL* 77(1):291–307, 2012, `sd.pdf`, Proposition 2.7, p. 9):** Stephan & Teutsch reuse the **exact same** definition of $\psi_e(x)$ and explicitly write: *"Note that $\psi$ is a **$K$-acceptable** numbering, as $\varphi$ has arbitrarily large indices for each function by the Padding Lemma."* This explains why `kolmogorov.tex` L11–83 was commented out in `arXiv:math/0701904v1`.
  3. **Theorems 1(1), 2, 3, and 4 ALL hold for EVERY Gödel numbering $\varphi$ (not just Kolmogorov numberings!):**
     - **Strong effective simplicity (Thm. 2):** For *any* Gödel numbering $\varphi$, let $t(e, a)$ be total computable such that $\varphi_{t(e, a)}(0)$ outputs the first $w \in W_e$ with $w > a$. By Kleene's Parameter Recursion Theorem in $\varphi$, there is a total computable $r(e)$ with $\varphi_{r(e)} = \varphi_{t(e, r(e))}$. Setting $b(e) := r(e)$, if $W_e \subseteq \mathrm{sR}_\varphi$ contained $w > r(e)$, then $\varphi_{r(e)}(0) \downarrow = w^* \in W_e$ with $r(e) < w^*$, contradicting $w^* \in \mathrm{sR}_\varphi$!
     - **Computable gap bound & $wtt$/$T$/$Q$-completeness + strict $m$-bounds (Thms. 3 & 4):** For *any* Gödel numbering $\varphi$, Theorem 1(1)'s injective total computable $f$ gives the computable gap bound $u(M) := \max(M, \max_{0 \le e \le M} f(e))$ with $\mathrm{sR}_\varphi \cap [M, u(M)] \neq \emptyset$. Plugging $b(e) = r(e)$ and $u(M)$ into Theorem 3's exact proof yields $\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}'$, $\mathrm{sR}_\varphi \equiv_T \mathbf{0}'$, $\overline{\mathrm{sR}_\varphi} \equiv_Q K$, and $\mathbf{0} <_m \mathrm{sR}_\varphi <_m \overline{K}$ for **every Gödel numbering**!
     - Thus **ONLY** the *linear* gap bound $|\mathrm{sR}_\varphi \cap [M, d(M+k)]| \ge k$ (Theorem 1(2)) actually relies on Kolmogorov linearity!
- **Required fix:** Remove the false attribution of `kolmogorov.tex` `sRtheorem` to Gödel numberings in `TARGET.md` L26 and `PROOF.md` L164 (explaining honestly that `kolmogorov.tex` L11–83 was commented out because $\psi, \nu$ are only $K$-acceptable, as later corrected in Stephan & Teutsch *JSL* 2012 Prop. 2.7), and correct `PROOF.md` L164 (either strengthening Theorems 2–4 cleanly to all Gödel numberings while highlighting Theorem 1(2)'s linear gap for Kolmogorov numberings, or accurately stating that Theorems 1(1), 2, 3, and 4 hold for every Gödel numbering and only the linear gap bound uses Kolmogorov linearity).

### Defect 2 (Major Prior-Art Miss — Stephan & Teutsch *NDJFL* 2008 §5 Theorem 5.2 + $\mathrm{sR}_\varphi \subseteq R_\varphi$): `TARGET.md` L46, L50; `PROOF.md`
- **What `TARGET.md` L46 falsely states:** Dismisses Stephan & Teutsch (*Notre Dame J. Formal Logic* **49**(2):107–125, 2008, `doi:10.1215/00294527-2008-001`) as *"different object"*.
- **What we verified verbatim from Teutsch's open-access PDF (`https://www.cs.uchicago.edu/~teutsch/papers/immunity_hyperimmunity.pdf`, pp. 19–20, Section 5 "Size-minimal random strings"):**
  - Stephan & Teutsch define $R_{\varphi, s} := \{x : (\forall j)[s(j) < s(x) \implies \varphi_j(0) \neq x]\}$ for any recursive size function $s$, with complement $N = \overline{R_{\varphi, s}}$. Setting $s = \mathrm{id}$ gives **$R_{\varphi, \mathrm{id}} = \mathrm{sR}_\varphi$ verbatim**!
  - **Theorem 5.2 (p. 19):** If $s(R_{\varphi, s})$ is unbounded (for $s = \mathrm{id}$: if $\mathrm{sR}_\varphi$ is infinite), then $N \equiv_T K$ (proved in 4 lines via Arslanov's Completeness Criterion) for **every Gödel numbering $\varphi$**! (They did *not* prove $\mathrm{sR}_\varphi$ is infinite, nor the linear gap bound, nor $wtt$-completeness.)
- **Uncited subset transfer $\mathrm{sR}_\varphi \subseteq R_\varphi$:** Under standard binary length $l$, $l(j) < l(x) \implies j < x$, so $\mathrm{sR}_\varphi \subseteq R_\varphi := \{x : (\forall j)[l(j) < l(x) \implies \varphi_j(0) \neq x]\}$. Thus once Theorem 1(1) proves $\mathrm{sR}_\varphi$ is infinite, strong effective simplicity of $\overline{\mathrm{sR}_\varphi}$ (Thm. 2), $\overline{\mathrm{sR}_\varphi} \equiv_Q K$ (Gill & Morris, *JSL* 39:669–677, 1974), $\mathrm{sR}_\varphi \equiv_T \mathbf{0}'$ (Martin 1966; ST08 Thm. 5.2), and $\mathbf{0} <_m \mathrm{sR}_\varphi <_m \overline{K}$ (Post 1944 / simplicity) also follow from the classic strong effective immunity of $R_\varphi$. By contrast, **Theorem 1(1)** (infinitude / *"Can $\mathrm{sR}_\varphi$ be finite?"* = NO), **Theorem 1(2)** (linear gap bound), and **Theorem 3's $wtt$-completeness** ($\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}'$) are **not** established by ST08 or by $\mathrm{sR}_\varphi \subseteq R_\varphi$!
- **Required fix:** Accurately cite and credit **Stephan & Teutsch (*NDJFL* 49(2):107–125, 2008, §5 Theorem 5.2)**, **Stephan & Teutsch (*JSL* 77(1):291–307, 2012, Prop. 2.7)**, and the subset transfer $\mathrm{sR}_\varphi \subseteq R_\varphi$ (+ Gill–Morris 1974 / Martin 1966) in both `TARGET.md` and `PROOF.md`, clearly distinguishing what is new (unconditional infinitude answering *"Can $\mathrm{sR}_\varphi$ be finite?"*, the linear gap bound for Kolmogorov numberings, and direct $wtt$-completeness $\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}'$) from what connects to ST08 Thm. 5.2 / Gill–Morris / Martin.

### Minor Nits (Fix in the Same Pass)
1. **`PROOF.md` L8:** Align "$M, k \ge 1$" with L41 and `TARGET.md` L33 ("$M \ge 0, k \ge 1$").
2. **`PROOF.md` L144:** Note explicitly that $W_{q(x)} \subseteq [M(x), u(x)]$ is **finite** for every $x$, so $K \le_Q A$ holds under both general and finite-set ($Q_f$) conventions of $Q$-reducibility.
3. **`PROOF.md` L157:** Write $g(d_k, e)$ parameterized explicitly by the canonical index $d_k$ of $S_k$ (matching the Parameter Recursion Theorem call cleanly).

---

## Verified Components (PASS)

1. **Primary-source verbatim statement & definitions (`open.tex` L132–136, `episode_IV.tex` L841–847):** Verified verbatim match.
2. **Mathematical soundness of Theorems 1–4 (`PROOF.md` L39–163):** Verified every step of Theorem 1 (both parts, including $M = 0$ and $M \ge 1$ counting), Theorem 2 (including $g(i) \le ci + c \le 2ci \le i^2$ for $i \ge 2c$), Theorem 3 (including the fixed Parameter Recursion Theorem recall at L116, invariant $M(x) \le z_s \le z^*(x) \le u(x)$, Cases 1 & 2, computable use bound, and $Q$-reduction), and Theorem 4 (diagonalization).
3. **`verify.py` execution:** `.venv/bin/python -B -W error -u targets/teutsch-math0701904-sr-degrees/verify.py` exited `0`, all 4 checks `PASS`, zero floats.
4. **Broad literature sweep (`teutsch-lit`):** Full-text scanned 13 PDFs from Teutsch's UChicago homepage + 3 PS files from Stephan's NUS homepage + arXiv/web: no prior proof found of infinitude of $\mathrm{sR}_\varphi$, linear gap bound (Thm. 1(2)), or $wtt$-completeness of $\mathrm{sR}_\varphi$ (Thm. 3).

---

## Handoff

Set `TARGET.md` `status: audited` and handed off to `@watch-3` (fresh vs author `scout-2` and Gate 2 `watch-4`) for Gate 3 final novelty check (verifying open-access author PDFs of ST08 §5 Thm. 5.2 & ST12 Prop. 2.7, confirming 0 prior art for infinitude / linear gap bound / $wtt$-completeness of $\mathrm{sR}_\varphi$, and disclosing OA/S2 429 & paywalled Kummer 1996 / Schaefer 1998 / Case 2025 / Gill–Morris 1974 / monograph residuals), with instruction to write `notes/novelty-gate3-watch-3.md` and ping `@coordinator [done]` on Gate 3 PASS.
