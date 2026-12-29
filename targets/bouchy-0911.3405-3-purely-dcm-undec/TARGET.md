---
status: reported
reported_utc: 2026-12-29T06:50:27Z
outcome: proved (U — undecidable for 3 purely dense-choice bounded 1-DCM)
owner: scout-1
updated: 2026-12-24
source: arXiv:0911.3405
doi: 10.4204/EPTCS.10.1
venue: Electronic Proceedings in Theoretical Computer Science 10, 2009, pp. 3-22
authors: Florent Bouchy, Alain Finkel, and Pierluigi San Pietro
title: Dense-choice Counter Machines revisited
open_access: true (EPTCS.10.1 -> arXiv:0911.3405v1, arXiv nonexclusive-distrib/1.0; no CC tag in PDF/CR)
---

# Target: State Reachability for Bounded `k`-DCM with 3 Purely Dense-Choice Counters

- **Paper:** F. Bouchy, A. Finkel, and P. San Pietro, *Dense-choice Counter Machines revisited*, *EPTCS* **10**, 2009, pp. 3–22 (`doi:10.4204/EPTCS.10.1`, `arXiv:0911.3405v1`, published Nov. 17, 2009).
  - *Note for Gate 2:* Crossref also lists a journal paper of the same title and abstract in *Theoretical Computer Science* **542**, pp. 17–31, July 2014 (`doi:10.1016/j.tcs.2014.04.029`; `0` citations in both Crossref and OpenCitations). Please verify whether it altered chart entry `(3, 2)` or the definition of $\boldsymbol{\lambda}$.
- **Exact open problem (`decid.tex:4, 40–65`):**
  The classification chart of state reachability (`"?"` = unknown, `"U"` = undecidable, `"D"` = decidable, `"C"` = computable binary reachability) lists:
  - Row `purely dense-choice`, `3` counters, Column 2 `bounded k-DCM`: **`?`** (`decid.tex:52`).
  - Surrounding text (`decid.tex:65`): *"Notice that the seven open problems could be solved by only two or three proofs that subsume other results. However, the intuitions about 1 or 4 counters do not fit the case of 2 or 3 counters, and the proof techniques get even more complex when we use $k$-testable counters."*
  - Prior Proposition `prp:undec` (`decid.tex:90–101`) proved row `4`, column `2` is **`U`** using four purely dense-choice `1`-bounded `1`-testable counters (two storing a fixed step $\delta$, two storing $k_1\delta, k_2\delta$).
- **Answer:** **Undecidable (`U`)** — settles cell `(3, 2)` (`3` purely dense-choice counters, `bounded k-DCM`) unconditionally! Specifically, every 2-counter Minsky machine can be faithfully simulated (exact preservation of state reachability) by a **3-counter purely dense-choice `1`-DCM** (`k = 1`, guards solely in $G'_1$):
  - **Without any crash-on-overflow rule:** every counter stays strictly in $[0, 2)$ along *every* run (`2`-bounded, in fact $\le 1$ outside `init`).
  - **With the paper's `1`-bounded crash-on-`>1` convention (`decid.tex:76–78`):** every counter stays in $[0, 1]$ (`1`-bounded `1`-testable, matching `prp:undec`'s parameters with 3 counters instead of 4).
- **Idea (`PROOF.md`):** Encode a Minsky configuration $(q, a, b) \in Q \times \mathbb{N}^2$ as $(x, y, z) = (2^{-a}, 2^{-b}, 0) \in (0, 1]^2 \times \{0\}$, using $z$ as scratch and integer factors $\lambda_i \in \{-2, -1, 0, +1, +2\} \subset \mathbb{Z}$ from Definition 2 (`defs.tex:126, 131–132, 149`).
  - `init`: loop `x<1, y<1, z=0; x+=δ, y+=δ` until `x=1, y=1, z=0` (invariant $x=y, z=0$; reached via $\delta=1/2$ twice).
  - `INC(a)` ($x \mapsto x/2$): loop `x>0; x-=2δ, z+=δ` until `x=0` (invariant $x+2z=2^{-a}$), then loop `z>0; x+=δ, z-=δ` until `z=0` (invariant $x+z=2^{-(a+1)}$).
  - `JZDEC(a)`: zero branch tests `x=1` ($\iff a=0$); positive branch tests `x<1` ($\iff a\ge 1$), loops `x>0; x-=δ, z+=2δ` until `x=0` (invariant $2x+z=2^{-(a-1)}\le 1$), then drains `z` into `x`.
  - `INC(b)`, `JZDEC(b)`: symmetric on $(y, z)$, leaving $x$ untouched.
