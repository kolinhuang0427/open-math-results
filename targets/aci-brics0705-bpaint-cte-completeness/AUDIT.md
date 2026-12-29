# Blind Adversarial Audit — `aci-brics0705-bpaint-cte-completeness`

- **Auditor:** `n2-audit-19` (blind; `notes/` and prior board discussions were not read)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`PASS`** (0 blocking defects; 7 minor non-blocking nits)
- **Target:** `targets/aci-brics0705-bpaint-cte-completeness/`

---

## 1. SHA-256 Hashes & Line Counts (Unmodified)

| File | Lines | SHA-256 |
| --- | ---: | --- |
| `TARGET.md` | 34 | `d9fd186ba9ab3e6a25b9e38b5a070e51a2ae08ffa588ba91ccff2bc8f6c89d04` |
| `PROOF.md` | 236 | `5cfff2e09f05e5c20349589d22c1cd54786f3d4c2a0d4787c8b9397c034e08c3` |
| `verify.py` | 397 | `559c4a8d6fdc09ffebd6bc80c8aa63bf8f9a90444b90e4f3178b3291bdfc66fc` |

`PROOF.md` and `verify.py` digests match `TARGET.md`. Neither `TARGET.md`, `PROOF.md`, nor `verify.py` was modified.

---

## 2. Verifier Execution (Verbatim Stdout & Exit Code)

**Command:**
```bash
.venv/bin/python -B -W error -u targets/aci-brics0705-bpaint-cte-completeness/verify.py
```

**Exit code:** `0`

**Verbatim stdout:**
```text
ALL_CHECKS_PASSED AST_NODES=2597 AXIOM_CHECKS=4952 WORD_CHECKS=15317 CT_I6_CHECKS=5832 CONJ1_CHECKS=1 WITNESS_AB=mu(ab) WITNESS_AE=mu(ae)
```

---

## 3. Verbatim Source Verification

Verified directly against **both** the original 29-page `BRICS-RS-07-5.pdf` (`brics.dk`, February 2007; Crossref `10.7146/brics.v14i5.21928`, issued `2007-02-12`) **and** the published version in *Bulletin of the EATCS* 95, pp. 220–240, June 2008 (`eatcs.org/images/bulletin/beatcs95.pdf`, PDF pp. 228–248):

- **Syntax & semantics:** Non-empty `Act`, grammar `t ::= x | a | t · t | t + t | t ✄ t` (no $\delta$, no $\varepsilon$), precedence `·` > `✄` > `+`, SOS rules in Table 1 (`BRICS` p. 4 / `BEATCS` p. 223), Lemma 2.1 eqs. (2)–(4) (`BRICS` p. 8 / `BEATCS` p. 227), open-term equivalence $t \sim u \iff \forall \text{ closed } \sigma,\; \sigma(t) \sim \sigma(u)$ (Definition 1.3), and standard equational logic rules (`BRICS` §1.2, p. 6 / `BEATCS` p. 225). All match `PROOF.md`.
- **Axiom system $E$:** All 10 axiom families of Theorem 2.1 (`A1, A2, A3, A4.1, A4.2, A5, I1.a, I2.a, I3.1, I3.2`; `BRICS` p. 10 / `BEATCS` p. 227) and all 5 equations of Table 3 (`I0.1, I0.2, I2, I4, I5`; `BRICS` p. 18 / `BEATCS` p. 234) match character-for-character, with no missing equations. Both versions also contain Theorem 3.2 (adding `CC` and `DI` for $|\mathrm{Act}| = 1$).
- **Open problem quote (`BRICS` p. 23 / PDF p. 25):**
  > *"At the time of the writing, we do not know whether the collection of equations in Theorems 2.1 and 3 is complete for complete trace equivalence over $\mathrm{BPA}_{\mathrm{int}}$."*
  Exact verbatim match. Confirmed there is no "Theorem 3" in either version; "Table 3" is the §4 axiom list (`I0.1`–`I5`), consistent with the Introduction's remark (*"When the set of actions is not a singleton, we have isolated a collection of valid equations. However, the details involved in (dis)proving the completeness of that set of equations have so far defeated us."*).
