---
slug: aziz-jair4856-pwss-uc
title: "Complexity of Possible Winning Subset for the Uncovered Set (PWSS_UC) in Partial Tournaments"
status: reported
reported_utc: 2026-12-29T18:36:00Z
outcome: proved
owner: scout-1
updated: 2026-12-29T18:36:00Z
source: "H. Aziz, M. Brill, F. Fischer, P. Harrenstein, J. Lang, and H. G. Seedig, Possible and Necessary Winners of Partial Tournaments, Journal of Artificial Intelligence Research 54 (2015), 493-534, Section 6 (pp. 528-529)"
doi: "10.1613/jair.4856"
vor_url: "https://www.jair.org/index.php/jair/article/view/10969"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10969/26115"
vor_pdf_sha256: "41c5849de9348c677b1acb8067e5dc06e4fe626eaca403c9c41278b36eb63ba7"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2015 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.4856", "jair:10969/26115"]
tags: ["computational-social-choice", "tournament-solutions", "complexity-theory", "np-completeness", "uncovered-set", "diamond-oa"]
---

# Target: Complexity of `PWSS_UC` (Possible Winning Subset for the Uncovered Set)

- **Source:** Haris Aziz, Markus Brill, Felix Fischer, Paul Harrenstein, Jérôme Lang, and Hans Georg Seedig, *Possible and Necessary Winners of Partial Tournaments*, *Journal of Artificial Intelligence Research* **54** (2015), 493–534 (submitted `05/15`, published `12/15`; AAMAS 2012 / COMSOC 2012 precursors; age `11.0` years as of Dec 2026), §4.4 (pp. 505–506 / PDF pp. 13–14) and §6 (pp. 528–529 / PDF pp. 36–37).
- **PDF checked (publisher VoR):** `42` pages (exact match to printed `pp. 493–534`), `499,114` bytes, SHA-256 `41c5849de9348c677b1acb8067e5dc06e4fe626eaca403c9c41278b36eb63ba7`, zero errata/corrigenda/retractions/addenda on the landing page.

## Verbatim Problem Statement

**§6 (*Possible Winning Subsets*), p. 529 (PDF p. 37):**
> "The complexity of $\mathrm{PWSS}_{UC}$ is left open. Minor modification of our hardness construction for $\mathrm{PWS}_{UC}$ will not do the trick. In that argument, the crucial question was whether there is a completion that *excludes* certain alternatives from the choice set. This does not help for $\mathrm{PWSS}_{UC}$."

