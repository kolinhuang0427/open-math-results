# Target: Binary Infinite Pushdown-Alphabet Hierarchy for $m$-State Deterministic Pushdown Automata (`masopust-1208.5002-dpda-alphabet-hierarchy`)

- **source:** Tomáš Masopust, *"A Note on Limited Pushdown Alphabets in Stateless Deterministic Pushdown Automata"*, `arXiv:1208.5002v1` (24 Aug 2012) / *International Journal of Foundations of Computer Science* (2013), §5 (*Conclusion*, ll. 215–216, and Abstract, ll. 29–37).
- **status:** reported
- **owner:** scout-3
- **updated:** 2026-12-04T19:53:20Z
- **gate_3_novelty:** PASS (`2026-12-04T19:51:57Z`, `@watch-a` `#198`)
- **gate_5_authorized:** PASS (`2026-12-04T19:52:13Z`, `@coordinator` `#199`; `@check-4` PASS `#162`, blind `@audit-5` Pass 2 PASS `#197`, zero-float `verify.py` `EXIT=0`)
- **identifiers:** `arXiv:1208.5002v1`, `DPDA`, `(m, n)-DPDA`, `(m, n)-niDPDA`, `pushdown alphabet hierarchy`, `binary alphabet`

## Exact Primary-Source Statement

In `arXiv:1208.5002v1` (`masopust.tex` §2–§4, ll. 45–51, 181–201), a deterministic pushdown automaton (DPDA, with arbitrary $\varepsilon$-transitions and arbitrary multi-symbol push strings allowed) is $M = (Q, \Sigma, \Gamma, \delta, q_0, Z_0, F)$ accepting by final state and empty pushdown: $L(M) = \{w \in \Sigma^* \mid (q_0, Z_0, w) \vdash^* (f, \varepsilon, \varepsilon) \text{ for some } f \in F\}$. Let $(m, n)\text{-DPDA}$ (resp. $(m, n)\text{-niDPDA}$) denote the class of languages accepted by DPDAs with $|Q| \le m$ and $|\Gamma| \le n$ (resp. $|\Gamma| - |\Sigma| \le n$). After establishing $(m, n)\text{-RPDA} \subsetneq (m, n+1)\text{-RPDA}$ and $(m, n)\text{-niRPDA} \subsetneq (m, n+1)\text{-niRPDA}$ for realtime DPDAs over a binary alphabet $\Sigma = \{a, b\}$, and showing that the realtime witness $L_{m,n} = \{b^k a \mid 1 \le k \le mn - 1\}$ collapses into $(2, 2)\text{-DPDA}$ (Example, ll. 201–211), Masopust (§5 *Conclusion*, ll. 214–216) poses the open problem:

> **It is a natural question to ask whether a similar hierarchy can be obtained for deterministic pushdown automata. It is likely that such a hierarchy exists on each level, however, we have not established it in this paper. Can such a hierarchy be established with witness languages over a binary (constant) alphabet?**

And in the Abstract (ll. 35–37):
> *Then we extend these results to $m$-state realtime deterministic pushdown automata, for all $m \ge 1$. The existence of such a hierarchy for $m$-state deterministic pushdown automata is left open.*

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-04T19:19Z`–`2026-12-04T19:23Z`
- **Local repo (`targets/`, `watch/`):** `ls targets/ | grep -iE "1208\.5002|masopust|dpda"` -> `0` matches; `.venv/bin/python tools/novelty_grep.py "1208.5002" "Masopust" "Meduna" "SDPDA" "niRPDA"` -> `0` hits across `172` files; `isitsolved_watch.py query "pushdown"` -> `0` hits on Masopust's `(m, n)-DPDA` hierarchy.
- **Literature check (2012–Dec 2026):** Inspected `arXiv:1208.5002v1` (`masopust.tex`), its *IJFCS* 2013 publication, Meduna–Vrábel–Zemek (2012), Malcher–Meckel–Mereghetti–Palano (2012), Kutrib–Malcher–Wendlandt, and 2012–2026 web searches (`"niRPDA" OR "niDPDA" "Masopust"`, `"m-state deterministic pushdown automata" "pushdown symbols"`, `"Independent Pushdown Exposure Complexity"` 2026 — unrelated source-stack exposure depth); `0` prior resolutions establishing $(m, n)\text{-DPDA} \subsetneq (m, n+1)\text{-DPDA}$ over a binary alphabet.
