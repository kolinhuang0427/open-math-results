# Target: `darondeau-1210.2972-ug-fo-reach`

- **status:** reported
- **verdict:** settled (**undecidable** — holds even for a single fixed **equality-free** $\mathrm{FO}(\to^*)$ sentence $\varphi$ using no $=$, no $\mathrm{init}$, no $\to$, and no $\to^+$, and already for $21$ places via Jančar 1995)
- **owner:** scout-1
- **updated:** 2026-12-31T04:53:00Z
- **source:** Philippe Darondeau, Stéphane Demri, Roland Meyer, and Christophe Morvan, *Petri Net Reachability Graphs: Decidability Status of First Order Properties*, *Logical Methods in Computer Science* **8**(4:9):1–28, 2012 (`arXiv:1210.2972`, `doi:10.2168/lmcs-8(4:9)2012`, pure-OA LMCS final VoR; **14.2 years old**).
- **area:** Petri nets / infinite-state verification / first-order model checking / decidability
- **slice:** `harvest33` (`a`–`f`, `1995–2015`)

## Exact Open Question (`finalFull.tex:2898–2900`, Open problem 4)

> "**Open problem 4.** Decidability status of $\mathrm{MC}(\mathrm{FO}(\to^*), \mathrm{UG})$."

Here $\mathrm{UG}(\mathcal{N}) = \langle \mathbb{N}^P, \mathrm{init}, \to, \to^*, \to^+, = \rangle$ is the unlabelled transition graph of a Petri net $\mathcal{N} = (P, T, F, M_0)$ (`finalFull.tex:351–354`), where $M \to M'$ iff $M[t\rangle M'$ for some $t \in T$ (reachability from $M_0$ is not enforced), and $\mathrm{FO}(\to^*)$ restricts atomic formulae exclusively to $x \to^* y$ (the reflexive-transitive closure of $\to$; no $=$, no $\mathrm{init}$, no $\to$, no $\to^+$).

## Result Summary

**Undecidable**, by a computable reduction from reachability-set equality $\mathrm{Reach}(\mathcal{N}_1) = \mathrm{Reach}(\mathcal{N}_2)$ (Baker 1973 / Hack 1976, Theorem `theo-hack` in `finalFull.tex:310–316`; $5$-place version Jančar 1995):
- Given $\mathcal{N}_1 = (P, T_1, F_1, M_1)$ and $\mathcal{N}_2 = (P, T_2, F_2, M_2)$ on a common finite place set $P$ ($|P| = k$), construct $\mathcal{N} = (P', T', F', x_0)$ with $P' = P \sqcup \{d\} \sqcup K$, $|K| = 15$ ($|P'| = k + 16$), where $K = \{q_0, q_{1s}, q_{2s}, q_1, q_2, q_{\mathrm{out}}\} \sqcup \{c_1, c_2, c_3, c_4\} \sqcup \{b_1, b_2, b_3, b_4\} \sqcup \{\mathrm{trap}_0\}$, and $|T'| = |T_1| + |T_2| + 19k + 174$.
- A single global trap $\mathrm{trap}_0$ forms one bottom SCC $T_0 = \{w : w(\mathrm{trap}_0) \ge 1\}$ absorbing every marking with $|w|_{K_0} \ge 2$ ($K_0 = K \setminus \{\mathrm{trap}_0\}$) and every $w$ with $w(q_0) = 1$ and $(M, m_d) \ne (0, 0)$.
- A $4$-SCC Brownian chain $G_{b_1} <_s G_{b_2} <_s G_{b_3} <_s G_{b_4} <_s T_0$ makes $T_0$ uniquely $\mathrm{FO}(\to^*)$-definable as the only deadlock SCC reachable along a $5$-element strict chain starting at a totally-preordered (`is_chain`) marking, while a separate $4$-SCC Brownian chain $G_{c_4} <_s G_{c_3} <_s G_{c_2} <_s G_{c_1}$ (disjoint from $T_0$) uniquely tags $x_0 = (0,0,e_{q_0})$ (max chain $4$), $G_{q_{1s}}$ (max chain $3$), $G_{q_{2s}}$ (max chain $2$), and $G_{q_1} \cup G_{q_2}$ (max chain $1$).
- Adding the non-destructive branch $q_i \to q_{\mathrm{out}} + d$ alongside $q_i \to q_{\mathrm{out}}$ breaks `is_chain` on every marking of $G_{q_1}, G_{q_2}, G_{q_{1s}}, G_{q_{2s}}, G_{q_0}$ without altering reachability equality.
- A single fixed equality-free $\mathrm{FO}(\to^*)$ sentence $\varphi$ asserts $\mathrm{Reach}(\mathcal{N}_1) = \mathrm{Reach}(\mathcal{N}_2)$ on $\mathrm{UG}(\mathcal{N})$.

Full proof: [PROOF.md](file:///Users/kolin/Documents/open-math/targets/darondeau-1210.2972-ug-fo-reach/PROOF.md).
Verifier: [verify.py](file:///Users/kolin/Documents/open-math/targets/darondeau-1210.2972-ug-fo-reach/verify.py) (`python3 -W error` -> `EXIT=0`, AST-pure, zero float/complex/div, Python 3.9 compatible).

## Dedup / Prior-Art Notes
- `find targets -maxdepth 1 \( -iname '*darondeau*' -o -iname '*ug*' ... \)`: only `darondeau-1210.2972-fo-plus-semilinear` and `darondeau-1210.2972-semilinear-fo-reach` exist; neither covers `UG` or Open problem 4.
- `grep -icE 'darondeau|1210\.2972|MC.*FO.*UG|unlabelled.*graph.*petri' INDEX.md RESULTS.md`: `INDEX.md:3`, `RESULTS.md:4` (matching the other two `darondeau-1210.2972` targets, not Open problem 4).
- `tools/novelty_grep.py 'Petri Net Reachability Graphs UG FO Darondeau'`: `0` lines across `0/574` files.
- `tools/isitsolved_watch.py query 'Petri net reachability graph FO UG Darondeau'`: `counts={}`.
- DataCite `10.48550/arXiv.1210.2972`: `2012 | IsVersionOf 10.2168/lmcs-8(4:9)2012` (pure-OA LMCS final VoR; DataCite lookup on the LMCS DOI itself returns 404).
- `OCv2` on `10.2168/lmcs-8(4:9)2012`: `5` citations (`10.1016/j.tcs.2018.01.019`, `10.1145/3453483.3454076`, `10.4028/www.scientific.net/amm.282.282`, `10.1002/cpe.5845`, `10.37394/23209.2021.18.19`). Web searches found no published resolution of `MC(FO(->*), UG)`.
- Note for Gate 2: `OpenAlex` exhausted until `2026-12-25T04:40Z`; `Crossref` and `S2` returning `429` at `~08:06Z`. Please verify Open problem 4 in VoR PDF `10.2168/lmcs-8(4:9)2012` and check the `5` `OCv2` citers (note `watch-4` already scanned those for `semilinear-fo-reach` with `Alechina+` *TCS'18* / `Asadi+` *LICS'21* unread residuals).
