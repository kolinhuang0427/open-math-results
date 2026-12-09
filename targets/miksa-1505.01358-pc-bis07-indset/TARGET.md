---
source: "arXiv:1505.01358v1 (CCC 2015 / J. ACM 71(6), Art. 37, Nov 2024), Section 6 Concluding Remarks L6386-6394"
status: reported
owner: attack-269
updated: 2026-12-09T20:34:30Z
identifiers:
  - "arXiv:1505.01358v1"
  - "DOI:10.1145/3675668"
  - "CCC-2015-MN"
  - "BIS07IndependentSets"
  - "arXiv:2503.17022v1"
---

# Polynomial Calculus Lower Bounds for `BIS07` $k$-Independent-Set Formulas

## Primary Source & Verbatim Statement

- **Primary source:** Mladen Mikša and Jakob Nordström, *A Generalized Method for Proving Polynomial Calculus Degree Lower Bounds*, [`arXiv:1505.01358v1`](https://arxiv.org/abs/1505.01358v1) (*CCC 2015* / *J. ACM* 71(6), Art. 37, pp. 37:1–37:43, Nov 2024, `DOI:10.1145/3675668`), local TeX cache `tools/.arxiv_cache/eprint/1505.01358/PCdegreeFPHP_SingleFile.tex`.
- **Verbatim open question (`PCdegreeFPHP_SingleFile.tex`, §6 Concluding Remarks, L6386–6394):**
> "...also be used to attack other interesting formula families which are known to be hard for resolution but for which there are currently no lower bounds in polynomial calculus. In particular, can our framework or some modification of it prove a lower bound for refuting the formulas encoding that a graph does not contain an independent set of size $k$, which were proven hard for resolution in [BIS07IndependentSets]?"
- **Companion note (L6395–6398 & `CDNRP25`):** The immediately following $k$-colorability question (`BCCM05`) was resolved worst-case by Lauria–Nordström (*CCC 2017* / `arXiv:2306.00125v1`) and average-case by Conneryd–de Rezende–Nordström–Pang–Risse (*FOCS 2023* / `arXiv:2503.17022v1`), who explicitly re-stated the `BIS07` independent-set / vertex-cover problem as open in §7 Concluding Remarks (L4670–4673): *"Another problem is to establish polynomial calculus size lower bounds for independent set and vertex cover, analogously to what was done for the resolution proof system in [BIS07]."*

### Formal `BIS07` Encodings Covered (`PROOF.md`)

1. **Block-Respecting Encoding $\mathrm{IS}_{\mathrm{block}}(G, k)$:** Given balanced $k$-partition $V = V_1 \dot\cup \cdots \dot\cup V_k$ ($|V_i| = b$), variables $x_{i,a}$, edge/functionality conflicts $x_u x_v = 0$, and block constraints $\bigvee_{a=1}^b x_{i,a}$ (both CNF $\prod_a (1-x_{i,a})=0$, algebraic $\sum_a x_{i,a} - 1 = 0$, non-functional $\mathrm{IS}_{\mathrm{block}}^*$, and Tseitin 3-CNF).
2. **Mapping Encoding $\mathrm{IS}_{\mathrm{map}}(G, k)$ (`BIS07` §3.2.2):** Variables $x_{v, i}$ ($v \in V, i \in [k]$), existence $\bigvee_{v \in V} x_{v, i}$ (or $\sum_v x_{v, i} = 1$), edge/injectivity $x_{u, i} x_{v, j} = 0$ ($i \neq j$, $u = v$ or $\{u, v\} \in E$), optional functionality $x_{u, i} x_{v, i} = 0$.
3. **Sequential Counting Encodings $\mathrm{IS}_{\mathrm{cnt}}^{\ge}(G, k)$ & $\mathrm{IS}_{\mathrm{cnt}}^{=}(G, k)$ (`BIS07` §3.2.1):** Vertex variables $x_t$ ($t \in [n]$), edge conflicts $x_t x_{t'} = 0$, and sequential unary prefix-counter 3-CNF clauses encoding either $\sum_{s \le t} x_s \ge i$ ($c_{t, i} \leftrightarrow c_{t-1, i} \vee (c_{t-1, i-1} \wedge x_t)$) or $\sum_{s \le t} x_s = i$ ($e_{t, i} \leftrightarrow (e_{t-1, i} \wedge \neg x_t) \vee (e_{t-1, i-1} \wedge x_t)$).
4. **Vertex Cover Encodings $\mathrm{VC}(G, n - k)$ (`BIS07` §3.4):** Complement encoding via $y_v \leftrightarrow \bar{x}_v = 1 - x_v$.

## Novelty Receipts

- **Gate 1:** `tools/novelty_grep.py` (0 overlapping targets); `tools/isitsolved_watch.py query "k-independent set polynomial calculus"` (0 hits); `Lauria–Nordström` (`arXiv:2306.00125v1`) covers $k$-colorability only; `Conneryd et al.` (`arXiv:2503.17022v1`, March 2025) explicitly re-states `BIS07` independent set and vertex cover as open for PC.
- **Gate 2 (`notes/novelty-gate2.md`, `watch-k`, `2026-12-09T19:26:47Z`):** `PASS — NOVEL / OPEN` (`0` collisions across `openai/math`, `1337isnot1337`, `anthropics/formal-math`, `hexagonmath`, `isitsolved`, `lefttosolve`, `ECCC 2026`, `OpenCitations`, `viXra`/`ai.viXra`, and web).

## Why It Matters for P vs NP

- `BIS07` $k$-Independent-Set and Vertex Cover are fundamental NP-complete graph optimization families in proof complexity; settling them for PC/PCR/Nullstellensatz over arbitrary fields establishes optimal linear degree and strongly exponential average-case size lower bounds—along with polynomial-factor IS and $(3/2 - o(1))$ VC inapproximability barriers—for algebraic proof systems and Gröbner-basis SAT/CSP algorithms.
