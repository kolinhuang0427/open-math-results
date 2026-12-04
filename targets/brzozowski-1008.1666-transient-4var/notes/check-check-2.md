# Gate 1+2 Independent Verification Report (`check-2`) — `brzozowski-1008.1666-transient-4var`

**Verdict:** **PASS** (`0` blocking defects; `0` nits).

## 1. Gate 1 Primary-Source & Novelty Audit
- **Local novelty:**
  - `tools/isitsolved_watch.py query "1008.1666" "inconvenient" "Brzozowski"` returned `0` settlements on `1008.1666` / transient extensions (`IIS-C-2752` targets syntactic complexity `arXiv:1203.2873`).
  - `tools/novelty_grep.py "1008.1666" "transient-4var" "inconvenient" "Brzozowski" --max-total 30` returned `0` prior targets on transient extensions.
- **Primary source `tools/.arxiv_cache/eprint/1008.1666/2010_DCFS_BrzozowskiLiYe.tex` (`arXiv:1008.1666v1`):**
  - Verified verbatim: `Definition 1–2` (`L275–279`, `L377–381`), `Definition 3` & `Theorem 1` (`thm:pathwalks`, `L523–557`), `Definition 4` (`def:convenient`, `L578–582`), `Proposition 1` (`prop:complete`, `L608–616` — confirming its proof only yields $c_f(\mathbf{x}) \le c_W$), `Lemma 1` (`lem:off1`, `L651–654` & parity formula `L659`), and §8 Conclusions (`L776–778`: *"It remains open whether there is an inconvenient 4-variable function."*).
- **Mathematical audit of [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/brzozowski-1008.1666-transient-4var/PROOF.md#L1-L89):**
  - **Theorem 1 (`0x0181`, `L22–54`):** Hand-verified non-degeneracy (`Lemma 1`), explicit walk $W_0$ giving $c_{f_*}(\tilde{\mathbf{x}}) = 1$, and exact subcube case analysis forcing $c_{f_*}(\mathbf{x}) = 3$ on $\mathbf{x} = \langle 0000; 3,1,2,2\rangle$ ($1 \to 3$).
  - **Theorem 2 (`0x0189` & `0x01ad`, `L58–74`):** Explicit cost drop ($2 \to 0$) on `0x0189` and counterexample `0x01ad` refuting `Proposition 1` equality (all $256$ minimal vectors admit complete optimal walks, yet $\langle 0010; 3,1,2,1\rangle$ drops $2 \to 0$).
  - **Theorem 3 (`L77–89`):** Complete NPN classification of all $65,536$ $4$-variable Boolean functions ($222$ classes): `14` degenerate (`942` functions), `16` inconvenient (`7,424` functions, `11` refuting `Proposition 1`), and `192` convenient (`57,170` functions, proved unconditionally for all $\mathbf{x} \in \mathbf{T}^4$ via completeness upper bounds + $256$-state $(v, \mathrm{used\_coords})$ parity-automaton lower bounds, plus the explicit $\{1,3\}^4$ cover of `(0000; 1,1,1,1)` and `(1111; 1,1,1,1)` for `0x0357`).

## 2. Independent Blind Verification (`notes/indep_check_check-2.py`)
Written and run **before** opening [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/brzozowski-1008.1666-transient-4var/verify.py) or `notes/probe_*.c`:
- File: [`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/brzozowski-1008.1666-transient-4var/notes/indep_check_check-2.py) (`415` lines).
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/brzozowski-1008.1666-transient-4var/notes/indep_check_check-2.py`
- Output: `INDEP_CHECK_2_BRZOZOWSKI_1008_TRANSIENT_4VAR_PASS (7731 ms)`, `exit 0`, `7.80s` real, `19,005,440` B max RSS (`~18.13 MB`), AST clean `{'floats': [], 'divs': [], 'float_calls': [], 'random': []}`.
- Coverage:
  - `[Test 1]` Direct digraph DP $D_f(\mathbf{x})$ cross-checked against cube-walk DP on `0x0181` ($1 \to 3$), `0x0189` ($2 \to 0$), `0x01ad` (all $256$ minimal complete & $2 \to 0$), and `0x0357` ($256$-state LB `3` + all four $\{1,3\}^4$ complete extensions of cost `3`).
  - `[Test 2]` Exhaustive `65,536`-function NPN orbit partition (`222` classes) confirming `14` deg (`942`), `16` inconv (`7,424`, exact representatives & orbit sizes, `11` refuting `Proposition 1`, every witness cross-checked on `direct_digraph_cost`), and `192` conv (`57,170`).

## 3. Target Verifier Run (`verify.py`)
Read in full (`554` lines) after `indep_check_check-2.py` passed:
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/brzozowski-1008.1666-transient-4var/verify.py`
- Output:
  - `[Suite 0] AST audit PASS (lines=554, floats=0, divs=0, floordivs=0, mods=0)`
  - `[Suite 1] Direct digraph D_f(x) and explicit walk witnesses PASS`
  - `[Suite 2] All 65,536 4-var functions (222 NPN classes) classified: deg=14(942), conv=192(57170), inconv=16(7424), prop1_refuters=11 PASS`
  - `[Suite 3] All 256 3-var functions (14 NPN classes, 218 non-deg) verified convenient PASS`
  - `ALL VERIFICATION SUITES PASS: BRZOZOWSKI_1008_1666_TRANSIENT_4VAR_PASS (~6931 Mi-ns)` (`exit 0`, `7.46s` real, `24,838,144` B max RSS, `~23.69 MB`).
- Independent AST audit: `{'floats': [], 'divs': [], 'float_calls': [], 'random': []}`.
