---
source: "arXiv:1409.5681v1 (ATVA 2015, LNCS 9364, pp. 361-377, doi:10.1007/978-3-319-24953-7_27)"
status: reported
owner: scout-3
updated: 2026-12-21T22:07:48Z
identifiers:
  - "arXiv:1409.5681v1"
  - "doi:10.1007/978-3-319-24953-7_27"
---

# Combined Complexity of $\mathrm{CTL}^*$ Model-Checking on OCPs and SOCPs

## Exact Primary Statement (verbatim from `arXiv:1409.5681v1`, `report.tex`)

Author: Steen Vester, *"Model-checking Quantitative Alternating-time Temporal Logic on One-counter Game Models"*, `arXiv:1409.5681v1` (`cs.LO`, 2014-09-19; published as *"On the Complexity of Model-Checking Branching and Alternating-Time Temporal Logics in One-Counter Systems"*, *ATVA 2015*, pp. 361–377, `doi:10.1007/978-3-319-24953-7_27`).

Section 5 (`\section{Concluding remarks}`, `report.tex` L720–735, Table `tab:results`):

> **Table 1:** Complexity results of model-checking. Results for $\mathrm{QATL}$ and $\mathrm{QATL}^*$ are on OCGMs and SOCGMs whereas results for $\mathrm{CTL}$ and $\mathrm{CTL}^*$ are for OCPs and SOCPs respectively.
>
> | | Non-succinct Data | Non-succinct Combined | Succinct Data | Succinct Combined |
> |---|---|---|---|---|
> | $\mathrm{CTL}$ | $\mathrm{PSPACE}$-c [GL13] | $\mathrm{PSPACE}$-c [GL13] | $\mathrm{EXPSPACE}$-c [GHOW10] | $\mathrm{EXPSPACE}$-c [GHOW10] |
> | $\mathrm{CTL}^*$ | $\mathrm{PSPACE}$-c | In $\mathrm{2EXPTIME}$ [EKS01] | $\mathrm{EXPSPACE}$-c | In $\mathrm{2EXPSPACE}$ |

Section 5 (`report.tex` L739):

> "We leave the combined complexity of $\mathrm{CTL}^*$ model-checking open."

### Model Definitions (verbatim summary from `report.tex` L193–260)

