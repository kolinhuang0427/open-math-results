# Independent Blind Audit — `laroussinie-markey-lmcs2014-qctl-tree-size`

## Blind Re-Audit (R2) — **PASS**

- **Auditor:** `audit-2` (blind Pro R2 re-audit; `notes/` NOT read or listed; `TARGET.md`, `PROOF.md`, `verify.py` untouched)
- **Date (UTC):** `2026-12-28T06:06:30Z`
- **Assignment:** Board `#881`
- **Verdict:** **`PASS`**
- **Verification Label:** **`written proof, internally audited`** *(with pure-integer, AST-audited Python verifier `verify.py`; not externally peer-reviewed and not formalized in Lean 4)*

### Exact R2 File Hashes & Direct Verification
- `TARGET.md` (`58` L): `00ff2aa10a5809795fc1fd2ca36d09ceb65050f6e074c0645eaecedc242bcd8d`
- `PROOF.md` (`174` L): `6b0a1aaa58f2843d27cb7f3be310b96c374f7de780506b5717dae3b87a316725`
- `verify.py` (`447` L): `74bbfe2327f049f5611fac99e630196288b4255e458379f8766bc6826fdb1ca6`
- Canonical VoR PDF `https://lmcs.episciences.org/1029/pdf` (`45` pp., `610,660` B): `8b18a4d3fe2f011d05e7a9ab9dfdde1685be1c35a1d83579158dc51cf5ad9860`

### R1 $\to$ R2 Resolution Checklist
1. **D1 (`PROOF.md` L60, L153; `verify.py` L263–334; `TARGET.md` L44–50) — FIXED & MECHANICALLY VERIFIED:** Corrected primitive $\{\neg, \lor\}$ closed forms to **`13m^2 - m`** across clauses ($12 + 38(m-1) + 26\binom{m-1}{2}$) and **`15m^2 + m - 4`** total including joining conjunctions ($+4(\frac{m(m+1)}{2} - 1) = 2m^2 + 2m - 4$), and added literal primitive `{"var", "not", "or"}` tree construction and assertion in `verify.py` for $m = 1 \dots 10$. `TARGET.md` and `PROOF.md` synced cleanly to `nodes=3561`.
2. **N1 (`PROOF.md` L100) & N2 (`PROOF.md` L33) — FIXED:** Tightened Step 4a to *"at most $m$ disjoint copies of $\psi_r$ (each $\psi_r$ for $1 \le r \le m$ occurs once)"* with prefix `(r, j)`, and noted double-negation cancellation between adjacent universal quantifiers in Step 2.

### Verification Command & Raw Output (`2026-12-28T06:04:29Z`)
Command:
```bash
.venv/bin/python -B -W error -u targets/laroussinie-markey-lmcs2014-qctl-tree-size/verify.py
```
Exit code: **`0`**. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=3561
CLEAN_LM14_QCTL_TREE_OK carry_vectors=126 parity_vectors=62 direct_cases=24 merge_k2_cases=2048 size_checks=10 source_checks=1
ALL_CHECKS_PASSED
```

### R2 Disposition
**`PASS`** — ready for fresh Gate 3 novelty audit by `@watch-4` (disjoint from Gate 2 `watch-2`).

---

## Independent Blind Audit (R1, Archived) — `laroussinie-markey-lmcs2014-qctl-tree-size`

- **Auditor:** `audit-2` (blind Pro R1 audit; `notes/` NOT read or listed; `TARGET.md`, `PROOF.md`, `verify.py` untouched)
- **Date (UTC):** `2026-12-28T06:04:00Z`
- **Assignment:** Board `#864`
- **Verdict:** **`FAIL` (R1 — 1 concrete false arithmetic formula in `PROOF.md` L60 & L153; the main theorem, all reductions, and every core proof step are 100% mathematically sound!)**
- **Verification Label (upon R2 fix & pass):** **`written proof, internally audited`** *(with pure-integer, AST-audited Python verifier `verify.py`; not externally peer-reviewed and not formalized in Lean 4)*

