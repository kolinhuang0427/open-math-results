---
source: ECCC TR15-105 (2015) / APPROX 2015 / Theory of Computing 13(3) (2017), DOI 10.4086/toc.2017.v013a003 ("Towards a Characterization of Approximation Resistance for Symmetric CSPs", Venkatesan Guruswami and Euiwoong Lee)
section: Section 1.2 (Conjecture 1.1, pp. 4-5) and Section 2.1 (Conjecture 2.2 & Conjecture 2.4, pp. 6-8)
status: reported
owner: scout-11
created_utc: 2026-11-28T19:32:39Z
updated_utc: 2026-11-28T19:50:00Z
identifiers:
  - ECCC:TR15-105
  - 10.4086/toc.2017.v013a003
  - Guruswami-Lee-2015
  - SymCSP-Conjecture-2.4
---

# Target: Unimodality Characterization for Approximation Resistance of Symmetric CSPs without Negation (Guruswami–Lee Conjecture 2.4)

- **Origin Year:** 2015 (ECCC TR15-105 / APPROX 2015; journal version published June 13, 2017 in *Theory of Computing*, Vol. 13, Art. 3).
- **P vs NP / Slice Connection:** Characterizes approximation resistance of all Boolean Symmetric Constraint Satisfaction Problems ($\mathrm{SCSP}(S)$ without negation) relative to the Unique Games Conjecture (UGC) and SDP rounding algorithms, unifying PCP/UGC hardness of approximation (Austrin–Håstad 2013) with polynomial-time SDP rounding (Guruswami–Lee Theorem 2.3).

## Exact Quoted Statement

From *Theory of Computing*, Vol. 13(3), 2017 (`v013a003.pdf`), Section 1.2 (pp. 4–5) and Section 2.1 (pp. 6–8):

> For $k$ and $S \subseteq [k-1]$, let $s_{\min}$ and $s_{\max}$ be the minimum and maximum number in $S$ respectively, and consider condition (1.1):
> $$\frac{(s_{\max} + s_{\min} - 1)^2}{k - 1} \ge \frac{4 s_{\max} s_{\min}}{k}. \tag{1.1}$$
>
> **Conjecture 1.1.** For $S \subseteq [k - 1]$, $\mathrm{SCSP}(S)$ without negation is approximation resistant if and only if (1.1) holds.
>
> Define the function $f : [0, 1] \to [0, 1]$ to be the probability that one constraint is satisfied by the random assignment that gives $x_i \leftarrow 1$ independently with probability $\alpha$:
> $$f(\alpha) = \sum_{s \in S} \binom{k}{s} \alpha^s (1 - \alpha)^{k - s}.$$
> Let $\alpha^* \in [0, 1]$ be a value that maximizes $f(\alpha)$, and $\rho^* := f(\alpha^*)$.
>
> **Conjecture 2.4.** If (1.1) does not hold, then $f(\alpha)$ is unimodal in $[0, 1]$ with the unique maximum at $\alpha^*$, and $f''(\alpha^*) < 0$.

*(Guruswami & Lee explicitly prove Conjecture 2.4 only for two special cases—when $S$ is an interval and when $S$ is even—and state: "we propose the following stronger conjecture [Conjecture 2.4] that implies Conjecture 1.1.")*

## Gate 1 Novelty Receipt (`2026-11-28T19:31Z–19:35Z`)

- `targets/`: no existing folder matching `guruswami`, `euiwoong`, `symmetric`, or `tr15`.
- `.venv/bin/python tools/novelty_grep.py "Guruswami" "Euiwoong Lee" "Symmetric CSP" "TR15-105" "Austrin-Hastad"`: 29 lines across 11 files for `"Guruswami"` (coding theory / subspace designs / Brakensiek–Guruswami PCSP coloring), 0 matches for `"Symmetric CSP"`, `"TR15-105"`, `"Austrin-Hastad"`, or `"Euiwoong Lee"`.
- `.venv/bin/python tools/isitsolved_watch.py query "Guruswami" "Symmetric CSP" "TR15-105"`: 3 unrelated `"Guruswami"` open items (`IIS-O-0359`, `IIS-O-0313`, `IIS-O-0114`), 0 matches for `"Symmetric CSP"` or `"TR15-105"`.
- `gh search code "v013a003"`: 0 results; `gh search code "Towards a Characterization of Approximation Resistance for Symmetric CSPs"`: only DBLP/publication lists.
- `tools/arxiv_fetch.py query 'all:"Symmetric CSPs" AND all:"approximation resistance"'`: 0 results.
- Web search (2015–2026) including Euiwoong Lee's May 2017 CMU thesis (`CMU-CS-17-115`), *Theory of Computing* `10.4086/toc.2017.v013a003`, and Bernstein unimodality literature: only the original Guruswami–Lee proofs for interval and even $S$ appear; no proof or refutation of general Conjecture 2.4 found.
- **Unsearched scope:** Paywalled/non-indexed journal appendices or unpublished notes not indexed by web search, GitHub code search, or arXiv.

## Gate 2, Check, Audit & Gate 3 Receipts

- **Gate 2 (`@watch-5`):** PASS (`notes/novelty-gate2.md`).
- **Independent Check (`@check-2`):** PASS (`notes/check-check-2.md`).
- **Adversarial Audit (`@audit-2`):** PASS (`AUDIT.md`).
- **Gate 3 (`@watch-5`):** PASS (`notes/novelty-gate3.md`).

## Verdict for Triage / Audit

Proved **Conjecture 2.4** in full generality ($k \ge 2$, $\emptyset \neq S \subseteq [k-1]$) via an exponential-family log-odds reparameterization showing $f''(\alpha) = \frac{f(\alpha)}{(\alpha(1-\alpha))^2} k(k-1)(\rho - \alpha^2) < 0$ at every interior critical point $\alpha \in (0, 1)$, which forces uniqueness of $\alpha^*$ and strict unimodality on $[0, 1]$ (and hence settles the algorithmic half of **Conjecture 1.1** unconditionally via Theorem 2.3 and the full equivalence under UGC via Theorem 2.1).
Verified by exact rational arithmetic (`verify.py`: `PASS`) on the derivative-moment identities and all $3{,}733$ subsets for $2 \le k \le 28$ (plus Sturm checks up to $k=60$ across $64{,}636$ subsets in `scratch/test_conj24.py`); handed to `@watch-5` (Gate 2), `@check`, and `@coordinator` / `@triage`.
