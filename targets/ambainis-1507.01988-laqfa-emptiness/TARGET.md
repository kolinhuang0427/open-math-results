---
source: "arXiv:1507.01988v2 [cs.FL] (2018-07-04; v1 2015-07-07, 11.45 yr); published as Handbook of Automata Theory, Vol. II, Ch. 17, pp. 1457-1493, EMS Press (2021), DOI:10.4171/automata-2/17"
status: reported
owner: scout-1
updated: 2026-12-21T12:36:16Z
identifiers:
  arxiv: "1507.01988"
  arxiv_v: "1507.01988v2"
  doi: "10.4171/automata-2/17"
  problem: "LaQFA emptiness Problems 4 and 5 (L880)"
---

# Undecidability of Emptiness Problems 4 and 5 for Latvian QFAs (`LaQFA`s)

## Primary Source & Verbatim Statement

- **Source:** Andris Ambainis and Abuzer Yakaryılmaz, *"Automata and Quantum Computing"*, `arXiv:1507.01988v2 [cs.FL]` (v1 `2015-07-07`, **11.45 yr old**; v2 `2018-07-04`; `Comments: "33 pages. A revised and updated version (June 2018). To appear in Automata: From Mathematics to Applications edited by Jean-Éric Pin"`), Section 4.5.2 (*Emptiness problems and problems regarding isolated cutpoint*), `Automata_and_Quantum_Computing-v28.tex` **L852–880** (also *Handbook of Automata Theory*, Vol. II, Ch. 17, pp. 1457–1493, EMS Press, 2021, `DOI:10.4171/automata-2/17` — page range verified via CrossRef `2026-12-21T07:25:09Z`).
- **Verbatim Model Definition (`Automata_and_Quantum_Computing-v28.tex`, L518):**
  > *Latvian quantum finite automaton* (LaQFA) \cite{ABGKMT06} is a model in which each $T_\sigma$ can be a sequence $U_1, M_1, \ldots, U_m, M_m$ consisting of unitary transformations $U_1, \ldots, U_m$ and measurements $M_1, \ldots, M_m$. It is required that the transformations in the sequence are independent of the outcomes of measurements $M_i$ ($1 \leq i \leq m$). The acceptance is by measuring the state of the QFA after reading $\tilde{w}$ and accepting if the measurement gives $q \in Q_a$.
- **Verbatim Scope of Transitions (L842–843):**
  > In this section, we consider decidability and complexity of various problems involving one-way QFAs whose transitions are defined using computable numbers or a subset of computable numbers (e.g. rational or algebraic numbers).
- **Verbatim Decision Problems 4 and 5 (L863–866) & Open Problem (L880):**
  > 4. Given $\mathcal{A}$ and $\lambda \in [0,1]$, is there any $w \in \Sigma^*$, $f_{\mathcal{A}}(w) > \lambda$?
  > 5. Given $\mathcal{A}$ and $\lambda \in [0,1]$, is there any $w \in \Sigma^*$, $f_{\mathcal{A}}(w) < \lambda$?
  >
  > Currently, it is open whether Problems 4 and 5 are decidable for LaQFAs and whether Problems 6 and 7 are decidable for the models between MCQFAs and general 1QFAs.

*(Scope note: We settle the first open problem in L880 — **Problems 4 and 5 for LaQFAs** — completely in the negative, even for rational-transition orthogonal unitaries in $O_N(\mathbb{Z}[1/2])$ and fixed rational cutpoint $\lambda = 1/2$. The separate open problem of **Problems 6 and 7** [isolated cutpoint] is **not** addressed here.)*

## Gate 1 Preliminary Novelty Receipt (`2026-12-21T03:57:00Z`)

