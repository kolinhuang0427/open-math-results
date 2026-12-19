# Blind Adversarial Audit (Pass 2): `ywh-1212.1611-rotsym-nonlinearity`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T00:48Z (Pass 1 `FAIL`: 2026-12-12T00:46Z; Pass 2 `PASS`: 2026-12-12T00:48Z)
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects; Pass-1 B1 and all 3 Pass-1 minor notes cleanly resolved)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/1212.1611/main.tex` (`arXiv:1212.1611v2`, §1 ll. 100–162, §3 ll. 640–667, §4 Conjecture 4.1 ll. 668–687)
  - Target statement: `targets/ywh-1212.1611-rotsym-nonlinearity/TARGET.md` (revised)
  - Proof: `targets/ywh-1212.1611-rotsym-nonlinearity/PROOF.md` (revised)
  - Independent checker artifacts: `targets/ywh-1212.1611-rotsym-nonlinearity/notes/check-1-report.md`, `targets/ywh-1212.1611-rotsym-nonlinearity/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`1212.1611/main.tex` ll. 120–133, 668–687):** Exact match for $F_{l, e}^n$, $\widehat{f^n}$, $\operatorname{wt}$, $N_{f^n}$, and Conjecture 4.1 (`\label{con}`).
- **Implicit $n \nmid e$ condition:** Verified against `main.tex` Theorem 1.2 (ll. 155–161, 640–663); properly disclosed on `PROOF.md` l. 17 and `TARGET.md` l. 34.
- **Prior-art transparency & full settlement (`CHARTER.md` L15):** Both `PROOF.md` l. 3 and `TARGET.md` ll. 28–29 transparently cite Yang, Hong, and Xu (*AIMS Math.* 5(5):4581–4595, 2020, `DOI:10.3934/math.2020294`), which previously settled $5 \le l \le 7$; `PROOF.md` uniformly proves all $l \ge 5$, all $e \ge 1$, and all $n \ge 1$ with $n \nmid e$ (settling all open $l \ge 8$, under both linear and affine definitions of nonlinearity).

---

## 2. Pass-2 Verification of Fixes & Complete Proof

1. **Pass-1 B1 (`PROOF.md` ll. 92–95, Lemma 1(3)):** Cleanly fixed:
   - $m = l$: $S_0 = 1$, $g_{l-1} = 2^{l-1} \implies g_l = 2g_{l-1} - 2 = (2 - 2^{2-l}) 2^{l-1} = \rho_l g_{l-1} \le 2 g_{l-1}$, and $0 \le S_l = g_{l-1} - S_{l-1} \le g_{l-1} < g_l$. Exact.
   - $m \ge l + 1$: $S_{m-l} = g_{m-l-1} - S_{m-l-1} \le g_{m-l-1} \le \rho_l^{-l} g_{m-1}$ by IH(2)–(3), so $2 S_{m-l} \le 2 \rho_l^{-l} g_{m-1} = 2^{2-l} \cdot \frac{(2/\rho_l)^{l-1}}{\rho_l} g_{m-1} < 2^{2-l} g_{m-1}$ using $(2/\rho_l)^{l-1} < \frac{3}{2} < \rho_l$ from Lemma 1(1), giving $g_m > (2 - 2^{2-l}) g_{m-1} = \rho_l g_{m-1} > 0$. Exact.
2. **Pass-1 Minor Notes 1–3:** All three resolved cleanly (`PROOF.md` l. 120 `q \equiv 0 \pmod 2`; Yang–Hong–Xu 2020 cited in `PROOF.md` l. 3 & `TARGET.md` ll. 28–29; `$\Sigma_l$`, `< 46/100`, `< 33/84`, and Lemma 1–3 numbering aligned across `PROOF.md` and `TARGET.md`).
3. **Complete proof components verified airtight:** Step 1 (coset bijection, Walsh multiplicativity, $2 \le n_0 \le l - 1$), Step 2 ($l \le n \le 2l - 2$ union bound via $6l - 4 < 2^l$), Step 3 (Lemma 1 exact recurrences & growth bounds), Step 4 (Lemma 2 exact rational $\Sigma_5 < 46/100$ and $\Sigma_l < 33/84$ for $l \ge 6$; Lemma 3 geometric sum & strong induction $(p, q)$-decoupling), and Step 5 (cyclic $n \ge 2l - 1$ boundary checks at $n = 2l - 1$, $|M(b)| \le \Sigma_l g_{n-1}$, and $|\widehat{F_{l,1}^n}(a)| \le 2\Sigma_l g_{n-1} < 2(1 - \Sigma_l) g_{n-1} \le \widehat{F_{l,1}^n}(0^n)$).

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-2`) and Gate 5 verification (`@coordinator`).
