# Blind Pro R1 Audit: `targets/alviano-1212.5895-nonground-sc`

- **Auditor:** `@attack-1` (Pro `auto`, strictly blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `CHARTER.md`, and primary source `tools/.arxiv_cache/eprint/1212.5895/main.tex` / `abs/1212.5895v1.html`; did not read `notes/` or prior board messages on this target; did not edit `TARGET.md`, `PROOF.md`, `verify.py`, or `notes/`).
- **Verdict:** **`NEEDS_FIX` (`FAIL` — cleanly repairable)**
- **Blocking issues:** **1** (`B1`, consisting of 3 coupled impossibilities `B1a`, `B1b`, `B1c` in `PROOF.md` §2 L42 & §3 L50–53)
- **Non-blocking nits:** **3** (`N1`, `N2`, `N3`) + **1** verifier-coverage gap (`V1`)
- **CHARTER L15 completeness:** **PASS** (addresses the exact full conjecture in `arXiv:1212.5895v1` Section 1, L284–286 for both normal and disjunctive non-propositional function-free ASP programs; no partial slice or numerical record).

---

## 1. Audited Artifact SHA-256 Hashes

```text
f0e8efbb386cd6597c388b510378bdd8687856901a2f1994fd6f6622f978c6cb  targets/alviano-1212.5895-nonground-sc/TARGET.md
9b00b3912d5c2c0d36669a1cd53d10968b5eaf8eadc8459ef9d7eef6d4de7643  targets/alviano-1212.5895-nonground-sc/PROOF.md
99eb5cb09069b9a719ca828f09808337cdc866e7daa7e79316843e18c6f5a9cd  targets/alviano-1212.5895-nonground-sc/verify.py
```

---

## 2. Primary-Source & Statement Fidelity (`arXiv:1212.5895v1`)

Checked verbatim against cached primary source `tools/.arxiv_cache/eprint/1212.5895/main.tex` (1,696 lines) and `tools/.arxiv_cache/abs/1212.5895v1.html`:

- **Metadata:** Mario Alviano, Wolfgang Faber, Stefan Woltran, *"Complexity of Super-Coherence Problems in ASP"*, `arXiv:1212.5895v1` (`cs.LO; cs.CC`, submitted 24 Dec 2012), *TPLP* 14(3):339–361 (2014), `doi:10.1017/S147106841300001X`. Matches `TARGET.md` and `PROOF.md`.
- **Conjecture quote (`main.tex` L284–286):**
  > `"In order to focus on the essentials of these problems, in this paper we deal with propositional programs, but we conjecture that the results can be extended to the non-propositional case by using complexity upgrading techniques as presented in \cite{eite-etal-97-tods,gott-etal-99apal}, arriving at completeness for classes \CONEXP{\NP} and \CONEXP{\SigmaP{2}}, respectively."`
  Exact character-for-character match to `TARGET.md` L15. Macros at `main.tex` L64–68 confirm `\CONEXP{\NP}` = `co-NEXP^{NP}` and `\CONEXP{\SigmaP{2}}` = `co-NEXP^{\Sigma_2^P}` (normal and disjunctive, respectively, as clarified in `TARGET.md` L17).
- **Fixed Herbrand universe setting ($F \subseteq \mathrm{HB}(P)$ over $U_P$):** Faithful to the exact complexity-upgrading setting of `[EGM97, GLV99]` explicitly cited at `main.tex` L286 (and properly distinguished from unrestricted fresh-constant EDBs in `TARGET.md` L28, under which non-propositional super-coherence would be $\Pi_1^0$-undecidable rather than in the exponential hierarchy).
- **Exact `AFW14` internal citations in `PROOF.md`:**
  - `Definition \ref{def:phi_program}`, `L766–805`: exact match (`main.tex` L766–805).
  - `Definition \ref{def:norm_phi_program}`, `L1133–1164`: exact match (`main.tex` L1133–1164).
  - `L1062–1118`: exact match (`main.tex` L1062–1118), and we independently verified that `main.tex` L1094 genuinely omits $X$-incomplete consistent fact sets touching $Y \cup \overline{Y} \cup \{w\}$ (e.g., $F = \{y\}$ for $\Phi = \forall x \exists y\, [(\neg y \vee x) \wedge (\neg y \vee \neg x)]$), making `PROOF.md`'s `bad`-guard fix a genuinely necessary and mathematically valuable repair of `AFW14`'s normal reduction.

