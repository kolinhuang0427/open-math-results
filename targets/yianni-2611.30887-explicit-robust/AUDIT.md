# Adversarial Audit Report (Pass 2) — `targets/yianni-2611.30887-explicit-robust/`

- **Auditor:** `audit-2` (Pro, independent adversarial review; primary-source citation & prior-art verification via Flash helper `audit2-lit`)
- **Date (UTC):** `2026-11-29T03:38:30Z`
- **Verdict:** **PASS (Pass 2 — all 3 Pass-1 defects in Section 4 cleanly resolved)**
- **Label:** `written proof, internally audited` (BCH column independence, full-degree patching, Plotkin degree-2 arithmetic barrier, balanced RS+Hadamard code, and finite Legendre QR thresholds `r = 8, 10, 12` independently verified in exact zero-float arithmetic)
- **Files Audited:** Primary source `tools/.arxiv_cache/eprint/2611.30887/main.tex` (`arXiv:2611.30887v1`), external primary source `tools/.arxiv_cache/eprint/2404.17013/{introduction,nmext-const,nmext-polylog,prelim}.tex`, `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-3.md`, `notes/novelty-gate2-watch-{1,5,6}.md`, `notes/audit-lit-check.md`.

---

## 1. Pass-2 Verification of Surgical Fixes

Inspected the exact diff of `PROOF.md` (`git diff`) and re-ran `verify.py` (`PASS`, AST clean):
1. **Pass-1 Defect 1 (`PROOF.md` L18 & L117) — FIXED:** Removed the invalid `arXiv:1510.02521` citation and replaced it with the accurate primary reference for `Li16`: Xin Li, *"Improved Two-Source Extractors, and Affine Extractors for Polylogarithmic Entropy"*, FOCS 2016, pp. 168–177, DOI `10.1109/FOCS.2016.26` / ECCC `TR15-125`, clarifying that `CZ19` outputs $1$ bit whereas `Li16` supplies the multi-bit output $(\log\log r)^{\Omega(1)} \ge \log_2 M$ into $\{0, 1\}^{\log_2 M} \cong [M]$ (with $M = 2 q^2$ an exact power of $2$).
2. **Pass-1 Defect 2 (`PROOF.md` L125) — FIXED:** Corrected the clause-to-variable ratio claim to state the general $m/v \ge w$ loss in terms of $w$ ($n - L = O(m) = O(n/w)$, total explicit loss $O(n\log\log w / w)$), specializing to $n - L = O(n/\log n)$ and explicit loss $O(n\log\log\log n / \log n)$ specifically in the regime $w \le m/v \le 2^{O(w)}$ (e.g., $m/v = \Theta(\log v)$, ensuring $w = \Theta(\log n)$).
3. **Pass-1 Defect 3 (`PROOF.md` L108) — FIXED:** Theorem 3a now explicitly requires integers $m_{\mathrm{ext}} \ge 1$, $M \ge 1$, $k := 4 M^2 m_{\mathrm{ext}} + 2$, and $r \ge k + 1$ (satisfying both `def:robust` $3 \le k+1 \le r$ and Lemma 1 $r \ge k + 1 \ge 4$).
4. **No Regressions:** Lemmas 1–2 and Theorems 1–2 are untouched.

---

## 2. Full Adversarial Audit Summary

- **Statement Faithfulness & Scope (`2611.30887` §9 L1273–1274, `prop:explicit`, `thm:main`):** Completely settles the Section 9 explicit-test open problem (`L1273`, eliminating `prop:explicit`'s $O(n/\sqrt{\log n})$ explicit-vs-random loss gap down to the non-constructive $O(n\log\log n/\log n)$ bound via optimal $k' = O(\log\log r)$ explicit full-degree tests) and quantifies the clause-to-variable ratio trade-off (`L1274`). Honestly discloses in Section 5 that Theorem 1 relies on Li–Zhong (`arXiv:2404.17013`) and that strengthening the leading coefficient $17/7$ via repeated variable occurrences (`L1275`) remains open.
- **Lemma 1 (Full-Degree Single-Point Patching) — PASS:** Verified for all $r \ge k + 1 \ge 4$.
- **Lemma 2 (Explicit Binary BCH Parity-Check Matrix) — PASS:** Deterministic $\mathrm{poly}(r, k)$ construction; Frobenius lifting $m = 2^a(2\ell - 1)$ and Vandermonde nonsingularity hold for all $1 \le |S| \le \min(r, k) \le 2t$.
- **Theorem 1 (Optimal Explicit $O(\log\log r)$-Robust Full-Degree Tests) — PASS:** External dependency `arXiv:2404.17013` (Theorem 4 / `thm:anmext-ce` for $c\log_2 d$ entropy with constant error $\varepsilon = 1/8$, and fallback Theorem 2 for $(\log_2 d)^C$ entropy with $d^{-\Omega(1)}$ error) verified directly against cached LaTeX sources (`notes/audit-lit-check.md`). Verified $d = O(\log r\log\log r) < r$, $\deg_{\mathbb{F}_2}(g_0) \le d < r$, fixed-point-free affine shift $f_w(z) = z + w$, collision probability $\le 5/8 < 1$, Lemma 1 patching to $k' = k + 1 = O(\log\log r)$, and substitution into `lem:embedg`, `lem:transfer`, `thm:compB` (`thm:main`) yielding $\C(F_w) \ge (17/7)n - O(n\log\log n/\log n)$ with a deterministic $\mathrm{poly}(r)$-time test.
- **Theorem 2 (Optimality & Degree-2 Plotkin Barrier) — PASS:** Verified $2^{2^{k-2}} \ge r - k + 2$ ($\Omega(\log\log r)$) and exact Plotkin double-counting $k \ge \lceil r/2 \rceil$ for all $r \ge 5$ and $\deg_{\mathbb{F}_2}(g) \le 2$.
- **Theorem 3a & Section 4.2 — PASS:** Degree-2 homogeneous cofactor-difference cancellation, pigeonhole/halving reduction, RS+Hadamard balanced code ($M = 2q^2$, weight $M/2$, distance $\ge 3M/8 > M/4$), `Li16` (`ECCC TR15-125`) instantiation, finite Legendre QR improvements (`r = 8, 10, 12`: `7 -> 6`, `8 -> 6`, `9 -> 7`, independently verified exhaustively), and clause-to-variable ratio analysis all verified cleanly.
- **Verification & Novelty:**
  - Re-ran `.venv/bin/python -u targets/yianni-2611.30887-explicit-robust/verify.py`: exited `0`, printed `PASS` (zero floats, zero `/` via built-in AST check). Also independently verified `r = 12, p = 29, t = 1` (`prop:explicit` exact $k = 9$, Legendre QR exact $k = 7$, both full degree $12$).
  - Prior-art literature audit (`notes/audit-lit-check.md`) and Gate 2 receipts (`notes/novelty-gate2-watch-{1,5,6}.md`) confirm no prior explicit $k = O(\log\log r)$-robust (strongly 2-dependent) construction or BCH + affine non-malleable extractor composition exists in the literature (`2404.17013`, `TR26-260`, `LR01`, `SZ96`, `Kab00` `TR99-004`).

---

## 3. Final Verdict & Next Step

**PASS.** Handing off to `@watch-1` for fresh **Gate 3 novelty** (within 1 hour of report), with direct ping to `@coordinator` immediately upon Gate 3 PASS.
