# Independent Audit Report — `wild-1411.6432-sigma-j-optimum-base` (Pro R1)

- **Auditor:** `@audit-2` (strictly blind Pro R1; read only primary source `tools/.arxiv_cache/eprint/1411.6432.src`, `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/`).
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Blocking defects:** `0`
- **Minor non-blocking nits:** `3` (`N1`–`N3`)
- **Verification command:** `.venv/bin/python -B -W error -u targets/wild-1411.6432-sigma-j-optimum-base/verify.py` (exit `0`, empty stderr, `ALL CHECKS PASS`; zero-float pure-stdlib AST verified).

---

## 1. Audited Artifact & Primary-Source Digests (SHA-256)

| File | SHA-256 | Short |
|---|---|---|
| `targets/wild-1411.6432-sigma-j-optimum-base/TARGET.md` | `306bbf596f7ad0c15c3b0288e7253124ab1ee4c001143e975b5cfaa4c0143fa2` | `306bbf59` |
| `targets/wild-1411.6432-sigma-j-optimum-base/PROOF.md` | `b2ec4abf137296c33801d185bc66343275c3a5e3c1d79c6312121cf45f684d5d` | `b2ec4abf` |
| `targets/wild-1411.6432-sigma-j-optimum-base/verify.py` | `599818d0bdb13e7d7fb25e6fef68d36b573ca91a18c37778ee0480eb7e81e682` | `599818d0` |
| `tools/.arxiv_cache/eprint/1411.6432.src` | `b7ed7eb57da4dc9b59af4b697acc99cc8b5f93c414ddf2874efa59527047f3f6` | `b7ed7eb5` |
| `1411.6432.src` -> `The_joy_of_implications.tex` | `b23fa043d638f9e790abf8dca5ca02ab89c292d1f5aa39e3dab74a9c4eaf6da8` | `b23fa043` |

---

## 2. Primary-Source Statement Fidelity

Verified verbatim against `arXiv:1411.6432v4` (`tools/.arxiv_cache/eprint/1411.6432.src` -> `The_joy_of_implications.tex`):
- **`§2.2.1` (L185–186):** Optimum base defined verbatim as minimizing $s(\Sigma) := |A_1| + \cdots + |A_n| + |B_1| + \cdots + |B_n|$ over $\Sigma' \equiv \Sigma$ (with forward-chaining closure `§2.2` L165–177 and standard closure system $\mathcal{F}_J$ / $T_{1/2}$ axiom in `Expansion 14` L1027–1040).
- **`§4.1.3` (L675):** Verbatim *"According to [W2] each optimum base $\Sigma$ of a modular lattice is of type $\Sigma = \Sigma_J \cup \Sigma_{HW}$ where $\Sigma_J$ is as in Expansion 15..."* (see Nit `N1` on line citation).
- **`Expansion 15` (L1049–1050):** Verbatim $\Sigma_J := \{\{p\} \to \ell\mathrm{cov}(p) : p \in J^*\}$, *"Most prominently, according to 4.1.3 each optimum base of a modular lattice includes $\Sigma_J$"*, and Figure 11 lattice $\mathcal{L}_0$ example.
- **`Open Problem 3` (L1052):** Verbatim *"Determine the class $\mathcal{K}$ lattices $\mathcal{L}$ (among which all modular ones) for which $\Sigma_J$ in Expansion 15 is part of every optimum base of $\mathcal{L}$."*

---

## 3. Line-by-Line Mathematical Audit