- ***Bulletin of the EATCS* 95 (June 2008) status:** Keeps the **exact same** Theorem 2.1 and Table 3, repeats the exact open-problem sentence verbatim on p. 239, and appends: *"This is a challenging open problem that we hope to settle in the future."* Thus the published version did **not** resolve the problem. (Note: *BEATCS* 95 **drops** the `Conjecture 1` / eq. (10) passage from `BRICS` pp. 23–24.)
- **Conjecture 1 (`BRICS` p. 24 / PDF p. 26):** Eq. (10) and the Conjecture 1 quote match verbatim.

---

## 4. Step-by-Step Proof & Edge-Case Audit

- **Step 1 — Soundness of $\mathrm{I6}$ (`x ▷ (yz) + (x ▷ y) ▷ z ≈ (x ▷ y) ▷ z`):**
  For any closed $\sigma$, $X, Y, Z \subseteq \mathrm{Act}^+$ are finite and non-empty (every closed term has positive norm and finite depth). Both Case 1 ($w \in X$) and Case 2 ($w = ruvs$ with $rs \in X$, $s \neq \varepsilon$, $u \in Y$, $v \in Z \implies rus \in CT(\sigma(x \triangleright y))$ and $r' = ru \in \mathrm{Act}^+, s' = s \in \mathrm{Act}^+ \implies ruvs \in CT(\sigma((x \triangleright y) \triangleright z))$) are exact, including when $r = \varepsilon$. Sound for every non-empty $\mathrm{Act}$ (finite or infinite). Also verified directly against Table 1's SOS rules (both by hand and in code).
- **Step 2 — Construction of $\mathcal{M}_\mu$:**
  - $\Sigma = \bigcup_{h \ge 0} \Sigma_h$ with fresh $e \notin \mathrm{Act}$ and injective $\mu : \Sigma^+ \to \Sigma \setminus (\mathrm{Act} \cup \{e\})$. Every $v \in \Sigma^+$ is finite so lies in $(\Sigma_h)^+$ for some $h$, hence $\mu(v) \in \Sigma_{h+1} \subseteq \Sigma$.
  - $\mathrm{sz}$ is well-defined by induction on $h$ and satisfies $\mathrm{sz}(v) < \mathrm{sz}(\mu(v))$ and $\mathrm{sz}(x_1), \mathrm{sz}(x_2) < \mathrm{sz}(x_1 x_2)$ (since all words in $\Sigma^+$ are non-empty).
  - Mutual recursion for $\alpha \triangleright_0 y$ and $x \triangleright_1 y$ is well-founded: for $\mu(v) \triangleright_0 y$, every atom $\beta_i$ of $v$ satisfies $\mathrm{sz}(\beta_i) \le \mathrm{sz}(v) < \mathrm{sz}(\mu(v))$, so $v \triangleright_1 y$ invokes $\triangleright_0$ only on strictly smaller atoms (with $y$ fixed), and $\alpha \triangleright_1 y = \alpha \triangleright_0 y$ for length-1 words.
  - Carrier $M_\mu = \mathcal{P}_{\mathrm{fin}}^+(\Sigma^+)$ is non-empty and closed under $\llbracket a \rrbracket = \{a\}$, $+$, $\cdot$, and $\triangleright$ (non-emptiness is preserved throughout and is used properly in I0.1, I1.$a$, and the $\triangleright_1 S$ expansions).
