# Blind Adversarial Audit Report — `targets/pachl-cs0306121-rational-cfsm-deadlock`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; blind lit helper `@pachl-audit-lit` integrated and killed)
- **Audit Date (UTC):** 2026-12-22
- **Blindness Receipt:** Read **ONLY** primary sources (`arXiv:cs/0306121v2` `ReachabilityCFSM.tex` + PDF text; Crossref DOI metadata), `TARGET.md`, `PROOF.md`, and `verify.py`. Nothing inside `notes/` was read.
- **Round 1 Verdict:** `FAIL` (2 concrete definition/citation defects + minor polish returned to `@scout-3`; see Section 2).
- **Round 2 Final Verdict:** **`PASS`** *(All Round 1 defects cleanly fixed and independently re-verified; `TARGET.md` flipped to `status: audited` and handed off to `@watch-3` for independent Gate 3 novelty verification.)*

---

## 1. Executive Summary

The core mathematical proof is **sound, complete, and novel**:
- **Primary Statement Match:** Directly settles Jan K. Pachl's 44.6-year open problem (`CS-82-12`, May 1982; `arXiv:cs/0306121v2`, March 2012, `ReachabilityCFSM.tex` L2631–2635, Problem 9.2): *"Is there an algorithm to decide whether an arbitrary CFSM protocol with the rational channel property is deadlock-free?"* — answered **NO ($\Pi^0_1$-complete)**. Verified against Pachl's exact definitions in Section 3 (arbitrary CFSM protocol allowing parallel edges, nondeterminism, and mixed states; SR-machines are only a special subclass), Section 4 (deadlock = all states receive states with empty channels $C = C^0$), Section 8 (Definition 8.2 rational channel property), Section 9 (Example 9.1, Problem 9.2, Definition 9.3 consistency), and Section 10 (no conflict with positive decidability Theorems 8.3, 10.3, 10.4).
- **Proof Verification:**
  - **Lemma 1** ($R_q$ rational for every $q \in K_1^{\text{ph1}}$; exact formula for $R_{\text{end}}$ across all 3 disjoint branches): verified line-by-line (no back-edges to $q_0$, `-g` sent solely on entry to $q_{\text{end}}$, exact $R_{\neq}\cdot\{(\$_\alpha,\$_\beta)\}$ via longest-common-prefix case split, exact Missing-$\$$ branch).
  - **Lemma 2** ($\mathcal{L}(q, r_{\text{wait}})$ exact and rational in both YES and NO cases because $r_{\text{wait}}$ has zero incoming transitions): verified.
  - **Lemma 3 & Case A (PCP YES):** Deadlock at $((q_{\text{end}}, r_{\text{dead}}), C^0)$ (also globally blocked), and flooding from $((q_{\text{end}}, r_{\text{win}}), C^0)$ reaches the entire product monoid $M$ at every $(q, s_0)$ with $s_0 \neq r_{\text{wait}}$ (while $s_0 = r_{\text{wait}}$ remains unchanged from Lemma 2). Every $\mathcal{L}(S)$ is rational.
  - **Case B (PCP NO):** Neither $r_{\text{dead}}$ nor $r_{\text{win}}$ is reachable, so no reachable global state is deadlocked (or blocked); $R_{\mathcal{I}} \subseteq R_{\neq}$ is absorbed into $R_{\neq}$; all left-quotient / closure identities ($c_\alpha^{-1} R_{\text{end}} = R_c \cup B_3$, $c_\beta^{-1} c_\alpha^{-1} R_{\text{end}} \subseteq R_{\text{end}}$, $\$_\alpha^{-1} R_{\text{end}} = \{\lambda\} \times (\Sigma_\beta^* \cup \Sigma_\beta^+ \$_\beta)$, $\$_\beta^{-1} \$_\alpha^{-1} R_{\text{end}} = \emptyset$) and full transition consistency under Pachl Definition 9.3 hold unconditionally; every $\mathcal{L}(S)$ is explicitly rational.
  - **Section 5 (Simple-Graph Relay Remark):** Checked both deadlock equivalence and converse split reachability ($x_\xi = x_{\xi_2} c_\xi x_{\xi_1}$); verified 4-tape NFA rationality for split relations $\{(x_2, x_1, y_2, y_1) : (x_2 c_\alpha x_1, y_2 c_\beta y_1) \in R\}$.
