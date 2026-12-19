# check-1 Report: `manthey-reischuk-tr05-063-sorted-worst-case`

**Verdict:** `PASS` (Gate 2 PASS #206; ready for blind Pro audit)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.eccc_cache/TR05-063.pdf` (ECCC TR05-063, 36 pp.; rendered pp. 6–10 and p. 30 via `pdftoppm` and inspected visually).
- **Verbatim match:**
  - Definitions of `height(sigma)` (number of nodes on longest root-to-leaf path, single node = 1), `perm_p`, and `alter_p` (`sigma_i in [n]` with fresh values `Uniform[1/2, n+1/2)`, equivalent to `[n - 1/2]` with `Uniform[0, n)`) match `TR05-063` §2.1, §2.3, §3.1, §3.2 (pp. 6–10) verbatim.
  - Conjecture 9.1 (p. 30): exact word-for-word match with `TARGET.md` lines 12–13.
- **Scope check (`CHARTER.md` L15):** Complete disproof of both inequalities of Conjecture 9.1 (Rev #2 Conjecture 30) — both at exact minimum length $n = 4$ for every $p \in (0, 1)$ (in `perm_p`, `alter_p`, and the `[0, n+1)` variant), and for every $n \ge 4$ via the zigzag family $zz_n$ (even if weakened to "for all sufficiently large $n$").

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from TR05-063 §3, §9 and `PROOF.md` without reading `verify.py`; strictly zero float / pure `int` and `fractions.Fraction`).
- Command: `.venv/bin/python -B -W error -u targets/manthey-reischuk-tr05-063-sorted-worst-case/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Exact minimality for $n = 1, 2, 3$ (all 9 permutations, both `perm_p` and `alter_p`).
  - Exact $n = 4$ coefficients $C_0 \dots C_4$ and factored difference polynomials for $\sigma^* = (1, 4, 2, 3)$ vs $(1, 2, 3, 4)$ in `perm_p` ($\frac{p^2(1-p)(3-p)}{6}$), `alter_p` on $[\frac{1}{2}, \frac{9}{2})$ ($\frac{p(1-p)(2-p)}{8}$), and `[0, 5)` ($\frac{2p^2(1-p)(2-p)}{25}$), checked at $p \in \{\frac{1}{100}, \frac{1}{10}, \frac{1}{2}, \frac{9}{10}, \frac{99}{100}\}$.
  - Lemma 1: zigzag recursion, explicit entry formulas, $\operatorname{height}(zz_n) = n$, exact $g_{\mathrm{id}}(m, d)$ and $g_{zz}(m, d)$ vs BST insertion heights ($n = 3 \dots 20$), and exact $k=2$ swap sum difference $= n - 3$ ($n = 4 \dots 16$).
  - Lemma 2: exact $\Delta_n(1) = \Delta_n(2) = 0$, $\Delta_n(i) = \frac{1}{2n}$ ($3 \le i \le n$), and sum $\frac{n-2}{2n}$ ($n = 4 \dots 14$).

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/manthey-reischuk-tr05-063-sorted-worst-case/verify.py` → exit `0`, `PASS` (zero float keywords; all 4 `/` ops are exact `Fraction` divisions).
