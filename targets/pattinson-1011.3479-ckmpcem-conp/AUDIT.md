# Adversarial Blind Audit — `pattinson-1011.3479-ckmpcem-conp`

- **Auditor:** `audit-3` (blind Pro audit, Pass 1)
- **Target:** `targets/pattinson-1011.3479-ckmpcem-conp/`
- **Primary Source Verified:** Dirk Pattinson & Lutz Schröder, *"Generic Modal Cut Elimination Applied to Conditional Logics"*, *Logical Methods in Computer Science*, Vol. 7 (1:4):1–28, Mar. 17, 2011 (`submitted Jun. 24, 2010`), `doi:10.2168/LMCS-7(1:4)2011`, `https://lmcs.episciences.org/968` (`https://lmcs.episciences.org/968/pdf`, 28 pp., `292,054` bytes), `arXiv:1011.3479`.
- **License & OA Status:** Pure diamond-OA final journal Version of Record (extending *TABLEAUX 2009* `[15]`, no paywalled journal extension), published under **Creative Commons Attribution-NoDerivs 2.0 (`CC-BY-ND 2.0`)** (final page, p. 28: `http://creativecommons.org/licenses/by-nd/2.0/`).
- **Verdict:** **`PASS`**

> **Summary.** Every definition, axiom, quote, lemma, inductive bound, model construction, and complexity claim in `TARGET.md` and `PROOF.md` matches the compiled *LMCS* 7(1:4):1–28 (2011) VoR PDF and is mathematically sound and complete. `verify.py` (678 lines, `0` AST violations) passes all checks under `.venv/bin/python -B -W error -u`, and an independent zero-shared-code verifier confirms soundness, completeness against exhaustive finite-model semantics, exact linear potential $\Psi$, literal one-shot selection-function model construction with full `(w, S)` axiom verification, and positive monotonicity under strict subset tables $D \subseteq D^*$. Hygiene is completely clean (`0` raw `.tex`/`\ref`/`\cite`/custom-macro hits, bare `status: candidate` preserved). Approved for Gate 3 novelty audit.

---

## 1. Primary-Source VoR Verification

Directly downloaded and read all 28 pages of the compiled *LMCS* 7(1:4):1–28 (2011) VoR PDF (`https://doi.org/10.2168/LMCS-7(1:4)2011` $\to$ `https://lmcs.episciences.org/968/pdf`):

1. **Exact Open-Problem Quotes:**
   - **Section 7, p. 26 (Theorem 7.9 and following paragraph):**
     > **Theorem 7.9.** Provability in CKMPCEM and in CKIDMPCEM is in PSPACE.
     >
     > We note that the complexity of CKMPCEM was explicitly left open in [13]. We also note that regrettably we were not able to reproduce our claim from [18] that CKMPCEM is in coNP, the problem being that the estimate (7.1) breaks down in the presence of (MPg) and (MPCEM)g; since no better lower bound than coNP is currently known for CKMPCEM and CKIDMPCEM, this means that the exact complexity of these logics remains open.
     - Matches `TARGET.md` L17–19 **character-for-character**.
   - **Section 8 (Conclusions), p. 27:**
     > Moreover, we have obtained an upper bound PSPACE for CKMPCEM, for which no bound has previously been published; a strong suspicion remains, however, that this logic is actually in coNP.
     - Matches `TARGET.md` L21 **character-for-character**.
2. **Exact Logic & Sequent Calculus Match:**
   - **Figure 2 (p. 4) & Example 3.2(2) (p. 4):** $\mathsf{CKMPCEM}$ (also denoted `CKCEMMP` in Fig. 4 p. 14 & Prop. 6.11 p. 21) is the extension of classical propositional logic by `(RCEA)`, `(RCK)` ($k \ge 0$), `(MP)` $(A \Rightarrow B) \to (A \to B)$, and `(CEM)` $(A \Rightarrow B) \lor (A \Rightarrow \neg B)$. Matches `PROOF.md` §1 exactly.
   - **Figure 3 (p. 14), Proposition 6.11 (p. 21), and restricted marking system `CKMPCEM^0_g` (p. 26):** Rule `(CKCEMg)` requires $0 \le j \le n$ (at least one positive conditional in the sequent, corresponding to at least one `is_neg = True` conditional in an active class for non-serial $\mathsf{CKMPCEM}$ satisfiability); `(MPg)` and `(MPCEMg)` match `verify.py`'s `gck_provable()` exactly.
   - **Reference `[13]` (p. 27):** Olivetti–Pozzato–Schwind, *ACM TOCL* 8(4:22) (2007). **Reference `[18]` (p. 28):** Schröder–Pattinson, *ACM TOCL* 10(2:13) (2009). **Reference `[20]` (p. 28):** Vardi, *LICS* 1989.
