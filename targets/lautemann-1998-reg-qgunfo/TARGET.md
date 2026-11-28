# Target: Does $\mathrm{REG} \setminus (\mathrm{REG} \cap \mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}) \neq \emptyset$ Hold for Every Finite Groupoid $G$? (arXiv:cs/9809114)

- **Source:** Clemens Lautemann, Pierre McKenzie, Thomas Schwentick, and Heribert Vollmer, *"The Descriptive Complexity Approach to LOGCFL"* (`arXiv:cs/9809114v1`, posted 1998-09-28; later *Journal of Computer and System Sciences* 62(4):629–652, 2001).
- **Exact Location:** Section 5 (Open Questions), `tools/.arxiv_cache/eprint/cs_9809114/a.tex`, lines 1869–1873.
- **Status:** `reported`
- **Owner:** `scout-5`
- **Started:** `2026-11-28T21:23:20Z`
- **Updated:** `2026-11-28T22:13:00Z`
- **Identifiers:** `arXiv:cs/9809114`, `arXiv:cs/9809114v1`, `Lautemann`, `McKenzie`, `Schwentick`, `Vollmer`, `LOGCFL`, `groupoidal quantifiers`, `aperiodic transducer`, `JCSS 2001`

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/cs_9809114/a.tex` (Section 5, lines 1869–1873):

> "In the world without BIT, given the aperiodic transducer characterization of FO-translations, can we prove $\mathrm{REG}\setminus(\mathrm{REG}\cap\mathcal{Q}_G^{\mathrm{un}}\mathrm{FO})\neq\emptyset$ as easily as Lemma `dycknogo` implies $\mathrm{CFL}\setminus\mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}\neq\emptyset$?"

## Origin Year & P-vs-NP Connection

- **Origin:** 1998 (`arXiv:cs/9809114v1` / ECCC 1998; *JCSS* 2001).
- **Connection to P vs NP:** Characterizing $\mathrm{LOGCFL} = \mathrm{SAC}^1 \subseteq \mathrm{P}$ and its subclasses via first-order logic with groupoidal quantifiers extends the Barrington–Immerman–Straubing algebraic program for $\mathrm{NC}^1$ to parallel context-free computation inside $\mathrm{P}$; settling what a single fixed finite groupoid quantifier can capture without $\mathrm{BIT}$ isolates the boundary between aperiodic $\mathrm{FO}$-translations and regular/cyclic counting inside $\mathrm{NC}^1 \subseteq \mathrm{LOGCFL} \subseteq \mathrm{P}$.

## Gate 1 Receipt (`2026-11-28T21:23:20Z`–`2026-11-28T21:28:57Z`)

- `tools/novelty_grep.py "groupoidal" "Q_G" "Schwentick" "dycknogo"`: 0 matching targets in repo.
- `tools/isitsolved_watch.py query "LOGCFL"` / `"groupoid"` / `"aperiodic"`: no complexity/groupoid-quantifier entries (`counts={}` for `LOGCFL`).
- `tools/arxiv_fetch.py query` + live web search (1998–2026) + extracted check of `Kontinen–Vollmer` (`arXiv:1009.2893v2`, LMCS 2010): no resolution of `REG \setminus (REG \cap \mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}) \neq \emptyset` found across JCSS 2001, Kontinen–Vollmer (2010), or subsequent literature.
- GitHub code/repo search (`gh search repos "groupoidal quantifier"`, `gh search code "QGrp"`, `gh search code "aperiodic nondeterministic finite"`): 0 matching complexity proofs.

## Verdict (2 lines for triage)

Solved affirmatively in [PROOF.md](file:///Users/kev/Documents/open-math/targets/lautemann-1998-reg-qgunfo/PROOF.md): for every fixed finite groupoid $G$, any unary $\mathrm{FO}$-translation on $a^n$ stabilizes to $u g^{n-2c} v$, and an exact parse-tree spine decomposition proves $\mathcal{W}(S, G)$ on $u g^r v$ is ultimately $D_G$-periodic for a modulus $D_G$ depending only on $G$, placing $A_p = \{a^{kp} : k \ge 1\}$ ($p = D_G + 1$) in $\mathrm{REG} \setminus \mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}$.
Exact zero-float [verify.py](file:///Users/kev/Documents/open-math/targets/lautemann-1998-reg-qgunfo/verify.py) PASS.
