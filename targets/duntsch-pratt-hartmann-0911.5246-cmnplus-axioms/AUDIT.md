# Independent Blind R1 Audit — `duntsch-pratt-hartmann-0911.5246-cmnplus-axioms`

- **Auditor:** `audit-3` (independent Pro blind auditor; `notes/` completely unread; `TARGET.md`, `PROOF.md`, `verify.py` untouched)
- **Date (UTC):** `2026-12-29T02:03:39Z`
- **Verdict:** **`PASS`** (zero blocking defects; complete, self-contained written disproof via an infinite counterexample algebra corroborated by exact computation)
- **Label:** `written proof, internally audited` *(infinite counterexample algebra $\mathfrak{A}$, proved for all elements and all $n \in \omega$, supplemented by exact symbolic/windowed computation in `verify.py`)*
- **Verification Command:** `.venv/bin/python -B -W error -u targets/duntsch-pratt-hartmann-0911.5246-cmnplus-axioms/verify.py` (exit `0`)
- **Primary Source Checked Directly:** Ivo Düntsch and Ian Pratt-Hartmann, *Complex algebras of arithmetic*, `arXiv:0911.5246v2 [cs.LO]` (submitted `2009-11-27`, revised `2009-12-01`; journal reference *Fundamenta Informaticae* **97**(4):347–367, 2009, `doi:10.3233/FI-2009-206`), verified directly against `tools/.arxiv_cache/pdf/0911.5246.pdf` (`20` pp., `179,294` B, SHA-256 `c1d0acd7ae22b2f5bbfcceb2474f0fcd3dfb449c8a0ce033a864dfc5a1df0ac4`, visually inspected pp. 1–12 including high-resolution inspection of pp. 9–10 for `(3.4)–(3.10)`, Lemma 3.11, and Theorem 3.12, plus text check of pp. 13–20 and arXiv abstract HTML).

## Audited File SHA-256 Hashes

- `TARGET.md`: `da747da460bbac57a249dc314319c09e6de3a92ee48f463c8cc0118217bfdace`
- `PROOF.md`: `43574a5c9b179c220c39a52b16c0720c8298c35f89b2338f6d6963f4055716e7` (matches `TARGET.md`)
- `verify.py`: `611fff36d55f608f3845d1904e75d06ef7a030c468260f94a2b490c903f337a5` (matches `TARGET.md`)
- Primary source PDF (`0911.5246.pdf`, v2): `c1d0acd7ae22b2f5bbfcceb2474f0fcd3dfb449c8a0ce033a864dfc5a1df0ac4`

---

## 1. Statement Fidelity Against Primary Source

Every definition, signature symbol, term abbreviation, and axiom was verified visually (high-resolution page images of pp. 5–12) against `arXiv:0911.5246v2`:

- **Open problem (Section 3.1, p. 10, immediately after Lemma 3.11):** Verbatim match:
  > *"We do not know whether (3.5) – (3.10) are sufficient to axiomatize $\mathbf{V}$."*