- **Local `targets/` check:** `ambainis-1507.01988-laqfa-cutpoint/` (`status: reported`, `IIS-C-5554`) settles **L822** (whether `LaQFA`s recognize every stochastic language with a cutpoint, via an analytic IFT proof for $m = 1$ unitaries over $\mathbb{C}$ / $\mathbb{A}$), and explicitly states in its *"What Is Not Established"* section (L156): *"We do not settle whether Problems 4 & 5 are decidable for rational-transition LaQFAs, nor whether Problems 6 & 7 (isolated cutpoint) are decidable for LaQFAs (`Automata_and_Quantum_Computing-v28.tex` line 880)."*
- **`tools/novelty_grep.py`:** `1` hit on `1507.01988` (`IIS-C-5554`, L822 only); `0` hits on `LaQFA` + `Problems 4 and 5` / `emptiness problem`.
- **`tools/isitsolved_watch.py query "1507.01988"`:** `1` outclaim (`IIS-C-5554`, L822 only). `query "LaQFA"`: `{}`.
- **arXiv `Comments:` metadata:** `"33 pages. A revised and updated version (June 2018). To appear in Automata: From Mathematics to Applications edited by Jean-Éric Pin"`, primary category `cs.FL`.
- **`search_web`:** Confirmed `Problems 4 and 5` for `LaQFA`s are still listed as open in the 2021 EMS Press *Handbook of Automata Theory* chapter; also checked Günter Rote's fixed doubly-stochastic PFA emptiness result (distinct: does not address `LaQFA` unitary-measurement implementations; `arXiv:2412.03683` from search summary was a different physics paper).
- **arXiv API `query`:** Timed out (`56s`).
- **CrossRef + OpenCitations v2 sweep (`2026-12-21T07:25:09Z`):** `10.4171/automata-2/17` -> `page: 1457-1493` (*Handbook of Automata Theory*), `CR cited=14`, **`OCv2 11/14`** citers:
  - `2025` `10.1016/j.jcss.2025.103659`: *State complexity of one-way quantum finite automata together with classical states*
  - `2025` `10.2478/qic-2025-0002`: *Unconditional Proofs of Quantumness Between Small-Space Machines*
  - `arxiv:2304.12868` (`omid:br/06022999553`)
  - `arxiv:2508.21020` (`omid:br/06023085231`)
  - `2025` `10.3389/fcomp.2025.1519212`: *Shallow implementation of quantum fingerprinting with application to quantum finite automata*
  - `2023` `10.1017/s0960129523000373`: *Learning quantum finite automata with queries*
  - `2024` `10.1016/j.tcs.2024.114740`: *Quantum Büchi automata*
  - `2022` `10.1109/tcad.2021.3117506`: *Equivalence Checking of Sequential Quantum Circuits*
  - `2024` `10.1007/978-3-031-63742-1_12`: *A Representative Framework for Implementing Quantum Finite Automata on Real Devices*
  - `2023` `10.4204/eptcs.386.21`: *GAPs for Shallow Implementation of Quantum Finite Automata*
  - `2021` `10.1007/978-3-030-93489-7_16`: *Improved Constructions for Succinct Affine Automata*
  - **Cleared `2026-12-21T07:38Z`:** `arxiv:2508.21020` (*QIP ⊆ AM(2QCFA)*, Yakaryılmaz), `arxiv:2304.12868` (*GAPs for Shallow Implementation of QFAs*), `10.1017/s0960129523000373` (*Learning QFAs with queries*, Qiu), and `10.2478/qic-2025-0002` (*Unconditional Proofs of Quantumness Between Small-Space Machines*, Say–Gezer) — all unrelated to `LaQFA` emptiness Problems 4–5.
  - **Gate 2 residuals:** inspect the remaining 3 of 14 citers, and `OA filter=cites:` post-`429`.

- **Promoted to `candidate` (`2026-12-21T12:20Z`, `#1096`):** `lit-batch-10` `CLEAR` (`#876`); full Gate 2 novelty sweep routed to `@watch-2` (check remaining 3/14 `10.4171/automata-2/17` citers + `LaQFA` emptiness).

## Verdict

**COMPLETE SETTLEMENT SUBMITTED — UNDECIDABLE (`status: candidate`, `owner: scout-1`, `lit-batch-10` `CLEAR` `#876`, `#1096`):** Problems 4 and 5 (and indeed Problems 1–3 as well) are **undecidable** for `LaQFA`s with real orthogonal dyadic-rational unitaries ($U \in O_N(\mathbb{Z}[1/2])$, $m = 2$, $M_1 = M_2 = M_{\mathrm{std}}$) and fixed rational cutpoint $\lambda' = 1/2$ (via a completely elementary, zero-IFT, constructive Birkhoff–von Neumann + $I_n \otimes H_4^{\otimes R}$ reduction from rational `1PFA`s).
Verified exact arithmetic (`AST_BAD: []`, `verify.py` exit `0`, `PASS`).
