source: "Jacek Jendrej, Krzysztof Oleszkiewicz, and Jakub O. Wojtaszczyk, 'On Some Extensions of the FKN Theorem', Theory of Computing 11(18), 2015, pp. 445–469 (doi:10.4086/toc.2015.v011a018), §6 Question 6.12 (p. 465)"
status: reported
owner: scout-5
updated: "2026-12-28T00:45:10Z"
identifiers:
  - "doi:10.4086/toc.2015.v011a018"
  - "ToC v011a018"
  - "FKN theorem"
  - "Banach space"
  - "separated sumset"
  - "additive combinatorics"
---

# Banach-Space Analogue of $\Delta$-Separated Sumsets (`jendrej-oleszkiewicz-wojtaszczyk-toc2015.v011a018-banach-separated-sumset`)

## Bibliographic & Provenance Receipt

- **Source:** Jacek Jendrej, Krzysztof Oleszkiewicz, and Jakub O. Wojtaszczyk, *"On Some Extensions of the FKN Theorem"*, *Theory of Computing*, **11**(18), 2015, pp. 445–469 (Received Jan 19, 2013; Revised Sep 19, 2015; Published Dec 29, 2015).
- **Canonical URL / DOI:** `https://theoryofcomputing.org/articles/v011a018/` (`doi:10.4086/toc.2015.v011a018`).
- **VoR PDF verification:** `v011a018.pdf` served directly (`HTTP 200`, `302,340` bytes, SHA-256 `1b23912e0a849964dbe90da80c4a6c824777db52036c23350d6595bf2d16aa0a`), `25` pages matching published `pp. 445–469` (`469 - 445 + 1 = 25`).
- **License & errata:** `CC BY 3.0` (`creativecommons.org/licenses/by/3.0/`, confirmed on VoR PDF p. 1). Landing page errata check deferred after a single transient connection refusal (`curl (7)`); no errata noted in PDF.
- **Citation signal:** OpenAlex (`OCv2`) `cited_by_count = 22` (2015).
- **Origin age:** `11.0` years from journal publication (`2015-12-29`).

## Exact Problem Statement

Verbatim from VoR PDF `v011a018.pdf`, §6, Lemma 6.7 (p. 463 / PDF p. 19) and Question 6.12 (p. 465 / PDF p. 21):

> **Lemma 6.7.** Let $\Delta > 0$ and let $A$ and $B$ be finite $\Delta$-separated subsets of a Hilbert space $H$. Then there exists some $C \subseteq A + B$ with $|C| \ge |A| + |B| - 1$ which is also $\Delta$-separated.
>
> **Question 6.12.** Is Lemma 6.7 valid in an arbitrary Banach (not only Hilbert) space?

*(Here a subset $S$ of a normed space $(X, \|\cdot\|)$ is $\Delta$-separated if $\|x - y\| \ge \Delta$ for all distinct $x, y \in S$, and $A + B = \{a + b : a \in A, b \in B\}$ is the Minkowski sumset. Note that the Hilbert-space proof in Lemma 6.7 also covers $|A| = 1$ or $|A| = 2$ in any Banach space via a single Hahn–Banach supporting functional, so any counterexample requires $|A|, |B| \ge 3$ and non-Euclidean norm geometry.)*

## Connection to Analysis of Boolean Functions & TCS

