# Independent Adversarial Audit (Pass 1 — Strictly Blind)

- **Target:** `targets/procaccia-jair2148-junta-conjecture1/`
- **Auditor:** `audit-1` (`auto` / Gemini Pro Next), strictly blind (read only `TARGET.md`, `PROOF.md`, `verify.py`, plus primary sources `jair10486.pdf` and EHRS `arXiv:0806.2555`; did not read `notes/` or prior board posts about this target).
- **Verdict:** **`NEEDS_FIX`**

---

## Executive Summary

The **mathematical proof (`PROOF.md` §§1–5) and target framing (`TARGET.md`) are 100% sound, faithful to the canonical *JAIR* VoR, and independently verified**. Every lemma and axiom check holds without gap:
- Conjecture 1 (§5, p. 174), Definitions 6–7 (pp. 161–163), Remark 4 (p. 166), $m = O(1)$ (§2.1, p. 159), weight-$0$ multiset convention (§2.1, p. 160), and Lemma 9 / Theorem 2 (pp. 174–175) are matched verbatim against the published *JAIR* VoR PDF (`25` pp. = `pp. 157–181`, SHA-256 verified, `0` errata).
- **Distributional Symmetry (Reading A)** faithfully matches Procaccia & Rosenschein's own interpretation of Definition 7(4) on p. 163 (`Pr_{x \sim \mu_n}[S[c_1] = y] = Pr_{x \sim \mu_n}[S[c_2] = y]`) and Proposition 2 (p. 166); pointwise Symmetry (Reading B) cannot even hold on deterministic point-mass nonmanipulator profiles (the image of Conitzer–Sandholm's `CWM -> UVWM` reduction, p. 161) and is transparently non-claimed alongside unbounded-$m$ non-neutral protocols.
- The **EHRS (*TCS* 2009, `doi:10.1016/j.tcs.2009.06.026`)** distinction sentence (`TARGET.md` L62) was verified directly against `arXiv:0806.2555` (pp. 6–7): EHRS study three-axiom "basic juntas" (Hardness, Balance, Dichotomy) explicitly omitting the voting-specific Symmetry axiom.
- All four junta axioms (**Hardness**, **Balance** with $c = 6 \cdot m! \cdot (m+1)!$, **Dichotomy** including $n < N_0$, and **Symmetry** for all positions $i \in \{1, \dots, m+1\}$), the $n = |V|$ voter-count adaptation (§4.1), the Lemma 9 $3/n$ grid bound (§4.2), and the continuous-$r$ remark (§4.3) are airtight and independently confirmed by clean-room checks (including the sharp Lemma C boundary failure at $2^q = B \cdot Q$ vs. universal pass for $2^q > B \cdot Q$, and non-trivial mixed Lemma A(2) instances with $0 < r^*(e_0^-) = 1 - 2^{-s} < 1$).

However, the target is marked **`NEEDS_FIX`** due to **one concrete blocking docstring-vs-code discrepancy inside `verify.py` (`F1`)**:
- **`F1` (`verify.py` L18–L19 and L482):** Module docstring item 6 (`L18–L19`) states:
  > `6. Concrete 3-candidate Borda Partition -> UVWM Hardness embedding (YES {1,2,3} and NO {1,2,4}) inside supp(mu_n^{all}) via sigma = id, plus non-neutral protocol embedding.`
  and `check_borda_partition_embedding()`'s docstring (`L482`) repeats `sigma=id containment in mu_n^{all}`. In reality (`verify.py` L479–L535):
  1. The tested NO-instance at L480 and L534 is **`(1, 1, 4)`** (`NO {1,1,4}`, sum $6 = 2K$), **not** `NO {1,2,4}` (which has odd sum $7$ and is not a valid even-sum `Partition` instance);
  2. `check_borda_partition_embedding()` tests **only** `borda_p_wins` + Lemma C dyadic rounding (`rat_gt`) — it contains **no** non-neutral protocol embedding and never constructs or checks membership in `mu_n^{all}` via `sigma = id`.