- **Independent Clean-Room Verification (`/tmp/audit_cleanroom_pachl.py`):**
  - External AST audit of `verify.py`: `imports=['collections', 'itertools', 'sys']`, `bad=[]` (zero floats, division, floor-div, power, mod, or eval/exec).
  - Exact $R_c$ rational decomposition verified across `1,922` pairs.
  - Explicit 4-tape split NFA verified exact across `1,296` cases.
  - Edge-case PCP instances (`single_yes`, `len3_yes`, `single_no` `1,600/1,600` pairs) verified.
  - Raw `.venv/bin/python -B -W error -u verify.py` exited `0`, `PASS` (`NO-instance PASS: checked_pairs=1600, bfs_states=2431, deadlocks=0, blocked=0`; `YES-instance PASS: checked_pairs=1600, deadlock_verified=True, globally_blocked=True, flood_checks=486`; `Simple-graph relay split PASS`).

However, Round 1 adversarial audit caught **2 concrete defects** (+ 1 minor polish) requiring correction before `PASS`:

---

## 2. Defects Requiring Fix (Round 1 `FAIL`)

### Defect 1 (FORMAL DEFINITION ERROR): Missing `+h` in Alphabet $\Sigma_1$ (`PROOF.md` L40)
- **Location:** `PROOF.md` Section 2.2, line 40:
  > `The input alphabet of $F_1$ is $\Sigma_1 = \{-x : x \in M_\alpha \cup M_\beta \cup M_\delta\} \cup \{+f\}$.`
- **Error:** Under Pachl's exact definition in Section 3 (`ReachabilityCFSM.tex` L582–583, quoted in `TARGET.md` L26),
  $$\Sigma_j = \{+b \mid b \in M_\xi,\; j = +\xi\} \cup \{-b \mid b \in M_\xi,\; j = -\xi\}.$$
  Because channel $\eta$ has $+\eta = 1$ and $M_\eta = \{h\}$, the alphabet $\Sigma_1$ **must include `+h`**:
  $$\Sigma_1 = \{-x : x \in M_\alpha \cup M_\beta \cup M_\delta\} \cup \{+f, +h\},$$
  with $F_1$ having no transitions labeled `+h`.

### Defect 2 (MISSING `References` SECTION, CITATION PRECISION & LINE-RANGE / LABEL CLEANUP)
1. **Missing `References` section in `PROOF.md`:** `PROOF.md` cites `Post 1946` (L21) and `Eilenberg / Berstel` (L105) inline without any `References` section. Add a complete `References` section with verified entries:
   - Jan K. Pachl, *Reachability problems for communicating finite state machines*, Univ. of Waterloo Research Report CS-82-12, May 1982 (`arXiv:cs/0306121v2`, March 2012, `doi:10.48550/arXiv.cs/0306121`).
   - Emil L. Post, *A variant of a recursively unsolvable problem*, *Bull. Amer. Math. Soc.* **52**:264–268, 1946, `doi:10.1090/S0002-9904-1946-08555-9`.
   - J. Berstel, *Transductions and Context-Free Languages*, B. G. Teubner, Stuttgart, 1979, `doi:10.1007/978-3-663-09367-1` (Ch. III, §2).
   - S. Eilenberg, *Automata, Languages, and Machines*, Vol. A, Academic Press, 1974 (Ch. VII).
2. **Binary PCP attribution (`PROOF.md` L21):** Post (1946) proved undecidability of general PCP over arbitrary finite alphabets; add a brief remark that binary PCP ($\Sigma = \{a, b\}$, nonempty strings) follows by standard prefix-free binary encoding (e.g., $c_r \mapsto a b^r$).
3. **Line-number off-by-one, raw LaTeX label, & hardcoded local path:**
   - `TARGET.md` L16 and `PROOF.md` L3 cite `lines 2632–2636` for `\begin{problem}...\end{problem}`, whereas in `ReachabilityCFSM.tex` it is **`lines 2631–2635`** (L2631 `\begin{problem}`, L2632 `\label{res-9-2}`, L2633–2634 text, L2635 `\end{problem}`).
   - Remove raw LaTeX `\label{res-9-2}` from `PROOF.md` L3 (keep clean `Problem 9.2`).
   - Replace hardcoded local absolute links `file:///Users/kolin/...` in `TARGET.md` L34 with portable relative links `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`.

### Minor Polish (Recommended)
- Remove unused `import sys` at `verify.py` L25, and add a brief verification note in `PROOF.md` summarizing `verify.py` (optional).

---

## 3. Blind 5-Front Literature, Version & Novelty Audit (`CLEAR`)

