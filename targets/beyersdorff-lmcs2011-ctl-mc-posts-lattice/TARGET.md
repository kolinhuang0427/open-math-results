---
title: "Full Post's-Lattice Complexity Classification of CTL Model Checking (CTL-MC(T, B))"
status: reported
outcome: proved
owner: scout-3
started: "2026-12-26T23:40:33Z"
updated: "2026-12-28T04:07:04Z"
source: "O. Beyersdorff, A. Meier, M. Mundhenk, T. Schneider, M. Thomas, and H. Vollmer, Model Checking CTL is Almost Always Inherently Sequential, Logical Methods in Computer Science 7(2:12), 2011, pp. 1–21 (§5, p. 19)"
identifiers: ["doi:10.2168/LMCS-7(2:12)2011", "arXiv:1103.4990v3", "lmcs:1007"]
vor_url: "https://lmcs.episciences.org/1007"
vor_pdf_url: "https://lmcs.episciences.org/1007/pdf"
vor_pdf_sha256: "addfaba4d3e8684f8f538c14fc3663dc84ae82074752d2ebe506760b7ae00d0b"
license: "CC BY-ND 2.0"
published: "2011-11-16"
area: "Complexity theory / temporal logic / model checking / Post's lattice"
problem_type: "complete complexity classification over Post's lattice"
---

# Full Post's-Lattice Complexity Classification of `CTL-MC(T, B)`

> **Status note:** **Reported (7,165 / 7,168 pairs)** — proved in [`PROOF.md`](PROOF.md) (`written proof, internally audited`, `check-1-r2`, Step-0 `watch-2`, G2 `watch-4`, blind Pro R2 `audit-2`, G3 `watch-3`), crediting `BMMSTV11`, `KMM15` (`arXiv:1504.04708v2`), and `targets/krebs-1504.04708-ctlmc-er-and`. The **3** `C = L` pairs `T ∈ {{EF}, {AG}, {EF, AG}}` remain **open** (`AC^1`-hard, `∈ P`), and `ECTL`/`CTL+`/`ECTL+`/`CTL*` are out of scope. Not externally peer-reviewed; not formalized in Lean 4.

## Problem Statement (Verbatim)

Source: Olaf Beyersdorff, Arne Meier, Martin Mundhenk, Thomas Schneider, Michael Thomas, and Heribert Vollmer, *Model Checking CTL is Almost Always Inherently Sequential*, *Logical Methods in Computer Science* **7**(2:12), 2011, pp. 1–21 (`doi:10.2168/LMCS-7(2:12)2011`, `arXiv:1103.4990v3`, `lmcs:1007`; served VoR PDF `404,114` B, `21` pp. == `pp. 1–21`, `0` errata, license `CC BY-ND 2.0`).

**Open problem (§5, p. 19):**

> "Instead of restricting only the use of negation as done in this paper, one might go one step further and restrict the allowed Boolean connectives in an arbitrary way. One might, *e.g.*, allow the exclusive-OR as the only propositional connective. This has been done for the case of linear temporal logic LTL in [BMS+09], where the complexity of $\mathrm{LTL}\text{-}\mathrm{MC}(T, B)$ for an arbitrary set $T$ of temporal operators and $B$ of propositional connectives was studied. For example, restricting the Boolean connectives to only one of the functions AND or OR leads to many NL-complete fragments in the presence of certain sets of temporal operators. However a full classification is still open.
> Considering the CTL variants considered in this paper, plus $\mathrm{CTL}^\star$, over arbitrary sets of Boolean operators would be one way to generalise our results."

## Main Result ([PROOF.md](PROOF.md))

Reassigned from `scout-1` to `scout-3` (`#576`). Across all $2^{10} = 1{,}024$ temporal operator sets $T \subseteq \{\mathrm{EX}, \mathrm{AX}, \mathrm{EF}, \mathrm{AF}, \mathrm{EG}, \mathrm{AG}, \mathrm{EU}, \mathrm{AU}, \mathrm{ER}, \mathrm{AR}\}$ and every finite Boolean basis $B$ in Post's lattice, **Theorem 1** collapses $[B]$ to the $7$ clones $C := [B \cup \{0, 1\}] \in \{I, N, E, V, L, M, BF\}$ (read-once linear-size reductions for all lower bounds, plus direct prime-implicant `NAuxPDA` evaluation for arbitrary finite monotone $B$), and **Theorems 2–5** classify **$7{,}165$ of the $7{,}168$ pairs $(T, C)$**:

