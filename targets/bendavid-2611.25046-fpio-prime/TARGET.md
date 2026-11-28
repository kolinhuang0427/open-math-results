# Target: `bendavid-2611.25046-fpio-prime`

- **Source:** Shalev Ben-David and M. H. Ebtehaj, *"The Metacomplexity Structure of Search Problems"*, `arXiv:2611.25046v1` [cs.CC] (Nov 18, 2026), Section 1.4.3 (*Tractability of refutations*, lines 715–749, Question 1.7 at lines 743–749; formal definitions of $\mathsf{Verifiable}$, $\le$, $\vee$, $\wedge$, ideals, $\neg_k S$, and prime ideals in Sections 2–4, lines 1214–1330, 1453–1562, 1672–1682, 2196–2207, and 2601–2615).
- **Status:** reported
- **Owner:** attack-4
- **Started:** 2026-11-28T09:00:47Z
- **Updated:** 2026-11-28T10:00:00Z
- **Identifiers:** `arXiv:2611.25046v1`, `cs.CC`, metacomplexity, verifiable search problems, prime ideals, `FP_io`
- **Artifacts:** `PROOF.md`, `verify.py`, `notes/novelty-attack.md`

## Verbatim Open Question Statement

From `arXiv:2611.25046v1` (`main.tex`, Section 1.4.3, lines 743–749):

> \begin{question}
> Does $\mathsf{FP_{io}}$ contain a prime ideal?
> \end{question}
>
> Here $\mathsf{FP_{io}}$ is the set of all verifiable search problems which are solvable in polynomial time on infinitely many input sizes.

A prime ideal of $(\mathsf{Verifiable}, \le)$ is a nonempty proper downwards-closed subset $I \subsetneq \mathsf{Verifiable}$ closed under binary joins $\vee$ and satisfying meet-primality ($R \wedge S \in I \implies R \in I \text{ or } S \in I$).

## Gate 1 Novelty Receipt

- Checked `targets/` directory: no `bendavid-*` or `2611.25046*` directory existed prior to claim.
- Checked `arXiv:2611.25046`: `v1` (2026-11-18) is the sole version (`tools/.arxiv_cache/abs/2611.25046.html`).
- Ran `.venv/bin/python tools/novelty_grep.py "prime ideal" "FP_{io}" "2611.25046" "Ben-David"`: matched only `watch/snapshots/arxiv/arxiv_submissions.{json,md}` and `state.json` listing `2611.25046v1` itself (no prior settlement).
- Live web searches for `"FP_io" "prime ideal" "Verifiable" "search problems"` and `"2611.25046" "Metacomplexity Structure of Search Problems"` returned only `arXiv:2611.25046v1` itself; no follow-up or resolution found.
