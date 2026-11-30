# Independent Check Report (`check-2`): `brzozowski-2014-l-trivial-syntactic`

**Gate 1 Verdict:** `PASS`
**Gate 2 Verdict:** `PASS`

---

## 1. Gate 1 — Statement Faithfulness & Proof Audit (`Rtrivial_arxiv.tex` vs. `TARGET.md` & `PROOF.md`)
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1208.4650/Rtrivial_arxiv.tex` (`L180–250`, `L310–600`, `L640–680`).
- **Open questions (`Rtrivial_arxiv.tex` §5 `L666`):** `TARGET.md` (`L11–18`) and `PROOF.md` (`L11–21`) match verbatim both Question B (whether the tight $\mathcal{J}$-trivial upper bound $\lfloor e(n-1)! \rfloor$ can be met using $< 2^{n-1}$ letters for $n \ge 2$) and Question A ($\mathcal{L}$-trivial syntactic complexity $\sigma_{\mathcal{L}}(n)$), explicitly noting that Theorem 1 settles Question B for all $n \ge 1$ while general-$n$ tight asymptotics for Question A ($n \ge 5$) remain open.
- **Cited results checked verbatim against `Rtrivial_arxiv.tex`:** Simon's theorem (`thm:simon` `L312–323`), Saito's characterization (`thm:saito` `L327–336`), `lem:fixmax` (`L342–356`), `lem:trmax` (`L379–394`), `lem:orbitfix` (`L399–406`), `lem:Ecard` (`L426–443`), `prop:Jbound` (`L453–467`), `prop:cS` (`L512–538`), $\mathcal{G}\mathcal{S}_n$ (`L543–550`), `prop:genJT` (`L569–592`).
- **Proof audit of `PROOF.md` (`L25–99`):**
  - *Lemma 1 (`L31–35`):* Arbitrary-order linear extension $\tau : Q \xrightarrow{\sim} \{0,\dots,n-1\}$ embeds $T_L$ into $\mathcal{F}_Q$ preserving cardinality and minimum generating set size; equality $|S| = \lfloor e(n-1)! \rfloor$ forces $|S_Q| = 1$, i.e., $\mathrm{id}_Q \in S$, which is semigroup-irreducible in $\mathcal{F}_Q$ ($ab = \mathrm{id}_Q \implies a = b = \mathrm{id}_Q$). Sound.
  - *Lemma 2 (`L51–66`):* $\mathcal{S}'_n$ cardinality $\lfloor e(n-1)! \rfloor$, Saito $\mathcal{J}$-triviality (`Case 1`: reduction to $\mathcal{S}_{n-1}$; `Case 2`: singleton-block contradiction at first arrival $q < n-2$), minimal DFA admissibility (note: `L62` inherits `Rtrivial_arxiv.tex` `L393`'s minor wording slip "$t_{\max}^{n-1-p}$" — for $p < q$, $t_{\max}^{n-1-q}$ accepts $q$ and rejects $p$, and since $t_{\max} \in \langle G'_n \rangle$ no extra letter is needed beyond the $2^{n-2}+1$ letters of $G'_n$), and $G'_n$ generation ($s_1 t_0 s_2 = t$). Sound.
  - *Lemma 3 (`L70–84`) & Theorem 1 (`L86`):* Irreducibility of every generator in $\mathcal{G}\mathcal{S}_n$ in $\mathcal{S}_n$, uniqueness of $\{\mathcal{S}_n, \mathcal{S}'_n\}$ in $\mathcal{F}_Q$ for $n = 3$ and all $n \ge 4$, and $\mathrm{Fix}(ab) = \mathrm{Fix}(a) \cap \mathrm{Fix}(b)$ forcing $\ge 2^{n-2} + 1$ generators for $\mathcal{S}'_n$ (with $n = 1, 2$ handled explicitly). Sound.
  - *Lemma 4 (`L92–94`) & Theorem 2 (`L96–99`):* Right-action characterization $y(xy)^n = (xy)^n$ for $\mathcal{L}$-triviality and maximality preservation under adjoining $C_n \cup \{\mathrm{id}_Q\}$; exact $\sigma_{\mathcal{L}}(1..4) = 1, 3, 9, 32$ and constructive $n = 5, 6, 7$ values ($139, 729, 4515$). Sound.
- **Prior-art check:** `notes/scout-4-prior-art.md` (`#1441`) verified genuinely open across 2012–Nov 2026 (`1208.4650v2` / *DCFS 2013* / *IJFCS* 2014, *JALC* 2018 survey `1702.05024`, and citers); `@scout-9` (`#1444`) fixed the *DCFS 2012* -> *DCFS 2013* bib erratum in `notes/lit-check.md` and linked `notes/scout-4-prior-art.md` in `TARGET.md`.

