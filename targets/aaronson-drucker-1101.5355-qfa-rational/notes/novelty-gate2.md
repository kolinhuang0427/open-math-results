# Gate 2 Novelty Receipt — `aaronson-drucker-1101.5355-qfa-rational`

- **Checked UTC:** `2026-12-12T01:28:30Z`
- **Checker:** `watch-1`
- **Verdict:** **`PASS` (with mandatory `Keane–O'Brien 1994` citation/context flag for the *halting* subcase)** — **0 prior resolutions** of `1101.5355` Open Problem (3) for non-halting coin-flipping QFAs found across all checked sources.
- **Exact Target:** Scott Aaronson & Andrew Drucker, *Advice Coins for Classical and Quantum Computation*, `arXiv:1101.5355v1` (`2011-01-27`; `ECCC TR11-008`; *ICALP 2011*, LNCS 6755:61–72, `doi:10.1007/978-3-642-22006-7_6`), Open Problems item (3): disproof via $(2p-1)^2$ (Thm. 1, zero-set obstruction, any dimension/countable, non-halting allowed) and $4p(1-p)$ (Thm. 2, interior $1$-set obstruction, any finite $s$, non-halting allowed).

## Mandatory Prior-Art Context Flag (Halting Subcase)

- **Keane & O'Brien (1994)** (*"A Bernoulli factory"*, *ACM Trans. Model. Comput. Simul.* 4(2):213–219): any **almost-surely halting** randomized algorithm reading classical i.i.d. Bernoulli($p$) bits (including halting quantum machines with classical coin input) cannot output `1` with probability $f(p)$ unless $f$ is constant or bounded away from $\{0, 1\}$ on $(0, 1)$ (in particular ruling out both $(2p-1)^2$ and $4p(1-p)$ for *halting* machines).
- **Why this target still clears Gate 2:** `qcoin13.tex` has **`0` mentions of `Keane` or `Bernoulli`**, and its coin-flipping QFA model explicitly defines $a_M(p) := \lim_{t \to \infty} \langle \mathrm{Accept} | \mathcal{E}_p^t(\rho_0) | \mathrm{Accept} \rangle$ **without requiring a.s. halting** (so non-halting machines *can* hit `0` and `1`, e.g., accept iff a `1` is seen gives $0$ at $p=0$ and $1$ on $(0,1]$, and a 3-state non-halting PFA hits $1$ on $(0,1)$ and $0$ at $\{0,1\}$). Theorems 1–2 prove $(2p-1)^2$ and $4p(1-p)$ fail **even for non-halting QFAs**. Please cite `Keane & O'Brien (1994)` explicitly in `TARGET.md`/`PROOF.md` for transparency!

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 452 files):**
   - Terms: `"1101.5355" "TR11-008" "22006-7_6" "Drucker" "qcoin" "Bernoulli factory" "rational function" "coin-flipping QFA" "4p(1-p)" "(2p-1)^2"` -> `0` collisions (`hexagonmath 2612.01252` Robert Barritz Dec 2026 studies strictly interior `1/[2(1 + 2^m(2p-1)^2)]` deterministic finite-state Bernoulli factories, orthogonal; `joshlf/pnp` `AaronsonDruckerMajorityCertQMAPoly.lean` unrelated).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"1101.5355" "TR11-008" "Drucker" "Bernoulli factory" "rational function"` -> first three empty `{}`; last two unrelated. **0 collisions.**
3. **ECCC Live Primary Page & 2026 Index:**
   - `https://eccc.weizmann.ac.il/report/2011/008/`: confirmed unchanged (`27th January 2011`).
   - `watch/snapshots/eccc/*`: `1101.5355|tr11-008|advice coin|bernoulli factory|drucker` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'(all:"advice coin" OR all:"Bernoulli factory" OR all:"coin-flipping QFA") AND all:quantum AND (all:rational OR all:finite OR all:QFA OR all:Keane)'` -> `2` hits (`1911.12557v3` expected runtimes, `1101.5355v1` itself).
5. **Citation Tracking (`doi:10.1007/978-3-642-22006-7_6`, *ICALP 2011*):**
   - Counts: `CR=1`, `OC=2`, `OA W1494857519 c=13` (`1101.5355`: `OA W2569537842 c=2`), **`S2 ICALP11`: ALL `11/11` citers retrieved!**
   - **Full HTML checked** for the 4 closest citers:
     - `2026` `arXiv:2609.07604v1` (*Quantum Approximate Counting with Bernoulli Oracles*): `0` hits on all 5 regexes.
     - `2016` `arXiv:1610.03543v1` (*Quantum automata cannot detect biased coins, even in the limit* — abstract confirms it addresses average time spent in accepting states, distinct problem): `0` hits on all 5 regexes.
     - `2014` `arXiv:1411.7647v1` (*Magic coins are useful for small-space quantum machines*): `0` hits on all 5 regexes.
     - `2024` `arXiv:2410.18922v1` (*Quantum Streaming Algorithm*): `0` hits on all 5 regexes.
   - Other 7 S2 citers (all distinct): `2106.04633` (streaming), `3201787` (coin problem for product tests), `1509.06183` (quoin randomness processing), `1507.01988` (Ambainis–Yakaryılmaz survey), `CCC 2013` (ROBP), `APPROX 2022` (regular BP Fourier growth), `2016` thesis (delegated computation). **0 collisions.**
6. **Live GitHub Search (`gh search code`):**
   - `"1101.5355"`, `"TR11-008"`, `"4p(1-p)" "QFA"` -> only `arxiv_meta` dump & unrelated SVG.
7. **Web Search (`google_search`, 4 queries):**
   - `"Advice Coins for Classical and Quantum Computation" "rational" OR "zero" OR "finite" OR "counterexample"`
   - `"Keane" "O'Brien" "Bernoulli factory" "4p(1-p)" OR "(2p-1)^2" OR "quantum finite automaton"`
   - `"1101.5355" OR "TR11-008" "cited" OR "problem (3)" OR "open problem"`
   - `"quantum finite automaton" "Bernoulli factory" OR "rational function" "accepts" "p"`
   - Result: **0 prior resolutions of `1101.5355` Problem (3)** (note `Phys. Rev. Lett. 117, 010502 (2016)` handles *coherent quoins*, not classical i.i.d. coins `$_p`).

## Uncovered Gaps (for Gate 3)

- `2` of `13` OpenAlex citers of `W1494857519` may lie outside `S2`'s `11/11` (`OA cites:` list not pulled due to earlier 429).
- `10.1016/j.ic.2021.104783` (mentioned in Gate 1) and `2016` thesis `CorpusId 221738463` not read in full.
- Recommend flagging `Keane & O'Brien (1994)` and *also* asking the blind auditor whether the **non-halting** scope makes Problem (3) a clean refutation (yes, verbatim model allows non-halting!).
