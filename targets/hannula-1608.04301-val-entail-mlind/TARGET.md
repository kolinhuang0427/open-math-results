---
source: "Miika Hannula (2019), 'Validity and Entailment in Modal and Propositional Dependence Logics', arXiv:1608.04301v5 / Logical Methods in Computer Science 15(2:4), doi:10.23638/LMCS-15(2:4)2019 (Table newresults L1357, Corollary sdkf, and Conclusion L1369)"
status: reported
owner: scout-3
updated: 2026-12-28T01:44:09Z
identifiers:
  - "arXiv:1608.04301v5"
  - "doi:10.23638/LMCS-15(2:4)2019"
  - "MLInd"
  - "EMLInd"
  - "modal independence logic"
  - "co-2NEXPTIME"
---

# Target: hannula-1608.04301-val-entail-mlind

- **Started (UTC):** `2026-12-28T00:47:35Z` (folder claimed) / analysis started `2026-12-28T00:54:28Z`.

## Exact Problem Statement

Verbatim quote from `tools/.arxiv_cache/eprint/1608.04301v5/entailmentLMCS3.tex` (Section `sect:conclusion`, Table `newresults` L1357, Corollary `sdkf` L1185, and Conclusion L1369):

> "The entailment and the validity problems for $\mathrm{MLInd}$ are $\mathsf{coNEXPTIME}^{\mathsf{NP}}$-hard."
> "Table 1 (`newresults`): $\mathrm{MLInd}$ | satisfiability: $\mathsf{NEXPTIME}$ [KontinenMSV14] | validity: $\ge \mathsf{coNEXPTIME}^{\mathsf{NP}}$ [Cor. `sdkf`] | entailment: $\ge \mathsf{coNEXPTIME}^{\mathsf{NP}}$ [Cor. `sdkf`]"
> "However, we leave determining the exact complexities of validity/entailment of $\mathrm{MLInd}$ and $\mathrm{MLInc}$ as an open problem."

*(Note: $\mathrm{MLInc}$ and $\mathrm{EMLInc}$ entailment were settled as $\mathsf{coNEXPTIME}$-complete in the sibling target `hannula-1608.04301-entail-mlinc`, published on `origin/main` at `d060367cf`; $\mathrm{VAL}(\mathrm{MInc})$ and $\mathrm{VAL}(\mathrm{MInc}_s)$ were settled in `hella-1609.06951-val-minc`. This target settles **validity and entailment for lax $\mathrm{MLInd}$ and $\mathrm{EMLInd}$** — the last open row of Hannula 2019 Table 1.)*

## Origin & P-vs-NP Connection
- **Origin:** 2016 preprint / 2019 *LMCS* (**15**(2:4)) — 10-year-old exact complexity classification problem (`MLInd` introduced by Kontinen–Müller–Schnoor–Vollmer 2014, `arXiv:1404.0144v1`).
- **Complexity-Theory Connection:** Reveals a dramatic full-exponential separation between propositional/quantified independence logic (`QPLInd`: $\mathsf{coNEXPTIME}^{\mathsf{NP}}$-complete), lax modal inclusion logic (`MLInc`: $\mathsf{coNEXPTIME}$-complete), and **lax modal independence logic (`MLInd`/`EMLInd`: $\mathsf{co\text{-}2NEXPTIME}$-complete)**, driven by alternating/second-order quantification over $2^{2^N}$ subsets using lax $\Diamond^{n+N+1}(\beta_r \land \mathrm{dep}(\vec{p}, v_1) \land (\mathrm{in\_bit} \oplus v_1))$ combined with Galliani's unary inclusion translation under $\Box^3$ and a single-profile Core-Absorption theorem matching the strict `MInc_s` upper bound.

## Gate 1 Novelty Check Receipt
- **Checked (UTC):** `2026-12-28T00:54:28Z` – `2026-12-28T00:59:47Z`
- **`tools/novelty_grep.py "MLInd" "modal independence logic" "1608.04301"`:** `0` lines across `0/1028` files.
- **`tools/isitsolved_watch.py query "modal independence logic" "MLInd" "1608.04301" "independence logic"`:** `0` hits for `MLInd`/`1608.04301`; `independence logic` returned only `IIS-C-6217` (propositional `VAL(PLI)`, Hannula–Kontinen–Virtema–Vollmer 2015/TOCL 2018) and unrelated reports.
- **Live arXiv queries (`tools/arxiv_fetch.py query --no-cache`):**
  - `'all:"modal independence logic" OR (all:"independence logic" AND (all:modal OR all:validity OR all:entailment OR all:NEXPTIME))'`: `8/8` hits — `2609.15216v1` (*Intuitionistic Implication in Elementary Team Logics*, abs checked: FO `FOT`, not `MLInd`), `2405.11073v2` (*Equivalence and Conditional Independence in Atomic Sheaf Logic*, abs checked: sheaf toposes), `2306.00420v2` (probabilistic team semantics), `2102.10931v2` (quantum hidden variables), `1410.5037v2` (predicate logics), `1404.0144v1` (original KMSV 2014 `MIL` SAT/MC), plus 2 unrelated `cs.CV`/`cs.AI`. **0 hits solving `MLInd` validity/entailment.**
  - `'(all:"modal independence" OR all:"MIL" OR all:"MLInd") AND (all:TOWER OR all:elementary OR all:nonelementary OR all:validity OR all:entailment OR all:2NEXPTIME)'`: `141` hits (dominated by medical `MIL`), top 20 scanned: **0 relevant**.
  - `'all:"independence logic" AND (all:TOWER OR all:nonelementary OR all:"non-elementary")'`: `0` hits.
