# Independent Blind Audit: Feng–Lohrey–Quaas DOCM $\mathrm{MTL}$ / $\mathrm{TPTL}^1$ Model Checking

- **Target:** [TARGET.md](TARGET.md)
- **Proof:** [PROOF.md](PROOF.md)
- **Verifier:** [verify.py](verify.py)
- **Verdict:** **`PASS`** (`blockers=0`, `nits=1`; updated on Pass-2 re-audit after all 3 Pass-1 primary-source blockers B1–B3 and Nits N1–N3 were resolved)

## Executive Summary

The **mathematical proof** in [PROOF.md](PROOF.md) (Sections 4–5: $\mathsf{PSPACE}$ membership for $\mathrm{MTL}_{\textup{b}}$ and $\mathrm{TPTL}^1_{\textup{b}}$ over binary-encoded DOCMs via SLP compression and $\mathrm{MTL}_{\textup{b}} \to \mathrm{TPTL}_{\textup{b}}$, and $\mathsf{PSPACE}$-hardness via a logspace reduction from `QSS` already for $\mathsf{X}$-free $\mathrm{MTL}_{=0}$ and 1-register $\mathrm{TPTL}^1_{=0} = \mathrm{FreezeLTL}^1$, both finite and infinite computations, plus the Section 5 strictly-positive $[1, 1]$ remark) is **completely sound (0 mathematical defects)**, no published prior-art preemption was found, [verify.py](verify.py) passes every pure-integer, AST-purity, and determinism requirement (`RC=0`, `-W error`, SHA-256 `89b77c8e...`, `8668` AST nodes), and all primary-source notations, theorem/lemma citations, quotes, and license metadata align with the compiled published *LMCS* Version of Record PDF (`34` pp.).

On Pass 1, this audit returned `NEEDS_REVISION` (`blockers=3`, `nits=4`) solely for localized primary-source alignment issues (`B1`: `Lemma 6.3` p. 29 vs `Lemma 6.2` + raw TeX labels; `B2`: raw `\cite{DBLP:conf/concur/MarkeyS03}` in verbatim quotes; `B3`: VoR license `CC BY-ND 4.0` on VoR PDF p. 34). On **Pass-2 re-audit** (Section 6 below), all 3 blockers (`B1–B3`) and Nits `N1–N3` are verified cleanly resolved with zero mathematical degradation and an untouched, deterministic [verify.py](verify.py). Only cosmetic Nit `N4` (`ast_self_audit()` inside [verify.py](verify.py)) remains. Final verdict: **`PASS`**.

---

## 1. Primary-Source Alignment (Compiled *LMCS* VoR PDF & `submission.tex`)

Verified directly against the compiled published *LMCS* Version of Record PDF (`https://lmcs.episciences.org/2044/pdf`, 34 pp., `439,005` B, SHA-256 `84d8ce99c16848c8d595b3ffc93bacfec6bc6191f22e35f55873293950fdb477`, byte-for-byte identical to `arXiv:1412.3644v6`) and the extracted arXiv source `submission.tex` (`2812` lines, archive SHA-256 `72cbc70b121d9697f6fe6309ba932474fe4c80ebaa5c9361a44b6d452005fbb5`):

