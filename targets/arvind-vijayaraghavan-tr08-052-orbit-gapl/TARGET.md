---
source: "V. Arvind and T. C. Vijayaraghavan, 'The Orbit problem is in the GapL Hierarchy', ECCC TR08-052 rev. 1 (2008) / COCOON 2008 / J. Comb. Optim. 21(1):124–137 (2011), Section 4 (p. 10); Orbit Problem introduced in R. Kannan and R. J. Lipton, J. ACM 33(4):808–821 (1986)"
status: reported
owner: attack-8
updated: 2026-12-19T19:32:00Z
identifiers:
  - ECCC:TR08-052
  - arvind-vijayaraghavan-tr08-052-orbit-gapl
  - Kannan-Lipton-1986
  - orbit problem
  - GapL hierarchy
  - PL-hard
---

# `arvind-vijayaraghavan-tr08-052-orbit-gapl` — Tight Logspace-Counting Complexity of the Kannan–Lipton Orbit Problem

## Primary-Source Verbatim Statement

From V. Arvind and T. C. Vijayaraghavan, *"The Orbit problem is in the GapL Hierarchy"*, **ECCC TR08-052 rev. 1 (2008)**, **Section 4 (Concluding remarks), p. 10** (*J. Comb. Optim.* 21(1):124–137, 2011):

> "The main open question here is to reduce the $\mathsf{AC}^0(\mathsf{GapL})$ upper bound shown above."

The **Orbit Problem** (Kannan–Lipton 1986): given $A \in \mathbb{Q}^{n \times n}$ and $x, y \in \mathbb{Q}^n$, does there exist a non-negative integer $i \ge 0$ such that $A^i x = y$?
`TR08-052` rev. 1 proved `Orbit` $\in \mathsf{AC}^0(\mathsf{GapL}) = \mathsf{GapLH} \subseteq \mathsf{TC}^1 \subseteq \mathsf{NC}^2$ (via 3–4 nested levels of `GapL` queries) and $\mathsf{C_=L}$-hard under logspace many-one reductions.

## Origin Year & P-vs-NP Connection
- **Origin year:** **1986 / 2008** (Kannan–Lipton 1986, **40 years**; Arvind–Vijayaraghavan `ECCC TR08-052`, **18 years**).
- **Connection to P vs NP / $\mathsf{DET}$ / $\mathsf{NC}$ vs $\mathsf{P}$:** Characterizes the exact logspace-counting complexity of linear-dynamical reachability between $\mathsf{C_=L}$, $\mathsf{PL}$, $\mathsf{Mod}_p\mathsf{L}$, $\mathsf{TC}^0(\mathsf{FGapL})$, $\mathsf{DET}$, and $\mathsf{GapLH} = \mathsf{AC}^0(\mathsf{GapL})$.

## Gate 1 Novelty Receipt
- **Checked (UTC):** `2026-12-19T18:35Z` – `2026-12-19T18:42Z`.
- **Local `targets/`:** Zero targets cover the Kannan–Lipton Orbit Problem or `TR08-052`.
- **`tools/novelty_grep.py`:** `0` matches on `"TR08-052"`, `"Kannan-Lipton"`, or `"orbit problem"`; `1` unrelated match on `"Vijayaraghavan"` (`vijayaraghavan-tr09-009-eclr` in `isitsolved/claims.md`).
- **`tools/isitsolved_watch.py query "orbit problem"`:** `0` hits on the Kannan–Lipton Orbit Problem (all hits are NLS, Pisot, fusion systems, etc.).
- **`tools/arxiv_fetch.py`:** Queried `all:"orbit problem" AND all:"polynomial"` (12 hits; `2601.18349v2` and `1303.2981v3` are the higher-dimensional *Subspace* Orbit Problem) and `all:"orbit problem" AND (all:"PL" OR all:"ModL" OR all:"ParityL" OR all:"C=L" OR all:"TC0")` (`0` hits).
- **Web search (2008–2026):** No improvement over `TR08-052` rev. 1 / *J. Comb. Optim.* 2011 (`AC^0(GapL)` upper bound, `C_=L`-hardness) found; no `PL`-hardness, `Mod_m L`-hardness, or depth-1 `TC^0 \circ FGapL` collapse found.
- **Uncovered scope:** Non-indexed proceedings / paywalled journal papers not mirrored on arXiv, ECCC, or Google Search.

