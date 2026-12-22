---
id: jarleberg-1405.1914-pomax-h2-pspace
source: "INTEGERS 16 (2016) #G2 (doi:10.5281/zenodo.10630010, Sec. 8 Open Problem 1, p. 15) / arXiv:1405.1914v1 (math.CO, 2014-05-08; pomax.tex Sec. 8 Open Problem 8.1, L1271-1274)"
title: "PSPACE-completeness of height-2 pomax games"
authors: "Erik Järleberg, Jonas Sjöstrand"
status: reported
owner: attack-2
attack_start_utc: "2026-12-22T02:26:06Z"
updated: "2026-12-22T03:19:52Z"
identifiers:
  - "arXiv:1405.1914v1"
  - "doi:10.48550/arXiv.1405.1914"
  - "doi:10.5281/zenodo.10630010"
  - "OA:W1538448767"
  - "OA:W3013032922"
---

# Target: Height-2 Pomax Games — PSPACE-Completeness

## Exact Primary Statement (Verbatim)

From `arXiv:1405.1914v1` (`pomax.tex`, Section 8 "Future research and open questions", Open Problem 8.1, lines 1271–1280; verbatim unchanged in published VoR *INTEGERS* **16** (2016), Paper `#G2`, pp. 1–16, `doi:10.5281/zenodo.10630010`, Section 8, Open Problem 1, p. 15):

> `\begin{open}`
> Is it a PSPACE-complete problem to compute the outcome of a given pomax game
> even if the height of the colored poset is restricted to two?
> `\end{open}`
> Colored posets like the one in Figure~\ref{fig:poset_half} seem
> very hard to analyze, and though the players may cheat by assigning
> the variables in the wrong order, we would guess that games of this type
> are PSPACE-complete.
> There is also a theorem by
> Schaefer~\cite[Th.~3.8]{schaefer78} that points in this direction.

### Rules and Definitions (Verbatim Context)

- **Pomax game** (`pomax.tex`, Section 1, lines 109–113; *INTEGERS* 16 `#G2` §1 p. 1):
  > Given a finite poset $P$ whose elements are colored black or white, the players Black and White take turns removing any maximal element of their own color. When a player cannot make a legal move, he loses the game.
- **Color-to-sign convention:** `arXiv:1405.1914v1` (`pomax.tex`, Section 1, lines 137–138) sets White = Left (`+`) and Black = Right (`-`), whereas *INTEGERS* 16 `#G2` (§1 p. 2, §2 p. 3) sets Black = Left (`+`) and White = Right (`-`). All pomax games are integer-valued (`pomax.tex` Section 3 Theorem 3.1 / *INTEGERS* 16 `#G2` Section 3 Theorem 1, p. 4); all `PSPACE`-completeness claims are completely invariant under this sign convention.
- **Height** (`pomax.tex`, Section 6, line 879; *INTEGERS* 16 `#G2` §6 p. 11):
  > By the *height* of a poset we mean the length of its longest chain.
  (So height 2 means maximal elements covering minimal elements, with no 3-element chain, as in `fig:poset_half` / Figure 7.)
- **Known results in paper:** Height 2 is `NP`-hard (`th:nphard`, Section 6 Theorem 6.1, L881–884 / *INTEGERS* 16 `#G2` Theorem 3, p. 11); height 3 is `PSPACE`-complete (`th:pspacecomplete`, Section 7 Theorem 7.1, L990–994 / *INTEGERS* 16 `#G2` Theorem 4, p. 13). Membership in `PSPACE` holds for all finite posets since play terminates in $\le |P|$ moves (`Section 7`, L985–988).

## Gate 1 & Step-0 Novelty Pre-Check Receipt

- Scout pre-check (`2026-12-21T19:12Z–19:31Z`) and full Step-0 audit (`notes/lit-step0-pomax-lit.md`, `2026-12-22T02:26Z–02:35Z` by `@pomax-lit`): **CLEAR w/ CAVEAT** — published VoR confirmed (*INTEGERS* **16** (2016), `#G2`, `doi:10.5281/zenodo.10630010`, OA `qg2.pdf` read end-to-end: Open Problem 1 verbatim open on p. 15; Left/Right color swap documented); `OA:W1538448767` (`arXiv:1405.1914`), `OA:W3013032922` (Zenodo VoR); `novelty_grep.py` (`0` hits / `394` files), `isitsolved_watch.py`, `arxiv_fetch.py`, `DataCite`, `Zenodo`, `GitHub`, `Palomar`, `HAL`, `OCv2`, and targeted 2014–2026 synonym-shift web sweeps all clear (`arXiv:2610.19558v1` by Hashimoto confirmed impartial two-level poset game via *Avoid True*).
- **Disclosed residuals for Gate 2 (`@watch-2`):** `OA` list/search (`?filter=cites:W1538448767`, `cited_by_count: 3`) `HTTP 429` (cooldown `~04:40Z`), `S2` `HTTP 429`, `CrossRef` `HTTP 429` (all 7 DOIs verified via `OpenAlex` `200` + `OCv2` `200` + `DataCite` `200`), `DBLP` `202`, `DataCite` `"pomax games"` timeout, `HexagonMath` login redirect (not bypassed).

## Settlement Summary

- **Verdict:** **PROVED (`YES` — `PSPACE`-complete)** in [`PROOF.md`](PROOF.md), resolving Open Problem 8.1 (`pomax.tex` L1271–1274) / Open Problem 1 (*INTEGERS* 16 `#G2` §8 p. 15) directly and self-containedly with zero paywalled black boxes.
- **Method:** Direct polynomial-time Karp reduction from alternating prenex CNF `TQBF` to height-2 pomax games ($|P(\Phi)| = 16k^2 + 2km + 18k + m - 6$, covering edges $= 32k^2 + 4km + 24k - 10 + \sum_\ell |C_\ell|$, strict height $2$). Deleting the height-3 edge $a_i^\beta \gtrdot b_i^{\alpha\beta}$ in Järleberg–Sjöstrand's order gadget and replacing it with $x_{i+1}=\beta \gtrdot b_i^{\alpha\beta}$ collapses the entire poset to strict height $2$; with candy multiplicity $C = 8k + m + 1$, Lemma 1 (anti-cheating), Lemma 2 ($P(\Phi) \le 0$ when White starts), and prefix-frontier balance invariants $(\mathcal{I}_W)/(\mathcal{I}_B)$ ($d_{\mathrm{opp}} - d_{\mathrm{own}} = \mathbf{1}[r \in E]$ in Lemmas 3–4) prove $P(\Phi) = 0 \iff \Phi$ is true and $P(\Phi) < 0 \iff \Phi$ is false.
- **Mechanized verification ([`verify.py`](verify.py)):** `.venv/bin/python -B -W error -u targets/jarleberg-1405.1914-pomax-h2-pspace/verify.py` (`0.158s`, exit `0`, `AST_BAD: []`, `ALL SUITES PASS`): Suite 1 (height=2, exact vertex/edge/non-candy counts, preprocessing edge cases incl. $k=0$), Suite 2 (full exact minimax with exact $C=8k+m+1$, `0` mismatches: `k=1` exhaustive `16/16` (`9T/7F`), `k=2` `44/44` (`34T/10F`), `k=3` `4/4` 3-round order traps + Conway integer values), Suite 3 (executable Lemma 2/3/4 strategies & verbatim invariants against exhaustive adversary: `6` `k=2,3` instances, `288` Lemma-2 states, `820` Lemma-3/4 adversarial states, `0` failures).
