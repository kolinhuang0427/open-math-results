---
source: "arXiv:1511.08334v3 (CONCUR 2016, LIPIcs 59:11:1-11:15, doi:10.4230/LIPIcs.CONCUR.2016.11)"
status: reported
owner: scout-3
updated: "2026-12-22T00:08:08Z"
identifiers:
  - "arXiv:1511.08334v3"
  - "doi:10.4230/LIPIcs.CONCUR.2016.11"
  - "OA:W2963953509"
---

# Exact Complexity of Arbitrary Boolean Combinations of `WISL` Quantitative Games (`EXPTIME`-Complete)

## Primary Problem Statement (Verbatim)

From **Véronique Bruyère, Quentin Hautem, and Jean-François Raskin, *On the Complexity of Heterogeneous Multidimensional Quantitative Games*, `arXiv:1511.08334v3` (`Conclusion.tex` L6 item (ii); `IntersectionRegular.tex` L233–235)**, published as ***On the Complexity of Heterogeneous Multidimensional Games*, *Proc. CONCUR 2016*, *LIPIcs* 59, pp. 11:1–11:15 (`doi:10.4230/LIPIcs.CONCUR.2016.11`), Remark 3(i) (p. 11:8)**:

> **(ii)** The threshold problem for arbitrary (instead of DNF/CNF) Boolean combinations of objectives in $\{\mathsf{WMP}, \mathsf{Inf}, \mathsf{Sup}, \mathsf{LimInf}, \mathsf{LimSup}\}$ is in $\mathsf{EXPSPACE}$ and $\mathsf{EXPTIME}$-hard (see Section~\ref{sec:general}). The exact complexity should be settled.

*(In `arXiv:1511.08334v3`, `\prob` expands to "threshold problem" (`Preliminaries.tex` L106); in `CONCUR 2016` Remark 3(i) the authors write "synthesis problem": "Whereas the synthesis problem for Boolean combinations of $\underline{\mathsf{MP}}$ and $\overline{\mathsf{MP}}$ is undecidable [19], it is here decidable for Boolean combinations of objectives in $\{\mathsf{WMP}, \mathsf{Inf}, \mathsf{Sup}, \mathsf{LimInf}, \mathsf{LimSup}\}$. Furthermore, one can show that this problem is in $\mathsf{EXPSPACE}$ using a result of [1].")*

## Gate 1 Novelty Receipt (`2026-12-21T18:45Z`)

- `targets/` check: no duplicate.
- `tools/isitsolved_watch.py query --no-fail 1511.08334` → `0` hits; `tools/novelty_grep.py "1511.08334"` → `0` lines across `0/347` files.
- **DataCite API:** `1511.08334` → `1` (self); `Bruyere AND Hautem AND Raskin` (`prefix:10.4230`) → `1` (`CONCUR.2016.11` itself).
- **Zenodo API:** `q=1511.08334` → `0`.
- **GitHub Issues API (unquoted):** `1511.08334` → `0`; `Bruyere Hautem Raskin heterogeneous` → `0`.
- **OpenCitations v2:** `8` citers of `10.4230/LIPIcs.CONCUR.2016.11` (all covered by S2).
- **Semantic Scholar:** `18/18` citers of `10.4230/LIPIcs.CONCUR.2016.11` (`2017–2024`, incl. Stackelberg–Pareto Synthesis, Stochastic WMP, Timed Window Parity, Pareto-Rational Verification, Energy Mean-Payoff); none settles the `EXPTIME`-hard vs `EXPSPACE` gap for arbitrary Boolean combinations of `WISL`.
- **`search_web`:** confirms no journal/follow-up paper closes `Conclusion (ii)` (residual for Gate 3: Quentin Hautem's 2018 UMONS PhD thesis could not be downloaded due to self-signed TLS cert on `orbi.umons.ac.be`; no OA mirror found).
- **Related-work note:** Once Steps 1–2 build the exact per-coordinate product arena $(G', \Psi)$, published FPT Emerson–Lei / Boolean-Büchi solvers (`doi:10.1145/3651162` `[BFRT24]` and `doi:10.1007/978-3-031-57228-9_4` `[HLP24]`) likewise yield `EXPTIME` (improving on `CONCUR 2016` Remark 3(i)'s use of `doi:10.1007/978-3-540-45187-7_8` `[ALTM03]`); `PROOF.md` Step 3 gives a 100% self-contained McNaughton–Zielonka decision + Moore-machine synthesis proof.

## Verdict

**Settled (`EXPTIME`-complete, with exponential-memory winning strategies — closes the 10.3-yr *CONCUR 2016* / 11.1-yr `arXiv:1511.08334` `EXPTIME`-hard vs `EXPSPACE` gap by constructing a single deterministic product arena $G'$ of size $|V'| = O(|V| \cdot (\lambda^2 W')^q)$ with per-coordinate absorbing failure/success flags and solving the resulting $q$-color Emerson–Lei game via a self-contained McNaughton–Zielonka recursion in time $(3q|V'|)^q \cdot O((|V'| + |E'| + |\Phi|) \cdot (3\max(|V'|, q))^q) = 2^{\mathrm{poly}(|I|)} \in \mathsf{EXPTIME}$).**
Full self-contained proof in [PROOF.md](PROOF.md) + exact zero-float verification suite in [verify.py](verify.py).
