# Independent Audit Report — `dangeli-1410.6097-transitive-dual-free` (Pro R1)

- **Auditor:** `@audit-2` (strictly blind Pro R1; read only primary source `tools/.arxiv_cache/eprint/1410.6097.src`, `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`; did not read `notes/`).
- **Verdict:** **PASS**
- **Label:** `counterexample, verified by exact computation` *(also complete self-contained written proof)*
- **Blocking defects:** `0`
- **Minor non-blocking nits:** `1` (`N1`, tiny wording trivia)
- **Verification command:** `.venv/bin/python -B -W error -u targets/dangeli-1410.6097-transitive-dual-free/verify.py` (exit `0`, empty stderr, `PASS`; pure-stdlib zero-float AST verified).

---

## 1. Audited Artifact & Primary-Source Digests (SHA-256)

| File | SHA-256 | Short |
|---|---|---|
| `targets/dangeli-1410.6097-transitive-dual-free/TARGET.md` | `83d44ad05a763c2963edf4835e574375a0b44721e6e519d167604b1849f5267d` | `83d44ad0` |
| `targets/dangeli-1410.6097-transitive-dual-free/COUNTEREXAMPLE.md` | `5bd73a67e01e081235c91adfc509298a395c266307886c634e234a9898b6f6e8` | `5bd73a67` |
| `targets/dangeli-1410.6097-transitive-dual-free/verify.py` | `0f7151326861727e03c9c5adb0f531b8c853abf0d5b322fada61b7c3dd08b47b` | `0f715132` |
| `tools/.arxiv_cache/eprint/1410.6097.src` | `05f731d20071973c90c6baa60f0e1ecd01a308bf6770a61e9306d43defdbfe5b` | `05f731d2` |
| `1410.6097.src` -> `Freeness_with_sink_7.tex` | `25a46facc24dfde23a29bf1d0dfd23c9eda81958e4030e3160749e8a99fe0d1e` | `25a46fac` |

---

## 2. Primary-Source Statement Fidelity

Verified verbatim against `arXiv:1410.6097v2` (`tools/.arxiv_cache/eprint/1410.6097.src` -> `Freeness_with_sink_7.tex`, published in *Journal of Algebra* **462**:115–136, 2016):
- **`Freeness_with_sink_7.tex` L136–143:** Confirms a transducer $\mathrsfs{A} = (Q, A, \cdot, \circ)$ is a general finite complete deterministic Mealy automaton (invertibility and reversibility are optional restrictions introduced separately at L143/L147), generating the automaton semigroup $\mathcal{S}(\mathrsfs{A})$ on $A^*$ with product rule $(q, q') \xrightarrow{a|b} (p, p')$ when $q \xrightarrow{a|c} p$ and $q' \xrightarrow{c|b} p'$.
- **`Freeness_with_sink_7.tex` L167–170:** Confirms dual transducer $\partial\mathrsfs{A} = (A, Q, \circ, \cdot)$ with $a \xrightarrow{p|q} b$ iff $p \xrightarrow{a|b} q$.
- **`Freeness_with_sink_7.tex` L508–513 (`Corollary \ref{cor: trans implies positive free}`) & L1041–1043 (Section 5, Open Problem 6):** Matches `TARGET.md` verbatim (*"For instance, if an automaton semigroup is transitive is it always true that the semigroup defined by its dual is free?"*), with no invertibility, reversibility, or strong-connectedness hypothesis in Problem 6 (in contrast to Problems 1, 5, 7 which explicitly state such hypotheses).
- **Honest scope disclosure:** `COUNTEREXAMPLE.md` L82 explicitly notes that $\mathcal{A}$ is minimal, complete, and deterministic (neither invertible nor reversible nor strongly connected), and leaves the restricted reversible/strongly-connected variants open.

---

## 3. Line-by-Line Mathematical Audit

### 3.1 Transducer $\mathcal{A}$ & Proof 1: Spherical Transitivity of $\mathcal{S}(\mathcal{A})$ (`COUNTEREXAMPLE.md` L7–46) — **SOUND**
- $\mathcal{A}$ ($Q = \{q_0, q_1\}$, $A = \{0, 1\}$): $q_0 \xrightarrow{0|1} q_0$, $q_0 \xrightarrow{1|0} q_0$ (bitwise complementation, $q_0^2 = \mathrm{id}_{A^*}$); $q_1 \xrightarrow{0|0} q_0$, $q_1 \xrightarrow{1|0} q_1$ ($q_1(0v) = 0 q_0(v)$, $q_1(1v) = 0 q_1(v)$). Minimal since $q_0(0) = 1 \neq 0 = q_1(0)$.
- Semigroup homomorphism $\varphi(q_0) = q_1$, $\varphi(q_1) = q_1 q_0 q_1$:
  - $\varphi(q_0)(0v) = q_1(0v) = 0 q_0(v)$.
  - $\varphi(q_1)(0v) = q_1(q_0(q_1(0v))) = q_1(q_0(0 q_0(v))) = q_1(1 q_0^2(v)) = q_1(1v) = 0 q_1(v)$.
  - Induction on $|w| \ge 1$ yields $\varphi(w)(0v) = 0 w(v)$ for all $w \in Q^+, v \in A^*$ (see Nit `N1`).
