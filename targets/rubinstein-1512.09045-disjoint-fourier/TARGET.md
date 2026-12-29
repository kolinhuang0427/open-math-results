---
source: https://arxiv.org/abs/1512.09045v1 (Aviad Rubinstein and Muli Safra, "Boolean functions whose Fourier transform is concentrated on pairwise disjoint subsets of the input", submitted 2015-12-30, arxiv.tex Section 9 "Conjectures and extensions", lines 1566–1616)
status: reported
reported_utc: 2026-12-29T15:23:00Z
owner: scout-2
updated: 2026-12-29T15:23:00Z
identifiers:
  - arXiv:1512.09045
  - arXiv:1512.09045v1
  - doi:10.48550/arXiv.1512.09045
---

# Rubinstein–Safra (2015) — Partition-Respecting Fourier Concentration Conjectures

## Verbatim Problem Statement

From Aviad Rubinstein and Muli Safra, *"Boolean functions whose Fourier transform is concentrated on pairwise disjoint subsets of the input"*, `arXiv:1512.09045v1` (`math.PR`, `math.CO`; submitted 30 Dec 2015; `Comments: An earlier version of this paper appeared before as the Masters thesis of the first author`), `arxiv.tex`, Section 9 (*Conjectures and extensions*), lines 1566–1616:

**Conjecture 9.1 (`arxiv.tex`, lines 1566–1582):**

> Let $f\colon\left\{ \pm1\right\} ^{m}\rightarrow\left\{ \pm1\right\} $
> be a Boolean function, $\left(I_{j}\right)_{j=1}^{n}$ a partition
> of $\left[m\right]$. Suppose that $f$ is concentrated on coefficients
> that do not cross the partition, i.e.:
> \[
> \sum_{S\colon\exists j,\, S\subseteq I_{j}}\hat{f}{}^{2}\left(S\right)\geq1-\epsilon.
> \]
> Then there exist a ``central'' Boolean function $g\colon\left\{ \pm1\right\} ^{n}\rightarrow\left\{ \pm1\right\} $
> and a Boolean function on each subset $h_{j}\colon\left\{ \pm1\right\} ^{\left|I_{j}\right|}\rightarrow\left\{ \pm1\right\} $
> such that the composition of $g$ with the $h_{j}$'s is a good approximation
> of $f$. I.e. for some universal constant $K$,
> \[
> \left\Vert f\left(X\right)-g\left(h_{1}\left(\left(x_{i}\right)_{i\in I_{1}}\right),h_{2}\left(\left(x_{i}\right)_{i\in I_{2}}\right),\dots,h_{n}\left(\left(x_{i}\right)_{i\in I_{n}}\right)\right)\right\Vert _{2}^{2}\leq K\cdot\epsilon.
> \]

**Conjecture 9.2 (`arxiv.tex`, lines 1599–1616, Stronger variant):**

> \textup{(Stronger variant)} Let $f\colon\left\{ \pm1\right\} ^{m}\rightarrow\left\{ \pm1\right\} $
> be a Boolean function, $\left(I_{j}\right)_{j=1}^{n}$ a partition
> of $\left[m\right]$. Suppose that $f$ is concentrated on coefficients
> that do not cross the partition, i.e.:
> \[
> \sum_{S\colon\exists j,\, S\subseteq I_{j}}\hat{f}{}^{2}\left(S\right)\geq1-\epsilon.
> \]
> Then there exist Boolean functions $h_{j}\colon\left\{ \pm1\right\} ^{\left|I_{j}\right|}\rightarrow\left\{ \pm1\right\} $
> for each $j\in\left[n\right]$ such that either the $OR$ or the $AND$
> of those $h_{j}$'s is a good approximation of $f$. I.e. for some
> universal constant $K$,
> \begin{gather*}
> \left\Vert f\left(X\right)-OR_{j\in\left[n\right]}\left(h_{j}\left(\left(x_{i}\right)_{i\in I_{j}}\right)\right)\right\Vert _{2}^{2}\leq K\cdot\epsilon\\
> \mbox{-or-}\\
> \left\Vert f\left(X\right)-AND_{j\in\left[n\right]}\left(h_{j}\left(\left(x_{i}\right)_{i\in I_{j}}\right)\right)\right\Vert _{2}^{2}\leq K\cdot\epsilon.
> \end{gather*}

### Paper Conventions (`arxiv.tex`, Section 2 & Section 8)