3. **Hygiene Check:**
   - `TARGET.md`: `0` raw `.tex`, `0` `\ref`/`\cite`, `0` undefined LaTeX macros; bare `status: candidate` preserved (L3); non-claim on `CKIDMPCEM` explicitly stated.
   - `PROOF.md`: `0` raw `.tex`, `0` `\ref`/`\cite`, `0` undefined LaTeX macros; non-claim on `CKIDMPCEM` explicitly stated in header and §5.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every lemma, base case, quantifier, and complexity bound was checked adversarially:

1. **Lemma 1 (Soundness and Completeness of Selection-Function Semantics, §1):**
   - Models $\mathcal{M} = (W, f, V)$ ($W \neq \emptyset$) with `(CEM)` $|f(w, S)| \le 1$ (serial: $|f(w, S)| = 1$) and `(MP)` $w \in S \implies w \in f(w, S)$ (jointly $w \in S \implies f(w, S) = \{w\}$).
   - Soundness of `(RCEA)`, `(RCK)` ($k \ge 0$), `(MP)`, `(CEM)`, and serial axiom $\neg(A \Rightarrow \bot)$ is immediate.
   - Canonical model over MCSs ($W \neq \emptyset$ by 1-world model): $T_{w, A} = \{B : (A \Rightarrow B) \in w\}$ depends only on $|A|$ by `(RCEA)` + Lindenbaum's Lemma, is deductively closed by `(RCK)`, and negation-complete by `(CEM)`. If consistent, $T_{w, A}$ is a unique MCS $v \in W$, and $A \in w \implies T_{w, A} \subseteq w \implies v = w$ by `(MP)`. If inconsistent, $(A \Rightarrow \bot) \in w$ (impossible in serial variant) and $w \notin |A|$ by `(MP)`, allowing $f(w, |A|) = \emptyset$. Non-definable $S \subseteq W$ receive $\{w\}$ if $w \in S$, else $\emptyset$ (or fixed $w_0 \in W$ in serial variant). Truth Lemma holds cleanly by induction. **Airtight.**
2. **Lower Bound (§2):**
   - Classical tautologies are provable in $\mathsf{CKMPCEM}$ (and serial $\mathsf{CKMPCEM}$), while any falsifying classical valuation lifts to a 1-world serial $\mathsf{CKMPCEM}$ model ($f(w, S) = \{w\}$). Conservative extension $\implies \mathsf{coNP}$-hardness. **Airtight.**
