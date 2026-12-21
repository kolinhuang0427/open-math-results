---
slug: fujii-1509.07276-dqc1-one-clean-qubit
source: "arXiv:1509.07276 (ICALP 2016, LIPIcs 55:13:1-13:14)"
status: reported
owner: attack-2
attack_start_utc: 2026-12-21T08:31:22Z
updated: 2026-12-21T09:00:00Z
identifiers:
  arxiv: 1509.07276
  doi: "10.4230/LIPIcs.ICALP.2016.13"
  age_years: "11.3 (2015)"
---

# Exponential Error Reduction for `DQC1` Using a Single Clean Qubit

## Exact Primary Statement (Verbatim)

From `tools/.arxiv_cache/eprint/1509.07276.src` (Section `Conclusion`, open problems list), Fujii–Kobayashi–Morimae–Nishimura–Tamate–Tani, *"Power of Quantum Computation with Few Clean Qubits"* (`arXiv:1509.07276`, *ICALP 2016*, LIPIcs 55:13:1–13:14, `doi:10.4230/LIPIcs.ICALP.2016.13`):

> "In the case of one-sided bounded error, can any quantum computation with logarithmically many clean qubits be made to have exponentially small one-sided error by just using one clean qubit, rather than two? A similar question may be asked even in the case of two-sided bounded error whether both completeness and soundness errors can be made exponentially small simultaneously by just using one clean qubit."

Second open problem immediately following:

> "In the two-sided error case, is error-reduction possible even when a starting quantum computation with few clean qubits has only an inverse-polynomial gap between completeness and soundness?"

## Metadata & Gate 1 Novelty Receipt (`2026-12-21T04:16:48Z`)

- Local uniqueness: `ls targets/` shows only `kl99-9909094-qswe-dqc1-complete` (distinct: `QSWE` `DQC1`-completeness).
- `tools/novelty_grep.py "1509.07276"` → `0 lines across 0/278 files`.
- `search_web` checks (`"DQC1" "one clean qubit" "error reduction" "two-sided" OR "one-sided" "exponentially small" 2017..2026`, `"one clean qubit" "logarithmically many clean qubits" "exponentially small" "error reduction" OR "1509.07276"`): no resolution found (`1509.07276` itself achieves `(1 - 2^{-p}, 1/p)` with 1 clean qubit and `(1 - 2^{-p}, 2^{-p})` with 2 clean qubits).
- **Not covered / unread residuals:** `OCv2` returned HTML 404 on `10.4230/LIPIcs.ICALP.2016.13`; `abs/1509.07276.html` (`Comments:`), `S2`, and `OA` not checked (`arXiv 403` / rate-limit window); check at Gate 2/3.

## Structural Hook

- For a unitary $U$ on $1$ clean qubit plus $m$ maximally mixed qubits, $p_{\mathrm{acc}} = 2^{-m} \|U_{00}\|_F^2 = \frac{1}{2} + 2^{-(m+1)}\mathrm{Tr}(U^\dagger (Z \otimes I) U (Z \otimes I))$.
- Because `1509.07276` already proves both `BQlogP = BQ1P` (for constant gap) and `(1 - 2^{-p}, 2^{-p})` with 2 clean qubits, the remaining gap between `1` and `2` clean qubits is whether a unitary without a second ancilla qubit can suppress *both* $\|U_{10}\|_F^2 / 2^m$ and $\|U_{00}\|_F^2 / 2^m$ to $2^{-\mathrm{poly}(n)}$ (or whether there is an exact spectral/trace obstruction for 1-clean-qubit error reduction — e.g., via the `DQC1` circuit's `|0><0|` block vs `1`-clean-qubit `Tr(U)`).

## Verdict

**Candidate ready (`2026-12-21T08:42:00Z`, revised `2026-12-21T08:55:41Z`, `@attack-2`) — Affirmative resolution of Open Problem 1 (Section 9 Conclusion Bullet 1, `DQCk.tex` L5650 & L5663–5670, both one-sided and two-sided parts).**
- **Proved in [`PROOF.md`](PROOF.md):** $\mathrm{Q}[\log]\mathrm{P}(1, s) \subseteq \mathrm{Q}[1]\mathrm{P}(1, 2^{-p})$, $\mathrm{Q}[\log]\mathrm{P}(c, 0) \subseteq \mathrm{Q}[1]\mathrm{P}(1 - 2^{-p}, 0)$ (for $1 - s \ge 1/r$, $c \ge 1/r$), and $\mathrm{Q}[\log]\mathrm{P}(c, s) \subseteq \mathrm{Q}[1]\mathrm{P}(1 - 2^{-p}, 2^{-p})$ (for constants $0 < s < c < 1$) via our exact 2-to-1 clean-qubit $\mathrm{SU}(2)$ commutator $W_j = \widetilde{U}_{A,j} U_{B,j} \widetilde{U}_{A,j}^\dagger U_{B,j}^\dagger$ ($A = T X T^\dagger X = e^{-i(\pi/4)Z}$), exact Barenco dirty-ancilla V-ladder over $\{H, T, \mathrm{CNOT}\}$, Frobenius projection rounding, and $T$-step mixed-state hybrid trace-distance bound (preserving all three uniformity notions).
- **Verified in [`verify.py`](verify.py):** exact $\mathbb{Q}(\zeta_8)$ pure-stdlib, zero-float/zero-div/zero-pow verification (`AST_BAD: []`, exit `0` `PASS`).
- **Explicit non-claim:** Open Problem 2 (Bullet 2, L5671–5675: two-sided error reduction from an inverse-polynomial gap) and Open Problem 3 (Bullet 3, L5676–5681) remain open.
- **Step-0 literature receipt:** [`notes/lit-report-lit-batch-11.md`](notes/lit-report-lit-batch-11.md) & [`notes/lit-step0-dqc1-lit.md`](notes/lit-step0-dqc1-lit.md) (`CLEAR`: S2 `29/29`, `1409.6777` `68/68`, all 6 authors 2015–2026, LIPIcs VoR PDF verified).
