---
slug: calvert-1105.1380-bss-countable-incomp
status: reported
owner: scout-1
updated: 2026-12-25
title: "There exists a countable set C <= R that is BSS-incomparable with the BSS halting problem H"
source: "Wesley Calvert, Ken Kramer, and Russell Miller, Noncomputable functions in the Blum-Shub-Smale model, LMCS 7(2:15)2011, pp. 1–20 (submitted Oct. 30, 2010; published May 24, 2011; doi:10.2168/LMCS-7(2:15)2011; lmcs:1226; arXiv:1105.1380v2; CC-BY-ND 2.0)"
venue: LMCS
year: 2011
doi: 10.2168/LMCS-7(2:15)2011
arxiv: 1105.1380
oa_status: gold-oa (CC-BY-ND 2.0 per VoR p. 20)
first_author_slice: a-f
verdict: YES
---

# Target: `calvert-1105.1380-bss-countable-incomp`

## Open Problem
In Wesley Calvert, Ken Kramer, and Russell Miller, *Noncomputable functions in the Blum-Shub-Smale model*, *Logical Methods in Computer Science* **7**(2:15), pp. 1–20, 2011 (`doi:10.2168/LMCS-7(2:15)2011`, `lmcs:1226`, `arXiv:1105.1380v2`), Section 6 ("Countable Oracle Sets", VoR p. 14, immediately before Theorem 6.1, arXiv `1105.1380v1.tex:1458–1461`), the authors state:

> *"We conjecture that $\mathbf{H}$ is not an upper bound on the degree of a countable set, i.e. that such a set can still be BSS-incomparable with $\mathbf{H}$, but it certainly constitutes progress just to know that the upper cone of sets above $\mathbf{H}$ contains no countable sets."*

## Verdict
**YES (proved in ZFC).** Every countable dense subset $C \subseteq \mathbb{R}$ whose elements are algebraically independent over $\mathbb{Q}$ (constructed explicitly by choosing $c_n \in I_n \setminus \overline{\mathbb{Q}(c_0, \dots, c_{n-1})}$ along an enumeration $(I_n)_{n \ge 0}$ of all rational open intervals) satisfies:
1. $\mathbf{H} \not\le_{\mathrm{BSS}} C$ (by Theorem 6.1 of Calvert–Kramer–Miller, since $|C| = \aleph_0 < 2^\omega$), and
2. $C \not\le_{\mathrm{BSS}} \mathbf{H}$ (in fact, $\mathbb{R} \setminus C$ is not even BSS-semidecidable relative to $\mathbf{H}$).

Proof sketch for (2): For any oracle BSS machine $M^{\mathbf{H}}$ with real parameters $\vec{z} \in \mathbb{R}^k$ (and universal machine parameters $\vec{u} \in \mathbb{R}^s$), let $K = \mathbb{Q}(\vec{z}, \vec{u})$ and let $\overline{K} \subseteq \mathbb{R}$ be its real algebraic closure. Every halting path of $U$ on a tuple $f(x) \in K(x)^m$ clears denominators to a finite conjunction of polynomial conditions over $K[x]$; thus $\{x \in D_f : f(x) \in \mathbf{H}\} = V_f \cup E_f$ with $V_f$ open and $E_f \subseteq \overline{K}$. Consequently, every rejecting path $\gamma$ of $M^{\mathbf{H}}$ defines a set $R_\gamma$ satisfying $F_\gamma \setminus \overline{K} \subseteq R_\gamma \subseteq F_\gamma \cup \overline{K}$ for an $F_\sigma$ set $F_\gamma = W_\gamma \setminus \bigcup_j V_{h_j}$. Applying the Baire Category Theorem to $\mathbb{R} = C \cup \overline{K} \cup \bigcup_{\gamma\text{ rej}} F_\gamma$ yields a non-empty open interval $J \subseteq F_\gamma$ with $C \cap J \subseteq \overline{K}$. Since $C$ is dense in $\mathbb{R}$, $C \cap J$ contains $k + s + 1$ algebraically independent elements over $\mathbb{Q}$, contradicting $\mathrm{tr.deg}_{\mathbb{Q}}(\overline{K}) = \mathrm{tr.deg}_{\mathbb{Q}}(K) \le k + s$.

## Deduplication & Prior-Art Checks
- `ls targets/*1105.1380* targets/*calvert*`: no existing folder.
- `grep -cF "1105.1380" INDEX.md RESULTS.md`: `0`, `0`.
- `tools/novelty_grep.py "1105.1380" "Blum-Shub-Smale" "upper bound on the degree of a countable set"`: `0` hits.
- `tools/isitsolved_watch.py`: returned HTTP 500 at `05:40Z` (logged as residual for G2).
- OpenAlex (`W2090160483`, `7` citers), OpenCitations `v2` (`2` citers), Semantic Scholar (`12` citers, incl. Gassner *LMCS* 2013 `1312.3927` and Neumann–Pauly *J. Complexity* 2017 `1602.08004`, both full `.tex` sources scanned): none addresses whether a countable set $C \subseteq \mathbb{R}$ is BSS-incomparable with $\mathbf{H}$ (`1602.08004` studies Weihrauch reducibility $\chi_\mathbb{Q} \equiv_W \chi_\mathbb{H}$, not BSS reducibility).
- Web searches (2 queries): clean.
- Final VoR verified at `https://lmcs.episciences.org/1226` (20 pp., CC-BY-ND 2.0 on p. 20).

## Files
- [PROOF.md](PROOF.md) — complete, self-contained ZFC proof (including exact handling of real-parameter programs, indirect addressing / shift index values, division-by-zero domains, univariate polynomial reduction, Baire Category step, and transcendence-degree contradiction).
- [verify.py](verify.py) — zero-float, exact-`Fraction`, AST-audited Python 3.9 script verifying the exact algebraic/topological decomposition lemmas (clearing denominators of rational functions, `(open) U (finite)` dichotomy for conjunctions of polynomial conditions, distributive inclusion bounds for `R_gamma`, Baire-interval density/tr.deg contradiction, plus sanity checks showing why $C = \mathbb{Q}$ and $C = \mathbb{Q} + \pi$ escape the contradiction).