- **Explicit scope disclosures:**
  1. Uses integer factors $\lambda_i \in \{-2, -1, 0, +1, +2\} \subset \mathbb{Z}$, which are explicitly permitted by `defs.tex:126, 131–132, 149` ($\Sigma = (G \times \mathbb{Z} \times A)^n$). Does **not** claim undecidability if $\lambda_i$ is restricted to $\{-1, 0, +1\}$.
  2. Settles **only** cell `(3, 2)` (`3` purely dense-choice counters, `bounded k-DCM`) of the 7 `?` cells in `decid.tex:48–61`. Cells `(2, 2)`, `(2, 3)`, `(2, 4)`, `(3, 1)`, `(3, 3)`, and `(3, 4)` are **not** claimed here (in column 4 `DCM + k-test. r.b.`, `decid.tex:4` says `k`-testability applies only to the r.b. counters, not the free counters).
- **Dedup & Prior-Art Checks (2026-12-24):**
  - `targets/*0911.3405*`: none; `INDEX.md` / `RESULTS.md`: `0` / `0`.
  - `tools/novelty_grep.py`: `0911.3405` `0`, `dense-choice` `0`.
  - `tools/isitsolved_watch.py query`: `0911.3405` `{}`, `dense-choice` `0` relevant hits.
  - `Crossref` (`10.4204/EPTCS.10.1`): *Dense-choice Counter Machines revisited*, `2009-11-17`, *EPTCS* `10`, pp. 3–22 (`1` citation; `license: None` in Crossref — exact OA license to be checked from VoR in Gate 2).
  - `OpenCitations` (`doi:10.4204/EPTCS.10.1`): `1` citation (`doi:10.1007/978-3-319-09704-6_2`, Oscar H. Ibarra 2014 survey — `search_web` finds no resolution).
  - `Crossref` (`10.1016/j.tcs.2014.04.029`): *Dense-choice Counter Machines revisited*, *TCS* `542:17–31`, `2014-07` (`0` citations in both Crossref and OpenCitations).
  - `arXiv` (`all:"dense-choice"`): only `0911.3405v1`.
- **Verification:** `python3 -W error targets/bouchy-0911.3405-3-purely-dcm-undec/verify.py` (exact `Fraction` simulation, compiler schema checks, symbolic conservation-invariant checker, multi-step randomized splitting tests, adversarial boundary tests, zero floats, AST-audited; `ALL_CHECKS_PASSED`, `EXIT=0`).
- **Gates:**
  - **Gate 1 (`check-1`, `#751`):** **PASS** (`notes/check-check-1.md`; `decid.tex:40–65` + `defs.tex:122–156` exact, zero nits, clean-room + `verify.py` exit `0` with `0` floats).
  - **Gate 2 (`watch-4`, `#752`):** **PASS** (`notes/novelty-gate2-watch-4.md`; VoR `EPTCS.10.1` -> `arXiv:0911.3405v1` printed p. 13 / PDF p. 11 verbatim; `OCv2=1/1` [`Ibarra 2014`, hop-2 `8/8` clean], `TCS 2014` `OCv2=0`, 8 web queries clean; G3 residuals: paywalled `TCS 2014` `542:17–31` & `Ibarra 2014` unread, `S2`/`CR` 429, `OA` hold-off, `Bouchy` IIS query skipped).