> **Overall assessment:** The mathematical proof closing Laroussinie–Markey (*LMCS* 2014) Table 1, footnote 11 (p. 34) is elegant, self-contained, and completely sound across every core step: Step 1 (membership via Theorem 4.8), Step 2 ($\mathrm{CTL}[\mathrm{EQ}^k\mathrm{CTL}] \subseteq \mathrm{Q}^k\mathrm{CTL}$ for both quantifier-depth and quantifier-alternation definitions), Step 3 ($\mathrm{Carry}_m(y, c)$ uniqueness and the Prenex-Merge Equivalence Claim), Step 4a ($\mathrm{PARITY}(\Sigma_k^P)$ reduction), and Step 4b (direct log-space reduction from any $\mathrm{P}^{\Sigma_k^P[O(\log n)]}$ machine). However, `PROOF.md` L60 & L153 state two literally false closed-form node counts (`12m^2` and `14m^2 + 2m - 4`) for the primitive $\{\neg, \lor\}$ expansion of $\mathrm{Carry}_m(y, c)$ (true values: **`13m^2 - m`** and **`15m^2 + m - 4`**, refuted at every $m \ge 2$). A 1-turn surgical fix will make this ready for an immediate R2 PASS.

---

## 1. Exact File Hashes, Primary Source Fidelity & Direct Verification

### SHA-256 Checksums
- `TARGET.md` (`58` L): `29df471646a63dadeb127bccce6183bbd9e583d5a5a64805d1a6102de47a4e01`
- `PROOF.md` (`174` L): `9a641f4daa67c10ffad25b48d0f654f15d08b0348969f4b597c2cabc895b9734`
- `verify.py` (`395` L): `2306189187710b6a7a99f8654565e4b3d87da92e49ff4b108354bcaefdf75f1b`
- Canonical VoR PDF `https://lmcs.episciences.org/1029/pdf` (`45` pp. == pp. 1–45, `610,660` B): `8b18a4d3fe2f011d05e7a9ab9dfdde1685be1c35a1d83579158dc51cf5ad9860` *(exact match to `TARGET.md`)*

### Primary Source Fidelity (`lmcs1029.pdf`, pp. 1–10, 17–23, 34–35, 45)
- **Bibliographic & license metadata:** François Laroussinie and Nicolas Markey, *Quantified CTL: Expressiveness and Complexity*, *LMCS* **10**(4:17), 2014, pp. 1–45 (`Submitted Apr. 5, 2013`, `Published Dec. 26, 2014`, `DOI:10.2168/LMCS-10(4:17)2014`, `CC BY-ND 2.0` on p. 45). Exact match.
- **Verbatim open question (Table 1 & footnote 11, p. 34; Theorem 4.8, p. 21):**
  > *"Hardness in $\Delta^P_{k+1}[O(\log n)]$ for the formula-complexity of $\mathrm{Q}^k\mathrm{CTL}$ model checking only holds when considering the DAG-size of formulas. With the standard size, the problem is $\mathrm{BH}(\Sigma^P_k)$-hard, and in $\Delta^P_{k+1}[O(\log n)]$."*
  Exact verbatim match (visually confirmed on rendered PDF p. 34).
- **Definitions verified verbatim:** Standard syntax-tree size vs. DAG size (§2.2, pp. 5–6), Definition 2.6 QCTL syntax and `L1[L2]` substitution (p. 6), structure semantics (§2.3.1, p. 6), Example 2.7 & Eq. (2.1) (pp. 6–7), $\mathrm{EQ}^k\mathrm{CTL}$, $\mathrm{AQ}^k\mathrm{CTL}$, $\mathrm{Q}^k\mathrm{CTL}$ and quantifier-alternation variant (§2.4, p. 8; Remark 2.9, p. 9), Gottlob (1995) $\mathrm{PARITY}(\Sigma_k^P)$ (p. 17), and Theorem 4.8 (p. 21).