---

## 1. Primary Source, VoR, Metadata & Hygiene Checks

| Check | Result | Evidence |
|---|---|---|
| DOI & VoR landing page | **PASS** | `https://doi.org/10.1613/jair.2148` $\to$ `302` $\to$ `200` at `https://jair.org/index.php/jair/article/view/10486`; `0` errata/corrigenda/retractions on landing page. |
| VoR PDF integrity | **PASS** | `https://jair.org/index.php/jair/article/download/10486/25129` HTTP `200`, `251,813` bytes, `25` pages (exact match to `pp. 157–181`), copyright `© 2007 AI Access Foundation. All rights reserved` (JAIR diamond OA), SHA-256 `6640a42ed4fdfebb90132cd1de5920b35390283376521cb829e141cefb44f641` (exact match to `TARGET.md` L11 & L20). |
| Verbatim quote & definitions | **PASS** | Visually verified against PDF pp. 6–7, 10, 18 (journal pp. 162–163, 166, 174): Conjecture 1 (`TARGET.md` L25) matches p. 174 character-for-character; Definition 6 (`p. 161`), Definition 7 (`pp. 162–163`, Refinement coalitional-only), Remark 4 (`p. 166` dyadic grid $D_{q(n)}$), $m = O(1)$ (`p. 159`), multiset weight convention (`p. 160`), and §7.2 (`p. 179`) all match verbatim. |
| EHRS (*TCS* 2009) distinction | **PASS** | Crossref confirmed *Theoretical Computer Science* **410** (2009), pp. 3995–4000 (`doi:10.1016/j.tcs.2009.06.026`); scanned OA preprint `arXiv:0806.2555` (`20` pp., pp. 6–7): confirms EHRS define three-axiom "basic juntas" (Hardness, Balance, Dichotomy) without Symmetry and do not treat UVWM or Conjecture 1. `TARGET.md` L62 is exact. |
| Metadata & `parse_target_md` | **PASS** | `slug='procaccia-jair2148-junta-conjecture1'`, `status='candidate'`, `outcome='proved'`, `owner='scout-3'`, `updated='2026-12-26T19:44:41Z'`, `identifiers=['doi:10.1613/jair.2148', 'jair:10486']`. |
| Siblings / `CONTESTED.md` / `__pycache__` | **PASS** | `0` true siblings across `targets/*/TARGET.md` (5 Procaccia/Rosenschein keyword hits checked — all distinct papers); `CONTESTED.md` absent; `0` `__pycache__` / `.pyc`. |
| Markdown/LaTeX hygiene & leaks | **PASS** | `TARGET.md` (64 lines): `$$=2`, `$=160`, `odd=[]`, `0` body leaks, `## Scope and Non-Claims` (L57–L64) with peer-review/Lean-4 disclaimer. `PROOF.md` (187 lines): `$$=46`, `$=1090`, `odd=[]`, `0` body leaks. |

---

## 2. Adversarial Mathematical Audit (`PROOF.md`)

### 2.1 Framing: Distributional Symmetry (Reading A) vs. Reading B
- **Verified faithful to the paper.** On p. 163 (PDF p. 7), Definition 7(4) states *"The probability that $v$ ranks $c_1$ in the $i$'th place is the same as the probability that $v$ ranks $c_2$ in the $i$'th place,"* and the authors' own explanation for SCWM immediately interprets this distributionally over $x \sim \mu_n$: $\Pr_{x \sim \mu_n}[S[c_1] = y] = \Pr_{x \sim \mu_n}[S[c_2] = y]$. For CWM (deterministic profiles $\nu_e = \delta_{\vec{\pi}}$), Symmetry can *only* be distributional over $x \sim \mu_n$; demanding pointwise Symmetry on every individual $\nu_e$ (Reading B) would automatically exclude every deterministic profile, including the direct Conitzer–Sandholm `CWM -> UVWM` embedding cited on p. 161. Reading A is therefore the exact canonical extension of Definition 7(4) to UVWM, and `TARGET.md` L59–L60 & `PROOF.md` L184 transparently document both Reading A and non-claiming of Reading B.