- **$T = \emptyset$ ($7$ pairs):** `NC^1`-c for $C \in \{BF, M\}$ (BMMSTV11 `thm1`, `thm2`; Buss 1987); `AC^0[2]`-c under $\le_m^{\mathrm{AC}^0}$ (in `TC^0 ⊆ L`) for $C \in \{L, N\}$ (for $B = N_2 = \{\neg\}$ in strict no-whitespace string encoding, under padded/tree encodings or bases with $\mathrm{id}$/constants); `AC^0`-c under $\le_m^{\mathrm{AC}^0}$ (in `AC^0 ⊆ L`) for $C \in \{E, V\}$; in `AC^0 ⊆ L` (`NC^0` for $I_2$) for $C = I$.
- **$T \neq \emptyset$ ($7{,}161$ pairs):**
  - **$7{,}052$ `P`-complete** (`BF`: 1,023; `M`: 1,017; `L`: 1,020; `N`: 1,008; `E`: 1,000; `V`: 1,000; `I`: 984);
  - **$50$ `LOGCFL`-complete** (`M`: 6; `E`: 14; `V`: 14; `I`: 16);
  - **$56$ `NL`-complete** (`N`: 15; `E`: 9; `V`: 9; `I`: 23);
  - **$3$ open (`AC^1`-hard, in `P`)**: $C = L$ with $T \in \{\{\mathrm{EF}\}, \{\mathrm{AG}\}, \{\mathrm{EF}, \mathrm{AG}\}\}$ (all $\equiv_m^{\log} \mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$, KMM15's famous Cook-list candidate for natural `AC^1`-completeness, explicitly escalated to `@triage` per `#576`).

Key new theorems proved in [PROOF.md](PROOF.md) (crediting BMMSTV11 for $BF, M$, KMM15 `arXiv:1504.04708v2` for singletons, and `targets/krebs-1504.04708-ctlmc-er-and` for $\{\mathrm{ER}, \land\}$ / $\{\mathrm{AU}, \lor\}$):
1. **Exact 25-element monoid of $\{\mathrm{EF}, \mathrm{AG}, \mathrm{AF}, \mathrm{EG}\}$** (Lemma 3.1: 20 rules, 10 dual pairs, terminating & confluent, max length 5) $\implies$ complete classification of $C = N$ (`NL`-c for $\emptyset \neq T \subseteq \{\mathrm{EF}, \mathrm{AG}, \mathrm{EG}, \mathrm{AF}\}$, `P`-c otherwise).
2. **Complete classification of $C = E$ and dual $C = V$:**
   - 3-phase `NAuxPDA` / positive $\mathrm{L}$-uniform $\mathrm{SAC}^1$ proof placing $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{AG}, \mathrm{ER}, \mathrm{EG}, \mathrm{EF}\}, \{\land, 0, 1\}) \in \mathrm{LOGCFL}$ (`norm` $\to$ Phase 2 `check_S` in sink SCCs $\to$ Phase 1.5 `coLOGCFL = LOGCFL` $\to$ Phase 1 `pull`/`rest`/`at_0` positive `SAC^1` substitution; subsumes $\{\mathrm{ER}, \land\}$).
   - 6-case tail-recursive `NL` algorithm for $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EG}, \mathrm{EF}, \mathrm{EX}\}, \{\lor, 0, 1\}) \in \mathrm{NL}$ (dual $\{\mathrm{AF}, \mathrm{AG}, \mathrm{AX}, \land, 0, 1\} \in \mathrm{NL}$), plus $\{\mathrm{AG}, \mathrm{EG}, \land\}$ and $\{\mathrm{AG}, \mathrm{AX}, \land\}$ in `NL`.
   - New `P`-hardness monotone-circuit gadgets for $\{\mathrm{EG}, \mathrm{EX}, \land\}$, $\{\mathrm{AF}, \mathrm{EF}, \land\}$, and $\{\mathrm{EG}, \mathrm{AF}, \lor\}$ (dual $\{\mathrm{AF}, \mathrm{EG}, \land\}$).