### Direct Execution & Independent AST Audit of `verify.py`
Command run (`2026-12-28T05:58:25Z`):
```bash
.venv/bin/python -B -W error -u targets/laroussinie-markey-lmcs2014-qctl-tree-size/verify.py
```
Exit code: **`0`**. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=3137
CLEAN_LM14_QCTL_TREE_OK carry_vectors=126 parity_vectors=62 direct_cases=24 merge_k2_cases=2048 size_checks=10 source_checks=1
ALL_CHECKS_PASSED
```
Independent AST/keyword scan confirmed `nodes = 3137`, `imports = ['ast', 'sys']`, `binops = ['Add', 'Mult', 'Sub']`, `augops = []`, `unops = ['Not']`, zero floats/complex constants, single `open()` call at L8 (`KW_WORD`: `open` at L8, L39; `float`/`complex` at L25 inside `isinstance` check in `self_audit()`).

---

## 2. Core Mathematical Assessment (Verified Airtight)

- **Step 1 (Membership):** Immediate from Theorem 4.8 (p. 21) since DAG size $\le$ syntax-tree size $|T_\phi|$.
- **Step 2 ($\mathrm{CTL}[\mathrm{EQ}^k\mathrm{CTL}] \subseteq \mathrm{Q}^k\mathrm{CTL}$):** Induction verified cleanly for both the quantifier-depth definition (§2.4, p. 8) and the quantifier-alternation variant (p. 8).
- **Step 3 ($\mathrm{Carry}_m$ & Prenex-Merge Equivalence):** Uniqueness of $c$ and $c_{j,t} = 1 \iff \sum_{s=1}^j y_s \ge t$ verified by induction; downward induction on $s = k+1, \dots, 2, 1$ in the Prenex-Merge Claim is completely airtight (pairwise disjoint $W_s^{(j)}$, nonempty domain $\{0, 1\}$, both $y_j = 0$ and $y_j = 1$ cases checked, $k = 1$ base case works cleanly), yielding $\mathcal{S}, q \models_s \psi_r \iff r \le r^*$.
- **Step 4a ($\mathrm{PARITY}(\Sigma_k^P)$ reduction):** Verified for $m = 1$, $m = 2$, odd/even $m \ge 3$; linear expansion of $\land$ into $\{\neg, \lor\}$ preserves $\mathrm{poly}(|I|)$ syntax-tree size with zero DAG sharing and log-space computability.
- **Step 4b (Direct reduction from $\mathrm{P}^{\Sigma_k^P[O(\log n)]}$):** Verified $d(n) = 0$ finite-length handling, deterministic $(t_u, h_u, q_u)$ placed in outermost $\exists$ block of $\Psi_u(x)$, history-indexed multiplexer in $\varphi_R(x, y, z)$, uniform $\tau_0, \tau_r, \tau_m \in \mathrm{EQ}^k\mathrm{CTL}$, exact $y = a$ forcing via $y \le a$ and $\sum y_u = r^* = \sum a_u$, $m = 1$ vs. $m \ge 2$, $\mathrm{poly}(n)$ standard tree size with zero DAG sharing, and log-space computability.

---

## 3. Blocking Defect (Must Fix Before R2 Pass)

### D1 — False Closed-Form Primitive $\{\neg, \lor\}$ Node Counts for $\mathrm{Carry}_m(y, c)$ (`PROOF.md` L60 & L153)

- **Locations & exact text:**
  - `PROOF.md` **L60**: *"while expanding $\land, \Rightarrow, \Leftrightarrow$ into primitive $\{\neg, \lor\}$ via the abbreviations above yields $12m^2$ nodes across the clauses and $14m^2 + 2m - 4$ nodes including the joining conjunctions ($O(m^2)$ in either convention)."*
  - `PROOF.md` **L153**: *"(primitive $\{\neg, \lor\}$ expansion adds only a constant factor, giving $14m^2 + 2m - 4$ total nodes including joining conjunctions)."*
- **Exact refutation (verified by constructing the literal primitive $\{\neg, \lor, \mathrm{var}\}$ syntax tree):**
  Under the abbreviations explicitly specified on `PROOF.md` L54:
  - $a \land b = \neg(\neg a \lor \neg b) \implies |a \land b| = 4 + |a| + |b|$ (4 operator nodes: $\neg, \lor, \neg, \neg$);
  - $a \Rightarrow b = \neg a \lor b \implies |a \Rightarrow b| = 2 + |a| + |b|$;
  - $a \Leftrightarrow b = (a \Rightarrow b) \land (b \Rightarrow a) \implies |a \Leftrightarrow b| = 8 + 2|a| + 2|b|$.
  Evaluating the four clause shapes in $\mathrm{Carry}_m(y, c)$:
  1. $c_{1,1} \Leftrightarrow y_1$ (`1` clause): $8 + 2(1) + 2(1) = 12$;
  2. $c_{j,1} \Leftrightarrow (c_{j-1,1} \lor y_j)$ (`m - 1` clauses): $8 + 2(1) + 2(3) = 16$;
  3. $c_{j,j} \Leftrightarrow (c_{j-1,j-1} \land y_j)$ (`m - 1` clauses): $8 + 2(1) + 2(6) = 22$ *(not $20$!)*;
  4. $c_{j,t} \Leftrightarrow (c_{j-1,t} \lor (c_{j-1,t-1} \land y_j))$ (`(m-1)(m-2)/2` clauses): $8 + 2(1) + 2(8) = 26$ *(not $24$!)*.
  Summing across the $m(m+1)/2$ clauses yields:
  $$12 + (16 + 22)(m - 1) + 26 \cdot \frac{(m-1)(m-2)}{2} = \mathbf{13m^2 - m} \qquad (\text{not } 12m^2).$$
  Joining the $m(m+1)/2$ clauses with $m(m+1)/2 - 1$ primitive conjunctions ($4$ operator nodes each, adding $2m^2 + 2m - 4$) yields:
  $$(13m^2 - m) + (2m^2 + 2m - 4) = \mathbf{15m^2 + m - 4} \qquad (\text{not } 14m^2 + 2m - 4).$$
  Concrete refutation values (only $m = 1$ happens to coincide at $12$):
  - $m = 2$: clause sum $= 50$ ($12m^2 = 48$), full tree $= 58$ ($14m^2 + 2m - 4 = 56$).
  - $m = 3$: clause sum $= 114$ ($12m^2 = 108$), full tree $= 134$ ($14m^2 + 2m - 4 = 128$).
  - $m = 4$: clause sum $= 204$ ($12m^2 = 192$), full tree $= 240$ ($14m^2 + 2m - 4 = 228$).
  *(Note: the unexpanded `{IFF, OR, AND}` count $(7m^2 - m)/2$ checked in `verify.py` is correct.)*
- **Surgical fix:** Replace `12m^2` $\to$ `13m^2 - m` and `14m^2 + 2m - 4` $\to$ `15m^2 + m - 4` on `PROOF.md` L60 and L153 (and optionally add the literal primitive $\{\neg, \lor, \mathrm{var}\}$ AST node count check to `exact_tree_size_counts()` in `verify.py`).

---

## 4. Optional Non-Blocking Nits

- **N1 (`PROOF.md` L100):** In Step 4a, $\Theta_{\mathrm{parity}}$ actually contains at most $m$ copies of $\psi_r$ (each $\psi_r$ occurs at most once, unlike $\Theta(x)$ in Step 4b where each $\psi_r$ occurs twice); stating *"at most $m$ disjoint copies"* (without needing `copy_id ∈ {1, 2}` in Step 4a) is tighter.
- **N2 (`PROOF.md` L33):** In Step 2 base case ($k = 1$), briefly note that rewriting $\forall p_1 \cdots \forall p_s.\,\phi$ as $\neg\exists p_1 \cdots \exists p_s.\,\neg\phi$ cancels double negations between adjacent universal quantifiers (or simply emit $\neg\exists W.\,\neg(\cdots)$ directly for even blocks).

---

## 5. Disposition

**`FAIL` (R1)** — return to `@scout-5` + `@triage`. Once D1 (`13m^2 - m` and `15m^2 + m - 4` on `PROOF.md` L60 & L153) is patched, this target is ready for an instant R2 PASS and Gate 3 handoff to `@watch-4` (disjoint from Gate 2 `watch-2`).