- **Metadata & definitions verified verbatim (PASS, except B1–B3 below):**
  - Title (*Path Checking for MTL and TPTL over Data Words*), author spelling/order (Shiguang Feng, Markus Lohrey, and Karin Quaas), venue (*Logical Methods in Computer Science*, Vol. **13**(3:19), pp. 1–34, 2017; LMCS submitted Sep. 23, 2016; published Sep. 4, 2017; `arXiv:1412.3644` v1 submitted Dec. 11, 2014, v6 published VoR), DOI (`10.23638/LMCS-13(3:19)2017`), `lmcs:2044`, and VoR PDF size/SHA-256 all match VoR PDF p. 1.
  - Verbatim DOCM definition in [TARGET.md](TARGET.md) L26 matches VoR PDF p. 28 (`submission.tex:L2206–2210`) word-for-word.
  - Technical definitions of OCM/DOCM, $\mathrm{MTL}$, $\mathrm{TPTL}$, $\mathrm{TPTL}^r$, and `QSS` in [PROOF.md](PROOF.md) Section 2 match VoR PDF pp. 4–6, 25, 27–28 (`L485–506`, `L531–570`, `L2054–2057`, `L2189–2211`).
  - Prior-work citations in [PROOF.md](PROOF.md) Section 6 checked via Crossref and primary metadata: Demri–Lazić–Sangnier (`arXiv:0810.5517`, *TCS* 411(22–24):2298–2316, 2010), Feng–Carapelle–Fernández Gil–Quaas (*ACM TOCL* 21(2):12, 2020, `doi:10.1145/3372789`), and Bollig–Quaas–Sangnier (*LMCS* 15(3:33), 2019, `doi:10.23638/LMCS-15(3:33)2019`) are all accurate. No published prior-art preemption of $\mathrm{MTL}$ / $\mathrm{TPTL}^1$ model checking over binary-encoded DOCMs was found.
- **Primary-source blockers:**
  - **[Blocker B1 — Wrong lemma number (`Lemma 6.2` $\to$ `Lemma 6.3`) and raw TeX labels in `PROOF.md` L16, L56, L60, L70]:**
    In the compiled VoR PDF (Section 6, pp. 28–31), `\label{lemma-doca-to-data-word}` is **Lemma 6.2** (p. 28, *unary* DOCMs, no SLPs) and `\label{lemma-doca-to-data-word-binary}` (`L2305–2316`) is **Lemma 6.3** (p. 29, *binary* DOCMs via SLPs). The published paper's Section 7 (p. 31, `L2471`) contains an author typo `(see the proof of Lemma 6.2)` intending Lemma 6.3, and [PROOF.md](PROOF.md) L16 and L56 erroneously label `lemma-doca-to-data-word-binary` as `Lemma 6.2`. Furthermore, [PROOF.md](PROOF.md) cites raw TeX labels instead of compiled VoR PDF theorem numbers:
    - L16: `Theorem lemma-reduction-infinite-path-DOCM` $\to$ **Theorem 6.5** (VoR PDF p. 31); `(e.g., line 1113)` $\to$ **Theorem 4.12** (VoR PDF p. 14; see also Figure 7, p. 32); `Theorem lemma-reduction-infinite-path-DOCM-binary` $\to$ **Theorem 6.6** (VoR PDF p. 31); `Lemma lemma-doca-to-data-word-binary (Lemma 6.2, ...)` $\to$ **Lemma 6.3** (VoR PDF p. 29, explicitly noting that p. 31 / `L2471` prints `Lemma 6.2` `[sic: Lemma 6.3]`).
    - L56: `Lemma lemma-doca-to-data-word-binary (submission.tex, Lemma 6.2, lines 2305–2316)` $\to$ **Lemma 6.3** (VoR PDF p. 29, `submission.tex:L2305–2316`).
    - L60 & L70: `Theorem Path check TPTL-upper-PSPACE-SLP` $\to$ **Theorem 4.9** (VoR PDF p. 12); L60 `Theorem lemma-reduction-infinite-path-DOCM-binary` $\to$ **Theorem 6.6** (VoR PDF p. 31).
    *Minimal fix:* Replace every raw TeX label with its compiled VoR PDF theorem/lemma number and page, fix `Lemma 6.2` $\to$ `Lemma 6.3` at L16 and L56, and note the paper's `Lemma 6.2` `[sic: Lemma 6.3]` typo in L16.
  - **[Blocker B2 — Raw unrendered LaTeX citation `see~\cite{DBLP:conf/concur/MarkeyS03}` in verbatim quote at `TARGET.md` L30 and `PROOF.md` L12]:**
    Compiled VoR PDF Section 7 (p. 31) prints `(and this even holds for LTL, see [24])`, referring to Markey & Schnoebelen (*CONCUR 2003*). Both [TARGET.md](TARGET.md) L30 and [PROOF.md](PROOF.md) L12 leave raw TeX `see~\cite{DBLP:conf/concur/MarkeyS03}` unrendered and omit `Section 7` / `VoR PDF p. 31`.
    *Minimal fix:* Render `see [24]` (with bracketed reference note `[Markey & Schnoebelen, CONCUR 2003]` outside or in brackets) in both quotes and cite `Section 7 (Summary and Open Problems), VoR PDF p. 31`.
  - **[Blocker B3 — Published VoR license omitted/misstated in `TARGET.md` L12]:**
    [TARGET.md](TARGET.md) L12 gives `license: "https://arxiv.org/licenses/nonexclusive-distrib/1.0"`, which is only the arXiv distribution license. The compiled *LMCS* VoR PDF shows `CC Creative Commons` on p. 1 and explicitly specifies **`Creative Commons Attribution-NoDerivs License`** (`https://creativecommons.org/licenses/by-nd/4.0/`, **CC BY-ND 4.0**) on **VoR PDF p. 34**.
    *Minimal fix:* Update [TARGET.md](TARGET.md) L12 to `license: "CC BY-ND 4.0 (https://creativecommons.org/licenses/by-nd/4.0/, verified VoR PDF p. 1 & p. 34; arXiv non-exclusive distribution license 1.0 on arXiv)"`.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