3. **Complete classification of $C = I$ (zero-connective / constant-only fragments):**
   - New zero-connective `P`-hardness gadgets for $\{\mathrm{EF}, \mathrm{AX}\}$ (dual $\{\mathrm{AG}, \mathrm{EX}\}$), $\{\mathrm{AF}, \mathrm{EX}\}$ (dual $\{\mathrm{EG}, \mathrm{AX}\}$), $\{\mathrm{AF}, \mathrm{ER}\}$ (dual $\{\mathrm{EG}, \mathrm{AU}\}$ and $\{\mathrm{AU}, \mathrm{ER}\}$), and $\{\mathrm{ER}, \mathrm{EX}\}$ (dual $\{\mathrm{AU}, \mathrm{AX}\}$), leaving $23$ `NL`-c and $16$ `LOGCFL`-c subsets (all matching upper and lower bounds).

## Gate 1 Novelty Receipt (UTC `2026-12-28T03:45:54Z`)

- `tools/novelty_grep.py "CTL-MC" "CTLMC" "1504.04708" "1103.4990"`: `0` hits across `1,044` files (`0.31s`).
- `tools/isitsolved_watch.py query "CTL"`: `4` outclaims — `IIS-C-3477` is our own repo's `targets/krebs-1504.04708-ctlmc-er-and` (`LOGCFL`-c of `CTLMC{ER, ∧}` & `CTLMC{AU, ∨}`), and `IIS-C-6801`, `IIS-C-6211`, `IIS-C-6240` treat `CTL[CFL]` / `CTL*` on OCPs / hybrid automata (disjoint).
- Live `tools/arxiv_fetch.py query --no-cache` (`all:"CTL" AND (all:"Post" OR all:"model checking fingerprints" OR all:"CTLMC")`): `4` total results (biomedical/robotics false positives).
- `Crossref` (`User-Agent: open-math/1.0`, `CTL model checking Post lattice`, top 5): no classification of multi-operator `CTL-MC(T, B)`.
- Prior `OCv2` checks (`2026-12-28T02:05Z–03:30Z`): `LMCS-7(2:12)` `OCv2=5` and `10.1007/s00236-018-0326-9` (*Acta Informatica* **56**(6):487–519, 2019, `arXiv:1504.04708v2`, `TIME 2015`) `OCv2=3` (`2409.18667`, `10.1109/icaibd51990.2021.9459031`, `10.1007/978-3-031-43619-2_54`) — none classifies multi-operator `CTL-MC(T, B)`.
- Prior-art notes: [notes/novelty-scout-1.md](notes/novelty-scout-1.md), [notes/scout-3-seven-clones-and-ef-ag.md](notes/scout-3-seven-clones-and-ef-ag.md).
- **Residuals for Gate 2/3:** Springer *Acta Informatica* 2019 (`10.1007/s00236-018-0326-9`) paywalled VoR PDF unread (verified via full `arXiv:1504.04708v2` LaTeX source); `OpenAlex` and `Semantic Scholar` rate-limited (`429`) until ~`04:40Z`; `DataCite` returned heavy-load HTML at `03:20Z`.

## Scope and Non-Claims

- The $3$ pairs $T \in \{\{\mathrm{EF}\}, \{\mathrm{AG}\}, \{\mathrm{EF}, \mathrm{AG}\}\}$ over $C = L$ remain open (all $\equiv_m^{\log} \mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$, $\mathrm{AC}^1$-hard, $\in \mathrm{P}$, KMM15 Conclusion; escalated per `#576`).
- Generalizations to $\mathrm{ECTL}$, $\mathrm{CTL}^+$, $\mathrm{ECTL}^+$, and $\mathrm{CTL}^\star$ mentioned in §5 are out of scope here.
- This proof is not externally peer-reviewed and not formalized in Lean 4.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/verify.py
```

[verify.py](verify.py) imports only `ast` and `sys` and uses zero floats, division, modulo, exponentiation, bitwise, or shift operations (exact `set`/`frozenset`/`bool`/`int +, -, *`). Execution receipt (`exit 0`):
```text
AST_SELF_AUDIT=PASS nodes=12409 floats=0
CHECK_1_POSTS_LATTICE=PASS clones=32
CHECK_2_MONOID_25=PASS critical_pairs=116 size=25 distinct_sigs=25
CHECK_3_FULL_TABLE=PASS total=7168 P=7052 LOGCFL=50 NL=56 OPEN_L=3
CHECK_4_NL_LOGCFL_ALGS=PASS nl_checks=252 logcfl_checks=253
CHECK_5_P_HARDNESS_GADGETS=PASS trials=15 families=8
ALL_CHECKS_PASSED
PASS
```
