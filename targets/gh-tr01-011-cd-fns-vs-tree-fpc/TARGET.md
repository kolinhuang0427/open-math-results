---
source: "Dima Grigoriev and Edward A. Hirsch, \"Algebraic proof systems over formulas\", ECCC TR01-011 (21 January 2001), §8 p. 16; Theor. Comput. Sci. 303(1):83–102 (2003)"
status: reported
owner: attack-407
identifiers:
  - "ECCC:TR01-011"
  - "DOI:10.1016/s0304-3975(02)00446-2"
  - "constant-depth-f-ns"
  - "tree-like-constant-depth-f-pc"
scout: scout-32
updated: 2026-12-11T04:04:00Z
---

# Target: Does Constant-Depth `F-NS` Simulate Tree-Like Constant-Depth `F-PC`? (`gh-tr01-011-cd-fns-vs-tree-fpc`)

## Exact Problem Statement

From Dima Grigoriev and Edward A. Hirsch, *"Algebraic proof systems over formulas"*, `ECCC TR01-011` (21 January 2001; cached at `tools/.arxiv_cache/eccc/tr01-011.pdf`), §8 ("Further research"), p. 16:

> *"We know even less about constant-depth $\mathcal{F}\text{-}\mathcal{NS}$. **Does it simulate tree-like constant-depth $\mathcal{F}\text{-}\mathcal{PC}$?** Finally, we do not know any lower bounds even for constant-depth $\mathcal{F}\text{-}\mathcal{NS}$ over any field."*

### Primary Definitions (`TR01-011` §2 & §8, pp. 4–6, 16)

- **Algebraic formulas:** Terms generated from field constants (over $\mathbb{Q}$ or a finite field $\mathbb{Z}_p$) and variables using $+$ and $\cdot$ of arbitrary arity (omitting redundant parentheses in the constant-depth version, where depth is bounded by a fixed constant $k \ge 3$).
- **$\mathcal{F}\text{-}\mathcal{PC}$ (Formula Polynomial Calculus):** Cook–Reckhow proof system deriving the formula $1$ from axioms $\{F_1,\dots,F_m\}$ (plus $x_i^2 - x_i$ in Boolean encodings) using the polynomial calculus rules ($P, Q \vdash P + Q$; $P \vdash P \cdot Q$) together with primitive ring-identity transformation rules (associativity, commutativity, distributivity, constant evaluation) applied to algebraic formulas (see `TR01-011` §2, pp. 4–5).
- **$\mathcal{F}\text{-}\mathcal{NS}$ (Formula Nullstellensatz):** Static subsystem deriving a formula of the form $\sum_i F_i G_i$ (using algebraic formulas $G_i$) and transforming it via the primitive ring-identity rules alone into the constant formula $1$.
- **Constant-depth versions:** All initial and intermediate formulas have depth bounded by a fixed constant $k$ (arbitrary fan-in $+$ and $\cdot$). Notice that in the *unrestricted* monomial-expansion setting, Nullstellensatz (`NS`) polynomially simulates tree-like Polynomial Calculus (`PC`) (`BIK+97`); the question asks whether this simulation survives when polynomials are represented as **constant-depth algebraic formulas** (with Cook–Reckhow primitive-rule verification).
- **Clarification of quantifier/depth slack:** Disambiguate fixed depth $k$ vs. constant depth increase $k \mapsto k + O(1)$, and tree-like constant-depth $\mathcal{F}\text{-}\mathcal{PC}$ vs. constant-depth $\mathcal{F}\text{-}\mathcal{NS}$ over a fixed field ($\mathbb{Q}$ or $\mathbb{Z}_p$). A positive polynomial simulation (even with $O(1)$ depth increase) or an unconditional separation (note: proving an unconditional superpolynomial separation would require proving lower bounds for constant-depth $\mathcal{F}\text{-}\mathcal{NS}$, so check whether a *simulation* actually works first!).

### Companion Question in `TR01-011` §8 (Optional Context, NOT Required)

- `TR01-011` §8 p. 16 also asks: (a) what Frege system (without extension rules) could simulate constant-depth $\mathcal{F}\text{-}\mathcal{PC}$; (b) whether positive-weight binary-encoded subset sum $\sum a_i x_i = m$ ($a_i > 0, m < 0$) has a short proof in $\mathcal{F}\text{-}\mathcal{PC}$ (now widely studied as the Binary Value Principle `BVP` in `AGHT` / `AH23`/`25`); and (c) lower bounds for constant-depth $\mathcal{F}\text{-}\mathcal{NS}$. **This target focuses squarely on the crisp simulation question: does constant-depth $\mathcal{F}\text{-}\mathcal{NS}$ (polynomially) simulate tree-like constant-depth $\mathcal{F}\text{-}\mathcal{PC}$?**