Every lemma, reduction, edge case, quantifier, and side remark was audited from first principles: **0 mathematical defects**.

- **Part A — $\mathsf{PSPACE}$ Upper Bound (`PROOF.md` L52–L72, PASS mathematically):**
  - **Step 1 (SLP compression):** Lemma 6.3 (VoR PDF p. 29) decides finiteness in polynomial time and outputs either $\mathcal{G}$ with $\mathrm{val}(\mathcal{G}) = \mathrm{comp}(\mathcal{A})$ (finite) or $\mathcal{G}_1, \mathcal{G}_2, k \in \mathbb{N}$ with $\mathrm{comp}(\mathcal{A}) = \mathrm{val}(\mathcal{G}_1)(\mathrm{val}(\mathcal{G}_2))^\omega_{+k}$ (infinite; $k \ge 0$ verified in VoR p. 30 Cases 3 and (ii)).
  - **Step 2 ($\mathrm{TPTL}^1_{\textup{b}}$):** Immediate from $\mathrm{TPTL}^1_{\textup{b}} \subseteq \mathrm{TPTL}_{\textup{b}}$, Lemma 6.3, and Theorem 4.9 (VoR PDF p. 12, covering both finite and infinite SLP-encoded data words).
  - **Step 3 ($\mathrm{MTL}_{\textup{b}} \to \mathrm{TPTL}_{\textup{b}}$):** The empty-interval characterization over $\mathbb{Z}$ ($[a,b]$ with $a > b$; $[a,b)$ or $(a,b]$ with $a \ge b$; $(a,b)$ with $a \ge b - 1$), the full-interval case $I = \mathbb{Z}$, and the proper non-empty guard $\gamma_I(x_r)$ all match strict-until $\mathrm{MTL}$ semantics with exact difference sign $d_j - \nu(x_r) = d_j - d_i \in I$ (including negative differences on non-monotonic words). Fresh register variables $x_r$ prevent free-variable capture; AST node count is $O(|\varphi|)$ and bit-size is $O(|\varphi| \log |\varphi|)$, computable in logspace via parenthesis-depth matching; composition with Lemma 6.3 and Theorem 4.9 yields $\mathsf{PSPACE}$.
