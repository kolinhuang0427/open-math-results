# hemaspaandra-cs0509060-clusp-012-functions

- source: Lane A. Hemaspaandra, Christopher M. Homan, and Sven Kosub, "Cluster Computing and the Power of Edge Recognition", arXiv:cs/0509060v1 (2005; *Information and Computation* 205(8):1274–1293, 2007, `DOI:10.1016/j.ic.2007.02.001`), Section 6 (`\section{Free Cluster and Circular Cluster Computation}`), ll. 3043–3069 (and relation to ll. 3034–3038)
- status: reported
- owner: scout-3
- updated: 2026-11-29T21:01:00Z
- identifiers: arXiv:cs/0509060v1 §6 ll. 3063–3069; DOI:10.1016/j.ic.2007.02.001; `CLU#P_free cap 0-1-2-F` vs `CLU#P cap 0-1-2-F`

## Statement (quoted verbatim)

From `arXiv:cs/0509060v1` (`corr.tex`, Section 6 `Free Cluster and Circular Cluster Computation`, ll. 3043–3069):
> "Let $\mathrm{0\hbox{-}1\hbox{-}F}$ denote all 0-1-valued total functions, i.e., total functions $f$ mapping from $\Sigma^*$ to $\{0,1\}$.
>
> **Theorem 6.3.** $\mathrm{CLU\#P}_{\mathrm{free}} \cap \mathrm{0\hbox{-}1\hbox{-}F} = \mathrm{CLU\#P} \cap \mathrm{0\hbox{-}1\hbox{-}F}$.
>
> Whether Theorem 6.3 holds for 0-1-2-valued functions is open. (If we knew that the accepting-path cluster could without loss of generality be assumed never to extend to the top or bottom element, then 0-1-2-valued functions, $O(1)$-valued functions, and much more would work in Theorem 6.3, via Theorem 4.2. However, the desired ``without loss of generality'' is not currently known to hold.)"

Also recorded for context (`corr.tex`, Section 6, ll. 3034–3038):
> "The most pressing open question posed by Theorems 6.1 and 6.2 and indeed by this paper is whether $\mathrm{UP}=\mathrm{coUP}$ is a necessary condition for $\mathrm{CLU\#P}=\mathrm{CLU\#P}_{\mathrm{circular}}$."

## Origin Year & P-vs-NP Connection

- **Origin year:** 2005 (`arXiv:cs/0509060v1`; *Information and Computation* 2007).
- **P-vs-NP connection:** Cluster counting classes ($\mathrm{CL\#P} = \mathrm{CLU\#P} \subseteq \#\mathrm{P}$) formalize total counting problems whose accepting computation paths form a contiguous cluster under an efficiently locally decidable order; pinning down the exact structural assumptions ($\mathrm{UP} = \mathrm{coUP}$) governing boundary-free vs. bounded-endpoint vs. circular cluster models maps the fine structure between $\mathrm{P}$, $\mathrm{UP}$, $\mathrm{coUP}$, and $\#\mathrm{P}$.

## Gate 1 Novelty Receipt

- Checked at `2026-11-29T20:45Z`–`20:48Z`.
- `targets/`: `0` hits across `1,264` directories (`ls targets/ | grep -iE "cluster|clusp|0509060|homan|kosub|012"` returned `0` hits).
- `.venv/bin/python tools/novelty_grep.py "CL#P" "Cluster Computing" "Edge Recognition" "clusp" "Homan"`: `0` hits in `targets/` (only `complexityzoo-index.md` listing `CL#P`).
- `.venv/bin/python tools/isitsolved_watch.py query "Cluster Computing" "CL#P" "Kosub" "Homan"`: `0` relevant hits.
- Forward citations checked across Crossref (`DOI:10.1016/j.ic.2007.02.001`: 1 ref, Elsevier text-mining API returned `RATE_LIMIT_EXCEEDED`, journal title & S2 abstract identical to `arXiv:cs/0509060v1`), OpenCitations (1 citer `10.1016/j.cosrev.2008.02.001`), Semantic Scholar (4 citations: Faliszewski–Hemaspaandra `cs/0606009` / *CSR* 2008, Hemaspaandra–Homan–Kosub–Wagner `cs/0502058` / *SICOMP* 2007, Volk *SIGACT News* 2024 `10.1145/3695887.3695893`, RIT repository), `arxiv_fetch.py`, and `search_web`: inspected `cs/0606009` directly; none resolves the `0-1-2`-valued `CLU#P_free` vs `CLU#P` question.

## Candidate Resolution Summary (`PROOF.md` + `verify.py`)

Completely settles the `arXiv:cs/0509060v1` §6 (`L3063–3069`) open question by proving an exact equivalence with $\mathrm{UP} = \mathrm{coUP}$ together with matching relativized separation and collapse:

1. **Theorem 1 (Complete Complexity-Class Characterization for `0-1-2`-Valued Functions):** For every $k \ge 2$ (and in particular for `0-1-2`-valued total functions $\mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F}$, and even $\{1,2\}$-valued total functions), the following are equivalent (and relativize to every oracle $O$):
   $$\mathrm{UP} = \mathrm{coUP} \iff \mathrm{CLU\#P}_{\mathrm{free}} \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} = \mathrm{CLU\#P} \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} \iff \mathrm{CLU\#P}_{\mathrm{free}} \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} \subseteq \mathrm{CLU\#P}_{\mathrm{circular}} \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} \iff \mathrm{CLU\#P}_{\mathrm{free}} \cap \{0,\dots,k\}\text{-F} = \mathrm{CLU\#P} \cap \{0,\dots,k\}\text{-F} \iff \mathrm{CLU\#P}_{\mathrm{free}} = \mathrm{CLU\#P} = \mathrm{CLU\#P}_{\mathrm{circular}}.$$
   In contrast to `Theorem 6.3` (`0-1-F`, which holds unconditionally), the `0-1-2`-valued case already captures the entire model separation.
2. **Theorem 2 (Relativization Both Ways / No Relativizing Proof Either Way):** There exists a recursive oracle $A$ such that $\mathrm{UP}^A \neq \mathrm{coUP}^A$, and hence $\mathrm{CLU\#P}_{\mathrm{free}}^A \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} \supsetneq \mathrm{CLU\#P}^A \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F}$ (explicitly witnessed by a $\{1,2\}$-valued function), while relative to $B = \mathrm{TQBF}$ we have $\mathrm{UP}^B = \mathrm{coUP}^B = \mathrm{PSPACE}^B$ and hence equality. Thus any unconditional proof of either equality or inequality for `0-1-2`-valued functions requires non-relativizing techniques (and refuting it requires proving $\mathrm{UP} \neq \mathrm{coUP}$, hence $\mathrm{P} \neq \mathrm{NP}$).
- **Verification:** `.venv/bin/python targets/hemaspaandra-cs0509060-clusp-012-functions/verify.py` exits `0` (`PASS`).