### 2.2 Lemmas A, B, C (`PROOF.md` L36–L84) — **SOUND**
- **Lemma A (L36–L50):** Under $\mathrm{P} \neq \mathrm{NP}$, $\mathrm{NP}$-hardness of $\mathrm{UVWM}_P$ implies existence of $e^+$ with $r^*(e^+) > 0$ (yielding deterministic point-mass $e_0^+$ with $r^*(e_0^+) = 1$) and $e^-$ with $r^*(e^-) < 1$ (otherwise $\mathrm{UVWM}_P$ reduces to "$r < 1$"). For each of the $K = (m+1)!$ manipulator rankings $\pi^{(k)}$, picking a losing profile $\vec{\pi}_k \in \mathrm{supp}(\nu_{e^-})$ and sampling uniformly from $2^s$ fair-coin outcomes ($s = \lceil \log_2 K \rceil$, $K \le 2^s < 2K$, padding slots $K..2^s-1$ with $\vec{\pi}_1$) yields a fixed constant-time fair-coin sampler $e_0^-$ with $r^*(e_0^-) \le 1 - 2^{-s} < 1$. Valid for all $m \ge 1$ and requires no neutrality, anonymity, or monotonicity of $P$.
- **Lemma B (L52–L66):** Uniform relabeling $\sigma \sim \mathrm{Unif}(S(C \setminus \{p\}))$ fixing $\sigma(p) = p$ gives $\Pr_{\sigma, \vec{\pi}'}[\pi'_v(i) = c] = \frac{1}{m}\Pr_{\vec{\pi}}[\pi_v(i) \neq p]$ for all $v$, all $c \in C \setminus \{p\}$, and all $i \in \{1, \dots, m+1\}$. Exact.
- **Lemma C (L68–L84):** Strict inequality $2^q > B \cdot Q$ gives $r < r_{\mathrm{dyad}} \le r + 2^{-q} < r + (BQ)^{-1}$ for $r < 1$, proving $(r^*(e) > r) \iff (r^*(e) > r_{\mathrm{dyad}})$ with polynomial-time computation of $\lfloor a \cdot 2^q / b \rfloor + 1$. Clean-room confirmed the strict inequality is sharp ($2^q = B \cdot Q$ fails at $B=2, Q=4, q=3, r^*=1/2, r=3/8$).

### 2.3 Main Construction & All Four Axioms (`PROOF.md` L86–L165) — **SOUND**
- **Length partition & edge cases (`L93–L117`):** $q(n) = \lfloor n/2 \rfloor - 1 \ge 1$ and $n_e(n) = \lceil n/2 \rceil$ satisfy $n_e(n) + q(n) + 1 = n$ identically for every even and odd $n \ge 4$ (avoiding parity/length-gap underinclusiveness). For $n < N_0$, $\mu_n = \mu_n^{\mathrm{all}}$ whenever $n \ge 4$ and $\mathcal{E}_n \neq \emptyset$ (vacuous otherwise), satisfying Dichotomy and Symmetry for all $n \in \mathbb{N}$. Overlapping supports across $\mu_n^+, \mu_n^-, \mu_n^{\mathrm{all}}$ only increase $\mu_n(x)$ (preserving Hardness and Dichotomy) and preserve Balance, Symmetry, and uniform $r \in D_{q(n)}$ by linearity of convex mixtures.
- **Hardness (`L121–L132`):** Taking $n := \max(N_0, 2 D(|x_0|) + 2, 2(|e_0| + \ell_{\mathrm{wrap}})) = \mathrm{poly}(|x_0|)$ guarantees $q(n) \ge D(|x_0|)$, $n_e(n) - \ell_{\mathrm{wrap}} \ge |e_0|$, and step-count cap $n_e(n) \ge D(|x_0|) + 1 > t_f(|x_0|)$. Works for both Karp and Turing reductions, under fair-coin PPT samplers or any $2^{\mathrm{poly}(n)}$-LCM rational distribution model. *(Tiny non-blocking phrasing nit `N3` at L122–L124: "Let $n$ be the smallest integer..." vs. explicit $2(|e_0| + \ell_{\mathrm{wrap}})$, which can exceed the smallest odd integer by $1$; L124 itself is strictly true.)*
- **Balance (`L134–L145`):** For all $n \ge N_0$ ($q(n) \ge s \ge 1$):
  - $\Pr[\text{yes}] \ge \frac{1}{3} \cdot \frac{1}{m!} \cdot \frac{2^{q(n)}}{2^{q(n)}+1} \ge \frac{1}{6 m!}$;
  - $\Pr[\text{no}] \ge \frac{1}{3} \cdot \frac{1}{m!} \cdot \frac{2^{q(n)-s}+1}{2^{q(n)}+1} \ge \frac{1}{3 m! 2^s} > \frac{1}{6 m! (m+1)!}$.
  Setting $c = 6 \cdot m! \cdot (m+1)! > 1$ (constant for $m = O(1)$, valid even at $m = 1$) gives exact Balance.