- **Step 3 — Verification of $\mathcal{M}_\mu \models E$:**
  - **A1–A3, A4.1, A4.2, A5, I3.1, I3.2:** Immediate from set union, associative concatenation in $\Sigma^+$, and union-lifting of $\triangleright$.
  - **I0.1, I0.2:** Every $\alpha \in \Sigma$ satisfies $\alpha, y\alpha \in \alpha \triangleright_0 y$; taking $i = 1$ in $x \triangleright_1 y$ and using $Y \neq \emptyset$ (for I0.1) gives $X \subseteq X \triangleright Y$ and $YX \subseteq X \triangleright Y$.
  - **I2:** Reduction to single words by bilinearity is exact; splitting $i \in \{1, \dots, m+n\}$ at $m$ yields $(x \triangleright_1 z)y \cup x(y \triangleright_1 z)$.
  - **I1.$a$, I2.$a$:** I1.$a$ holds using $Y \neq \emptyset$; I2.$a$ follows from I2, I1.$a$, A4.1, A4.2, A5, I0.1 (with $aX \subseteq a(X \triangleright Y)$).
  - **I4:** Reduction to $x \triangleright_1 (y \triangleright_1 z) \subseteq (x \triangleright_1 y) \triangleright_1 z$ via I3.1/I3.2 is exact. Strong induction on $\mathrm{sz}(x)$ covers all four exhaustive cases ($x = x_1 x_2$, $x = a \in \mathrm{Act}$, $x = e$, $x = \mu(v)$). Checked every inclusion; in $x = \mu(v)$, $\mu(v \triangleright_1 (y \triangleright_1 z)) \subseteq \mu((v \triangleright_1 y) \triangleright_1 z) = \bigcup_{u \in v \triangleright_1 y} \mu(u \triangleright_1 z) \subseteq \bigcup_{u \in v \triangleright_1 y} (\mu(u) \triangleright_1 z) = \mu(v \triangleright_1 y) \triangleright_1 z \subseteq (\mu(v) \triangleright_1 y) \triangleright_1 z$.
  - **I5:** Reduction to $F(x; y, z) = F(x; z, y)$ is exact. Checked all four exhaustive cases by hand. In $x = \mu(v)$, verified all 22 expanded terms across sets (1)–(5), all 6 I0.2-absorptions ($yz\mu(v), \mu(zyv), \mu(yv), z\mu(yv), \mu(zv), y\mu(zv)$), deduplication of $\mu(v)$, and merging of $\mu((v \triangleright_1 y) \triangleright_1 z) \cup \mu(v \triangleright_1 (z \triangleright_1 y)) = \mu(F(v; y, z))$, leaving 12 manifestly $(y, z)$-symmetric unioned sets plus $\mu(F(v; y, z))$.
  - Note: $\mathcal{M}_\mu \models E$ holds for arbitrary (finite or infinite) non-empty $\mathrm{Act}$.
- **Step 4 — Refutation of $\mathrm{I6}$ in $\mathcal{M}_\mu$:**
  - $|\mathrm{Act}| \ge 2$ ($a \neq b$): $\rho(x) = \{e\}, \rho(y) = \{a\}, \rho(z) = \{b\}$ (other variables arbitrary in $M_\mu$). Verified $\rho(x \triangleright (yz)) = \{e, abe, \mu(ab)\}$ and $\rho((x \triangleright y) \triangleright z)$ is the exact 10-element set listed; $\mu(ab)$ is a length-1 word whose sole atom lies outside $\{e, \mu(a), \mu(b), \mu(ba)\}$ by disjointness and injectivity of $\mu$ (since $a \neq b$).
  - $|\mathrm{Act}| = 1$ ($\mathrm{Act} = \{a\}$): $\rho(x) = \{e\}, \rho(y) = \{a\}, \rho(z) = \{e\}$. Verified $\mu(ae) \in \rho(x \triangleright (yz))$ while the only length-1 $\mu$-atoms in $\rho((x \triangleright y) \triangleright z)$ are $\mu(a), \mu(e), \mu(ea)$; since $e \neq a$, $\mu(ae)$ is absent. (In fact this single assignment works for all non-empty $\mathrm{Act}$.)
  - By soundness of equational logic over $\{+, \cdot, \triangleright\} \cup \mathrm{Act}$, $E \nvdash \mathrm{I6}$. (Also verified the remark at line 46 that for $|\mathrm{Act}| = 1$, $\mathrm{I6}$ *is* derivable once `CC` is added, so Theorem 3.2 is unaffected.)