- **Variety $\mathbf{V}$ (§3.1, p. 7):** $\mathbb{N}^+ = \langle \omega, +, 0 \rangle$, $\mathfrak{Cm}\,\mathbb{N}^+ = \langle 2^\omega, \cup, \cap, -, \emptyset, \omega, +, \{0\} \rangle$, $\mathbf{V} = \operatorname{Var}(\mathfrak{Cm}\,\mathbb{N}^+) = \operatorname{HSP}(\{\mathfrak{Cm}\,\mathbb{N}^+\})$.
- **Signature & CBM axioms (§2.4, p. 5):** $\mathcal{L} = \langle \vee, \wedge, -, \bot, \top, \circ, e \rangle$ satisfying `(2.6)–(2.9)` (Boolean algebra, commutative monoid, $x \circ \bot = \bot$, $x \circ (y \vee z) = (x \circ y) \vee (x \circ z)$), with $c(x) := x \circ \top$.
- **Abbreviations & candidate identities (§3.1, p. 9):**
  - `(3.4)` $g := \overline{\overline{e} \circ \overline{e}} \wedge \overline{e}$, $g^0 := e$, $g^{n+1} := g^n \circ g$.
  - `(3.5)` $e \wedge (x \circ y) = e \wedge x \wedge y$.
  - `(3.6)` $c(g^{n+1}) = \overline{g^0 \vee \dots \vee g^n}$ for all $n \in \omega$.
  - `(3.7)` $c[c(x) \wedge \overline{c(y)}] \wedge c[c(y) \wedge \overline{c(x)}] = \bot$.
  - `(3.8)` $g \wedge (x \circ y) = [(e \wedge x) \circ (g \wedge y)] \vee [(g \wedge x) \circ (e \wedge y)]$.
  - `(3.9)` $(x \wedge g^n) \circ (\overline{x} \wedge g^n) = \bot$ for all $n \in \omega$.
  - `(3.10)` $c(x) = c(x \wedge \overline{x \circ \overline{e}})$.
- **Context check:** No hidden additional axioms appear in §3.1 (`(3.2)` holds automatically in every CBM satisfying `(3.6)` at $n=0$, and holds in $\mathfrak{A}$). The remark on Theorem 3.12(iii) is also verified: the paper's proof of Theorem 3.12(i)–(iii) (pp. 10–11) uses only CBM + `(3.5)–(3.7)` + finiteness + subdirect irreducibility, confirming any counterexample must be infinite. (`FI-2009-206` published PDF is paywalled, honestly disclosed in `TARGET.md`; `0911.5246v2` was uploaded `1 Dec 2009` with the exact *Fundamenta Informaticae* 97(4):347–367 journal reference.)

---

## 2. Independent Line-by-Line Mathematical Audit

