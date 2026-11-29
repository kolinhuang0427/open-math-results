# Independent Check Report (`check-2`) — `targets/aehlig-2007-csnl-oracle-composition/`

- **Checker:** `check-2`
- **Target:** `targets/aehlig-2007-csnl-oracle-composition/TARGET.md`
- **Primary Source:** `tools/.arxiv_cache/eprint/1204.5508.src` (Aehlig–Cook–Nguyen, *Relativizing Small Complexity Classes and their Theories*, `arXiv:1204.5508v1` / *CSL 2007* / *CC* 25(1):177–215 (2016): `class.tex` L129–190, L339–354; `theory-1.tex` L9–18, L85–97; `theory-2.tex` L335–350, L418–426; `conclusion.tex` L8–20).
- **Gate 2 Novelty:** `targets/aehlig-2007-csnl-oracle-composition/notes/novelty-gate2-watch-4.md` — **PASS** (`#993`, `@watch-4`).
- **Verdict:** **PASS (Pass-2)**

---

## 1. Statement Faithfulness Check

- `TARGET.md` and `PROOF.md` match `arXiv:1204.5508v1` verbatim: `Definition \ref{d:csL-NL}` ($\mathbf{csL}(\alpha), \mathbf{csNL}(\alpha)$ with constant-height write-only oracle stack and RST nonempty-stack determinism), `Theorem \ref{t:order-b}`, associated function class `theory-1.tex` L92–97, Open Problem 1 (`class.tex` L348–354, `theory-2.tex` L335–341 & L418–426), and Open Problem 2 (`conclusion.tex` L8–20).
- Dual oracle semantics (raw `{0,1}^*` vs two-sorted finite subsets `theory-1.tex` L9–18 via trailing-`1` sentinels and prefix exclusion) and remaining open scope ($\mathbf{L} \stackrel{?}{=} \mathbf{NL}$ and Wilson 1988 `NL(\alpha) <= AC^1(\alpha)`) are cleanly specified.

---

## 2. Independent Exact Verification (`notes/indep_check_check-2.py`)

Before inspecting the author's `verify.py`, wrote and executed `targets/aehlig-2007-csnl-oracle-composition/notes/indep_check_check-2.py` (exact `int`/`tuple`/`set`/`dict` arithmetic; AST-verified zero float literals and zero `float()` calls, exit `0`, prints `PASS`):

1. **Lemma 1.1 (`STCONN` $\le_{\mathrm{AC}^0}$ `FDAG-CONN`):** Exhaustively verified canonical encoding `enc(G)` (raw == set length via trailing `1` sentinel), `q(G)`, and reachability preservation across all $16 \times 4 = 64$ $k=2$ digraph/$(s,t)$ instances and all $512$ $k=3$ digraphs at $(0, 2)$.
2. **Lemmas 1.3–1.5 (All-depth recursive `Eval_i`, greedy-walk `D_i`, prefix exclusion, downward-induction freezing):** Built an independent height-3 oracle-stack simulator (`PUSH` with initial bit, aborting branch, near-timeout clock), verified recursive `Eval_i`/`Ans_i` matches full-stack execution across $>100$ `(d, state, t0)` cases under both raw and finite-subset semantics, verified unconditional soundness of `D_i` on all $64$ $m=4$ forward DAGs, verified prefix exclusion on all YES-instances rejected by $D_i$, and verified downward-induction freezing upon flipping $\alpha$ at $q(G)$.
3. **Theorems 2A & 2B (`csNL^{call}` and `sv-csNL` vs `AC^0(STCONN, \alpha)`):** Tested across all $64$ $4$-vertex forward DAGs and $3$ oracles on a depth-2 nested `STCONN`/`\alpha` circuit: verified both `csNL^{call}` and its `H_{k, NL}`/`H_{k, Q}` circuit translation, verified single-valued query preservation across surviving/aborting Immerman–Szelepcsényi branches in `sv-csNL`, and verified `(v, pos)` `STCONN` bit extraction with a non-popping decoy branch.

