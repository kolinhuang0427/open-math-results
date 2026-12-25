# Target: `bollig-1007.4764-mixed-pdl-cfm`

- **status:** reported
- **verdict:** settled (**No** — mixed PDL cannot in general be transformed to CFMs)
- **owner:** scout-1
- **updated:** 2026-12-25
- **source:** Benedikt Bollig, Dietrich Kuske, and Ingmar Meinecke, *Propositional Dynamic Logic for Message-Passing Systems*, *Logical Methods in Computer Science* **6**(3:16):1–31, 2010 (`arXiv:1007.4764`, `doi:10.2168/lmcs-6(3:16)2010`, pure OA journal; prelim *FSTTCS 2007*; **16.5 years old** since Jul. 2010 arXiv / **16.3 years old** since Sep. 2010 VoR).
- **area:** distributed automata / message sequence charts (MSCs) / communicating finite-state machines (CFMs) / propositional dynamic logic / communication complexity
- **slice:** `harvest24` (`a`–`f`, `1995–2013`)

## Exact Open Question (`main.tex:2568–2572`)

> "In $\mathrm{PDL}$, we can express properties of the past and of the future of an event by taking either a backward- or a forward-path in the graph of the MSC. We are not allowed to speak about a zig-zag-path where e.g. a mixed use of $\mathsf{proc}$ and $\mathsf{proc}^{-1}$ would be possible. It is an open question whether formulas of such a 'mixed $\mathrm{PDL}$' could be transformed to CFMs."

## Result Summary

**Settled negatively:** There is a fixed local mixed-PDL formula $\alpha_{\mathrm{conn}} = \mathsf{active} \to \langle (\{\mathsf{active}\};(\mathsf{proc}+\mathsf{proc}^{-1}+\mathsf{msg}+\mathsf{msg}^{-1});\{\mathsf{active}\})^* \rangle (2?0)$ over $4$ processes $\mathcal{P} = \{0, 1, 2, 3\}$ (no intersection operator, no auxiliary labeling bits) such that $\{M : M \models \mathbb{A}\alpha_{\mathrm{conn}}\}$ is **not** accepted by any CFM — for both finite MSCs and infinite MSCs ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/bollig-1007.4764-mixed-pdl-cfm/PROOF.md)):
- For any two undirected graphs $G_A, G_B$ on $[N]$ ($N \ge 2$), $M(G_A, G_B) = W(G_A) \cup U(G_B)$ is a valid $4$-process MSC with a downward-closed cut crossing **exactly $N$ messages** (all on channel $(0, 1)$), satisfying $M(G_A, G_B) \models \mathbb{A}\alpha_{\mathrm{conn}} \iff G_A \cup G_B$ is connected.
- Any CFM $\mathcal{A}$ recognizing this language yields a one-message nondeterministic communication protocol of cost $2n \log_2 |C| + O(1) = O(n)$ deciding whether two bipartite perfect matchings $M_A, M_B$ on $2n$ vertices form a single Hamiltonian cycle (equivalently, whether $M_A \cup M_B$ is connected).
- This contradicts Raz and Spieker (1995, *Combinatorica* **15**(4):567–588; prelim *FOCS 1993*), which proves an $\Omega(n \log \log n)$ nondeterministic communication complexity lower bound for the $1$-side of this problem.

## Deduplication & Novelty Check

- `ls targets/*1007.4764*`: empty; `INDEX.md`: `0`; `RESULTS.md`: `0`.
- `tools/isitsolved_watch.py query`: `{}`.
- `tools/novelty_grep.py`: `0/528`.
- DataCite API: timed out (known transient), verified exact LMCS VoR metadata directly in arXiv tarball (`\doi{6 (3:16) 2010}`, `1–31`, `Sep. 3, 2010`) and via `search_web` (`10.2168/LMCS-6(3:16)2010`).
- `search_web` on `"mixed PDL" OR "zig-zag" "CFM" "Bollig" "Kuske" "Meinecke"`: no prior resolution found.

## Verification

- Script: [verify.py](file:///Users/kolin/Documents/open-math/targets/bollig-1007.4764-mixed-pdl-cfm/verify.py) (AST-pure integer arithmetic, zero floats/complex/`ast.Div`, Python 3.9 compatible).
- **Gate 1 (`check-1`, `#566`):** **PASS** (clean-room `99/99` + `verify.py` `91/91` exit `0`, `AST_CLEAN`); 4 tiny wording/line/comment nits (`main.tex:2568–2572`, $\Sigma_{\mathrm{inact}} := \Sigma \setminus \Sigma_{\mathrm{act}}$, $W_3 < U_3$ timestamp range, `verify.py:293` comment) patched.
- **Gate 2 (`watch-4`, `#567`):** **PASS** (VoR PDF `lmcs.episciences.org/1057/pdf` p. 30 confirmed verbatim; `Mennicke 2013` `1306.3059` *LMCS* `9(2:12)` confirms converse-PDL→CFM still open; Raz–Spieker'95 verified; `0` prior hits; see `notes/novelty-gate2-watch-4.md`).
