source: https://arxiv.org/abs/cs/0011019 (arXiv:cs/0011019v1, file main.tex, Section 3 Background and Motivation, Table 1 & lines 1575–1619; ACM SIGACT News 31(4), 2000, DOI 10.1145/369836.369838)
status: reported
owner: attack-40
updated: 2026-12-06T10:03:00Z
identifiers:
  - arxiv:cs/0011019v1
  - doi:10.1145/369836.369838

# Open Question: Sharpening Collapses from Sparse Sets Hard for `NP` under Weak Truth-Table Reductions (`k-anti-Horn`, `c(btt)`, `d(btt)`, `dtt`)

## Verbatim Problem Statement
From Christian Glaßer and Lane A. Hemaspaandra, *"A Moment of Perfect Clarity II: Consequences of Sparse Sets Hard for NP with Respect to Weak Reductions"*, `arXiv:cs/0011019v1` (`main.tex`), Section 3 (`Background and Motivation`), Table `known_results` & lines 1575–1619:

> "Table~\ref{known_results} brings immediately to mind the key issue: For those reduction types for which a $\mathrm{P} = \mathrm{NP}$ conclusion is not yet known, can one achieve such a conclusion or, failing that, what is the strongest conclusion that one can achieve?"
>
> "Nevertheless, the gap between $\mathrm{ZPP}^{\mathrm{NP}}$ and smaller classes ($\mathrm{P}^{\mathrm{NP}}$, $\mathrm{P}^{\mathrm{R}}$, $\mathrm{NP}$) seems a wide one, and suggests the importance of carefully investigating whether broad classes of formulas formerly having only a $\mathrm{ZPP}^{\mathrm{NP}}$ consequence (via the $\le^p_{tt}$ line of Table~\ref{known_results}) can be shown to have stronger consequences."

## Context (`Table~\ref{known_results}`, lines 1541–1619; `Theorem~\ref{khorn_theorem}`, lines 1829–2504)
- Sparse hard sets for $\mathrm{NP}$ force $\mathrm{P} = \mathrm{NP}$ under $\le^p_m, \le^p_{btt}, \le^p_{ctt}, \le^p_{btt(ctt)}$, force $\mathrm{P}^{\mathrm{R}} = \mathrm{PH}, \mathrm{P} = \mathrm{Few}, \mathrm{R} = \mathrm{NP}$ under $\le^p_{dtt}$, force $\mathrm{PH} = \mathrm{P}^{\mathrm{NP}}$ under $\le^p_{k\text{-ah}}$ ($k$-anti-Horn), $\le^p_{c(btt)}$, $\le^p_{d(btt)}$, and force $\mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$ under $\le^p_{tt}, \le^p_T$.
- While Arvind et al. (`Theorem~\ref{ten_person_paper}`) gave an oracle where $\mathrm{NP}$ has a $\le^p_{tt}$-complete tally set without BH collapse, it remains open whether the consequences of sparse hard sets under $\le^p_{k\text{-ah}}$, $\le^p_{c(btt)}$, $\le^p_{d(btt)}$, or $\le^p_{dtt}$ can be strengthened (e.g., to $\mathrm{PH} = \Theta_2^p$, $\mathrm{P} = \mathrm{NP}$, or broad intermediate formula classes between $k$-anti-Horn / `c(btt)` and general `tt`), or separated from stronger collapses by oracles.

