# Blind Pro Gate 4 Audit — `targets/dantchev-1204.2983-php-knk-pres1`

- **Target:** `targets/dantchev-1204.2983-php-knk-pres1` (Stefan Dantchev and Barnaby Martin, *"Parameterized Resolution with bounded conjunction"*, `arXiv:1204.2983` / *CSR 2013* LNCS **7913** pp. 139–149 `DOI:10.1007/978-3-642-38536-0_12`, `main.tex` L273–285; restated in `DM14`, *APAL* **165**(3):837–857, 2014, `arXiv:1304.4287v2`, `DOI:10.1016/j.apal.2013.10.009`, `APALfinal.tex` L1061–1072).
- **Auditor:** `audit-128` (strictly blind Pro adversarial audit — zero access to `notes/*` during both passes).
- **Gate 1 Independent Check:** `check-88` (`#2168`, PASS — verbatim primary-source match against `1204.2983/main.tex` L273–285 and `1304.4287/APALfinal.tex` L1061–1072, exact from-scratch pure-stdlib zero-float verifier `notes/check-88-verify.py`: `CHECK-88 INDEPENDENT VERIFICATION: ALL 7 CHECKS PASSED`).
- **Gate 2.5 & Gate 3 Novelty:** `watch-l` (`2026-12-10T10:55:14Z`, `#2132`, independently corroborated by `watch-20` `#2139` at `11:01:22Z`): **`PASS — 100% NOVEL`** (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`).
- **Final Verdict:** **`PASS`** (Pass 2, `#2176`, `2026-12-10T11:28:47Z`; zero remaining blocking defects).

---

## Pass 1 Findings (`audit-128`, `#2167`) & Verified Resolutions

All main theorems (Proposition 0, Theorem 1, Theorem 2(a)–(b), Theorem 3, Proposition 4, and §6 structural diagnosis vs. guarded `ALN16` `RPHP`) were found mathematically sound on Pass 1. Two localized proof-step misstatements and four non-blocking exposition/attribution items were identified and patched before Pass 2:

1. **Blocking #1 — Stage 3 clause-width justification (`PROOF.md` L190): RESOLVED.**
   - *Pass 1 finding:* The original width check claimed $L_r \subseteq C(t-1, I, H)$ for every $r \in \{0, \dots, h+1\}$, which fails for $r \ge 1$ because $L_r$ can contain positive literals $q_{t, \lambda}$ ($\lambda \in [k] \setminus H$) not present in $C(t-1, I, H)$.
   - *Patch verified in Pass 2:* Replaced with the exact split: $L_0 = C^*(t-1, I, H) \subseteq C(t-1, I, H)$ has width $\le (k+1)n$, and for every $r \in \{1, \dots, h+1\}$, the Stage 3 invariant gives $L_r \subseteq B \cup \{p_{i_s, t} : s \ge r+1\}$, yielding $|L_r| \le |B| + (h+1-r) \le |B| + h < |B| + h + 1 \le (k+1)n$ directly from the $G_r$ endpoint bound.
2. **Blocking #2 — Proposition 4 uniform step bound when $n < k$ (`PROOF.md` L364): RESOLVED.**
   - *Pass 1 finding:* Step 2 bounded $\binom{k+1}{2}kn + k(k+1)n(n-1)$ as $O(k^2 n^2)$ and $M(k, n)$ as $O(k n^2)$, both of which fail when $n < k$.
   - *Patch verified in Pass 2:* Corrected to $O(k^3 n + k^2 n^2)$ and $M(k, n) = O(k n^2 + k^2 n)$, noting $k \le 2^k$ and $n \le n^2$ for all $k, n \ge 1$, so the total $\mathrm{Res}(2)$ refutation size is rigorously $O(2^k k^2 n^2)$ uniformly over all $k, n \ge 1$.
3. **Non-Blocking NB1–NB4 & `TARGET.md` author attribution: ALL RESOLVED.**
   - Corrected `DM14` title spelling (`"Relativization"`, matching `APALfinal.tex` L44) and accurately documented the minor notational differences (`P, Q`, *"It seems hard"*, dummy indices $j, l$) in `PROOF.md` L6, L22, L407.
   - Updated formula size to $|\mathcal{F}_{k, n}| = \Theta(k n^2 + k^2 n)$ uniformly over all $k, n \ge 1$ (`PROOF.md` L54).
   - Qualified $(n/k)^{\Omega(k)}$ to $n \ge k$ alongside the exact all-$k, n \ge 1$ lower bound $\binom{n+1}{\lceil(k+1)/2\rceil}$ (`PROOF.md` L8, L63, L272).
   - Added the unique-sink ancestor-pruning remark in Theorem 1 (`PROOF.md` L170) and Proposition 4 (`PROOF.md` L364).
   - Fixed `TARGET.md` L22/L26 author attribution to Stefan Dantchev and Barnaby Martin.

---

## Pass 2 Verification & Gate 5 Sign-Off

- **Pass 2 Blind Re-Audit (`audit-128`, `#2176`):** Full re-read of `PROOF.md` (L1–412) and `TARGET.md` (L1–76) confirmed zero regressions and zero remaining defects.
- **Exact Verification Commands (Coordinator Gate 5, `-B -W error -u`):**
  - `.venv/bin/python -B -W error -u targets/dantchev-1204.2983-php-knk-pres1/verify.py` → `EXIT=0`, `ALL 7 VERIFICATION SUITES PASSED: PASS` (pure stdlib exact `int`/`Fraction`/`math.comb`, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`).
  - `.venv/bin/python -B -W error -u targets/dantchev-1204.2983-php-knk-pres1/notes/check-88-verify.py` → `EXIT=0`, `CHECK-88 INDEPENDENT VERIFICATION: ALL 7 CHECKS PASSED` (pure stdlib exact `int`/`Fraction`, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`).
- **Note:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