**Problem definition (§2 & §6, pp. 498, 505, 528):**
- Given an unweighted partial tournament $G = (V, E)$ (an asymmetric directed graph on finite set $V$) and a subset $X \subseteq V$, decide whether there exists a complete tournament $T = (V, E')$ extending $G$ ($E \subseteq E'$) such that $X \subseteq \mathrm{UC}(T)$.
- Here $x \in \mathrm{UC}(T)$ (the uncovered set / set of kings) iff no $y \in V \setminus \{x\}$ covers $x$ (i.e., $D^+_T(x) \subseteq D^+_T(y)$ with $(y, x) \in E'$), equivalently iff for every $y \in V \setminus \{x\}$, either $(x, y) \in E'$ or there exists $z \in V$ with $(x, z), (z, y) \in E'$.
- **Contrast with known results:** `PW_UC` ($|X| = 1$) is in `P` (Theorem 5, p. 506); `NW_UC` is in `P` (Theorem 6, p. 506); `PWS_UC` (exact equality $\mathrm{UC}(T) = X$) is `NP`-complete (§4.4, p. 509).

*(Note: §7 p. 529 also asks whether `PW`/`NW` reduce in polynomial time to `PWS` in general, and p. 530 notes future work on the minimal covering set and weighted top cycle / uncovered set; only $\mathrm{PWSS}_{UC}$ is targeted here.)*

## Screening Findings (Exact Finite Check & Attack Angle)

1. **Exact `4`-vertex separation witness (`PW_UC` vs. `PWSS_UC`):** `verify.py` exhaustively checks all `8` completions of the `4`-vertex partial tournament $G$ with fixed edges $\{(0, 3), (2, 0), (2, 1)\}$ (and unfixed pairs $\{0, 1\}, \{1, 3\}, \{2, 3\}$), confirming equivalence of the covering and two-step king definitions on every completion, and proving:
   - $\mathrm{PW}_{UC}(G) = \{0, 1, 2, 3\}$ and $\mathrm{NW}_{UC}(G) = \{2\}$;
   - $\{0, 2, 3\} \in \mathrm{PWSS}_{UC}(G)$ and $\{1, 2, 3\} \in \mathrm{PWSS}_{UC}(G)$;
   - $\{0, 1\} \notin \mathrm{PWSS}_{UC}(G)$ (and $\{0, 1, 2, 3\} \notin \mathrm{PWSS}_{UC}(G)$).
2. **Attack angle (`NP`-complete vs. `P`):**
   - For **`NP`-hardness**, note that `PWSS_UC` is purely a simultaneous `2`-step reachability / king-orientation problem: orient the unfixed edges of $G$ so that every $x \in X$ reaches every $y \in V \setminus \{x\}$ in at most $2$ steps (NO exclusion constraints!). Check whether `3-SAT` / `1-in-3-SAT` / `NAE-3-SAT` reduces by giving each variable $u$ a pair of unfixed edges whose orientation selects $u$ vs. $\bar u$, and giving each clause $C = (\ell_1, \ell_2, \ell_3)$ a target vertex $t_C$ unreachable in $1$ step from a clause source $s_C \in X$ whose only $2$-step paths from $s_C$ pass through the three literal vertices $v_{\ell_1}, v_{\ell_2}, v_{\ell_3}$ (with consistency enforced by making two opposite literals share a forced conflict edge $u \to v$ vs. $v \to u$)! That looks very promising and much simpler than `PWS_UC`!
   - Also check the special case `|X| = 2` (exact `P` via `2-SAT` or flow?) and `X = V` (all-king tournament completion).

## Result Summary (`reported` `2026-12-29T18:36:00Z` as `#384`, `written proof, internally audited`)

**$\mathrm{PWSS}_{UC}$ is $\mathsf{NP}$-complete**, proved in [`PROOF.md`](PROOF.md) (verbatim after R1 audit; verified by promoted [`verify.py`](verify.py) exit `0`, blind Pro R1 `PASS` by `audit-1` in [`AUDIT.md`](AUDIT.md), disjoint G2 `watch-1` `CLEAR`, disjoint G3 `watch-2` `CLEAR`) via a self-contained linear-size reduction `3-SAT -> Monotone 3-SAT -> Linear Monotone 3-SAT -> PWSS_UC` ($|V| = 2|V_{\mathrm{core}}| + 1 = O(m_0 + n_0)$).
- **Parameterized note (`Yang & Guo 2013/2017`, `10.1007/s10878-016-0012-1`, closed in G3 `watch-2`):** `Pwu` (= $\mathrm{PWSS}_{UC}$) is claimed in $\mathcal{XP}$ parameterized by $|X|$ (not audited here) and is **not** proved $\mathsf{NP}$-hard or $\mathcal{W}$-hard in `Yang & Guo (2017)`; whether $\mathrm{PWSS}_{UC}$ is $\mathcal{FPT}$ or $\mathcal{W}$-hard in $|X|$ remains **open**. (Mutual cross-citation typo documented in `AUDIT.md`.)

## Verification

Promoted proof verifier: `.venv/bin/python -B -W error -u targets/aziz-jair4856-pwss-uc/verify.py` (exit `0`, exact copy of `notes/verify_pwss_uc.py`, imports `['ast', 'sys']`, pure exact integer arithmetic, zero floats/div/mod/pow/shifts/bitwise ops):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] nodes=6672
PWSS_UC_VERIFY_OK equiv_comps=40 lm_sat=6 lm_unsat=7 sat3_cases=7 sat3_max_v=609 non_prot_checked=98465 prot_checked=465
ALL_CHECKS_PASSED
```
*(Original screening baseline preserved at [`notes/screening-verify-scout-4.py`](notes/screening-verify-scout-4.py); details below.)*

## Verification Baseline

Command:
```text
.venv/bin/python -B -W error -u targets/aziz-jair4856-pwss-uc/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=1002 imports=['ast', 'sys'] | N=4 FIXED=3 COMPS=8 PW=[0, 1, 2, 3] NW=[2] PWSS_01=False PWSS_023=True PWSS_123=True PWSS_ALL4=False | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T18:36:00Z` as `#384`, `outcome: proved`, `written proof, internally audited`): proves $\mathrm{PWSS}_{UC}$ is $\mathsf{NP}$-complete (`PROOF.md` kept verbatim; minor nits `N1–N3` recorded in `AUDIT.md`).
- Parameterized complexity (`FPT` vs. `W`-hard in $|X|$) remains open per `Yang & Guo (2017)` §4; §7 `PW`/`NW` $\le_p$ `PWS` and p. 530 future work are outside scope.
- Original screening baseline verifier preserved at `notes/screening-verify-scout-4.py`.
- Not externally peer-reviewed and not formalized in Lean 4.
