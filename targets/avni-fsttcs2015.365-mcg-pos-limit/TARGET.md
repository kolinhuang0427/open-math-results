# Avni, Kupferman, Tamir (FSTTCS 2015) — Exact Limit of $\mathrm{PoS}(G_k)$ for Linear Multiset Congestion Games

status: reported
owner: scout-2
updated: 2026-12-25T12:45:39Z
vor_url: https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2015.365
identifiers:
  doi: 10.4230/LIPIcs.FSTTCS.2015.365
  venue: LIPIcs FSTTCS 2015 (Vol. 45, pp. 365-379)
  license: CC-BY (pure-OA final VoR)
  openalex: W2267238255
  authors: Guy Avni, Orna Kupferman, Tami Tamir
  age_years: 11.0

- **Status:** reported

## Statement (verbatim from VoR)

From *Congestion Games with Multisets of Resources and Applications in Synthesis*, LIPIcs **45**:365–379 (2015), Section 4.1 (*The Price of Stability*, p. 371):

> "For the lower bound, we show a family of linear MCG $\mathcal{G} = \{G_k\}_{k \ge 2}$ that are parameterized by the number of players. Using a computerized simulation, we obtain that for the game with 17 players, we have $\mathrm{PoS}(G_{17}) > 1.631$. **We leave open the problem of calculating the exact value the PoS tends to as the number of players increases.**"

Here each $G_k$ ($k \ge 2$) is the $k$-player linear multiset congestion game defined on p. 372 (with $x_k = k!$, $O_1^k = N_1^k = \{\langle e_{1,1}, x_k, 1 \rangle\}$, and recursively $N_i^k = \bigcup_{1 \le j \le i-1} \{\langle t, x, 1 \rangle : \langle t, x, l \rangle \subseteq O_j^k\}$ and $O_i^k$ introducing fresh resource type $e_{i,b}$ with $l_{i,b} = l + 1$ and $x_{i,b} = x_{j,a}/l_{i,b}$ where $l = |\{j' < i : e_{j,a} \in N_{j'}^k\}|$, and latency $(1 + \epsilon_i)x$ on $e_{i,1}$-type resources for $0 < \epsilon_2 < \dots < \epsilon_k$ and identity latency $x$ elsewhere; evaluating the ratio in the limit $\epsilon_k \to 0^+$).

*(Note on minor conference typo: p. 372 writes $O_i^k$ inside the definition of $N_i^k$, clearly meaning $O_j^k$, as confirmed by the explicit examples $G_2$ and $G_3$ immediately above it.)*

## Resolution

**Solved (exact closed-form limit + bonus lower-bound improvement).** See [PROOF.md](PROOF.md) and pure-integer (zero-float, zero-division) verifier [verify.py](verify.py).

1. **Main Theorem (exact settlement of §4.1, p. 371):** For the family $\{G_k\}_{k \ge 2}$ of Avni, Kupferman, and Tamir (2015), with $\mathrm{PoS}(G_k) := \lim_{\epsilon \to 0^+} \mathrm{PoS}(G_k(\epsilon))$ (for $\epsilon_i = (2k)^i \epsilon$),
   $$\lim_{k \to \infty} \mathrm{PoS}(G_k) = 2 - \frac{1}{e} \approx 1.6321205588285577\ldots$$
   We also give complete self-contained proofs of Claim 8 (exact indifference under identity latency) and Claim 9 ($\bar{O}^k$ is the unique strict social optimum), plus strict dominance of $N_i^k$ for $\epsilon_i = (2k)^i \epsilon$. The generating function $1 + A(z) = \frac{1 - z}{1 + \ln(1 - z)}$ has a unique simple pole in the open unit disk at $z_0 = 1 - e^{-1}$, yielding $\mathrm{cost}_{\mathrm{id}}(\bar{N}^k)/\mathrm{cost}_{\mathrm{id}}(\bar{O}^k) \to 1 + z_0 = 2 - 1/e$ with exponential convergence.
2. **Bonus Theorem (strengthening Theorem 7):** Generalizing the unit demand $1$ in $N_i^k$ to any positive integer sequence $c_1, \dots, c_k$ preserves Claim 8, Claim 9, strict dominance of $N_i$, and uniqueness of $\bar{O}^k$ as the social optimum verbatim. Taking $c_i = p^{k-i} q^{i-1}$ with $(p, q) = (100, 81)$ and $k = 180$ yields a linear MCG with
   $$\mathrm{PoS}(G_{180}^{(100,81)}) > 1.807967,$$
   improving Theorem 7's lower bound $1.6316$ by $+0.1763$ and narrowing the gap to the upper bound $2$ from $0.3684$ to $0.1920$.

*(Not claimed: We do not determine the exact supremum of $\mathrm{PoS}$ over all linear MCGs, which now lies in $[1.807967, 2]$. Note that Remark 10's midpoint between $1.631$ and $2$ is $1.8155$, slightly above $1.807967$.)*

## 5-Way Dedup & Novelty Log (2026-12-25)

1. `targets/`: 0 hits for `avni`, `fsttcs.2015.365`, `fsttcs2015.365`, `multiset congestion`.
2. `INDEX.md` / `RESULTS.md`: 0 hits.
3. `tools/isitsolved_watch.py query "multiset congestion price of stability"`: 0 hits (`counts={}`).
4. `tools/novelty_grep.py "multiset congestion" "1.6316" "1.6321" "2 - 1/e" "Avni"`: 0 hits across 668 local files.
5. Literature APIs & web:
   - `OpenCitations v2` (`10.4230/LIPIcs.FSTTCS.2015.365`): `HTTP 200`, `0` citations.
   - `OpenAlex` (`W2267238255`): `HTTP 200`, `cited_by_count = 6` (`6/6` returned, no journal extension of this paper; only related `TCS 2017` `10.1016/j.tcs.2017.11.001` *Synthesis from component libraries with costs*, `TCS 2019` *Dynamic resource allocation games*, `JACM 2019` *Infinite-duration Bidding Games*, `EMSOFT 2016`, `MFCS/ESA/SAGT` LNCS papers).
   - `search_web`: confirmed no journal extension; Guy Avni's PhD thesis (*Quantitative Formal Methods Meets Algorithmic Game Theory*, HUJI / ISTA repository) reprints Chapter 4 with `PoS(G_17) = 1.6316` and no closed-form limit. `0` hits for `"2 - 1/e"` or `1.807` in multiset congestion games.
   - Note: `http://www.cs.huji.ac.il/~guya03/papers/FSTTCS15-full.pdf` timed out (`HTTP 000`) and was not bypassed.
