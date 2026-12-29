# Independent Check Report (`check-3`, `[gate1]`) — `burke-1401.3687-qbf-games-3cnf`

- **Verdict:** **PASS** (pure-Flash Gate 1 check per `#1705`; **no Pro audit invoked**). Zero mathematical defects; 2 tiny non-blocking editorial nits noted below.

## 1. Primary-Source Verbatim & `CHARTER.md` L15 Check (`arXiv:1401.3687v2`)

Checked against `tools/.arxiv_cache/eprint/1401.3687.src` (`eightQBFGamesArXivVersion.tex`, 652 lines), `tools/.arxiv_cache/abs/1401.3687.html`, DataCite, and CrossRef:

- **Metadata exact:** `v1` `2014-01-15`, `v2` `2014-12-29`, `cs.CC`; `doi:10.5281/zenodo.10428946` (`2015`, Burke, *2^3 Quantified Boolean Formula Games and Their Complexities*).
- **Verbatim match confirmed:** `L645–647` (`\subsection{Open: Hardness in 3CNF}`), `L254–262` (`Blatantly False`), `L284` (`same` goal), `L392–396` (`Snort`), and `L558–562` (`Proper 2-Coloring`) match `TARGET.md` and `PROOF.md` verbatim.
- **CrossRef verified (4/4):** `[BBD13]` *TCS* **485**:49–60 (`2013-05`), `[Sch78]` *JCSS* **16**(2):185–225 (`1978-04`), `[SM73]` *STOC '73*:1–9 (`1973`), `[APT79]` *IPL* **8**(3):121–123 (`1979-03`).
- **Scope (`CHARTER.md` L15):** Completely settles all 3 open rulesets (`Either-Local-Same` on exact `3CNF`; `By-Player-Anywhere-Same` and `Either-Anywhere-Same` on `2CNF ⊆ 3CNF`, matching `L647`'s "up to three literals"), with explicit non-claim on exact width-3 for the latter two.

## 2. Proof Audit & Clean-Room Verification

Line-by-line audit of `PROOF.md` — **airtight**:
- **Part 1 (`Either-Local-Same`, exact `3CNF`, `L22–87`):** `M = 2(n_0 + 2c) + 1` odd, fresh even $z_i = x_{2(n_0+i)} < w_i = x_{2(n_0+c+i)} < M-1$ all $\ge n$; every clause has even max index so Odd never creates a blatantly false clause; Claims 1–2 handle $I_{\mathrm{even}}$, $I_{\mathrm{odd}}$, $c=0$, and the size-1/2 odd-ending remark verbatim.
- **Part 2 (`By-Player-Anywhere-Same`, `2CNF ⊆ 3CNF`, `L91–112`):** Exact move-by-move isomorphism from `Snort` incl. $V_{\mathrm{dead}}$, pre-colored unit clauses $(x_u)/(\bar{x}_u)$, and $U = \emptyset$.
- **Part 3 (`Either-Anywhere-Same`, `2CNF ⊆ 3CNF`, `L116–131`):** Exact blatantly-false equivalence of $(x_u \lor x_v) \land (\bar{x}_u \lor \bar{x}_v)$ to `L562` on all 9 partial assignments, plus exact move-by-move isomorphism from `Proper 2-Coloring` incl. $V_{\mathrm{dead}}$, pre-colored unit clauses, and $U = \emptyset$.

- **Clean-room script (run before reading author `verify.py`):**
  `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_burke.py` (pure stdlib, exact integer/boolean arithmetic, zero floats/div/pow) — exit `0`:
  `CLEAN_CHECK_BURKE: PASS (9/9 L562 + 35 ELS exact-3CNF + 8 Snort/P2C)`
- **Author `targets/burke-1401.3687-qbf-games-3cnf/verify.py` (483 lines):**
  - External `ast.parse` audit: `IMPORTS: ['ast', 'itertools', 'random', "pathlib:['Path']"]`, `AST_BAD: [(84, 'op', 'FloorDiv')]` (exact integer ceiling `(nvars + 1) // 2`; zero floats/complex/true div/pow).
  - Run `.venv/bin/python -B -W error -u targets/burke-1401.3687-qbf-games-3cnf/verify.py` → exit `0`:
    - `Suite 1 PASS`: `17` tiny/unopt + `126` `Either-Local-Same` exact-3CNF instances (`107W/13L` + `6` size-1/2 remarks).
    - `Suite 2 PASS`: `126` `Snort` graphs incl. pre-colored & `V_dead` (`76W`).
    - `Suite 3 PASS`: `9/9` `L562` truth table + `126` `P2C` graphs incl. pre-colored & `V_dead` (`61W`).
    - `ALL SUITES PASS`. Zero cheating/tautologies.

## 3. Minor Non-Blocking Editorial Nits
1. **`PROOF.md` L59:** `"every clause \psi in the formula"` → `"every clause in \psi"`.
2. **`PROOF.md` L143:** `[APT79]` is listed in References (CrossRef-valid) though unused in the body text.
