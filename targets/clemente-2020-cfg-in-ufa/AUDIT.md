# Blind Adversarial Audit (`audit-18`): `targets/clemente-2020-cfg-in-ufa`

- **Target:** Exact Complexity of `CFG ⊆ UFA`, `UCFG ⊆ UFA`, `DCFG ⊆ UFA`, and `CFG ⊆ k-AFA` (Clemente *VPT 2020* / `arXiv:2006.05275v2` Fig. 1, Thm. 9, §5 L1692–1707; Balaji–Clemente–Nosan–Shirmohammadi–Worrell *LICS 2023* / `arXiv:2304.14145` Abstract & `introduction.tex` L127–133)
- **Audited Files (Strictly Blind — `notes/` unread across Pass 1 & Pass 2):** `TARGET.md`, `PROOF.md`, `verify.py`, plus primary sources `tools/.arxiv_cache/eprint/2006.05275/main.tex` and `tools/.arxiv_cache/eprint/2304.14145/{camera-ready,introduction,CFGs,discussion}.tex`
- **Pass 1 Verdict:** `FAIL` (2 localized blocking defects `B1`–`B2`, 5 non-blocking polish items `N1`–`N5`; core Theorems 1–2 & Lemmas 1–3 already sound)
- **Pass 2 Final Gate 2 Verdict:** **`PASS`** *(all blocking defects `B1`–`B2` and all `PROOF.md`/`verify.py` polish items `N1`–`N5` verified resolved; `0` blocking defects remain)*

---

## Executive Summary

The proof in `PROOF.md` settles the exact complexity of `CFG ⊆ k-AFA` (for every fixed $k \ge 1$) and in particular Clemente's open problems `DCFG ⊆ UFA`, `UCFG ⊆ UFA`, and `CFG ⊆ UFA` as **$\mathbf{PTIME}$-complete** under deterministic logspace reductions (Theorem 1), with constructive deterministic $\mathbf{PTIME}$ acyclic SLP counterexample witnesses (Theorem 2) and an exact doubly exponential $2^{-2^m}$ analysis of Clemente's ESY13 additive-approximation heuristic (Proposition 3).

After Pass 2 patching, **every lemma, theorem, claim, complexity bound, primary-source match, and executable verification claim in `PROOF.md` and `verify.py` passes full hostile adversarial audit with zero blocking defects.**

---

## 1. Primary-Source Match Audit

Verified verbatim against local cached primary sources (`2006.05275/main.tex` and `2304.14145/{camera-ready,introduction,CFGs,discussion}.tex`; note `2008.04667` was not in local cache, while `2006.05275/main.tex` L170 identifies itself as the VPT 2020 / EPTCS technical report):

- **Clemente (`arXiv:2006.05275v2`, `main.tex`):**
  - **Figure 1** (`L320–343`): `UFA` column has `DFA/UFA/NFA ⊆ UFA` in `PTIME` and `DCFG/UCFG/CFG ⊆ UFA` marked `≤ UUCFL (Th. 9)`. Matches `TARGET.md` and `PROOF.md` (L22 tightened in Pass 2).
  - **Theorem 9 (`thm:CFG:UFA`, `L1087–1103`) & Theorem 10 (`thm:UUCFL:PSPACE`, `L1164–1166`):** Verified theorem numbering (shared `[theorem]` counter across Lemmas 1–3, Thm 4, Lemmas 5–6, Thms 7–10). Theorem 9 reduces `CFG ⊆ UFA` to `UUCFG`; Theorem 10 puts `UUCFG ∈ PSPACE`.
  - **Section 5 (`\section{Discussion}`, `L1692–1707`):** Quotes in `TARGET.md` L27 match `L1699` and `L1706` verbatim; `L1701–1706` explicitly poses using Etessami–Stewart–Yannakakis (ICALP 2013) to approximate $\mu_G(L(A))$ for UFA to put `DCFG ⊆ UFA` in `PTIME`.
  - **Definitions (`L748–780`, `L913–917`):** `CFG` tuple $G = (\Sigma, N, S, R)$ with $R \subseteq N \times (N \cup \Sigma)^*$, `UCFG` (unique derivation tree), and semantic `UFA` (at most one accepting run per word $w \in \Sigma^*$) match `PROOF.md` §1 verbatim.
