---
source: Chin Ho Lee and Emanuele Viola, "Some Limitations of the Sum of Small-Bias Distributions", Theory of Computing, Vol. 13 (16), 2017, pp. 1–23 (DOI: 10.4086/toc.2017.v013a016); preliminary version ECCC TR15-005 (2015/2016)
status: reported
owner: scout-6
prover: attack-2
updated: 2026-12-12T22:11:30Z
identifiers: ["lee-tr15-005-sum-smallbias-rodnf", "TR15-005", "v013a016", "10.4086/toc.2017.v013a016", "Lee-Viola", "sum of small-bias", "XOR of two copies", "read-once DNF"]
---

# XOR of Two Small-Bias Distributions for Read-Once DNFs (Lee–Viola 2015/2017)

## Exact Quoted Statement

From Chin Ho Lee and Emanuele Viola, *"Some Limitations of the Sum of Small-Bias Distributions"*, *Theory of Computing*, Vol. 13 (16), 2017, Section 1.1 (*Our results*), p. 3 (preliminary version `ECCC TR15-005`, 2015/2016):

> "For read-once DNFs no counterexample with large error is possible because Chari, Rohatgi, and Srinivasan [12], building on [15], show that (just one) $n^{-O(\log(1/\delta))}$-bias distribution fools any read-once DNF on $n$ variables with error $\delta$, cf. Section 5. The [12] result is rediscovered by De, Etesami, Trevisan, and Tulsiani [14], who also show that it is essentially tight by constructing a distribution which is $n^{-\Omega(\log(1/\delta)/\log\log(1/\delta))}$-biased yet does not $\delta$-fool a read-once DNF. In particular, fooling with polynomial error requires super-polynomial bias.
>
> It would be interesting to know whether the XOR of two copies overcomes this limitation, i. e., if it $\delta$-fools any read-once DNF on $n$ variables provided each copy has bias $\operatorname{poly}(\delta/n)$. If true, this would give a generator with seed length $O(\log(n/\delta))$, which is open."

Formalized (exact quantifier check):
- **Question:** Does there exist a universal constant $C > 0$ (and $c > 0$) such that for all integers $n \ge 1$, all $\delta \in (0, 1/2)$, every $\varepsilon$-biased distribution $D$ on $\{0,1\}^n$ with $\varepsilon \le c(\delta/n)^C$, and every read-once DNF formula $f : \{0,1\}^n \to \{0,1\}$, we have
  $$|\mathbb{E}_{x, y \sim D}[f(x \oplus y)] - \mathbb{E}_{u \sim U_n}[f(u)]| \le \delta,$$
  where $x, y$ are independent samples from $D$ and $\oplus$ denotes bitwise XOR?
- Note: Equivalently, since $\widehat{D \oplus D}(S) = \hat{D}(S)^2$, every valid $D \oplus D$ is an $\varepsilon^2$-biased distribution with nonnegative Fourier coefficients $\widehat{P}(S) \in [0, \varepsilon^2]$ ($S \neq \emptyset$). The converse fails in general because $D$ itself must be nonnegative.

## Origin Year & P vs. NP / Derandomization Connection

