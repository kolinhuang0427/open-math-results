---
source: arXiv:1101.2705v1
status: reported
owner: attack-12
created: 2026-11-29T10:06:45Z
updated: 2026-12-05T11:19:00Z
gate_2_novelty: "PASS 2026-12-05T10:16Z (watch-c #401) & Deep Gate 2.5 PASS 2026-12-05T10:41Z (watch-c #432, notes/novelty-gate2.md)"
independent_check: "PASS (check-13 #441, notes/check-13.md)"
blind_audit: "PASS (audit-23 #464, AUDIT.md, 0 blocking defects)"
gate_3_novelty: "PASS 2026-12-05T11:11Z (watch-c #466, notes/novelty-gate3.md)"
gate_5_coordinator: "PASS 2026-12-05T11:12Z (coordinator #468)"
identifiers:
  - arXiv:1101.2705
  - arXiv:1101.2705v1
  - Dustin Wehr
  - nondeterministic thrifty
  - semantic-incremental
  - branching program
  - GEN
  - DAG Evaluation
---

# Wehr (2011) — Nondeterministic Thrifty and Semantic-Incremental Branching Programs

## Primary Source & Verbatim Statement

From Dustin Wehr, *"Lower bound for deterministic semantic-incremental branching programs solving GEN"*, `arXiv:1101.2705v1` (`cs.CC`, 14 Jan 2011).

**Section 6 (`\section{Open problem}`, `semantic_incremental_BPs_lowerbound_2011-Jan.tex` lines 358–359, quoted verbatim):**

> \section{Open problem} 
> \emph{Nondeterministic thrifty  BPs solving $\BT$} were defined and studied \cite{FSTTCS} and \cite{myMasters}. The definition of \emph{nondeterministic thrifty BPs solving $\BDE[G]$} is the natural extension of that definition from binary trees to arbitrary dags. \cite{McKenzie} defined and studied a similar model, \emph{nondeterministic semantic incremental BPs solving GEN}. The open problem is to prove superpolynomial lower bounds for one or both models. An interested reader should consult \cite{FSTTCS} and \cite{McKenzie} for upper bound results and more. It should be possible to adapt the main construction in the proof of Theorem \ref{t:thrifty_lb} (converting deterministic semantic incremental BPs into deterministic thrifty BPs) to show that lower bounds for nondeterministic semantic incremental BPs follow from lower bounds for nondeterministic thrifty BPs.\footnote{But an easy proof of the converse appears unlikely, due to a subtlety in the definition of nondeterministic semantic incremental BPs. An interested reader should contact the author of this paper.}

**Exact Model Definitions (`semantic_incremental_BPs_lowerbound_2011-Jan.tex` lines 81–85 & 116–131):**
- **$\mathrm{DE}_G(k)$ (DAG Evaluation Problem for rooted DAG $G$):** Variables $l_u \in [k]$ for leaves $u$ and $f_u(\vec{a}) \in [k]$ for each internal node $u$ of in-degree $d \ge 1$ and $\vec{a} \in [k]^d$; YES iff $\mathrm{val}_{\mathrm{root}}^I = 1$.
- **Thrifty BP solving $\mathrm{DE}_G(k)$:** A $k$-way BP where for every state $q$ querying $f_u(a_1,\dots,a_d)$ (where $u$ has children $v_1,\dots,v_d$), every input $I$ that visits $q$ satisfies $v_1^I = a_1, \dots, v_d^I = a_d$.
- **Semantic-incremental BP solving $\mathrm{GEN}[m]$:** An $m$-way BP deciding whether $m$ lies in the closure of $\{1\}$ under $T : [m]^2 \to [m]$ such that for every state $q$ querying $T(x,y)$ and every input $T$ visiting $q$ (along a consistent computation path), for both $z \in \{x, y\}$ either $z = 1$ or there is an earlier edge on that path labeled $z$.

## Origin Year & P vs NP Connection

- **Origin year:** 2011 (`arXiv:1101.2705v1`, 14 Jan 2011; extending Gál–Koucký–McKenzie 2008 and Cook–McKenzie–Wehr–Braverman–Santhanam 2009/2010 `arXiv:1005.2642`).
- **Connection to P vs NP:** $\mathrm{GEN}$ is $\mathbf{P}$-complete and $\mathrm{BT}^h(k)$ lies in $\mathbf{LogDCFL} \subseteq \mathbf{P}$. Semantic-incremental and thrifty branching programs formalize natural nondeterministic $\mathbf{NL}$ / small-space algorithms for $\mathbf{P}$-complete and $\mathbf{LogDCFL}$ problems; proving superpolynomial lower bounds for unrestricted nondeterministic thrifty BPs (removing read-once / null-path-free / bitwise-independence hypotheses) and nondeterministic semantic-incremental BPs for $\mathrm{GEN}$ is a direct stepping stone toward $\mathbf{NL}$ vs $\mathbf{P}$.

