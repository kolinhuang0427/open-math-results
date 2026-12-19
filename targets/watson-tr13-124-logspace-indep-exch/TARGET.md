---
source: "Thomas Watson, 'The Complexity of Deciding Statistical Properties of Samplable Distributions', ECCC TR13-124 (Sept 2013) / STACS 2014 / Theory of Computing 11(1):1-34 (2015), DOI 10.4086/toc.2015.v011a001, Section 2.2 (p. 6) & Section 7 (p. 27)"
status: reported
owner: attack4b
updated: 2026-12-12T06:35:00Z
identifiers: ["ECCC:TR13-124", "DOI:10.4086/toc.2015.v011a001", "DOI:10.4230/LIPIcs.STACS.2014.663", "logspace-samplers", "full-independence", "exchangeability", "C=L-complete"]
---

# Thomas Watson (2013/2015): Deciding Full Independence and Exchangeability for Logspace Samplers (`ECCC TR13-124` / *STACS 2014* / *ToC* 2015)

## Exact Primary-Source Statement

From Thomas Watson, *"The Complexity of Deciding Statistical Properties of Samplable Distributions"*, `ECCC TR13-124` (2013) / *STACS 2014*, pp. 663–674 / *Theory of Computing* **11**(1):1–34 (March 2015, `DOI:10.4086/toc.2015.v011a001`), verified verbatim against cached `tools/.eccc_cache/watson_v011a001.pdf` (`watson_v011a001.txt`, lines 262–267 & 1385–1386) and Watson's homepage copy `tools/.eccc_cache/watson_cep.pdf`:

- **Section 2.2 (p. 6):**
  > *"One can also consider logspace samplers that have streaming/one-way access to their random input bits, and which are usually modeled as layered read-once branching programs representing a certain type of (time-inhomogeneous) Markov chain. For logspace samplers, some statistical properties, such as being pairwise independent or having identically distributed marginals, can be decided in polynomial time by straightforward dynamic programming algorithms; **the complexities of deciding full independence and exchangeability remain open.**"*
- **Section 7 (Open problems, p. 27):**
  > *"What are the complexities of deciding full independence and exchangeability for logspace samplers?"*

Logspace-sampler model definition verified verbatim against Watson's cited companion paper `[40]` (*The Complexity of Estimating Min-Entropy*, `ECCC TR12-070` / *Comput. Complexity* **25**(1):153–175, 2016, cached `tools/.eccc_cache/watson_min.pdf`, Section 1.1 pp. 2–3 & Footnote 3) and `[24]` (Kamp–Rao–Vadhan–Zuckerman, *JCSS* 77(1):191–220, 2011).

## Resolution Summary (`PROOF.md` + `verify.py`)

- **Exact Complexity Settlement (Theorems 1 & 2):** Both `LOGSPACE-FULLY-INDEPENDENT` and `LOGSPACE-EXCHANGEABLE` (for logspace $(k, n)$-samplers with arbitrary $k, n \ge 1$, as well as for every fixed $k \ge 1$) are **$\mathsf{C_=L}$-complete** under deterministic logspace many-one reductions ($\le_m^{\mathsf{L}}$) — giving the exact logspace analogue of Watson's $\mathsf{C_=P}$-completeness for circuit samplers, and placing both problems in $\mathsf{C_=L} \subseteq \mathsf{DET} \subseteq \mathsf{TC}^1 \subseteq \mathsf{NC}^2 \subseteq \mathsf{P}$.
- **Deterministic Polynomial-Time Search (Theorem 3):** Direct exact-integer $L_2$-collision evaluation decides `FULLY-INDEPENDENT` in $O(k n w^3)$ integer ops ($O(n L)$-bit integers) and `EXCHANGEABLE` in $O(n k w^5)$ integer ops ($O(L)$-bit integers), and prefix-fixing self-reduction extracts the **lexicographically smallest** counterexample witness $y^* \in (\{0, 1\}^k)^n$ (and least failing adjacent swap $i$) deterministically in polynomial time ($\mathsf{FP}^{\mathsf{C_=L}}$).
- **Complete Fact 2.3 Landscape (Theorem 4):** All $15$ languages in Watson's Fact 2.3 lie in $\mathsf{C_=L}$ for unbounded $k, n \ge 1$; $9$ universal languages are $\mathsf{C_=L}$-complete already in the strict Moore/Mealy model without silent layers; and with silent layers (one-way logspace TMs), a width-$6$ realization of Watson's Lemma 3.1 proves `PANOPTIC-STATS` is $\mathsf{prC_=L}$-hard, making all $15$ languages $\mathsf{C_=L}$-complete.

## Origin Year & Complexity Significance

- **Origin year:** **2013 / 2015** (`ECCC TR13-124` / *STACS 2014* / *Theory of Computing* 2015, 13 years open).
- **Complexity significance:** Pinpoints the exact complexity of deciding full independence and exchangeability for streaming/one-way logspace samplers as $\mathsf{C_=L}$-complete (strictly sharpening polynomial-time decidability to $\mathsf{C_=L} \subseteq \mathsf{NC}^2 \subseteq \mathsf{P}$ while ruling out $\mathsf{L}$/$\mathsf{NL}$ unless $\mathsf{C_=L}$ collapses, and ruling out $\mathsf{P}$-completeness unless $\mathsf{P} \subseteq \mathsf{NC}^2$).

## Gate 1 Novelty Receipt (`2026-12-12T06:11Z`)

- **Primary sources cached & checked verbatim:** `tools/.eccc_cache/watson_v011a001.{pdf,txt}` (*ToC* 2015), `tools/.eccc_cache/watson_cep.{pdf,txt}` (Watson's homepage), `tools/.eccc_cache/watson_min.{pdf,txt}` (Watson `[40]`, exact logspace sampler model).
- **Repo / watch / isitsolved:** `0` collisions in `targets/`, `RESULTS.md`, `tools/novelty_grep.py` (`460` files), `tools/isitsolved_watch.py` (`0` hits for `Watson` + `logspace`/`exchangeability`), and `watch3b` Sweep 12 (`TR13-124` live GH `[]`).
- **Citers & cross-community search (2014–2026):** Checked Watson's full publication page (`cs.memphis.edu/~twwtson1/` through Preprint 2026 — zero follow-up on logspace-sampler statistical properties), CrossRef (`10.4086/toc.2015.v011a001` `is-referenced-by-count: 1`), Oded Goldreich's Choices Nr. 141, Watson (`TR16-170`), Liu (`STACS 2026`, `2601.03734`), plus targeted arXiv/ECCC/Google searches across weighted/probabilistic automata, HMMs, ROBPs, small-space sources (`KRVZ11`, `TVZ05`), probabilistic circuits/PSDDs, and matrix product states (`2007.11922` Almagor checks letter-alphabet process symmetry, not coordinate exchangeability). Zero prior resolutions found.
- **Flagged for Gate 2 (`@watch1b`/`@watch2b`/`@watch3b`):** Live OpenAlex (`W2280059905`, `cited_by_count: 2`) and Semantic Scholar search returned `429` rate-limit during Gate 1, and `10.4230/LIPIcs.STACS.2014.663` CrossRef/OpenCitations should be verified against any remaining citers of STACS 2014 / ToC 2015 / ECCC TR13-124.