3. **Lemma 2 (Exact Linear Potential Drop, §3.2):**
   - Potential $\Psi(\mathtt{todo}, \mathtt{pool}) = \sum_{\psi \in \mathtt{todo}} w(\psi) + \sum_{(A, B', \_) \in \mathtt{pool}} w(B')$ with $w(\sim\psi) = w(\psi) \ge 1$.
   - Checked every case of Step 2: $\top, p, \neg p$ ($\Delta\Psi = -1$); $A \land B$ ($\Delta\Psi = -1$); $A \lor B$ ($\Delta\Psi \le -2$); $(A \Rightarrow B) / (A \nRightarrow B)$ Branch `+` ($\Delta\Psi = -1$, or $-w(A)-1 \le -2$ if $A \in \mathtt{seen}_+$); Branch `−` ($\Delta\Psi = -1$, or $-w(A)-1 \le -2$ if $A \in \mathtt{seen}_-$).
   - Crucially, the exclusive case split on $w \models A$ vs $w \models \neg A$ eliminates the duplication that broke estimate `(7.1)` in `GCKCEMMPg`: Branch `+` sends $B'$ only to $w$ (no child entry in `pool`), while Branch `−` sends $B'$ only to `pool` (no copy at $w$).
   - Strong induction for Lemma 2(3) handles both base case ($\Gamma = \emptyset$ or no active child: nodes $= 1 \le \max(1, W(\Gamma))$, steps $= s_w \le W(\Gamma)$) and recursive case (each active $\Delta_l$ is nonempty so $W(\Delta_l) \ge 1$ and $\max(1, W(\Delta_l)) = W(\Delta_l)$, and $s_w \ge 1$, giving total steps $\le W(\Gamma)$ and total worlds $\le 1 + W(\Gamma) - s_w \le W(\Gamma)$). **Airtight.**
4. **Lemma 3 (Soundness and Completeness of `WITNESS(Γ, D)`, §3.3):**
   - Closure of $\Sigma = \mathrm{Sub}(\varphi) \cup \{\sim\psi : \psi \in \mathrm{Sub}(\varphi)\}$: since $\sim$ is an involution on NNF formulas, every formula entering `todo`, `pool`, or $\Delta_l$ lies in $\Sigma$, and every antecedent $A$ entering `pool` from $\Gamma$ of depth $\le d + 1$ has $d(A) \le d$, so $A \in \Sigma_{\le d}$.
   - **Soundness $(\Rightarrow)$:** Disjoint union $W = \{w_0\} \sqcup \bigsqcup_{l \text{ active}} W_l \sqcup \bigsqcup_{l < r, A_1, A_2} W_{l, r, A_1, A_2}$ with $f(x, S) := f_c(x, S \cap W_c)$ on component worlds $x \in W_c$ preserves `(CEM)`, `(MP)`, seriality, and exact truth values $\mathcal{M}, x \models \psi \iff \mathcal{M}_c, x \models \psi$ **independently of $f(w_0, \cdot)$**. Thus $S_A := \bigsqcup_c \llbracket A \rrbracket_{\mathcal{M}_c} \subseteq W \setminus \{w_0\}$ is fixed prior to defining $f(w_0, \cdot)$ in one shot; distinct classes $I_l \neq I_r$ have $S_{A_1} \neq S_{A_2}$ via $\mathcal{M}_{l, r, A_1, A_2}$, so $f(w_0, \cdot)$ is well-defined and conflict-free. Strong induction on formula weight $w(\psi)$ proves $\mathcal{M}, w_0 \models \psi$ for every $\psi$ placed into `todo` without circularity (even when $A$ was first inserted into `seen_+`/`seen_-` by a different conditional, since $w(A) = w(\sim A) < w(\psi)$ always holds!).
   - **Completeness $(\Leftarrow)$:** Guided by a true model $\mathcal{M}, w \models \bigwedge \Gamma$, branching strictly on $\mathcal{M}, w \models A$ keeps `seen_+`/`seen_-` consistent with truth at $w$; partitioning `pool` by $\llbracket A_1 \rrbracket_{\mathcal{M}} = \llbracket A_2 \rrbracket_{\mathcal{M}}$ guarantees distinguishability across distinct classes via $D$ and a unique common successor $v_l$ ($f(w, \llbracket A \rrbracket_{\mathcal{M}}) = \{v_l\}$ by `(CEM)`) for every active class $I_l$. Base case $d = -1$ ($D = \emptyset$, covering $m = 0$) works cleanly. **Airtight.**
5. **Positive Vardi-Style DP & Complexity (§4):**
   - `WITNESS(Γ, D)` uses $D$ strictly **positively** (only in Step 4: $(A_1, A_2) \in D \lor (A_2, A_1) \in D$), so $D_{d-1} \subseteq D^*_{d-1}$ implies `WITNESS(Γ, D_{d-1})` can only accept when `WITNESS(Γ, D^*_{d-1})` accepts; by induction on $d$, $D_d \subseteq D^*_d$ for all $d$ (and in particular $(A, A)$ can never enter $D_d$). Completeness follows by guessing $D_d = D^*_d$ at each stage $d = 0, \dots, m - 1$.
   - Polynomial runtime: $m \le |\Sigma|$ stages, $|\Sigma|^2$ pairs per stage; within one call to `WITNESS([A, ~B], D_{d-1})`, total expansion steps $\le 2w(\varphi)$, hence $\sum_w |\mathtt{pool}_w| \le 2w(\varphi)$ and total Step 4 lookups across all tree worlds $\sum_w \binom{|\mathtt{pool}_w|}{2} \le 4w(\varphi)^2 = O(w(\varphi)^2)$, giving polynomial nondeterministic time $O(|\Sigma|^3 \cdot w(\varphi)^2) = O(w(\varphi)^5)$ (with $O(1)$ subformula-ID table lookups).
   - **Non-blocking minor notes:**
     - `PROOF.md` §4 L138 writes $|\varphi|$ for $w(\varphi)$ and says "$O(|\Sigma|^2)$ lookups" in prose before giving the exact $O(|\Sigma|^3 \cdot |\varphi|^2) = O(|\varphi|^5)$ bound (which holds even for repeated-subformula multisets via $\sum_w |\mathtt{pool}_w|^2 \le 4w(\varphi)^2$).
     - `verify.py` L438–442 loops `for w in range(tm.n)` over `tm.root_f.items()` rather than `f_eval(w, S)` across all subsets (harmless because `TreeModel.f_eval` enforces `(CEM)`/`(MP)`/`seriality` by construction and L304–307 verifies `root_f`, and our independent script exhaustively verified all `(w, S)` across all $2^{|W|}$ subsets for $|W| \le 9$); L81–226 contains unused helper functions.
     - `TARGET.md` frontmatter omits optional `vor_url` / `license` keys (though `doi: 10.2168/LMCS-7(1:4)2011`, venue, and `https://lmcs.episciences.org/968/pdf` are recorded in `TARGET.md`, and `CC-BY-ND 2.0` on p. 28 is verified above).

---

## 3. Verifier & Independent Clean-Room Execution

### 3.1 Target Verifier (`verify.py`) — Verbatim Output

Command: `.venv/bin/python -B -W error -u targets/pattinson-1011.3479-ckmpcem-conp/verify.py` (exit code `0`):

```text
OK: 12 known axioms/non-axioms passed for both non-serial and serial CKMPCEM.
  dup_ant_sat_mp        : sat=True  stats=(15, 2, 19, 6)
  dup_ant_sat           : sat=True  stats=(17, 2, 21, 7)
  nested_3              : sat=True  stats=(11, 1, 15, 1)
  nested_3b             : sat=True  stats=(11, 2, 15, 2)
  equiv_via_mp_sat      : sat=True  stats=(13, 2, 15, 2)
OK: 120 random depth-2 non-serial CKMPCEM (sat=108, unsat=12), 0 mismatches.
OK: 25 random depth-3 non-serial CKMPCEM (sat=22, unsat=3), 0 mismatches.
OK: 40 random depth-2 serial CKMPCEM (sat=31, unsat=9), 0 mismatches.
ALL_CHECKS_PASSED
```

### 3.2 Independent Zero-Shared-Code Audit (`/tmp/independent_pattinson_audit.py`) — Verbatim Output

Clean-room implementation from scratch checking: (1) strict external AST audit of `verify.py` (`float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`eval`/`exec`/imports), (2) full hygiene & macro scan on `TARGET.md` and `PROOF.md`, (3) literal one-shot selection-function model builder (`S_A` computed strictly on component worlds without depth sorting) with exhaustive `(CEM)`/`(MP)`/`seriality` verification across **all** $(w, S) \in W \times 2^W$ ($|W| \le 9$) and per-step potential invariant $\Psi \le W(\Gamma) - \text{steps}$, (4) brute-force semantic enumeration over all finite selection-function models of size $|W| \le 2$ on 80 random depth-2 formulas (40 non-serial, 40 serial), and (5) 13 adversarial stress tests (depth-0 base case $m=0$, non-serial vs serial separation, duplicate/negated antecedents, depth-2/3 `RCEA` via `MP+CEM`, non-`ID` separation, repeated multisets, and random strict-subset $D \subseteq D^*$ positive monotonicity checks):

```text
[1] External AST check on verify.py (678 lines): viols=[]
[2] Hygiene & VoR metadata scan:
  TARGET.md: 0 hits -> []
  PROOF.md: 0 hits -> []
  TARGET.md bare status: candidate=True, frontmatter vor_url=False, frontmatter license=False, CC-BY-ND mentioned=False
[3] Brute-force semantic finite-model cross-check (|W| <= 2, 1 atom p, depth 1-2):
  80/80 formulas cross-checked against exhaustive |W|<=2 semantic models (0 completeness bugs; every dp_sat verified by explicit one-shot model).
[4] Adversarial stress tests (deep nesting, duplicate/negated antecedents, subset-D monotonicity, repeated multisets):
  All 13 adversarial stress tests (non-serial + serial + subset-D monotonicity + one-shot models) PASSED!

INDEPENDENT PATTINSON AUDIT COMPLETE
```

---

## 4. Verdict

**`PASS`** — Approved for Gate 3 novelty audit.
