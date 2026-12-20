---
source: arXiv:1210.8317v2 (Phys. Rev. A 88, 032106, Sep 2013), Section III, Eq. (10) (\label{cpp}) & Table I
status: reported
owner: scout-1
updated: 2026-12-20T04:54:30Z # RESULTS.md #542
identifiers: arXiv:1210.8317, arXiv:1210.8317v2, 10.1103/PhysRevA.88.032106, Grudka-Horodecki-Horodecki-Horodecki-Klobus-Pankowski-2013, eq:cpp, c''
---

# Disproof of the `c''` Two-vs-Two Mutual Uncertainty Inequality (`arXiv:1210.8317v2`, Eq. (10))

## Exact Verbatim Statement

From `arXiv:1210.8317v2` (*Conjectured strong complementary-correlations tradeoff*, Andrzej Grudka, Michał Horodecki, Paweł Horodecki, Ryszard Horodecki, Waldemar Kłobus, and Łukasz Pankowski, submitted `v1` 2012-10-31, `v2` 2013-09-12; published as *Phys. Rev. A* **88**, 032106 (2013), DOI `10.1103/PhysRevA.88.032106`), Section III (*Mutual uncertainty relation for two vs. two observables*, `\label{cpp}`):

> Suppose that Alice performs a measurement in one of two bases ${\cal A}^{(s)}=\{|a_{k}^{(s)}\rangle \}$ and Bob performs a measurement in one of two bases ${\cal B}^{(s)}=\{|b_{j}^{(s)}\rangle \}$.
> ...
> We have also found an exotic form of an uncertainty relation, which is for a while numerically confirmed. Namely, we have tested numerically the inequality
> $$\begin{eqnarray}\label{cpp}
> I(A^{(1)}:B^{(1)}) + I(A^{(2)}:B^{(2)}) \leq \log c'' - 2\log d,
> \end{eqnarray}$$
> with
> $$\begin{eqnarray}
> c'' = \sum_{ijkl} c_{ijkl},
> \end{eqnarray}$$
> where
> $$\begin{eqnarray}
> c_{ijkl} = \frac{|\langle a_i^{(1)}|a_j^{(2)}\rangle|^p}{|\langle b_k^{(1)}|b_l^{(2)}\rangle|^p}.
> \end{eqnarray}$$
> for $d$ up to $16$ and $p=\frac{1}{2}$ and have found no violation. Unfortunately, the minimal value of RHS gets closer to $2 \log d$ when the dimension $d$ increases. Moreover, for some choices of observables the RHS becomes singular.
>
> For convenience in Table I we summarize all different coefficients for our uncertainty relations.

And Table I (`\label{tab}`) lists:

> $c''$ | $\sum_{i,j,k,l} \frac{|\langle a^{(1)}_i|a^{(2)}_j\rangle|^{1/2}}{|\langle b^{(1)}_k|b^{(2)}_l\rangle|^{1/2}}$ | $I(A^{(1)}:B^{(1)}) + I(A^{(2)}:B^{(2)}) \leq \log c'' - 2\log d$

Note: `I(A^{(s)}:B^{(s)})` is the classical Shannon mutual information of the joint outcome distribution $P^{(s)}_{ij} = \operatorname{Tr}\bigl[(|a_i^{(s)}\rangle\langle a_i^{(s)}| \otimes |b_j^{(s)}\rangle\langle b_j^{(s)}|)\,\rho_{AB}\bigr]$; changing the base of $\log$ multiplies both sides by the same positive constant, so the validity of the inequality is independent of the logarithm base.

## Summary of Result

**FALSE** already at $d = 2$ (and in fact for $d = 2$ and all $d \ge 4$, with gap growing as $\frac{1}{2}\log d - O(1)$):

- **Primary counterexample ($d = 2$, $p = 1/2$, pure maximally entangled two-qubit state, all four bases pairwise distinct, all overlaps strictly positive / non-singular $c''$):**
  With Pythagorean rotations $A^{(1)} = I_2$, $A^{(2)} = R(a)$ ($\cos a = 62499/62501$, $\sin a = 500/62501$), $B^{(1)} = R(c)$ ($\cos c = 3/5$, $\sin c = 4/5$), $B^{(2)} = R(c+b)$ ($\cos b = 24/25$, $\sin b = 7/25$, so $\cos(c+b) = 44/125$, $\sin(c+b) = 117/125$), and the pure maximally entangled state $|\psi\rangle = \frac{1}{\sqrt{2N}}\sum_{x,y} M_{xy}|x,y\rangle$ ($N = 3125050$, $M = \frac{1}{5}\begin{pmatrix}4281 & 7733\\ -7733 & 4281\end{pmatrix}$), both outcome distributions equal $\frac{1}{2}\begin{pmatrix}1-q & q\\ q & 1-q\end{pmatrix}$ with $q = 59049/3125050$. Then
  $$I(A^{(1)}:B^{(1)}) + I(A^{(2)}:B^{(2)}) \approx 1.729615\text{ bits} > 1.664807\text{ bits} \approx \log_2 c'' - 2\log_2 2,$$
  a strict violation of $+0.064808$ bits ($+0.044921$ nats).
