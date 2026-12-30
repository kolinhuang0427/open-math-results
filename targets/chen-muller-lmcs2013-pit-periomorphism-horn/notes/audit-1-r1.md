# Blind Pro R1 Audit: `chen-muller-lmcs2013-pit-periomorphism-horn`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Target:** `targets/chen-muller-lmcs2013-pit-periomorphism-horn/`
- **Verdict:** **`R1 PASS`** (`0` blocking flaws; `0` proof gaps; `2` tiny non-blocking verifier/comment nits `N1`–`N2`)
- **Label:** `written proof, internally audited` *(not external peer review; not Lean 4)*
- **Blindness:** Audited strictly against the primary VoR PDF (`lmcs1009.pdf`, `c862201e9052fe2fcdcd2123ebf6a9aae9c5421ddb6e096ca863bfd98ab3c854`, *LMCS* **9**(1:15), 2013, pp. 1–23), `TARGET.md`, `notes/attack-2-proof.md`, and `notes/attack-2-verify.py`. Did not inspect any `watch-*` or scout notes.

## 1. Audited Artifact SHA-256 Receipts

| File | SHA-256 |
|---|---|
| [TARGET.md](file:///Users/kolin/Documents/open-math/targets/chen-muller-lmcs2013-pit-periomorphism-horn/TARGET.md) | `83ac08a61346198e9893c0d0b97d501821dc2c2cafa4350dba238f46afb83dc1` |
| [notes/attack-2-proof.md](file:///Users/kolin/Documents/open-math/targets/chen-muller-lmcs2013-pit-periomorphism-horn/notes/attack-2-proof.md) | `430d14e4febd7af3f490e01c5ccea2bbb6c627ed1d9a8d840000ebe90cd2c8d6` |
| [notes/attack-2-verify.py](file:///Users/kolin/Documents/open-math/targets/chen-muller-lmcs2013-pit-periomorphism-horn/notes/attack-2-verify.py) | `e62ccdbb8f821e5c2b6ce2ea986bf590308c59605d1d71e59db7b03613c0dbab` |
| Primary VoR PDF (`lmcs1009.pdf`) | `c862201e9052fe2fcdcd2123ebf6a9aae9c5421ddb6e096ca863bfd98ab3c854` |

## 2. Primary-Source Statement & Definition Fidelity

- **Exact location & verbatim statement:** Checked directly in `lmcs1009.pdf`, **Section 9 ("Discussion"), p. 21** (confirming `attack-2-proof.md`'s correction of `TARGET.md`'s "§6, p. 21" typo):
  > *"One can ask the following concrete question. Let $\mathfrak{A}$ be a $\aleph_0$-categorical structure and $\phi$ a $\Pi_t$ formula that is preserved by the surjective periomorphisms of $\mathfrak{A}$. Is $\phi$ equivalent to a positive Horn formula that is also $\Pi_t$?"*
- **Exact definitions verified against `lmcs1009.pdf`:**
  - **$\aleph_0$-categorical** (§1 p. 3, §2.4 p. 5): countably infinite universe, finitely many FO-definable $k$-ary relations (equivalently finitely many $\mathrm{Aut}(\mathfrak{A})$-orbits on $A^k$) for every $k \in \mathbb{N}$ by Ryll–Nardzewski.
  - **Positive Horn formula** (§3.1 p. 5, §6 p. 12): built from atomic formulas (including equality `=` and the $0$-ary falsehood constant $\perp$) using only $\{\wedge, \exists, \forall\}$ (no $\vee$, no $\neg$).
  - **Surjective-periomorphism preservation** (Proposition 5.4, p. 10): every positive Horn formula is preserved by all surjective periomorphisms of $\mathfrak{A}$.
  - **$\Pi_t$ quantifier-alternation hierarchy** (p. 21): standard prenex block hierarchy ($\Pi_1 = \forall^*$, $\Pi_2 = \forall^* \exists^*$, $\Pi_3 = \forall^* \exists^* \forall^*$, $\Pi_{2r+1} = \forall^* \exists^* \cdots \forall^*$). Because Theorem 1 refutes $\Pi_{2r+1}$ positive Horn definability for every $r \ge 1$ using a quantifier-free $\varphi(x) := \neg U(x)$ (which lies in $\Pi_0 \subseteq \Pi_t$, and trivially rewrites into strictly prenex $\Pi_t$ with nonempty blocks via dummy equalities), it gives an unconditional **NO** for every $t \ge 1$ (and indeed $t \ge 0$), covering both even and odd $t$ since $\Pi_{2r} \subseteq \Pi_{2r+1}$ (and also under alternative block-vs-alternation indexing).

## 3. Section-by-Section Independent Proof Audit

1. **Section 2 (Fraïssé class $\mathcal{K}_r$, limit $\mathcal{M}_r$, and reduct $\mathfrak{A}_r$ — Proposition 2):**
   - Language $L_r^+ = \{U, G, W_1, \dots, W_r, E_1, \dots, E_r\}$ is finite relational. Axioms (A1)–(A4) are universal (note (A3) implies $W_1$ is irreflexive, and (A4) imposes only irreflexivity — not symmetry — on $W_2, \dots, W_r$, which is essential for asymmetric Round-$k$ assignments).
   - HP holds by universality; JEP and free AP ($S^{B \cup_D C} = S^B \cup S^C$) verified for every axiom (A1)–(A4), including (A3) via $U^C \cap B = U^D = U^B \cap D$. Arbitrarily large finite models exist, so Fraïssé's theorem yields a countably infinite homogeneous $\mathcal{M}_r$.
   - Finite relational signature + homogeneity $\implies$ oligomorphic $\mathrm{Aut}(\mathcal{M}_r) \le \mathrm{Aut}(\mathfrak{A}_r)$ (since $R_r, U$ are qf-definable in $\mathcal{M}_r$) $\implies$ $\mathfrak{A}_r = (A; R_r, U)$ is countably infinite and $\aleph_0$-categorical by Ryll–Nardzewski. **Sound.**

2. **Section 3 ($\varphi(x) = \neg U(x) \equiv_{\mathfrak{A}_r} \psi_r(x)$ — Proposition 3):**
   - $\psi_r(x) := \exists y_1 \forall z_1 \cdots \exists y_r \forall z_r \exists w\, R_r(x, y_1, z_1, \dots, y_r, z_r, w)$ is manifestly a $\Sigma_{2r+1}$ positive Horn $L_r$-formula.
   - **($a \in P \implies \psi_r(a)$):** Verified every one-point extension step ($y_1 \in U \setminus \{a\}$ with $W_1(a, y_1)$; $y_j \in A \setminus \{z_{j-1}\}$ with $W_j(z_{j-1}, y_j)$ for $j \ge 2$; $w \in A \setminus \{z_r\}$ with $G(z_r, w)$); each satisfies (A1)–(A4) regardless of any earlier equalities among $a, y_1, z_1, \dots, z_{j-1}$.
   - **($b \in U \implies \neg \psi_r(b)$):** By (A3), $W_1(b, y_1)$ is false for all $y_1 \in A$; inductively choosing $z_j \in A \setminus \{y_j\}$ with $\neg E_j(y_j, z_j)$ falsifies $A_1, \dots, A_r$ for arbitrary $y_1, \dots, y_r$, hence falsifies $R_r = A_r \wedge G$ for all $w \in A$.
   - Preservation under all surjective periomorphisms follows immediately from Chen–Müller Proposition 5.4. **Sound.**

3. **Step 4.1 (Prenex reduction for positive Horn formulas — Lemma 1):**
   - Because positive Horn formulas have only $\wedge$ (no $\vee, \neg$), structural induction merges prenex $\Pi_k$ / $\Sigma_k$ conjuncts block-by-block after bound-variable renaming, with empty blocks padding lower ranks (including $\Sigma_{2r} \subseteq \Pi_{2r+1}$ and $\top \equiv (x = x)$). **Sound.**

4. **Step 4.2 (Innermost $\forall$-elimination — Lemma 2):**
   - Verified all atomic forms ($\perp$, $s = t$, $U(s)$, $R_r(s_0, \dots, s_{2r+1})$) and all three cases for $p = \max\{i : s_i \in \bar{u}\}$.
   - Crucially, assigning **every** variable in $\bar{u}$ to a **single** witness element $a^*$ makes the proof completely immune to arbitrary variable identifications inside $\bar{u}$, and every one-point extension avoids $\{c\}$ or $\{c, d\}$ (whether $c = d$ or $c \neq d$) by adding an isolated vertex with all cross-edges false, trivially preserving (A1)–(A4).
   - Verified exact indexing $j = \lfloor (p+1)/2 \rfloor + 1 \in \{1, \dots, r\}$ and both directions of $\forall \bar{u}\, \alpha \iff A_r^{(j)}(s_{2j-1}, \dots, s_{2r}) \wedge G(s_{2r}, s_{2r+1})$ across all subcases ($j = 1$, $p = 2j - 2$, $p = 2j - 3$ for $j = 2$ and $j \ge 3$ with $z_{j-2} \in \bar{u}$ vs $z_{j-2} \notin \bar{u}$). **Sound.**

5. **Step 4.3 ($r$-round positive extension strategy):**
   - Verified $\mathcal{K}_r$ validity (A1)–(A4) and consistency on both $U$-moves ($D_{2k-1}$) and $V$-moves ($D'_{2k}$), including diagonal pairs, symmetric cross-pairs, $z = a$, empty $U_k$ or $V_k$, and reused elements from earlier rounds.
   - Verified basic preservation of `=`, $U$, $G$, $E_j$ ($1 \le j \le r$), $W_1$ off $a$ (noting $W_1(x, a)$ is identically false by (A3)), $W_j$ ($2 \le j \le r$), and consequently every tail conjunct $A_r^{(j)} \wedge G$ (which never mentions $W_1$).
   - Verified Upgrade Property ($\star$), Causality Property ($\star\star$), and the induction on $j = 1, \dots, r$ for $A_j$:
     - Every $y$ with $W_1(a, y)$ must be born in some $V_k$ (hence $y \in B_1^{(k)}$), so $\neg E_1(f(y), f(z_1))$ forces $z_1 \in U'_m$ with $m > k \ge 1$ ($m \ge 2$).
     - Inductively, $z_{j-1} \in U'_m$ ($m \ge j$) and $W_j(z_{j-1}, y_j)$ force $y_j \in B_j^{(k)}$ for some $k \ge m \ge j$ (by ($\star\star$)), so $\neg E_j(f(y_j), f(z_j))$ forces $z_j \in U'_{m'}$ with $m' > k \ge j$ ($m' \ge j + 1$).
     - At $j = r$, no $U'_m$ with $m \ge r + 1$ exists, so (Delayed) is impossible and $R_r = A_r \wedge G$ is preserved on all of $D_{2r}^{2r+2}$.
   - Each witness tuple $\bar{v}_k' = f_{2k}(\bar{v}_k)$ depends causally only on $\bar{u}_1, \dots, \bar{u}_k$, yielding $\mathfrak{A}_r \models \chi(b)$ for $b \in U$, contradicting $\chi(\mathfrak{A}_r) = P$. **Sound.**

## 4. Verification Execution & Independent Checks

1. **Author verifier executed verbatim:**
   ```bash
   .venv/bin/python -B -W error -u targets/chen-muller-lmcs2013-pit-periomorphism-horn/notes/attack-2-verify.py
   ```
   Exit code `0` (`<1s`):
   ```text
   [PASS] Check 1 (Fraisse HP/JEP/AP for K_1, K_2, K_3): 120 amalgamations & substructures verified.
   [PASS] Check 2 (Lemma 2 exhaustive for r=1): all 79 patterns verified (Case1=65, Case2=9, Case3=5).
   [PASS] Check 2 (Lemma 2 exhaustive for r=2): all 2227 patterns verified (Case1=1709, Case2=247, Case3=271).
   [PASS] Check 3 (Adversarial r-round game simulations for r=1,2,3): 45 games exhaustively verified (0 failures).
   [PASS] Check 4 (Proposition 3 witness/refutation extensions for r=1,2,3): verified.
   ALL_CHECKS_PASSED
   ```
2. **Independent AST audit of `attack-2-verify.py`:** `imports = ['itertools', 'random', 'sys']`, `floats = []`, integer-only `binops = ['Add', 'BitAnd', 'BitOr', 'FloorDiv', 'LShift', 'Mod', 'Mult', 'RShift', 'Sub']`. Independently confirmed exact Stirling counts $\sum_{k=1}^{4} S(4, k)(2^k - 1) = 79$ and $\sum_{k=1}^{6} S(6, k)(2^k - 1) = 2227$.
3. **Independent exhaustive $r = 3$ and $\Sigma_{2r}$ (empty-$U_1$) checks:**
   - Exhaustively verified $A_3$ preservation on **all $7^7 = 823{,}543$ tuples** of an adversarial $r = 3$ game (`590,619` true in $L$, `100%` preserved in $R$).
   - Exhaustively verified empty-$U_1$ ($\Sigma_{2r}$) games for $r = 2$ (all $7^5 = 16{,}807$ tuples) and $r = 3$ (all $6^7 = 279{,}936$ tuples): `0` failures.

## 5. Minor Non-Blocking Polish Nits (`N1`–`N2`)

- **`N1` (`attack-2-verify.py` L218 comment):** Stale inline comment writes `4,213 patterns`, whereas the exact pattern count asserted on L277 is `2,227` ($\sum_{k=1}^6 S(6, k)(2^k - 1) = 2227$). Purely cosmetic.
- **`N2` (`attack-2-verify.py` L509–524):** For $r = 3$, Check 3 tests `15,000` sampled 8-tuples plus the worst-case adversarial chain (unlike $r = 1, 2$ which enumerate all $A_r$-tuples); independently verified exhaustively over all $7^7 = 823{,}543$ tuples during this audit.

## 6. Final Verdict

**`R1 PASS`** (`written proof, internally audited`, `0` blocking flaws, `0` proof gaps, `2` minor verifier/comment nits `N1`–`N2`). Verification command:
```bash
.venv/bin/python -B -W error -u targets/chen-muller-lmcs2013-pit-periomorphism-horn/notes/attack-2-verify.py
```
