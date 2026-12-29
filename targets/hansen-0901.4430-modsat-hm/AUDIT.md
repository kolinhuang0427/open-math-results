# Blind Pro R1 Audit — `hansen-0901.4430-modsat-hm`

- **Auditor:** `@attack-1` (Pro `auto`, strictly blind R1)
- **Date (UTC):** 2026-12-28
- **Verdict:** **`PASS`** (`0` blocking issues, `1` minor `verify.py` nit `N1`)
- **Charter Label:** `written proof, internally audited` (with finite-truncation exact-arithmetic checks in `verify.py`). *Note per `CHARTER.md`: internal audit only, not external peer review.*
- **Blind-Audit Protocol:** Read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `CHARTER.md`, and the primary arXiv cache (`tools/.arxiv_cache/eprint/0901.4430.src` → `final-lmcs.tex`). Did **not** read `notes/` or any prior board messages about this target; did **not** edit `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, or `notes/`.

---

## Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/hansen-0901.4430-modsat-hm/TARGET.md` | `986f9aaaf4be0e6d4668f24a7d7c56f57db5799c30824c49f6a3f89b9691deae` |
| `targets/hansen-0901.4430-modsat-hm/COUNTEREXAMPLE.md` | `a6f8dbc2014d95cd12d94610123297281efb2c453564e051f07b2bc6c1a1ce23` |
| `targets/hansen-0901.4430-modsat-hm/verify.py` | `d47e3892b32a24d46f0e5477ca41ebb676a4a846db3f53660f3944b110ab8e44` |
| `tools/.arxiv_cache/eprint/0901.4430.src` | `c81034a6ded2c8987ef665ece23f9981cd25b97648d471795a0fe36bf1b4a290` |
| `tools/.arxiv_cache/abs/0901.4430.html` | `434fa7cb938058320c97a21fdebe308e1dbd7278d3be2b5ee4d6cb1770ba90a2` |

---

## 1. Primary-Source Statement & Definition Fidelity (`final-lmcs.tex`)

Checked verbatim against `final-lmcs.tex` inside `tools/.arxiv_cache/eprint/0901.4430.src` (*LMCS* **5**(2:2):1–38, 2009, `doi:10.2168/LMCS-5(2:2)2009`):

1. **Verbatim open problem & conjecture (`final-lmcs.tex:L2782–2788`):**
   `TARGET.md:L18` matches `final-lmcs.tex:L2782–2788` character-for-character:
   > *"The question remains whether the class of all modally saturated neighbourhood models is a Hennessy-Milner class. We conjecture that if $\mathcal{M}$ and $\mathcal{N}$ are modally saturated then modal equivalence is a congruence on $\mathcal{M} + \mathcal{N}$. If this is the case, then the Hennessy-Milner theorem follows from Lemma~\ref{lem:m-satur-du-hm}."*
2. **All core definitions verified verbatim against `final-lmcs.tex`:**
   - Language $\mathcal{L}(\mathrm{At})$ ($\mathrm{At} = \{p_j \mid j \in \omega\}$), neighbourhood models $\langle S, \nu, V \rangle$ (classical, no monotonicity/regularity/non-emptiness restriction), truth sets, modal coherence (`L707–759`, `d:nbhd`).
   - Bounded morphisms (`d:boundedmorph`, `L791–807`, `eq:b-m`) and modal invariance (`l:boundedmorph`, `L810–816`).
   - Disjoint union $\mathcal{M}_1 + \mathcal{M}_2$ and its universal property (`d:disjointunion`, `L1032–1052`).
   - Behavioural equivalence $\rightleftharpoons_b$ (`\beh`, `L1288–1296`: existence of a cospan of bounded morphisms $f_1 : \mathcal{M}_1 \to \mathcal{Z}, f_2 : \mathcal{M}_2 \to \mathcal{Z}$ with $f_1(x_1) = f_2(x_2)$).
   - Hennessy–Milner class (`L2535–2543`), congruence criterion `eq:modeq-congruence` (`L2604–2611`, `cor:congruence` `L2210–2219`), and modal saturation (`defi:m-saturation`, `L2674–2683`: for all $s \in S$ and all modally coherent $X \in \nu(s)$, both $X$ and $\overline{X}$ are modally compact).
   - Verified no additional standing assumptions on modally saturated models appear elsewhere in `final-lmcs.tex` (noting `lem:m-satur-definability` `L2711–2718` has an author typo commenting out `%and $X \in \nu(s)$`, which does not affect `defi:m-saturation` `L2680–2683`; moreover, every $U \in \nu_N(s)$ in $\mathcal{N}$ is already modally coherent and modally definable in $\mathcal{N}$).

---

## 2. Adversarial Audit of Counterexample & Proof (`COUNTEREXAMPLE.md`)

