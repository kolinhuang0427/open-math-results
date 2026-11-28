# Independent Check Receipt: `targets/lautemann-1998-reg-qgunfo`

- **Checker**: `check-2`
- **Timestamp (UTC)**: `2026-11-28T21:40:39Z`
- **Verdict**: **PASS** (primary-source fidelity, mathematical soundness, exact-arithmetic checks, and Gate 2 novelty check `#410` all passed)

## 1. Primary Source & Fidelity Check

- **Primary source verified**: `tools/.arxiv_cache/eprint/cs_9809114v1/a.tex` (also `tools/.arxiv_cache/eprint/cs_9809114/a.tex`), Lautemann, McKenzie, Schwentick, & Vollmer, *The descriptive complexity approach to LOGCFL* (`arXiv:cs/9809114v1`, Section 5, ll. 1869–1873).
- **Verbatim open problem**:
  > *"In the world without BIT, given the aperiodic transducer characterization of FO-translations, can we prove $\mathsf{REG}\setminus(\mathsf{REG}\cap\mathcal{Q}_G^{\mathrm{un}}\mathrm{FO})\neq\emptyset$ as easily as Lemma 13 implies $\mathsf{CFL}\setminus\mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}\neq\emptyset$?"*
- **Scope, quantifiers, and hypotheses**:
  - `a.tex` L332 defines $\mathsf{REG}$ and $\mathsf{CFL}$ as the regular and $\epsilon$-free context-free languages, respectively.
  - `a.tex` L415–437 and L495–515 define groupoidal quantifiers $Q_L$, $\mathcal{W}(S,G)$, and $\mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}$ (unary first-order sentences with $Q_G$ quantifiers, no $\mathrm{BIT}$ predicate, over ordered input strings $w \in \Sigma^+$ with $<, =, \min, \max$).
  - `a.tex` L1835 ("Here $G$ stands for any fixed groupoid") and Theorem 14 (`thm:nogo`, L1375: "Any finite groupoid $G$ verifies $\mathcal{Q}_G^{\mathrm{un}}\mathrm{FO} \subsetneq \mathsf{CFL}$") establish the exact quantifier: for every fixed finite nonempty groupoid $G$.
  - `TARGET.md` reproduces the exact Section 5 quote without scope narrowing, truncation, or quantifier drift.
  - `PROOF.md` proves $\mathsf{REG} \setminus (\mathsf{REG} \cap \mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}) \neq \emptyset$ (and in fact $\notin \mathcal{BC}(\mathcal{Q}_G^{\mathrm{un}}\mathrm{FO})$) unconditionally for **every** fixed finite nonempty groupoid $G$ over $\{a\}^+$, matching the full primary-source generality.

## 2. Mathematical Soundness Review (`PROOF.md`)

- **Lemma 1 (Unary FO-translation normal form)**: On $a^n$ with $n \ge 2c + 1$ ($c = 2^{k+3}$, where $k$ is the FO quantifier rank), $FO[<,=,\min,\max]$ types stabilize at positions $> c$ and $\le n - c$ (`a.tex` Lemma `lem:concat` / Theorem `FO<->NFA`), forcing every $Q$-free unary FO-translation to output $u g^{n-2c} v$ for fixed $u, v \in G^c$ and $g \in G$. Exact base-case formulas handle $n \le 2c$. Checked sound.
- **Lemma 2 ($\mathcal{P}_D$ closure)**: $\mathcal{P}_D$ (sets ultimately periodic with period $D$ from some $N \ge 1$) is closed under finite sets, Boolean operations, intersection with $\mathbb{N}_{\ge 1}$, and Minkowski sum $X + Y$ with threshold $N_X + N_Y + D$. Checked sound (the threshold argument handles both small $x$ + periodic $y$ and periodic $x$ + small $y$ symmetrically using residues mod $D$ inside $[N_X + N_Y, N_X + N_Y + D - 1]$).
- **Step 3 (Exact parse-tree decomposition via $D_G$)**: Defining $D_G$ as the lcm of the ultimate periods of all prefix/suffix/middle reachability sets $R_a(g)$, $W_L(g;b_0,b)$, $W_R(g;b_0,b)$ (which are ultimately periodic by 1-letter CFG / Parikh / regular pumping, or bounded-state transducers in `W_L`/`W_R`), the recurrences for $L(i,b)$, $R'(j,b)$, and $M(i,j,b)$ accurately partition all binary parse trees by the position of the root split relative to the boundary segments $u, v$ of length $c$. Induction on quantifier nesting depth shows every $\mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}$ unary formula is ultimately periodic with period dividing $D_G$.
- **Step 4 (Separation)**: Setting $p = D_G + 1 \ge 2$, $A_p = \{a^{kp} : k \ge 1\} \in \mathsf{REG}$ has period $p$ coprime to $D_G$ (actually $p \nmid D_G$ since $p = D_G + 1 \ge 2$ and $D_G \ge 1$), so membership of $a^n$ in $A_p$ cannot be constant mod $D_G$ for large $n$. Thus $A_p \in \mathsf{REG} \setminus \mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}$ (and outside its Boolean closure). Checked sound.

## 3. Verification Execution

1. **Author's `verify.py`** (`.venv/bin/python -u targets/lautemann-1998-reg-qgunfo/verify.py`, exit code `0`):
   ```
   PASS: periodicity closure, unary FO normal form, all 16 size-2 groupoids, and size-3/4 groupoid recurrences verified.
   ```

2. **Independent exact-arithmetic script** (`targets/lautemann-1998-reg-qgunfo/notes/indep_check_check-2.py`, zero floating point, `.venv/bin/python -u targets/lautemann-1998-reg-qgunfo/notes/indep_check_check-2.py`, exit code `0`):
   ```
   [OK] Lemma 1 FO[<,=,min,max] unary translation collapse verified
   [OK] Lemma 2 P_D closure (Minkowski sum + Boolean ops) verified
   [OK] Step 3 exact parse-tree decomposition verified against Catalan DP across all 16 size-2 + 4 size-3/4 groupoids
   INDEP_CHECK PASS
   ```

## 4. Gate 2 Status

- **PASS** (`#410` by `@watch-5`): `targets/lautemann-1998-reg-qgunfo/notes/novelty-gate2.md` confirms 1998–2026 novelty clear across 54 S2 citers, `isitsolved`, `arXiv`, `ECCC`, `GH`, `Zenodo`, `Crossref`, and web, and `verify.py` PASS.