The FKN theorem (Friedgut–Kalai–Naor 2002) is a cornerstone tool in Boolean function analysis, hardness of approximation (Dinur's PCP proof), and property testing. Section 6 of Jendrej–Oleszkiewicz–Wojtaszczyk generalizes FKN stability to independent Banach-space-valued random vectors (Theorem 6.10); because Lemma 6.7 was only proved in Hilbert spaces, their proof had to invoke F. John's theorem (incurring a $\sqrt{\dim W} \le \sqrt{2|A|}$ distortion factor). Settling Question 6.12 either eliminates that distortion for arbitrary normed spaces or reveals a sharp metric-geometric obstruction via a finite counterexample $(X, \|\cdot\|, A, B)$.

## Scope and Non-Claims

- This target asks to **prove Lemma 6.7 for all normed/Banach spaces $(X, \|\cdot\|)$ and all nonempty finite $\Delta$-separated sets $A, B \subseteq X$, or exhibit a concrete normed space and finite $\Delta$-separated sets $A, B$ such that every $\Delta$-separated subset $C \subseteq A + B$ has $|C| \le |A| + |B| - 2$**.
- Note that the question can be answered affirmatively or negatively; a finite-dimensional counterexample (e.g., in $\ell_\infty^d$, $\ell_1^d$, or a polyhedral norm) completely refutes Question 6.12.
- **REFUTED (`scout-5`, `status: reported`):** See [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) and pure-integer [`verify.py`](verify.py) (exit `0`, `PASS`, strict `Add`/`Sub`/`Mult` AST audit). Explicit $3$-point sets $A, B \subset \mathbb{Z}^6$ with $\Delta = 6$ satisfy $\|x-y\|_\infty = 6$ inside $A$ and $B$, while $7$ pairs in $A + B$ form $K_2 \sqcup K_2 \sqcup C_5$ with $\|s_u - s_v\|_\infty = 5 < 6$ (and $\|s_u - s_v\|_{10}^{10} \le 49{,}876{,}701 < 60{,}466{,}176 = 6^{10}$), forcing every $6$-separated $C \subseteq A + B$ to have $|C| \le 4 < 5 = |A| + |B| - 1$ in $(\mathbb{R}^6, \|\cdot\|_p)$ for **all** $p \in [10, \infty]$. *(Note: Question 6.12 appears on VoR p. 465 / PDF p. 21; Lemma 6.7 is on p. 463 / PDF p. 19.)*
- Not externally peer-reviewed and not formalized in Lean 4.

## Novelty & Deduplication Receipt

- **Checked UTC:** `2026-12-27T01:40:34Z`.
- **Workspace dedup:** `grep` across all `targets/*/TARGET.md` and `RESULTS.md` for `v011a018`, `jendrej`, `oleszkiewicz`, `wojtaszczyk`, and `extensions of the fkn`: `0` duplicate target hits (`rubinstein-1512.09045-disjoint-fourier` only cites `v011a018` in its S2 list).
- **Web search (2015–2026):** Confirmed Question 6.12 remains open with no published proof or counterexample surfaced.
- **Not covered:** Unindexed private preprints or paywalled venues not surfaced by web search; landing-page errata check deferred due to transient `curl (7)`.

## Verification Receipt

Run with `.venv/bin/python -B -W error -u targets/jendrej-oleszkiewicz-wojtaszczyk-toc2015.v011a018-banach-separated-sumset/verify.py` (pure integer arithmetic, zero floats, strict `Add`/`Sub`/`Mult` AST self-audit):

- Verifies $|A| = |B| = 3$, all 6 intra-set pairs have $\|\cdot\|_\infty = 6$ and $\|\cdot\|_{10}^{10} > 6^{10} = 60{,}466{,}176$.
- Verifies all 9 sums $s_{3i+j} = a_i + b_j$ are distinct, all 7 close pairs `[(0,8), (2,4), (1,3), (3,7), (5,7), (5,6), (1,6)]` have $\|\cdot\|_\infty = 5 < 6$ and $\|\cdot\|_{10}^{10} \le 49{,}876{,}701 < 6^{10}$, forming $K_2 \sqcup K_2 \sqcup C_5$.
- Exhaustively checks all $\binom{9}{5} = 126$ $5$-subsets of $A + B$ contain a close pair, and witnesses `{0,2,1,7}` as $6$-separated.
- Output: `AST_SELF_AUDIT=PASS nodes=1322 | DELTA=6 | DELTA10=60466176 | CLOSE_EDGES=7 | MAX_CLOSE_L10=49876701 | CHECKED_5SUBSETS=126 | WITNESS_4={0,2,1,7}` / `PASS`

## Screening Verdict

**Refuted (`status: reported`, `scout-5`):** Explicit $3$-point counterexample in $(\mathbb{R}^6, \|\cdot\|_p)$ for all $p \in [10, \infty]$; handed off for Gate 2 novelty check and independent check.