- **Dichotomy (`L147–L156`):** $|\mathcal{E}_n| \le 2^{n_e(n) - \ell_{\mathrm{wrap}}} \le 2^{n_e(n)}$ and $2^{q(n)} + 1 \le 2^{q(n)+1}$ yield $\mu_n(x) \ge (3 \cdot m! \cdot 2^n)^{-1} \ge 2^{-(n + \lceil \log_2(3 m!) \rceil)} = 2^{-\mathrm{poly}(n)}$ for all $n \in \mathbb{N}$ and all $x \in \mathrm{supp}(\mu_n)$. Exact.
- **Symmetry (`L158–L165`):** By Lemma B and the law of total probability over $\tilde{e}$ and the three mixture components, exact Symmetry holds for every voter $v$ (both unconditionally and conditioned on $v$ being present), every $c_1, c_2 \in C \setminus \{p\}$, and every position $i \in \{1, \dots, m+1\}$. Exact.

### 2.4 Alternative Conventions & Compatibility (`PROOF.md` §4, L169–L175) — **SOUND**
- **Voter-count convention $n = |V|$ (L171):** Under the paper's multiset convention (§2.1, p. 160), weight-$0$ dummy voters contribute $0$ votes to every protocol $P$ and receive $\sigma$-relabeled rankings under the wrapper (preserving Symmetry). Verified $p_0(n) = \max(|e_0^+|, |e_0^-|) + (c_1 + 1)n^2$ and $s_0(n) = t_f(n) + c_2 n^2 + c_0$ hold for $n = \max(N_0, v, \ell)$ (including $O(\log n)$-bit voter IDs) and $q(n) = D(n) > n \ge N_0 \ge s$.
- **Lemma 9 / Theorem 2 (L172–L174):** For $2^{q(n)} \ge n$ (exact threshold $n \ge 10$ for $q(n) = \lfloor n/2 \rfloor - 1$, since $2^3 = 8 < 9$ and $2^4 = 16 \ge 10$), any interval $[r' - 1/n, r' + 1/n]$ hits at most $\lfloor 2 \cdot 2^{q(n)}/n \rfloor + 1$ points of $D_{q(n)}$, giving probability $\le 3/n$. Verified in clean-room on $1{,}025$ non-grid rational $r'$.
- **Continuous $r \sim \mathrm{Unif}([0,1])$ (L175):** Accurately notes Hardness, Balance, and Symmetry hold identically while literal point-mass Dichotomy requires Remark 4's discretization.

---

## 3. Code & Clean-Room Verification