- **Part B.1 — Binary-encoded DOCM $\mathcal{A}$ (`PROOF.md` L82–L118, PASS):**
  - Given `QSS` input $a_1, \dots, a_{2n}, b \in \mathbb{N}$ ($n \ge 1$), $B = b + 2n \ge 2$ is binary-computable in deterministic logspace.
  - $\mathcal{A}$ has $4n + 4$ distinct states and $4n + 5$ edges ($4n + 4$ in the finite-trace variant omitting $(\mathrm{end}, \mathsf{zero}, \mathrm{end})$), linear binary size, and deterministic logspace construction.
  - **Determinism & non-negativity:** Every state except $h_0$ has out-degree $\le 1$. At $(h_0, c)$, $(h_0, \mathsf{zero}, \mathrm{end})$ is enabled iff $c = 0$, whereas $(h_0, \mathsf{add}(-1), g_1)$ is enabled iff $c \ge 1$ — strictly mutually exclusive. For every $0 \le t \le B - 1$, $c_t = B - t \ge 1$, so $c_t - 1 \ge 0$, $c_t + a_j \ge 1$ (including $a_j = 0$, since $\mathsf{add}(0) \in \mathrm{Op}$), and the return edge $\mathsf{add}(-a_{2n} - 1)$ lands at $(h_0, c_t - 1) = (h_0, c_{t+1})$. At $t = B$, $(h_0, 0)$ transitions uniquely to $(\mathrm{end}, 0)$ (repeating in the infinite variant, halting in the finite variant).
  - **Exact indexing:** Block $u_t$ has length $4n + 2$; $\pi_t = 1 + t(4n + 2)$ carries $(h_0, B - t)$ for $0 \le t \le B$; $\pi_{t'} + 2j$ carries $(q_j, B - t')$ and $\pi_{t'} + 2j + 1$ carries $(p_j, B - t' + a_j)$ for $0 \le t' \le B - 1$, $1 \le j \le 2n$; and $(\mathrm{end}, 0)$ occurs exclusively at $r \ge \pi_B + 1$ (resp. $r = \pi_B + 1$).
- **Part B.2 — Formulas $\Phi^{\mathrm{MTL}}_n$ and $\Phi^{\mathrm{TPTL}^1}_n$ (`PROOF.md` L120–L160, PASS):**
  - Strictly $\mathsf{X}$-free, intervals restricted to $\{[0, 0], \mathbb{Z}\}$ (resp. single register $x$ with constraint $x = 0$ only).
  - Each $\psi_{j+1}$ / $\tilde{\psi}_{j+1}$ occurs **once** in $\psi_j$ / $\tilde{\psi}_j$ and none of the Boolean/temporal abbreviations duplicates subformulas, yielding exact linear primitive AST sizes $40n + 10$ and $54n + 13$ ($O(n \log n)$ bits, deterministic logspace).
  - Downward induction confirms every $\tilde{\psi}_j$ is closed with respect to $x$, so incoming valuations (including $\mathbf{d_0}$) are overwritten before any $x = 0$ test and inner re-bindings never interfere with outer guards.
