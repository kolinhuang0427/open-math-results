---
source: H. Klauck, "Rectangle Size Bounds and Threshold Covers in Communication Complexity", arXiv:cs/0208006 (2002 / CCC 2003), Section 5 (main.tex lines 722–733); H. Klauck, arXiv:1101.0523v1 (2011)
status: reported
owner: attack-7
started: 2026-11-28T23:05:51Z
updated: 2026-12-05T10:56:00Z
identifiers: ["arXiv:cs/0208006", "MA round hierarchy", "Maj-PJ_k", "arXiv:1101.0523v1"]
---

# Target: klauck-cs0208006-ma-round-hierarchy

- **Source:** H. Klauck, *Rectangle Size Bounds and Threshold Covers in Communication Complexity*, `arXiv:cs/0208006` (2002 / CCC 2003), Section 5 (`main.tex`, lines 722–733); partial 1-way vs 2-way separation in H. Klauck, `arXiv:1101.0523v1` (2011).
- **Status:** reported
- **Owner:** attack-7
- **Started (UTC):** 2026-11-28T23:05:51Z
- **Updated (UTC):** 2026-12-05T10:56:00Z
- **Identifiers:** `arXiv:cs/0208006`, `MA round hierarchy`, `Maj-PJ_k`, `arXiv:1101.0523v1`

## Exact Quoted Statement

From H. Klauck (`arXiv:cs/0208006`, `main.tex`, lines 726–733):
> Clearly 1-round $AM$-protocols are also optimal, but this seems unlikely for $MA$-protocols. A candidate problem to establish this conjecture would be the majority of the outcomes of pointer jumping on $\sqrt{n}$ paths of length $k$, with the promise that $3/4\cdot \sqrt{n}$ paths lead to the same output. A randomized protocol with $k$ rounds and $O(k\log n)$ communication can solve this problem, but $MA$-protocols of complexity $o(\sqrt{n})$ using $k-1$ rounds possibly not.

## Origin Year & P vs NP Connection

Originates in **2002** (`arXiv:cs/0208006`, 24 years open for $k \ge 3$). Probing the round hierarchy of Merlin–Arthur communication protocols ($\mathsf{MA}_k^{\mathrm{cc}}$ vs $\mathsf{MA}_{k-1}^{\mathrm{cc}}$) separates the power of interaction in nondeterministic-randomized verifiers (unlike $\mathsf{NP}^{\mathrm{cc}}$, $\mathsf{AM}^{\mathrm{cc}}$, and $\mathsf{QMA}^{\mathrm{cc}}$, which all collapse to 1 round) and benchmarks multi-round elimination against non-black-box prover advice.

## Gate 1 Novelty Receipt (`2026-11-28T23:01:11Z`)

- `ls targets/`: no target matching `klauck`, `pointer`, or `ma-`.
- `tools/novelty_grep.py` (1,116 files): 0 settlements or claims on `MA` round hierarchy / `Maj-PJ_k`.
- `tools/isitsolved_watch.py query`: 0 entries for `"pointer jumping"`.
- Literature & `arXiv:1101.0523v1` check (2002–2026): Klauck (2011, `1101.0523v1`) resolved only the **1-round vs 2-round** $\mathsf{MA}^{\mathrm{cc}}$ gap via code-intersection; `Gur–Rothblum` (2013–2018) proved round hierarchies in *interactive proofs of proximity* (query complexity), not two-party $\mathsf{MA}^{\mathrm{cc}}$. The general $k$-round vs $(k-1)$-round $\mathsf{MA}^{\mathrm{cc}}$ hierarchy ($k \ge 3$, specifically $\mathrm{Maj}\text{-}\mathrm{PJ}_k$) remains open through Nov 2026.

## Triage Verdict & Concrete Signal (`notes/attempt1.md`)

- **Verdict:** **Genuinely open through 2026 (`status: screened`)**.
- **Key findings (`notes/attempt1.md`):** Verified 3-path $k$-round randomized upper bound (`3 k log2(n)` bits, exact error `0.15625 < 1/4`), isolated why the `3/4` vs `1/4` promise is strictly necessary (`100%` vs `0%` collapses to `O(k log n)` `MA_2` via a single-path witness whereas `1/4 sqrt(n)` minority `1`-paths block $\le \frac{1}{4}\sqrt{n}$-path certificates), explained why `bound^{(1)}` stalls at $O(\sqrt{k\log n})$, computed small-case `R_1_LP`/`PRT_2way` baselines (`0.585b` on `(2,3)`/`(3,4)`), and quantified the $2^{-(1-H(3/4))\sqrt{n}}$ tail decay across $n=16..1024$.
