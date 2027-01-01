---
status: reported
owner: scout-2
source: arXiv:1707.04651v1 (TCS 701:70–84, November 2017, doi:10.1016/j.tcs.2017.03.040)
date: 2026-12-30
updated: 2027-01-01T04:58:00Z
---

# Target: Non-Context-Free Iterated Outfix-Guided Insertion Closure of a Regular/Finite Language

## Verbatim Open Statement
From Da-Jung Cho, Yo-Sub Han, Timothy Ng, and Kai Salomaa, *"Outfix-guided insertion"*, `arXiv:1707.04651v1` (*Theoretical Computer Science* **701**:70–84, November 2017, `doi:10.1016/j.tcs.2017.03.040`), Open Problem `\label{oatta1}`:

> We conjecture that the iterated outfix-guided insertion closure of a regular language need not be even context-free. However, a construction of such a language would seem to be considerably more complicated than the construction used in the proof of Theorem~\ref{tatta1}.
>
> **Open Problem (`oatta1`).** Find a regular (or a finite) language $L$ such that $\mathbb{OGI}^*(L)$ is not context-free.

Here $x \stackrel{\mathrm{ogi}}{\leftarrow} y = \{x_1 u z v x_2 \mid x = x_1 u v x_2,\ y = u z v,\ u \neq \varepsilon,\ v \neq \varepsilon\}$, extended to languages, with $\mathbb{OGI}^{(0)}(L) = L$, $\mathbb{OGI}^{(i+1)}(L) = \mathbb{OGI}^{(i)}(L) \leftarrow \mathbb{OGI}^{(i)}(L)$, and $\mathbb{OGI}^*(L) = \bigcup_{i=0}^\infty \mathbb{OGI}^{(i)}(L)$. Note that Theorem `tatta1` gives a 7-word finite language $L$ whose $\mathbb{OGI}^*(L)$ is non-regular (growing $\{\$a_3(a_1a_2a_3)^i z (b_3b_2b_1)^i b_3\$\}$).

## Gate 1 Novelty Check (`2026-12-30`)
- `arXiv:1707.04651`: latest version is `v1`; VoR is *TCS* **701**:70–84, November 2017 (`doi:10.1016/j.tcs.2017.03.040`).
- `novelty_grep.py "outfix-guided" "1707.04651"`: `0` hits across `1,199` files.
- `CrossRef` (`10.1016/j.tcs.2017.03.040`): `cbc=7`.
- `S2` (`ARXIV:1707.04651`): `5` citers (`LyonS23`, `MahalingamR19`, `ChoHSS19` `10.1016/J.TCS.2019.04.019`, `ChoHKS18` site-directed deletion, `ChoHSS18` `1804.11017` — latter renamed operation to *site-directed insertion* and studies single-variable language equations / max & min variants; no resolution of `oatta1` found in abstracts/web).
- `gh search/code` (read-only): `"outfix-guided insertion"` → `87` hits (need manual check if any note resolves `oatta1` in Gate 2).
- `OA`: `HTTP 429`.

## Note for Pro Attack
In Theorem `tatta1`, iterated OGI generates `$ a_3(a_1a_2a_3)^i z (b_3b_2b_1)^i b_3 $` (context-free). Because `CFL` is closed under intersection with regular languages $R$ and Parikh images of `CFL`s are semilinear, any finite/regular $L$ and regular filter $R$ forcing either `$a^i b^i c^i$`, `$a^i b^j c^i d^j$`, or non-semilinear growth (e.g. a complete binary tree / repeated doubling via regular check that no unmatched marker remains) solves `oatta1`.
