---
slug: hoffmann-cs0701184-sbw-dpll-lb
title: "Exponential DPLL / resolution lower bound for symmetrical SBW_n^0"
venue: "LMCS 3(1:6):1-41 (2007)"
identifiers:
  arxiv: "cs/0701184v2"
  doi: "10.2168/LMCS-3(1:6)2007"
  lmcs: "https://lmcs.episciences.org/2228"
authors:
  - "Jörg Hoffmann"
  - "Carla Gomes"
  - "Bart Selman"
first_author_surname: "Hoffmann"
year: 2007
status: reported
verdict: PROVED
owner: scout-3
started: "2026-12-23T22:40:03Z"
updated: "2026-12-25T08:33:30Z"
---

# Target: Exponential DPLL / Resolution Lower Bound for Symmetrical $SBW_n^0$

## Paper & Open Problem

- **Paper:** Jörg Hoffmann, Carla Gomes, and Bart Selman, *"Structure and Problem Hardness: Goal Asymmetry and DPLL Proofs in SAT-Based Planning"*, *Logical Methods in Computer Science* **3**(1:6):1–41 (Feb 26, 2007), `doi:10.2168/LMCS-3(1:6)2007`, `arXiv:cs/0701184v2` (v1 29 Jan 2007, v2 26 Feb 2007).
- **Verbatim open problem** (`SBW.tex:82-85`, PDF p. 32):
  > *"We were not able to prove an exponential lower bound on DPLL refutation size for the symmetrical case (bottom end of the $k$ scale) of SBW. We conjecture that there is such a bound, and pose this question as an open problem."*
- **Parallel statement** (`introduction.tex:304-306`, PDF p. 5):
  > *"For SBW, it is an open question whether there exists an exponential lower bound on DPLL proof size in the symmetrical case; we conjecture that there is."*
- **Benchmarked meaning of "exponential in $n$":** In the same paper, Theorem 5.1 (`the:map-base-lb`, `lbproofs.tex:259-269`) proves *"Every resolution proof of $MAP_n^1$ must have size exponential in $n$"* by reducing $MAP_n^1$ to $ofPHP_n$ and invoking Razborov's lower bound $\exp(\Omega(n / (\log(n+1))^2))$ (A. Razborov, *J. Comput. System Sci.* **69**(1):3–27, 2004).

## Result

**PROVED** (matching the paper's exact notion of "exponential in $n$"): Every general (DAG) resolution refutation of $SBW_n^0$ — and hence every DPLL refutation with unit propagation (and CDCL refutation) — has size $\exp(\Omega(n / (\log n)^2))$ for all $n \ge 5$ (both odd $n = 2m - 1$ and even $n = 2m$, with $m = \lfloor(n+1)/2\rfloor$).

*(Remark: sharpening the exponent from $\Omega(n / (\log n)^2)$ to strictly $\Omega(n)$ would follow from a matching $\exp(\Omega(m))$ lower bound for $ofPHP_m$ and is not claimed here.)*

## Proof Outline

See [PROOF.md](PROOF.md) and [verify.py](verify.py):

1. Exact STRIPS/Graphplan CNF encoding of $SBW_n^0$ (matching the paper's exact variable count $3n^3 - 5n^2 - 1$ for $n = 3, \dots, 10$, and $4n^2 + 13n - 44$ for $SBW_n^{n-2}$ excluding static `NOOP-clear(b_k)`).
2. Explicit non-transitive reduction $r$ mapping $SBW_n^0$ onto $m = \lfloor(n+1)/2\rfloor$ pigeons and $m-1$ spacer-indexed time-step slots (using one dummy block $d = 2m$ moved at $t=1$ when $n = 2m$ is even).
3. Complete clause-by-clause analysis showing every clause $C \in SBW_n^0$ satisfies either $1 \in r(C)$, $\{w, \neg w\} \subseteq r(C)$, $\{w, \neg w\} \subseteq t(r(C))$, or $t(r^*(C))$ is subsumed by $ofPHP_m$ (where $t$ is the disjunctive translation from `lbproofs.tex:67-71`).
4. Tautology-safe proof simulation lemma: any DAG resolution refutation of $SBW_n^0$ of size $S$ translates into a tautology-free DAG resolution refutation of $ofPHP_m$ of size at most $m^2 S + |\mathrm{ofPHP}_m|$, with at most $(m-k)k \le m^2/4$ new resolution steps per original step.
5. Explicit DPLL+UP (with optional pure-literal rule) to DAG resolution p-simulation of size at most $(|V|+1)^2 S$ where $|V| = 3n^3 - 5n^2 - 1$.
6. Composition with Razborov (2004) on $ofPHP_m$ gives DPLL and general resolution size $\exp(\Omega(n / (\log n)^2))$.

## Dedup & Novelty Check (before `mkdir`)

- `ls targets/*0701184*`: none (`hoffmann-1509.07199-weakdet-sound-conp` is Stefan Hoffmann 2015, unrelated).
- `grep` `INDEX.md` / `RESULTS.md` for `0701184`, `gomes`, `selman`, `sbw`, `asymratio`, `10.2168/lmcs-3(1:6)`: 0 matches.
- `isitsolved_watch.py` (`LMCS-3(1:6)2007`, `hoffmann`, `0701184`) + `search_web site:isitsolved.com`: 0 relevant hits.
- `novelty_grep.py` (`LMCS-3(1:6)2007`, `hoffmann`, `SBW`, `AsymRatio`, `0701184`, `block-stacking`, `tr-lmcs07`): 0 relevant hits.
- DataCite `10.2168/LMCS-3(1:6)2007`: `total: 0`.
- OpenCitations v2 `doi:10.2168/lmcs-3(1:6)2007`: only 2 citing papers: Dilkina–Gomes–Sabharwal (CP 2007, `10.1007/978-3-540-74970-7_20`) and journal version (AMAI 2014, `10.1007/s10472-014-9407-9`), both on backdoor detection tradeoffs.
- Web search: no published resolution of the symmetrical $SBW_n^0$ DPLL/resolution lower bound found.

## Verification

- `.venv/bin/python -B -W error -u targets/hoffmann-cs0701184-sbw-dpll-lb/verify.py`: exit `0`, `ALL_CHECKS_PASSED`.
- AST check: `{'floats': [], 'float_ids': [], 'divs': []}` (zero floats, zero `Div`/`FloorDiv`).
- Verified end-to-end: exact variable counts for $n=3..10$; zero bad clauses for odd $n=5,7,9$ and even $n=6,8,10$ (up to 154,598 clauses) and across 3 harmless encoding variants (`inc_ab0`, `no_pre_ab_from`, `add_cl_to`); real 380-node DPLL+UP refutation of $SBW_5^0$ (`|V|=249, |C|=3723`) converted to a verified 42,660-line DAG resolution refutation and simulated into a verified, tautology-free 27-line DAG resolution refutation of $ofPHP_3$ (`max_steps_per_orig_step=1 <= 9`); synthetic proof exercising every Case 1 / Case 2 / `r(v)` branch; brute-force unsat check of $ofPHP_3$.
