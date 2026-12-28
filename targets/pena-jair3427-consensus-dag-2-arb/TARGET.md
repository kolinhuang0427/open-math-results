---
slug: pena-jair3427-consensus-dag-2-arb
title: "NP-Completeness of Consensus Bayesian Network Structure for Two DAGs"
status: reported
outcome: proved
owner: scout-3
updated: "2026-12-28T07:09:28Z"
source: "J. M. Pena, Finding Consensus Bayesian Network Structures, Journal of Artificial Intelligence Research 42 (2011), 661-687, Section 3 (p. 669)"
doi: "10.1613/jair.3427"
vor_url: "https://www.jair.org/index.php/jair/article/view/10736"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10736/25644"
vor_pdf_sha256: "ec75e4bc87a5161db8d3e1d31bd9fdb335762eada3015619c2baca7518de0fbc"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2011 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.3427", "jair:10736/25644", "arXiv:1101.1715v4"]
tags: ["bayesian-networks", "graphical-models", "complexity-theory", "np-completeness", "d-separation", "diamond-oa"]
---

# Target: Complexity of `CONSENSUS` for Two DAGs (`2-CONSENSUS`, Solved: `NP`-Complete)

- **Source:** José M. Peña, *Finding Consensus Bayesian Network Structures*, *Journal of Artificial Intelligence Research* **42** (2011), 661–687 (submitted `05/11`, published `12/11`; age `15.0` years as of Dec 2026), Section 3 (pp. 665–669 / PDF pp. 5–9).
- **PDF checked (publisher VoR):** `27` pages (exact match to printed `pp. 661–687`), `503,313` bytes, SHA-256 `ec75e4bc87a5161db8d3e1d31bd9fdb335762eada3015619c2baca7518de0fbc`, zero errata/corrigenda/retractions/addenda on the publisher landing page.

## Verbatim Problem Statement

**`CONSENSUS` (Section 3, p. 665 / PDF p. 5):**
- **INSTANCE:** A set of DAGs $G^1, \dots, G^m$ over $\mathbf{V}$, and a positive integer $d$.
- **QUESTION:** Does there exist a DAG $G$ over $\mathbf{V}$ such that $I(G) \subseteq \bigcap_{i=1}^m I(G^i)$ and the number of parameters associated with $G$ is not greater than $d$?

(Here $I(G)$ is the set of $d$-separation statements induced by $G$, and the parameter count of $G$ is $\sum_{v \in \mathbf{V}} (r_v - 1) \prod_{u \in \mathrm{Pa}_G(v)} r_u$, where $r_v \ge 2$ is the number of states of random variable $v$.)

**Section 3, after Theorem 2 (p. 669 / PDF p. 9):**
> "It is worth noting that our proof above contains two restrictions. First, the number of DAGs to consensuate is three. Second, the number of states of each random variable in $\mathbf{V}_L$ is not arbitrary but prescribed. The first restriction is easy to relax: Our proof can be extended to consensuate more than three DAGs by simply letting $C^i$ be a DAG over $\mathbf{V}_L$ with no arcs for all $i > 3$. However, it is an open question whether `CONSENSUS` remains NP-hard when the number of DAGs to consensuate is two and/or the number of states of each random variable in $\mathbf{V}_L$ is arbitrary."

*(Membership in $\mathrm{NP}$ is already proved in Theorem 3, p. 669.)*

## Result Summary (`PROOF.md`)

