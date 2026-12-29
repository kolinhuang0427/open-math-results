# Blind Adversarial Audit: `cadoli-cs0207072-fo-nat-mc`

- **R2 Verdict:** **`PASS`** *(all 3 R1 blocking defects B1–B3 and all 10 nits N1–N10 resolved in `#1704`; verified below; only 3 tiny harmless exposition observations noted, none blocking).*
- **R1 Verdict (historical, pre-rework):** `FAIL` *(see §§1–6 below).*
- **Auditor:** `n2-audit-14` (blind audit; `notes/check-2.md` and `notes/novelty-g2-watch-1.md` were **not** read).
- **Date (UTC):** `2026-12-29`
- **Target:** `targets/cadoli-cs0207072-fo-nat-mc/` (`arXiv:cs/0207072v1`, 20 Jul 2002; 24.4 yr).
- **Files modified by auditor:** Only this file (`AUDIT.md`). `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/` were not modified by the auditor.

---

## R2 Delta Audit (`#1704`, 2026-12-29 UTC)

- **R2 Verdict:** **`PASS`** (written proof, internally audited, with exact pure-integer finite-instance verification; not mechanized in a proof assistant and not external peer review; full Gate 3 novelty / *ACM TOCL* 2005 VoR check remains separate).

### R2 SHA-256 Hashes (verified against `TARGET.md` L33–34)

| File | Lines | SHA-256 |
|---|---:|---|
| `targets/cadoli-cs0207072-fo-nat-mc/TARGET.md` | 44 | `b791f1bbbaaae678ef0335be5ff9bfc642893f273db1baa4f10994ce548fe093` |
| `targets/cadoli-cs0207072-fo-nat-mc/PROOF.md` | 262 | `e162ee329d105f05c9631f24dd0aed5e172189f2556519a520caf76892e1a448` |
| `targets/cadoli-cs0207072-fo-nat-mc/verify.py` | 1721 | `3f67df54f443690c4680d869decf849357f22a2eea9542b23298955d62dec205` |
| `tools/.arxiv_cache/pdf/cs_0207072v1.pdf` | 39 pp. | `ae21b9c930543301f0ff35b14b2e5f411b7a4aca46c38e6c11fc31a7169717b6` |

*(R1 `AUDIT.md` SHA-256 `600d545216ee743fb345a0c05b836f75a357fad5bac33cf50bf7e7dd4f3da5bd` was preserved untouched by the rework author prior to this R2 update; `PROOF.md` and `verify.py` line counts and hashes match `TARGET.md` exactly.)*

### R2 Verification of B1–B3 & N1–N10