### 3.1 `verify.py` Audit
- Command: `.venv/bin/python -B -W error -u targets/procaccia-jair2148-junta-conjecture1/verify.py` $\to$ **exit `0`**, stdout matches `TARGET.md` L53 verbatim:
  ```text
  AST_SELF_AUDIT=PASS nodes=4443 | M2_BORDA_OK atoms=90 sym_checks=6 yes=80/162 no=82/162 mw_neg=0/8 readB_base_fails=True | M2_NONNEUTRAL_OK atoms=90 sym_checks=6 yes=76/162 no=86/162 mw_neg=0/8 | M3_BORDA_OK atoms=792 sym_checks=8 yes=576/1188 no=612/1188 mw_neg=0/32 | DYADIC_ROUND_OK pairs=1496 | BORDA_PART_OK yes=1/4 no=0/4 | LEMMA9_GRID_OK checks=177 | UNBOUNDED_M_OBS_OK=True | ALL_CHECKS_PASSED
  ```
- Independent AST audit: `lines=670`, `nodes=4443`, `imports=['ast', 'itertools', 'pathlib']`, `froms=[]`, `ops=['Add', 'Mult', 'Sub']`, `uops=['Not', 'USub']`, `flts=[]`, `banned=[]`.
- All executed assertions are genuine and non-vacuous. However, **`F1` (blocking)** found docstring-vs-code discrepancies at `verify.py` L18–L19 and L482 (`NO {1,2,4}` vs. actual `(1, 1, 4)` at L534; unimplemented `"inside supp(mu_n^{all}) via sigma = id"` and `"plus non-neutral protocol embedding"`).

### 3.2 Independent Zero-Shared-Code Clean-Room Verification
Wrote and ran an independent `fractions.Fraction` checker in `/tmp/audit_procaccia2007/clean_room.py` (deleted afterward) verifying:
1. Lemma C exact boundary: failure at $2^q = B \cdot Q$ ($B=2, Q=4, q=3, r^*=1/2, r=3/8$) and universal equivalence across all $8{,}100$ pairs $(B, Q, a, u)$ with $1 \le B, Q \le 12$ at minimal $2^q > B \cdot Q$.
2. Non-trivial mixed Lemma A(2) witness where **no** single profile defeats all $K$ manipulator rankings (adversarial non-neutral non-Borda matching protocol on $m=2$, achieving tight $r^*(e_0^-) = 7/8 = 1 - 2^{-3}$, and non-neutral Copeland-style protocol on $m=3$, $r^*(e_0^-) = 31/32 = 1 - 2^{-5}$), verifying exact `Fraction` Balance, Dichotomy, Symmetry (all voters, all positions $1..m+1$), and Reading B failure on full mixtures $\mu_n$.
3. Small-$n$ ($n < N_0$) Dichotomy/Symmetry and bit-length partition $n_e(n) + q(n) + 1 = n$ for $n \in [4, 200]$.
4. Lemma 9 bound $\le 3/n$ on $1{,}025$ **non-grid** rational $r' \in [0, 1]$ (denominators $3, 5, 7, 11, 2^{q+1}$).
5. Voter-count $n = |V|$ padding inequalities (§4.1).

Verbatim clean-room stdout (`exit 0`):
```text
CLEAN_LEMMA_C_OK boundary_fail_at_eq=True exhaustive_pairs=8100
CLEAN_M2_ADV_NONNEUTRAL_OK p_yes=68/81 p_no=13/81 r_neg_tight=7/8 min_p=1/162
CLEAN_M3_NONNEUTRAL_OK p_yes=21/22 p_no=1/22 r_neg=31/32 min_p=1/396
CLEAN_SMALL_N_EDGE_OK n_range=4..200 small_n_dichotomy=True
CLEAN_LEMMA9_NONGRID_OK checks=1025
CLEAN_VOTER_COUNT_CONV_OK checks=3
CLEAN_ROOM_PROCACCIA2007_ALL_OK
```

---

## 4. Required Fix for Pass 2 (`NEEDS_FIX`)

