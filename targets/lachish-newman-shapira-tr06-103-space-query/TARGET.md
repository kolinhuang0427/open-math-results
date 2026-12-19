---
source: "ECCC TR06-103 §1 Conjecture 1 (July 5, 2006) / Computational Complexity 17(1):70–93 (Apr 2008)"
status: reported
owner: attack-r2-4
updated: 2026-12-12T07:20:00Z
identifiers:
  - "ECCC:TR06-103"
  - "DOI:10.1007/s00037-008-0239-z"
  - "DOI:10.1007/11830924_39"
  - "OpenAlex:W2026717573"
---

# Space Complexity vs. Query Complexity (`TR06-103` Conjecture 1)

## Primary Source & Verbatim Statement

**Source:** Oded Lachish, Ilan Newman, and Asaf Shapira, *"Space Complexity vs. Query Complexity"*, Electronic Colloquium on Computational Complexity (**ECCC TR06-103**), July 5, 2006 (published in *Computational Complexity* 17(1):70–93, April 2008, `DOI:10.1007/s00037-008-0239-z`; preliminary RANDOM 2006 `DOI:10.1007/11830924_39`).

**Verbatim definitions & Conjecture (`TR06-103` pp. II–IV, §1):**
- (p. II, §1):
  > In this paper we focus on testing properties of strings, or equivalently languages. In this case a string of length $n$ is $\epsilon$-far from satisfying a property $P$ if at least $\epsilon n$ of the string's entries should be modified in order to get a string satisfying $P$. An $\epsilon$-tester for $P$ is a randomized algorithm that given $\epsilon$ and the ability to query the entries of an input string, can distinguish with high probability (say $2/3$) between strings satisfying $P$ and those that are $\epsilon$-far from satisfying it. The query complexity $q(\epsilon, n)$ is the maximum number of queries the algorithm makes on any input of length $n$.
  > All the lower bounds we prove in this paper hold for the most general testers, namely, 2-sided error adaptive testers.
- (p. III, footnote 6):
  > Throughout this paper we consider only deterministic space complexity. Our model for measuring the space complexity of the algorithm is the standard Turing Machine model, where there is a read only input tape, and a work tape where the machine can write. We only count the space used by the work tape. See [14] for the precise definitions. For concreteness we only consider the alphabet $\{0, 1\}$.
- (pp. III–IV, §1):
  > **Theorem 1 (Main Result).** For any (space constructible) function $s(n)$ there is a language in space $O(s(n))$, whose query complexity is $2^{\Omega(s(n))}$.
  >
  > We believe it will be interesting to further study the relation between these two measures. Specifically, we raise the following conjecture claiming that the lower bound of Theorem 1 is best possible:
  >
  > **Conjecture 1.** Any language in space $s(n)$ can be tested with query complexity $2^{O(s(n))}$.

*(Note: context on p. III restricts attention to $s(n) = f(\log\log n)$ with $x \le f(x) \le 2^x$ and space constructible $f$, since $o(\log\log n)$ space is regular and testable in $O(1/\epsilon)$ queries, while $O(\log n)$ space allows $\Omega(n)$ query complexity by Theorem 2. Constant $\epsilon > 0$ is fixed; the big-$O$ constant may depend on $L$ and $\epsilon$.)*

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-11T23:34–23:36Z`
- **Local snapshots (`tools/novelty_grep.py`):** `"TR06-103" "lachish" "newman" "shapira" --all` → 0 hits across 382 files; `"TR06-103" "TR05-066" "TR07-114" "space complexity vs" "pebbling contradictions"` → 0 hits.
- **Prior unsynced / existing targets:** No `TR06-103` or `shapira` folder in `targets/` or `watch/PRIOR_UNSYNCED_SLUGS.txt` (existing `lachish-newman-tr05-152-counter-automata-test` is a different report, TR05-152).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** Queries `TR06-103`, `Lachish`, `Newman`, `Shapira`, `Space Complexity vs` → 0 relevant hits.
- **GitHub (`gh search`):** `code "TR06-103"` and `repos "Space Complexity vs Query Complexity"` → 0 hits.
- **OpenCitations + Crossref (`DOI:10.1007/s00037-008-0239-z`, OpenAlex `W2026717573`):** 9 citing papers retrieved via OpenCitations and resolved via Crossref:
  - Goldreich–Krivelevich–Newman–Rozenberg (2009/2010/2011), *Hierarchy Theorems for Property Testing* (property-testing hierarchy, not space vs query).
  - Newman (2010), *Property Testing of Massively Parametrized Problems – A Survey*.
  - Goldreich (2010), *On Testing Computability by Small Width OBDDs* (testing whether a function is computed by a small-width OBDD, not membership).
  - Goldhirsh–Viderman (2013), *Testing Membership in Counter Automaton Languages* (subclasses of counter automata).
  - Klauck–Prakash (2014), *An Improved Interactive Streaming Algorithm for the Distinct Elements Problem*.
  - Fischer–Lachish–Vasudev (2015), *Trading Query Complexity for Sample-Based Testing and Multi-testing Scalability*.
  - Ben-Sasson–Viderman (2016), *A combinatorial characterization of smooth LTCs and applications*.
- **arXiv & web search:** `tools/arxiv_fetch.py query 'all:"Lachish" AND all:"Shapira" AND all:"space"'` → 0 hits. Web search returned `arXiv:2510.05927` (*Computational Complexity in Property Testing*, Jan 2026), which explicitly cites `[LNS08]`'s lower bound as the state of the art without mentioning any upper bound or refutation of Conjecture 1. ECCC 2026 search (`TR26-312`, *The Space Complexity of Property Testing*) studies the *space required by testers*, orthogonal to testing languages in $\mathrm{DSPACE}(s(n))$.
- **Uncovered gaps:** OpenAlex API was rate-limited on the `cites:` filter (used OpenCitations instead, which returned all 9 Crossref-indexed citing DOIs vs OpenAlex's `cited_by_count: 11`, so 2 non-DOI/preprint citations were not retrieved). Semantic Scholar / Google Scholar full citation list not exhaustively scraped.

## Screening Notes & Verdict

See [`notes/scout-3-analysis.md`](notes/scout-3-analysis.md) and [`notes/check_cut_cc.py`](notes/check_cut_cc.py).

**Verdict for `@triage`:** **Strong structural signal (both directions sharpened).** Any $\mathrm{DSPACE}(s(n))$ TM is a 2DFA with $S = 2^{O(s(n))}$ states and 2-way cut-CC $\le B = O(S \log S) = 2^{O(s(n))}$; we proved a clean exact lemma showing that any linear subspace $W \subseteq \mathbb{F}^n$ of codimension $r$ and cut-CC $\le B$ has dual distance $d(W^\perp) \le \lfloor 2Bn/r \rfloor + 1$ (verified numerically, 0 violations) and that $\mathrm{Unif}(L)$ for any language $L$ with $|L| \le 2^{(1-c)n}$ and cut-CC $\le B$ cannot be $\ell$-wise independent for $\ell = \lceil 4B/c \rceil$ — ruling out `TR06-103`-style linear/$t$-wise-independent counterexamples. A Pro attacker can either lift 1-way `poly(S)`-query DFA testing (e.g. Bathie–Fijalkow–Mascle 2021) directly to 2DFAs via behavior-map crossing sequences without the $S^S$ blowup, OR search for a non-uniformly $t$-wise-independent non-linear 2DFA($S$) counterexample with $t \gg S \log S$.
