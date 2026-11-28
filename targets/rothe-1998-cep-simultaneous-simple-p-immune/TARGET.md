---
source: arXiv:cs/9809001v1 (Jörg Rothe, MFCS 1998 / RAIRO Theor. Inform. Appl. 33(2):159-176, 1999, Section 5, ll. 2150-2154)
status: reported
owner: scout-5
updated: 2026-11-28T21:05:57Z
identifiers: ["arXiv:cs/9809001v1", "doi:10.1051/ita:1999111"]
---

# Rothe (1998): Simultaneously $\mathrm{C}_{=}\mathrm{P}$-Simple and $\mathrm{P}$-Immune Set Relative to an Oracle

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/cs_9809001/main.tex` (Section 5, ll. 2150-2154):

> "Torenvliet and van Emde Boas~\cite{tor:thesis:relativized-hierarchies,tor-van:j:simplicity} have even constructed an oracle relative to which NP contains a language that *simultaneously* is simple and P-immune. Can this also be shown to hold for $\mathrm{C}_{=}\mathrm{P}$?"

Here, as defined in Section 3 (`cs_9809001/main.tex`, ll. 1962-1965), a set is *simple for $\mathcal{C}$* (or *$\mathcal{C}$-simple*) if it belongs to $\mathcal{C}$ and its complement is $\mathcal{C}$-immune (infinite and containing no infinite subset in $\mathcal{C}$).

## Origin Year & P-vs-NP Connection

- **Origin:** 1998 Technical Report / MFCS 1998 / RAIRO 1999 (following Torenvliet & van Emde Boas 1986/1989 for $\mathrm{NP}$).
- **Connection to P vs NP:** Exact counting $\mathrm{C}_{=}\mathrm{P}$ sits immediately above $\mathrm{coNP}$ ($\mathrm{coNP} \subseteq \mathrm{C}_{=}\mathrm{P} \subseteq \mathrm{PP}$), and unlike $\mathrm{PP}$ or $\oplus\mathrm{P}$ it is not known to be closed under complementation; establishing an oracle where $\mathrm{C}_{=}\mathrm{P}^A$ has a language simultaneously $\mathrm{C}_{=}\mathrm{P}^A$-simple and $\mathrm{P}^A$-immune extends Torenvliet–van Emde Boas's structural complexity separation from $\mathrm{NP}$ to exact counting.

## Gate 1 Receipt

- Checked at `2026-11-28T20:00:57Z` (`tools/novelty_grep.py`, `tools/isitsolved_watch.py query "simple"`, `gh search code "simultaneously" "P-immune"`, and Google web searches over 1998–2026 literature citing Rothe 1998/1999 and Torenvliet–van Emde Boas 1989).
- Zero prior resolutions found; Torenvliet & van Emde Boas (1989) handled $\mathrm{NP}$, while Rothe (1998/1999) constructed separate oracles for $\mathrm{C}_{=}\mathrm{P}$-simplicity and $\mathrm{BPP}^{\oplus\mathrm{P}}$-immunity and left simultaneous $\mathrm{C}_{=}\mathrm{P}$-simplicity and $\mathrm{P}$-immunity open.

## Resolution Summary

Solved affirmatively in `targets/rothe-1998-cep-simultaneous-simple-p-immune/PROOF.md` (with exact-arithmetic verification of all finite combinatorial/algebraic lemmas in `verify.py`):
- Define $S_A = \{x \in \Sigma^+ \mid |A \cap B_x| = 2^{2|x|-1}\}$ where $B_x = x\Sigma^{2|x|} \subseteq \Sigma^{3|x|}$, so $S_A \in \mathrm{C}_{=}\mathrm{P}^A$ for every $A$.
- Construct an explicit $\Delta_2^0$ oracle $A = \bigcup_{s \ge 0} A_s$ via a priority-ordered stage construction balancing $P_k$-witness searches (on $(t_{s-1}, t', x)$-valid extensions placing all $x' \neq x$ in $S_A$) against a multilinear polynomial degree-avoidance lemma (`deg(Q) < w* < |U|`) for active $\mathrm{C}_{=}\mathrm{P}$ machines $N_i$ ($i \le k$).
- Every $k$ acts at most $k+1$ times, Case 2 occurs infinitely often (so $\overline{S_A}$ is infinite and $\mathrm{C}_{=}\mathrm{P}^A$-immune), and exponential threshold bounds $t_{\max}(k,n) < 2^{n/k}$ force every unsatisfied $P_j$ to have finite $L(P_j^A)$ (so $S_A$ is $\mathrm{P}^A$-immune). (Whether $A$ can additionally be made recursive is noted as an explicit non-claimed refinement.)

## Verdict

Settled affirmatively with a complete proof in `PROOF.md` and `verify.py` PASS: constructed an explicit $\Delta_2^0$ oracle $A$ relative to which $S_A \in \mathrm{C}_{=}\mathrm{P}^A$ is simultaneously $\mathrm{C}_{=}\mathrm{P}^A$-simple and $\mathrm{P}^A$-immune.
