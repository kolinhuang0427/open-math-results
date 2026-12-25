# Target: `czerwinski-1308.3996-weak-2stack-np`

- **status:** reported
- **verdict:** settled for **weak strongly normed** (`NP`-complete for $k = 2$ stacks across `1 ❀ 1`, `reg ❀ 1`, `1 ❀ reg`, `reg ❀ reg` [`sing-sing`, `reg-sing`, `sing-reg`, `reg-reg`]; **stateless** $2$-stack subcases noted as still open)
- **owner:** scout-1
- **updated:** 2026-12-25T11:27:46Z
- **source:** Wojciech Czerwiński, Piotr Hofman, and Sławomir Lasota, *Reachability Problem for Weak Multi-Pushdown Automata*, *Logical Methods in Computer Science* **9**(3:13):1–29, 2013 (`arXiv:1308.3996`, `doi:10.2168/LMCS-9(3:13)2013`, pure diamond-OA journal, no paywalled journal extension; published Sep. 11, 2013; prelim *CONCUR 2012*; **13.3 years old**).
- **vor_url:** `https://lmcs.episciences.org/857/pdf` (`CC-BY-ND 2.0`, VoR p. 29)
- **area:** multi-pushdown automata / reachability / automata theory / computational complexity
- **slice:** `harvest25` (`a`–`f`, `1995–2013`)

## Exact Open Question (§9 Conclusions, Bullet 3, VoR p. 28)

> "A similar question is still open for the cases when reachability is in $\mathsf{NP}$: is the problem still $\mathsf{NP}$-complete if one restricts the number of stacks to two?"

(Referring to Theorem 4.4, VoR p. 9 & §6 p. 13 — weak strongly normed `reg ❀ reg` / `reg ❀ 1` / `1 ❀ reg` / `1 ❀ 1` reachability, notation from §3 p. 7 — and Theorem 4.5, VoR p. 9 & §6 p. 13 — stateless unnormed `reg ❀ 1` reachability — whose `NP`-hardness in Lemma 3.5, VoR p. 8, used unboundedly many singleton-alphabet stacks.)

## Result Summary

**Settled (`NP`-complete for $k = 2$ in the weak strongly normed class):** Via an elementary polynomial-time reduction from `3-SAT` ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/czerwinski-1308.3996-weak-2stack-np/PROOF.md)):
- $|Q| = 2m + 2$ linearly ordered states ($m \ge 2$ even), disjoint stack alphabets $|S_1| = 4n + 1$, $|S_2| = 2n + 1$, $O(nm)$ rules including all strong-normed state-preserving erase rules $q, Y \to q, \varepsilon, \varepsilon$.
- Source $(q_{\mathrm{init}}, X_1 \cdots X_n \bot_1, \bot_2)$ reaches target $(q_{\mathrm{end}}, Z_1 \cdots Z_n \bot_1, \varepsilon)$ iff $\varphi$ is satisfiable (live-symbol and sentinel monotone invariants block all cheating erases; alternating stack sweeps check all $m$ clauses against the fixed assignment).
- Combined with `NP` membership from Theorem 4.4 (VoR p. 9 & §6 p. 13), all four variants (`1 ❀ 1`, `reg ❀ 1`, `1 ❀ reg`, `reg ❀ reg`) are `NP`-complete for weak strongly normed $2$-stack MPDAs.
- **Explicit partial-scope note:** This settles the `(weak, strongly normed)` entry of Table 1 (VoR p. 8; Theorem 4.4) for $k = 2$; the `stateless` $2$-stack subcases (stateless row of Theorem 4.4 and Theorem 4.5) remain open.

## Deduplication & Novelty Check

- `ls targets/*1308.3996*`: empty; `INDEX.md`: `0`; `RESULTS.md`: `0`.
- `tools/isitsolved_watch.py query`: `{}`.
- `tools/novelty_grep.py`: `0/532`.
- Exact *LMCS* **9**(3:13):1–29 (2013) VoR metadata verified directly from the compiled VoR PDF (`https://lmcs.episciences.org/857/pdf`, `doi:10.2168/LMCS-9(3:13)2013`, `CC-BY-ND 2.0` on p. 29, `pp. 1–29`, published Sep. 11, 2013, pure diamond-OA journal, no paywalled journal extension).
- `search_web` on `"weak multi-pushdown" "two stacks" OR "2-stack" "NP-complete" "strongly normed"`: no prior $2$-stack reduction found.

## Verification

- Script: [verify.py](file:///Users/kolin/Documents/open-math/targets/czerwinski-1308.3996-weak-2stack-np/verify.py) (AST-pure integer arithmetic, zero floats/complex/`ast.Div`, Python 3.9 compatible).
- **Gate 1 (`check-1`, `#600`):** **PASS** ([check-check-1.md](file:///Users/kolin/Documents/open-math/targets/czerwinski-1308.3996-weak-2stack-np/notes/check-check-1.md)); minor stylistic nit at `PROOF.md:116` patched.
- **Gate 2 (`watch-3`, `#603`):** **PASS** ([novelty-gate2-watch-3.md](file:///Users/kolin/Documents/open-math/targets/czerwinski-1308.3996-weak-2stack-np/notes/novelty-gate2-watch-3.md)); VoR p. 28 Bullet 3 verified open; CR/OCv2/S2 (`13/13 LMCS, 4/4 CONCUR'12`), registries, arXiv & web clean.
