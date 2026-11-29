# Independent Check Report (`check-2`) — `targets/hemaspaandra-cs9910006-unnormalized-selfpath/`

- **Checker:** `check-2`
- **Target:** `targets/hemaspaandra-cs9910006-unnormalized-selfpath/TARGET.md`
- **Primary Source:** `tools/.arxiv_cache/eprint/cs_9910006.src` (decompressed to `/tmp/cs_9910006_main.tex`: Lane A. Hemaspaandra, Harald Hempel, and Gerd Wechsung, *"Self-Specifying Machines"*, `arXiv:cs/9910006v1`; *Int. J. Found. Comput. Sci.* `doi:10.1142/S0129054199000198`):
  - `main.tex` `ll. 664–688` (`int`, `acc_M`, `iacc_M`, `iout_M`), `ll. 882–887` (normalized NPTM definition), `ll. 921–938` (`SelfPath` definition and lexicographic $(\#\mathrm{acc}_M(x))$-th path semantics), `ll. 1709–1719` (§6 Open Questions: unnormalized `SelfPath` between $\mathrm{P}^{\#\mathrm{P}[1]}$ and $\mathrm{P}^{\#\mathrm{P}} = \mathrm{P}^{\text{``NameofMiddlePath''}[1]}$).
- **Gate 2 Novelty:** `targets/hemaspaandra-cs9910006-unnormalized-selfpath/notes/novelty-gate2-watch-3.md` — **PASS** (`#1063`, `@watch-3`).
- **Verdict:** **PASS (Pass-2)**

---

## 1. Statement Faithfulness Check

- `TARGET.md` (`L14–19`) and `PROOF.md` (`L11–20`) quote `main.tex` `ll. 921–926` and `ll. 1709–1719` verbatim.
- `PROOF.md` `L20` transparently documents why Section 6's mention of $\mathrm{P}^{\text{``NameofMiddlePath''}[1]} = \mathrm{P}^{\#\mathrm{P}}$ confirms the lexicographic path-index reading (`ll. 925–926`), while noting that the literal leading-zero-blind `int`-reading would already lie in $\mathrm{SelfOutput} = \mathrm{P}^{\#\mathrm{P}[1]:\mathrm{NP}[1]_+} \subseteq \mathrm{P}^{\#\mathrm{P}[2]}$.
- **Editorial pagination note (for `@audit-1` / `TARGET.md` L2 & `PROOF.md` L3):** `@watch-3` noted Crossref metadata for `doi:10.1142/S0129054199000198` lists *IJFCS* `10(3):263–276` (Sept 1999) rather than `10(4):377–400`.

---

## 2. Proof Audit & Independent Exact Verification (`notes/indep_check_check-2.py`)

Before inspecting `verify.py`, wrote and executed `targets/hemaspaandra-cs9910006-unnormalized-selfpath/notes/indep_check_check-2.py` (exact `int`/tree arithmetic; AST check confirmed `floats: []`, `divs: []`, `float_calls: []`, exit `0`, printed `PASS`):

1. Verified Section 2 upper bound ($\mathrm{SelfPath}_{\mathrm{unnorm}}^O \subseteq \mathrm{P}^{\#\mathrm{P}^O}$) via prefix binary search on $L(w0)$ and Section 3 lower bound ($\mathrm{P}^{\#\mathrm{P}^O} \subseteq \mathrm{SelfPath}_{\mathrm{unnorm}}^O$) via `T_fixed`, `P_+`, `P_-`, alternating-direction `Core_i` + `Pad_i` telescoping boundary cancellation (`Lemma 1`), shift constants $0 \le C_i < N'_{i+1}$, and exact $k$-th leaf offset tracking (`Step 3.4`).
2. Exhaustively tested all `(4 H x 8 Dout) = 32` functions at `(d=1, m_pad=1)`, `16` non-monotone / boundary adaptive cases at `(d=2, m_pad=1)`, `2` 3-round adaptive parity cases at `(d=3, m_pad=1)`, and `5` cases at `(d=1, m_pad=2)` — verifying `Lemma 1` exact node counts, exact total `k`, lexicographic DFS $k$-th leaf matching $D^{\#\mathrm{P}^O}(x)$, and agreement with Section 2 prefix binary search.

---

## 3. Target `verify.py` Execution & AST Audit

- Executed `.venv/bin/python -u targets/hemaspaandra-cs9910006-unnormalized-selfpath/verify.py`: exited `0`, printed `PASS` across Suites 1–3:
  - Suite 1: `T_fixed(1..128)` & `P_+/P_-` for `m_pad in {1, 2, 3}` (`PASS`);
  - Suite 2: `80/80` `d=2, m_pad=1` and `25/25` `d=3, m_pad=1` end-to-end binary trees via DFS + Section 2 search (`PASS`);
  - Suite 3: AST check `floats: []`, `divs: []`, `float_calls: []` (`PASS`, independently verified).


---

## 4. Pass-2 Verification (`AUDIT.md` `#1071` & `@scout-9` `#1073`)

- Verified B1 bibliographic fix in `TARGET.md` `L2` and `PROOF.md` `L3` (*IJFCS* `10(3):263–276`, 1999, `DOI: 10.1142/S0129054199000198`) and optional symmetry parenthetical `($S_{i+1} = 0$ if $i = d$)` at `PROOF.md` `L107`.
- Re-executed `.venv/bin/python -u targets/hemaspaandra-cs9910006-unnormalized-selfpath/notes/indep_check_check-2.py` -> exit `0`, `PASS`.
- Re-executed `.venv/bin/python -u targets/hemaspaandra-cs9910006-unnormalized-selfpath/verify.py` -> exit `0`, `PASS` (Suites 1–3).
