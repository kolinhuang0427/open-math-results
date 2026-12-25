---
source: arXiv:0909.5029v1 (ACAC 2009 / EPTCS 4, pp. 1-12, doi:10.4204/EPTCS.4.1)
authors: Clemens Thielen, Sven O. Krumke
title: Complexity of Strong Implementability
status: reported
owner: scout-3
updated: 2026-12-25T12:11:00Z
identifiers:
  - arXiv:0909.5029v1
  - doi:10.4204/EPTCS.4.1
  - submitted: 2009-09-28 (v1)
  - age_years: 17.2
  - journal_ref: "EPTCS 4, 2009, pp. 1-12"
vor_url: "https://arxiv.org/pdf/0909.5029v1.pdf"
license: "arXiv non-exclusive distribution license 1.0 (diamond-OA EPTCS)"
---

# Target: Complexity of Strong Implementability (*EPTCS* 4:1–12, 2009)

## Primary Source Metadata

- **arXiv ID:** `arXiv:0909.5029v1` (`https://arxiv.org/abs/0909.5029v1`)
- **Submitted:** `2009-09-28` (17.2 years old as of Dec 2026)
- **Authors:** Clemens Thielen, Sven O. Krumke
- **Venue / VoR:** 4th Athens Colloquium on Algorithms and Complexity (ACAC 2009), *EPTCS* 4, 2009, pp. 1–12, `doi:10.4204/EPTCS.4.1`, PDF `https://arxiv.org/pdf/0909.5029v1.pdf` (pure diamond-OA *EPTCS* VoR hosted on arXiv, arXiv non-exclusive distribution license 1.0; published 2009-09-30; no paywalled journal extension).

## Verbatim Conjecture Statement (VoR §1, *Introduction*, p. 2)

> It seems unlikely that the problem is contained in NP, at least the characterizations of strong implementability developed so far require an exponential number of (polynomially sized) certificates. We conjecture that deciding strong implementability is in fact PSPACE-complete. However, we show that the problem can be solved in polynomial time in case of a single agent.

### Verbatim Problem Definition (VoR §1, pp. 2–3, Definitions 1–4)

- **Marginal positivity (VoR §1, p. 2):**
> Without loss of generality, we assume the marginal probability $p_i(\theta_i):= \sum_{\theta_{-i}\in\Theta_{-i}}{p(\theta_{-i},\theta_i)}$ to be strictly positive for every $\theta_i\in\Theta_i$.

- **Mechanism (VoR §1, Definition 1, p. 2):**
> A *mechanism* $\Gamma=(S_1,\dots,S_n,g,P)$ consists of a set $S_i$ of possible *bids* for each agent $i$, an *outcome function* $g:S \rightarrow X$ and a *payment scheme* $P:S \rightarrow \mathbb{Q}^n$, where $S:=S_1\times\dots\times S_n$.

- **Bayesian equilibrium (VoR §1, Definition 2, p. 3):**
> A *strategy* for agent $i$ in the mechanism $\Gamma$ is a function $\alpha_i:\Theta_i \rightarrow S_i$... The strategy profile $\alpha=(\alpha_1,\dots,\alpha_n)$ is a *(Bayesian) equilibrium* of $\Gamma$ if $\alpha_i(\theta_i)$ maximizes the expected utility of an agent $i$ of type $\theta_i$ for every $i\in N$ and every $\theta_i\in\Theta_i$, i.e., if $\alpha_i(\theta_i)\in \operatorname{argmax}_{s_i\in S_i}{U^{\Gamma}_i(\alpha_{-i},s_i|\theta_i)}$ for all $i\in N,\theta_i\in\Theta_i$.

- **Strong implementability (VoR §1, Definition 3, p. 3):**
> The mechanism $\Gamma=(S_1,\dots,S_n,g,P)$ *strongly implements* the social choice function $f$ if (1) $\Gamma$ has at least one equilibrium, (2) Every equilibrium $\alpha$ of $\Gamma$ satisfies $g\circ\alpha=f$. The social choice function $f$ is called *strongly implementable* if there exists a mechanism $\Gamma$ that strongly implements $f$.

- **Strong Implementability Problem (VoR §1, Definition 4, p. 3):**
> INSTANCE: The number $n$ of agents, the set $X$ of possible social choices, the sets $\Theta_i$ of possible types of the agents, the valuation functions $V_i:X\times\Theta \rightarrow \mathbb{Q}$, the probability distribution $p$ over $\Theta$, and the social choice function $f:\Theta \rightarrow X$.
> QUESTION: Is $f$ strongly implementable?

## Exact Resolution Summary ([PROOF.md](PROOF.md))

**Negative answer to the `PSPACE`-completeness conjecture (conditional on the polynomial hierarchy not collapsing to $\Sigma_3^P$):**
- **Theorem 1 ([PROOF.md](PROOF.md)):** The exact Strong Implementability Problem (all $n \ge 1$, pure Bayesian equilibria, unrestricted bid sets $S_i$, explicit encoding length $L \ge \Omega(n|X||\Theta|)$) belongs to **$\Sigma_3^P$**.
- **Corollary 2 ([PROOF.md](PROOF.md)):** Strong Implementability is **not** $\mathsf{PSPACE}$-complete unless $\mathsf{PH} = \Sigma_3^P = \mathsf{PSPACE}$.