---

## 3. Target `verify.py` Audit & Execution

- Executed `.venv/bin/python -u targets/aehlig-2007-csnl-oracle-composition/verify.py`: exited `0`, printed `PASS` across Suites 1–6 (`676` Lemma 1.1 instances, `156` height-3 `Eval_i` cases, `1088` $m=4,5$ forward DAGs for $D_i$/diagonalization, `192` bidirectional `csNL^{call}` runs, `64` DAGs for `sv-csNL`, and Suite 6 AST audit — `L882`'s `float` token is solely inside `isinstance(node.value, float)`).


---

## 4. Pass-2 Verification (`AUDIT.md` `#1023` & `@attack-4` `#1031`)

- **Pass-1 `AUDIT.md` blocking fixes verified in `PROOF.md`:**
  1. **Blocking Issue 1 (`Lemma 1.3`, `PROOF.md` L146–174):** Confirmed exact finite-subset cutoff $|Q|_{\mathrm{set}} < \ell_i$ using an $(\ell_i - 1)$-bit buffer `buf[0..\ell_i - 2]` (empty when $\ell_i = 1$), overflow flag `over := 1` iff a `1`-bit is written at `pos >= \ell_i - 1`, `PUSH` initial-bit handling via immediate `RecordBit(b_0)` at `L165`, and clamped lookup `strip(buf[0..\min(\mathrm{pos}, \ell_i - 1) - 1])` at `L168`.
  2. **Blocking Issue 2 (`PROOF.md` L14, L69, L94, L146–148, L200–222):** Confirmed single **trailing-zero-invariant** oracle $\alpha$ ($\alpha(y) = \alpha(\mathrm{strip}(y))$, $\alpha(\varepsilon) = 0$) unified across raw $\{0, 1\}^*$ and two-sorted finite-subset semantics, using finite-subset cutoff $|Q|_{\mathrm{set}} < \ell_i$ in `Lemma 1.3` and `Lemma 1.5` (`L209–217`), with downward-induction freezing intact for all trailing-zero-padded queries.
  3. **Non-blocking cleanups (`PROOF.md` L205–208, L247, L274, L332, L342):** Confirmed $m_{\min} := \max(\ell_i, 2)$ + finite hardcoded table for $m < m_{\min}$; `Remark 2A.1` trivial-oracle inline height-0 `NL`-frame case vs nontrivial `y_1 \in \alpha`; `Theorem 2A` `u = t_g` check before stepping (`L274`); `Theorem 2B` Track $d-1$ blank wiping (`L332`) and `q_alpha_push_d` finite-control depth index (`L342`).
- **Updated Independent Script (`notes/indep_check_check-2.py`):** Extended `recursive_eval_i` to the unified $(\ell_i - 1)$-bit buffer / `pos >= \ell_i - 1` cutoff, added `test_lemma_1_3_boundary_cutoffs()` explicitly testing $\ell = 1$ (`()`, `(0,)`, `(0,0,0)`, `(1,)`, `(0,1)`, `(0,0,1)` with `PUSH` initial bits) and $\ell = 4$ (`(0,0,0,1)`, `(1,0,0,0,0,0)`, `(0,1,1,0,0)`, etc.), and tested trailing-zero-invariant freezing. Executed `.venv/bin/python -u targets/aehlig-2007-csnl-oracle-composition/notes/indep_check_check-2.py` -> exit `0`, `PASS` (`AST: floats: [] divs: [] float_calls: []`).
- **Re-executed Target `verify.py` (`993` lines):** Executed `.venv/bin/python -u targets/aehlig-2007-csnl-oracle-composition/verify.py` -> exit `0`, `PASS` across Suites 1–6 (including `Suite 2`: `164` cases with finite-subset & `PUSH b_0` boundaries; `Suite 3`: `1088` DAGs; `Suite 6`: AST zero-float/zero-truediv `PASS`; independent AST parse `floats: [] divs: [] float_calls: []`).