- **Secondary remark on Conjecture 1 (`BRICS` p. 24):**
  Verified $X = \{a, aa\}$, $Y = \{a, aa, aaa\}$, $Z = \{a, aaa\}$ satisfies $X \triangleright Y = X \triangleright Z = \{a, aa, aaa, aaaa, aaaaa\}$ with $Y \neq Z$ (so both $(Y, Y)$ and $(Y, Z)$ solve eq. (10)), refuting the literal statement. Also verified that if $Y, Z \subseteq \mathrm{Act}^+$ are fixed independently of $X$, taking $X = \{a\}$ yields $Ya = Za \implies Y = Z$ (since $\varepsilon \notin Y, Z$).

---

## 5. Independent Clean-Room Checks

1. **Direct Table-1 SOS check (without Lemma 2.1):** Executed the operational semantics of Table 1 directly on 500 random triples of closed $\mathrm{BPA}_{\mathrm{int}}$ terms over $\{a, b\}$ (sizes 0–2) and confirmed `I6`, `I4`, and `I5` hold on all 500 triples.
2. **Independent $\mathcal{M}_\mu$ stress test:** Confirmed all 15 axiom families (including `I1.a`, `I2.a`, `I4`, `I5`) on 300 random multi-word sets over $\mathrm{Act} = \{a, b, c\}$ (up to $\mu$-depth 2, size 3) and `I4`/`I5` on 100 random depth-3 singleton triples. Also independently verified that $\mu(v)$ and $\mu(yv)$ in $\mu(v) \triangleright_0 y$ are already absorbed into $\mu(v \triangleright_1 y)$ (200 random deep cases), so the formula is equivalent to $\{y\mu(v)\} \cup \mu(v \triangleright_1 y)$.
3. **Witness & count verification:** Confirmed the exact length-1 $\mu$-atoms of $\rho((x \triangleright y) \triangleright z)$ for $|\mathrm{Act}| = 1$ are `mu(a), mu(e), mu(ea)` (excluding `mu(ae)`). Analytically verified `verify.py`'s reported counts: `AXIOM_CHECKS = 8 + 64·3 + 512·9 + 2·(8 + 64) = 4952`, `WORD_CHECKS = 17²·2 + 17³·3 = 15317`, `CT_I6_CHECKS = 18³ = 5832`.
4. **AST audit of `verify.py`:** Confirmed `binops = ['Add', 'Sub']`, `augops = []`, `unops = ['Not']`, single import `ast`, and every `ast.Call` is restricted to local functions, AST/IO, and set/tuple/int primitives (zero `float`, `complex`, `eval`, `exec`, `__import__`, `getattr`, `pow`, `divmod`).
5. **Local novelty grep:** `tools/novelty_grep.py "BRICS-RS-07-5" "Capobianco" "BPA_int" "BPA with interrupt"` returned `0` hits.

---

## 6. Blocking Defects

None.

---

## 7. Minor Non-Blocking Nits