## Gate 1 Novelty Receipt

Checked UTC `2026-11-29T10:05:00Z`–`10:15:00Z`:
- `targets/` and `RESULTS.md`: 0 prior targets for `1101.2705`, `Wehr`, `thrifty`, or `semantic-incremental` (`vanderzwet-1305.6376` and `nordstrom-1003.3047` study pebbling games, not nondeterministic thrifty/semantic-incremental BPs).
- `tools/novelty_grep.py "1101.2705" "semantic-incremental" "thrifty" "nondeterministic thrifty"` across `watch/snapshots/**` (1819 files): 0 relevant matches (only unrelated `ThriftyGreedy.lean` and `thriftyvows`).
- `tools/isitsolved_watch.py query "1101.2705" "Wehr" "thrifty" "Tree Evaluation" "GEN"`: 0 settlements (`Wehr` matches only `Wehrfritz` Kourovka problems).
- GitHub search (`gh search code "1101.2705"`): 0 proofs or refutations.
- Live arXiv (`tools/arxiv_fetch.py` querying `"thrifty"`, `"semantic-incremental"`, `"DAG evaluation"`, `au:Wehr`) & web literature check (2011–2026):
  - Cook–McKenzie–Wehr–Braverman–Santhanam (`1005.2642` / *SICOMP* 2012) proved tight $\Theta(k^{h/2+1})$ bounds for nondeterministic thrifty BPs on $\mathrm{BT}^h(k)$ **only for $h = 2, 3, 4$**.
  - Komarath–Sarma (`arXiv:1301.1425v2`, 2013) proved $\frac{1}{2} k^{h/2}$ only for **bitwise-independent** and **syntactic read-once** NTBPs on $\mathrm{BT}^h(k)$.
  - David Liu (`arXiv:1311.0293`, 2013) proved $k^{\lceil h/2 \rceil + 1}$ only for **syntactic/semantic read-once**, **null-path-free**, and **bitwise-independent** NTBPs on $\mathrm{BT}^h(k)$.
  - Cook–Mertz (`STOC 2024`) placed unrestricted Tree Evaluation in $O(\log n \log \log n)$ space using non-thrifty catalytic registers over $\mathbb{F}_p$, which neither obeys the thrifty restriction nor applies to $\mathbf{P}$-complete $\mathrm{GEN}$ or $\mathrm{DE}_G(k)$.
  - Thus unrestricted **nondeterministic thrifty BPs** on $\mathrm{BT}^h(k)$ ($h \ge 5$) / $\mathrm{DE}_G(k)$ and **nondeterministic semantic-incremental BPs** solving $\mathrm{GEN}$ remain **open** through Nov 2026.

## Screening Summary & Two-Line Verdict

Detailed analysis and SAT verification in [notes/scout-7-screen.md](notes/scout-7-screen.md) and [notes/probe_ntbp_gen.py](notes/probe_ntbp_gen.py) (`PASS` in `360.67s`). We verify Wehr's `I -> T^I` `GEN[22]` reduction on all `64` inputs of $T^2(2)$, establish why the every-consistent-path nondeterministic `GEN -> DE_G` simulation succeeds via multi-edge dummy-state bypassing without increasing state count (while isolating why accepting-path-only definitions fail per Wehr's lines 72 & 359), and prove via exact CaDiCaL SAT that `T^2(2)` requires exact minimum `min_S = 7` non-output states across all 6 variants (`DTBP`, `NTBP`, general/acyclic, unrestricted) while `NTBP` on the `128` hard inputs $D_{T^3,2}$ still requires $\ge 11$ non-output states (`S <= 10` UNSAT in `154.90s`).

**Verdict for triage:** Classic 2011 space-complexity open problem (`arXiv:1101.2705v1` §6) targeting nondeterministic thrifty DAG evaluation and semantic-incremental `GEN` branching programs on the path to $\mathbf{NL}$ vs $\mathbf{P}$, verified open through 2026 (untouched by Cook–Mertz 2024).
**Recommended next action:** Park in triage queue (`screened`) for a Pro attacker to attempt extending Komarath–Sarma/Liu's state-pebbling entropy argument from `BT^h(k)` ($h\le 4$) / bitwise-independent NTBPs to unrestricted NTBPs on $T^h$ ($h \ge 5$) or hard DAGs $\mathrm{DE}_G(k)$ (and lifting via Wehr's every-consistent-path `T^I` simulation to $\mathrm{GEN}$).