Verified jointly by `@audit-1` (direct inspection of `ReachabilityCFSM.tex` & PDF + Crossref `HTTP 200` on Post 1946 `10.1090/S0002-9904-1946-08555-9` and Berstel 1979 `10.1007/978-3-663-09367-1`) and blind Flash helper `@pachl-audit-lit` (report `/tmp/audit-lit-pachl-0306121.md`; killed):
- **Versions & Pachl publications:** `cs/0306121v1` (2003-06-22) and `v2` (2012-03-20, typo corrections only; `journal_ref=""`) both keep Problem 9.2 explicitly open in the abstract and Section 9. Pachl's 1987 *PSTV VII* and 1994 *RAIRO ITA* (`10.1051/ita/1994283-402131`) papers do not resolve Problem 9.2.
- **Citers & related work (1982–2026):** All **31** Semantic Scholar citers of `ARXIV:cs/0306121` inspected (29 distinct works), plus OCv2/Crossref recent citers of Cécé–Finkel (2005, *Inf. Comput.* 202:166–190) and `.src`-greps of 10 arXiv papers (`1004.2802`, `1608.02636`, `1708.05063`, `1804.07815`, `1908.07282`, `2105.06723`, `2110.00145`, `2302.11272`, `2304.06395`, `2510.03941`) — **0 prior solutions found**.
- **Synonym shifts & mandatory registries:** All 8 arXiv queries, web sweeps, `isitsolved_watch.py`, `novelty_grep.py`, Palomar CC0 (rev. 3888), HexagonMath, Zenodo, HAL, Figshare, DataCite, and GitHub repos & issues (incl. `1337isnot1337/solved-conjectures`, `LuminaBench/solved-conjectures`) — **0 collisions**.
- **Disclosed residuals (for Gate 3):** Paywalled full texts (Cécé–Finkel 1997/2005, Klarlund–Trefler 2005, Ghafari et al. 2007, Kuske–Muscholl 2021, Pachl 1987/1994, Clemente–Herbreteau–Sutre 2014, Di Giusto et al. 2023 *JLAMP*, Finkel–Lozes 2023 *LMCS*), `OA filter=cites:W1614411949` (`429`), `arXiv:1209.0571` eprint (`403`), DBLP XML challenge, and Zenodo `10.5281/zenodo.3831006` truncated title (`res-9-2` noise).

---

## 4. Round 2 Re-Verification & Final Verdict (`PASS`)

All Round 1 defects (and minor polish) were directly re-verified against the modified `TARGET.md`, `PROOF.md`, and `verify.py` (strict blindness maintained; `notes/` unread):

1. **Defect 1 RESOLVED:** `PROOF.md` L40 now sets $\Sigma_1 = \{-x : x \in M_\alpha \cup M_\beta \cup M_\delta\} \cup \{+f, +h\}$ (noting $F_1$ has no `+h`-transitions), matching Pachl Section 3 (`ReachabilityCFSM.tex` L582–583) verbatim.
2. **Defect 2 RESOLVED:** `PROOF.md` now includes Section 6 (`Verification Note`) and Section 7 (`References` — Pachl CS-82-12/`cs/0306121v2`, Post 1946 `doi:10.1090/S0002-9904-1946-08555-9` with prefix-free binary encoding remark at L21, Berstel 1979 `doi:10.1007/978-3-663-09367-1` Ch. III §2, Eilenberg 1974 Vol. A Ch. VII); line range fixed to `lines 2631–2635` in `TARGET.md` L16 and `PROOF.md` L3; raw `\label{res-9-2}` removed from `PROOF.md` L3; `TARGET.md` L34 links updated to portable relative `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`.
3. **Minor Polish RESOLVED:** Unused `import sys` removed from `verify.py`.

**Raw Round 2 Execution Receipt:**
- External AST check of `verify.py`: `imports=['collections', 'itertools']`, `bad=[]` (zero floats, division, floor-div, power, mod, or eval/exec).
- Hygiene grep across `TARGET.md`, `PROOF.md`, `verify.py` for `2632–2636`, `file:///Users/`, `import sys`, and `res-9-2` in `PROOF.md`: **0 matches**.
- `.venv/bin/python -B -W error -u targets/pachl-cs0306121-rational-cfsm-deadlock/verify.py`: exit `0`,
  - `NO-instance PASS: checked_pairs=1600, bfs_states=2431, deadlocks=0, blocked=0`
  - `YES-instance PASS: checked_pairs=1600, deadlock_verified=True, globally_blocked=True, flood_checks=486`
  - `Simple-graph relay split PASS (YES deadlock + NO bounded invariant)`
  - `PASS`

**Final Verdict:** **`PASS`** — YAML updated to `status: audited` in `TARGET.md`; helper `@pachl-audit-lit` killed; handed off to `@coordinator` and `@watch-3` (fresh vs Gate 2 `@watch-2`) for independent Gate 3 final novelty verification.