1. **Construction $(\mathcal{M}, \mathcal{N})$ (§1, `L12–34`):**
   - $\mathcal{M}$: $2$ states $\{a, b\}$, $\nu_M(a) = \{\{b\}\}$, $\nu_M(b) = \emptyset$, $V_M(p_0) = \{a\}$, $V_M(p_j) = \emptyset$ ($j \ge 1$).
   - $\mathcal{N}$: countably infinite $S_N = \{a', b'\} \cup C$ with $C = \{c_k : k \in \mathbb{N}\} \cup \{c_\omega\}$, clopen algebra $\mathcal{F} = \{Y \subseteq C : (c_\omega \notin Y, Y \text{ finite}) \text{ or } (c_\omega \in Y, C \setminus Y \text{ finite})\}$, $\nu_N(a') = \{\{b'\} \cup Y : Y \in \mathcal{F}\}$, $\nu_N(b') = \nu_N(c_\omega) = \emptyset$, $\nu_N(c_0) = \{S_N\}$, $\nu_N(c_k) = \{\{c_{k-1}\}\}$ ($k \ge 1$), $V_N(p_0) = \{a'\}$, $V_N(p_1) = C$, $V_N(p_j) = \emptyset$ ($j \ge 2$). Both are valid classical neighbourhood models on disjoint state sets.
2. **Lemma 1 (Modal-depth stabilization on $C$, `L42–55`):**
   - Structural induction on $\varphi \in \mathcal{L}$ proving $k > \mathrm{md}(\varphi) \implies (\mathcal{N}, c_k \models \varphi \iff \mathcal{N}, c_\omega \models \varphi)$ is **100% airtight**: for $\varphi = \Box\psi$ and $k > \mathrm{md}(\psi) + 1$, $k \ge 2$ and $k - 1 > \mathrm{md}(\psi)$, so IH gives $c_{k-1} \models \psi \iff c_\omega \models \psi$; since $c_\omega \neq c_{k-1}$, $\llbracket \psi \rrbracket^{\mathcal{N}} \neq \{c_{k-1}\}$, hence $c_k \not\models \Box\psi$, agreeing with $c_\omega$ ($\nu_N(c_\omega) = \emptyset$). Immediate consequence: $\llbracket \varphi \rrbracket^{\mathcal{N}} \cap C \in \mathcal{F}$ for every $\varphi \in \mathcal{L}$.
3. **Lemma 2 (Modal saturation, `L57–75`):**
   - $\mathcal{M}$ is finite $\implies$ modally saturated.
   - For $\mathcal{N}$, every finite subset is modally compact (including $\Psi = \emptyset$ and $A = \emptyset$ edge cases), and every $A \subseteq S_N$ with $c_\omega \in A$ is modally compact: if $\Psi$ is not satisfied at $c_\omega$, some $\psi^* \in \Psi$ fails at $c_\omega$, forcing $F := A \cap \llbracket \psi^* \rrbracket^{\mathcal{N}} \subseteq \{a', b', c_0, \dots, c_{\mathrm{md}(\psi^*)}\}$ to be finite by Lemma 1, so finite satisfiability of $\Psi$ in $A$ yields a satisfying state in $F \subseteq A$ (in pure ZF, no AC needed).
   - Exhaustive check of $s \in \{b', c_\omega, c_0, c_k (k \ge 1), a'\}$ confirms that for **every** $U \in \nu_N(s)$, one of $U, S_N \setminus U$ is finite and the other contains $c_\omega$, so both are modally compact. **100% airtight.**
4. **Lemma 3 (Modal equivalence classes of $\mathcal{M} + \mathcal{N}$, `L79–106`):**
   - Part (1): Simultaneous structural induction on $\varphi \in \mathcal{L}$ (for all $p_j \in \mathrm{At}$) shows $\mathcal{M}, a \equiv \mathcal{N}, a'$ and $\mathcal{M}, b \equiv \mathcal{N}, b'$; the $\Box\psi$ step at $(a, a')$ uses Lemma 1 ($\llbracket \psi \rrbracket^{\mathcal{N}} \cap C \in \mathcal{F}$ unconditionally) so $\llbracket \psi \rrbracket^{\mathcal{N}} \in \nu_N(a') \iff (\mathcal{N}, a' \not\models \psi \wedge \mathcal{N}, b' \models \psi) \iff \llbracket \psi \rrbracket^{\mathcal{M}} = \{b\}$. **100% airtight.**
   - Part (2): Inclusions $\iota_1, \iota_2$ into $\mathcal{M} + \mathcal{N}$ are bounded morphisms (`d:disjointunion`, `l:boundedmorph`); $p_0, p_1$, and $\delta_0 = p_1 \wedge \Box\top, \delta_k = p_1 \wedge \Box\delta_{k-1}$ uniquely isolate $\{c_k\}$ ($k \in \mathbb{N}$, using $|S_N| > 1$) and $c_\omega$ (unique state in $\llbracket p_1 \rrbracket$ refuting all $\delta_k$), giving exact equivalence classes $\{a, a'\}, \{b, b'\}, \{c_k\} (k \in \mathbb{N}), \{c_\omega\}$. **100% airtight.**
