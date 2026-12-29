---
source: "Nadia Heninger, E. M. Rains, and N. J. A. Sloane, On the Integrality of n-th Roots of Generating Functions, arXiv:math/0509316v4 [math.NT] (8 Apr 2006), J. Combin. Theory Ser. A 113 (2006), 1732–1745, Section 4 (Weight enumerators of codes), unnumbered conjecture / remark on Preparata codes, gzipped single-file .tex L731–741"
status: reported
reported_utc: 2026-12-29T10:29:28Z
owner: scout-5
updated: 2026-12-22T23:45:00Z
identifiers:
  - "arXiv:math/0509316v4"
  - "arXiv:math/0509316"
  - "doi:10.1016/j.jcta.2006.03.018"
---

# Target: Integrality of Roots of Preparata Code Weight Enumerators (`math/0509316`, L738–740)

## Source Metadata

- **Title:** *On the Integrality of $n$-th Roots of Generating Functions*
- **Authors:** Nadia Heninger, E. M. Rains, N. J. A. Sloane
- **arXiv:** `arXiv:math/0509316v4 [math.NT]` (cross-listed `math.CO`; v1 submitted 14 Sep 2005; v4 revised 8 Apr 2006)
- **Journal:** *Journal of Combinatorial Theory, Series A* 113 (2006), pp. 1732–1745 (`doi:10.1016/j.jcta.2006.03.018`)
- **arXiv-issued DOI:** `10.48550/arXiv.math/0509316`
- **Comments (arXiv abs):** `14 pages. V2: Sep 16 2005: typos corrected, added remarks, added new theorem (Theorem 6), modified a conjecture. V3: Sep 30 2005: Added theorem about theta series of Barnes-Wall lattices. V4: Apr 8 2006: Better title, stronger theorem about modular forms, many small improvements`
- **Age:** 21.3 years (from v1 Sep 2005; 20.7 years from v4 Apr 2006)
- **File / location:** gzipped single-file LaTeX source `tools/.arxiv_cache/eprint/math_0509316.src`, Section 4 (`\section{ Weight enumerators of codes }\label{SecCodes}`, L622), paragraph on Nordstrom–Robinson, Kerdock, and Preparata codes (L731–741), unnumbered open claim at L738–740.
- **Definitions (L131–136, L205–211, L258–269, L623–629):**
  - $\mathcal{R} := 1 + x\mathbb{Z}[[x]]$, and $\mathcal{P}_n := \{g^n \mid g \in \mathcal{R}\}$ for $n \ge 2$ (and trivially $\mathcal{P}_1 = \mathcal{R}$).
  - $\mu_n := n \prod_{p \mid n} p$; in particular, for $n = 2^a$ ($a \ge 1$), $\mu_{2^a} = 2^{a+1}$.
  - Theorem `\ref{ThTaylor}` (L265–269): For $f \in \mathcal{R}$, $f \in \mathcal{P}_n \iff f \pmod{\mu_n} \in \mathcal{P}_n$.
  - Hamming weight enumerator: $W_C(x) := \sum_{c \in C} x^{\mathrm{wt}(c)}$.

## Verbatim Statement (`math_0509316.src`, L731–741)

```latex
The Nordstrom-Robinson, Kerdock and Preparata codes
are closely related to Reed-Muller codes
(\cite{Hammons94}, \cite{LintK}, \cite{MS77}).
The weight enumerator of the Nordstrom-Robinson code
of length $16$ is in ${\cal{P}}_2$, and more generally so is that
of the Kerdock code of length $4^m$, $m \ge 2$
(this follows immediately from \cite[Fig. 15.7]{MS77}).
It appears, although we do not have a proof,
that the weight enumerator of the Preparata code
of length $4^m$ is in ${\cal{P}}_{2^{m-3}}$.
```

## Notes on Scope & Statement

