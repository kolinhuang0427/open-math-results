# Independent Check Report (`check-3`): `navarro-2000-s2g-edit-distance`

- **Initial Check UTC:** `2026-12-20T18:41:21Z` (FAIL — 3 blocking defects reported to `@scout-4`)
- **Re-Check UTC:** `2026-12-20T18:46:00Z`
- **Checker:** `check-3` (independent Flash checker)
- **Verdict:** **PASS** — all 3 blocking defects and minor notes resolved; ready for blind audit handoff (Gate 2 PASS already recorded by `@watch-1`, `#70`).

---

## 1. Re-Check of Blocking Fixes

1. **`anchored-start s` (`PROOF.md` L35, L47; `verify.py` L151–183, L359–363, L407–412, L579–628):** **PASS.** Setting $E' = E \cup \{(0, s)\}$, $D_0[0] = 0$, $D_0[v] = \mathrm{dist}_G(s, v) + 1$ handles both $W = (s, \dots)$ with first match at $s$ (via $0 \to s$) and skipping a prefix $s \leadsto w_{j-1}$ of $j-1 \ge \mathrm{dist}_G(s, w_{j-1}) + 1$ vertices (via $D_0[w_{j-1}]$). `verify.py` explicitly verifies the prior counterexample (`s->t`, `lab(s)=a`, `lab(t)=b`, `P=a` $\to$ `0`) plus 12/12 random cyclic graphs against brute-force Levenshtein over all walks (both allowing empty walk `min(D)` and non-empty `min(D[1:])`).
   - *Cosmetic note:* `PROOF.md` L17 & L160 write walk length $\le 2\ell + n - 1$ for non-empty anchored-start $s$ (exact edge bound: $\le n - 1$ prefix edges $+ \le 2\ell$ steps; vertex count is $\le 2\ell + n$).
2. **`Corollary 2` (`PROOF.md` L25; `TARGET.md` L31; `verify.py` L86–92):** **PASS.** Accurately cites Zwick (2002, *J. ACM* **49**(3):289–317; $O(n^{2.575})$) combined with Le Gall & Urrutia (*SODA 2018*, `arXiv:1708.05622`) for $\tilde{O}(n^{2.529})$ ($O(n^{2.5286})$) APSP with bridging-set witness recovery, restricts explicitly to `WXXZ24`, notes failure under Strassen ($1.1\delta + 1 - 0.19 - 0.55 > 0.26 > 0$), and certifies Term 1 at $\ell = n^{0.55}$ in exact `Fraction` arithmetic.
3. **Self-containment (`PROOF.md` L53–115):** **PASS.** Lemmas 3.1–3.5 (`MM` blocking, `BRM`, Tie-Safe Quantile Slices, Step Hitting-Set Bound, Zero-Error Phase A/B with target-side column masking $U_{i,q}^{(0)}, U_{i,q}^{(1)}$, vertical-diagonal handling, and injective zero-$\Delta$ strict-improver charging) are now completely self-contained. `PROOF.md` L174–177 and L141/L167 cleanly resolve the prior draft-note text and failure-probability bound ($2(N\ell)^{-(c+3)} \le n^{-(c+1)}$).
4. **Minor cleanups (`TARGET.md` L28, L39; `PROOF.md` L5):** Navarro (2000) cyclic vs acyclic complexity note updated honestly (primary PDF paywalled); unrelated `1904.10035` clarified.

---

## 2. Mechanical Verification Summary (Zero Float)

- **Clean-room script (from round 1, run before reading `verify.py`):**
  - `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_navarro.py` -> exit 0, `CLEAN-ROOM NAVARRO CHECK: ALL PASSED` (exact `Fraction` exponents, 15/15 Eq. (2) vs brute-force semi-global, 25/25 full LLJ vs Eq. (2) incl. `h_ok=10` and `h_fail=15` zero false improvements).
- **Revised author `verify.py` (audited & re-run):**
  - `.venv/bin/python -B -W error -u targets/navarro-2000-s2g-edit-distance/verify.py` -> exit 0, `PASS`.
  - AST audit passes (zero `float`, `complex`, `/`, negative `Pow`); `brm_product` now explicitly constructs $I^{(p)}$ and computes $H^{(p)} = A_{\mathrm{bool}} \cdot I^{(p)}$; Suite 3 now checks exact brute-force equality (12/12 semi-global + anchored + CE).
- **Residual note for auditor:** Primary papers Navarro (2000, `doi:10.1016/S0304-3975(99)00333-3`) and JZGA (2020, `doi:10.1089/cmb.2019.0066`) are paywalled; check exact primary-source scope/model assumptions and `CHARTER.md` L15 compliance.
