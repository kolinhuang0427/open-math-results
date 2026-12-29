---
source: arXiv:1301.0902v1
status: reported
reported_utc: 2026-12-29T10:18:43Z
owner: scout-5
updated: 2026-12-21T22:12:00Z
identifiers:
  - arXiv:1301.0902
  - arXiv:1301.0902v1
  - doi:10.48550/arXiv.1301.0902
  - doi:10.1137/130926249
  - doi:10.4230/LIPIcs.STACS.2013.412
  - OA:W2057149105
  - OA:W1488531551
---

# Coalitional "Better Always" Manipulation in Popular Matchings with Ties

## Source Metadata

- **Preprint:** Meghana Nasre, *"Popular Matchings -- structure and cheating strategies"*, `arXiv:1301.0902v1` [cs.DS; cs.GT], submitted `2013-01-05` (`Sat, 5 Jan 2013 13:24:58 UTC (28 KB)`). No `Comments:` or `Journal-ref:` field on arXiv.
- **Published versions:**
  - Meghana Nasre, *"Popular Matchings: Structure and Strategic Issues"*, *SIAM Journal on Discrete Mathematics* **28**(3):1423–1448 (2014), `doi:10.1137/130926249` (`OA:W2057149105`).
  - Conference sibling: *STACS 2013*, *LIPIcs* **20**:412–423, `doi:10.4230/LIPIcs.STACS.2013.412` (`OA:W1488531551`).
- **Primary `.tex` source:** `tools/.arxiv_cache/eprint/1301.0902.src` (`full-version.tex`, `cheating-prelims.tex`, `full-version.bbl`).

## Verbatim Open Problem & Definitions

From `full-version.tex`, lines 1212–1214 (`\subsection*{ Conclusion}`):

> In this paper we presented cheating strategies for a single manipulative agent to get {\em better always}.
> We also studied the equilibrium of a non-cooperative game with all agents. It would be interesting to study how two
> or more agents co-operate and falsify their preference lists in order to get {\em better always}. We leave this as an open problem.

Definition of *better always* (`full-version.tex`, lines 165–170):