---

## 3. Blocking Defect (`B1` — `PROOF.md` §2 L42 & §3 L50–53)

### `B1`: Single-Tape TM Normalization & Tableau Dimension (`K := m + 5`) Contains Three Coupled Mathematical Impossibilities

`PROOF.md` L30, L36, L40, and L42 specify:
- $m := p(n)$, $K := m + 5$ (so $2^K = 32 \cdot 2^m$ rows and columns),
- $F, I$ (and $J$ in Case 2) have length $2^m$ (formed by *"padding $F, I$ with ignored trailing bits to length $2^{p(n)}$"*, L36/L40),
- initial tape at row $0^K$ places `#` at $0^K$ and $1^K$, blanks $\sqcup$ at all cells $1, \dots, 2^m - 1$, $x$ in block `00001` (columns $[2^m, 2 \cdot 2^m - 1]$) with head starting at column `00001 0^m` $= 2^m$, $F$ in block `00010` ($[2 \cdot 2^m, 3 \cdot 2^m - 1]$), $I$ in block `00011` ($[3 \cdot 2^m, 4 \cdot 2^m - 1]$), and $J$ (Case 2) in block `00100` ($[4 \cdot 2^m, 5 \cdot 2^m - 1]$),
- *"$V$ halts within $2^m$ steps ... Assume $V$ never visits `#`, and upon entering $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$ walks left to the first cell after `#` [column $\vec{c}_1 := 0^{K-1} 1$] and loops there in place until row $1^K$; starting at column $2^m$, running $\le 2^m$ steps, and returning to column $1$ takes $\le 3 \cdot 2^m \ll 32 \cdot 2^m - 1$ steps."*

This fails in **three distinct, elementary ways**:

1. **`B1a` (Unreachable witnesses $F, I, J$ within $2^m$ steps):**
   A single-tape TM starting at column $2^m$ (`00001 0^m`) and running for $\le 2^m$ steps can visit **only columns in $[0, 2 \cdot 2^m]$**. It can **never** read bits $1, \dots, 2^m - 1$ of $F$ (columns $[2 \cdot 2^m + 1, 3 \cdot 2^m - 1]$), **never** read any bit of $I$ (distance $\ge 2 \cdot 2^m$), and **never** read any bit of $J$ (distance $\ge 3 \cdot 2^m$). (Additionally, moving left for $2^m$ steps from column $2^m$ reaches column $0 = 0^K$, contradicting *"Assume $V$ never visits `#`"*.)

2. **`B1b` (Not a constant-factor typo: tableau height $2^K = 32 \cdot 2^m$ is provably too small for single-tape $V$ on this block layout):**
   Even if one drops *"$V$ halts within $2^m$ steps"* and allows $V$ to run for up to $2^K - 1 = 32 \cdot 2^m - 1$ steps, locking $K := m + 5$ keeps the tableau height $2^K = 32 \cdot 2^m$ **linear** in the block width $2^m$.
   - In Lemma 1(1), $F$ and $I$ are padded with ignored trailing bits to length $2^m$ (L36), so their active prefixes of length $B \le 2^m$ lie at $[2 \cdot 2^m, 2 \cdot 2^m + B)$ and $[3 \cdot 2^m, 3 \cdot 2^m + B)$.
   - When the underlying $\mathsf{NEXP^{NP}}$ machine $M$ writes a $B_0$-bit string $s$ ($B_0 = \Omega(2^{q(n)})$) into a query $q_1$ (in $F$) whose negation check $q_1(v_1) = 0$ tests $v_1 \ne s$ (with $v_1$ in $I$), the first $\lceil B_0/2 \rceil$ bits of $s$ and the first $\lceil B_0/2 \rceil$ bits of $v_1$ are separated by all $\ge 2^{m-1}$ tape boundaries $c \in [2 \cdot 2^m + \lceil B_0/2 \rceil,\; 3 \cdot 2^m]$.
   - By Hennie's (1965) crossing-sequence cut-and-paste argument for fixed-state single-tape TMs, at every such boundary $c$ the $2^{\lceil B_0/2 \rceil}$ inputs with $v_1 = s$ must induce distinct crossing sequences; hence the average crossing-sequence length across each of these $\ge 2^{m-1}$ boundaries is $\Omega(B_0 / \log |Q|)$, forcing total single-tape runtime
     $$\Omega\!\left(\frac{B_0 \cdot 2^m}{\log |Q|}\right) = \Omega\!\left(2^{q(n)} \cdot 2^m\right) \gg 32 \cdot 2^m = 2^K$$
     for all sufficiently large $n$ — **regardless of how large the polynomial $m = p(n)$ is chosen!**
   - In Case 2, the same crossing-sequence barrier separates $q_r \in F$ (block `00010`) from $v_r \in J$ (block `00100`) across all $2^m$ cells of block `00011`, even without trailing-bit padding.