- **Theorem 1 (`PROOF.md` SHA-256 `c9a03045f6c6ae767ba5f22148742d19114a8b9ba4b41ce714c835db8894f520`):** `CONSENSUS` restricted to **$m = 2$ DAGs** (`2-CONSENSUS`) is **$\mathrm{NP}$-complete** (with Peña's prescribed variable state counts $r_v \in \{2, 3, 9\}$).
- **Proof idea (self-contained from degree-$\le 3$ `FEEDBACK ARC SET`, Gavril 1977):**
  - Replace Peña's three DAGs $(C^1, C^2, C^3)$ with **two** DAGs $(G^1, G^2)$ on the exact same variable set $\mathbf{V}_L$, state counts $r_v \in \{2, 3, 9\}$, and budget $d = \mathrm{params}(C^1) + 10|A_F| + 2k$:
    - $G^1$ omits $E_e \to F_e$ from $C^1$ and adds $F_e \to C_e$;
    - $G^2$ omits $B_e \to C_e$ from $C^1$ and adds $C_e \to F_e$.
  - **Forward direction:** Given a feedback arc set $B$ ($|B| \le k$, $Y = A_F \setminus B$ acyclic), $C^0(Y)$ satisfies $I(C^0(Y)) \subseteq I(G^1) \cap I(G^2)$ via an explicit 3-step arc-addition + covered-arc-reversal sequence (Lemma 2, self-contained proof) from each of $G^1$ and $G^2$ (since $E_e \to F_e$ is absent in $G^1$ and $B_e \to C_e$ is absent in $G^2$, $F_e \to C_e$ and $C_e \to F_e$ are exact covered arcs!), and $\mathrm{params}(C^0(Y)) = \mathrm{params}(C^1) + 10|A_F| + 2|B| \le d$.
  - **Reverse direction:** Given any consensus DAG $C$ with $I(C) \subseteq I(G^1) \cap I(G^2)$ and $\mathrm{params}(C) \le d$, set $Y = \{(i, j) \in A_F : V_i \rightsquigarrow_C V_j\}$ and $B = A_F \setminus Y$ (a FAS by acyclicity of $C$). Using induced-subgraph $d$-separation monotonicity (Lemma 1 & Corollary 1), partition each edge's internal nodes into $H_{\mathrm{out}}(e) = \{A_e, B_e, C_e\}$ (charged to $V_i$) and $H_{\mathrm{in}}(e) = \{D_e, G_e, E_e, F_e\}$ (charged to $V_j$). Exhaustive local forced-adjacency closure (Lemma 3, incl. single-arc supergraphs `[(1, 32), (1, 64), (9, 0)]` and `[(2, 16), (2, 64), (4, 0), (18, 0)]`), middle-collider forcing on $\{B_e, C_e, F_e\}$ and $\{C_e, E_e, F_e\}$ (Step 3), and exhaustive vertex-charging across all `1,534` degree-$\le 3$ tuples (Lemma 4, `0` failures, min slack `0`) prove $\mathrm{params}(C^0(Y)) \le \mathrm{params}(C) \le d$, hence $|B| \le k$.
- **Scope note:** Settles the **$m = 2$ DAGs** restriction completely; does **not** settle the separate arbitrary-variable-cardinality restriction (e.g., uniform binary $r_v = 2$, §6 of `PROOF.md`).

## Gate 1 Novelty Receipt (`2026-12-28T06:38:55Z`)

- `tools/novelty_grep.py "consensus DAG" "jair.3427" "Matzkevich" "1101.1715" "CONSENSUS" "Finding Consensus Bayesian"`: `0` relevant hits (only unrelated BFT/blockchain consensus & Cslib entries).
- `tools/isitsolved_watch.py query "consensus DAG"` / `"Bayesian network"`: `counts={}` on both.
- `tools/arxiv_fetch.py query --no-cache`: `0` relevant hits for `all:"consensus" AND all:"DAG" AND (all:"NP-hard" OR all:"NP-complete" OR all:"Bayesian")` (`2` unrelated) and `all:"minimum" AND all:"parameter" AND all:"MDI" OR ...` (`3` astrophysics MDI hits).
- Semantic Scholar `DOI:10.1613/jair.3427`: `citationCount: 37`, **all `37/37` citing titles inspected** — none settle `2-CONSENSUS` (mostly structure-learning/fusion heuristics, chain graphs, applications).
- Zenodo API (`"consensus Bayesian network"`): `200`, `total: 0`.
- `search_web`: checked `2-CONSENSUS` / `"Bayesian Network Structural Consensus via Greedy Min-Cut Analysis"` (heuristic GMCBC/MCBNC algorithm) and `"Qualitative Combination of Independence Models"` (unrelated); `0` prior proofs for `m = 2` DAGs.
- **Residuals disclosed for Gate 2 / Gate 3:** Crossref `10.1613/jair.3427` returned `Resource not found.` (and `OCv2` returned `0`, likely pre-OJS DOI registration gap); DataCite timed out at `15s` (`curl: (28)`); OpenAlex `429` daily free-budget limit (`resets at 04:40 UTC`).

## Verification

- **Artifact hashes:**
  - `PROOF.md`: SHA-256 `c9a03045f6c6ae767ba5f22148742d19114a8b9ba4b41ce714c835db8894f520`
  - `verify.py`: SHA-256 `0f8d2b7f5ce48a7eb16d29a8fbd81784df533c53773bb2cad01cc057b757eaff`
- **Command (`2026-12-28T06:42:33Z`):**
  ```text
  .venv/bin/python -B -W error -u targets/pena-jair3427-consensus-dag-2-arb/verify.py
  ```
- **Verbatim stdout (exit code `0`):**
  ```text
  AST_SELF_AUDIT=PASS nodes=5868 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | TRIPLES_1=4608 ONLY_G=0 ONLY_C=320 | FWD_CASES=25 OUT_SUP=[(1, 32), (1, 64), (9, 0)] IN_SUP=[(2, 16), (2, 64), (4, 0), (18, 0)] | CHARGE_TUPLES=1534 MIN_SLACK=0 | CYC3=(n:24,c1:624,c0:656) | ALL_CHECKS_PASSED
  ```

## Scope and Non-Claims

- Settles `2-CONSENSUS` ($m = 2$ DAGs, $r_v \in \{2, 3, 9\}$); does **not** settle the arbitrary-variable-cardinality part (e.g., uniform binary $r_v = 2$) of Peña (2011, p. 669).
- `verify.py` is an exact, AST-audited pure-integer Python stdlib script (`imports=['ast', 'sys']`; zero floats/complex/div/mod/pow/shifts/bitwise) performing finite exhaustive checks for Lemmas 3–4, Step 3, single-component $d$-separation (`4,608` triples), `25` forward covered-arc-reversal cases (up to `31` nodes incl. anti-parallel `2`-cycle), and the `3`-cycle witness (`d = 656`). Finite checks on the forward/3-cycle cases do not substitute for the general proofs in `PROOF.md`.
- Not externally peer-reviewed and not formalized in Lean 4.
- Residuals disclosed: `CR` DOI not found, `OCv2: 0`, `DC` `15s` timeout, `OA 429` budget.
