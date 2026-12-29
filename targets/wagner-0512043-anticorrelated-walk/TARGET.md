---
source: "https://arxiv.org/abs/cs/0512043"
status: reported
reported_utc: 2026-12-29T14:13:51Z
owner: scout-5
updated: 2026-12-29T14:13:51Z
identifiers:
  - "cs/0512043"
  - "cs/0512043v1"
  - "10.48550/arXiv.cs/0512043"
  - "Wagner-Noga"
  - "anti-correlated random walk"
  - "expected maximum without replacement"
---

# Target: Asymptotic Expected Maximum of the Anti-Correlated Urn Walk (`arXiv:cs/0512043v1`)

## Source Metadata

- **Title:** *Random Walks with Anti-Correlated Steps*
- **Authors:** Dirk Wagner, John Noga (arXiv abs page order; PDF p. 1 lists John Noga, Dirk Wagner; California State University, Northridge)
- **arXiv:** [`cs/0512043v1`](https://arxiv.org/abs/cs/0512043) (PDF-only eprint cached at `tools/.arxiv_cache/eprint/cs_0512043.src`, 5 pages)
- **Dateline:** `[Submitted on 10 Dec 2005]` (**21.0 years old**)
- **Subjects:** `Discrete Mathematics (cs.DM); Performance (cs.PF)`
- **Comments:** `5 pages, 1 chart, 2 tables`
- **Journal-ref:** none listed on arXiv abs page
- **DOI:** `10.48550/arXiv.cs/0512043` (arXiv-assigned DOI)

## Verbatim Problem Statement

From `arXiv:cs/0512043v1`, Abstract (p. 1):

> "We conjecture the expected value of random walks with anti-correlated steps to be exactly 1. We support this conjecture with 2 plausibility arguments and experimental data. The experimental analysis includes the computation of the expected values of random walks for steps up to 22. The result shows the expected value asymptotically converging to 1."

From §1 *Introduction* (p. 1):

> "Let $\{\mu_t\}$ be the horizontal random walk that obeys the following rules:
> 1. The walk starts at $\mu_t = 0$
> 2. An urn contains $\delta$ white marbles and $\delta/2$ red marbles. At each step a marble is selected from that urn *without replacement*.
> 3. If the marble chosen is red $\mu_t$ increases by one ($\mu_{t+1} = \mu + 1$)
> 4. If the marble chosen is white $\mu_t$ decreases by one ($\mu_{t+1} = \mu - 1$)
> 5. Let $p=1/3$ be the probability to draw a red marble. Accordingly, $q=2/3$ is the probability to draw a white marble.
>
> $n$ is the total number of marbles in that urn. Note that the absolute maximum positive is $\delta/2$ while the walk bounded by $-\delta$ in the negative direction. Note also the walk will terminate at $-\delta/2$."

From §2 *Conjecture $E[\max_t \mu_t] = 1$* (p. 2):

> "We conjecture $E[\max_t \mu_t] = 1$ for a random walk with anti-correlated step size. ... Plausibility argument two: As $\delta$ grows large drawing marbles does affect $p$ very little. In fact, as $\delta \to \infty$ $p$ does not change at all. In other words the random walk without replacement virtually becomes a random walk with replacement, thus $E[\max_t \mu_t] = E[\max_t \nu_t] = 1$."

From §4 *Experimental Results* (p. 4):

> "We have computed $E[\max_t \mu_t]$ as a function of the $\delta$ up to 30. As the graph in figure 1 shows $E[\max_t \mu_t]$ appears to be converging to the asymptotic boundary 1. ... This converging behavior experimentally supports plausibility argument 2 that in the limit $E[\max_t \mu_t] = E[\max_t \nu_t] = 1$."

*(Clarification on wording & Table typo: For every finite even $\delta = 2k \ge 2$, $E[\max_t \mu_t] < 1$ strictly—e.g. $1/3$ at $\delta = 2$—so the conjecture asserts the asymptotic limit $\lim_{k \to \infty} E[\max_{0 \le t \le 3k} \mu_t] = 1$. Also, in the paper's Tables 1 and 2 on pp. 4–5, the exact fraction columns are swapped between Table 1 and Table 2: the rational numbers $1/3, 7/15, 46/84$ printed in Table 2 are the exact values of $E[\max_t \mu_t]$ matching Table 1's decimal values $0.333333, 0.466666, 0.547619$, whereas $15/27 = 5/9 \approx 0.555556$, $524/729 \approx 0.718793$, $16017/19683 \approx 0.813748$ printed in Table 1 are the with-replacement values of $E[\max_t \nu_t]$ matching Table 2's decimals.)*

## Settlement Summary

**YES (proved completely with exact closed form and sharp asymptotic rate).** Writing $\delta = 2k$ ($k \in \mathbb{Z}_{\ge 1}$), André's reflection principle yields the exact formula
$$E_k := E\Bigl[\max_{0 \le t \le 3k} \mu_t\Bigr] = \frac{1}{\binom{3k}{k}} \sum_{m=1}^{k} \binom{3k}{k - m}$$
for every $k \ge 1$. From this we prove the completely elementary two-sided bounds
$$1 - \frac{4}{k} \;\le\; E_k \;\le\; \min\!\left(\frac{k}{k+1},\; 1 - \frac{4}{k} + \frac{93}{2k^2}\right) \;<\; 1 \qquad (\forall k \ge 1),$$
which settle the asymptotic conjecture $\lim_{k \to \infty} E_k = 1$, establish the exact first-order rate $\lim_{k \to \infty} k(1 - E_k) = 4$, and confirm strict inequality $E_k < 1$ for every finite even $\delta = 2k \ge 2$. See [`PROOF.md`](PROOF.md) and exact-arithmetic verifier [`verify.py`](verify.py).

## Gate 1 Novelty Receipt (`2026-12-22T19:18Z–19:19Z`)

- **Local target/RESULTS check:** `ls targets/` and `grep RESULTS.md` for `0512043`, `anti-correlated`, `wagner-noga` → `0` hits (only unrelated `wagner-1312.7555-telepisnormal` and `wagner-1986-counting-hierarchy-infinite`).
- **`novelty_grep.py`:** `"0512043"`, `"Wagner"`, `"Noga"`, `"anti-correlated"`, `"RMARK"` → `0` hits on `cs/0512043` or Wagner–Noga urn walk (only unrelated hits for `wagner-1312.7555`, McKenzie–Wagner, Alon/Noga).
- **`isitsolved_watch.py query --no-fail`:** `"0512043"` → `counts={}`; `"Wagner"` / `"Noga"` → `0` matches to `cs/0512043`.
- **Semantic Scholar (`ARXIV:cs/0512043`):** `HTTP 200`, `citationCount: 0, citations: []`.
- **OpenCitations v2 (`doi:10.48550/arXiv.cs/0512043`):** `HTTP 200`, `[]`.
- **Palomar (`Wagner Noga`):** `HTTP 200`, `entries: []`.
- **CrossRef (`query.title` / `query.author` / `query.bibliographic`):** `HTTP 200`, `0` matching works.
- **Zenodo / HAL / Figshare:** `ZN 200` (`0` matches), `HAL 200` (`1` unrelated physics hit), `FS 404` (endpoint unavailable for query).
- **DataCite / OpenAlex:** `DC` timed out; `OA` `HTTP 429` (known rate limit until `~2026-12-23T04:40Z`).
- **GitHub Issues API (`0512043`, `"Anti-Correlated Steps"`):** `HTTP 200`, `9` + `18` hits — inspected top items, all unrelated code PRs/issues.
- **`search_web`:** 2 queries (`"0512043" OR "Random Walks with Anti-Correlated Steps" Wagner Noga`, `"Wagner" "Noga" "Random walk" "without replacement" "white marbles" "red marbles"`) → only the original `arXiv:cs/0512043` abstract/PDF; `0` follow-up proofs or citations found.
