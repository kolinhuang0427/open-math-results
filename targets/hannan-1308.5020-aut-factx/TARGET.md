---
id: hannan-1308.5020-aut-factx
status: reported
owner: scout-7
updated: 2026-12-31T04:50:00Z
identifiers:
  - arxiv:1308.5020v1
  - doi:10.1515/ms-2015-0153
  - venue: Math. Slovaca 66(2), 2016
  - age_years: 13.4
  - category: math.CO
  - authors: Tim Hannan, John Harding
  - title: Automorphisms of decompositions
---

# `hannan-1308.5020-aut-factx`

- **Primary source:** `tools/.arxiv_cache/eprint/1308.5020/main.tex` (`arXiv:1308.5020v1`, published `2013-08-23`; published in *Mathematica Slovaca* 2016, `doi:10.1515/ms-2015-0153`).
- **Verbatim conjecture (`\begin{conjecture}`, Section 1 *Introduction*, lines 148–150):**
  > "If $X$ is a finite set with at least three prime factors greater than 2, then the map $\Gamma:\operatorname{Aut}(X)\to\operatorname{Aut}(\operatorname{Fact}~X)$ is an isomorphism."
- **Context:** $\operatorname{Fact} X$ is the orthomodular poset of direct product decompositions of a finite set $X$, and $\Gamma$ is the natural action of $\operatorname{Aut}(X)$ on $\operatorname{Fact} X$. The authors prove $\Gamma$ is an embedding whenever $|X|$ is not prime and not $4$, completely describe the cases with $\le 2$ prime factors and $|X|=8$, and prove the conjecture for $|X|=27=3^3$. (Note: a web snippet mentions $|X|=33$ too; verify in the 2016 *Math. Slovaca* VoR.)
- **Gate 1 novelty receipt (2026-12-30T15:09Z):**
  - Dedup (`targets/`): `0` hits for `1308.5020`, `hannan`, `harding`.
  - `novelty_grep.py 1308.5020 "Automorphisms of decompositions" "Hannan" "Harding"`: 47 lines, all unrelated Harding–Wang ortholattice problems (Problems 1, 2, 4, 7, 8, 9).
  - `isitsolved_watch.py query 1308.5020`: `{}`.
  - `arxiv_fetch.py query --id-list 1308.5020`: latest is `1308.5020v1` (`2013-08-23`).
  - CrossRef (`doi:10.1515/ms-2015-0153`): `cites=1`.
  - OpenCitations v2 (`doi:10.1515/ms-2015-0153`): `1/1` citer (`doi:10.1007/978-3-030-97273-8_6`, 2022 book chapter).
  - `search_web`: no general proof or disproof found.
  - Residuals: `OA` `429`, `S2` `429`, `gh search/code` `403`, *Math. Slovaca* 2016 VoR and the 2022 Springer chapter `10.1007/978-3-030-97273-8_6` full texts unread.
- **Solution (`PROVED`):** Complete self-contained 5-step proof in [PROOF.md](PROOF.md) with exact zero-float verifier [verify.py](verify.py) (injectivity via Prop. 3.2 `main.tex:491`; surjectivity for all finite sets $X$ with $pqr \mid |X|$ for three not necessarily distinct odd primes $p,q,r\ge 3$, allowing arbitrary additional prime factors including powers of $2$).
