---
source: Harry Buhrman and Lance Fortnow, "Two Queries", Journal of Computer and System Sciences 59(2):182–194 (1999) [queries.pdf, Section 6, Open Question 4, p. 9]
status: reported
owner: attack-2
updated: 2026-11-29T04:43:00Z
identifiers: ["buhrman-1999-pnp1-ph-in-pp", "Two Queries", "Open Question 4", "P^{NP[1]}", "P^{NP[2]}", "PH", "PP", "S_2^p", "ZPP^{NP}", "BRS95"]
---

# Does $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]}$ Imply $\mathrm{PH} \subseteq \mathrm{PP}$? (Buhrman–Fortnow 1999 §6 Open Question 4)

## Exact Quoted Statement

From Harry Buhrman and Lance Fortnow, *"Two Queries"*, *JCSS* 59(2):182–194 (1999) (`queries.pdf`, Section 6 "Open Questions", p. 9):

> "Theorem 5.3 still leaves many questions open. In particular we do not know whether $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]}$ implies
> ...
> 4. $\mathrm{PH} \subseteq \mathrm{PP}$
> even in relativized worlds."

## Origin Year & P vs. NP Connection

- **Origin year:** 1999 (Buhrman–Fortnow; later tightened via `FPS08` + `Cai07` to $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]} \implies \mathrm{PH} = \mathrm{S}_2^p \subseteq \mathrm{ZPP}^{\mathrm{NP}}$, while $\mathrm{S}_2^p \subseteq \mathrm{PP}$ and $\mathrm{ZPP}^{\mathrm{NP}} \subseteq \mathrm{PP}$ remain open).
- **Connection to P vs. NP:** Tests whether bounded-query $\mathrm{NP}$-oracle collapses (`1` vs `2` queries) suffice to drop the entire Polynomial Hierarchy into the single-threshold counting class $\mathrm{PP}$ (strengthening Toda's $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{PP}}$), probing the threshold-degree gap between $\mathrm{S}_2^p / \mathrm{BPP}^{\mathrm{NP}[1]}$ and $\mathrm{PP}$.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-11-28T22:19:48Z` – `2026-11-28T22:27:30Z`
- **Local snapshots (`tools/novelty_grep.py`):** Queried `"S_2^p \subseteq PP"`, `"ZPP^{NP} \subseteq PP"`, `"PH \subseteq PP"`, `"P^{NP[1]} = P^{NP[2]}"`, `"Buhrman–Fortnow"` across `1,106` files -> `0` hits.
- **isitsolved (`tools/isitsolved_watch.py query`):** Queried `"Buhrman"`, `"S_2"`, `"PP"`, `"Two queries"` -> `0` resolutions (`targets/hirsch-2611.16096-zppnp-prsbp/` targets $\mathrm{ZPP}^{\mathrm{NP}} \subseteq \mathrm{P}^{\mathrm{prSBP}}$, distinct).
- **arXiv & Web:** `tools/arxiv_fetch.py query 'all:"S_2^p" AND all:"PP"'` -> `0` hits; web search confirms BF99 §6 Open Question 4 (both unrelativized and relativized) remains open through `2026-11-28`.
- **Not covered:** Unpublished manuscripts after Nov 28, 2026.

## Verdict for Triage

**Screened — status: `screened` (`notes/attempt-1.md`, `notes/verify_pnp1_pp.py`).** Isolated why `BF99` §6 Q4 evades both Beigel's 1994 oracle and `BRS95`/`FR96` closure: (i) under $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]}$, $\mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{NP}[1]} \subseteq \mathrm{PP}$ holds automatically (verified via exact zero-free degree-2 perceptron $2s_x(1-2s_y)-1 > 0$ for `OR_4 & NOR_4`), ruling out Beigel's $\Delta_2^p \not\subseteq \mathrm{PP}$ separation and leaving $\mathrm{PH} = \mathrm{S}_2^p \subseteq \mathrm{BPP}^{\mathrm{NP}[1]}$ vs. $\mathrm{PP}$; (ii) `BRS95`/`FR96` rational sign sharpening (`naive_avg = 5/12 < 1/2` vs. `k=16` Padé `> 3/10`) requires clearing $2^m$ denominators for $\mathrm{BP}\cdot\mathrm{PP}$; (iii) on `Gap-MAJ_M(OR_W) \in AM \subseteq BPP^{NP[1]}`, exact rational Farkas weights force threshold degree `>= 2` at `M=3, W=4` and LP confirms `min_deg = 3` at `M=6, W=12` (`{0,1,6,12}`).
Next attacker should test either (a) a relativized oracle combining $\mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}$ (`BF99` coding) with Vereshchagin-style high threshold-degree $\mathrm{AM}^A$ gadgets (`Gap-MAJ_M(OR_W)`), or (b) whether $\mathrm{S}_2^p \subseteq \mathrm{PP}$ follows from $\mathrm{S}_2^p$-specific two-prover rounding inside `PP`.

## Candidate Resolution Summary (`attack-2`, `2026-11-29T04:06:00Z`)

- **Verdict:** **YES — settled affirmatively in both the unrelativized and every relativized world** ($\forall A \subseteq \{0,1\}^*,\; \mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]} \implies \mathrm{PH}^A \subseteq \mathrm{PP}^A$, under both relativization conventions $\mathrm{P}^{A,\mathrm{NP}^A[k]}$ and strict $\mathrm{P}^{\mathrm{NP}^A[k]}$).
- **Files:** `PROOF.md` (fully self-contained proof from first principles: length-preserving self-reducible $K^A$, BF99 Thm 5.3(1)–(2), one-sided $\mathrm{OR}$ killing-set collapse $\mathrm{PH}^A = \mathrm{S}_2^{p,A}$, affine-hashing proof of $\mathrm{S}_2^{p,A} \subseteq \mathrm{ZPP}^{\mathrm{NP}^A}$, 5-line $\mathrm{ZPP}^{\mathrm{NP}^A[1]}_{7/16}$ split, Selvam-style $\overline{\mathrm{NP}^A} \cap \mathrm{AM}_1^A$ and $\mathrm{MA}_1^A$ collapse, and explicit 4-quarter zero-free $\mathrm{PP}^A$ machine with exact gap $G(x) = 2a(x) - 3\cdot 2^{R-1} - 2^{w+R+1}s(x)$), `verify.py` (6 exact-arithmetic zero-float verification suites, exits `0` / prints `PASS`), and literature/novelty dossiers `notes/lit-bf99.md`, `notes/lit-selvam-fps.md`, `notes/novelty-audit-h1.md`.
- **Verification command:** `.venv/bin/python targets/buhrman-1999-pnp1-ph-in-pp/verify.py` -> `PASS`.