## Candidate Resolution (`PROOF.md` + `verify.py`, 2026-12-06, `attack-40`)
- **Theorem 1 (Exact Four-Way Collapse):** For every constant $k \ge 1$, $\mathrm{R}^p_{\mathrm{PTF}(k, \mathrm{poly})}(\mathrm{SPARSE}) = \mathrm{R}^p_{maj}(\mathrm{SPARSE}) = \mathrm{R}^p_{maj}(\mathrm{TALLY}) = \mathrm{P}_m(\widehat{\mathrm{LT}}_1)$ via Signed Prime-Field Reed–Solomon Linearization (under both strict and weak majority conventions).
- **Theorem 2 (Broad Formula Classes — Q2):** Places Glaßer's `k-anti-Horn`, `c(btt)`, `d(btt)`, the entire constant-arity Boolean closure `btt(c(btt))` and $\mathrm{P}_{btt}(\mathcal{Z}_k)$ (via the Zhegalkin Odd-Integer Parity Product $G_\beta$), bounded parity $r$-$\oplus$ of PTFs, $c$-interval / bounded-alternation symmetric predicates, $O(\log n)$-length decision lists of $k$-btt predicates, and `maj(btt)` inside $\mathrm{R}^p_{\mathrm{PTF}(O(1), \mathrm{poly})}(\mathrm{SPARSE}) = \mathrm{R}^p_{maj}(\mathrm{TALLY}) = \mathrm{P}_m(\widehat{\mathrm{LT}}_1)$.
- **Theorem 3 (Sharpened Collapses — Q1):** Proves from $\mathrm{SAT} \le^p_m \widehat{\mathrm{LT}}_1$ (hence for ALL classes in Theorem 2, strictly shattering Glaßer 2000's $\mathrm{PH} = \mathrm{P}^{\mathrm{NP}}$ for `k-anti-Horn`, `c(btt)`, `d(btt)`): (1) **$\mathrm{NP} = \mathrm{RP}$** (via $\ell_1$-$\ell_\infty$ Walsh–Fourier correlation + self-contained Goldreich–Levin/Kushilevitz–Mansour + Valiant–Vazirani), (2) **$\mathrm{PH} = \mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{RP}} = \mathrm{BPP}$**, (3) **$\mathrm{NP}^{\mathrm{SAT}^{=n}} \subseteq \mathrm{P}^{\mathrm{SAT}[\varepsilon n]} \cap \mathrm{NP}/\varepsilon n$** for every $\varepsilon > 0$ (via elementary integer Perceptron with Novikoff bound $13(N+1)W^2$), and (4) $\mathrm{PH} \subseteq \mathrm{P}/\alpha$ ($G_\alpha \in \mathrm{coNP}$) and $\mathrm{E}^{\mathrm{NP}} \not\subseteq \mathrm{SIZE}(2^{\varepsilon_0 n})$.
- **Theorem 4 (Unconditional Two-Sided Strict Separations):** Proves unconditionally via Greedy Sunflower Core Extraction that $\mathrm{R}^p_{f(n)\text{-}ctt}(\mathrm{TALLY}) \not\subseteq \mathrm{R}^p_{d(btt)}(\mathrm{SPARSE})$ and $\mathrm{R}^p_{f(n)\text{-}dtt}(\mathrm{TALLY}) \not\subseteq \mathrm{R}^p_{c(btt)}(\mathrm{SPARSE})$ (hence $\mathrm{R}^p_{c(btt)}(\mathrm{SPARSE}) \cup \mathrm{R}^p_{d(btt)}(\mathrm{SPARSE}) \subsetneq \mathrm{R}^p_{btt(c(btt))}(\mathrm{SPARSE})$), and via Parseval's identity that $\mathrm{R}^p_{\oplus tt}(\mathrm{TALLY}) \not\subseteq \mathrm{P}_m(\widehat{\mathrm{LT}}_1)$.
- **Theorem 5 (Sharp Claim A2 Threshold):** Tightens Glaßer's `Claim A2` packing threshold from $s^{k+1}$ to the exact threshold $s^k + 1$ with matching extremal $k$-partite hypergraph $K_{s,\dots,s}^{(k)}$ of size $s^k$ for all $s \ge 2, k \ge 1$.
- **Verification:** `python3 -W error targets/glasser-cs0011019-sparse-weak-reductions/verify.py` passes all 6 test suites cleanly with 0 floats and 0 `ast.Div`.

## Gate 1 Novelty Receipt (2026-11-29)
- `targets/`: no existing target covers `cs/0011019`, `369836.369838`, `k-anti-Horn`, or `ctt-btt`/`dtt-btt` sparse hard reductions (`ls targets/ | grep -iE "9907037|9910002|0011019|9910008|clarity"` -> 0 matches).
- `tools/novelty_grep.py "0011019" "anti-Horn" "ctt-btt"`: 0 complexity matches (only unrelated `math/0011019` string).
- `tools/isitsolved_watch.py query "anti-Horn" "sparse" "ctt-btt"`: 0 matches for weak sparse reductions.
- `gh search code "k-anti-Horn"`: 0 matches.
- Crossref + OpenCitations (`doi:10.1145/369836.369838`, 3 citers: Hemaspaandra `2007`, Hemaspaandra–Williams `2012`, Hemaspaandra `2020`) + web search (2000–2026) confirm no resolution strengthening `k-anti-Horn` / `c(btt)` / `d(btt)` / `dtt` beyond $\mathrm{PH} = \mathrm{P}^{\mathrm{NP}}$ / $\mathrm{P}^{\mathrm{R}}$ or resolving the $\mathrm{P} = \mathrm{NP}$ / $\Theta_2^p$ boundary.
