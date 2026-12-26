---
id: lonati-dmtcs511-dwa-scanning-relations
title: "Pairwise incomparability of S-, L-, U-, and C-directed deterministic Wang automata"
source: "Lonati and Pradella, Deterministic recognizability of picture languages with Wang automata, Discrete Mathematics and Theoretical Computer Science 12:4 (2010), 73-94, Section 6, p. 92"
identifiers: ["doi:10.46298/dmtcs.511", "dmtcs:511"]
vor_url: "https://dmtcs.episciences.org/511"
vor_pdf_url: "https://dmtcs.episciences.org/511/pdf"
vor_pdf_sha256: "7929aa98747b6afb3bc55e97ba5c3c4faa0228c2375c5d79fe86e8c53040b365"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-26T11:32:52Z"
---

## Problem Statement

Section 6 (p. 92) of Lonati and Pradella (*Discrete Mathematics & Theoretical Computer Science* **12:4**, 2010, pp. 73–94) lists the following open problem:

> "Relation among $\mathcal{L}(\mathcal{C}\text{-DWA})$, $\mathcal{L}(\mathcal{S}\text{-DWA})$ and deterministic subclasses determined by the other significant scanning strategies, such as the ones of Figure 3 (b, c)."

Here $\mathcal{S}$ is the boustrophedonic snake strategy of Figure 3(a), $\mathcal{L}$ is the nested L-like strategy of Figure 3(b) (denoted $\mathcal{J}$ in Lonati and Pradella, *RAIRO Theor. Inform. Appl.* **45:1**, 2011, pp. 163–180), $\mathcal{U}$ is the nested U-like strategy of Figure 3(c), and $\mathcal{C}$ is the spiral strategy of Figure 3(d).

## Resolution

**Proved** in `PROOF.md` (Theorem 1): the four deterministic picture language classes $\mathcal{L}(\mathcal{S}\text{-DWA})$, $\mathcal{L}(\mathcal{L}\text{-DWA})$, $\mathcal{L}(\mathcal{U}\text{-DWA})$, and $\mathcal{L}(\mathcal{C}\text{-DWA})$ are **pairwise incomparable** (all 12 ordered non-inclusions hold).

The 12 non-inclusions are witnessed by five explicit languages with finite deterministic $\mu$-DWA constructions (`verify.py` verifies exact acceptance/rejection across 1,418 test pictures with explicit finite color sets) and general communication-complexity lower bounds:

- $L_{\mathrm{lft}} \in \mathcal{L}(\mathcal{S}\text{-DWA}) \setminus (\mathcal{L}(\mathcal{L}\text{-DWA}) \cup \mathcal{L}(\mathcal{U}\text{-DWA}) \cup \mathcal{L}(\mathcal{C}\text{-DWA}))$ ($|K| = 23$; Lemma 2 with $|E_{\mathrm{in}}| = m$, $|E_{\mathrm{fb}}| = m - 1$),
- $L_{\mathrm{bot\text{-}wide}} \in \mathcal{L}(\mathcal{U}\text{-DWA}) \setminus (\mathcal{L}(\mathcal{S}\text{-DWA}) \cup \mathcal{L}(\mathcal{L}\text{-DWA}) \cup \mathcal{L}(\mathcal{C}\text{-DWA}))$ ($|K| = 13$; Lemma 1 with $|\mathrm{Cut}(t^*)| \le 4N$ for $\mathcal{S}, \mathcal{L}$, Lemma 2 for $\mathcal{C}$),
- $L_{\mathrm{top\text{-}wide}} \in \mathcal{L}(\mathcal{L}\text{-DWA}) \setminus (\mathcal{L}(\mathcal{U}\text{-DWA}) \cup \mathcal{L}(\mathcal{C}\text{-DWA}))$ ($|K| = 12$; Lemma 1 with $|\mathrm{Cut}(t^*)| \le 4N$ for $\mathcal{U}$, Lemma 2 for $\mathcal{C}$),
- $L_{\mathrm{mid\text{-}dup}} \in \mathcal{L}(\mathcal{C}\text{-DWA}) \setminus (\mathcal{L}(\mathcal{S}\text{-DWA}) \cup \mathcal{L}(\mathcal{L}\text{-DWA}) \cup \mathcal{L}(\mathcal{U}\text{-DWA}))$ ($|K| = 33$; Lemma 1 with $|\mathrm{Cut}(t^*)| \le 4N$ for $\mathcal{S}, \mathcal{L}, \mathcal{U}$),
- $L_{\mathrm{bht}} \in \mathcal{L}(\mathcal{L}\text{-DWA}) \setminus \mathcal{L}(\mathcal{S}\text{-DWA})$ ($|K| = 31$; $1$-edge cut on the final row swept right-to-left by $\mathcal{S}$).

## Verification

Command: `.venv/bin/python -B -W error -u targets/lonati-dmtcs511-dwa-scanning-relations/verify.py` (exit `0`, zero imports, zero floats, AST-clean pure integer arithmetic, `14,599` AST nodes):

```text
STRATEGIES_OK entries=(11,16,20,12) fig3x4=EXACT grid_1to8=ALL_PASS
DWAS_OK S_lft=161(|K|=23) U_bot_wide=295(|K|=13) L_top_wide=299(|K|=12) L_bht=369(|K|=31) C_mid_dup=294(|K|=33)
CUTS_OK ein_efb=(3..7) tcut<=4N bot_half_tall=(5,9,13) pigeonhole=EXACT
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Resolves Open Problem #2 of Lonati and Pradella (*DMTCS* **12:4**, 2010, §6, p. 92) for the four canonical fixed-orientation polite strategies $\mathcal{S}, \mathcal{L}, \mathcal{U}, \mathcal{C}$ of Figure 3(a–d) (equivalently $\mathcal{S}, \mathcal{J}, \mathcal{U}, \mathcal{C}$ of *RAIRO* **45:1**, 2011).
- Does **not** address Open Problem #1 (`Scan-DREC` vs. `UREC`), Open Problem #3 (`Scan-DREC` vs. deterministic 4-way automata), or dihedral/rotational closures of $\mathcal{L}(\mathcal{L}\text{-DWA})$ and $\mathcal{L}(\mathcal{U}\text{-DWA})$.
- Does **not** classify non-canonical completions of Figure 3(b, c) that switch to a different cyclic movement graph after a finite bootstrap.
- This proof is not externally peer-reviewed and has not been formalized in Lean 4.