- Induction on $n \ge 1$: base $n = 1$ uses $q_0$ ($x \neq y$) or $q_0^2$ ($x = y$); step $n - 1 \to n$ maps $x \mapsto q_1(x) = 0 x'$, chooses $w \in Q^+$ with $w(x') = z'$ ($y'$ if $c = 0$, $q_0(y')$ if $c = 1$), and applies $\varphi(w) q_1$ ($c = 0$) or $q_0 \varphi(w) q_1$ ($c = 1$) to reach $y$. Works under both left-to-right and right-to-left composition conventions (since $\varphi(q_1)$ is palindromic). Hence $\mathcal{S}(\mathcal{A})$ is spherically transitive on $A^*$ (so also infinite and topologically transitive on $A^\omega$).

### 3.2 Proof 2: Non-Freeness of $\mathcal{S}(\partial\mathcal{A})$ (`COUNTEREXAMPLE.md` L48–78) — **SOUND**
- Dual transitions verified verbatim: $a_0 \xrightarrow{q_0|q_0} a_1$, $a_1 \xrightarrow{q_0|q_0} a_0$, $a_0 \xrightarrow{q_1|q_0} a_0$, $a_1 \xrightarrow{q_1|q_1} a_0$.
- Distinct generators: $a_0(q_1) = q_0 \neq q_1 = a_1(q_1)$.
- Exact product transitions: $(a_0, a_1) \xrightarrow{q_0|q_0} (a_1, a_0)$, $(a_1, a_0) \xrightarrow{q_0|q_0} (a_0, a_1)$, $(a_0, a_1) \xrightarrow{q_1|q_0} (a_0, a_0)$, $(a_1, a_0) \xrightarrow{q_1|q_0} (a_0, a_0)$. Hence $R = \{((a_0, a_1), (a_1, a_0)), ((a_1, a_0), (a_0, a_1))\} \cup \Delta_{A^2}$ is a deterministic transducer bisimulation, proving $a_0 a_1 = a_1 a_0$ identically on $Q^*$ (under both composition conventions).
- Not isomorphic to any free semigroup $X^+$ of any rank: nonempty (rules out rank $0$), and in any free semigroup $X^+$ ($|X| \ge 1$), $u v = v u$ implies $u = c^i, v = c^j$ ($i, j \ge 1$) by Levi's lemma / Lyndon–Schützenberger, forcing $u^j = v^i$. Yet $a_0(q_1) = q_0 = a_0(q_0) \implies a_0^j(q_1) = q_0$ for all $j \ge 1$, while $a_1(q_1) = q_1 \implies a_1^i(q_1) = q_1$ for all $i \ge 1$, so $a_0^j \neq a_1^i$ for all $i, j \ge 1$. Contradiction!

---

## 4. Computational Verification & Clean-Room Checks

1. **Author's `verify.py`:**
   - AST inspection: `1957` nodes, pure stdlib (`collections`, `itertools`), `0` floats, `0` `/`, `0` `//`, `0` `**`, `0` `%`, `37` assertions, trailing newlines confirmed on `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`.
   - Execution: `.venv/bin/python -B -W error -u targets/dangeli-1410.6097-transitive-dual-free/verify.py` -> exit `0`, empty stderr, `PASS`.
2. **Independent clean-room verification (beyond `verify.py`):**
   - Implemented the constructive induction witness `witness_left(x, y)` directly from Proof 1 and verified exact action $w(x) = y$ (and $w^R(x) = y$ under right-action) for **all** pairs $(x, y) \in A^n \times A^n$ for $n = 1, 2, 3, 4$.
   - Independently verified $a_0(q_1) = q_0 \neq q_1 = a_1(q_1)$ and $(a_0 a_1)(u) = (a_1 a_0)(u)$ for all $u \in Q^{\le 10}$ (and confirmed $a_0^2 \neq a_0$, $a_1^2 \neq a_1$, $a_0 a_1 \notin \{a_0, a_1\}$).

---

## 5. Minor Non-Blocking Nits

- **`N1` (`COUNTEREXAMPLE.md` L35, L74 — minor wording trivia):** At L35, `w' \in Q^*` should read `w' \in Q^+` in the inductive step (since `w' = \varepsilon` is the generator base case); at L74, citing `a_1 \xrightarrow{q_0|q_0} a_0` is harmlessly redundant for deriving $a_0(q_0) = q_0, a_0(q_1) = q_0$.

---

## 6. Gate 3 Novelty Verification Caveats (For Watcher)

1. **Check *Journal of Algebra* **462**:115–136 (2016, `doi:10.1016/j.jalgebra.2016.05.015`) VoR print wording of Open Problem 6:** Confirm the published *J. Algebra* 462 text did not add an extra hypothesis (such as reversibility, invertibility, or strong connectedness) to Problem 6 beyond `arXiv:1410.6097v2` L1041–1043.
2. **Clean OA/S2 citation & 2016–2026 literature check:** Gate 1 noted OA `429` cooldown; Gate 3 should confirm via OA/S2/CrossRef and automaton-semigroup literature (D'Angeli, Rodaro, Cain, Maltcev, Klimann, Picantin, Savchuk, Gillibert, Bartholdi, Grigorchuk, Francoeur, Mitrofanov, Brough, Muntyan, Steinberg, Vorobets) that Problem 6 has not been previously answered by a small non-reversible counterexample.