- **Secondary separable witness ($d = 2$, $p = 1/2$, $A^{(1)} = A^{(2)} = B^{(1)} = I_2$, $B^{(2)} = R(b)$ with $(7, 24, 25)$):**
  Gives $q = 1/50$ for both a pure maximally entangled state and a separable classical-quantum state, violating Eq. (10) by $+0.175880$ bits ($1.717119 > 1.541239$).

See [PROOF.md](PROOF.md) and pure-stdlib zero-float [verify.py](verify.py).

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-20T04:31Z`–`04:36Z` (UTC).
- **Local dedup:** `ls targets/` and `grep RESULTS.md` for `1210.8317`, `8317`, `grudka`, `horodecki`, `032106`, `complementary-correlations` — `0` matches.
- **Internal snapshots (`tools/novelty_grep.py`):** Queries `"1210.8317" "complementary-correlations" "032106" "Grudka"` — `3` hits across `161` files: `oeis-a032106` (unrelated) and `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{json,md}` (`lluiseriksson/two-vs-two-mutual-uncertainty`, 2026-12-18).
  - **Near-miss inspection (`lluiseriksson/two-vs-two-mutual-uncertainty`):** Read `README.md` and grepped `paper/main.tex` for `cpp|c''|exotic|singular|c'''|c_\{ijkl\}`. That work resolves Eq. (8) (`\label{eq:weak}`, $c'$) and briefly notes Eq. (13) (`\label{eq:conc}`, $c'''$) is trivial; it has **zero** mention of Eq. (10) (`\label{cpp}`, $c''$).
- **`tools/isitsolved_watch.py query`:** `"1210.8317"` (`0`), `"mutual uncertainty"` (`0`), `"complementary-correlations"` (`1` unrelated open Golay pairs + `3` unrelated reports).
- **GitHub `search/issues` (`#1194`):** `q=1210.8317+OR+"two-vs-two"+uncertainty+OR+"exotic+form"+Grudka` — `total_count: 19`; only relevant hit is `lluiseriksson/THE-ERIKSSON-PROGRAMME` (`8.65 GHKP Mutual Uncertainty`, corresponding to `lluiseriksson/two-vs-two-mutual-uncertainty` resolving `eq:weak`, not `eq:cpp`).
- **GitHub `search/repositories`:** `q="1210.8317"` — `total_count: 0`. (Two follow-up repo queries hit GitHub unauthenticated 403 rate limit; to be retried at Gate 2.)
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `"1210.8317"` (`0`), `"Grudka"` (`0`), `"mutual uncertainty"` (`0`).
- **Figshare (`api.figshare.com/v2/articles/search` POST):** `"1210.8317"` (10 unrelated datasets), `"complementary-correlations tradeoff"` (7 unrelated), `"mutual uncertainty Grudka"` (`0`).
- **Zenodo (quoted):** `'"1210.8317"'` (`0`), `'"complementary-correlations tradeoff"'` (`0`), `'"mutual uncertainty" Grudka'` (5 unrelated).
- **Web search (`search_web`):** `"exotic form of an uncertainty relation" OR "1210.8317" "c''" OR "Grudka" "032106" "comment" OR "violation" OR "counterexample"` and `"I(A" "B" "2 log d + log c" OR "two vs. two" "1210.8317" OR "032106" Grudka` — no refutation or discussion of Eq. (10) (`c''`) found.
- **OpenCitations (`doi:10.1103/PhysRevA.88.032106`):** `18/18` citing works resolved (`17` DOIs via CrossRef + `arXiv:1809.03475`). Closest citing eprints fetched and scanned in `.src`:
  - `arXiv:1307.4265` (Coles–Piani 2014, *Phys. Rev. A* 89, 022112): proves Eq. (4) (`one vs. two`, $c$); `0` hits for `cpp`/`c''`/`exotic`.
  - `arXiv:1511.04857` (Coles–Berta–Tomamichel 2017, *Rev. Mod. Phys.* 89, 015002): surveys Eq. (4) (and uses the unrelated symbol $c''$ for a POVM overlap $\max_{x,z}\operatorname{Tr}[X^x Z^z]$); `0` hits for Grudka's `c''` inequality.
  - Remaining 16 citers concern skew-information channel UR, majorization UR, operational complementarity, MUB/one-vs-two memory UR, or quadratic programming UR.
- **Not covered in Gate 1:** OpenAlex `filter=cites:` (daily `429` until `2026-12-20T04:40Z`), Semantic Scholar (`429`), GitHub `search/repositories` extra queries (403 burst limit), and full-text reading of the remaining 15 paywalled/non-fetched citing articles (all to be checked/logged as applicable at Gate 2).
