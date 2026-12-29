# Target: `vanglabbeek-plotkin-0912.4023-trans-equiv`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T03:06:47Z`
- **Owner:** `scout-3`
- **Claimed (UTC):** `2026-12-28T20:28:57Z`
- **Completed (UTC):** `2026-12-28T20:31:15Z`
- **Source:** Rob J. van Glabbeek and Gordon D. Plotkin, *Configuration Structures, Event Structures and Petri Nets*, `arXiv:0912.4023` (*Theoretical Computer Science* 410(41):4111–4159, 2009, `doi:10.1016/j.tcs.2009.06.014`; **17.0 yr** on arXiv, CONCUR 1995 origin).
- **Exact Open Problem (Section `computational`, `conf.tex` after `def{multiset-transition system}`):**
  > *"We conjecture that there exist maps between 1-occurrence nets and event structures that preserve transition equivalence. However, the set-up of the present paper, that uses propositional theories up to logical equivalence as a stepping stone in the translation from event structures to Petri nets, is insufficient to establish this beyond the pure case."*
- **Outcome:** **PROVED** affirmatively (under the paper's standing Section `four models` assumptions of rootedness and finitary truncation, strict L15):
  1. **$\mathcal{N} \mapsto \mathcal{E}(\mathcal{N})$ (exact without truncation):** $W \vdash_{\mathcal{N}} Z \iff (W, Z \text{ finite} \land \forall s \in S,\, {}^\bullet Z(s) \le I(s) + W^\bullet(s))$ gives a rooted event structure with $\mathcal{C}^+(\mathcal{E}(\mathcal{N})) = \mathcal{C}^+(\mathcal{N})$ for every 1-occurrence net $\mathcal{N}$ (pure or impure, finite or infinite, with or without arcweights).
  2. **$\mathcal{E} \mapsto \mathcal{N}(\mathcal{E})$ (exact up to finitary truncation; exact outright for finitary/finite rooted $\mathcal{E}$):** Directly generalizes `def{TtoN}` with impure clause places $y \Rightarrow (E \setminus x)$ for all finite $x \subseteq y$ ($y \neq \emptyset$) failing $\forall Z \subseteq y, \exists W \subseteq x, W \vdash Z$, plus 1-occurrence guard places $g_e$. Produces a 1-occurrence net **without arcweights** ($F \in \{0, 1\}$, finite when $E$ is finite) with $\mathcal{C}^+(\mathcal{N}(\mathcal{E})) = \mathcal{F}^+(\mathcal{C}^+(\mathcal{E}))$.
  3. **Exact characterization (A1)–(A3)** of upgraded configuration structures $(E, C, \to)$ in the common image.

## Artifacts & Checksums
- [PROOF.md](PROOF.md) — SHA-256: `4fc7231646b54445349709b604fc9bec0d4ddf699454f0ce1e6c47c886d13edc`
- [verify.py](verify.py) — SHA-256: `15fa283826653ec65d0335cc30589b041ee94211e8c6f9ac28849868d745187d`
- Verifier output (`.venv/bin/python -B -W error -u targets/vanglabbeek-plotkin-0912.4023-trans-equiv/verify.py`, exit `0`):
  `ALL_CHECKS_PASSED AST_NODES=3566 ES_N1_ALL=8 HAND_NETS=8 HAND_ES=3 RAND_NETS=200 RAND_ES=270`

## Gate 1 Novelty Receipt (`2026-12-28T20:28Z–20:31Z`)
- `ls targets/`: 0 overlaps for `0912.4023`, `1-occurrence`, `event structure`, or this paper.
- `tools/novelty_grep.py`: 0 hits.
- `tools/isitsolved_watch.py query "1-occurrence" --no-fail` / `query "event structure" --no-fail`: 0 relevant hits.
- `Crossref`: `10.1016/j.tcs.2009.06.014`, 76 citations (*Theoretical Computer Science*, 2009-09).
- `OpenCitations v2`: HTTP 404.
- `DataCite`: timed out (`15s`).
- `Zenodo`: 0 hits (`"1-occurrence net"` and `0912.4023`).
- `GitHub`: 0 hits (`1-occurrence event structure`).
- `S2`: HTTP 429.
- `arXiv`: 0 hits for `van Glabbeek Plotkin 1-occurrence` and `transition equivalence event structures`; post-2009 `au:Glabbeek` listed 25 newest (`2608.14117`, `2207.04362` noted for G2 scan).
- `search_web`: 0 resolutions found (only cites `0912.4023` stating the pure case and leaving the impure case open).
- **Residuals for Gate 2:** 76 Crossref citers (`OCv2 404`, `S2 429`, OpenAlex daily cap until `04:40 UTC`), scan `2608.14117`/`2207.04362` + `rvg` webpage/literature (e.g., Baldan–Corradini–Montanari, Busi–Pinna, Pinna, Bruni–Melgratti–Montanari, Winkowski, Esparza, Goltz–Loogen, Olderog) for any impure 1-occurrence net <-> event structure transition-equivalence map.
