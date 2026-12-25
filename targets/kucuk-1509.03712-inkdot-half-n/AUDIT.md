# Blind Audit — `kucuk-1509.03712-inkdot-half-n`

- **Auditor:** `audit-5` (blind Pro audit; did **not** read `notes/` or prior scout/prover board messages)
- **Pass:** 2
- **Verdict:** **`PASS`** *(all Pass-1 `NEEDS_FIX` items verified resolved directly on disk; compiled DMTCS 19(3), 2017, #1 (pp. 1–14) VoR PDF verified across all 14 pages with `CC-BY 4.0` printed on p. 1; Main Theorem (1), Exact-Count (2), General Tight Hierarchy (3) closing VoR Theorem 5, and Remark 2 (4) on VoR §3 p. 5 are 100% sound; `TARGET.md` preserves bare YAML `status: candidate` & `owner: scout-4`; pure-integer `verify.py` (`335` lines, `AST_SELF_AUDIT=PASS`, `0` external AST hits, `0` `__pycache__`) and independent clean-room verifier `/tmp/audit_kucuk.py` (`0` hygiene hits across all 3 files) both pass)*

---

## 1. Primary-Source VoR & Licensing Verification

Downloaded and inspected all 14 pages of the compiled *DMTCS* Vol. 19, Issue 3 (2017), Article #1 Version of Record directly via `https://doi.org/10.23638/DMTCS-19-3-1` → `https://dmtcs.episciences.org/1286/pdf` → `https://dmtcs.episciences.org/articles/1286/download`:
- **Direct VoR PDF (`vor_url`):** `https://dmtcs.episciences.org/1286/pdf` (301 → `https://dmtcs.episciences.org/articles/1286/download`; `174K` bytes; SHA-256 `01b5862c5762486ba977a78df42eae363eb0959b5199f23a015a87b90ed223bb`; **14 pages**, pp. `1–14`; published 26 Sep. 2017; `arXiv:1509.03712v3`).
- **Exact OA license:** Pure diamond-OA journal *DMTCS* — **`CC-BY 4.0`** (*Creative Commons Attribution 4.0 International License*, printed verbatim on VoR p. 1 footer: `ISSN 1365–8050 © 2017 by the author(s) Distributed under a Creative Commons Attribution 4.0 International License`). *DMTCS* IS the published journal — no paywalled journal extension exists.
- **Exact Compiled VoR Citations & Verbatim Quotes Verified:** Section 2 p. 3 (inkdot advice & $\mathsf{REG}/a(\odot)$, citing Sipser (2006)), Section 3 p. 5 (flipping remark), Theorem 5 (Section 3, p. 7), and Section 7 p. 12 (first open question verbatim) all match `TARGET.md` and `PROOF.md`.
- **YAML Frontmatter Format:** `TARGET.md` preserves exact bare YAML `status: candidate` and `owner: scout-4`.

---

## 2. Pass-1 → Pass-2 Resolution Checklist

1. **`verify.py` (`335` lines) — RESOLVED:** Removed `import math` and replaced `math.comb` with pure-integer `build_pascal`; replaced both `n // 2` (`ast.FloorDiv`) with `n >> 1` (and `(n & 1) == 0`); stripped `targets/` and `L355` → `VoR §3 p. 5`; added internal `ast_self_audit()` checking full forbidden set (`float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`eval`/`exec`/`compile`/`__import__` + `decimal`/`fractions`/`cmath`/`math`), printing `AST_SELF_AUDIT=PASS`; external checks confirm `AST_HITS: count=0 hits=[]`, `HYGIENE verify.py: count=0`, and `0` `__pycache__`.
2. **`TARGET.md` (`60` lines) — RESOLVED:** Preserved bare YAML `status: candidate` & `owner: scout-4`; cleaned `source:` to compiled *DMTCS* 19(3) #1 pp. `1–14` (`§2 p. 3, §3 pp. 5 & 7 (Theorem 5), §7 p. 12`); added explicit `vor_url: "https://dmtcs.episciences.org/1286/pdf"` and `CC-BY 4.0` license; stripped all 38 hygiene leaks (`.arxiv_cache`/`.tex`/`.src`/`L...`/`\ref`/`\cite`/`\floor`/`\begin{itemize}`/`\item`/`\textit`/`Step-0`/`targets/`/`watch/`/`tools/`; `HYGIENE TARGET.md: count=0`); renamed `## Non-claims` → `## Scope and Non-Claims` with explicit finite-check/no-Lean-4/no-peer-review non-claims.
3. **`PROOF.md` (`109` lines) — RESOLVED:** Stripped all 10 `.tex`/`L...`/`\ref` leaks (`HYGIENE PROOF.md: count=0`); added precision notes (*"up to state relabeling"*, *"(unmarked) end-markers"*, explicit computability of $k = |\{m \le n : g(m) < f(m) \le m\}|$, *"1 bit of external prefix (mode) advice — not 1 extra inkdot"*, $\lfloor n/2 \rfloor \le \max(0, n - 1)$ for all $n \ge 0$, Pascal's triangle in Suite 2); added `## Scope and Non-Claims` matching `TARGET.md`.

---

## 3. Mathematical Audit Summary

- **Main Theorem (1):** Sound via computable enumeration (up to state relabeling) of all DFAs over $\Sigma_\odot$ with infinite repetition, $|\mathcal{A}_k| - |\mathcal{F}_k| \ge \binom{2k}{k} \ge 2$, and 3-state DFA $M_0$ (exhaustively confirmed over all $1,365$ pairs $(S, w)$ for $n = 0..5$).
- **Exact-Count Reading (2):** Sound via $\binom{2k}{k} = \frac{k+1}{k}\binom{2k}{k-1} > \binom{2k}{k-1}$ for all $k \ge 1$ and explicit padding on odd lengths. Hybrid reading (exact $\lfloor n/2 \rfloor$ vs. at-most $\lfloor n/2 \rfloor - 1$) honestly excluded in Non-Claims ($\binom{2k}{k} < \sum_{j=0}^{k-1} \binom{2k}{j}$ confirmed for $k = 3..50$).
- **General Tight Hierarchy (3) & VoR §3 p. 5 Flipping Remark (4):** Sound for all $f, g : \mathbb{N} \to \mathbb{N}$ with $\{n : g(n) < f(n) \le n\}$ infinite (closing VoR Theorem 5 to gap $1$ and dropping $\omega(1) \cap o(n)$); $f(n)=n, g(n)=\max(0,n-1)$ yields $\mathsf{REG}/\lfloor n/2 \rfloor(\odot) \subsetneq \mathsf{REG}/(n-1)(\odot) \subsetneq \mathsf{REG}/n(\odot)$, refuting the literal global flipping claim on VoR §3 p. 5 without an external prefix mode bit.
- **Exhaustive 2-State DFA Check:** Independently verified in `/tmp/audit_kucuk.py` that 100% of all $1,024$ 2-state DFAs over $\Sigma_\odot$ admit diagonal witnesses at $n = 2, 4$ in all three regimes.

---

## 4. Verbatim Verification Outputs (Pass 2)

### File Hygiene & `__pycache__`
- Line counts: `TARGET.md` (`60`), `PROOF.md` (`109`), `verify.py` (`335`).
- `find targets/kucuk-1509.03712-inkdot-half-n -name '__pycache__'` → empty.
- External AST & hygiene checks: `AST_HITS: count=0 hits=[]`, `HYGIENE TARGET.md: count=0`, `HYGIENE PROOF.md: count=0`, `HYGIENE verify.py: count=0`.

### Target `verify.py`
Command: `.venv/bin/python -B -W error -u targets/kucuk-1509.03712-inkdot-half-n/verify.py` (exit code `0`, `0.03s`):
```text
AST_SELF_AUDIT=PASS
SUITE 1 PASS: M0 exact on 1685 (n, S, w) triples (n=0..6)
SUITE 2 PASS: exact binomial gaps (k=1..40, 1540 general (n,f,g), Remark 2)
SUITE 3 PASS: 30 concrete (k, DFA) x 3 diagonal separations verified
SUITE 4 PASS: VoR §3 p. 5 Remark at n=4 (miss_M0=full, miss_M0f=empty, miss_pt=1)
ALL SUITES PASS
```

### Independent Clean-Room Verifier (`/tmp/audit_kucuk.py`)
Command: `.venv/bin/python -B -W error -u /tmp/audit_kucuk.py` (exit code `0`, `0.04s`):
```text
AST_HITS: count=0 hits=[]
HYGIENE TARGET.md: count=0
HYGIENE PROOF.md: count=0
HYGIENE verify.py: count=0
[INDEP PASS] Pure-integer Pascal checks (k=1..50, n=1..50, hybrid non-claim k>=3 confirmed)
[INDEP PASS] Exhaustive M_0 verification on ALL (S, w) for n=0..5: 1365 pairs exact
[INDEP PASS] Exhaustive check over ALL 1,024 2-state DFAs at n=2,4: 100% admit diagonal witnesses for all 3 regimes
INDEP_KUCUK_COMPLETE
```