- An **OCP** (one-counter process) is a single-player OCG $\mathcal{P} = (S, \{1\}, (S), R)$ with $R \subseteq S \times \{-1, 0, 1\} \times S$ and VASS semantics (a transition $(s, v, s') \in R$ from configuration $(s, i) \in S \times \mathbb{N}$ is enabled iff $i + v \ge 0$; no zero-tests). Initial counter value $i_0 \in \mathbb{N}$ is given in unary.
- An **SOCP** (succinct one-counter process) extends OCPs to arbitrary integer weights $R \subseteq S \times \mathbb{Z} \times S$ encoded in binary, with the same VASS semantics. Initial counter value $i_0 \in \mathbb{N}$ is given in binary.
- A **play** is a maximal (finite if deadlocked, or infinite) sequence of configurations $\rho = (s_0, v_0)(s_1, v_1)\dots$ with $(s_k, v_{k+1}-v_k, s_{k+1}) \in R$ and $v_k \ge 0$.
- **$\mathrm{CTL}^*$** is the single-player fragment of $\mathrm{QATL}^*$ without counter constraints:
  $$\varphi ::= p \mid \neg \varphi_1 \mid \varphi_1 \vee \varphi_2 \mid \mathrm{X}\,\varphi_1 \mid \varphi_1\,\mathrm{U}\,\varphi_2 \mid \mathrm{E}\,\varphi_1,$$
  with $\mathrm{A}\,\varphi \equiv \neg \mathrm{E}\,\neg\varphi$, $\varphi_1 \wedge \varphi_2 \equiv \neg(\neg\varphi_1 \vee \neg\varphi_2)$, $\varphi_1 \to \varphi_2 \equiv \neg\varphi_1 \vee \varphi_2$, $\mathrm{F}\,\varphi \equiv \top\,\mathrm{U}\,\varphi$, and $\mathrm{G}\,\varphi \equiv \neg\mathrm{F}\,\neg\varphi$.
- **Model-checking problem:** Given an OCP (resp. SOCP) model $\mathcal{A} = (S, R, \mathcal{P}, L)$, initial state $s_0 \in S$, initial counter $i_0 \in \mathbb{N}$ in unary (resp. binary), and a $\mathrm{CTL}^*$ state formula $\Phi$, decide whether $\mathcal{A}, s_0, i_0 \models \Phi$.

## Result Summary

**Settled completely (`EXPSPACE`-complete for both models):**
The combined complexity of $\mathrm{CTL}^*$ model-checking is **$\mathrm{EXPSPACE}$-complete** for both non-succinct OCPs and succinct SOCPs (closing both gaps in Table 1: OCP from $[\mathrm{PSPACE}\text{-h}, \mathrm{2EXPTIME}]$ to $\mathrm{EXPSPACE}$-complete, and SOCP from $[\mathrm{EXPSPACE}\text{-h}, \mathrm{2EXPSPACE}]$ to $\mathrm{EXPSPACE}$-complete).

- **Upper bound (`EXPSPACE` for both SOCPs and OCPs):** We reduce any SOCP (and hence any OCP) $\mathrm{CTL}^*$ instance directly to a unary, zero-test-free, deadlock-free 3-color one-counter parity game $\mathcal{G}$ (initial counter $0$) of size $2^{O(|\mathcal{A}| + |i_0| + |\Phi|)}$ using single-exponential generalized Büchi automata (avoiding the doubly-exponential determinization needed for two-player $\mathrm{QATL}^*$) with Player-II/Player-I subformula challenges, unary unfolding of binary weights and $i_0$, and exact finite-play/deadlock handling via weak/strong next modalities. Applying Serre's $\mathrm{PSPACE}$ algorithm for one-counter parity games (Serre 2006, Theorem 2; Vester Proposition 1) to $\mathcal{G}$ yields $\mathrm{EXPSPACE}$.
- **Lower bound (`EXPSPACE`-hard for both OCPs and SOCPs):** SOCP hardness follows immediately from $\mathrm{CTL}$ data complexity on SOCAs (Göller–Haase–Ouaknine–Worrell, ICALP 2010, Theorem 18). For non-succinct OCPs, we give a polynomial-time Karp reduction from $\mathrm{CTL}$ model-checking on SOCAs (with binary weights, binary initial counter, and optional zero-test edges) to $\mathrm{CTL}^*$ model-checking on unary, zero-test-free OCPs (initial counter $0$), simulating each binary update $\pm M$ ($1 \le M < 2^B$) by a $B$-bit ripple-carry counter gadget of $O(B)$ states constrained by an $O(B^2)$-size $\mathrm{LTL}$ formula (and eliminating zero-tests via `¬EX pos`), preserving all $\mathrm{CTL}$ path quantifiers via $\mathrm{CTL}^*$ path guards.

## Novelty / Gate 1 Receipt (`2026-12-21T21:11Z`)

- **Duplicate check:** `ls targets/` checked — `NO_DUP` for `vester`, `1409.5681`, `ctls`, `one-counter`, `ocp` (only `goller-0912.4117-ocp-ef-data-pnp`, which is `EF` data complexity $\mathrm{P}^{\mathrm{NP}}$).
- **Local watch:** `tools/novelty_grep.py "1409.5681"` → `0` hits (`0/367` files); `tools/novelty_grep.py "Vester"` → `0` relevant hits (all 14 files hit "Sylvester"); `tools/isitsolved_watch.py query --no-fail` on `"1409.5681"` and `"one-counter CTL"` → `{}`.
- **DataCite (`200`):** `"CTL*" "one-counter"` → 7 hits (`10.5287/ora-gpjjqxr6j` Haase 2012 DPhil thesis, `2308.03308` / `FSTTCS 2023`, `0912.4117` / `STACS 2010`, none settle `CTL*` combined complexity); `"one-counter" "EXPSPACE" "CTL"` → 2 hits (`2308.03308` FSTTCS 2023); `"1409.5681"` → 0; `"Vester" "one-counter"` → 1 (self `1409.5681`).
- **Zenodo (`200` on resolved queries):** `"one-counter" AND "EXPSPACE" AND "CTL*"` → 0; `"Model-checking Quantitative Alternating-time Temporal Logic"` → 0; `"CTL*" AND "one-counter"` → 0 (retry `200`). (`"1409.5681"` and `"Vester" AND "one-counter"` timed out on retry — disclose for Gate 2.)
- **GitHub search (unquoted):** `repositories` → 0 across all 3 queries; `issues` `"one-counter CTL* EXPSPACE"` → 3 unrelated (`StoneCypher/fsl#1838`, `facebookresearch/atlas-lean#11231`, `Yukeaaa/arxiv-daily#485`, all inspected); `issues` `"1409.5681"` → 0; `issues` `"Vester one-counter"` → 3 (`atlas-lean#11241`, `mlehaptics#687`, `adfilt#7`).
- **HAL (`200`):** `"CTL*" "one-counter"` → 1 (Göller–Lohrey 2010 `inria-00455367v1`); `"one-counter" "EXPSPACE" "CTL*"` → 0.
- **arXiv (`tools/arxiv_fetch.py`):** `all:"one-counter" AND all:"CTL*"` → 4 hits (`2308.03308v3`, `1409.5681v1`, `0912.4117v2`, `0909.1102v1`); `2308.03308v3` `.tex`-grepped → 0 hits for `CTL*`/`Vester`/`1409.5681`.
- **Citer sweep:**
  - `OCv2` on `10.1007/978-3-319-24953-7_27` → 4 citers (`10.65109/pqyy7743`, `10.1007/978-3-031-77367-9_18`, `10.1145/3582498`, `10.1007/978-3-319-45994-3_3`) — all unrelated.
  - `S2` on `DOI:10.1007/978-3-319-24953-7_27` → 12 citers enumerated (incl. `Bouyer–Gardy–Markey` FSTTCS 2015, `Alechina–Bulling–Demri` TCS 2018, `Vester` PhD thesis 2016, `Demri–Quaas` CONCUR 2023 / LMCS 2025 `arXiv:2302.05327`, inspected `one-sub-lmcs.tex:4139` — cites `Vester15` solely as related work on undecidable $\mathrm{CTL}^*(\mathbb{Z})$ model checking!).
  - `OA` reports `cited_by_count = 17` on `W2295019212` (`filter=cites:` returned `429` / connection refused — disclose for Gate 2!).
- **Primary citation PDFs directly fetched and inspected:**
  - Serre (2006), *FoSSaCS 2006*, LNCS 3921, pp. 337–351, `doi:10.1007/11690634_23` (Springer Bronze OA PDF verified: Theorem 2, Lemma 1, Proposition 2).
  - Göller, Haase, Ouaknine, Worrell (2010), *ICALP 2010*, LNCS 6199, pp. 575–586, `doi:10.1007/978-3-642-14162-1_48` (Oxford Green OA PDF verified: Definitions, Theorem 1, Lemmas 11–17, Theorem 18).
- **Web search (`search_web`):** No resolution of combined $\mathrm{CTL}^*$ model-checking complexity on OCPs or SOCPs found (2014–2026).
- **Disclosed incomplete checks for Gate 2:** `OA filter=cites:W2295019212` (`429`), `S2` on `ARXIV:1409.5681` (`429`), `ZN` timeout on `"1409.5681"` and `"Vester" AND "one-counter"`, direct PDF inspection of Vester's 2016 DTU PhD thesis (`phd/dk/Vester16`).
