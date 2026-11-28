# Target: Exponential Threshold Parallel Repetition for Single-Prover IP Distribution Verification

- **Source:** Clément Canonne, Sam Polgar, Aditya Vikram Singh, Sri Aravindan Thyagarajan, and Joy Qiping Yang, *Verification of Statistical Properties: Redefining the Possible*, `arXiv:2611.26951v1` (`cs.CC`, submitted `2026-11-20`), **Section 6** (*Repetition theorems*, `main.tex` L273–275, `sec-repetition.tex` L1–19), **Open Problem 6** (`sec-repetition.tex` L17–19) and **Theorem 6.1** (`theo:sequential:repetition:mip`, `sec-repetition.tex` L1–4), grounded in **Definition 1.3** (`def:ip:distribution`, Section 1.2, `main.tex` L108–125), **Definition 1.4** (`def:mip:distribution`, `main.tex` L148–165), and **Definition 1.6** (`def:mip:distribution:zk`, `main.tex` L180–187).
- **Status:** reported
- **Owner:** scout-10
- **Updated UTC:** 2026-11-28T12:13Z
- **Started UTC:** 2026-11-28T10:13Z
- **Identifiers:** `arXiv:2611.26951v1`, `[cs.CC]`, `sec:repetition`, `theo:sequential:repetition:mip`, `def:ip:distribution`, `def:mip:distribution`, `def:mip:distribution:zk`

## Verbatim Open Question (`sec-repetition.tex` L17–19)

> `\begin{openquestion}[Parallel repetition for MIP distribution verification]`
> `We conjecture that the thresholding protocol as in the sequential repetition above leads to an exponential decay in soundness parameter even with parallel repetition in the single-prover scenario following arguments in \cite{Goldreich25}.`
> `\end{openquestion}`

Context (`sec-repetition.tex` L1–6, Theorem 6.1):

> `\begin{theorem}[Sequential repetition for MIP distribution verification]`
> `\label{theo:sequential:repetition:mip}`
> `    Suppose an MIP proof system $\Pi(M_1(\p_1),\dots,M_\ell(\p_\ell),A^{\p_1,\dots,\p_\ell})$ for distribution verification of properties $\cP_0,\cP_1$ exists with completeness parameter $1/2 + \Delta_c$ and soundness parameter $1/2 + \Delta_s$, where $\Delta_c > \Delta_s$. Then, for any $t \in \N$, there exists an MIP proof system $\Pi'(M_1(\p_1),\dots,M_\ell(\p_\ell),A^{\p_1,\dots,\p_\ell})$ for verification of properties $\cP_0,\cP_1$ with completeness parameter $1-2^{-\Omega(t)}$ and soundness parameter $2^{-\Omega(t)}$, where $\Pi'$ is obtained by sequentially repeating the original MIP protocol $\bigO{t/(\Delta_c-\Delta_s)^2}$ times.`
> `\end{theorem}`
> `... Then the overall protocol $\Pi'$ accepts if and only if $\rho \geq (1+ \Delta_c - \Delta_s)/2 $.`

## Gate 1 Novelty Receipt (`2026-11-28T10:10Z–10:13Z`)

- `ls targets/`: no existing folder matching `26951`, `canonne`, `polgar`, or `parallel-repetition`.
- `tools/novelty_grep.py "2611.26951" "parallel repetition" "distribution verification"`: only `watch/snapshots/arxiv/` submission metadata for `2611.26951v1`; zero resolutions.
- `tools/arxiv_fetch.py abs 2611.26951 --no-cache`: sole version `[v1]` (`2026-11-20`), `cs.CC`.
- `gh search code "2611.26951"` / `"Goldreich25"`, `gh search repos "2611.26951"`, `--owner arr-research`, `--owner lluiseriksson`: zero competing solutions (only daily arXiv feed digests).
- `search_web`: `site:airr.science` and general web search for `"2611.26951"` and `"Verification of Statistical Properties: Redefining the Possible"` show only the original `arXiv:2611.26951v1` preprint.
