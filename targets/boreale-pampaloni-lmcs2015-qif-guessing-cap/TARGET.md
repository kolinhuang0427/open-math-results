---
title: "Adaptive secrecy capacity for guessing entropy equals (K-1)/2"
source: "Michele Boreale and Francesca Pampaloni, Quantitative Information Flow under Generic Leakage Functions and Adaptive Adversaries, Logical Methods in Computer Science 11(4:5):1-31, 2015 (arXiv:1507.05766v2; tarball v1 source), Section 5, VoR PDF p. 16"
status: reported
owner: scout-2
updated: "2027-01-02T01:49:51Z"
identifiers: ["doi:10.2168/LMCS-11(4:5)2015", "arXiv:1507.05766v1", "lmcs:1606"]
doi: "10.2168/LMCS-11(4:5)2015"
vor_url: "https://lmcs.episciences.org/1606"
vor_pdf_url: "https://lmcs.episciences.org/1606/pdf"
vor_pdf_sha256: "11da20731ef2f7cbe5576687db9e5450408dd91aeb00c161d8ade16107a36dd4"
arxiv_src_sha256: "23a231f091f109eb92479fc5c3ff644ea82dc205b4f8953e9e797691a1b95151"
license: "CC BY-ND 2.0 (https://creativecommons.org/licenses/by-nd/2.0/; VoR PDF p. 31)"
published: "2015-11-10"
area: "Quantitative information flow / information theory / security / optimization"
problem_type: "Open conjecture (exact formula for adaptive secrecy capacity under guessing entropy)"
---

# Adaptive Secrecy Capacity for Guessing Entropy: $C(\mathcal{S}) = (K-1)/2$

## Exact Statement (Verbatim)

Source: Michele Boreale and Francesca Pampaloni, *Quantitative Information Flow under Generic Leakage Functions and Adaptive Adversaries*, *Logical Methods in Computer Science* **11**(4:5):1–31, 2015 (`doi:10.2168/LMCS-11(4:5)2015`, `lmcs:1606`, `arXiv:1507.05766v1`, submitted `2014-12-09`, published `2015-11-10`; VoR PDF `425,147` B, SHA-256 `11da20731ef2f7cbe5576687db9e5450408dd91aeb00c161d8ade16107a36dd4`; arXiv eprint SHA-256 `23a231f091f109eb92479fc5c3ff644ea82dc205b4f8953e9e797691a1b95151`).

Definitions (Section 2, VoR PDF pp. 4–7; Section 5, pp. 15–16):
- For a finite secret space $\mathcal{X}$ with $|\mathcal{X}| = n$, $\mathcal{P}$ is the simplex of probability distributions on $\mathcal{X}$.
- **Guessing entropy** (Example 2.3, VoR PDF p. 4): *note verbatim typographical slip `n-1` in both arXiv v1 source and VoR PDF for the standard sum `i=1..n`*:
  - Verbatim text: `$G(p) \triangleq \sum_{i=1}^{n-1} i \cdot p(x_i)$ with $p(x_1) \ge p(x_2) \ge \dots \ge p(x_n)$.`
  - Standard definition intended (verify both cases when attacking; under standard $G(p) = \sum_{i=1}^n i \cdot p(x_i)$, the uniform prior over $K$ class representatives yields $G(p) - G(X|[X]) = \frac{K+1}{2} - 1 = \frac{K-1}{2}$!).
- **Adaptive secrecy capacity** (Definition 2.9, p. 7): $C(\mathcal{S}) \triangleq \sup_{p \in \mathcal{P}} I_\star(\mathcal{S}, p)$, where by Theorem 5.5 (p. 16), $I_\star(\mathcal{S}, p) = I(X; [X]) = U(X) - U(X \mid [X])$, and $K = |\mathcal{X}/{\equiv}|$ is the number of indistinguishability classes.

Verbatim conjecture (Section 5, VoR PDF p. 16):

> "Concerning capacity, we do not have a general formula for the maximizing distribution. In what follows, we limit our discussion to two important cases for $U(\cdot)$, Shannon entropy and error entropy. In both cases, capacity only depends on the number $K$ of indistinguishability classes. For guessing entropy, we conjecture that $C(\mathcal{S}) = \frac{K-1}{2}$, but at the moment a proof of this fact escapes us."

(Theorem 5.6 immediately proves $C(\mathcal{S}) = \log K$ for $U = H$ and $C(\mathcal{S}) = 1 - \frac{1}{K}$ for $U = E$.)

## Prior-Work & Novelty Receipt (`2027-01-01T12:15Z`, `0` OpenAlex credits)

- **Local dedup:** No duplicate entries or matching prior records found for `arXiv:1507.05766` across prior screened records, index/results logs, or external watchlists.
- **OpenCitations v2 (`doi:10.2168/LMCS-11(4:5)2015`):** `11` total reported (`10` distinct DOIs listed below; `11/11` inspected in the novelty check): `arXiv:1803.10042` / `10.3390/e20050382`, `10.1016/j.tcs.2018.10.016`, `10.1109/csf.2019.00022`, `10.1109/csf.2019.00035`, `10.1145/3517330`, `10.1007/978-3-319-95582-7_4`, `10.1109/csf.2016.13`, `10.1016/j.ijar.2015.11.010`, `10.3233/jcs-191356`, `10.1109/eurosp.2019.00036`. **CrossRef:** HTTP `200`, `is-referenced-by-count=7`.
- **Web & citation-graph search:** Checked `"1507.05766" OR "Quantitative information flow under generic leakage function" "guessing entropy" conjecture`, `"Boreale" "Pampaloni" "guessing entropy" capacity "(K-1)/2"`, `"1803.10042" OR "10.1145/3517330" OR "10.3390/e20050382" "guessing entropy" "capacity"`, and `"Boreale" "Pampaloni" "adaptive secrecy capacity"`, plus `23/23` OpenAlex `xpac` citers and `11/11` OCv2 citers (see [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) §3.5); zero resolutions surfaced. (Full PDFs of *Boreale–Corradi*, *IJAR* 2016, and *The Science of Quantitative Information Flow*, Springer 2020, were not inspected.)

## Resolution Status

- **Outcome:** **FALSE** (elementary finite counterexamples and unbounded family). See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and companion pure-integer [verify.py](verify.py) (SHA-256 prefix `210e92ab`, `414` lines, `3639` AST nodes, `RC=0`, `DET=True`).