- **B1 — RESOLVED (`PROOF.md` L99–111, L126, L214):** Input-block width $b(m) := \max(p(m), \lceil \log_2(m+1) \rceil) + 1$ ($p(m) \ge 1$, well-defined at $m = 0$) is cleanly decoupled from tableau exponent $q(m) \ge b(m) + 3$ (so $q - b - 2 \ge 1$ and $b - p \ge 1$). Every block of length $2^{b(m)}$ leaves a trailing $\sqcup$ terminator ($2^{b(m)} \ge \max(2^{p(m)+1}, 2(m+1))$). Compaction to $x \# y_1 \# y_2$ takes $O(2^{2b(m)})$ single-tape steps plus $O(2^{2p_1(m)})$ simulation steps, all bounded by $2^{q(m)} - 1$ for a polynomial $q(m)$ (since $b(m) \le p(m) + m + 1$), and $0^{q-b-2} 00 \cdot \mathrm{bin}_b(i) = \mathrm{bin}_q(i)$ matches L214.
- **B2 — RESOLVED (`PROOF.md` L228–244):** Replaced the false `Lemma B analog` `iff` with two self-contained, verified inductive proofs on $j = 1, \dots, n - 1$: **Claim A** ($\nu(u_0) = 1, \nu \models X_n \land v \implies (\nu \models T''_j \iff \nu(u) = 0)$) and **Claim B** ($\rho$ on $(X_{j+1}..X_{n+1}, v, u_0)$ with $\rho(u_0) = 1, \rho \not\models X_n \land v$: (i) existence of a model extending $\rho$, and (ii) every such model satisfies $\nu(u) = 1 - F_j(\rho[X_{j+1}..X_{n+1}])$). The $j = n - 1$ existential corollary (L241) and the combination with unconditional $\phi_g$ in $T''_n$ (L243) are both airtight.
- **B3 — RESOLVED (`PROOF.md` L201–215):** Replaced the two-call Savitch recursion with the single-call multiplexed recursion $\mathrm{Reach}(e_1, e_2, 2^d) \equiv \exists c_{\mathrm{mid},d}\,\forall b_d\,\mathrm{Reach}(\mathrm{mux}(b_d, e_1, c_{\mathrm{mid},d}), \mathrm{mux}(b_d, c_{\mathrm{mid},d}, e_2), 2^{d-1})$ (neither endpoint duplicated; $O(s)$ per bit; $t = 1$ oracle atom). Normalized $M_0$ to a unique self-looping $c_{\mathrm{acc}}$ with $c \ge 1, s \ge 1$ ($cs \ge 1$) and fixed $2s$-bit query-tape slice oracle $\widetilde{O} \in \Sigma_2^{\mathrm{EXP}}$. Appended the dummy existential block $X_1$ at the **innermost** position ($n = 2cs \ge 2$ even, $X_{2r} = \{b_r\}$, $X_{2r+1} = c_{\mathrm{mid},r}$).
- **N1–N10 — ALL RESOLVED:**
  - **N1:** `PROOF.md` L24–29 & `TARGET.md` L13 now correctly define $\Sigma_d^{\mathrm{EXP}} = \mathrm{NEXP}^{\Sigma_{d-1}^P}$ and $\Delta_d^{\mathrm{EXP}} = \mathrm{EXP}^{\Sigma_{d-1}^P}$, match p. 31's "Weak EXP Hierarchy", contrast with Hemachandra's strong hierarchy, and drop unproven strictness over $\mathrm{NEXP}^{\mathrm{NP}[\mathrm{poly}]}$.
  - **N2:** `PROOF.md` L21, L250, `TARGET.md` L17, and `verify.py` L356–400 use `CIRC(u; u; y)` (and `CIRC(\top; u; y)`), put `"u"` in `c_list`, and confirm `CIRC(a \lor u; u; a)` is identical under both semantics.
  - **N3:** `PROOF.md` L31 gives the complete 3-step cyclic justification for $P^{\Sigma_2^{\mathrm{EXP}}}_{\parallel} = \Delta_3^{\mathrm{EXP}}[O(\log N)]$.
  - **N4–N9:** All wording, missing Lemma 2 hypothesis (`q` omits `u_0, w, \mathcal{Ab}`), edge cases ($m = 0, p(m) \ge 1, N \ge 2$, uniform padding of $A', A^*, A''$), $L_1 \times L_2$ vs. $L_1 \cap L_2$, comma-separated block items, $s(|x|)$ covering query tape, twice-per-bit substitution, and $\mathit{ab}_n \to \mathit{ab}$ are cleanly fixed.
  - **N10:** `verify.py` inspected (`imports == {'ast'}`, dead code removed, valid `memo` keying with fresh dicts and distinct block IDs per block, full $2^{12} = 4096$ `f`-table uniqueness, floating 1-ary function-symbol test `fn_H=8`, 5-state TM label + `480` single-entry corruptions, full $2^{16} = 65536$ $q = 1$ `Valid` uniqueness with sound pre-filter, B1 decoupled-layout check, `n = 4` depth-5 $T''_4$ across 12 cases, buggy guarded $\phi_g$ check `phig_bug=1`, single-call multiplexed Savitch AST sizes `22, 71` and BFS match `32`). `§7 Scope and Non-Claims` added to `PROOF.md` and mirrored in `TARGET.md`.

### R2 Official `verify.py` Run (exit code `0`, matches `TARGET.md` L37–44 verbatim)

```text
AST_AUDIT_OK nodes=13520
PROSE_TYPO_COUNTEREXAMPLE_OK
THEOREM_A_SIGMA3_PI3_OK blocks=3 nu=4 flips_rejected=12 all_4096_unique=1 fn_H=8 B2_true=1 B2_false=3
THEOREM_B_K0_OK r1_all_16_tt=16 ex_true=7 r2_cases=42 true=21 false=21 succ_q=1,2,3 tm_ok=8 corrupt_rej=480 q1_valid_65536=1
ORACLE_GATES_AND_D2_OK l1=16 l2=32 d2=64
THEOREM_C_K2_WAGNER_OK wagner_t2=64 wagner_t3=64 btop_vecs=5
THEOREM_C_UNBOUNDED_K_OK n1_cases=16 n2_cases=16 n4_cases=12 phig_bug=1 mux_sz=22,71 savitch=32
ALL_CHECKS_PASSED
```

### Tiny Harmless Residual Observations (Non-Blocking)
1. `PROOF.md` L111: when shifting $y_1$ (resp. $y_2$) left across blanks, $R$ marks copied bits with a scratch symbol `*` (rather than $\sqcup$) until hitting the first trailing $\sqcup$ so the end of $y_1$ stays distinct from the gap to $y_2$ (standard single-tape compaction; still $O(2^{2b(m)})$ steps).
2. `PROOF.md` L204/L207: checking the query-tape transition against a work-head-stored state takes $O(s^2)$ (or $O(s)$ if the control state and scanned work symbol are also stored globally in $O(1)$ bits of the configuration); either way total unfolded formula size is $\mathrm{poly}(s) = \mathrm{poly}(|x|)$.
3. `PROOF.md` L170: *"Since $u_0$ and $g$ are fixed in $B'_O$"* — $q$ is likewise fixed by L163 (since $q$ does not mention $w$); and in L31(iii) early-halting prefixes $b_{<i}$ can be checked alongside leaf prefixes $b \in \{0,1\}^k$ in $\mathrm{EXP} \subseteq \Sigma_2^{\mathrm{EXP}}$.

---

## R1 Blind Audit Record (Historical, Pre-Rework)

---

## 1. SHA-256 Hashes

| File | Lines | SHA-256 |
|---|---:|---|
| `targets/cadoli-cs0207072-fo-nat-mc/TARGET.md` | 40 | `be7ffc6c4d1762ff93097bf655b8049ef8f3974699fb76fe46055043ef8805e3` |
| `targets/cadoli-cs0207072-fo-nat-mc/PROOF.md` | 224 | `dd6f17fd8792019c8ecf28c88ad4082ad51a5e4bf04f9e2bd03c6c0a94ebbec6` |
| `targets/cadoli-cs0207072-fo-nat-mc/verify.py` | 1286 | `3cb154b2ea2b1e01c653c1ff9ca9211a4fb649e5fcbc714fe89d37be1a8d6766` |
| `tools/.arxiv_cache/pdf/cs_0207072v1.pdf` | 39 pp. | `ae21b9c930543301f0ff35b14b2e5f411b7a4aca46c38e6c11fc31a7169717b6` |

*(The `PROOF.md` and `verify.py` hashes and line counts match `TARGET.md` lines 29–30.)*

---

## 2. Verbatim Source Verification

Checked directly against `tools/.arxiv_cache/pdf/cs_0207072v1.pdf` (Marco Cadoli, Thomas Eiter, and Georg Gottlob, *"Complexity of Nested Circumscription and Nested Abnormality Theories"*, `arXiv:cs/0207072v1 [cs.AI]`, 20 Jul 2002; note arXiv's LaTeX rebuild stamps `14th June 2018` below the authors):

1. **Open problem quote (Section 6.3, p. 32, after Theorem 6.7):**
   > *"However, in the general case, the complexity can be seen to increase beyond NEXP; we leave a detailed investigation of this for further work."*
   **Verified verbatim** against p. 32 (follows: *"model checking for first-order NATs is also PSPACE-complete, if the arities of abnormality predicates used do not exceed the arities of the other predicates and the functions by a constant factor..."*).
2. **Source erratum (i) — Section 2, p. 5:** The prose literally writes *"As usual, $M <_{P;Z} M'$ stands for $M \le_{P;Z} M' \land M \neq M'$,"* contradicting eq. (1) on the same page, $((\phi[P'; Z'] \land P' \le P) \to P \le P')$, which requires $P' \subsetneq P$. **Confirmed** *(but see N2 below for the wrong counterexample cited in `PROOF.md`).*
3. **Source erratum (ii) — Section 4.2, p. 16 (Theorem 4.11):** The paper literally writes $\phi_g := (X_n \land v) \to \bigwedge_{j=1}^l (\mathit{ab}_{n+1,j} \leftrightarrow \neg \mathit{ab}'_{n+1,j})$. With that guard, a competitor satisfying $\neg(X_n \land v)$ can set $\mathit{ab}_{n+1,j} = \mathit{ab}'_{n+1,j} = 0$ and falsely refute a valid witness $M^*$ (independently confirmed in clean room on $\Phi = \exists x_3 \forall x_2 \exists x_1\,(x_3)$ at $n = 2$: guarded $\phi_g$ gives $0$, unconditional $\phi_g$ gives $1$). **Confirmed.** *(Note also a benign polarity slip in the paper on p. 16 line 4 vs. its correct claim on p. 17 line 7; `PROOF.md` uses the correct p. 17 polarity.)*
4. **Source Section 6.3, p. 31 ("Weak EXP Hierarchy"):** The paper lists $\mathrm{EXP}, \mathrm{NEXP}, \mathrm{NEXP}^{\mathrm{NP}}, \mathrm{NEXP}^{\Sigma_2^P}, \dots$ and states inference for $L_{\mathrm{CIRC}}$ of nesting depth $\le k$ is $\mathrm{co\text{-}NEXP}^{\Sigma_k^P}$-complete. **See N1 below** — `PROOF.md` mischaracterizes this as distinct from its $\Sigma_d^{\mathrm{EXP}}$.

---

## 3. Blocking Defects

### B1 (Critical) — Impossible single-tape TM runtime bound on the 4-block layout in Theorem B (inherited by Theorem C via $\theta_O$)
- **Location:** `PROOF.md` lines 97–99, 114 (and invoked at line 139 for Theorem C).
- **Defect:** Lines 97–99 set $q(m) := q_0(m) + 2$ with $q_0(m) \ge \max(p(m), \lceil \log_2 m \rceil)$ polynomial, place $x$ in block `00` (offset $0$), $y_1$ in block `01` (offset $2^{q_0}$), and $y_2$ in block `10` (offset $2 \cdot 2^{q_0}$), and assert that choosing $q_0$ large enough yields a deterministic **single-tape** TM $R = (Q, \Gamma, \delta)$ halting in at most $2^{q(m)} - 1 = 4 \cdot 2^{q_0(m)} - 1$ steps on this layout. Line 114 hardcodes these `00`/`01`/`10` offsets directly into `Valid`.
- **Why this fails:** The same parameter $q_0(m)$ governs both the block separation ($2^{q_0}$) and the total step budget ($4 \cdot 2^{q_0} - 1$). Increasing $q_0$ proportionally widens the blank gaps between $x$, $y_1$, and $y_2$, so copying $x$ (length $m$) or $y_1$ (length $2^p$) across a gap takes $\Omega(m \cdot 2^{q_0})$ or $\Omega(2^{p + q_0})$ single-tape steps — strictly exceeding $4 \cdot 2^{q_0} - 1$ for all large $m$, regardless of which polynomial $q_0(m)$ is chosen. Formally, by Hennie crossing sequences:
  1. *Cannot compare $y_1$ and $y_2$:* Let $R_0(x, y_1, y_2) := [y_1 = y_2]$ with any non-constant polynomial $p(m) \ge 1$ (e.g., $p(m) = m$). For $z \in \{0,1\}^{2^{p-1}}$, set $y_z := z\,0^{2^{p-1}}$. Let $I := \{2^{q_0} + 2^{p-1}, \dots, 2 \cdot 2^{q_0}\}$ be the cell boundaries (boundary $b$ lies between cells $b-1$ and $b$) separating the first half of $y_1$ from all of $y_2$; then $2^{q_0 - 1} < 2^{q_0} - 2^{p-1} + 1 = |I| \le 2^{q_0}$. On $(0^m, y_z, y_z)$, any run of $\le 4 \cdot 2^{q_0} - 1 < 8|I|$ steps crosses some $b_z \in I$ at most $7$ times, giving a crossing sequence $\sigma_z$ with $|\sigma_z| \le 7$. There are at most $|I| \cdot \sum_{k=0}^7 |Q|^k \le 2^{q_0}(|Q|+1)^7$ pairs $(b, \sigma)$. For all $m$ with $2^{p(m)-1} > q_0(m) + 7\log_2(|Q|+1)$, pigeonhole gives $z \neq z'$ with $(b_z, \sigma_z) = (b_{z'}, \sigma_{z'})$; splicing the computation on $(0^m, y_z, y_z)$ to the left of $b_z$ with $(0^m, y_{z'}, y_{z'})$ to the right of $b_z$ makes $R$ halt in $s_{\mathrm{acc}}$ on $(0^m, y_z, y_{z'})$, contradiction.
  2. *Cannot even compare $x$ with a prefix of $y_1$:* Let $R_0(x, y_1, y_2) := [y_1[0..m-1] = x]$ (with $2^p \ge m$). On $I' := \{m, \dots, 2^{q_0}\}$ (for $m \le 2^{q_0 - 1}$, $|I'| > 2^{q_0 - 1}$), every accepting run on $(x, x\,0^{2^p - m}, 0^{2^p})$ of $\le 4 \cdot 2^{q_0} - 1 < 8|I'|$ steps crosses $> \frac{1}{3}|I'|$ boundaries in $I'$ at most $11$ times (since $12 \cdot \frac{2}{3}|I'| = 8|I'|$). Averaging over $x \in \{0,1\}^m$ yields a single $b^* \in I'$ with $|\sigma_x(b^*)| \le 11$ for $> \frac{1}{3} 2^m$ strings $x$. Once $\frac{1}{3} 2^m > (|Q|+1)^{11}$, two distinct $x \neq x'$ share $(b^*, \sigma)$, so $R$ accepts $(x, x'\,0^{2^p - m}, 0^{2^p})$, contradiction.
  Thus `PROOF.md` cannot transform a standard $\Sigma_2^{\mathrm{EXP}}$ verifier into a single-tape TM meeting the claimed $4 \cdot 2^{q_0(m)} - 1$ bound on the 4-block layout. (Note: `T_0` itself in lines 120–133 is completely valid; only the TM layout/runtime parameter tying fails.)
