# Gate 1 Independent Check Report — `check-3`

**Target:** `targets/hansen-0901.4430-modsat-hm/` (`arXiv:0901.4430v4`, *LMCS* **5**(2:2):1–38, Apr. 9, 2009, `doi:10.2168/LMCS-5(2:2)2009`, `final-lmcs.tex` `L2782–2788`)
**Verdict:** **PASS** (0 blocking defects; minor optional polish nits listed below)

## 1. Primary-Source Statement Match & Metadata

- Independently fetched `arXiv:0901.4430` via `.venv/bin/python -B tools/arxiv_fetch.py {abs,eprint}` (`v1` 2009-01-28, `v2` 2009-03-27, `v3` 2009-04-09, `v4` 2009-04-20; `journal_ref`: *Logical Methods in Computer Science*, Volume 5, Issue 2, Apr. 9, 2009, `lmcs:1167`).
- CrossRef `https://api.crossref.org/works/10.2168/LMCS-5(2:2)2009` confirms authors (Helle Hvid Hansen, Clemens Kupke, Eric Pacuit), title (*Neighbourhood Structures: Bisimilarity and Basic Model Theory*), Volume 5 Issue 2, published 2009-04-09 (`c=41`); web search confirms paper no. 2, pp. 1–38.
- `TARGET.md` L20 quotes `final-lmcs.tex` `L2782–2788` verbatim (character-for-character match).
- All definitions cited match `final-lmcs.tex`: language/semantics `L707–755`, disjoint union `L1032–1052` (`d:disjointunion`), behavioural equivalence `L1288–1295`, Hennessy–Milner class `L2535–2543`, congruence criterion `L2604–2611` (`eq:modeq-congruence`, via `cor:congruence` `L2210–2219`), modal saturation `L2674–2683` (`defi:m-saturation`), finite modal compactness `L2695`, `prop:m-satur-mod-congr` `L2753–2759`, `rem:mon-m-saturation` `L2825–2836`, `prop:hm-uf` `L3941–3965`.
- Note on abstract discrepancy: `final-lmcs.tex` `L284–286` claims a Hennessy–Milner theorem for modally saturated models, while the body proves only the single-model result (`prop:m-satur-mod-congr`) and explicitly leaves the two-model class property and disjoint-union congruence open/conjectured at `L2782–2788`.
- **CHARTER.md L15 compliance:** Complete refutation of **both** the question (`L2782–2783`) and the conjecture (`L2784–2788`) without adding extra restrictions.

## 2. Independent Line-by-Line Proof Audit

Read `TARGET.md` and `COUNTEREXAMPLE.md` before viewing author `verify.py`.