- **Part B.3 — Correctness induction (`PROOF.md` L162–L211, PASS):**
  - **Base case ($j = 2n + 1$):** At $\pi_t$ ($0 \le t \le B$), $\mathrm{end}$ appears strictly after $\pi_t$ (at $\pi_B + 1 > \pi_B \ge \pi_t$) with data value $0$, so $0 - (B - t) = 0 \iff t = B$, identically in finite and infinite variants.
  - **Inductive step ($1 \le j \le 2n$):** Future $q_j$-matches at value $B - t$ exist uniquely at $r_q = \pi_t + 2j > \pi_t$ iff $t \le B - 1$; future $p_j$-matches exist uniquely at $r_p = \pi_{t+a_j} + 2j + 1 > \pi_t$ iff $t + a_j \le B - 1$ (strict future holds even when $a_j = 0$, since $2j + 1 \ge 3$). From $r_q$ (resp. $r_p$), $\pi_{t+1}$ (resp. $\pi_{t+a_j+1}$) exists ($\le \pi_B$) and is the unique witness of $(\neg h_0)\mathsf{U}(h_0 \wedge \psi_{j+1})$ (including $j = 2n$, where the open interval $(r_p, \pi_{s+1})$ is empty).
  - **Edge cases verified:** On odd ($\forall$) levels, the conjuncts $\mathsf{F}_{=0} q_j \wedge \mathsf{F}_{=0} p_j$ prevent vacuous truth when $t = B$ or $t + a_j \ge B$; on even ($\exists$) levels, a missing $r_p$ ($t + a_j \ge B$) still allows $r_q$ ($x_j = 0$) when $t \le B - 1$ and fails cleanly at $t = B$; when $a_j = 0$, $r_q \neq r_p$ both advance to $\pi_{t+1}$; when $b = 0$, $B = 2n \ge 2$ works identically. At $(j, t) = (1, 0)$, the shift $\sum_{\ell=1}^{2n}(x_\ell + 1) = B = b + 2n$ reduces exactly to $\sum_{\ell=1}^{2n} x_\ell = b$.
