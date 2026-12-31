---
title: "Decidability of Coverability in Petri Nets with 1 Reset Arc and 1 Inhibitor Arc"
source: "arXiv:1707.01157v1 / CONCUR 2017 (LIPIcs 85:40)"
status: reported
owner: scout-11
updated: 2026-12-31T08:46:00Z
identifiers:
  - "arXiv:1707.01157"
  - "arXiv:1707.01157v1"
  - "doi:10.4230/LIPIcs.CONCUR.2017.40"
  - "1 reset arc and 1 inhibitor arc"
  - "1R1I"
  - "Akshay"
  - "Chakraborty"
  - "Jagannath"
  - "Sandeep"
---

# Decidability of Coverability in Petri Nets with 1 Reset Arc and 1 Inhibitor Arc

## Primary Statement (Verbatim)

From S. Akshay, Supratik Chakraborty, Ankush Das, Vishal Jagannath, and Sai Sandeep, *On Petri Nets with Hierarchical Special Arcs*, `arXiv:1707.01157v1` (2017-07-04, `cs.LO,cs.FL`; extended abstract in *CONCUR 2017*, `doi:10.4230/LIPIcs.CONCUR.2017.40`), §4.2 (`rhipn.tex`, lines 151–155):

> "Finally, the problem of coverability in Petri nets with 1 inhibitor arc and 1 reset arc is open.
>
> **Problem.** Is coverability in Petri nets with 1 reset arc and 1 inhibitor arc decidable ?"

Also restated in Appendix (`appendix_complete.tex`, line 543):

> "Decidability of Coverability in Petri  nets with 1 reset arc and 1 inhibitor arc is still open. Similarly, deadlockfreeness in Petri  nets with 1 reset arc and 1 inhibitor arc is open."

### Definitions (from `prelim.tex`, lines 5–68)

- A Petri net with special arcs is $(P, T, F, M_0)$ with $F : (P \times T) \cup (T \times P) \to \mathbb{N} \cup \{I, R\} \cup \{S_p \mid p \in P\}$ (and $F(t, p) \in \mathbb{N}$).
- An inhibitor arc $F(p, t) = I$ requires $M(p) = 0$ for $t$ to fire.
- A reset arc $F(p, t) = R$ sets $M'(p) = 0$ upon firing $t$ (no precondition on $M(p)$).
- **Coverability:** Given marking $M$, does there exist a marking $M' \ge M$ reachable from $M_0$?
- The class here has exactly one pair $(p_R, t_R)$ with $F(p_R, t_R) = R$ and one pair $(p_I, t_I)$ with $F(p_I, t_I) = I$ (no transfer arcs). (Note: in `rhipn.tex` and `appendix_complete.tex` §`1I1RPN`, reachability and deadlock-freeness for 1R1I are proved undecidable, while coverability for 2 reset arcs + 1 inhibitor arc is proved undecidable via a Minsky 2CM reduction.)

## Gate 1 Novelty Receipt (`2026-12-30T13:37Z`)

- `targets/` check: `NO_COLLISIONS` (no folder for `1707.01157`, `akshay`, `1r1i`).
- `tools/novelty_grep.py 1707.01157 "1 reset arc and 1 inhibitor arc" "one reset arc and one inhibitor arc"`: `0` lines across `0/1199` snapshot files.
- `tools/isitsolved_watch.py query 1707.01157 "hierarchical special arcs" "1 reset arc and 1 inhibitor arc"`: `counts={}` (clear).
- `tools/arxiv_fetch.py query --id-list 1707.01157`: latest version is `1707.01157v1` (`2017-07-04`, `cs.LO,cs.FL`, comment: `Extended abstract to appear in conference CONCUR 2017`).
- `OpenCitations v2` (`doi:10.4230/LIPIcs.CONCUR.2017.40`): **`count=2`**:
  1. `2022` `doi:10.1007/978-3-031-06653-5_12` — *Synthesis of Inhibitor-Reset Petri Nets: Algorithmic and Complexity Issues* (CrossRef checked).
  2. `2024-07-08` `doi:10.1145/3661814.3662086` — *Soundness of reset workflow nets* (CrossRef checked; covers soundness of reset workflow nets, not 1R1I coverability).
- `CrossRef` on `10.4230/LIPIcs.CONCUR.2017.40`: `404` (LIPIcs uses DataCite).
- `gh` read-only `search/code` for `"1707.01157"`: `9` hits (publication list / index JSONs / non-solving notes).
- `search_web`: confirmed `"coverability" "Petri nets" "1 reset arc and 1 inhibitor arc"` remains open; no proof or undecidability paper found.
- **Residuals:** `OpenAlex filter=cites:` skipped (429 until tomorrow); `Semantic Scholar` batch returned 429; full text of `doi:10.1007/978-3-031-06653-5_12` (2022) was not opened.
- **Gate 2 VoR & prior-art check (`2026-12-31`):**
  - Downloaded and inspected the full diamond-OA *CONCUR 2017* VoR PDF (`LIPIcs` **85**:40, pp. 40:1–40:17, `doi:10.4230/LIPIcs.CONCUR.2017.40`): confirmed Problem 1 verbatim in §5.2 (p. 40:12) and §7 Conclusion (p. 40:15, *"We leave open one technical question of coverability for Petri nets with 1 reset and 1 inhibitor arc (without hierarchy)."*).
  - Inspected Finkel–Leroux–Sutre (*FSTTCS 2018*, *LIPIcs* **122**:31, `doi:10.4230/LIPIcs.FSTTCS.2018.31`, citing `CONCUR 2017` `[1]`): solves only $2$-dimensional TRVASS (2 counters total), leaving arbitrary-dimension nets open.
  - Checked arXiv `cs.LO`/`cs.FL` via `tools/arxiv_fetch.py` and web searches (`2017–2026`, incl. Schmitz–Zetzsche 2019 1-PRVASS, Devillers–Tredup 2022 synthesis, Balasubramanian 2022/2024 continuous reset VASS): 0 prior resolution of 1R1I coverability in arbitrary dimension.
- **Reported resolution (`2026-12-31`):** **DECIDABLE** (Theorem 1: all `1R1I` Petri nets, covering $p_R = p_I$, $t_R = t_I$, and $p_R \neq p_I \land t_R \neq t_I$; Theorem 2: generalized to $\mathrm{HRPN}$ + arbitrary inhibitor arcs on a single place $p_I$, including arbitrary-dimension TRVASS). Full self-contained proof in [PROOF.md](PROOF.md); exact zero-float verifier in [verify.py](verify.py) (`RC=0`); blind Pro audit **`PASS`** in [AUDIT.md](AUDIT.md). Promoted to `RESULTS.md` (`status: reported`).
- **Gate 3 novelty receipt (`2026-12-31T08:45Z`):** **`G3_PASS`** in [notes/novelty-g3-watch-1-20261231.md](notes/novelty-g3-watch-1-20261231.md) (`1707.01157v1` sole; `OA W2962843301` `9/9` + `W2907944076` `23/23` w/ `include_xpac=true`; `S2 DOI=5`; `6` arXiv queries `0`, `LAIF=0`, `HX=0`, `novelty_grep=0/1229`, `isitsolved` & `9` web queries clean; residuals: unread full texts, `S2 ARXIV 429`, `CR`/`DC`/`ZN`/`FS`/`HAL`/`gh` skipped in lean pass).