- Squared $L^2$-norm (`arxiv.tex`, L360–362): $\|X - Y\|_2^2 = \mathrm{E}[(X - Y)^2]$, with Parseval $\|f - g\|_2^2 = \sum_S (\widehat{f}(S) - \widehat{g}(S))^2$ (L389).
- Boolean encoding (`arxiv.tex`, L1486): $-1$ denotes `"true"` and $+1$ denotes `"false"`. By De Morgan's law $\neg \mathrm{OR}_j(u_j) = \mathrm{AND}_j(\neg u_j)$, the family $\{\mathrm{OR}_j(h_j), \mathrm{AND}_j(h_j)\}$ over arbitrary $h_j : \{\pm 1\}^{|I_j|} \to \{\pm 1\}$ is identical under both the $-1 = \mathrm{true}$ and $+1 = \mathrm{true}$ conventions.

## Connection to Complexity Theory

Both conjectures strengthen the Friedgut–Kalai–Naor (FKN) dictatorship theorem from degree-$1$ functions to functions without Fourier mass crossing a variable partition, removing the $\mathrm{Var}(f)$ factor in Rubinstein–Safra's Corollary 4.1 (`fkn-like`) via an explicit $\mathrm{OR}$/$\mathrm{AND}$ composition characterization. Structural junta/FKN theorems on product spaces are core tools in PCP soundness analysis, hardness of approximation, property testing, and circuit complexity.

## Gate 1 Novelty Receipt (`2026-12-21T17:35Z–17:41Z`)

- **Local repository:** `grep` across `targets/*/TARGET.md` returned `0` hits for `1512.09045` and `Rubinstein-Safra`.
- **`tools/novelty_grep.py "1512.09045" "Rubinstein" "pairwise disjoint"`:** `0` relevant hits (hits on `Rubinstein` concern unrelated Jaco–Rubinstein, Babichenko–Papadimitriou–Rubinstein, Michael Rubinstein, and Borsuk $b(8)\le 86$).
- **`tools/isitsolved_watch.py`:** `query "1512.09045"` -> `counts={}`; `query "disjoint subsets"` -> `0` relevant hits.
- **DataCite:** `"1512.09045"` -> `0`; `"Rubinstein" AND "Safra" AND "Fourier"` -> `1` (`10.48550/arxiv.1512.09045` self); `"pairwise disjoint subsets" AND "Fourier"` -> `2` (`10.48550/arxiv.1512.09045` self, `10.48550/arxiv.1603.05864` functional analysis, unrelated).
- **Zenodo:** `"1512.09045"` -> `0`; `"pairwise disjoint subsets" AND "Fourier"` -> `0`; `"Rubinstein" AND "Safra" AND "Fourier"` -> `0`.
- **Semantic Scholar (`ARXIV:1512.09045`):** `citationCount=7` (`10.4086/toc.2015.v011a018` Jendrej–Oleszkiewicz–Wojtaszczyk 2015 [actually cited *by* `1512.09045` in `arxiv.bbl` as `Sums_of_iid_variables`], `arXiv:1410.7834` Filmus 2014, `arXiv:1809.03089` Filmus–Mossel 2018 [multislice FKN], `arXiv:1901.08839` Filmus–Ihringer 2019 [slice low-degree], `arXiv:2107.07833` Filmus 2021 [linear functions on $S_n$], `Scheder 2013`, `CorpusId:244681283` [duplicate of `2107.07833`]). `S2_search` returned `HTTP 429`.
- **CrossRef / OpenCitations / HAL / OpenAlex:** `CR` returned no published journal VoR for `1512.09045`; `OCv2` `doi:10.48550/arXiv.1512.09045` returned `0`; `HAL` returned `0` for both title and author queries; `OpenAlex` returned `HTTP 429` (daily rate limit).
- **Web searches (2015–2026):** No proof or disproof of Conjecture 9.1 or Conjecture 9.2 surfaced.
- **Note for Gate 2:** Check `S2_search`, `OpenAlex` single-work/citers once quota resets, and full text of any post-2015 Rubinstein/Safra or Filmus/Keller/Lifshitz FKN-composition papers.

## Settlement Summary

Both Conjecture 9.1 and Conjecture 9.2 are **PROVED TRUE** with the explicit universal constant $K = 64{,}000{,}000$ by a completely self-contained, elementary argument (no hypercontractivity, no Berry–Esseen theorem, using only two measure-preserving swap involutions, a fourth-moment anti-concentration bound, Chebyshev, and Cauchy–Schwarz) in [`PROOF.md`](PROOF.md), with exact rational constant and empirical Boolean-function verification in [`verify.py`](verify.py).