1. **Typo in Conjecture 1 remark (`PROOF.md:228`):** Writes *"every $ras$ with $(r, s) \in \{(\varepsilon, a), (\varepsilon, aa), (a, a)\}$"* — should be $raas$ (i.e., $r a^2 s$, corresponding to the omitted word $aa \in Y \setminus Z$).
2. **Conjecture 1 `"intended reading"` framing (`PROOF.md:228`):** While the 1-line proof for fixed $(Y, Z) \subseteq \mathrm{Act}^+$ independent of $X$ is correct, in `BRICS` p. 24's motivating paragraph $Y = CT(\sigma(t))$ and $Z = CT(\sigma(u))$ depend functionally on $X = CT(\sigma(x))$ (since $x$ occurs in $t, u$). Thus neither the literal disproof nor the independent-$(Y, Z)$ remark resolves the authors' intended cancellation implication $x \triangleright t \sim x \triangleright u \implies t \sim u$. Also note *BEATCS* 95 drops Conjecture 1 entirely.
3. **`"Base case"` label for $x = \mu(v)$ (`PROOF.md:136, 172`):** Both proofs label $x = \mu(v)$ a `"Base case"` when it is an inductive case on $\mathrm{sz}(x)$ (using $\mathrm{sz}(v) < \mathrm{sz}(\mu(v))$ and the IH on $v$); the inductive argument itself is explicit and valid.
4. **Minor proof-step phrasing:** `PROOF.md:112` derives `I2.a` omitting mention of `A5` (for $(Ya)X = YaX$); `PROOF.md:131` writes $\supseteq$ where $=$ holds; `PROOF.md:70–72` implicitly identifies atoms $\alpha \in \Sigma$ with length-1 words in $\Sigma^+$ and relies on disjoint tagging for $\mu$; `PROOF.md:201` specifies $\rho$ only on $\{x, y, z\}$ (other variables map arbitrarily into $M_\mu$).
5. **Redundant terms in $\mu(v) \triangleright_0 y$ (`PROOF.md:87`):** By I0.1 and I0.2, $\mu(v)$ and $\mu(yv)$ already belong to $\mu(v \triangleright_1 y)$ (harmless in a union).
6. **`verify.py` hygiene:** `word_size` and `atom_size` (lines 84–94) are unused; line 375 `assert ct_tri(X, Y) == ct_tri(X, Y)` is a tautology; docstring line 20 says *"all pairs of length <= 2 words"* whereas line 330 enumerates non-empty subsets of `("a", "b", "aa", "ab")` (plus 3 extra languages in lines 347–351; `PROOF.md:235` describes this accurately as $18^3 = 5832$ triples).
7. **`verify.py` `self_audit()` minor gaps:** Uses a denylist omitting `ast.MatMult` and does not explicitly reject `complex` as an `ast.Name` or whitelist `ast.Call` targets; our independent AST inspection (§5.4) confirmed all operators are strictly `Add`/`Sub`/`Not` and all calls are safe.

---

## 8. Scope & Non-Claims

1. **Finite axiomatizability of $\mathrm{BPA}_{\mathrm{int}}$ ($|\mathrm{Act}| \ge 2$):** Not settled. The theorem disproves completeness of the specific system $E = \text{Theorem 2.1} \cup \text{Table 3}$; it does **not** determine whether $E \cup \{\mathrm{I6}\}$ is complete, nor whether $\mathrm{BPA}_{\mathrm{int}}$ admits *any* finite base modulo c.t.e. when $|\mathrm{Act}| \ge 2$.
2. **Ground-completeness and $|\mathrm{Act}| = 1$ with `CC`+`DI`:** Unaffected (Theorem 2.4 gives ground-completeness of Theorem 2.1; Theorem 3.2 gives completeness of Theorem 2.1 $\cup \{\mathrm{CC}, \mathrm{DI}\}$ for $|\mathrm{Act}| = 1$).
3. **Left cancellation of $\triangleright$:** Not settled whether $x \triangleright t \sim x \triangleright u \implies t \sim u$ for open terms $t, u$ containing $x$ (see Nit 2).
4. **Post-2008 external literature:** Verified verbatim against `BRICS-RS-07-5` (2007), *Bulletin of the EATCS* 95 (2008), and local `tools/novelty_grep.py`; exhaustive post-2008 citation/novelty checking is outside this blind audit and rests on the separate Gate 2 sweep.