1. **Lemma 1 ($\mathfrak{C} = \mathfrak{Cm}\langle M, R, 0 \rangle$ is a CBM satisfying `(2.6)–(2.9)`, `(3.5)`, `(3.8)`):**
   - Verified $M = \omega \sqcup Z$ with $Z = \{k' : k \in \mathbb{Z}, k \le 2\}$ and $R(z, u, v) \iff z \in u \star v$ matches `(2.5)` (p. 5).
   - Boolean algebra (`(2.6)`), normality (`(2.8)`), complete additivity (`(2.9)`), commutativity, and identity $u \star 0 = \{u\}$ all hold directly.
   - Associativity checked across all triple types: $\omega^3$; two in $\omega$ and one in $Z$ (including $a=0$, $b=0$, $a,b \ge 1$ where $k+a+b \le r \le 2 \implies m := k+b \le r-a \le 1 < 2$, so $m' \in Z$ always, and both sides are $\emptyset$ when $k+a+b > 2$, plus permutations via commutativity); and all four placements with $\ge 2$ elements in $Z$ (both sides $\emptyset$ since $Z \star Z = \emptyset$ and $\omega \star Z \subseteq Z$).
   - `(3.5)`: $0 \in u \star v \iff u = v = 0$, exact.
   - Computation of $g$ and $g^n$: since $Z$ has no minimum element, every $m' \in Z$ satisfies $m' \in 1 \star (m-1)'$ with $(m-1)' \in Z \subseteq \overline{e}$, so $\overline{e} \circ \overline{e} = \omega_{\ge 2} \cup Z$, hence $g = \{1\}$ and $g^n = \{n\}$ for all $n \in \omega$.
   - `(3.8)`: $1 \in u \star v \iff (u,v) \in \{(0,1),(1,0)\}$, exact.

2. **Lemma 2 ($\mathfrak{A} = \iota(\mathrm{FC}(\omega) \times \mathcal{P}(\{0,1,2\}))$ is a subalgebra of $\mathfrak{C}$):**
   - Verified $\omega, Z_{<0}, Z_{\ge 0}$ partition $M$, no subset of $\omega$ is both finite and cofinite, and $\iota$ is a well-defined Boolean algebra isomorphism onto $A_{\mathrm{univ}}$ containing $\emptyset, M, e = \{0\}$.
   - Verified $\circ$-closure across all edge cases:
     - $(X \circ Y) \cap \omega = A_1 + A_2 \in \mathrm{FC}(\omega)$, cofinite iff $(A_1 \text{ cofinite} \land A_2 \neq \emptyset) \lor (A_2 \text{ cofinite} \land A_1 \neq \emptyset)$.
     - $P_1 \circ A_2 \subseteq Z_{\ge 0}$ matches $\operatorname{sh}(B_1, A_2)$ identically (including $0 \in A_2$, $A_2 = \{0\}$, $A_2 = \emptyset$, and threshold $\min B_1 + \min(A_2 \setminus \{0\}) \ge 3$).
     - $T_1 \circ A_2$: $\emptyset$ when $A_1$ finite or $A_2 = \emptyset$; $Z_{<0}$ when $A_1$ cofinite and $A_2 = \{0\}$ (contributing nothing to $Z_{\ge 0}$); and full $Z = Z_{<0} \cup Z_{\ge 0}$ when $A_1$ cofinite and $\exists p \in A_2 \setminus \{0\}$ (via $k = \min(-1, m-p) \le -1$, $k+p \le m \le 2$).
     - The condition for $(X \circ Y) \cap Z_{<0} = Z_{<0}$ matches cofiniteness of $A_1 + A_2$ identically, so $X \circ Y = \iota(A_{\mathrm{out}}, B_{\mathrm{out}}) \in A_{\mathrm{univ}}$.
   - Subalgebra inheritance preserves `(2.6)–(2.9)`, `(3.5)`, `(3.8)`, and $g^n = \{n\} = \iota(\{n\}, \emptyset)$.

3. **Lemma 3 (Closed form of $c$, subdirect irreducibility, no nonzero annihilator):**
   - Closed form of $c(\iota(A, B))$ verified across all three cases ($A=B=\emptyset$; $A=\emptyset, B \neq \emptyset$; $A \neq \emptyset$ including both $A=\{0\}$ and $A \setminus \{0\} \neq \emptyset$).
   - By Lemma 2.1(ii)–(iii) of `0911.5246v2`, every nontrivial congruence ideal contains $c(X)$ for some $X \neq \bot$, hence contains $d = \{2'\} = \iota(\emptyset, \{2\})$; conversely $c(d) = d$, so $\{\bot, d\}$ is the unique smallest nontrivial congruence ideal and $\mathfrak{A}$ is subdirectly irreducible (with congruence-element chain of order type $1 + 3 + \omega^*$).
   - No-annihilator proof uses `(3.10)` from Lemma 4 without circularity (Lemma 4 depends only on the closed form of $c$ from Lemma 3).

4. **Lemma 4 (Verification of `(3.6)`, `(3.7)`, `(3.9)`, `(3.10)` in $\mathfrak{A}$):**
   - `(3.6)`: verified for all $n \in \omega$ including $n=0$: $c(g^{n+1}) = \omega_{\ge n+1} \cup Z = M \setminus \{0,\dots,n\} = \overline{g^0 \vee \dots \vee g^n}$.
   - `(3.7)`: congruence elements are totally ordered by $\subseteq$ (with $\{0',1',2'\} \subsetneq Z \subsetneq \omega_{\ge n} \cup Z$ for all $n \in \omega$), so one of $c(X) \wedge \overline{c(Y)}, c(Y) \wedge \overline{c(X)}$ is $\emptyset$.
   - `(3.9)`: each $g^n = \{n\}$ ($n \in \omega$, including $n=0$) is a singleton atom, so $X \wedge g^n = \bot$ or $\overline{X} \wedge g^n = \bot$.
   - `(3.10)`: verified across all three regimes — especially Case 3 when $A$ is cofinite (so $Z_{<0} \subseteq X$ is killed by $X \circ \overline{e} \supseteq Z$, yet $n = \min A \notin A + \omega_{\ge 1} = (X \circ \overline{e}) \cap \omega$ survives as $\{n\} \subseteq X \wedge \overline{X \circ \overline{e}}$ and regenerates $c(\{n\}) = \omega_{\ge n} \cup Z = c(X)$) and Case 2 when $A = \emptyset, B \neq \emptyset$ ($m = \min B$ survives since $k+u \ge m+1$ for $u \in \omega_{\ge 1}$ and $k' \star Z = \emptyset$, regenerating $c(\{m'\}) = \{r' : m \le r \le 2\} = c(X)$).

5. **Section 5 (Separating identity $\varphi: (x \circ g) \wedge (y \circ g) = (x \wedge y) \circ g$):**
   - Pure $\mathcal{L}$-identity (expanding $g = \overline{\overline{e} \circ \overline{e}} \wedge \overline{e}$).
   - Holds in $\mathfrak{Cm}\,\mathbb{N}^+$ (injectivity of $+1$ on $\omega$), hence in $\mathbf{V} = \operatorname{Var}(\mathfrak{Cm}\,\mathbb{N}^+)$.
   - Fails in $\mathfrak{A}$ at $x = \{0'\}, y = \{1'\}$: $(x \circ g) \wedge (y \circ g) = \{1', 2'\} \cap \{2'\} = \{2'\} \neq \emptyset = (x \wedge y) \circ g$.
   - Therefore $\mathfrak{A} \notin \mathbf{V}$, rigorously disproving equational completeness of `(2.6)–(2.9)` + `(3.5)–(3.10)` for $\mathbf{V}$.

---

## 3. Verification & Clean-Room Testing

1. **Author script:** Executed `.venv/bin/python -B -W error -u targets/duntsch-pratt-hartmann-0911.5246-cmnplus-axioms/verify.py` (exit `0`):
   ```text
   A_POOL=104 TRI_POOL=18 M_WIN=14 R_TRI=2224 BN=[(0, 2, 4), (1, 4, 16), (2, 8, 64), (3, 16, 256), (4, 32, 1024)]
   ALL_CHECKS_PASSED
   ```
   Inspected all 670 lines of `verify.py`: pure integer AST self-audit (`imports == {'ast', 'sys'}`, zero floats/division/bitwise), exact `fc_add` implementation, exact window radius (`tail_min = -8` suffices for all `samples` with `min_pos <= 2` on `{-5..2}`), all counts match `PROOF.md` §6 and `TARGET.md`.
2. **Independent clean-room stress test (`audit-3`):** Implemented $\mathfrak{A}$ and $\langle M, R, 0 \rangle$ from scratch in an ephemeral Python script (not saved in repo), verifying `(2.6)–(2.9)`, `(3.2)`, `(3.5)–(3.10)` (with `(3.6)` for $0 \le n \le 24$, `(3.9)` for $0 \le n \le 25$, 192-element diverse+random pool, 5,000 random pairs, 2,000 random triples), exact relational homomorphism $\iota(x) \circ_R \iota(y) = \iota(x \circ_{\mathfrak{A}} y)$ across 1,000 random pairs on $M_{10, -25}$, and direct relational refutation of $\varphi$:
   ```text
   CLEAN_ROOM_PASS pool=192 pairs=5000 triples=2000 rel_hom=1000 phi_viol_40x40=320
   ```

---

## 4. Minor Non-Blocking Notes

- `PROOF.md` line 58 locally reuses the letter $Z$ in the additivity equation $X \circ (Y \cup Z) = (X \circ Y) \cup (X \circ Z)$ while $Z$ also denotes $\{k' : k \in \mathbb{Z}, k \le 2\}$; completely clear in context and strictly non-blocking.

---

## 5. Disposition

**`PASS`** (`written proof, internally audited`) — zero blocking defects. Ready for disjoint Gate 3 novelty check (`G2=watch-3`).