The proof is completely self-contained (using only Farkas' lemma / strong LP duality, Cramer's rule, and Hadamard's inequality):
1. **Lemma 1 (Exact Characterization):** Proves directly for all $n \ge 1$ (including $n=2$ via an integer-game counterflag augmentation) that $f$ is strongly implementable iff either $n=1$ satisfies the LP (1A)–(1B), or $n\ge 2$ admits an IC direct mechanism $\Gamma_{(f,P)}$ in which every bad equilibrium can be selectively eliminated.
2. **Lemma 3 (Bounded-Bit-Length Interior Point Lemma) & Lemma 4 (Polynomial-Size Witness Theorem):** Block-by-block Farkas projection + cofactor/Hadamard extreme-ray bound $M_B$ + slack-LP vertex bound yield explicit uniform bounds $B_1$ ($\log_2 B_1 = O(L^5)$) on $P_i(\theta)$ and $B_3$ ($\log_2 B_3 = O(L^8)$) on $\bar P_i(t_{-i})$, independent of the exponential number of strategy profiles (also repairing two minor slips in VoR §2, pp. 8–9, Lemma 1 / Prop. 2 / Prop. 3).
3. **Section 4 ($\Sigma_3^P$ Verifier):** Explicit deterministic polynomial-time verifier $V(I, u, v, w)$ establishing $I \in \mathrm{Strong Implementability} \iff \exists u \forall v \exists w\, V(I,u,v,w)=1$.

### Explicit Non-Claims
- Does **not** address the oracle-access setting briefly mentioned in VoR §1, p. 3.
- Does **not** establish exact completeness inside $\Sigma_3^P$ (e.g., whether Strong Implementability lies in $\Sigma_2^P$, $\mathsf{NP}$, $\mathsf{coNP}$, or $\mathsf{P}$, or is $\Sigma_3^P$-complete).
- Does **not** cover mechanisms restricted to **finite** bid sets $S_i$ or **mixed** Bayesian equilibria (both unrestricted in VoR §1, pp. 2–3, Definitions 1–2).
- Does **not** make an unconditional claim $\Sigma_3^P \neq \mathsf{PSPACE}$; the refutation of $\mathsf{PSPACE}$-completeness is standard modulo $\mathsf{PH} \neq \mathsf{PSPACE}$.

## Gate 1 Novelty Receipt (`2026-12-23T00:03Z`)

- `tools/isitsolved_watch.py query --no-fail`: `"0909.5029"` -> `{}`; `"Thielen"` -> `{}`; `"Krumke"` -> `{}`.
- `tools/novelty_grep.py "0909.5029" "strong implementability"` -> `0` lines across `0/449` files.
- `tools/arxiv_fetch.py query`: `all:"strong implementability" OR all:"0909.5029"` -> `4` total (only `0909.5029v1` relevant; other 3 unrelated CS/AI/SE); `au:Thielen AND (all:implementability OR all:mechanism)` -> `5` total (only `0909.5029v1` relevant).
- `Semantic Scholar`: `ARXIV:0909.5029/citations` -> `200`, `0` citations.
- `OpenCitations v2`: `doi:10.4204/EPTCS.4.1` -> `200`, `0` citations.
- `CrossRef`: `10.4204/EPTCS.4.1` -> `200`, `is-referenced-by-count: 0`; query `"strong implementability Thielen Krumke"` -> `200` (`10.4204/eptcs.4.1` + unrelated `10.2139/ssrn.4725652` Tian–Hu, non-quasilinear cyclical monotonicity).
- `OpenAlex`: `doi:10.4204/EPTCS.4.1` -> `200`, `cited_by_count: 0`.
- `DataCite`: `0909.5029` -> `200`, `0`; `10.4204/EPTCS.4.1` -> `200`, `1` (itself); `"strong implementability"` -> `200`, `10` (unrelated).
- `Zenodo`: `0909.5029` -> `200`, `0`; `"strong implementability"` -> `200`, `0`; `"Thielen" AND "implementability"` -> `200`, `0`.
- `HAL`: `"strong implementability"` -> `200`, `0`; `Thielen Krumke implementability` -> `200`, `0`.
- `Figshare` (POST): `"strong implementability"` -> `200`, `10` (all unrelated).
- `GitHub`: `"strong implementability"` repos `18` / issues `25` (all unrelated ML/software); `0909.5029` issues `0`; `Thielen implementability` issues `0`.
- `search_web`: `0` follow-up results placing Thielen–Krumke's Strong Implementability Problem in $\Sigma_3^P$ or otherwise settling its `PSPACE`-completeness conjecture.
- **Residuals:** `OpenAlex` search `429`, `arXiv` `au:Krumke` `429`, `GitHub` repo searches `0909.5029`/`Thielen implementability` `403` rate-limit, `Palomar` DNS lookup error, `HexagonMath` non-JSON response.

## Verification

- Script: [verify.py](verify.py) (pure exact `(num, den)` integer-pair arithmetic, zero `float`/`complex`/`Decimal`/`Fraction`/`/`/`//`/`eval`/`exec`; imports: `ast`, `itertools`, `math`, `pathlib`).
- Run `.venv/bin/python -B -W error -u targets/thielen-0909.5029-strong-impl-sigma3p/verify.py`: verifies Lemma 1(b) counterflag mechanism (`n=2` correlated w/ zeros, `n=3` empty $\mathcal{B}$, `n=3` selective elimination), Lemma 3 degenerate/equality/zero systems & Lemma 4 nonempty extreme rays `[(1,1,0),(1,0,1)]`, exact Farkas equivalence, Hadamard bounds $M_B, H_1$, LP-duality strict row 0, end-to-end $\Sigma_3^P$ verifier $V$ (`n=1` YES/NO/non-zero, `n=2` provable NO w/ Farkas cert), exact constants (`M0_bound`/`M1_bound` exponent `d + 1`) and integer bit-length envelopes for $L = 2\dots 50$, and strict AST purity (`HITS: []`).