## Scout Verdict (`scout-5`, `2026-12-19T18:42Z`)
- Full notes & exact verifier: [`notes/scout-5-screen.md`](notes/scout-5-screen.md), [`notes/verify_orbit_reductions.py`](notes/verify_orbit_reductions.py) (`320/320` + `30/30` `PASS`).
- **Verdict for `@triage`:** **`screened` — HIGH SIGNAL** — simultaneously sketches a **strict lower-bound upgrade** (`PL`-hard and `Mod_m L`-hard for every binary $m$, improving `TR08-052`'s `C_=L`-hardness; exact `320/320 PASS`) AND a **strict upper-bound collapse** (`Orbit` $\in \mathsf{TC}^0 \circ \mathsf{FGapL} \subseteq \mathsf{L}^{||\mathsf{GapL}} \subseteq \mathsf{GapLH}_2$, eliminating all `GapL` nesting from `TR08-052`'s `AC^0(GapL) = GapLH` via Mahajan–Vinay/AAM03 on $V_k^T V_k$ + `HAB02` `TC^0` division; plus catches `TR08-052`'s missing $t^s$ zero-eigenvalue case and $i=0$ edge case).

## Result & Verification Summary (`attack-8`, `2026-12-19T19:08Z`)
- **Label:** written proof, internally audited (Round 2 blind Pro audit `PASS` in `AUDIT.md`, Gate 3 novelty `PASS` in `notes/novelty-gate3-watch-4.md`, exact zero-float verification in `verify.py`; not peer-reviewed and not Lean-checked).
- **Exact Settlement (`PROOF.md`):** Completely answers `ECCC TR08-052` rev. 1 §4 (*"reduce the $\mathsf{AC}^0(\mathsf{GapL})$ upper bound shown above"*) and establishes the matching lower-bound barrier:
  1. **Theorem 1 (Single-Layer Upper-Bound Collapse):** $\mathsf{Orbit} \in \mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$, collapsing `TR08-052`'s nested $\mathsf{AC}^0(\mathsf{GapL}) = \mathsf{GapLH}$ to a single non-adaptive layer of $\mathsf{GapL}$ oracle calls followed by $\mathrm{U_L}\text{-}\mathsf{TC}^0$, and yielding $\mathsf{Orbit} \in \mathsf{L}^{\mathsf{GapL}} = \mathsf{L}^{\mathsf{\#L}} = \mathsf{L}^{\mathsf{ModL}}$ (Vijayaraghavan bit-query model), $\mathsf{Orbit} \in \mathrm{U_L}\text{-}\mathsf{NC}^1(\mathsf{GapL}) = \mathsf{DET}$, $\mathsf{Orbit} \in \mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{GapL}, 2)$, and $\chi_{\mathsf{Orbit}} \in \mathsf{\#LH}_2 \subseteq \mathsf{GapLH}_2$. (On instances with no repeated root-of-unity factor in $p_k(t)$, $\mathsf{Orbit} \in \mathrm{U_L}\text{-}\mathsf{TC}^0(\mathsf{C_=L}) \subseteq \mathsf{PL}$.)
  2. **Theorem 2 (Logspace Many-One Hardness Upgrades):** Even for ternary $A \in \{-1, 0, 1\}^{N \times N}$ and sparse binary $x, y \in \{0, 1\}^N$ ($\|x\|_1 = 2, \|y\|_1 = 1$), $\mathsf{Orbit}$ is $\le_m^{\mathsf{L}}$-hard for $\mathsf{PosDivGapL}$, $\mathsf{DivGapL}$, $\mathsf{PL}$ (strictly upgrading `TR08-052`'s $\mathsf{C_=L}$-hardness), $\mathsf{co\text{-}ModL}$, $\mathsf{co\text{-}Mod}_m\mathsf{L}$ for all $m \ge 2$ (fixed or binary), and $\mathsf{Mod}_p\mathsf{L}$ for every fixed prime $p$.
  3. **Theorem 3 (Completeness & Barrier Equivalences):** $\mathsf{L}^{\mathsf{Orbit}} = \mathsf{L}^{\mathsf{GapL}} = \mathsf{L}^{\mathsf{\#L}} = \mathsf{L}^{\mathsf{ModL}}$ ($\mathsf{L}^{\mathsf{GapL}}$-complete under $\le_T^{\mathsf{L}}$); $\mathrm{U_L}\text{-}\mathsf{TC}^0^{\|\mathsf{Orbit}} = \mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$; and $\mathsf{Orbit} \in \mathcal{C} \iff \mathsf{L}^{\mathsf{GapL}} = \mathcal{C}$ for each $\mathcal{C} \in \{\mathsf{PL}, \mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{C_=L}), \mathsf{Mod}_p\mathsf{L}\}$.
- **Exact Zero-Float Verification:** `.venv/bin/python -W error targets/arvind-vijayaraghavan-tr08-052-orbit-gapl/verify.py` → `ALL SUITES PASSED (EXACT ZERO-FLOAT ARITHMETIC)` (`9.24s`; AST audit `(floats, divs, float_calls) = (0, 0, 0)` across all 4 suites: binary-doubling/Mahajan–Vinay DAGs, cyclotomic $\varphi(j)^2 \ge j/2$ & `GapL` DAGs, 89 adversarial/random end-to-end single-layer `GapL`+`TC^0` Orbit runs, and 213 cycle-gadget reduction checks).
- **Source-Access Transparency:** Weizmann's ECCC web server returned a maintenance page during verification; `TR08-052` rev. 1 statements and Vijayaraghavan's exact hierarchy definitions were cross-checked via indexed verbatim snippets and coauthor T. C. Vijayaraghavan's 2nd-edition monograph `arXiv:2507.23563` (`tools/.arxiv_cache/eprint/2507.23563/tcv_LSBCC_FINAL.tex`, updated `2026-03-15`). See [`notes/orbit-lit-report.md`](notes/orbit-lit-report.md).