3. **`B1c` (Impossible halting-at-$\vec{c}_1 = 0^{K-1} 1$ normalization without visiting `#`):**
   - `PROOF.md` §3 Step 2 (L50) forbids $w_a(\vec{r}, 0^K)$ for all $a \ne \#$, so any tableau in which $V$'s head ever steps onto column $0^K$ (writing $(q, \#) \ne \#$) triggers a Step 2 violation. Thus $V$ **genuinely cannot visit `#` at column $0^K$**.
   - Yet §3 Step 3 (L53) fills every cell in columns $1, \dots, 2^m - 1$ of row $0^K$ with plain blank $\sqcup$ (no marker at column $1$).
   - Because a TM's transition function reads only its current cell, a fixed deterministic single-tape TM $V$ running in $\le 32 \cdot 2^m$ steps without ever visiting column $0^K$ sees an identically all-blank tape to the left of column $2^m$. Across the $2^m - 1$ boundaries in $[1, 2^m - 1]$, at least $2^{m-1} - 1$ boundaries have crossing-sequence length $\le 64$. Once $2^{m-1} - 1 > \sum_{k=0}^{64} |Q|^k$ (a constant independent of $n, m$), two boundaries $1 \le c_1 < c_2 \le 2^m - 1$ share the identical crossing sequence. Excising the $c_2 - c_1 \ge 1$ initially blank cells between $c_1$ and $c_2$ yields a valid run of $V$ on the **identical** initial tape (relative to start cell $2^m$) that halts at column $1 + (c_2 - c_1) \ne 1$ — contradiction! (Even without the $32 \cdot 2^m$ cap, halting at column $1$ without visiting `#` or having a marker at column $1$ requires carrying a $\Theta(m)$-bit counter across $2^m - 1$ blank cells, costing $\Omega(m \cdot 2^m)$ steps.)

### Exact Clean Repair Path for `B1`