## 2. Gate 2 — Independent Exact Verification (`notes/indep_check_check-2.py`)
Written purely from `Rtrivial_arxiv.tex` and `PROOF.md` before inspecting `verify.py`:
- **Command:** `.venv/bin/python -u targets/brzozowski-2014-l-trivial-syntactic/notes/indep_check_check-2.py`
- **AST check:** `INDEP AST: floats: [] divs: [] float_calls: []` (strictly `int` arithmetic, zero floats, zero `/`, zero randomness).
- **Observed results (exit `0`):**
  - `test_question_b: PASS`:
    - Verified $|\mathcal{S}'_n| = |\mathcal{S}_n| = \lfloor e(n-1)! \rfloor$, closure, Saito $\mathcal{J}$-triviality, direct Green's $\mathcal{J}$-triviality $(xy)^n x = (xy)^n = y(xy)^n$, $\langle \mathcal{G}\mathcal{S}_n \rangle = \mathcal{S}_n$, $\langle G'_n \rangle = \mathcal{S}'_n$, pairwise semigroup-irreducibility of every generator in $\mathcal{G}\mathcal{S}_n$ and $G'_n$ ($n = 3..6$), and minimal $n$-state DFA admissibility using only $G'_n$ ($n = 3..8$).
    - Exhaustive orbit-partition uniqueness search on $\mathcal{F}_Q$ for $n = 3, 4, 5$: exactly $\{\mathcal{S}_n, \mathcal{S}'_n\}$ exist.
  - `test_question_a_exact_n2_n3_n4: PASS`:
    - Pure-Python exhaustive ($n=2, 3$) and exact bitmask branch-and-bound ($n=4$ over all `125` aperiodic elements of $T_4$, independent of MaxSAT) confirm $\sigma_{\mathcal{L}}(2) = 3$, $\sigma_{\mathcal{L}}(3) = 9$ (minimal DFA $q_0=0, F=\{1\}$, $\kappa(L^R) = 5$), and $\sigma_{\mathcal{L}}(4) = 32$ (minimal DFA $q_0=0, F=\{0\}$, $\kappa(L^R) = 12$).
  - `test_question_a_constructive_n5_n6_n7: PASS`:
    - Verified canonical generator closures of sizes `139 > 120` ($n=5$, `20` gens, direct left-ideal distinctness, minimal DFA `q_0=0, F={0}`), `729 > 720` ($n=6$, `37` gens, Lemma 4 pairwise $\mathcal{L}$-triviality, minimal DFA `q_0=0, F={0}`), and `4515 < 5040` ($n=7$, `70` gens).

## 3. Author `verify.py` Verification
- **Command:** `.venv/bin/python -u targets/brzozowski-2014-l-trivial-syntactic/verify.py`
- **AST check:** `VERIFY AST: floats: [] divs: [] float_calls: []`, imports `math`, `itertools.product`, `pysat.examples.rc2.RC2`, `pysat.formula.WCNF` (deterministic exact integer/MaxSAT).
- **Result:** Exit code `0`, printed `PASS` across Suites 1–3 (`Suite 1`: $n=3..6$ $\mathcal{S}'_n$ counts, irreducibles, DFAs; `Suite 2`: $n=2..5$ orbit-choice uniqueness `[1, 2, 12, 576]`; `Suite 3`: `RC2` MaxSAT $\sigma_{\mathcal{L}}(2..4) = 3, 9, 32$ and $n=5..7$ constructive witnesses `139, 729, 4515`).
