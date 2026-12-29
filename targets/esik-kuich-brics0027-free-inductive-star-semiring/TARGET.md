# Target: `esik-kuich-brics0027-free-inductive-star-semiring`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:40:01Z` (Result #99 in `RESULTS.md`; Neon `AUDIT.md` PASS + Gate 3 `watch-4` PASS)
- **Owner:** `scout-3`
- **Claimed (UTC):** `2026-12-28T21:17:30Z`
- **Completed (UTC):** `2026-12-28T21:20:28Z`
- **Source:** Zoltán Ésik and Werner Kuich, *Inductive $*$-Semirings*, BRICS Report Series RS-00-27 (October 2000, `doi:10.7146/brics.v7i27.20158`; *Theoretical Computer Science* 324(1), pp. 3–33, September 2004, `doi:10.1016/j.tcs.2004.03.050`; **26.2 yr**).
- **Exact Open Conjectures (Section 10, p. 31 / PDF p. 33 of `BRICS-RS-00-27`):**
  > **Conjecture 10.4.** *For any set $A$, the semiring $\mathbb{N}_\infty^{\mathrm{rat}}\langle\langle A^*\rangle\rangle$ is the free inductive $*$-semiring on $A$.*
  >
  > **Conjecture 10.5.** *For any set $A$, the (unordered reduct of the) $*$-semiring $\mathbb{N}_\infty^{\mathrm{rat}}\langle\langle A^*\rangle\rangle$ is the free iteration semiring on $A$ satisfying the equation $1^* = 1^{**}$.*
  >
  > **Conjecture 10.6.** *An equation holds in all inductive $*$-semirings iff it holds in all iteration semirings satisfying $1^* = 1^{**}$.*
- **Outcome:** **DISPROVED** (all three conjectures are **FALSE**; strict L15, completely elementary 1-page counterexample):
  - Construct $S_0 = \{f_0, f_\eta\} \cup \{f_k : k \ge 1\} \cup \{f_\infty\} \subseteq F_{\mathbb{N}_\infty}$ (Example 2.6 of `BRICS-RS-00-27`), where $f_\eta(n) = 0$ ($n \in \mathbb{N}$), $f_\eta(\infty) = \infty$, $f_\infty(0) = 0$, $f_\infty(x) = \infty$ ($x \ge 1$), $f_k(n) = kn$, $f_k(\infty) = \infty$, with pointwise addition, composition, and star ($f_0^* = f_\eta^* = f_1$, $f_k^* = f_\infty^* = f_\infty$).
  - Verify directly (Definition 2.1, zero ordinals/Knaster–Tarski) that $S_0$ is a sum-ordered **inductive $*$-semiring**, hence (by Theorem 6.5 and Corollary 10.2) an **iteration semiring satisfying $1^* = 1^{**}$**, and by Corollary 7.11 its dual $S_0^{\mathrm{op}}$ is also an **iteration semiring satisfying $1^* = 1^{**}$**.
  - **Conjectures 10.4 & 10.5:** $1^* \cdot x = x \cdot 1^*$ holds in $\mathbb{N}_\infty^{\mathrm{rat}}\langle\langle A^*\rangle\rangle$ for every $x \in A$, whereas in $S_0$, $1^* \cdot f_\eta = f_\infty \cdot f_\eta = f_\eta \neq f_\infty = f_\eta \cdot f_\infty = f_\eta \cdot 1^*$ (FALSE for every non-empty $A$; for $A = \emptyset$, $\mathbb{N}_\infty$ is initial by Theorem 10.1).
  - **Conjecture 10.6:** The equation $1^* \cdot x + x \cdot 1^* = x \cdot 1^*$ holds in **every** inductive $*$-semiring (via $1^* + 1^* = 1^*$ from Theorem 10.1, $1^* \cdot x \le x \cdot 1^*$ from fixed-point induction, and $0 \le 1^* \cdot x$), yet fails in $S_0^{\mathrm{op}}$ at $x = f_\eta$ ($\infty + \eta = \infty \neq \eta$).

## Artifacts & Checksums
- [PROOF.md](PROOF.md) — SHA-256: `6fd1d008672ffd3c78de241fcc3a6dfd19c106589a695124f5299eb6454a5996` (R1 N1 tidied: `"left distributivity"` on lines 85 & 89, plus `0712.1337v2` L2102 remark)
- [verify.py](verify.py) — SHA-256: `b252758e7e3ab833741505c4352f66b593eb5492095e4b99c7313599e31b1acc`
- Verifier output (`.venv/bin/python -B -W error -u targets/esik-kuich-brics0027-free-inductive-star-semiring/verify.py`, exit `0`):
  `ALL_CHECKS_PASSED AST_NODES=3793 FUNC_CHECKS=448 IND_CHECKS=512 CONWAY_CHECKS=128 GROUP_CHECKS=50 CONJ104=DISPROVED CONJ105=DISPROVED CONJ106=DISPROVED`

## Gate 1 Novelty Receipt (`2026-12-28T21:14Z–21:20Z`)
- `ls targets/`: 0 overlaps (`esik-1008.1650-scattered-iso`, `fomin-1608.05043-schur-semiring` unrelated).
- `tools/novelty_grep.py`: 0 relevant hits (6 hits all unrelated Fibonacci-Lucas).
- `tools/isitsolved_watch.py query "iteration semiring" --no-fail`: 0 hits.
- `Crossref`: `10.1016/j.tcs.2004.03.050` (`21` citers), `10.7146/brics.v7i27.20158` (`0`), `10.1016/j.jlap.2013.01.001` (`4`).
- `OpenCitations v2`: `21/21` citers resolved via Crossref (`omid:br/0670799727`, merging both DOIs) — none refutes Conj. 10.4–10.6 via $F_{\mathbb{N}_\infty}$ / $1^* x \neq x 1^*$.
- `Semantic Scholar`: `TCS 2004` (`1`), `JLAP 2013` (`5`).
- `arXiv` full `.pdf`/`.tex` read: `0712.1337v2` (Bloom & Ésik 2008, *I&C* 2009: explicitly adds $1^* a = a 1^*$ as axiom `(ax2)` for $\mathbb{N}_\infty^{\mathrm{rat}}\langle\langle \Sigma^*\rangle\rangle$ and proves Conj. 10.11's $k-1=k$ part, never refutes Conj. 10.4–10.6); `1009.4820v2` (Ésik & Kuich 2011, *JLAP* 2013: explicitly states *"All 'natural' inductive semirings are symmetric"* and cites only Kozen's idempotent left-handed Kleene algebra, never notes $1^* x \neq x 1^*$ or refutes Conj. 10.4–10.6).
- `GitHub`: `0` hits. `Zenodo`: `1` unrelated hit (`10.3217/jucs-008-02-0173`). `DataCite`: `0` hits. `search_web`: 0 refutations found.
- **Residuals for Gate 2:** Check `10.1016/j.tcs.2004.03.050` (whether Conj. 10.4–10.6 are unchanged from `BRICS-RS-00-27`), `10.1007/978-3-540-85780-8_1` (Ésik DLT 2008), `10.1007/s00012-012-0179-y` (Ésik & Kuich 2012), `10.1016/j.ic.2009.02.003` (Bloom & Ésik 2009), `10.1145/3519939.3523713` (Peng–Ying–Wu 2022), `10.1145/3661814.3662108` (Galal–Pacaud Lemay 2024), and `Conjecture 10.11` / Kozen 1990 `F_M` non-symmetry (Kozen's `M = P(A)` is idempotent, so $1^* = 1$ there).
