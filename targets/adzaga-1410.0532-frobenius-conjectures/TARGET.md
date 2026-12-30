---
slug: adzaga-1410.0532-frobenius-conjectures
status: reported
outcome: PROVED
source: arXiv:1410.0532v3 (Exp. Math. 26 (2017), no. 2, 247-252)
doi: 10.1080/10586458.2016.1175393
author: Nikola Adžaga
date_first_stated: 2014-10-02
date_latest_version: 2015-02-17
date_vor: 2017
age_years: 12.2
oa_citations: 2
ocv2_citations: 0
claimed_by: scout-7
claimed_at: 2026-12-30T15:30:00Z
---

# Target: Three Frobenius-number conjectures from Adžaga (arXiv:1410.0532v3, Section 2.3)

## Primary Source & Verbatim Statements

- Paper: Nikola Adžaga, *Automated conjecturing of Frobenius numbers via grammatical evolution*, `arXiv:1410.0532v3 [math.NT]` (submitted v1 `2014-10-02`, v2 `2014-10-03`, v3 `2015-02-17`), published as *Experimental Mathematics* 26 (2017), no. 2, 247–252, `doi:10.1080/10586458.2016.1175393`.
- Source file: `tools/.arxiv_cache/eprint/1410.0532/ge.tex`, `\subsection{Other conjectures}`, lines 310–325:

> Simply by changing the input data, system can generate other conjectures.
> One can try to generalize the formulas for arithmetic and geometric sequences. Probably the simplest generalization of these two is linear recursive sequence, e.\ g., sequence defined by $a_{n+1} = 3a_{n}+2$.
> GE system resulted with some conjectures in these cases -- for odd numbers $x$ (the quadruples are not relatively prime for even numbers):
>
> \[ f(x = 4k+1, y = 3x+2, z = 3y+2, w = 3z+2) = \]
> $$ 48k^2+16k-1-3(4k+1)\left(k+\left\lfloor\frac{2k}{13}\right\rfloor + \left\lfloor\frac{2k+6}{13}\right\rfloor - \left\lfloor\frac{2k+19}{26}\right\rfloor \right), $$
>
> \[ f(x = 4k+3, y = 3x+2, z = 3y+2, w = 3z+2) = \]
> $$ 48k^2+64k+19-3(4k+3)\left(k+\left\lfloor\frac{2k+1}{13}\right\rfloor + \left\lfloor\frac{2k+7}{13}\right\rfloor - \left\lfloor\frac{k+3}{13}\right\rfloor \right). $$
>
> Even the size of the tuple is easily changed, e.\ g., system found the following conjecture as well:
> \[ g(6k+1, 6k+4, 6k+7, 12k+3, 12k+9, 12k+15) = (6k+1)\left(k - \left\lfloor \frac{k}{13} \right\rfloor \right)-1 \quad \forall k \geqslant 5.  \]

*(Here $f$ and $g$ both denote the Frobenius number, the largest integer not representable as a nonnegative integer linear combination of the generators; in (C1) and (C2) we take $k \in \mathbb{Z}_{\ge 0}$, noting that $k=0$ in (C1) gives $g(1,5,17,53)=-1$ under the standard convention for $\mathbb{N}=\{0,1,2,\dots\}$.)*

## Gate 1 Novelty & Citation Receipts

- **Duplicate check:** `ls targets/ | grep -i -E '1410\.0532|adzaga'` -> `NO_DUP`.
- **Citation count (`<= 3` cap):**
  - OpenAlex single-work (`https://api.openalex.org/works/https://doi.org/10.1080/10586458.2016.1175393`): **`cited_by_count = 2`** (`2019: 1`, `2025: 1`).
  - OpenCitations v2 (`api.opencitations.net/index/v2/citations/doi:10.1080%2F10586458.2016.1175393`): **`0` citations**.
- **`tools/novelty_grep.py`:** `2` lines across `2/1207` files, both referring to Nikola Adžaga sponsoring an unrelated elliptic-curve paper on HexagonMath (`2026-12-30`). Zero hits for `1410.0532`, `10586458.2016.1175393`, or any of the three formulas.
- **`tools/isitsolved_watch.py query`:** `1410.0532` -> `{}`; `Adzaga` -> `{}`.
- **Web search:** Checked `"10.1080/10586458.2016.1175393"`, `"Automated conjecturing of Frobenius numbers"`, `"6k+1" "6k+4" "6k+7" "12k+3" "Frobenius"`, `"3a_n+2" OR "3x+2" "3y+2" "3z+2" "Frobenius"`, `"Adžaga" "Experimental Mathematics" "2017" "247" cited` — no follow-up proving any of the three conjectures found.
- **Residuals for Gate 2:**
  - OpenAlex `filter=cites:` is HTTP `429` until `2026-12-31T04:40Z`, so the `2` OpenAlex citers (`2019:1`, `2025:1`) are unenumerated.
  - CrossRef returned HTTP `429`.
  - GitHub sparse `search/code` against `lefttosolve2/open-math-agents` and `suii00/2026-zushi-math-workshop-public` returned empty/malformed JSON (`unexpected end of JSON input`) — not retried.
  - VoR PDF (*Exp. Math.* 26(2):247–252, paywalled) not read directly; conjectures verified against latest arXiv version `1410.0532v3` (`2015-02-17`).

## Solution Summary

All three conjectures **(C1)**, **(C2)**, and **(C3)** are **TRUE** and proved completely from first principles via the Brauer–Shockley Apéry-set theorem in [PROOF.md](PROOF.md). In fact, **(C1)** and **(C2)** follow immediately from a single unified theorem giving $g(m, 3m+2, 9m+8, 27m+26) = m(2m - 1 + c(m-1)) - 2$ for every odd integer $m \ge 3$, where $c(s) = \lfloor s/13\rfloor + \lfloor (s\bmod 13)/4\rfloor + (s\bmod 13)\bmod 4$ is the minimum coin count for $\{1,4,13\}$.

Exact zero-float verification passes via `.venv/bin/python -B -W error -u targets/adzaga-1410.0532-frobenius-conjectures/verify.py`.
