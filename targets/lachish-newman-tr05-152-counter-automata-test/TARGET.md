# Target: Lachish–Newman (2005) — Are All Deterministic Simple Counter Automaton Languages Testable with $\mathrm{poly}(\log n)$ Queries?

- **Status**: reported
- **Owner**: attack-382 / attack-416
- **Started (UTC)**: 2026-12-11T00:48:00Z
- **Source**: Oded Lachish and Ilan Newman, *"Languages that are Recognized by Simple Counter Automata are not necessarily Testable"*, ECCC TR05-152 (2005), §1 *"Introduction"*, PDF p. 2 (printed p. 1); journal version: O. Lachish, I. Newman, and A. Shapira, *Comput. Complex.* 17(1):70–93 (2008), `DOI:10.1007/s00037-008-0239-z` (`LNS08`).
- **Identifiers**: ECCC TR05-152, `LNS08` (`DOI:10.1007/s00037-008-0239-z`), `GV13` (`DOI:10.1007/978-3-642-40328-6_38`), Lachish, Newman, deterministic counter automaton, one-symbol pushdown automaton, 1-symbol-PDA, property testing, polylog queries, `cat:cs.CC`.

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eccc/tr05-152.txt`, §1 *"Introduction"*, lines 46–51 (PDF p. 2 / printed p. 1):

> *"We show that there exists a language that is accepted by a counter automaton but is not testable. Thus even this slight generalization of regularity does not ensure testability. On the other hand, we prove that the language that we construct is $\epsilon$-testable with $\mathrm{poly}(\log n)$ queries, even for $\epsilon$ as small as $1/\mathrm{poly}(\log n)$. We leave open the question of whether this upper bound applies to all the languages that are accepted by deterministic counter automata."*

**Definitions** (`tr05-152.txt`, §2.1, p. 2, and standard property testing):
- A *simple counter automaton* (deterministic one-symbol pushdown automaton, 1-symbol-PDA) is a finite-state automaton equipped with a single non-negative integer counter initialized to $0$. At each input symbol, based on its current state and whether the counter is $0$ or $>0$, it transitions to a next state and increments, decrements (only when $>0$), or leaves the counter unchanged. A word $w \in \Sigma^*$ is accepted iff after reading all of $w$ the counter is $0$ (and, in the standard variant, the state is accepting).
- For a language $L \subseteq \Sigma^*$ and proximity parameter $\varepsilon \in (0,1)$, a (two-sided error) $\varepsilon$-tester for $L \cap \Sigma^n$ is a randomized query algorithm given oracle access to $w \in \Sigma^n$ that accepts with probability $\ge 2/3$ if $w \in L \cap \Sigma^n$ and rejects with probability $\ge 2/3$ if the relative Hamming distance $\mathrm{dist}(w, L \cap \Sigma^n) / n \ge \varepsilon$ (assuming $L \cap \Sigma^n \neq \emptyset$).
- Lachish–Newman prove an $\Omega(\mathrm{poly}(\log n))$ lower bound for $1/25$-testing a specific deterministic simple counter automaton language $L$ and give a non-adaptive $O(\log^6 n)$-query $\varepsilon$-tester for $L$ (for $\varepsilon = \Omega(1/\mathrm{poly}(\log n))$). The problem asks whether *every* language recognized by a deterministic simple counter automaton admits a $\mathrm{poly}(\log n)$-query $\varepsilon$-tester (for constant $\varepsilon$, or $\varepsilon = 1/\mathrm{poly}(\log n)$) — or whether there exists one requiring $\omega(\mathrm{poly}(\log n))$ queries (e.g., $n^{\Omega(1)}$).

## Origin Year & Complexity Connection

- **Origin**: 2005 (ECCC TR05-152), building on Alon–Krivelevich–Newman–Szegedy (STOC 1999 / Combinatorica 2001, proving all regular languages are $O(1)$-query testable while some CFLs require $\Omega(\sqrt{n})$ or $\Omega(n)$ queries).
- **Complexity Connection**: Maps the exact boundary between $O(1)$-query testability (regular languages) and super-polylogarithmic/linear query hardness (general CFLs / visibly pushdown / deterministic PDAs) inside the property-testing hierarchy for formal languages. Notably, even the first Dyck language $D_1$ (balanced parentheses) is testable with $O(1)$ queries (Parnas–Ron–Rubinfeld 2003), while simple counter automata sit immediately above regular languages and below DCFLs.

## Gate 1 Novelty Receipt

Checked `2026-12-10T14:54Z`–`14:56Z`:
- `targets/` collision grep for `TR05-152`, `lachish`, `counter.*autom`: 0 matches.
- `.venv/bin/python tools/novelty_grep.py "TR05-152" "Lachish"`: 0 hits.
- `.venv/bin/python tools/isitsolved_watch.py query "Lachish" "counter automaton"`: 0 hits on this problem (only unrelated "counterexample" matches).
- Crossref / citation-graph checks confirm the journal version `LNS08` (O. Lachish, I. Newman, A. Shapira, *Comput. Complex.* 17(1):70–93, 2008, `DOI:10.1007/s00037-008-0239-z`) and Goldhirsh–Viderman `GV13` (*APPROX/RANDOM 2013*, *LNCS* pp. 543–558, `DOI:10.1007/978-3-642-40328-6_38`), with no follow-up resolving the TR05-152 open problem.
- Web checks (`"deterministic counter automaton" OR "one-symbol pushdown" "property testing"`, `"one-counter" "property testing" "polylog" 2006..2026`):
  - A 2026 Boston University dissertation (*"Efficiently finding evidence in property testing and circuit complexity"*) confirms that `detOCL` (deterministic one-counter languages) contains languages not testable with $O(1)$ queries (`LNS08`, `DOI:10.1007/s00037-008-0239-z`) and an easy core (weak counter automata) testable with $O(1)$ queries (`GV13`, `DOI:10.1007/978-3-642-40328-6_38`), which does not even contain $D_1$.
  - `arXiv:2609.37431v1` (Sept 30, 2026, *"Query Complexity of Testing Structured Parenthesis Languages"*) gives tight $\Theta(1/\varepsilon^2)$ testing for excursion languages (generalizing $D_1$) and an $\Omega(n^{2/5})$ adaptive lower bound for a deterministic *linear grammar* language (*Hidden String*, NOT a deterministic one-counter language).
  - Neither a $\mathrm{poly}(\log n)$ upper bound for all `detOCL` nor an $\omega(\mathrm{poly}(\log n))$ lower bound for any `detOCL` language was found. Still OPEN as of December 2026.

## Triage Verdict

Very crisp, self-contained, and approachable! A refutation only needs a *single* explicit deterministic 1-counter automaton language $L$ with a two-sided adaptive query lower bound of $\omega(\mathrm{poly}(\log n))$, while a positive proof requires a structural characterization of 1-counter automata (akin to AKNS 2001 for DFAs / Lachish–Newman's subcoloring decomposition for $L_n$).