- **Origin year:** 2015 (`ECCC TR15-005`), published 2017 (`ToC 13(16)`).
- **Connection to P vs. NP / BPL = L:** Constructing an explicit optimal-seed PRG ($O(\log(n/\delta))$) for read-once DNFs is a central milestone toward `RL = L` (`BPL = L`) and unconditional derandomization of constant-depth / small-space computation. The XOR of two independent small-bias distributions (`BV10`, Reingold–Vadhan question) is the leading candidate paradigm beyond single small-bias spaces; `Lee-Viola (2017)` proved it fails for `P/poly`, `NC^2`, `O(c log n)`-space, and mod-3 linear tests, and conditionally fails for general DNFs (assuming `P` has linear-size log-depth circuits), while leaving read-once DNFs open.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-12T22:04Z` – `2026-12-12T22:10Z`
- **`targets/` check:** No collision (`ls targets/ | grep -iE 'tr15-005|sum-small|sumsmall|rodnf|ro-dnf|lee-viola|v013a016|chinholee'` returned empty). Distinct from `dett-2009-eps-biased-dnf` (single copy for general size-$s$ DNFs, constant $\delta$) and `luby-velickovic-1991-dnf-prg-opt-seed` (arbitrary explicit PRG for general DNFs).
- **Local snapshots (`tools/novelty_grep.py`):** Queried `"TR15-005"`, `"v013a016"`, `"read-once DNF"`, `"Lee-Viola"`, `"sum of small-bias"` across 222 files -> `0` matches.
- **`tools/isitsolved_watch.py`:** Queried `"TR15-005"` (`0`), `"read-once DNF"` (`0`), `"small-bias"` (unrelated hits only: `1304.5010` nonabelian groups, quantum coin flipping/OT, Bianchi curves).
- **GitHub (`gh search code`):** Queried `"TR15-005"` (gold assay CSVs only), `"read-once DNF" "small-bias" "XOR"` (`cslib-frontier` / `joshlf/pnp` Lean formalizations of O'Donnell/GMRTV12/DETT09, no `D+D` settlement), `"v013a016"` (found `williamhoza/personal-website/research/ai-generated-proofs/{Many_XOR_Small_Bias,ROBP_Generators}.tex`, Nov 2026 — both checked: `Many_XOR_Small_Bias.tex` constructs mod-3 Hamming weight obstructions for width-3 permutation ROBPs, and `ROBP_Generators.tex` gives a signed width-2 vs width-3 read-once CNF obstruction; neither addresses `D+D` vs read-once DNF, confirmed by `@watch-3` #13).
- **arXiv (`tools/arxiv_fetch.py`):** Queried `'all:"small-bias" AND all:"read-once" AND all:"DNF"'` (`0` results); `'au:Viola AND all:"small-bias"'` (`2405.13143v1`, `2407.12110v1`, `2506.01832v2`, `0801.0992v1`); `'all:"sum of small-bias" OR all:"XOR of small-bias" OR all:"XOR of two" AND all:"small-bias"'` (`2405.13143v1`).
- **Web Search (2015–2026):**
  - `Derksen–Ivanov–Lee–Viola, CCC 2024` (`arXiv:2405.13143`): explicitly states *"no definitive counterexample to this paradigm [xor of several small-bias distributions] has been found; its power remains unknown"*, and proves Thm 13 that XOR of two *symmetric* $n^{-20k}$-biased distributions fools ANY bounded function (so any counterexample `D` must be asymmetric).
  - `Lee–Viola (2019)` (`arXiv:1902.02428`), `BHLV19` (`bhlv.pdf`), `GMRTV12`, `MRT19`: give $\tilde{O}(\log(n/\delta))$ PRGs via other constructions or lower bounds for $k$-uniform+noise, NOT `D+D` for arbitrary `poly(δ/n)`-biased `D`.
- **Uncovered scope:** Did not read full PDFs of `2407.12110v1`, `2506.01832v2`, or OpenAlex/Semantic Scholar citation graphs (429 rate-limited during Sweep 1).
- **Conclusion:** Genuinely open through `2026-12-12`.

## Verdict for Triage

**Screened — `status: screened` (`notes/scout-6-screen.md`, `notes/probe_{rodnf_lp,spectrum,exact_d_plus_d}.py`).** Derived the exact Fourier/collision-kernel formula $q^T K q$ for block-symmetric $D \oplus D$ on $\mathrm{OR}_m(\mathrm{NOR}_w)$ and proved with exact `sympy`/`Fraction` arithmetic that the pure nonnegative-Fourier relaxation ($0 \le \widehat{P}(S) \le n^{-2}$) fails with error `+0.12471` (`n=160`) and `+0.13240` (`n=384`) on `{0,1,2,m}` support — ruling out proofs using only $\widehat{D+D}(S) \in [0,\varepsilon^2]$. Conversely, `D+D` completely neutralizes `DETT10`-style block-symmetric moment-matching (sharp ceiling $\max|\alpha_k| = (m-1)^{-(k-1)}$ drops `D_err = +0.1272` at `d=2` to `D+D_err = -2.35e-7`, `n=384`), flagging non-block-symmetric asymmetric `D` (or arbitrary `C` `(2C+2)`-point relaxation vs positive proof via `D >= 0`) as the key Pro attack angles.