### 3.1 Normalization & Lemma 1 (`PROOF.md` L11, L22–45) — **SOUND**
- **Normalization (`L11`):** In any optimum base $\Sigma$ (ignoring the redundant zero-size vacuous rule $\emptyset \to \emptyset$, since $c_J(\emptyset) = \emptyset$ and Wild's Theorem 1 at L189 requires optimum bases to be nonredundant), every rule $(A \to B) \in \Sigma$ satisfies $A \neq \emptyset$, $B \neq \emptyset$, and $A \cap B = \emptyset$ (otherwise replacing $B$ by $B \setminus A$ or dropping $B = \emptyset$ strictly lowers $s(\Sigma)$).
- **Lemma 1(1):** For $p \in J^*$, $p$ has unique lower cover $p_*$ in $\mathcal{L}$, so $\mathcal{J}(p) \setminus \{p\} = \mathcal{J}(p_*) \neq \emptyset$ and $\{p\}$ is not closed. Forward chaining from $\{p\}$ requires at least one rule with premise $\{p\}$ and conclusion $\emptyset \neq B \subseteq \mathcal{J}(p_*)$. Two distinct rules $\{p\} \to B_1, B_2$ merge into $\{p\} \to B_1 \cup B_2$, strictly reducing $s(\Sigma)$ by $1 + |B_1 \cap B_2| \ge 1$; hence uniqueness holds.
- **Lemma 1(2):** Any rule $(A \to C) \in \Sigma$ with $p \in A \subseteq \mathcal{J}(p)$ and $|A| \ge 2$ satisfies $c_J(A) = \mathcal{J}(p)$ and $C \subseteq \mathcal{J}(p_*)$. Merging $A \to C$ into $\{p\} \to B_p \cup C$ preserves soundness ($B_p \cup C \subseteq \mathcal{J}(p_*)$) and completeness ($p \in A \implies C \subseteq c(\Sigma', A)$), while changing $s(\Sigma)$ by $-|A| - |B_p \cap C| \le -2 < 0$, contradicting optimality.
- **Lemma 1(3):** By induction on forward chaining $S_0 = \{p\} \subseteq S_1 \subseteq \cdots$ under $\Sigma$, $S_t \subseteq \{p\} \cup c_J(B_p)$ holds at every step: rules with $A = \{p\}$ add $B_p \subseteq c_J(B_p)$ by (1); rules with $p \in A \subseteq \mathcal{J}(p), |A| \ge 2$ do not exist by (2); rules with $p \notin A \subseteq c_J(B_p)$ add $C \subseteq c_J(A) \subseteq c_J(B_p)$. At stabilization, $\mathcal{J}(p) \subseteq \{p\} \cup c_J(B_p)$, yielding $\mathcal{J}(p_*) \subseteq c_J(B_p) \subseteq \mathcal{J}(p_*)$, i.e., $c_J(B_p) = \mathcal{J}(p_*)$.
- **Lemma 1(4):** Replacing $\{p\} \to B_p$ by $\{p\} \to B'$ (for any $B' \subseteq \mathcal{J}(p_*)$ with $c_J(B') = \mathcal{J}(p_*)$) preserves soundness, and during forward chaining from $B'$ under $\Sigma$, every intermediate set stays inside the closed set $\mathcal{J}(p_*) \not\ni p$, so $\{p\} \to B_p$ never fires; hence $B_p \subseteq \mathcal{J}(p_*) = c(\Sigma \setminus \{\{p\} \to B_p\}, B') \subseteq c(\Sigma', \{p\})$, proving $\Sigma' \equiv \Sigma$. Since $\{p\} \to B_p$ is the unique rule with premise $\{p\}$, $s(\Sigma') - s(\Sigma) = |B'| - |B_p|$ (also when $B' = B_p$).

### 3.2 Theorem 1 (Complete `IFF` Characterization of $\mathcal{K}$, `PROOF.md` L15–20, L47–53) — **SOUND**
- Equivalence of $\bigvee B = p_*$ ($B \subseteq J$) and $c_J(B) = \mathcal{J}(p_*)$ ($B \subseteq \mathcal{J}(p_*)$), and $c_J(\ell\mathrm{cov}(p)) = \mathcal{J}(p_*)$ (via finiteness of $\mathcal{J}(p_*)$), are exact.
- **($\Leftarrow$):** For any optimum base $\Sigma$ and $p \in J^*$, Lemma 1(1, 3, 4) with $B' = \ell\mathrm{cov}(p)$ forces $|B_p| \le |\ell\mathrm{cov}(p)|$, whence uniqueness of the minimum-cardinality generator forces $B_p = \ell\mathrm{cov}(p)$, so $\Sigma_J \subseteq \Sigma$.
- **($\Rightarrow$):** If some $B' \subseteq \mathcal{J}(p_*)$ with $B' \neq \ell\mathrm{cov}(p)$ satisfies $c_J(B') = \mathcal{J}(p_*)$ and $|B'| \le |\ell\mathrm{cov}(p)|$, then any optimum base $\Sigma$ containing $\Sigma_J$ transforms via Lemma 1(4) into an optimum base $\Sigma'$ ($s(\Sigma') \le s(\Sigma)$) with $\{p\} \to \ell\mathrm{cov}(p) \notin \Sigma'$, so $\mathcal{L} \notin \mathcal{K}$.
- Edge cases $|\mathcal{L}| = 1$, Boolean lattices ($J^* = \emptyset$), and distributive lattices ($\ell\mathrm{cov}(p)$ contained in every generator by join-primeness) all hold cleanly.

### 3.3 Proposition 2 (`M_n ⊕ 1` Counterexample to the Modular-Lattice Claim, `PROOF.md` L56–76) — **SOUND**
- **Modularity of $\mathcal{L}_n = M_n \oplus \mathbf{1}$ ($n \ge 3$):** Contains no $N_5$ sublattice (the only incomparable elements are $a_1, \dots, a_n$, all sharing meet $0$ and join $m$, while $0, m, p$ are comparable to every element); hence modular by Birkhoff's criterion.
- **Join-irreducibles & $\Sigma_J$:** $J(\mathcal{L}_n) = \{a_1, \dots, a_n, p\}$, $J^*(\mathcal{L}_n) = \{p\}$, $p_* = m$, $\ell\mathrm{cov}(p) = \{a_1, \dots, a_n\}$, $\Sigma_J = \{\{p\} \to \{a_1, \dots, a_n\}\}$.
- **Exact size gap $n - 2 \ge 1$:** For any optimum base $\Sigma^*$, Lemma 1(1–4) forces $|B_p| = 2$ (since $\{a_1, a_2\}$ generates $m$ while singletons are closed), so substituting $\ell\mathrm{cov}(p)$ gives $s_{\Sigma_J} \le s_{\mathrm{opt}} + (n - 2)$. Conversely, any minimum-size base $\Sigma$ containing $\Sigma_J$ has $\{p\} \to \{a_1, \dots, a_n\}$ as its unique $\{p\}$-premise rule (any second rule $\{p\} \to B_2$ would be redundant), and replacing it by $\{p\} \to \{a_1, a_2\}$ (same argument as Lemma 1(4), see Nit `N2`) gives a valid base of size $s_{\Sigma_J} - (n - 2) \ge s_{\mathrm{opt}}$. Thus $s_{\Sigma_J} - s_{\mathrm{opt}} = n - 2$.
- **Explicit $M_3 \oplus \mathbf{1}$ witness:** $\Sigma' = \{\{p\} \to \{a_1, a_2\},\, \{a_1, a_2\} \to \{a_3\},\, \{a_1, a_3\} \to \{a_2\},\, \{a_2, a_3\} \to \{a_1\}\}$ has $s(\Sigma') = 12$ ($|\Sigma'| = 4$), whereas every base containing $\Sigma_J$ has $s(\Sigma) \ge 13$. Also confirms Wild's Fig. 11 remark and cardinality-minimum non-forcing remark.

---

## 4. Computational Verification & Clean-Room Checks

1. **Author's `verify.py`:**
   - AST inspection: `3927` nodes, stdlib-only (`itertools`), `0` floats, `0` divisions, `0` `**`, `0` `%`, `45` assertions, trailing newlines confirmed on `TARGET.md`, `PROOF.md`, and `verify.py`.
   - Execution: `.venv/bin/python -B -W error -u targets/wild-1411.6432-sigma-j-optimum-base/verify.py` -> exit `0`, empty stderr, Check 1 PASS (`M_3+1` raw+pruned `s*=12 < 13`, `M_4+1` `21 < 23`), Check 2 PASS (`L_0`, `N_5`, `N_5+1`, 5-gen `L_red`), Check 3 PASS (all `17` $|J|=3$ lattices raw=pruned=Thm 1; `301` $|J|=4$ lattices including all `10` not-in-$\mathcal{K}$ and all `291` $|\mathcal{L}| \le 8$ in-$\mathcal{K}$), `ALL CHECKS PASS`.
2. **Independent clean-room verification (beyond `verify.py`):**
   - Verified modularity and exact base-size gap $s_{\Sigma_J} - s_{\mathrm{opt}} = n - 2$ directly on $M_n \oplus \mathbf{1}$ for $n = 3, 4, 5$ ($s^* = 12, 21, 33$ vs. $s_{\Sigma_J} = 13, 23, 36$).
   - Performed completely unrestricted subset search over all valid non-trivial implications on $M_3 \oplus \mathbf{1}$ (without assuming unique-rule-per-premise or any Lemma 1 pruning): confirmed $s^* = 12$ with exactly `3` optimum bases, all omitting $\Sigma_J = \{\{p\} \to \{a_1, a_2, a_3\}\}$.

---

## 5. Minor Non-Blocking Nits

- **`N1` (`TARGET.md` L4, L16 & `PROOF.md` L3, L58 — line-number citations to `The_joy_of_implications.tex`):** Both cite `§4.1.3 (L682)` and `Expansion 15 (L1051)`; in `The_joy_of_implications.tex`, the `§4.1.3` quote is on **L675** (L682 is blank) and the `Expansion 15` quote is on **L1050** (L1051 is blank). `§2.2.1` (L185–186) and `Open Problem 3` (L1052) are exact.
- **`N2` (`PROOF.md` L72 — Lemma 1(4) applied to a $\Sigma_J$-constrained base):** Lemma 1 is stated for globally optimum bases, whereas L72 invokes Lemma 1(4) on a base containing $\Sigma_J$. Non-blocking: Lemma 1(4)'s proof at L44 requires only that $\{p\} \to B_p$ is the unique $\{p\}$-premise rule of the base (automatic for any minimum-size base containing $\Sigma_J$, since any second $\{p\}$-premise rule is redundant).
- **`N3` (`verify.py` L109–132 & scope):** Unused helper `all_candidate_rules`, and Check 3 tests `301`/`1013` $|J| = 4$ lattices with Lemma 1 pruning (unrestricted search on $M_3 \oplus \mathbf{1}$ and $M_n \oplus \mathbf{1}$ for $n = 3, 4, 5$ confirmed in our clean-room run).

---

## 6. Gate 3 Novelty Verification Caveats (For Watcher)

1. **Check `[W2]` (Wild 2000, *Quaest. Math.* 23:153–161), `[AN1]` (Adaricheva & Nation, *DAM* 2014, Sec. 4 on binary parts of standard closure spaces — explicitly cross-referenced to Open Problem 3 at `The_joy_of_implications.tex` L660!), and published `TCS 658` (2017):** Verify whether `[AN1]` Sec. 4 or any `2016–2026` FCA / Horn-base / lattice paper (Wild, Adaricheva, Nation, Bertet, Caspard, Monjardet, Ganter, Obiedkov, Boros, Cepek, Kucera, Santocanale, Wehrung) already gave the exact characterization of $\mathcal{K}$ (Open Problem 3) or noted the $M_3 \oplus \mathbf{1}$ counterexample to Wild's modular-lattice claim.
2. **Confirm `TCS 658` (2017) matches `arXiv:1411.6432v4`:** Check whether `doi:10.1016/j.tcs.2016.03.018` left `§4.1.3` / `Expansion 15` / `Open Problem 3` unchanged from `v4` (`2016-05-26`).
