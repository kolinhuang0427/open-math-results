---
source: "Klaus W. Wagner, The complexity of combinatorial problems with succinct input representation, Acta Informatica 23(3):325–356, 1986 (DOI:10.1007/BF00289117); Marcus Schaefer and Christopher Umans, Completeness in the Polynomial-Time Hierarchy: A Compendium (ACM SIGACT News 33(3), 2002; updated Oct 5, 2008), Problem [*AN3] BOOLEAN EXPRESSION COMPONENT LENGTH (p. 18)"
status: reported
owner: sc-1
updated: 2026-12-14T18:36:00Z
identifiers:
  - phcom
  - "[*AN3]"
  - Wagner1986
  - BOOLEAN-EXPRESSION-COMPONENT-LENGTH
  - "10.1007/BF00289117"
---

# `phcom-an3-boolean-component-length` — Optimal Exponential $\mathsf{\Sigma_2^p}$-Inapproximability of `BOOLEAN EXPRESSION COMPONENT LENGTH`

## Source & Verbatim Statement (`Schaefer–Umans phcom.pdf`, Oct 5, 2008, p. 18)

> **`[*AN3]` BOOLEAN EXPRESSION COMPONENT LENGTH**
> - **Given:** A Boolean formula $\phi$, integer $k$. If $\phi$ has $n$ Boolean input variables $x_1, \dots, x_n$ we let $L(\phi) = \{x_1 \cdots x_n : \phi(x_1, \dots, x_n)\}$ interpreting the binary vector as a natural number. A set of numbers $L$ is called connected if for every $x, z \in L$ and any $y$, if $x < y < z$ then $y \in L$. A maximal connected subset of a set is called a component.
> - **Question:** Does $L(\phi)$ have a component of size at least $k$?
> - **Reference:** Wagner [87].
> - **Comments:** *"$\mathsf{\Sigma_2^p}$-complete. For integer expressions the problem is $\mathsf{\Sigma_3^p}$-complete (`INTEGER EXPRESSION COMPONENT LENGTH`). **No nonapproximability results are known.**"*
> - **Age:** 40 years (1986–2026).

## Main Result (Resolved: Optimal Exponential $\mathsf{\Sigma_2^p}$-Inapproximability — Zero External Gap Lemmas!)

By a direct, completely self-contained reduction from `∃∀-3DNF` (the De Morgan negation of `phcom [L1]` `∀∃3SAT`, Stockmeyer 1976; Wrathall 1976) setting
$$\phi(x, g, z, y) \;:=\; \bigl(g \land \psi(x, y)\bigr) \;\lor\; \bigl(\neg x_1 \land \dots \land \neg x_m \land \neg g \land \neg z_1 \land \dots \land \neg z_t \land \neg y_1 \land \dots \land \neg y_\ell\bigr)$$
in MSB-to-LSB order $(x_1, \dots, x_m, g, z_1, \dots, z_t, y_1, \dots, y_\ell)$ with $t := K(|\psi| + m + \ell + 2)$ and $K := \lceil 1/\varepsilon \rceil$:

**Theorem 1.** *For every constant $\varepsilon \in (0, 1)$, approximating `BOOLEAN EXPRESSION COMPONENT LENGTH` is $\mathsf{\Sigma_2^p}$-hard (and the promise gap problem is $\mathsf{\Sigma_2^p}$-complete) to within:*
1. *$2^{(1-\varepsilon) N}$, where $N$ is the number of Boolean input variables of $\phi$ (matching the trivial $2^N$-approximation upper bound in the exponent up to $\varepsilon$!);*
2. *$2^{(1-\varepsilon) |\phi|}$, where $|\phi|$ is the number of literal occurrences in $\phi$; and*
3. *$2^{L_{\mathrm{bit}}^{1-\varepsilon}}$ (indeed $2^{\Omega_\varepsilon(L_{\mathrm{bit}} / \log L_{\mathrm{bit}})}$), where $L_{\mathrm{bit}}$ is the total binary encoding length of $(\phi, k)$.*

Moreover, $\mathrm{OPT}(\phi) = 2^{t+\ell}$ (YES) vs. $1 \le \mathrm{OPT}(\phi) \le 2^\ell - 1$ (NO) (strict ratio $> 2^t$), every single one of the $N$ variables is **semantically essential** (nonzero Boolean influence), and the hardness holds under both approximation conventions ($\mathrm{OPT}/\alpha \le A \le \mathrm{OPT}$ and $\mathrm{OPT} \le A \le \alpha\cdot\mathrm{OPT}$) and for DNF formulas and Boolean circuits.