- For $m = 2$, $4^2 = 16$, the extended Preparata code coincides with the Nordstrom–Robinson code (already stated in $\mathcal{P}_2$ at L734–735); the literal exponent $2^{m-3}$ equals $1/2$ at $m = 2$ and is an integer $\ge 1$ for $m \ge 3$ (and in $\mathcal{P}_n$ with $n \ge 2$ for $m \ge 4$).
- We prove the **stronger, exact, sharp** theorem for all integers $m \ge 2$:
  $$W_{P(2m)}(x) \equiv (1 + x^8)^{2^{2m-3}} \pmod{2^{2m-2}},$$
  whence $W_{P(2m)}(x) \in \mathcal{P}_{2^{2m-3}}$ (where $2^{2m-3} = 4^m / 8$) for all $m \ge 2$, and $W_{P(2m)}(x) \notin \mathcal{P}_{2^{2m-2}}$ for all $m \ge 2$ (in fact $v_2(n) \le 2m - 3$ whenever $W_{P(2m)}(x) \in \mathcal{P}_n$).
- Since $2^{m-3} \mid 2^{2m-3}$ for all $m \ge 3$, $W_{P(2m)}(x) \in \mathcal{P}_{2^{m-3}}$ follows immediately for all $m \ge 3$ (and for $m = 2$, the stronger result $W_{P(4)}(x) \in \mathcal{P}_2$ matches L734–735).

## Gate 1 Novelty Check Receipt (`2026-12-22T23:42Z`–`23:45Z`)

- `ls targets/`: `0` matches for `0509316`, `heninger`, `rains`, `sloane`.
- `tools/novelty_grep.py "0509316" "Heninger" "ConjBCH"`: `0` lines across `0/447` files; `novelty_grep.py "Preparata" "Sloane" "Rains"`: `0` matches on Preparata weight enumerator roots.
- `tools/isitsolved_watch.py query --no-fail`: `0` hits for `0509316`; `0` relevant hits for `Heninger`, `Rains`, `Sloane`, `Preparata`, `nth Roots of Generating Functions`.
- **CrossRef** (`On the integrality of nth roots of generating functions Heninger Rains Sloane`): `200`, DOI `10.1016/j.jcta.2006.03.018`, `12` citations.
- **DataCite** (`10.1016/j.jcta.2006.03.018`): `200`, `3` hits — ALL three (`10.5281/zenodo.25023463`, `25023925`, `25023464`, 2026) are *"Integral roots of extended primitive narrow-sense binary BCH weight enumerators"* (which settles `ConjBCH` at L744–752, **NOT** the Preparata code claim at L738–740). Separate query `Preparata weight enumerator integral root`: `200`, `0` hits.
- **Semantic Scholar** (`ARXIV:math/0509316`): `200`, `21/21` citers inspected (2006–2026, incl. Pomerat–Straub 2024 *Criteria for the integrality of nth roots of power series* and 2026 RM/Barnes-Wall papers): **0** hits on Preparata code weight enumerator roots.
- **OpenCitations v2** (`doi:10.1016/j.jcta.2006.03.018`): `200`, `10/10` citing DOIs resolved via CrossRef (2009–2023): **0** hits on Preparata codes.
- **OpenAlex single-work** (`doi:10.1016/j.jcta.2006.03.018`): `200`, `cited_by_count: 25` (no list cap error).
- **HAL** (`Heninger Rains Sloane BCH`): `200`, `0` hits.
- **arXiv API** (`au:Heninger+AND+Preparata`, `au:Sloane+AND+Preparata+AND+roots`, `au:Rains+AND+Preparata+AND+roots`): `200`, `0` hits each.
- **GitHub API** (`repositories`: `preparata weight enumerator`, `heninger rains sloane bch`): `200`, `0` hits each; `issues` (`heninger bch`): `200`, `0` hits.
- **Web search** (`"Preparata" "weight enumerator" "P_{2" OR "Heninger" OR "2^{m-3}" OR "nth root"`): returned only `arXiv:math/0509316` itself and general $\mathbb{Z}_4$-linearity background; no proof of L738–740 found.

**Verdict:** Settled completely by an elementary, self-contained proof (`PROOF.md`) establishing the stronger exact result $W_{P(2m)}(x) \in \mathcal{P}_{2^{2m-3}} \setminus \mathcal{P}_{2^{2m-2}}$ for all $m \ge 2$ (hence $\in \mathcal{P}_{2^{m-3}}$ for all $m \ge 3$).
