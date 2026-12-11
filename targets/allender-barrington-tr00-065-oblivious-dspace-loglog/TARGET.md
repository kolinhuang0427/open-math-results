---
source: "Eric Allender and David Mix Barrington, \"Uniform Circuits for Division: Consequences and Problems\", ECCC TR00-065 (7 September 2000), §5 pp. 14–18; extended version with William Hesse as ECCC TR01-033 (2001) and JCSS 65(4):695–716 (2002)"
status: reported
owner: attack-427
scout: scout-34
updated: 2026-12-11T07:12:00Z
identifiers:
  - "ECCC:TR00-065"
  - "ECCC:TR01-033"
  - "DSPACE(log-log-n)"
  - "oblivious-DSPACE"
  - "leveled-branching-programs"
  - "Allender-Barrington"
  - "cat:cs.CC"
---

# Target: Allender–Barrington (2000) — Oblivious vs. Non-Oblivious `DSPACE(log log n)` and Uniform Polylog-Width Branching Programs (`allender-barrington-tr00-065-oblivious-dspace-loglog`)

## Exact Problem Statement

Visually verified verbatim from `ECCC TR00-065` (`/tmp/eccc_scout34/tr00-065.pdf`, rendered with `pdftoppm`), §5 (*"Small space-bounded complexity classes"*), pp. 17–18:

> ***Theorem 5.4.** $A$ is accepted by log-time-uniform branching programs of polynomial size and width $O(\log^{O(1)} n)$ if and only if $A$ is $\mathrm{FO}$-reducible to a language accepted by an oblivious $\mathrm{DSPACE}(\log\log n)$ machine.*
>
> *"**We do not know if the restriction to oblivious machines is necessary.** If the behavior of a machine's input head is allowed to depend on the input contents, then the machine potentially has access to the $\log n$ bits of memory contained in the input head position. This might allow an otherwise space-bounded machine to solve $\mathrm{L}$-complete problems. For example, the 'non-uniform automata' of [3] are oblivious, correspond to constant-width poly-size branching programs and have the power of $\mathrm{NC}^1$. But as shown by Barrington and Immerman (reported in [10]), if the obliviousness restriction is removed, the same machines have the power of general poly-size branching programs or $\mathrm{L}$. But these machines make important use of non-uniformity, in the form of a read-only 'program tape'. **It is not clear whether a $\mathrm{DSPACE}(\log\log n)$ machine, for example, would be able to exploit the input position in the same way.**"*

### Primary Definitions (`TR00-065` §5, pp. 15–17)

- **`DSPACE(s(n))` vs. `dspace(s(n))` (p. 15):** $\mathrm{DSPACE}(s(n))$ is the class of languages accepted by deterministic Turing machines whose worktape **starts delimited by endmarkers** giving exactly $s(n)$ cells (equivalently, `dspace(s(n))` with the space bound computed beforehand, Hartmanis–Ranjan's `DEMON-SPACE`).
- **Oblivious machine:** A Turing machine whose input-head trajectory on inputs of length $n$ depends only on $n$ and the step $t$ (not on the input contents).
- **Leveled branching program (p. 17):** Vertices partitioned into columns where all edges from column $i$ go to column $i+1$ (different vertices in a column may query different input bits). Width is the maximum number of vertices per column.
- **Goal:** Determine whether every language in (non-oblivious) $\mathrm{DSPACE}(\log\log n)$ is $\mathrm{FO}$-reducible to a language accepted by an *oblivious* $\mathrm{DSPACE}(\log\log n)$ machine (equivalently, accepted by log-time-uniform leveled branching programs of polynomial size and width $\log^{O(1)} n$) — **OR** show that non-oblivious $\mathrm{DSPACE}(\log\log n)$ can exploit the $\log n$-bit input head position to solve something beyond oblivious $\mathrm{DSPACE}(\log\log n)$ (e.g., $\mathrm{L}$-complete problems, or unconditionally separate non-oblivious from oblivious $\mathrm{DSPACE}(\log\log n)$!).
  *(Note: Notice p. 18 also states a related conditional lower bound — showing $\{0^n 1^m : n \text{ is prime}\}$ is not accepted by a sweeping automaton with $\log^{O(1)} n$ states implies $\mathrm{L} \neq \mathrm{NP}$. That conditional remark is context only, NOT a requirement; either a positive oblivious simulation of `DSPACE(log log n)`, or a separation of non-oblivious vs. oblivious `DSPACE(log log n)`, or a partial simulation for restricted head-reversal classes like sweeping/few-reversal `DSPACE(log log n)`, resolves or advances this target!)*

## Origin Year & `P vs NP` Connection

- **Origin year:** **2000** (`ECCC TR00-065`, 7 September 2000; extended abstract `ECCC TR01-033`, 2001; *JCSS* 65(4):695–716, 2002 — **26 years open**).
- **Connection to `P vs NP`:** Bridges classical Turing-machine sublogarithmic space (`DSPACE(log log n)`) and uniform bounded-width branching programs (`NC^1` vs `L` / `polylog`-width BPs). In the non-uniform setting, removing obliviousness jumps power from `NC^1` (constant-width BPs) to `L` (`poly`-size BPs); resolving whether a *uniform* `DSPACE(log log n)` machine can similarly encode memory in its input-head position clarifies the exact boundary between `NC^1`, `SC`/polylog-width BPs, and `L`.

## Gate 1 Novelty Receipts (`2026-12-11T03:33Z`–`03:39Z`)

- **`targets/` collision check:** `OK` — `rg -i "TR00-065|Allender.*Barrington.*2000|DSPACE\(log log n\)"` returned `NO COLLISION`.
- **`tools/novelty_grep.py` / `isitsolved_watch.py`:** Checked in parallel in this turn.
- **Web search (zero `dblp.org` scraping):** Checked `"FO-reducible to a language accepted by an oblivious DSPACE" OR "restriction to oblivious machines" "log log n"`, confirming `TR01-033` / *JCSS* 2002 (`division.pdf`) retains the `dspace` vs `DSPACE` translational lemma and open status; zero hits resolving whether the obliviousness restriction in Theorem 5.4 is necessary.
- **Caveats for Gate 2 (`@watch-r`):** Crossref/OpenAlex/S2 returned transient `HTTP 429`. Please pull forward citations of `ECCC TR00-065`, `ECCC TR01-033`, and `HAB02` (*JCSS* 65(4):695–716, 2002) and check **Allender–Koucký**, **Barrington–Immerman**, **Geffert**, **Pighizzini**, and **Szepietowski** for whether non-oblivious `DSPACE(log log n)` was shown to simulate `L` or to reduce to oblivious `DSPACE(log log n)` (also check whether **Theorem 5.4** survived unchanged in `TR01-033` / `HAB02`!).