1. **`F1` (Blocking — `verify.py` L18–L19, L482):** Resolve the docstring-vs-code discrepancies:
   - Fix `NO {1,2,4}` at `verify.py` L19 to `NO {1,1,4}` (matching L480 and L534).
   - Either align `verify.py` L18–L19 & L482 accurately with what `check_borda_partition_embedding()` actually checks (removing the unimplemented `"inside supp(mu_n^{all}) via sigma = id"` and `"plus non-neutral protocol embedding"` claims), **or** actually assert `sigma = id` membership inside `mu_n^{all}` and add a non-neutral protocol embedding check in `verify.py`.
   - Re-run `.venv/bin/python -B -W error -u targets/procaccia-jair2148-junta-conjecture1/verify.py` and refresh `TARGET.md` L53 (`AST_SELF_AUDIT` node count / verbatim stdout) and `updated:` if stdout changes.
2. **Optional non-blocking polish (may include in the same patch):**
   - `N1`: Tighten `verify.py` `ast_self_audit()` (L112–L148) to an explicit import whitelist (`{"ast", "itertools", "pathlib"}`) + `ast.Attribute` call check.
   - `N2`: Optionally add a Lemma A(2) test case in `verify.py` with $0 < r^*(e^-) < 1$ (no single universally losing profile, so $0 < \text{mw\_neg} \le 2^s - 1$).
   - `N3`: At `PROOF.md` L122, change *"Let $n$ be the smallest integer"* to *"Let $n$ be an integer"* for seamless agreement with L124.

---

## Pass-2 Re-Audit Sign-Off

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind — `notes/` still unread)
- **Target revision:** `TARGET.md` `updated: 2026-12-26T20:13:57Z`
- **Verdict:** **`PASS`**

### Verification of Pass-1 Fixes

1. **`F1` resolved (`verify.py` L18–L19, L480–L483):** Module docstring L18–L19 now states `YES {1,2,3} and NO {1,1,4}, K=3` with exact Lemma C dyadic threshold rounding (removing the invalid `NO {1,2,4}` and unimplemented `mu_n^{all}` / non-neutral embedding claims), and `check_borda_partition_embedding()` docstring L480–L483 strictly matches code (`L533–L534`).
2. **`N3` resolved (`PROOF.md` L122):** Updated to *"Let $n$ be an integer such that..."*; remainder of `PROOF.md` (`187` lines, `dd=46`, `sd=1090`, `odd=[]`, `0` body leaks) intact.
3. **Re-execution, AST purity & hygiene:**
   - Command: `.venv/bin/python -B -W error -u targets/procaccia-jair2148-junta-conjecture1/verify.py` $\to$ exit `0`.
   - Verbatim stdout (matches `TARGET.md` L53 verbatim):
     ```text
     AST_SELF_AUDIT=PASS nodes=4443 | M2_BORDA_OK atoms=90 sym_checks=6 yes=80/162 no=82/162 mw_neg=0/8 readB_base_fails=True | M2_NONNEUTRAL_OK atoms=90 sym_checks=6 yes=76/162 no=86/162 mw_neg=0/8 | M3_BORDA_OK atoms=792 sym_checks=8 yes=576/1188 no=612/1188 mw_neg=0/32 | DYADIC_ROUND_OK pairs=1496 | BORDA_PART_OK yes=1/4 no=0/4 | LEMMA9_GRID_OK checks=177 | UNBOUNDED_M_OBS_OK=True | ALL_CHECKS_PASSED
     ```
   - Independent AST check: `lines=670`, `nodes=4443`, `imports=['ast', 'itertools', 'pathlib']`, `froms=[]`, `ops=['Add', 'Mult', 'Sub']`, `uops=['Not', 'USub']`, `flts=[]`.
   - `parse_target_md` clean; `TARGET.md` (`64` lines, `dd=2`, `sd=160`, `odd=[]`, `0` body leaks); `0` `__pycache__` / `.pyc`.
