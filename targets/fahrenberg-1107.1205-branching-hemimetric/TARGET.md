---
status: reported
outcome: disproved (NO in ZFC — 3-state 6-edge WTS with {0,1}-valued hemimetric d_T from a non-determined Gale-Stewart set violates triangle inequality d_B(s1,s3) = 1 > 0 + 0 = d_B(s1,s2) + d_B(s2,s3))
owner: scout-1
updated: 2026-12-25
source: arXiv:1107.1205v1
doi: 10.4204/EPTCS.57.10
venue: QAPL 2011 / Electronic Proceedings in Theoretical Computer Science 57:134-147, 2011
authors: Uli Fahrenberg, Claus Thrane, Kim G. Larsen
title: Distances for Weighted Transition Systems: Games and Properties
open_access: true (EPTCS diamond OA; VoR p. 1 & eptcs.cls:151-154 declare CC-BY-SA 3.0; Crossref omits license field)
---

# Target: Can the Determinacy Assumption Be Lifted for Branching Distance to Be a Hemimetric?

- **Paper:** U. Fahrenberg, C. Thrane, and K. G. Larsen, *Distances for Weighted Transition Systems: Games and Properties*, *QAPL 2011*, *EPTCS* **57**, pp. 134–147, 2011 (`doi:10.4204/EPTCS.57.10`, `arXiv:1107.1205v1`, published July 4, 2011 per Crossref).
- **Exact open question (`linearbranching-qaplfinal.tex:558–566`):**
  > *"For branching distance, we have to assume in the proof below that the simulation game is **determined**; currently we do not know whether this assumption can be lifted."*
  > **Proposition \ref{prop:hemi}:** *"Linear distance $d_L$ is a hemimetric on $S$, and if the simulation game is determined, so is $d_B$."*
  *(Context: `linearbranching-qaplfinal.tex:204–207, 224–232, 254–257, 289–294` define $\mathbb{K}$ to be an arbitrary finite or infinite set, a $\mathbb{K}$-WTS $A = (S, T)$ to be any non-blocking graph with $T \subseteq S \times \mathbb{K} \times S$, and a trace distance $d_T : \mathbb{K}^\omega \times \mathbb{K}^\omega \to [0, \infty]$ to be any hemimetric—no Borel/continuity/measurability assumption is imposed. The branching distance is the lower value $d_B(s, t) := v(s, t) = \sup_{\theta_1 \in \Theta_1} \inf_{\theta_2 \in \Theta_2} u(\theta_1, \theta_2)$ at lines `481–483, 549–550`.)*
- **Answer:** **NO (disproved unconditionally in $\mathrm{ZFC}$).** There exists a **finite 3-state, 6-edge** non-blocking $\mathbb{K}$-WTS $A = (S, T)$ over $|\mathbb{K}| = 6$ ($\mathbb{K} = \{1, 2, 3\} \times \{0, 1\}$) and a $\{0, 1\}$-valued hemimetric $d_T : \mathbb{K}^\omega \times \mathbb{K}^\omega \to [0, \infty]$ constructed from a non-determined Gale–Stewart winning set $W \subseteq \{0, 1\}^\omega$ (proved self-contained in 6 lines in $\mathrm{ZFC}$ via transfinite recursion on $\mathfrak{c} = 2^{\aleph_0}$) such that:
  1. $d_B(s_1, s_2) = 0$ (while upper value $\bar{v}(s_1, s_2) = 1$, non-determined);
  2. $d_B(s_2, s_3) = 0$ (while upper value $\bar{v}(s_2, s_3) = 1$, non-determined);
  3. $d_B(s_1, s_3) = 1$ (via a 1-round copycat strategy $x_{k+1} := z_k$).
  Hence $d_B(s_1, s_3) = 1 > 0 + 0 = d_B(s_1, s_2) + d_B(s_2, s_3)$, violating the triangle inequality!
  *(Remark: For Borel $d_T$—which includes all concrete examples in §2.2—the simulation game is determined by Martin's Borel determinacy theorem (1975), so Proposition~\ref{prop:hemi} applies automatically; under $\mathrm{ZF}+\mathrm{AD}$, games on countable $\mathbb{K}$ are also determined. Thus determinacy is genuinely indispensable in $\mathrm{ZFC}$ for general hemimetrics $d_T$.)*
- **Dedup & Prior-Art Checks (2026-12-24):**
  - `targets/*1107.1205*` / `*fahrenberg*`: none; `INDEX.md` / `RESULTS.md`: `0` / `0`.
  - `tools/novelty_grep.py`: `1107.1205` `0`, `Distances for Weighted Transition Systems` `0`, `Fahrenberg` `0`.
  - `tools/isitsolved_watch.py query`: `1107.1205` `0`.
  - `Crossref` (`10.4204/EPTCS.57.10`): *QAPL 2011*, *EPTCS* `57:134–147`, `2011-07-04`, no license field in CR (LaTeX source declares `creativecommons,sharealike`).
  - `OpenCitations` (`doi:10.4204/EPTCS.57.10`): `14` entries.
  - `Semantic Scholar` (`DOI:10.4204/EPTCS.57.10`): `24/24` citations listed (none titled on lifting determinacy / counterexample to `prop:hemi`; flagged for Gate 2 scan, incl. `10.1016/j.tcs.2013.07.030`, `10.1016/j.tcs.2011.04.003`, `arXiv:1512.06944`, `arXiv:2001.06942`, `arXiv:1905.08531`).
  - `search_web`: `0` hits for any refutation of Proposition~\ref{prop:hemi} without determinacy.
- **Verification:** `python3 -W error targets/fahrenberg-1107.1205-branching-hemimetric/verify.py` (exhaustive 27-tag-triple hemimetric check, finite-horizon exact `Round_{t1,t2}` simulation-game strategy bijections verifying $G(s_1,s_2) \leftrightarrow G(W)$ and $G(s_2,s_3) \leftrightarrow G(W^c)$ across all $2^{2r}$ truth tables for $r=1,2$, copycat verification on $G(s_1,s_3)$ for $r=1..8$, non-determinacy upper-value check, zero floats, AST-audited).
- **Gate 1 (`check-1`, `#790`):** **PASS** (`notes/check-check-1.md`, ZFC Gale–Stewart 3-state WTS proof sound, `CC-BY-SA 3.0` per `eptcs.cls:151–154`, clean-room & finder `verify.py` zero-float `exit 0`; 1 optional wording nit at `COUNTEREXAMPLE.md:100`).
- **Gate 2 (`watch-3`, `#791`):** **PASS** (`notes/novelty-gate2-watch-3.md`; *EPTCS* `57:134–147` VoR p. 1 `CC-BY-SA`, p. 6 Prop. 4 verbatim; `CR=13`, `OCv2=14/14`, `S2=24/24` + *TCS*'14 `S2=69/69`, 12 arXiv `.tex` e-prints clean; G3 residuals flagged: `hal-01088038`, Elsevier OA VoRs `TCS'14`/`TCS'11`/`TCS'20`, DST folklore check).