- **Section 1 (Models $\mathcal{M}, \mathcal{N}$):** Valid neighbourhood models over $\mathrm{At} = \{p_j \mid j \in \omega\}$ with disjoint state sets ($S_M = \{a, b\}$, $S_N = \{a', b'\} \cup C$, $C = \{c_k : k \in \mathbb{N}\} \cup \{c_\omega\}$). $\mathcal{F} \subseteq \mathcal{P}(C)$ is cleanly defined (finite subset of $\{c_k\}$ excluding $c_\omega$, or cofinite subset containing $c_\omega$).
- **Lemma 1 (Modal-depth stabilization on $C$):** Structural induction airtight. Crucial $\Box\psi$ step: $k > \mathrm{md}(\psi) + 1 \implies k \ge 2$ and $k - 1 > \mathrm{md}(\psi)$; $\nu_N(c_\omega) = \emptyset$, and by IH $c_{k-1} \models \psi \iff c_\omega \models \psi$, preventing $\llbracket \psi \rrbracket^{\mathcal{N}} = \{c_{k-1}\}$ since $c_\omega \neq c_{k-1}$. Hence $\llbracket \varphi \rrbracket^{\mathcal{N}} \cap C \in \mathcal{F}$ for all $\varphi \in \mathcal{L}$.
- **Lemma 2 (Modal saturation):** $\mathcal{M}$ is finite (`L2695`). For $\mathcal{N}$, every finite subset of $S_N$ is modally compact, and every $A \subseteq S_N$ containing $c_\omega$ is modally compact: if $c_\omega$ satisfies all of $\Psi$, done; otherwise some $\psi^* \in \Psi$ fails at $c_\omega$, so by Lemma 1 $F := A \cap \llbracket \psi^* \rrbracket^{\mathcal{N}} \subseteq \{a', b', c_0, \dots, c_{\mathrm{md}(\psi^*)}\}$ is finite, and picking $\psi_x \in \Psi$ failing at each $x \in F$ gives a finite subset $\{\psi^*\} \cup \{\psi_x : x \in F\} \subseteq_\omega \Psi$ unsatisfiable in $A$, contradicting finite satisfiability (including $F = \emptyset$ and $\Psi = \emptyset$). Every $U \in \nu_N(s)$ and $S_N \setminus U$ for $s \in \{b', c_\omega, c_0, c_k, a'\}$ falls into one of those two classes, so $\mathcal{N}$ is modally saturated under `defi:m-saturation`.
- **Lemma 3 (Modal equivalence classes of $\mathcal{M} + \mathcal{N}$):**
  - (1) Simultaneous induction on $\varphi$ gives $a \equiv a'$ and $b \equiv b'$; at $\Box\psi$, $\llbracket \psi \rrbracket^{\mathcal{N}} \cap C \in \mathcal{F}$ always holds by Lemma 1, so $\llbracket \psi \rrbracket^{\mathcal{N}} \in \nu_N(a') \iff (a' \not\models \psi \text{ and } b' \models \psi) \iff (a \not\models \psi \text{ and } b \models \psi) \iff \llbracket \psi \rrbracket^{\mathcal{M}} \in \nu_M(a)$.
  - (2) Inclusions $\iota_1, \iota_2$ are bounded morphisms (`d:disjointunion`, `l:boundedmorph`); $p_0$ separates $\{a, a'\}$, $p_1$ separates $C$, and $\delta_k$ ($\delta_0 = p_1 \wedge \Box\top$, $\delta_k = p_1 \wedge \Box\delta_{k-1}$) defines $\{c_k\}$ since $|S_N| > 1$ and $\nu_N(c_\omega) = \emptyset$; $c_\omega$ is the unique state in $C$ refuting all $\delta_k$. Partition exact.
- **Theorem 1 (Refutation):** $X = \{b, b'\} \cup \{c_{2k} : k \in \mathbb{N}\}$ is a union of modal equivalence classes in $\mathcal{M} + \mathcal{N}$, hence modally coherent. $X \cap S_M = \{b\} \in \nu_M(a)$ so $X \in \nu(a)$, while $(X \cap S_N) \cap C = \{c_{2k} : k \in \mathbb{N}\}$ is neither finite nor cofinite in $C$, so $X \cap S_N \notin \nu_N(a')$ and $X \notin \nu(a')$.
  - (1) Refutes `(c2)` of `eq:modeq-congruence`, so $\equiv$ is not a congruence on $\mathcal{M} + \mathcal{N}$.
  - (2) Any cospan $f_1 : \mathcal{M} \to \mathcal{Z}$, $f_2 : \mathcal{N} \to \mathcal{Z}$ with $f_1(a) = f_2(a')$ factors through a bounded morphism $f : \mathcal{M} + \mathcal{N} \to \mathcal{Z}$ with $f(a) = f(a')$. Since $f$ preserves modal truth, $f^{-1}[f[X]] = X$, so the bounded-morphism condition on $W = f[X]$ yields $f[X] \in \nu_Z(f(a))$ (true) and $f[X] \in \nu_Z(f(a'))$ (false), contradiction. Hence $\mathcal{M}, a \not\rightleftharpoons_b \mathcal{N}, a'$.
- **Sanity / Non-claims:** Confirmed $\mathcal{N}$ alone satisfies `prop:m-satur-mod-congr` (every $U \in \nu_N(a')$ is modally definable), while $\mathcal{M} + \mathcal{N}$ itself is not modally saturated ($\Psi = \{p_1\} \cup \{\neg\delta_{2k}\}$ is finitely satisfiable in $X \in \nu(a)$ but not satisfiable in $X$).

## 3. Clean-Room & Author `verify.py` Verification

- **Clean-room script** (`scratch/clean_check_hansen.py`, zero floats, exact symbolic `SymSetN` representation of the infinite model $\mathcal{N}$ with zero truncation):
  - Command: `.venv/bin/python -B -W error -u .../scratch/clean_check_hansen.py` → exit `0`, `CLEAN_ROOM_HANSEN_PASS`.
  - Verified exact singletons $\delta_0\dots\delta_{12}$, full semantic Boolean+Box closure through depth 2 (`8` → `16` → `32` truth sets) + all depth-3 $\Box$-images, 10 named formulas, Lemma 2 dichotomy, Theorem 1 witness $X$, $\mathcal{N}$-definability of sample $\nu_N(a')$ sets, and non-saturation of $\mathcal{M} + \mathcal{N}$.
- **Author `verify.py`** (read only after clean-room run):
  - Command: `.venv/bin/python -B -W error -u targets/hansen-0901.4430-modsat-hm/verify.py` → exit `0`:
    - `SUITE 1 PASS: delta_0..delta_8 define exact singletons {c_k} in N_8 and empty set in M`
    - `SUITE 2 PASS: checked 64 distinct (M,N_6) formula truth-pairs up to depth 3 (all satisfy a==a', b==b', and c_k==c_w for k>md); exact eq-class partition verified`
    - `SUITE 3 PASS: Lemma 2 modal compactness verified symbolically; 6/6 explicit nu_N(a') definability checks pass`
    - `SUITE 4 PASS: Theorem 1 witness X coherent, X in nu(a), X not in nu(a'), f^{-1}(f[X])=X obstruction verified`
    - `ALL SUITES PASS`
  - External AST audit: `IMPORTS: []`, `AST_BAD: []` (zero imports, zero float/complex constants, zero `Div`/`Pow`, zero unsafe builtins).

## 4. Non-Blocking Optional Polish Nits

1. `TARGET.md` L27 cites `L884–909` and `COUNTEREXAMPLE.md` L126 cites `L902` for the bounded-morphism condition; in `final-lmcs.tex`, `L893–910` is inside `\begin{comment}...\end{comment}` — the live definition is `defi:d:boundedmorph` at `L791–807` (`eq:b-m` at `L799–801`).
2. `COUNTEREXAMPLE.md` L122 contains raw LaTeX macro `\tup{a, a'}` (replace with `\langle a, a' \rangle`).
3. `verify.py` docstring L10–11 (`depth 7 on N_8`), L16–17 (`non-definability ... depth < K - 1`), and L106–107 comment (`explicit symbolic flag` lives in Suite 3, not `is_in_F_trunc`) slightly overstate what the individual suites print; code assertions themselves are valid.