- **Balaji–Clemente–Nosan–Shirmohammadi–Worrell (*LICS 2023*, `arXiv:2304.14145`):**
  - **Abstract (`camera-ready.tex` L79–82) & `introduction.tex` L127–133:** Explicitly notes that by Clemente Theorems 8 and 9, `NFA ⊆ UCFG` and `CFG ⊆ UFA` (previously `PSPACE`) lie in $\mathbf{coRP}^{\mathbf{PP}}$ via `DegSLP`. Matches `TARGET.md` and `PROOF.md` verbatim.

---

## 2. Hostile Mathematical Proof Audit (`PROOF.md`)

### Lemma 1 (Linear-Time Binarization, L36–43) — **SOUND**
- Preserves $L_{G'}(X) = L_G(X)$ for every $X \in N$ without eliminating $\varepsilon$-rules or unit rules, avoiding quadratic/exponential blowup.
- Handles $L(G) = \emptyset$, $R = \emptyset$, $\varepsilon \in L(G)$, unit cycles ($X \to Y \to X$), self-loops, unreachable/non-productive nonterminals, and arbitrary RHS lengths.
- Fresh terminal wrappers $T_a$ ($\le |\Sigma|$) and per-rule suffix chains $Z_1, \dots, Z_{r-2}$ yield $|N'|, |R'| = O(|G|)$.

### Lemma 2 (Trimming, DAG $\varepsilon$-Elimination, Uniform Entry Bound $\le k$, L45–66) — **SOUND**
- **Trimming:** Every accepting run visits only states in $Q_{\mathrm{trim}}$ (reachable from $I$ and co-reachable from $F$, including length-$0$ runs on $I \cap F$), so $\#_{A_{\mathrm{trim}}}(w) = \#_A(w)$ for all $w \in \Sigma^*$, and non-trim $\varepsilon$-cycles or non-trim exponential ambiguity are cleanly discarded.
- **$\varepsilon$-DAG & $E_\varepsilon$:** Any directed $\varepsilon$-cycle $\gamma$ (length $c \ge 1$, including self-loops) on $p \in Q_{\mathrm{trim}}$ extends via a prefix run $\rho_{\mathrm{pre}}$ ($q_0 \xrightarrow{x} p$) and suffix run $\rho_{\mathrm{suf}}$ ($p \xrightarrow{y} q_f$) to $k+1$ runs $\rho_{\mathrm{pre}} \cdot \gamma^t \cdot \rho_{\mathrm{suf}}$ ($t = 0, \dots, k$) of strictly increasing lengths $L_1 + t c + L_2$ on the single word $xy$ (valid for both $xy = \varepsilon$ and $xy \neq \varepsilon$, with $\Delta$ a set so $M_\tau \in \{0, 1\}^{q_t \times q_t}$). Thus $M_\varepsilon^{q_t} = 0$ and $E_\varepsilon = \sum_{j=0}^{q_t-1} M_\varepsilon^j = (I_{q_t} - M_\varepsilon)^{-1} \in \{0, \dots, k\}^{q_t \times q_t}$.
- **Asymmetric $\varepsilon$-absorption & homomorphism:** Putting $E_\varepsilon$ solely on the left of each letter ($M'_a := E_\varepsilon M_a$) and once on the final vector ($v' := E_\varepsilon v$), with $M'_A(\varepsilon) := I_{q_t}$, avoids double-counting intermediate $\varepsilon$-paths and makes $M'_A : \Sigma^* \to \mathbb{Z}_{\ge 0}^{q_t \times q_t}$ an exact monoid homomorphism with $u^\top M'_A(w) v' = \#_A(w)$ for all $w \in \Sigma^*$ (including $w = \varepsilon$, where $u^\top I_{q_t} E_\varepsilon v$ counts both length-$0$ runs in $I \cap F$ and positive-length $\varepsilon$-paths).
- **Uniform entry bound:** Fixed prefix/suffix injection gives $(M'_A(w))_{p,r} \le \#_A(xwy) \le k$ for all $w \in \Sigma^+$ (and $(I_{q_t})_{p,r} \in \{0, 1\} \subseteq \{0, \dots, k\}$ for $w = \varepsilon$), and $(v')_p \le \#_A(x) \le k$ (including when $p \in I \cap F$ also has positive-length $\varepsilon$-paths to $F$, since run lengths differ).

### Lemma 3 (Kronecker-Tensor Lift $\Psi_k$ and Linear Functional $\ell_k$, L75–96) — **SOUND**
- $\Psi_k(w) = ([1], M'_A(w), \dots, M'_A(w)^{\otimes k}) \in \mathcal{V}_k = \bigoplus_{d=0}^k \mathbb{Q}^{q_t^d \times q_t^d}$ is multiplicative by $(MN)^{\otimes d} = M^{\otimes d} N^{\otimes d}$, with $\Psi_k(\varepsilon) = \mathbf{1}_{\mathcal{V}_k}$.
- Including the $d = 0$ block $[1]$ ensures $\Psi_k(w) \neq 0$ even for dead letters/words with $M'_A(w) = 0$.
- Every entry of $\Psi_k(w)$ lies in $\{0, 1, \dots, k^k\}$, independent of $|w|$.
- $\ell_k(\Psi_k(w)) = \sum_{d=0}^k c_d (u^\top M'_A(w) v')^d = P_k(\#_A(w)) = \prod_{r=1}^k (\#_A(w) - r)$ vanishes iff $\#_A(w) \in \{1, \dots, k\} \iff w \in L(A)$, and equals $(-1)^k k! \neq 0$ when $w \notin L(A)$. The $q_t = 0$ case is handled cleanly in L73.

### Theorem 1 (Worklist Saturation, Bareiss Bit-Length Bound, and $\mathbf{PTIME}$-Hardness, L98–196) — **SOUND**
- **Claims 1 & 2 (Soundness & Exact Span Completeness):**
  - Every stored pair $(B, \mathrm{id}) \in \mathcal{B}_X$ corresponds to an acyclic SLP node referencing strictly earlier indices and satisfies $B = \Psi_k(w_{\mathrm{id}})$ with $w_{\mathrm{id}} \in L_{G'}(X)$.
  - Worklist invariant holds for all rule forms including self-concatenations $X \to YY$ and $Y \to YY$: $(B, \mathrm{id}_B)$ is appended to $\mathcal{B}_Y$ before being pushed onto $Q_{\mathrm{work}}$, and $\operatorname{span}(\mathcal{B}_X)$ grows monotonically.
  - Height induction using multiplicativity of $\Psi_k$ and bilinearity of multiplication in $\mathcal{V}_k$ proves $\operatorname{span}_{\mathbb{Q}}(\mathcal{B}_X^{\mathrm{fin}}) = \operatorname{span}_{\mathbb{Q}}(\mathcal{M}_k(X))$ for arbitrary (including inherently ambiguous) CFGs.
  - Linearity of $\ell_k$ yields $L(G) \subseteq L(A) \iff \forall B \in \mathcal{B}_S^{\mathrm{fin}},\ \ell_k(B) = 0$ (including $L(G) = \emptyset$).
- **Section 3.4 (Bareiss 1968 Bit-Length & Turing-Machine Complexity):**
  - $\mathcal{B}_X$ stores **raw original integer tuples** $\Psi_k(w) \in \{0, \dots, k^k\}^{N_k}$, never reduced echelon combinations, and `TryInsert` runs Bareiss fresh on the raw matrix $H \in \{0, \dots, k^k\}^{(m+1) \times N_k}$ (immediately rejecting if $m = N_k$, so Bareiss runs only when $m + 1 \le N_k$). Zero iterative coefficient blowup across worklist rounds.
  - By Sylvester's determinant identity, Bareiss with row/column pivoting maintains exact $(r+1) \times (r+1)$ minors of raw $H$ at every step with exact integer division. Hadamard's inequality bounds every $s \times s$ minor ($1 \le s \le m + 1 \le N_k$) by $(\sqrt{s} \cdot k^k)^s \le (\sqrt{N_k} \cdot k^k)^s \le (N_k \cdot k^{2k})^{N_k / 2}$, yielding bit-length $B_k = O(N_k (\log(N_k + 1) + k \log(k + 1))) = O(k^2 q_t^{2k} \log(q_t k + 1))$ and total deterministic Turing-machine time $O(|G| N_k^5 B_k^2) = \mathrm{poly}(|G|, q^{O(k)})$ (polynomial for every fixed $k \ge 1$).
- **Section 3.5 (Claim 3 — Binary-Alphabet Logspace `MCVP -> DCFG ⊆ {1}` Reduction):**
  - Topologically ordered circuit ($j, \ell < i$) guarantees acyclicity of `AND` $\varepsilon$-moves.
  - Every nonterminal of $G_C$ has either a single production (`S`, `TRUE`, `AND`), zero productions (`FALSE`), or two productions guarded by disjoint leading terminals `0` vs `1` (`OR`), with no $\varepsilon$-productions. Thus $G_C$ is LL(1) (hence LR(1) / DCFG, and proper) and recognized by the explicit predictive DPDA.
  - Every word in $L(G_C) = 0 \cdot L_{G_C}(X_m)$ starts with `0`, so $L(G_C) \subseteq \{1\} \iff L(G_C) = \emptyset \iff \operatorname{val}(g_m) = 0$. Constructible in $O(\log m)$ space.

### Theorem 2 (Constructive SLP Witness, L24–25, L153) — **SOUND**
- $N_k(q) := \sum_{d=0}^k q^{2d} \le (k+1)\max(1, q)^{2k}$ (with $0^0 = 1$, valid for all $q \ge 0$).
- $|\mathcal{W}| \le |N'| N_k(q)$ (and $\le |N'| \le |N'| N_k(q)$ for $q_t = 0$). Strict index acyclicity implies derivation tree height in $G'$ is $\le |N'| N_k(q)$ and $|w_{\mathrm{id}}| \le 2^{h(\mathrm{id}) - 1} < 2^{|N'| N_k(q)}$.

### Proposition 3 (ESY13 $2^{-2^m}$ Gap, L27–28, L199–208) — **SOUND (AFTER PASS 2 FIX)**
- Acyclic LL(1) DCFG $G_m$ generates $\{a, c\}^{2^m}$; 2-state trim DFA $A = \{a, c\}^* a \{a, c\}^*$ omits $\{c^{2^m}\}$, yielding $1 - \mu_{G_m}(L(A)) = (1 - p)^{2^m}$.
- Pass 2 fix on L207 cleanly resolves Pass 1 Defect B1: states $2^{-2^m}$ for $p = 1/2$, $\Omega(2^m)$ bit precision for any constant $p \in (0, 1)$ bounded away from $0$, and $\min(p, 1-p)^{2^m} \le 2^{-2^m}$ on at least one of $\{a, c\}^* a \{a, c\}^*$ or $\{a, c\}^* c \{a, c\}^*$ for any $A$-independent $p \in (0, 1)$.

---

## 3. Pass 2 Resolution Verification of Pass 1 Defects & Notes

| Item | Pass 1 Finding | Pass 2 Verification |
|---|---|---|
| **B1** (Blocking) | `PROOF.md` L207 falsely claimed $\log_2(1/(1-\mu_{G_m}(L(A)))) = \Omega(2^m)$ for *any polynomial-bit* $p \in (0,1)$ (falsified by $p = 2^{-m}$ giving $\Theta(1)$). | **RESOLVED:** `PROOF.md` L207 replaced with exact constant-$p$ bound plus exact $A$-independent $\min(p,1-p)^{2^m} \le 2^{-2^m}$ bound across $\{a,c\}^*a\{a,c\}^*$ and $\{a,c\}^*c\{a,c\}^*$. |
| **B2** (Blocking) | `verify.py` docstring claimed 3 unimplemented assertions: Hadamard bound in Bareiss, `k=1` failure check in `T3`, and LL(1)/DPDA determinism check in `T5`. | **RESOLVED:** (1) `bareiss_full_row_rank(rows, max_entry=...)` asserts `val*val <= (s * max_entry^2)**s` on every pivot (`s=r+1`) and updated minor (`s=r+2`), invoked with `max_entry=k**k`; (2) `T3` explicitly verifies `k=1` falsely rejects `'0'` (2 paths) on 2-AFA and `k=1` raises / `k=2` falsely rejects `'0'` (3 paths) on 3-AFA; (3) `T5` runs `check_predictive_dpda_and_simulate` (LL(1)/DPDA determinism + $\varepsilon$-DAG acyclicity) and exhaustively matches `dpda_accepts == cfg` on all 511 binary words of len $\le 8$ across all 16 circuits. |
| **N1** | `PROOF.md` L30 Remark understated $k$-ambiguity testing time as $O(q^2|\Sigma|)$ / $O(q^{k+1}|\Sigma|)$ and referenced an unshown on-the-fly check in §3.2. | **RESOLVED:** Updated L30 to $O(q^3 |\Sigma|)$ ($k=1$) and $O(q^{O(k)} |\Sigma|)$ (fixed $k$). |
| **N2** | `PROOF.md` L25 $(k+1)q^{2k}$ failed at $q=0$. | **RESOLVED:** Updated L25 to $(k+1)\max(1, q)^{2k}$ (with $0^0 = 1$). |
| **N3** | `PROOF.md` L164–171 minor $q_t=1$ / $q_t=k=1$ asymptotic edge conventions & $m=N_k$ early reject. | **RESOLVED:** Updated L164–170 with $(k+1)q_t^{3k}$, $\log(q_t k + 1)$, explicit $m = N_k$ early reject, and exact $(\sqrt{s} k^k)^s \le (N_k k^{2k})^{N_k/2}$ Hadamard chain. |
| **N4** | `PROOF.md` L22 phrasing ("entire `UFA` column from `PSPACE`"). | **RESOLVED in `PROOF.md` L22** ("lowering the context-free rows of the `UFA` column... completing the entire `UFA` column in `PTIME`"). *(Trivial residual summary phrasing in `TARGET.md` L38 is non-blocking.)* |
| **N5** | `verify.py` hygiene (`T2` multi-init/useless NTs, dead `used_cols`, `T4` witness membership in $L(G)$, tautological `T6` assert). | **RESOLVED:** Added `T2` sub-test `2d`, removed `used_cols`, added CYK+nullable `cfg_derives_word` check in `T4`, and replaced `T6` check with exact integer matrix-squaring count `C = (M_a + M_c)^{2^m}` across both $A_a$ and $A_c$. |

---

## 4. Mechanical, AST, and Independent Adversarial Test Results (Pass 2)

1. **`verify.py` execution:** `.venv/bin/python -u targets/clemente-2020-cfg-in-ufa/verify.py` — **`EXIT=0`**, all 6 suites (`T1`–`T6`) passed (`ALL CFG <= k-AFA VERIFICATION CHECKS PASSED`).
2. **AST audit of patched `verify.py`:** `0` float literals, `0` `float()` calls, `0` `ast.Div` (`/`) operators (`AST_ZERO_FLOAT_AND_TRUEDIV_OK`).
3. **Independent adversarial checks (in memory, zero scratch files written to target dir):**
   - Pass 1 adversarial suite: 6-AFA with $\varepsilon$-diamond + $I \cap F \neq \emptyset$ + non-trim $\varepsilon$-cycles against naive transition-sequence DFS; trim $\varepsilon$-self-loop ($q_t=1$) and $\varepsilon$-2-cycle ($q_t=2$) rejection; inherently ambiguous CFG (`{a^i b^j c^k : i=j or j=k}`) with unit cycles & useless nonterminals against 2-AFA; dead-letter (`M_b=0`) and empty-alphabet ($\Sigma=\emptyset$) corner cases; exponential-length ($|w| = 2^{20} + 5 = 1{,}048{,}581$) SLP witness evaluated directly on the SLP DAG without expanding $w$.
   - Pass 2 negative tests on new helpers: verified `bareiss_full_row_rank(..., max_entry=1)` rejects entries $> 1$; verified `check_predictive_dpda_and_simulate` rejects both duplicate leading terminals and $\varepsilon$-move cycles; verified `cfg_derives_word` handles nullable prefixes/suffixes, $\varepsilon$, unit cycles, and rejects non-members.

---

## 5. Blocking Defects & Remaining Non-Blocking Notes

- **Blocking Defects:** **None (`0`).**
- **Remaining Non-Blocking Note:** `TARGET.md` L38 retains the minor summary phrasing *"collapsing the entire `UFA` column of Clemente's Figure 1 from `PSPACE` (2020) / `coRP^{PP}` (2023) to deterministic `PTIME`"* (whereas `PROOF.md` L22 now specifies *"lowering the context-free rows of the `UFA` column... completing the entire `UFA` column in `PTIME`"*). Purely cosmetic.

**Final Gate 2 Blind Audit Verdict: `PASS`**