- **Minimal fix:** Decouple the input-block width from the tableau exponent. Set $b(m) := \max(p(m), \lceil \log_2(m+1) \rceil) + 1$ (which also resolves $m = 0$ and leaves a $\sqcup$ terminator in every block), and choose $q(m) \ge b(m) + 2$ independently as a polynomial large enough that $2^{q(m)} - 1$ covers both the $O(2^{2b(m)})$ single-tape compaction of $(x, y_1, y_2)$ and the $2^{\mathrm{poly}(m)}$ single-tape runtime of $R$. Place $x, y_1, y_2$ at offsets `0^{q-b-2} 00 ...`, `0^{q-b-2} 01 0^{b-p}\bar{r}`, `0^{q-b-2} 10 0^{b-p}\bar{r}` with all remaining cells in $\{0,1\}^q$ set to $\sqcup$ (or use separate time/space exponents $q_t > q_s$).

### B2 (Critical) — False `Lemma B analog` equivalence in Section 5.4
- **Location:** `PROOF.md` lines 211–212.
- **Defect:** Line 211 claims: *"Therefore, for any $M'$ with $M' \models \phi_{u,n} \land \neg \mathit{ab}$ (hence $M'(u) = 1$) and $M' \not\models X_n \land v$, we have $M' \models T''_{n-1} \iff \exists X_{n-1} \cdots \exists X_1\,\psi(X, O(q(X)))[M'[X_n, X_{n+1}]]$ is false."* (It also omits $M'(u_0) = 1$.) The `$\Leftarrow$` direction is **false** for an arbitrary $M'$ — inheriting an imprecision from `cs/0207072v1` Lemma B (p. 17) and adding a second failure mode from the floating oracle atoms $W$:
  1. *Counterexample at $n = 2$ (from $W$):* Let $\Phi = \exists x_3 \forall x_2 \exists x_1\,\bot$, $O \equiv 1$, $t = 1$, $q_1 = x_1$. Take $M'$ with $M'(u) = M'(u_0) = 1$ and $M'(x_1) = M'(x_2) = M'(x_3) = M'(v) = M'(w_1) = 0$. Then $M' \models \phi_{u,2} \land \neg \mathit{ab}$, $M' \not\models x_2 \land v$, and $\exists x_1\,\bot$ is false, yet $M' \not\models T''_1$ because $B'_O$ forces $w_1 = O(0) = 1$.
  2. *Counterexample at $n = 4$ (even when $M'[W] = O(q(M'[X]))$):* Let $\Phi = \exists x_5 \forall x_4 \exists x_3 \forall x_2 \exists x_1\,(x_2)$. Here $\exists x_3 \forall x_2 \exists x_1\,(x_2)$ is false. Take $M'$ with $M'(u) = M'(u_0) = M'(x_2) = 1$, $M'(x_1) = M'(x_3) = M'(x_4) = M'(x_5) = M'(v) = 0$, and $M'[W] = O(q(M'[X]))$. Since $\exists x_1\,(x_2)$ holds at $x_2 = 1$, $T''_1$ forces $u = 0$, so $M' \not\models T''_1$ and hence $M' \not\models T''_3$.
  Both counterexamples were verified in the clean-room script below.
- **Minimal fix:** State and prove directly by induction on $j = 1, \dots, n - 1$ (for any fixed assignment to $(X_{j+1}, \dots, X_{n+1}, v, u_0)$ with $u_0 = 1$ and $\neg(X_n \land v)$) that: (i) $T''_j$ has at least one model extending that assignment, and (ii) every model of $T''_j$ extending it satisfies $u = 1 - F_j(X_{j+1}, \dots, X_{n+1})$, where $F_j := Q_j X_j \cdots \exists X_1\,\psi(X, O(q(X)))$. Then for any $(\alpha_n, \alpha_{n+1}, v_0)$ with $\neg(\alpha_n \land v_0)$, *there exists* an extension $M'$ to $(X_1, \dots, X_{n-1}, W)$ with $M'(u) = 1, M'(u_0) = 1$ satisfying $T''_{n-1}$ iff $F_{n-1}(\alpha_n, \alpha_{n+1}) = 0$. Use this in line 212. *(The $T''_n$ construction itself is sound — verified in clean room for $n = 4$, depth $5$.)*

### B3 (Moderate / Blocking) — Displayed Savitch recursion blows up exponentially if unfolded verbatim, and dummy-quantifier placement is unspecified
- **Location:** `PROOF.md` lines 190–194, 197.
- **Defect:** Line 190 writes the two-call recursion
  $$\mathrm{Reach}(c_1, c_2, 2^d) \equiv \exists c_{\mathrm{mid}}\,\forall b \in \{0, 1\}\,\bigl((b = 0 \to \mathrm{Reach}(c_1, c_{\mathrm{mid}}, 2^{d-1})) \land (b = 1 \to \mathrm{Reach}(c_{\mathrm{mid}}, c_2, 2^{d-1}))\bigr),$$
  and line 192 states *"Unfolding this recursion yields a polynomial-size prenex quantified formula."* Literally unfolding two recursive calls across $cs$ levels yields $2^{cs}$ copies of $\mathrm{Reach}(\cdot, \cdot, 1)$ (exponential formula size and $t = 2^{cs}$ oracle calls). While line 194 mentions *"multiplexers over midpoint/branch bits from $X$,"* the polynomial-size recursion is never written down. In addition, unfolding $\mathrm{Reach}(c_{\mathrm{init}}(x), c_{\mathrm{acc}}, 2^{cs})$ ends with $\forall b_1$ rather than $\exists X_1$ (line 193), so the dummy $\exists$ quantifier (line 197) must be inserted at the **innermost** position $\exists X_1$ (yielding $n + 1 = 2cs + 1$, hence even $n = 2cs \ge 2$ provided $cs \ge 1$).
- **Minimal fix:** Replace line 190 with the single-call multiplexed recursion
  $$\mathrm{Reach}(c_1, c_2, 2^d) \equiv \exists c_{\mathrm{mid},d}\,\forall b_d\,\mathrm{Reach}\bigl(\mathrm{mux}(b_d, c_1, c_{\mathrm{mid},d}),\; \mathrm{mux}(b_d, c_{\mathrm{mid},d}, c_2),\; 2^{d-1}\bigr)$$
  (where $\mathrm{mux}(b, \alpha, \beta) := (\neg b \land \alpha) \lor (b \land \beta)$ componentwise; neither $c_1$ nor $c_2$ is duplicated, so each bit formula grows by $O(1)$ per level to $O(s)$ total and $t = 1$ oracle query), or bind fresh universally quantified endpoint tuples $(u_{d-1}, v_{d-1})$. Explicitly normalize $M_0$ to a unique accepting configuration $c_{\mathrm{acc}}$, require $cs \ge 1$, pad query-tape strings to a fixed polynomial length $O(s)$ via a helper oracle $\tilde{O} \in \Sigma_2^{\mathrm{EXP}}$ stripping trailing blanks, and state that the dummy $\exists X_1$ is appended at the innermost end.

---

## 4. Non-Blocking Defects & Nits

- **N1 (Factually incorrect hierarchy prose, `PROOF.md` L24–29; `TARGET.md` L13):** Because `PROOF.md` explicitly defines $\Sigma_d^{\mathrm{EXP}} := \mathrm{ATIME}_\exists[2^{\mathrm{poly}(N)}, d]$, the formal theorem statements are unambiguous. However, calling it the *"Strong Exponential-Time Hierarchy (distinct from the Weak EXP Hierarchy on p. 31)"* is backwards in standard Hemachandra (1989) terminology and mischaracterizes p. 31: with standard unrestricted (exponential-length) oracle queries, $\mathrm{NEXP}^{\Sigma_{d-1}^P} = \mathrm{ATIME}_\exists[2^{\mathrm{poly}(N)}, d] = \Sigma_d^{\mathrm{EXP}}$ (that *is* the hierarchy `EXP, NEXP, NEXP^{NP}, ...` on p. 31, historically called the *weak* exponential hierarchy `EXPH`, whereas Hemachandra's *strong* exponential hierarchy is $\mathrm{P}^{\mathrm{NEXP}}, \mathrm{NP}^{\mathrm{NEXP}}, \dots$, which collapses to $\mathrm{P}^{\mathrm{NEXP}} \subseteq \Sigma_2^{\mathrm{EXP}}$). Likewise, L29 claims $\mathrm{NEXP}^{\mathrm{NP}[\mathrm{exp}]}$ is *"strictly subsuming"* $\mathrm{NEXP}^{\mathrm{NP}[\mathrm{poly}]}$ — strictness is **unproven** unconditionally (if $\mathrm{P} = \mathrm{NP}$, both equal $\mathrm{NEXP}$).
- **N2 (Wrong Prop. 4.5 counterexample, `PROOF.md` L21, L219; `verify.py` L354–375):** `PROOF.md` asserts the Section 2 p. 5 prose typo breaks Proposition 4.5 on $\mathrm{CIRC}(a \lor u; u; a)$. Under both eq. (1) and the prose typo, the unique minimal model of $\mathrm{CIRC}(a \lor u; u; a)$ is $(a=1, u=0)$, so it still entails $\neg u$. `TARGET.md` L17 cites $\mathrm{CIRC}(\top; u; y)$, which becomes UNSAT (breaking equivalence to $\neg u$, though UNSAT still vacuously entails $\neg u$); a genuine counterexample to Proposition 4.5's $\models \neg u$ biconditional is $\mathrm{CIRC}(u; u; y)$ for $\Phi = \exists y\,\bot$ (or $\mathrm{CIRC}(x \lor u; u; y)$ for $\Phi = \forall x \exists y\,x$). Furthermore, `verify.py` L355 and L364 omit `"u"` from `c_list` (keeping `u` fixed instead of floating while `ab` is minimized), and L359 never evaluates `CIRC(a \lor u; u; a)` with `strict_ab_only=False`.
- **N3 (Undefined $\Delta_3^{\mathrm{EXP}}$ & unproved equality, `PROOF.md` L31, L44):** Writes $P^{\Sigma_2^{\mathrm{EXP}}}_{\parallel} = \Delta_3^{\mathrm{EXP}}[O(\log N)]$ without defining $\Delta_3^{\mathrm{EXP}}$ or proving/citing the equality. (With $\Delta_3^{\mathrm{EXP}} := \mathrm{EXP}^{\Sigma_2^P}$, the equality $\mathrm{EXP}^{\Sigma_2^P}[O(\log N)] = P^{\Sigma_2^{\mathrm{EXP}}}[O(\log N)] = P^{\Sigma_2^{\mathrm{EXP}}}_{\parallel}$ is true via decision-tree expansion + census binary search, and should be stated/justified briefly.)
- **N4 ("Exact collapse" phrasing, `PROOF.md` L38; `TARGET.md` L13):** Heading says *"Exact collapse at unbounded depth"*, though Theorem A proves membership in $\Sigma_3^{\mathrm{EXP}} \cap \Pi_3^{\mathrm{EXP}}$, not tight completeness (honestly caveated at L47). *(Non-defect observation: bottom-up evaluation over the $s \cdot |\mathcal{H}| \le 2^{O(N \log N)}$ pairs $(B, \nu)$ actually places $M \models T$ in $\Delta_3^{\mathrm{EXP}} = \mathrm{EXP}^{\Sigma_2^P} \subseteq \Sigma_3^{\mathrm{EXP}} \cap \Pi_3^{\mathrm{EXP}}$ using $\mathrm{nd}(T) + 1$ rounds of exponentially many parallel $\Sigma_2^P$ queries.)*
- **N5 (Missing hypothesis in Lemma 2, `PROOF.md` L151):** Does not explicitly state that $q$ does not mention $w$ (or $u_0$, or any abnormality predicate). If $q$ mentions $w$, Lemma 2 fails (e.g., $O = \mathrm{id}$, $q = w$, $g = \bot$, $\nu(u_0) = 1, \nu(w) = 0$: $\nu \not\models B'_O$ while $\nu(w) = O(\nu(w))$). All call sites in Sections 5.2–5.4 satisfy the hypothesis.
- **N6 (Minor edge cases in Theorem B parameters, `PROOF.md` L97, L105):** $\lceil \log_2 m \rceil$ is undefined at $m = 0$ (handle $m = 0$ directly or use $\lceil \log_2(m+1) \rceil$); if $m = 2^{q_0}$ and $q_0 = p$, no $\sqcup$ separates `00` from `01` (resolved by B1's $+1$). Also note $p(m) \ge 1$ (or explicitly allow $0$-ary predicates with empty quantifier).
- **N7 (Minor edge cases in Theorem A, `PROOF.md` L12–14, L62–68):** For $N = 1$ with $|\mathrm{gr}(\mathcal{P})| = 1$, $|\mathcal{H}| = 2 > 1 = 2^{N \log_2 N}$ (assume $N \ge 2$). In the prenex formulas (L62–68, L86), pad $A'_1, A^*_2, A''$ to the uniform length $\max_B |\mathrm{gr}(\mathcal{Ab}_B)| \le N \cdot n^N$ and ignore trailing bits.
- **N8 ($L_1 \cap L_2$ vs. $L_1 \times L_2$, `PROOF.md` L30 vs. L162):** L30 defines $D_2^{\mathrm{EXP}} = \{L_1 \cap L_2\}$ (single input $x$), whereas L162 reduces from a pair $(x_1, x_2)$ (matching $L_1 \times L_2$ in `cs/0207072v1` p. 5; set $x_1 = x_2 = x$ for $L_1 \cap L_2$).
- **N9 (Notation/exposition slips, `PROOF.md` L179, L188, L194, L201, L212):** L179/L201 use $\bigwedge$ over child blocks as shorthand for comma-separated block items (Definition 4.1). L188 should note $s(|x|)$ covers the polynomial query-tape bound so total configurations are $\le 2^{cs}$. L194 says each $x_i$ appears *"once"* in the initial configuration (writing $\mathrm{Sym}_1 \leftrightarrow q_i \land \mathrm{Sym}_0 \leftrightarrow \neg q_i$ uses it twice, still polynomial; or once via $(\mathrm{Sym}_1 \leftrightarrow q_i) \land (\mathrm{Sym}_0 \lor \mathrm{Sym}_1)$). L212 writes $\mathit{ab}_n$ for the unsubscripted local $\mathit{ab}$ of $T''_n$ (L203).
- **N10 (`verify.py` & Section 6 coverage gaps/comment inaccuracies):**
  - L588–589: dangling comment promising a function-symbol test that is not implemented.
  - L676 (`PROOF.md` L221): describes the 5-state TM (`0..4`) as a "3-state machine"; `check_toy_tm_tableau()` never builds `Valid`, never checks uniqueness over candidate tableaux, and performs no corruption checks despite comment L723.
  - L546–558: checks only 12 single-bit flips of `f*` under fixed `w*`, not all $2^{12} = 4096$ candidate `f` tables across all `W`.
  - L1096–1200: does not test $n \ge 4$ (intermediate blocks $T''_2, T''_3$ never exercised), does not verify failure of the buggy guarded $\phi_g$, and does not verify the multiplexed single-call prenex QBF (only recursive `savitch_reach`).
  - Unused variables: `fixed_names` (L207–210), `nu_by_key` (L387–391), `t1` in the `n == 1` branch (L1104–1108).

---

## 5. Verification Execution & Clean-Room Sanity Checks

### 5.1 Official `verify.py` Run
Command:
```bash
.venv/bin/python -B -W error -u targets/cadoli-cs0207072-fo-nat-mc/verify.py
```
Exit code: **`0`**

Verbatim stdout:
```text
AST_AUDIT_OK nodes=9283
PROSE_TYPO_COUNTEREXAMPLE_OK
THEOREM_A_SIGMA3_PI3_OK blocks=3 nu=4 flips_rejected=12 B2_true=1 B2_false=3
THEOREM_B_K0_OK r1_all_16_tt=16 ex_true=7 r2_cases=42 true=21 false=21 succ_q=1,2,3 tm_ok=8
ORACLE_GATES_AND_D2_OK l1=16 l2=32 d2=64
THEOREM_C_K2_WAGNER_OK wagner_t2=64 wagner_t3=64 btop_vecs=5
THEOREM_C_UNBOUNDED_K_OK n1_cases=16 n2_cases=16 savitch=32
ALL_CHECKS_PASSED
```

### 5.2 Independent Clean-Room Checks
An independent bitmask-based Python script (stored outside the repo in scratch, not in `targets/`) verified all gaps above (exit code `0`):
```text
CR1_PROSE_TYPO_OK circ_avu_identical=True circ_top_unsat=True circ_u_breaks_p45=True
CR2_THEOREM_A_OK all_4096_f_unique=1 fn_symbol_H54=OK empty_block=OK
CR3_VALID_UNIQUE_FULL_65536_OK cnt00=1
CR4_LEMMA2_MISSING_HYP_CONFIRMED bprime(u0=1,w=0)=0 while w==O(w)=True
CR5_SEC54_OK buggy_phig_fails=True lemB_cex_n2=True lemB_cex_n4=True t4_cases=24 true=12 false=12
CR6_MUX_SAVITCH_OK size_d3=22 size_d10=71 bfs_match_16=OK
CR7_WAGNER_T0_T1_BTOP_M1_OK
CR8_T2_MULTI_ORACLE_OK
ALL_CLEAN_ROOM_CHECKS_PASSED
```
- **What passed cleanly:** Theorem A's `(f, W)` uniqueness across all $2^{12} = 4096$ truth tables `f` (plus a 3-element domain with a floating unary function symbol, $|\mathcal{H}| = 54$, and an empty block); `Valid` formula uniqueness over all $2^{16} = 65536$ candidate tableaux for a $q = 1$ machine; shifted Wagner at $t = 0, 1$ and $B_{\mathrm{top}}$ at $m = 1$; $T''_4$ ($n = 4$, depth $5$, exercising intermediate blocks $T''_2, T''_3$) with genuine oracle $O(x_1 \oplus x_3)$ across $4 \times 6 = 24$ instances ($12$ true, $12$ false); $T''_2$ with two simultaneous oracles $O_1(x_1), O_2(x_2)$; and the single-call multiplexed Savitch QBF (linear size $1 + 7d$: $22$ at $d = 3$, $71$ at $d = 10$, matching BFS on all $16$ oracle assignments).
- **What confirmed defects:** `CIRC(a ∨ u; u; a)` yields `[0, 1, 0, 0]` under both eq. (1) and the prose typo (N2); Lemma 2 fails when $q = w$ (N5); `Lemma B analog` fails at $n = 2$ and $n = 4$ (B2); guarded $\phi_g$ fails on $\exists x_3 \forall x_2 \exists x_1\,(x_3)$ (confirming erratum (ii)).

---

## 6. Scope & Non-Claims

- **Open gap acknowledged by target (`PROOF.md` L47, `TARGET.md` L16):** Exact completeness between the lower bounds ($D_2^{\mathrm{EXP}}$, $P^{\Sigma_2^{\mathrm{EXP}}}_{\parallel}$, $\mathrm{PSPACE}^{\Sigma_2^{\mathrm{EXP}}[\mathrm{poly}]}$) and $\Sigma_3^{\mathrm{EXP}} \cap \Pi_3^{\mathrm{EXP}}$ (or $\Delta_3^{\mathrm{EXP}}$) for $k \ge 1$ and unbounded $k$ remains open and is **not** claimed resolved.
- **No novelty certification:** This audit did not read `notes/novelty-g2-watch-1.md` and did not inspect the full text of the *ACM TOCL* 6(2) (2005) journal version or its / IJCAI-01's citing papers (two brief `search_web` queries returned no prior resolution, which is not a complete Gate-2 novelty sweep).
- **Not verified for non-Herbrand / non-bitmap encodings:** All checks assume DCA/UNA and explicit bitmap representation of $M$ over $(\mathcal{P}, \mathcal{F})$ with $\mathcal{Ab}$ omitted from $M$, as stated in `PROOF.md` Section 1.
- **No theorem refutation:** This `FAIL` verdict rejects the current proof write-up because of B1–B3, **not** the truth of Theorems A, B, or C; once B1–B3 (and ideally N1–N10) are patched, the proof and statements are expected to hold.