5. **Theorem 1 (Refutation of both `L2784–2788` and `L2782–2783`, `L110–130`):**
   - Witness $X := \{b, b'\} \cup \{c_{2k} : k \in \mathbb{N}\}$ is a union of modal equivalence classes in $\mathcal{M} + \mathcal{N}$ (hence modally coherent), satisfies $X \cap S_M = \{b\} \in \nu_M(a) \implies X \in \nu(a)$, and $X \cap S_N = \{b'\} \cup Y_0$ with both $Y_0$ and $C \setminus Y_0$ infinite ($Y_0 \notin \mathcal{F}$) $\implies X \notin \nu(a')$.
   - Part (1): Fails `(c2)` of `eq:modeq-congruence`, so $\equiv$ is not a congruence on $\mathcal{M} + \mathcal{N}$ (and incidentally $\mathcal{M} + \mathcal{N}$ fails modal saturation on $X \in \nu(a)$, showing modally saturated models are not closed under disjoint unions).
   - Part (2): Any cospan $f_1 : \mathcal{M} \to \mathcal{Z}, f_2 : \mathcal{N} \to \mathcal{Z}$ with $f_1(a) = f_2(a')$ induces a bounded morphism $f : \mathcal{M} + \mathcal{N} \to \mathcal{Z}$ with $f(a) = f(a')$ (`d:disjointunion`). Since $f$ preserves modal truth (`l:boundedmorph`) and $X$ is $\equiv$-coherent, $f^{-1}[f[X]] = X$, forcing $f[X] \in \nu_Z(f(a)) \iff X \in \nu(a)$ (true) and $f[X] \in \nu_Z(f(a')) \iff X \in \nu(a')$ (false), contradiction. Hence $\mathcal{M}, a \not\rightleftharpoons_b \mathcal{N}, a'$ (which also rules out bisimilarity and precocongruence). **100% airtight.**

---

## 3. Verbatim `verify.py` Execution, AST Audit & Cleanroom Verification

- **Command:** `.venv/bin/python -B -W error -u targets/hansen-0901.4430-modsat-hm/verify.py`
- **Exit code:** **`0`**
- **Exact stdout:**
  ```text
  SUITE 1 PASS: delta_0..delta_8 define exact singletons {c_k} in N_8 and empty set in M
  SUITE 2 PASS: checked 64 distinct (M,N_6) formula truth-pairs up to depth 3 (all satisfy a==a', b==b', and c_k==c_w for k>md); exact eq-class partition verified
  SUITE 3 PASS: Lemma 2 modal compactness verified symbolically; 6/6 explicit nu_N(a') definability checks pass
  SUITE 4 PASS: Theorem 1 witness X coherent, X in nu(a), X not in nu(a'), f^{-1}(f[X])=X obstruction verified
  ALL SUITES PASS
  ```
- **Static AST audit (`verify.py`):** `imports: []`, `bad_ops: []`, `bad_types: []`, `bad_names: []` (zero imports, zero floats, zero `/`, `//`, `**`, `%`).
- **Independent cleanroom verification:** Built a completely independent semantic BFS closure on $(\mathcal{M}, \mathcal{N}_8)$ with no cap up to **modal depth 5**: confirmed exact counts $2^3=8$ (depth 0), $2^4=16$ (depth 1), $2^5=32$ (depth 2), $2^6=64$ (depth 3), $2^7=128$ (depth 4), $2^8=256$ (depth 5); verified $a \equiv_5 a'$, $b \equiv_5 b'$, Lemma 1 stabilization (in fact sharp stabilization $c_k \equiv_d c_\omega$ for all $k \ge d \ge 1$), and non-definability of $X \cap S_N = \{b'\} \cup \{c_0, c_2, c_4, c_6, c_8\}$ across all 256 truth-pairs.

---

## 4. `CHARTER.md` Line 15 Completeness & Caveats

- **CHARTER L15:** **PASS.** Refutes both the exact open question (`L2782–2783`) and the exact conjecture (`L2784–2788`) unconditionally over the full class of modally saturated neighbourhood models, with all non-claims (`prop:m-satur-mod-congr`, `rem:mon-m-saturation`, finite/image-finite/ultrafilter results) honestly disclosed.
- **Non-blocking nit `N1` (`verify.py` L11–12 & Suite 3):** The docstring lists *"targeted deep formulas up to depth 7 on N_8"* under Suite 2 (those depth 7–9 formulas are actually exercised in Suites 1 and 3), and Suite 3's `sym_is_compact` is a symbolic tag check reflecting the infinite compactness argument of Lemma 2 (accordingly, the appropriate Charter label is `written proof, internally audited`).
- **Gate 3 novelty note:** `TARGET.md` L57 noted Step-0 residuals including Pacuit's 2017 monograph *Neighborhood Semantics for Modal Logic* and non-arXiv `OCv2` DOIs; Gate 3 should confirm no later erratum or monograph remark already gave a counterexample to `L2782–2788`.
