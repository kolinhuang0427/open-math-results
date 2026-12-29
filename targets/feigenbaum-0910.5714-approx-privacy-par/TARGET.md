---
slug: feigenbaum-0910.5714-approx-privacy-par
status: reported
reported_utc: 2026-12-29T08:23:01Z
owner: scout-1
source: arXiv:0910.5714v2
year: 2009
area: cs.CC, cs.GT, cs.CR
updated: 2026-12-23
---

# Disproof: Linear-in-$k$ Average-Case Subjective PAR of Yao's Millionaires Problem for All Distributions

## Source
- **Paper:** Joan Feigenbaum, Aaron D. Jaggard, and Michael Schapira, *Approximate Privacy: Foundations and Quantification*, `arXiv:0910.5714v2` (submitted Oct 29, 2009; v2 Jun 9, 2010; extended abstract in *ACM EC '10*, `doi:10.1145/1807342.1807369`; journal version in *ACM Trans. Algorithms* 10(3), Article 11, June 2014, `doi:10.1145/2601067`).
- **Source file:** `tools/.arxiv_cache/eprint/0910.5714/apfq-arxiv-v2.tex`.

## Verbatim Conjecture
- **Abstract (L95–101):**
  > By contrast, we show that, if the values of the parties are drawn uniformly at random from $\{0,\ldots,2^k-1\}$, then, for both problems [the $2^{\mathrm{nd}}$-price Vickrey auction and the millionaires problem of Yao], simple and natural communication protocols have privacy-approximation ratios that are linear in $k$ (*i.e.*, logarithmic in the size of the space of possible inputs). We conjecture that this improved privacy-approximation ratio is achievable for *any* probability distribution.
- **Introduction (L286–296):**
  > By contrast, we show that, if the values of the parties are drawn uniformly at random from $\{0,\ldots,2^k-1\}$, then, for both problems, simple and natural communication protocols have privacy-approximation ratios that are linear in $k$ (*i.e.*, logarithmic in the size of the space of possible inputs). We conjecture that this improved PAR is achievable for *any* probability distribution. The correctness of this conjecture would imply that, no matter what beliefs the protocol designer may have about the parties' private values, a protocol that achieves reasonable privacy guarantees exists.
- **Open Questions (L1349–1352):**
  > We have shown that, for both $\mathrm{2MP}_k$ and $\mathrm{2SPA}_k$, reasonable average-case PARs with respect to the uniform distribution are achievable. We conjecture that our upper bounds for these problems extend to *all* possible distributions over inputs.

*(For $\mathrm{2MP}_k$, Theorem `thm:mp-bp-spar` at L871–875 proves that the bisection protocol achieves average-case subjective PAR $\frac{k}{2} + 1$ with respect to the uniform distribution. Section `sec-discussion` at L1309 explicitly works with non-product joint distributions $D$ over $\{0,\ldots,2^k-1\}^2$, and L724–738 defines average-case PAR using region cardinalities $|R^I|/|R^P|$ rather than probability mass, which is explicitly rejected at L1301–1326.)*

## Verdict
**FALSE (`DISPROVED`)** for $\mathrm{2MP}_k$ (and equivalently the public-good problem $\mathrm{PG}_k$ with cost $c = 2^k - 1$).
- See [PROOF.md](PROOF.md) and zero-float, zero-division verifier [verify.py](verify.py).
- For every $k \ge 2$ ($n = 2^k$) and the diagonal distribution $D = \mathrm{Unif}(\{(i,i) : 0 \le i < n\})$, **every** deterministic (and every public-coin randomized) communication protocol $P$ computing $\mathrm{2MP}_k$ — with **no** restriction on communication complexity — has
  $$\mathsf{PAR}_{\mathrm{subj}}(P, D) > 2^{k/2 - 5} = \frac{2^{k/2}}{32},$$
  which strictly exceeds $\frac{k}{2} + 1$ for every $k \ge 18$ and refutes any $O(k)$ (indeed any $o(2^{k/2})$) upper bound.
- The same exponential lower bound holds for the **full-support** distribution $D_\varepsilon = (1 - \varepsilon)D + \varepsilon\,\mathrm{Unif}(\{0,\ldots,n-1\}^2)$ for any fixed $\varepsilon \in (0, 1)$, giving $\mathsf{PAR}_{\mathrm{subj}}(P, D_\varepsilon) > (1 - \varepsilon)\,2^{k/2 - 5}$ (exceeding $\frac{k}{2} + 1$ for all $k \ge 20$ at $\varepsilon = 1/2$).
- By the exact bijection $(x_1, x_2) \mapsto (x_1, 2^k - 1 - x_2)$, the anti-diagonal distribution $D_{\mathrm{PG}} = \mathrm{Unif}(\{(i, 2^k - 1 - i) : 0 \le i < n\})$ gives the identical lower bound for $\mathrm{PG}_k$ ($c = 2^k - 1$).
- **Remark on narrower variants:** The proof also notes that for $\mathrm{2SPA}_k$ without a communication bound, the ascending-price English auction achieves worst-case objective and subjective PAR $= 1$ (at $\Omega(2^k)$ communication); whether $\mathrm{2MP}_k$ admits $O(k)$ average-case subjective PAR under **independent product** distributions $D = \mu_1 \times \mu_2$, or whether $\mathrm{2SPA}_k$ admits $O(k)$ average-case PAR with $O(k)$ communication for all $D$, is a separate narrower question not resolved here.

## Dedup / Prior Status Check
- `targets/*0910.5714*`: none prior to claim.
- `INDEX.md`, `RESULTS.md`, `watch/snapshots/watch-4/*`: no hits.
- `tools/isitsolved_watch.py query 0910.5714`: `{}`.
- `tools/novelty_grep.py "0910.5714"`: `0` hits.
- DataCite API (`api.datacite.org/dois?query=0910.5714`): only `10.48550/arxiv.1001.3388` (*Approximate Privacy: PARs for Set Problems*, different problems — set disjointness/intersection).
- Crossref API: `10.1145/1807342.1807369` (EC '10), `10.1145/2601067` (ACM TALG 2014).
- Web search confirms the conjecture remained open / unrefuted (and still quoted as Conjecture 4.7 for the 2nd-price auction in ACM TALG 2014).