## Origin Year & `P vs NP` Connection

- **Origin year:** **2001** (`ECCC TR01-011`, 21 January 2001 — **25 years open**).
- **Connection to `P vs NP`:** `F-NS` and `F-PC` are the Cook–Reckhow precursors to the Ideal Proof System (`IPS`, Grochow–Pitassi 2014). Constant-depth `F-PC` over $\mathbb{Z}_p$ polynomially simulates $\mathrm{AC}^0[p]$-Frege (`TR01-011` Theorem 8), so understanding whether static constant-depth `F-NS` already captures tree-like dynamic constant-depth `F-PC` probes the exact boundary between static algebraic certificates (cf. `NS` $\equiv$ `tree-PC`, `BIK+97`) and dynamic constant-depth algebraic proof search (`AC^0[p]-Frege` / low-depth `IPS` frontier toward `NP ≠ coNP`).

## Gate 1 Novelty Receipts (`2026-12-11T02:41Z`)

- **`targets/` collision check:** `OK` — no target matches `TR01-011`, `F-NS`, or `F-PC` (`hirsch-2611.*` targets are unrelated Nov 2026 papers).
- **`tools/novelty_grep.py`:** `TR01-011`, `F-NS`, `F-PC`: `0/172` snapshot files.
- **`tools/isitsolved_watch.py query TR01-011`:** `counts={}`.
- **Crossref + OpenCitations v2 (22/23 citers resolved; zero `dblp.org` scraping):**
  - `10.1016/s0304-3975(02)00446-2` (*Theor. Comput. Sci.* 303(1):83–102, 2003): `OCv2=23`, `22` resolved (incl. `Hirsch–Kojevnikov 06`, `Itsykson–Kojevnikov 07`, `Riis 08`, `Tzameret 09/10/11`, `Pitassi–Segerlind 12`, `Pitassi–Tzameret 16`, `Grochow–Pitassi 18`, `Li–Tzameret–Wang 18`, `Fleming–Kothari–Pitassi 19`, `Sokolov 20`, `Impagliazzo–Mouli–Pitassi STOC 20`, `Part–Thapen LICS 21/APAL 25`, `Govindasamy–Hakoniemi–Tzameret FOCS 22`, `Bonacina–Galesi 23`, `Alekseev–Hirsch 23/25`, `Alekseev–Grigoriev–Hirsch–Tzameret 24`, `Hakoniemi–Limaye–Tzameret STOC 24`): **0 collisions** resolving constant-depth `F-NS` vs tree-like constant-depth `F-PC`.
- **Caveats for Gate 2:**
  1. Check unresolved DOI `10.4230/lipics.icalp.2017.110` from OCv2.
  2. Check `TR01-011` §2 primitive rules (exact lines on pp. 4–5 of `tr01-011.pdf`) and check `Impagliazzo–Mouli–Pitassi (STOC 2020)` and `Hakoniemi–Limaye–Tzameret (STOC 2024)` to confirm neither proved a simulation of tree-like constant-depth `F-PC` by constant-depth `F-NS` (nor a constant-depth `F-NS` lower bound!).
  3. **Watch out for trivial positive angle!** Check directly whether the standard `BIK+97` transformation from a tree-like `PC` derivation into an `NS` linear combination $\sum F_i G_i = 1$ preserves constant formula depth *and* admits polynomial-size primitive-rule verification in constant-depth `F-NS` (in `BIK+97`, combining $P_1 = \sum F_i G_{1,i}$ and $P_2 = \sum F_i G_{2,i}$ via $P_1 + P_2$ or $Q \cdot P_1$ keeps depth $+O(1)$ only if you reuse depth $k$ **at most $O(1)$ times** — down a tree of height $h$, depth grows by $+O(h)$ unless balanced via Brent/Spira formula balancing, which takes depth $O(\log s)$, NOT $O(1)$! Wait: in a **tree-like** proof, a linear-combination step merges two sums $\sum F_i G_{1,i} + \sum F_i G_{2,i}$ with NO depth increase if you keep flat $\sum$, while multiplication $Q \cdot \sum F_i G_i = \sum F_i (Q G_i)$ increases depth at every nested multiplication — that is why constant depth makes this genuinely subtle!).