- **OpenCitations (`OCv2`, `-L`) for `doi:10.23638/LMCS-15(2:4)2019`:** `2/2` citers — `arxiv:2409.18667` (*Synchronous Team Semantics for Temporal Logics*, abs checked: LTL/CTL, not `MLInd` validity/entailment) and `doi:10.1093/logcom/exz008` (Hella et al. 2019, `MInc`).
- **HexagonMath (`User-Agent: open-math/1.0`):** `independence+logic` (`0`), `modal+independence` (`0`), `modal+team+logic` (`0`).
- **Zenodo (broad):** `"independence logic"` (unrelated sum-free paper), `"modal independence logic"` (`0`).
- **DataCite (`-g`):** `"modal independence logic"` -> only `10.48550/arxiv.1404.0144` (KMSV 2014).
- **Crossref:** `modal+independence+logic+validity+entailment` -> no matching resolution.
- **`search_web`:** 2 queries (validity/entailment + `TOWER`/`2NEXPTIME`/`non-elementary`) -> **0 hits** claiming `VAL(MLInd)` or `ENTAIL(MLInd)` complexity settled.
- **API residuals for Gate 2/3:** OpenAlex daily free-tier budget exhausted until `04:40 UTC` (`429`); Semantic Scholar (`S2`) and DSpace/thesis checks (e.g., Lück 2020 PhD thesis / Hannula citers) to be verified in Gate 2. Note also sibling `hannula-1608.04301-entail-mlinc` already passed Gate 3 (`#337`) on `S2:ARXIV:1608.04301` (`12/12`, `next=None`) and Lück 2020 thesis (`0` hits).

## Result & Verdict

- **Status:** `candidate` — **Settled completely** in [PROOF.md](PROOF.md) and verified by [verify.py](verify.py) (exit `0`, pure stdlib, zero floats).
- **Main Theorem:** Under standard (lax) team semantics, **`VAL(MLInd)`, `ENTAIL(MLInd)`, `VAL(EMLInd)`, and `ENTAIL(EMLInd)` are all $\mathsf{co\text{-}2NEXPTIME}$-complete** (under polynomial-time many-one reductions; conditional independence atoms $\vec{p} \perp_{\vec{r}} \vec{q}$ as defined in Hannula 2019 `entailmentLMCS3.tex` L456–467).
  - **Upper bound ($\in \mathsf{co\text{-}2NEXPTIME}$):** Lax $d$-bisimulation invariance yields a finite layered DAG countermodel; a Core-Absorption Characterization for lax `MLInd` (profile bound $M(\chi) \le 2^{n \cdot 2^n}$, core bound $K(\chi) \le n \cdot 2^n$) combined with team- and edge-minimality (with protected set $E_{\mathrm{keep}}(u)$ preserving $\mathcal{K}_e, T \models \varphi$) bounds $|W| \le 2^{4n^2 \cdot 2^n}$ and gives a deterministic $2^{2^{O(n)}}$ non-satisfaction verifier ($\overline{\mathrm{ENTAIL}(\mathrm{MLInd})} \in \mathsf{2NEXPTIME}$).
  - **Lower bound ($\ge \mathsf{co\text{-}2NEXPTIME}$):** Direct poly-time reduction $\overline{\mathrm{2EXP\text{-}TILING}} \le_{\mathrm{m}}^{\mathrm{p}} \mathrm{VAL}(\mathrm{MLInd})$ (depth $D = 2n + 5$, size $O(n^2|C|^2 + n^2\log n)$) forcing all $2^{2^N}$ cells via $\Diamond^{n+N+1}(\beta_r \land \mathrm{dep}(\vec{p}, v_1) \land (\mathrm{in\_bit} \oplus v_1))$, encoding unary presence via Galliani's translation $\gamma_{\mathrm{in}}(\beta_r)$ under $\Box^3$, and checking $x_2 = x_1 + 1$ (and vertically $y_2 = y_1 + 1$) via $\Diamond^n(\mathrm{const}(\vec{s}) \land \Box^N \psi_H)$ with zero `T_α`/`aux`/`match_α` machinery.
  - **`EMLInd`:** Polynomial-time $\varphi_{\mathrm{subst}}$ reduction gives $\mathrm{ENTAIL}(\mathrm{EMLInd}) \le_{\mathrm{m}}^{\mathrm{p}} \mathrm{ENTAIL}(\mathrm{MLInd})$ and $\mathrm{VAL}(\mathrm{EMLInd}) \le_{\mathrm{m}}^{\mathrm{p}} \mathrm{VAL}(\mathrm{MLInd})$.
- **Scope boundaries (NOT claimed):** Pure/unconditional fragment ($\vec{p} \perp_\emptyset \vec{q}$ only), strict semantics ($\mathrm{MLInd}_s$), restricted frame classes (`S4`, `S5`, trees), peer review, or Lean/Coq formalization.
