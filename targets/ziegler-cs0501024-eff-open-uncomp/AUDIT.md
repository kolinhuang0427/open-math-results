# Independent Pro Audit — `ziegler-cs0501024-eff-open-uncomp` (R2)

**Target:** `targets/ziegler-cs0501024-eff-open-uncomp/`
**Audited files:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md` (blind audit; `notes/` was not read)
**Primary source verified:** Martin Ziegler, *"Effectively Open Real Functions"*, `arXiv:cs/0501024v2` (independently downloaded `cs_0501024.src`, SHA-256 `c641aa19a283df9b75be95ef0f2de64a53d56cebdf4338fc53b1c5f2f6d6adf3`, exact match to cached file): verified verbatim `Definition \ref{defOpen}` (L182–204), `Theorem \ref{thOpen}` (L837–865), `Example \ref{exConverse}` (L1747–1799), `Question \ref{quConjecture}` (L1801–1810), and `Theorem \ref{thConverse}` (L1819–1896). *(VoR caveat: published journal version *J. Complexity* 22(6):827–849, Dec 2006, `DOI:10.1016/j.jco.2006.05.002`, is paywalled and was not inspected; result is accurately scoped to `arXiv:cs/0501024v2`.)*

**Verdict:** **PASS**
**Label:** `written proof, internally audited`
**Exact verification command:** `.venv/bin/python -B -W error -u targets/ziegler-cs0501024-eff-open-uncomp/verify.py`

---

## R2 Verification of R1 Fix

- **R1 Gap 1 (`PROOF.md` L156–157 & `TARGET.md` L52):** Removed the false `m > n` invariance-of-domain claim in `PROOF.md` L156; both `PROOF.md` L156–157 and `TARGET.md` L52 now accurately state that the higher-dimensional extension covers $n \ge 2, 1 \le m < n$ and cleanly disclaim $m \ge n \ge 2$. Verified.

---

## Summary of Audited Mathematics & Independent Verification

- **Core proof (Sections 1–5):** Completely airtight and verified against `arXiv:cs/0501024v2` (`Question \ref{quConjecture}`(b), `Definition \ref{defOpen}`, `Theorem \ref{thConverse}`):
  - $f(x, y) := x + \phi(y)$ on $\mathbb{R}^2 \to \mathbb{R}$ with disjoint tent spikes $T_{n, s_n}$ on $I_n = (2^{-n-1}, 2^{-n})$ of height $2^{-n}$ and half-width $2^{-(n+2+s_n)}$ for $n \in K$ (undecidable c.e. set).
  - Continuity verified across all 5 exhaustive cases covering $\mathbb{R}$, openness verified via $x$-translation, uncomputability verified via $f(0, p_n) = 2^{-n} \cdot \mathbf{1}[n \in K]$, and effective openness ($\theta^2_< \to \theta^1_<$ Type-2 computability) verified via exact rational containment + bounded simulation $K_{s^*}$ ($s^* = \min\{s \ge 1 : 2^s \delta \ge 1\}$) with Soundness (Subcase 2b witness $y' = y \pm \delta/2$ where any late spike has half-width $\le \delta/16 < \delta/2 \le |y' - p_n|$) and Completeness (Subcases C1–C4).
- **Target `verify.py` (R2 run, zero-float stdlib `Fraction`):**
  - Command: `.venv/bin/python -B -W error -u targets/ziegler-cs0501024-eff-open-uncomp/verify.py`
  - Exit code: `0`, raw stdout: `PASS`
- **Independent adversarial checks (R1):** Verified $0 \le \phi(y) \le 2\max(0, y)$, vanishing neighborhoods around $2^{-n}$, and worst-case Subcase 2b $\to$ 2a peak transition (`INDEP_ZIEGLER05_CHECKS=PASS late_peak_2b_to_2a=OK nbhds_vanish=OK`).

---

## Scope & Caveats Confirmed Accurate

- Answers `Question \ref{quConjecture}`(b) of `arXiv:cs/0501024v2` affirmatively (and extends to $\mathbb{R}^n \to \mathbb{R}^m$ for all $n \ge 2, 1 \le m < n$).
- Explicitly disclaims `Question \ref{quConjecture}`(a), $f : \mathbb{R}^n \to \mathbb{R}^m$ for $m \ge n \ge 2$, and the paywalled *J. Complexity* 2006 VoR PDF; not externally peer-reviewed or Lean-formalized.