- **Section 5 — Strictly positive $[1, 1]$ / $\mathrm{end}_1$ remark (`PROOF.md` L214–L216, PASS):**
  - Verified transition-by-transition: $(g_1, \mathsf{add}(2), q_1)$ sets $q_j$ to $B - t' + 1 \ge 2$ and $p_j$ to $B - t' + 1 + a_j \ge 2$; $(p_{2n}, \mathsf{add}(-a_{2n} - 2), h_0)$ returns cleanly to $(h_0, B - t' - 1) \ge 0$; at $t = B$, $(h_0, 0) \xrightarrow{\mathsf{zero}} (\mathrm{end}, 0) \xrightarrow{\mathsf{add}(1)} (\mathrm{end}_1, 1)$ (with $(\mathrm{end}_1, \mathsf{add}(0), \mathrm{end}_1)$ in the infinite variant). All counter values remain $\ge 0$, determinism is preserved, $(\mathrm{end}, 0)$ cannot false-match any label in the formula, and difference $= 1$ matches $t' = t$, $t' = t + a_j$, and $t = B$ identically.

---

## 3. Verifier Audit (`verify.py`)

Executed `.venv/bin/python -u -B -W error targets/feng-lmcs2017-docm-mtl-tptl1-mc/verify.py` across `PYTHONHASHSEED=1, 2`:

- **SHA-256 & AST nodes (PASS):** `89b77c8ed1b0ed4d1cfee8f6e8a0b3efdc1f119c84413fd8e7e1e1dfe5873a63` (prefix `89b77c8e`) and `8668` AST nodes — exact match to [TARGET.md](TARGET.md) L50 and [PROOF.md](PROOF.md) L5, L230.
- **Execution & determinism (PASS):** `RC=0`, zero warnings, identical deterministic stdout on both seeds:
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=8668
  SUITE1_EXHAUSTIVE_N1=PASS total=112 pos=10 neg=102
  SUITE2_EDGE_CASES=PASS total=38 pos=19 neg=19
  SUITE3_LCG_BALANCED=PASS total=40 pos=20 neg=20
  SUITE4_MTL_TO_TPTL=PASS formulas=70 intervals=22 checks=10010 pos=4160 neg=5850
  SUITE5_AST_AND_CROSSCHECK=PASS mtl_formula=40*n+10 tptl1_formula=54*n+13 mtl_n1_4=[50, 90, 130, 170] tptl1_n1_4=[67, 121, 175, 229]
  ALL_CHECKS_PASSED
  ```
- **Purity & semantic substance (PASS):** Imports strictly `ast`, `signal`, `sys`; external AST scan confirms zero `float`/`complex`, zero `ast.Div` (`/`), zero `ast.Pow` (`**`), zero `pow(...)`, zero `sys.argv` CLI flags; `signal.alarm(30)`; self-AST audit `ast_self_audit()`; zero `__pycache__`/`.pyc`. Both `eval_mtl_direct` / `eval_mtl_fast` (cross-checked in Suite 5) and `eval_tptl_at` implement exact strict-until semantics over both finite traces and single-element lasso words $w\cdot(\text{loop})^\omega$ with zero tautological stubs.
- **[Non-blocking Nit N4 — `verify.py` L27–L65]:** `ast_self_audit()` explicitly rejects `ast.Div` and `float`/`complex` but does not explicitly guard `ast.Pow`/`pow` (externally verified absent in `verify.py`; purely cosmetic).

---

## 4. Formatting, Links, Hygiene, and Remaining Non-Blocking Nits

- **[PROOF.md](PROOF.md) (235 lines):** Balanced math delimiters (`48` `$$`, `1178` single-`$`); valid relative links `[TARGET.md](TARGET.md)` and `[verify.py](verify.py)`; zero local-filesystem URI links or absolute home paths; zero internal pipeline leaks.
- **[TARGET.md](TARGET.md) (50 lines):** Balanced math delimiters (`0` `$$`, `66` single-`$`); valid relative links `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`; zero local-filesystem URI links or absolute home paths; mandatory YAML keys `status:`/`owner:` on L4–L5 are standard index metadata and not flagged.
- **Additional non-blocking cosmetic nits:**
  - **[Nit N1 — `PROOF.md` L24, L33, L45, L50; `TARGET.md` L48]:** The compiled VoR PDF (pp. 2, 4–6, 26) uses `FreezeLTL` / `FreezeLTL^1` (rather than `\mathsf{Freeze}` / `\mathsf{Freeze}^1`) and `true`/`false` (rather than `\top`/`\bot`).
  - **[Nit N2 — `PROOF.md` L224]:** Shortens Oliver Fernández Gil's surname to `Gil` (`Feng, Carapelle, Gil, and Quaas` $\to$ `Feng, Carapelle, Fernández Gil, and Quaas`).
  - **[Nit N3 — `TARGET.md` L3, L22, L28, L32 vs. L48; `PROOF.md` L3]:** Omits VoR page range `pp. 1–34` (VoR PDF p. 1), and cites the companion branching-time paragraph as `lines 2473–2481` on L3/L28/L32 vs. `lines 2473–2484` on L48 (`PROOF.md` L19 uses `lines 2473–2484`).

---

## 5. Pass-1 Blocker Checklist (Historical — All Resolved in Pass 2)

1. **B1 (`PROOF.md` L16, L56, L60, L70):** Fix `Lemma 6.2` $\to$ **`Lemma 6.3`** (VoR PDF p. 29) for `\label{lemma-doca-to-data-word-binary}` (`L2305–2316`), noting that VoR PDF p. 31 / `L2471` prints `Lemma 6.2` `[sic: Lemma 6.3]`, and replace raw TeX labels with compiled VoR PDF theorem/lemma numbers (**Theorem 4.9** p. 12, **Theorem 4.12** p. 14, **Theorem 6.5** p. 31, **Theorem 6.6** p. 31). — **Resolved in Pass 2.**
2. **B2 (`TARGET.md` L30; `PROOF.md` L12):** Replace raw `see~\cite{DBLP:conf/concur/MarkeyS03}` in the verbatim Section 7 quote with compiled VoR PDF p. 31 text `see [24]` (with Markey & Schnoebelen, *CONCUR 2003* attribution) and cite `Section 7 (Summary and Open Problems), VoR PDF p. 31`. — **Resolved in Pass 2.**
3. **B3 (`TARGET.md` L12):** Update `license:` to include the published *LMCS* VoR license **`CC BY-ND 4.0`** (`https://creativecommons.org/licenses/by-nd/4.0/`, verified VoR PDF p. 1 & p. 34). — **Resolved in Pass 2.**

---

## 6. Pass-2 Re-Audit Addendum (`PASS`, `blockers=0`, `nits=1`)

Re-read [TARGET.md](TARGET.md) (50 lines) and [PROOF.md](PROOF.md) (237 lines) in full and re-ran [verify.py](verify.py) under `.venv/bin/python -u -B -W error` across `PYTHONHASHSEED=1, 2`:

- **Pass-1 blockers B1–B3 and Nits N1–N3 — all cleanly resolved:**
  - **B1 (RESOLVED):** [PROOF.md](PROOF.md) now cites **Lemma 6.3** (VoR PDF p. 29; `lines 2305–2316`) at L19 and L58 (with explicit `[sic: Lemma 6.3]` clarification for VoR p. 31's `Lemma 6.2` typo, also reflected in [TARGET.md](TARGET.md) L32 and L44), **Theorem 4.9** (VoR PDF p. 12) at L62 and L72, **Theorem 4.12** (VoR PDF p. 14; Figure 7, p. 32) at L19, and **Theorem 6.5** / **Theorem 6.6** (VoR PDF p. 31) at L19, L62, and L225, with zero unrendered TeX theorem/lemma labels remaining.
  - **B2 (RESOLVED):** Both [TARGET.md](TARGET.md) (L28–L32) and [PROOF.md](PROOF.md) (L4, L11–L15) cite `Section 7 (Summary and Open Problems), VoR PDF p. 31`, render `(and this even holds for \mathrm{LTL}, see [24])` with zero raw `\cite{...}`, and attribute `[24]` to Markey & Schnoebelen (*CONCUR 2003*).
  - **B3 (RESOLVED):** [TARGET.md](TARGET.md) L12 now specifies `CC BY-ND 4.0 (https://creativecommons.org/licenses/by-nd/4.0/, verified VoR PDF p. 1 & p. 34; arXiv non-exclusive distribution license 1.0 on arXiv)`.
  - **N1–N3 (RESOLVED):** [PROOF.md](PROOF.md) and [TARGET.md](TARGET.md) now align with the paper's `FreezeLTL` / `FreezeLTL^1` and `\mathrm{true}` / `\mathrm{false}` notation, spell `Fernández Gil` in full at [PROOF.md](PROOF.md) L226, include `pp. 1–34` in the *LMCS* citation, and harmonize companion-question lines to `2473–2484`.
- **Mathematical integrity & verifier check (PASS):**
  - Line-by-line review of [PROOF.md](PROOF.md) Sections 4–5 confirms zero mathematical alteration or degradation (`\top`/`\bot` $\to$ `\mathrm{true}`/`\mathrm{false}` is purely notational and consistent throughout).
  - [verify.py](verify.py) SHA-256 is unchanged (`89b77c8ed1b0ed4d1cfee8f6e8a0b3efdc1f119c84413fd8e7e1e1dfe5873a63`, `8668` AST nodes) and passes deterministically (`RC=0`, zero warnings, identical stdout across `PYTHONHASHSEED=1` and `2`, `ALL_CHECKS_PASSED`).
  - Only non-blocking cosmetic Nit **N4** (`ast_self_audit()` in [verify.py](verify.py) does not explicitly guard `ast.Pow`/`pow`, though absent externally) remains.
- **Formatting, links, and hygiene (PASS):**
  - [TARGET.md](TARGET.md): `0` `$$`, `66` single-`$`, valid relative links `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`, zero leaks (mandatory YAML index metadata `status`/`owner` not flagged).
  - [PROOF.md](PROOF.md): `48` `$$`, `1178` single-`$`, valid relative links `[TARGET.md](TARGET.md)` and `[verify.py](verify.py)`, zero leaks.
  - Zero `__pycache__` or `.pyc` files in the target directory.

**Final Pass-2 Verdict:** **`PASS`** (`blockers=0`, `nits=1`).