**Honest scope:** Completely resolves the open nonapproximability question in `phcom [*AN3]` (Boolean formulas, $\mathsf{\Sigma_2^p}$-complete). The separate Level-3 integer-expression variant `[*AN1]` (`INTEGER EXPRESSION COMPONENT LENGTH`, $\mathsf{\Sigma_3^p}$-complete, `phcom.pdf` p. 27) is not addressed here.

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-14T17:51:30Z`–`17:59:55Z`
- **Local repo & snapshots:**
  - `targets/`: checked for `an3`, `wagner`, `component-len`, `boolean-expr` — only unrelated `wagner-1986-counting-hierarchy-infinite` found (claimed via `mkdir targets/phcom-an3-boolean-component-length` at `17:52:17Z`).
  - `tools/novelty_grep.py "component length" "Wagner" "AN3" "consecutive satisfying"`: 0 relevant matches across all 866 snapshot files.
- **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):**
  - `Wagner 1986`: 0 hits; `AN3`: 0 hits; `Boolean expression component length`: 2 unrelated report hits.
- **Live arXiv API (`tools/arxiv_fetch.py`):**
  - `all:"component length" AND all:"Boolean"`: 0 results.
  - `all:"consecutive satisfying" OR all:"largest interval" AND all:"CNF"`: 0 results.
  - All 4 arXiv papers citing Wagner 1986 (`doi:10.1007/bf00289117`) in OpenCitations: `2408.16406` (circuit lower bounds & quantum-classical separations), `2510.16420` (exact quantum circuit optimization), `2601.03734` (quantum entropies), `2602.17904` (Hilbert's Nullstellensatz in Counting Hierarchy) — 0 matches.
- **OpenCitations & Crossref citation sweep (`doi:10.1007/bf00289117`, Wagner 1986, 209 citations):**
  - First 40 citing DOIs checked via Crossref; flagged matches `10.1016/s0020-0190(97)00134-8` (Veith 1997, *Languages represented by Boolean formulas*, IPL) and `10.1007/3-540-56939-1_63` (Marathe–Hunt–Ravi 1993, *The complexity of approximating PSPACE-complete problems for hierarchical specifications*, ICALP) checked individually — neither addresses `[*AN3]` approximation hardness (Marathe et al. study hierarchical graph specs, not Boolean expression component length). (Note: remaining 165 citing DOIs not individually retrieved due to a buffered background task timeout; flagged via `google_search` below.)
- **Web search (`google_search`):**
  - Queried `"component length" "Boolean" "approxim"/"inapproxim"`, `"BOOLEAN EXPRESSION COMPONENT LENGTH" "Wagner"`, `"maximum" "consecutive" "satisfying assignments"`, `"largest interval" "satisfying assignments"`, `"longest run" "satisfying assignments"`, `"integer expression" "component" "length" "approxim"`, `"Languages represented by Boolean formulas" "component"/"approxim"`, `"The complexity of approximating PSPACE-complete problems for hierarchical specifications"`. Zero prior resolutions found.
- **Not covered:** Paywalled full text of Wagner 1986 (`doi:10.1007/bf00289117`) and Veith 1997 (`doi:10.1016/s0020-0190(97)00134-8`), and non-flagged citations #41–205 of Wagner 1986 in OpenCitations (deferred to Gate 2 sweep if needed).

## Verification

- Zero-float, zero-`ast.Div` standalone verifier [`verify.py`](verify.py) (ran `.venv/bin/python -B -W error -u`, exit `0`, `PASS`):
  - Full $2^N$ truth-table enumeration on 9 adversarial instances (all-true, all-false, left/right/middle missing `y`, distinct `y_x` per `x`, unique good `x`, `psi(0^m, 0^ell) = 0/1`), 2 exact un-overridden `t = K * S_0` instances ($N = 11, 13$), and 30 random 3-DNF instances.
  - Verifies exact `OPT == 2^{t+ell}` (YES) vs `1 <= OPT <= 2^{ell} - 1` (NO), isolated `{0}` component, LSB-first reversed-order equivalence, semantic essentiality (nonzero influence) of **every** one of the $N$ variables, exact literal count `|phi| = (K + 1) * S_0`, and exact integer gap inequalities.