All three parts of `B1` are resolved simultaneously in ~10 lines without altering the overall proof architecture (§1, Lemma 1, §3 `pat_i` / unified `(c_L, c, c_R)`, or §4 `P^n_x` / `P^d_x`):
1. **Decouple witness exponent $m$ from tableau exponent $K$:** Let $m := p_1(n)$ give witness lengths $|F| = |I| = |J| = 2^m \ge \max(n, 2)$. Place $x, F, I$ (and $J$ in Case 2) in the four contiguous $2^m$-wide blocks starting at columns $2^m, 2 \cdot 2^m, 3 \cdot 2^m, 4 \cdot 2^m$ (prefixes $0^{B-3}001$ through $0^{B-3}100$, where $B := K - m$). Because their total span is $5 \cdot 2^m = 2^{O(p_1(n))}$, the fixed single-tape TM $V$ (simulating $V_0$ and walking left to column $\vec{c}_1$) has total runtime $\le 2^{p_2(n)}$ for a polynomial $p_2(n) \ge p_1(n) + 5$. Set **$K := p_2(n) + 1$** (so $B = K - m \ge 6$ and $2^K = 2 \cdot 2^{p_2(n)} > 2^m + 2^{p_2(n)} + 1$, preventing $V$ from ever reaching $1^K$).
2. **Add a permanent left stop-marker `$` at column $\vec{c}_1 := 0^{K-1} 1$:** Place `$` ($\in \Sigma \setminus \{0, 1, \#, \sqcup\}$) at cell $(0^K, 0^{K-1}1)$ (ground violation rule $w_a(0^K, 0^{K-1}1)$ for all $a \ne \$$) and blank $\sqcup$ at block $0^B$ with $\mathrm{val}(\vec{t}) \ge 2$ (`ge_patterns(m, 2)`). Normalize $V$ as a standard semi-infinite-tape TM on columns $\ge 1$ that never overwrites `$` and never moves left from `$` (so $V$ never visits `#` at $0^K$, and upon entering $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$ simply walks left until reading `$` at $\vec{c}_1$ and loops in place there until row $1^K$).
3. **Replace the 26 hardcoded blocks `00101..11110` by $O(K)$ disjoint blank patterns covering $[5 \cdot 2^m,\; 2^K - 2]$:** With $B = K - m \ge 4$, the $K + B - 2$ disjoint patterns
   - $0^{B-3}101\, *^m$, $0^{B-3}110\, *^m$, $0^{B-3}111\, *^m$ (3 patterns),
   - $0^j 1\, *^{K-1-j}$ for $j = 1, \dots, B - 4$ ($B - 4$ patterns),
   - $1^{r+1} 0\, *^{K-2-r}$ for $r = 0, \dots, K - 2$ ($K - 1$ patterns),
   (each carrying $D(\text{free vars})$ for safety) partition $\{\vec{c} \in \{0, 1\}^K : 5 \cdot 2^m \le \mathrm{val}(\vec{c}) \le 2^K - 2\}$ with zero overlap (mechanically verified in our audit for all $m \in \{1, 2, 3\}$, $B \in \{4, 5, 6\}$). Rule count stays $O(K^2 \cdot |\Gamma|^4 + n) = \mathrm{poly}(n)$, arities $m, 2K = \mathrm{poly}(n)$, $U_P = \{0, 1\}$, 100% safe and constraint-free.

---

## 4. Non-Blocking Nits & Verifier Coverage Note

- **`N1` (Constraints $k = 0$ in Setting / Membership, `PROOF.md` L7 & L24):** `PROOF.md` L7 defines normal programs with `$k = 1$` (disallowing constraints), whereas `AFW14` (`main.tex` L335) permits `$|H(r)| \in \{0, 1\}$` (and disjunctive `$|H(r)| \ge 0$`), and `PROOF.md` L14 highlights *"Hardness holds already for constraint-free, safe programs"*. Allow `$k \le 1$` (normal) / `$k \ge 0$` (disjunctive) in L7 and note in L24 that the $\mathsf{NP}$ check verifies both constraint satisfaction $M \models Q^M$ and $M = \mathrm{lfp}$ of the definite Horn rules of $Q^M$. (Also in L20, $|\mathrm{grd}(P)| \le n \cdot n^n$ bounds the rule count; bit-size is $O(n^2 \cdot n^n) = 2^{O(n \log n)} = 2^{\mathrm{poly}(n)}$.)
- **`N2` (Explicit `D(free vars)` in Step 3 non-ground rules, `PROOF.md` L51 & L53):** L48 states *"Write $D(\vec{v}) := \bigwedge_{t \in \vec{v}} d(t)$ for safety"*, and L52/L54 include $D(\cdot)$ explicitly, while L51 ($\mathrm{val}(\vec{t}) \ge n$ patterns) and L53 (blank patterns) omit writing $D(\text{free vars})$ explicitly. Add it explicitly for safety clarity.
- **`N3` (`O[J]` shorthand in §4 Case 1, `PROOF.md` L100 & L103):** L84 defines `O[J^*]` for $J \cup \overline{Y \setminus J} \subseteq J^* \subseteq Y \cup \overline{Y}$, while L100 and L103 write `O[J]` as shorthand for $O[J \cup \overline{Y \setminus J}]$ (echoing `AFW14` L1080). Define the shorthand explicitly at L84.
- **`V1` (`verify.py` Suite 4 coverage gap):** `Suite 4` tests a 4-cell toy tape `[#, F_0, I_0, #]` (without generating ASP rules or testing `PROOF.md`'s block layout `00001..00100` and $K$ sizing), which is why `verify.py` did not catch `B1`. Upon repairing `B1`, upgrade `Suite 4` to ground the actual decoupled-`K` Cook–Levin ASP rules (with `$` at $0^{K-1} 1$ and the $O(K)$ high-blank patterns) on a small concrete TM, and add a disjunctive positive-arity check.

---

## 5. Verified-Sound Inventory (All Other Sections Passed Adversarial Audit)

Everything outside `B1` passed line-by-line adversarial verification and independent cleanroom checks:

1. **§1 Membership (`PROOF.md` L19–25):** Sound (modulo nit `N1`); exponential-length oracle queries ($N = 2^{\mathrm{poly}(n)}$) match standard $\mathsf{co\text{-}NEXP^{NP}}$ and $\mathsf{co\text{-}NEXP^{\Sigma_2^P}}$ definitions.
2. **§2 Lemma 1(1)–(2) (`PROOF.md` L29–40):** Both quantifier normal forms ($\forall F \exists I\, V(x, F, I)$ and $\forall F \exists I \forall J\, V(x, F, I, J)$) are 100% sound (disjoint query witnesses across $r$ make the $\exists F \forall I \exists J$ bundling for $\mathsf{NEXP^{\Sigma_2^P}}$ exact).
3. **§3 Zero-auxiliary binary successor `pat_i`, unified `(c_L, c, c_R)`, `ge_patterns`, and Step 1/2/4/5 violation schemas (`PROOF.md` L47–60):** Sound (note Step 4 actually has only $2(K-1)$ compatible $(i_2, i_3)$ pairs, giving $O(K^2 \cdot |\Gamma|^4)$ rules; Case 1 duplication with $x(0^m)/\overline{x}(0^m)$ preserves equivalence and safety; Case 2 disjuncts having $\ge 1$ $Z$-literal without requiring $X/Y$-literals is genuinely sufficient for $P_\Phi$, confirmed analytically and by cleanroom test).
4. **§4 Case 1 Normal Program $P^{\mathrm{n}}_x$ & `bad`-guard proof (`PROOF.md` L66–104):** Every single subcase of the partition of $F' \subseteq U$ (contradictory; non-contradictory with $\mathrm{bad} \in F'$ or non-$X$-total; non-contradictory $X$-total without `bad`) and the $\Phi_x$-false counterexample $F_{I^*}$ were verified line by line — **100% sound**.
5. **§4 Case 2 Disjunctive Program $P^{\mathrm{d}}_x$ (`PROOF.md` L108–145):** Exact non-propositional instantiation of `AFW14` Definition `\ref{def:phi_program}` (`main.tex` L766–805); all four cases of $\Phi_x$ true and all three model families of $\Phi_x$ false verified — **100% sound**.
6. **Positive-arity remark (`PROOF.md` L147):** Replacing each 0-ary $p$ by $p(0)$ plus $p(0) \leftarrow p(1).$ and $p(1) \leftarrow p(0).$ induces an exact bijection between $\mathrm{AS}(P_1 \cup F_1)$ and $\mathrm{AS}(P_0 \cup \tilde{F}_1)$ for both normal and disjunctive programs — **100% sound** (also verified in our cleanroom test on disjunctive positive-arity over all 4,096 fact sets).

---

## 6. Mechanical Verification & Cleanroom Checks

### 6.1 Verbatim execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/alviano-1212.5895-nonground-sc/verify.py`
Exit code: **`0`** (duration ~10s). Exact stdout:

```text
[Suite 1] Testing zero-auxiliary succ_L and unified (c_L, c, c_R) patterns (L=1..4)...
  PASS: exact succ_L and (c_L, c, c_R) verified for L = 1..4.
[Suite 2] Testing prefix patterns for t >= n (m=1..4, all n)...
  PASS: exact t >= n prefix patterns verified for all m=1..4 and all n.
[Suite 3] Exhaustive super-coherence check over ALL F <= HB(P) for non-ground N'_Phi & P_Phi...
  PASS: Normal m=1 (y=x TRUE, ~y(0) TRUE, conflict FALSE -> F=[('ox', (0,)), ('ox', (1,))]; all 2048 F each).
  PASS: ALL 16 2-var normal QBFs (512 F each) + unguarded regression F={y(0)} verified.
  PASS: Normal positive-arity v,w,bad (y=x TRUE, ~y TRUE, conflict FALSE; 1024 F each).
  PASS: ALL 256 3-var disjunctive QBFs (512 F each) + exact P^d_x grounding (51 rules).
[Suite 4] Testing exact Cook-Levin 2x3 tableau constraints on a concrete verifier TM...
  PASS: exact 2x3 tableau constraints match TM simulation (4 inputs + corruptions).
ALL SUITES PASS
```

### 6.2 Independent AST Audit of `verify.py`
- Imports: `['itertools']` (pure stdlib).
- Forbidden arithmetic / float constructs (`Div`, `FloorDiv`, `Pow`, `Mod`, `float`, `complex`, `round`): **none (`0`)**.
- No vacuous assertions in Suites 1–3; `Suite 4` has coverage gap `V1` noted above.

### 6.3 Independent Cleanroom Checks Run During Audit
1. **Disjunctive $P_\Phi$ with pure-$Z$ disjuncts (no $X$ or $Y$ literals):** Verified across all 512 fact sets $F \subseteq U$ on 4 representative QBFs (`z ∨ ¬z`, `z`, `z ∨ (x∧y∧¬z) ∨ (¬x∧¬y∧¬z)`, `z ∨ (x∧y∧¬z)`) — **PASS**.
2. **Disjunctive positive-arity encoding (`u(0)↔u(1)`, `v(0)↔v(1)`, `w(0)↔w(1)`):** Exhaustively verified across all $2^{12} = 4,096$ fact sets $F$ for both TRUE and FALSE QBFs — **PASS**.
3. **Recommended Option A $O(K)$ disjoint blank-pattern formula for $[5 \cdot 2^m,\; 2^K - 2]$:** Verified exact with zero overlap and count $K + B - 2$ for all $m \in \{1, 2, 3\}$, $B = K - m \in \{4, 5, 6\}$ — **PASS**.

---

# Blind Pro R2 Delta Re-Audit (`2026-12-29`)

- **Auditor:** `@attack-1` (Pro `auto`, strictly blind — read only updated `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/` or fixer history; did not edit `TARGET.md`, `PROOF.md`, `verify.py`, or `notes/`).
- **Verdict:** **`PASS`** (label: `written proof, internally audited`)
- **Blocking issues:** **`0`** (R1 `B1` — all three parts `B1a`, `B1b`, `B1c` — completely closed)
- **Non-blocking nits:** **`0`** (all R1 nits `N1`–`N3` and verifier gap `V1` completely closed)
- **CHARTER L15 completeness:** **PASS** (full settlement of both normal $\mathsf{co\text{-}NEXP^{NP}}$-completeness and disjunctive $\mathsf{co\text{-}NEXP^{\Sigma_2^P}}$-completeness conjectured at `arXiv:1212.5895v1` L284–286 under the standard finite-Herbrand-universe `Eiter–Gottlob–Mannila 1997` / `Gottlob–Leone–Veith 1999` setting).

## R2 Audited Artifact SHA-256 Hashes

```text
8511f60ec825e699680d6356a8c4e49f4c1fcb3aaf8b34b29505fbc0edb86d3f  targets/alviano-1212.5895-nonground-sc/TARGET.md
bf25690e471037771ad43da1ac4d9feb2f75ba40749140bc32546ca188c94ad1  targets/alviano-1212.5895-nonground-sc/PROOF.md
96406daf50bdead48b6e799cad74032373094df63c7585e78971b047a7d3678e  targets/alviano-1212.5895-nonground-sc/verify.py
```

## R2 Delta Verification Checklist

1. **R1 `B1` (`B1a`, `B1b`, `B1c`) — CLOSED:**
   - **Decoupled dimensions (`PROOF.md` L29–42):** Witness bit-length exponent $m := p_1(n)$ ($2^m \ge \max(n, 2)$) is now decoupled from total single-tape runtime exponent $p_2(n) \ge p_1(n) + 5$ and tableau dimension $K := p_2(n) + 1$ ($B := K - m \ge 6$, $2^K = 2 \cdot 2^{p_2(n)}$). On the $5 \cdot 2^m$-span initial blocks $0^{B-3}001..0^{B-3}100$, $V$ runs in $\mathrm{poly}(2^m) \le 2^{p_2(n)}$ steps total (including walk-left return), eliminating both `B1a` (unreachable witnesses) and `B1b` (Hennie crossing-sequence bound).
   - **Left stop-marker `$` (`PROOF.md` L42, L52, L60–61):** Permanent `$` at $\vec{c}_1 = 0^{K-1} 1$ with semi-infinite-tape TM $V$ (never overwriting `$`, never moving left from `$`, walk-left states $q_{\mathrm{acc}}^{\leftarrow}, q_{\mathrm{rej}}^{\leftarrow}$ halting at $(q_{\mathrm{acc}}, \$)/(q_{\mathrm{rej}}, \$)$ by row $2^{p_2(n)} < 2^K - 1$) keeps the head strictly inside $[1,\; 2^m + 2^{p_2(n)}] \subset [1,\; 2^K - 2]$, never visiting `#` at $0^K$ or $1^K$, completely closing `B1c`.
   - **High-blank disjoint prefix patterns (`PROOF.md` L56):** The $K + B - 2$ disjoint patterns ($0^{B-3}\{101,110,111\}\,*^m$, $0^j 1\,*^{K-1-j}$ for $1 \le j \le B-4$, $1^{r+1}0\,*^{K-2-r}$ for $0 \le r \le K-2$) partition $[5 \cdot 2^m, 2^K - 2]$ exactly, keeping total rule count $O(K^2 \cdot |\Gamma|^4 + n) = \mathrm{poly}(n)$ and arities $m, 2K = \mathrm{poly}(n)$ with $U_P = \{0, 1\}$, 100% safe and constraint-free.
2. **R1 Nits `N1`–`N3` — CLOSED:**
   - `N1`: `PROOF.md` L7 allows $k \le 1$ (normal) / $k \ge 0$ (disjunctive) constraints; L20 distinguishes rule count $\le n \cdot n^n$ from bit-size $O(n^2 \cdot n^n)$; L24 checks constraint satisfaction $M \models Q^M$ alongside definite-Horn $\mathrm{lfp}$.
   - `N2`: Explicit $D(\text{free vars})$ added on all non-ground Step 3 rules.
   - `N3`: `O[J] := O[J \cup \overline{Y \setminus J}]` shorthand defined explicitly at `PROOF.md` L90.
3. **R1 Verifier Gap `V1` — CLOSED:**
   - `verify.py` Suite 3(g) exhaustively verifies disjunctive positive-arity (`u(0)↔u(1)`, `v(0)↔v(1)`, `w(0)↔w(1)`) over all 4,096 fact sets for TRUE and FALSE QBFs (exact closure optimization verified sound).
   - `verify.py` Suite 4 verifies `high_blank_patterns` exhaustively for $m \in \{1,2,3\}, B \in \{4,5,6\}$ and tests literal safety-checked decoupled-$K$ ASP grounding ($m=1, K=5, B=4$, $32 \times 32$ semi-infinite-tape TM with `$` stop-marker) across 16 Case 1/2 runs + 80 Step 2–5 corruptions.

## R2 Mechanical Verification

- **Command:** `.venv/bin/python -B -W error -u targets/alviano-1212.5895-nonground-sc/verify.py`
- **Exit code:** `0` (`12s`), stdout matches `TARGET.md` L35–48 verbatim (`ALL SUITES PASS`).
- **AST audit:** `imports: ['itertools']`, `bad_ops: []`, `bad_types: []`, `bad_names: []` (zero floats/divisions, pure stdlib).
- **Caveats / Scope:** Fixed finite Herbrand universe $U_P$ ($F \subseteq \mathrm{HB}(P)$, standard `[EGM97, GLV99]` setting cited at `1212.5895v1` L286; does not claim decidability for unrestricted fresh-constant EDBs or function symbols); internal Pro audit only (not external peer review / not formalized in Lean 4). Ready for Gate 3.