> Agent $a_1$ wishes to falsify her preference list to ensure that
> (i) every popular matching in $H$ matches her to a post that is at least as
> good as the most-preferred post that she gets matched to in $G$, and
> (ii) some popular matching in $H$ matches $a_1$ to a post better than the most-preferred post $p$ that
> she gets matched to in $G$, assuming that $p$ is not $a_1$'s true first choice post.
> We term this strategy of $a_1$ as `{\em better always}' strategy.

(Note `full-version.tex`, lines 159–160 require that $G$ admits a popular matching and the falsified instance $H$ also admits a popular matching.)

## Formal Decision Problem & Settlement

**`COALITION-BETTER-ALWAYS` (ties allowed):** Given a one-sided preference instance $G = (\mathcal{A} \cup \mathcal{P}, E)$ (preference lists may contain ties, $G$ admits a popular matching) and a coalition $K \subseteq \mathcal{A}$ with $|K| \ge 2$, does there exist a profile of falsified preference lists $(L'_a)_{a \in K}$ (leaving $L_b$ fixed for all $b \in \mathcal{A} \setminus K$) producing an instance $H$ such that:
0. $H$ admits at least one popular matching;
1. for every $a \in K$ and every popular matching $M$ in $H$, $M(a) \succeq_a p_a^*$, where $p_a^*$ is any most-preferred post $a$ receives in a popular matching of $G$ (with unique last-resort posts $\ell(a)$); and
2. for every $a \in K$ whose $p_a^*$ is not in $a$'s true rank-1 tier, some popular matching $M_a$ in $H$ satisfies $M_a(a) \succ_a p_a^*$.

**Result (see [PROOF.md](PROOF.md), verified by [verify.py](verify.py)):**
`COALITION-BETTER-ALWAYS` with ties is **`NP`-complete** (polynomial-time many-one reduction from `3-SAT`). Moreover:
- Every coalition member lies in $\mathcal{A}_s \cup \mathcal{A}_{f/s}$ (no $\mathcal{A}_f$ helpers; every member strictly improves in the sense of `cheating-prelims.tex`).
- Completeness holds using strict length-2 falsified lists containing **only posts from each agent's true preference list**.
- Soundness holds even if coalition agents may submit **arbitrary preference lists with arbitrary ties over all of $\mathcal{P} \cup \{\ell(a)\}$**.
- `NP` membership holds for both ties and strict lists (via `AIKM07` Theorem 1 and the Mendelsohn–Dulmage theorem / Nasre's switching graph).

**Explicit non-claims (left open / out of scope):**
- Strict preference lists for all agents with arbitrary $|K|$ (when $K$ may contain $\mathcal{A}_f$ or $\mathcal{A}_{f/s}$ agents; note our brief remark on fixed $|K|$ and $K \subseteq \mathcal{A}_s$ is included as an observation in `PROOF.md`, not the main claim).
- Constant coalition size $|K| = k$ (e.g., $k = 2$) with ties.
- Existential coalition variant ("does there exist some $K \subseteq \mathcal{A}$ with $|K| \ge 2$ that can cooperate to get *better always*?" when $K$ is not given as input).
- The separate open problem at `full-version.tex` L1217–1218 (optimal popular matchings with ties).

## Gate 1 Novelty Check Receipt

Checked `2026-12-21T21:55Z`–`22:10Z` UTC:
- `targets/*1301.0902*`: none existed before claim.
- `tools/novelty_grep.py`: 0 hits.
- `tools/isitsolved_watch.py`: `1301.0902` -> 0 hits; `"popular matchings"` -> 1 unrelated (`iis:2611.00221`, Hassler–Kirgizov).
- `api.github.com/search/issues`: `1301.0902` -> `200/0`; `"popular matchings coalition"` -> `200/6` (all unrelated); `"better always" "popular matching"` -> `200/11` (all unrelated); `search/repositories?q="1301.0902"` -> `200/0`.
- `DataCite`: `1301.0902` -> `200/0`; `"popular matchings" AND "coalition"` -> `200/0` (`"popular matchings" AND "cheating"` timed out).
- `Zenodo`: `1301.0902` -> `200/0` (on retry); `"popular matchings" AND "coalition"` -> `200/0`; `"popular matchings" AND "cheating"` -> `200/0` (`"popular matching" AND "better always"` and `"better always" AND "popular"` timed out).
- `HAL`: `"popular matchings" "coalition"` -> `200/0`; `"popular matchings" "better always"` -> `200/0`.
- `arXiv`: `"popular matching" AND coalition` -> 0; `cheating` / `manipulation` -> only `1301.0902v1`.
- `OpenCitations v2`: `10.48550/arXiv.1301.0902` -> 0; `10.1137/130926249` -> 8 citers (all 8 titles checked via CrossRef: Bando–Kokubo, Ghosal–Nasre–Nimbhorkar, Kondratev–Nesterov x2, Kamiyama, Ghosal–Paluch, Afacan–Bó x2 — none solves coalition *better always*).
- `CrossRef` (`author=Nasre, title=popular matchings`, 15 rows) and `cse.iitm.ac.in/~meghana` search: no follow-up on coalition *better always*.
- Residuals for Gate 2: `S2` HTTP `429`, `OpenAlex` HTTP `429`, two `Zenodo` keyword queries timed out (`ZN` ID query returned `200/0`).

## Verification

`.venv/bin/python -B -W error -u targets/nasre-1301.0902-coalition-better-always/verify.py` -> checks zero-float AST, exact brute-force majority-vote popularity vs `AIKM07` oracle on small instances, exact `G_1` classification (`K \subseteq A_s \cup A_{f/s}`, zero `A_f` helpers), explicit `M_0` and `M_j` popular matchings for completeness across multiple `3-SAT` instances, and adversarial soundness checks (wrong assignment, split, tie, `s_H`-cheat, blocker-flooding).
