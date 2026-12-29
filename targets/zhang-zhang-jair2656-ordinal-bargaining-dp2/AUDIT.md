# Independent Blind R1 Audit — `zhang-zhang-jair2656-ordinal-bargaining-dp2`

- **Auditor:** `audit-3` (blind Pro R1 audit; `notes/` completely unread; `TARGET.md`, `PROOF.md`, `verify.py` untouched)
- **Date (UTC):** `2026-12-29T01:48:20Z`
- **Verdict:** **`PASS`**
- **Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/zhang-zhang-jair2656-ordinal-bargaining-dp2/verify.py`
- **Primary Source Checked Directly:** Dongmo Zhang & Yan Zhang, *An Ordinal Bargaining Solution with Fixed-Point Property*, *Journal of Artificial Intelligence Research* **33** (2008), pp. 433–464 (`doi:10.1613/jair.2656`; `jair:10578/25311`; `arXiv:1405.5201v1`), verified directly against both the JAIR VoR PDF and `tools/.arxiv_cache/pdf/1405.5201v1.pdf` (byte-identical: `32` pp. == printed `pp. 433–464`, `409,032` B, SHA-256 `a838b32ac440af4c1e4e454ae2abb3ee072ae3d883cfa8d482daec372cfca57c`).

## Audited File SHA-256 Hashes

- `TARGET.md`: `8df6bff177dd4bafab834f4f8896ad8e29cb1ab2e114202b56fdba4c0434aa9e`
- `PROOF.md`: `f5b377bf79aa6198f459c181c5238e386e352a3ae2120d90650036157fae2c8a`
- `verify.py`: `fc28520aa1930194f5c6ef84652a80982d66ee02957f028fd6ec95d352f3039f`
- Primary source PDF (`jair:10578/25311` / `1405.5201v1.pdf`): `a838b32ac440af4c1e4e454ae2abb3ee072ae3d883cfa8d482daec372cfca57c`

---

## 1. Statement Fidelity Against Primary Source

- **Verbatim open problem (§9 Conclusion, printed p. 461 / PDF p. 29):** Verified word-for-word against `1405.5201v1.pdf` p. 29: *"Finally, a few issues on the computational complexity of the proposed solution remain unsolved. As we have shown in this paper the membership checking of the solution is DP-hard but in $\Delta_3^P$. It is not clear yet how this upper bound and lower bound gap can be closed. We think some new complexity proof technique may be needed for this challenge."*
- **Model & definitions:** Verified against Definition 1 & Observation 1 (p. 437), §2.3 hierarchy (pp. 439–440), Definition 2 deals (p. 441), Eq. (1)–(3) & Lemma 2 & Definition 3 solution (pp. 442–443), Example 6 syntax dependence (p. 446), §5.1 strategy profile $S_i \subseteq X_i$ (p. 449), §5.3 non-closedness remark (p. 451), and §7 Theorems 6–10 (pp. 455–459).
- **Primary-source typo disclosures (`PROOF.md` line 28):** All three noted VoR slips are confirmed firsthand in the PDF: Theorem 9 proof (p. 458) mis-cites *"Theorem 8"* [actually Theorem 7] and *"Thorem 7"* [actually Theorem 6]; Theorem 7 proof (p. 456) omits $X_1 \cap X_2$ in core consistency; Theorem 6 proof (p. 456) writes $X_1^k$ instead of $X_1^j$ inside the union.
- **Complete coverage of both readings:** Theorem A closes the Theorems 9–10 / §9 gap for deciding $(S_1, S_2) = F(G)$ to exact **$\mathbf{DP_2}$-completeness** (with the reduction outputting a valid compatible strategy profile $S_i \subseteq X_i$ satisfying `(LC)` under both $n \ge 0$ and $n \ge 1$ readings), and Theorem B additionally establishes **$\Pi_2^p$-completeness** of single-formula membership $\phi \in F_i(G)$.

---

## 2. Step-by-Step Mathematical Verification

1. **Lemma 0 (Boundary validity & $\gamma(G) \neq \emptyset$):** Airtight. Monotonicity $C_0 \subseteq \dots \subseteq C_M$ and consistency of $C_0 = X_1 \cap X_2 \subseteq X_1$ guarantee a unique $\pi_{\max}^G \in \{0, \dots, M\}$ (matching Zhang & Zhang's core $(\Phi_1, \Phi_2)$ even when $X_1 \cup X_2$ is consistent and Eq. (1) yields $\pi_{\max}^G = \infty$, or when $m_1 = m_2 = 0$). Crucially, even when $X_1 \cap X_2$ contains formulas at levels $k > \pi_{\max}^G$, every formula of $D_1^{(0)} \setminus D_1^{\le k}$ lies in $X_1 \cap X_2 \subseteq D_2^{(0)}$, so $D_1 \cup D_2^{(0)} = D_1^{\le k} \cup D_2^{(0)}$ during player 1's greedy loop (and $D_2 \cup D_1 = D_2^{\le k} \cup D_1$ during player 2's loop); confirmed independently by clean-room check on $X_1 = \{\{a\}, \{b\}, \{c\}\}$, $X_2 = \{\{b \to \neg c\}, \{\neg a\}, \{c\}\}$ ($X_1 \cap X_2 = \{c\}$ at level $3 > \pi_{\max}^G = 1$).
2. **Upper bounds (§3, $\mathbf{DP_2}$ and $\Pi_2^p$):** Airtight.
   - `core(k)` $\in \mathrm{DP}$ uniquely characterizes $k = \pi_{\max}^G$ including boundary cases $k = 0$ and $k = M$.
   - `deal(D_1, D_2)` $\in \mathrm{DP}$ matches Definition 2(1)–(3) exactly, properly testing prefix maximality $(D_i \cap X_i^{\le k_i(\psi)}) \cup \{\psi\} \cup D_{-i}$ rather than full $D_i \cup \{\psi\} \cup D_{-i}$ (verified on the explicit counterexample $X_1 = \{\{p\}, \{a\}, \{b\}\}$, $X_2 = \{\{(a \land b) \to c\}, \{\neg c\}\}$).
   - $L_1 \in \Sigma_2^p$: Because $|U| \le |X_1| + |X_2|$ is polynomial, Skolemizing one core-extending witness deal $(D_{1,u}, D_{2,u}, \sigma_u)$ per $u = (i, \phi) \in U$ together with $(k, \tau_0)$ yields a single polynomial-sized $\exists$-block followed by a single $\forall$-block, eliminating Theorem 9's sequential $\mathrm{P}^{\Sigma_2^p}$ loop cleanly.
   - $L_2 \in \Pi_2^p$: Complement $\overline{L_2} \in \Sigma_2^p$ guesses $(i, \phi \in S_i, k, D_1, D_2, \tau_0, \sigma)$ with $\phi \notin D_i$, handling $S_i \not\subseteq X_i$ (via Lemma 0) and $S_1 = S_2 = \emptyset$ cleanly.
   - Hence $(S_1, S_2) = F(G) \iff (G, S_1, S_2) \in L_1 \cap L_2 \in \mathbf{DP_2}$, and fixing $(i, \phi)$ in $\overline{L_2}$ gives $\phi \in F_i(G) \in \Pi_2^p$.
3. **Lower bounds (§4, $\mathbf{DP_2}$-hardness and $\Pi_2^p$-hardness):** Airtight.
   - $\mathrm{QBF}_{2,\forall} \times \mathrm{QBF}_{2,\exists}$ is $\mathbf{DP_2}$-complete.
   - Step 1 (validity & `(LC)`): Syntactic distinctness, $X_1 \cap X_2 = \emptyset$, consistency of $X_1$ and $X_2$, zero tautologies (due to $t_1, t_2$), and $X_i^1 \not\vdash \psi$ for all $\psi \in X_i^2$ hold for all $(Q_1, Q_2)$ including $X = W = Y = Z = \emptyset$ and $\phi_1, \phi_2 \in \{\bot, \top\}$ — satisfying `(LC)` under both $n \ge 0$ and $n \ge 1$.
   - Step 2 (core & decoupling): $C_1 = \{p, \psi_1, \psi_2\}$ is consistent ($p = t_1 = t_2 = 1, a_1 = a_2 = 0$) and $C_2$ contains $\{s_1, \neg s_1\}$, so $\pi_{\max}^G = 1$, core $(\{p\}, \{\psi_1, \psi_2\})$. Pairwise variable disjointness of $\{p\}$, Gadget 1, and Gadget 2 decouples both consistency and level-2 maximality completely across the two gadgets.
   - Step 3 (Gadget 1 exact characterization): Every deal in $\gamma(G)$ chooses exactly one of $\{v, \neg v\}$ for each $v \in U_1$ (by consistency and level-2 maximality), yielding a bijection with total assignments $\alpha : U_1 \to \{0, 1\}$, and includes $a_1$ iff $B_\alpha \cup \{a_1\}$ is consistent. Every $\alpha$ yields a valid Gadget-1 component; intersecting over all $\alpha$ excludes every $v \in U_1$ from $F_1$ and every $\neg v$ from $F_2$, and keeps $a_1 \in F_1(G) \iff \forall \alpha|_X \exists W\,\phi_1(\alpha|_X, W) \iff Q_1$.
   - Step 4 (combination & Theorem B): Symmetrically $a_2 \in F_1(G) \iff \neg Q_2$, so $F_2(G) = \{\psi_1, \psi_2\} = S_2$ and $F_1(G) = \{p\} \cup (\{a_1\} \text{ if } Q_1) \cup (\{a_2\} \text{ if } \neg Q_2)$, giving $L_1 \iff Q_2$, $L_2 \iff Q_1$, and $(S_1, S_2) = F(G) \iff Q_1 \land Q_2$. Gadget 1 alone gives $\Pi_2^p$-hardness of $a_1 \in F_1(G)$ (Theorem B). Confirmed independently via clean-room multi-variable ($\forall x_1, x_2 \exists w$) Gadget-1 tests.

---

## 3. Blocking Defects vs. Minor Non-Blocking Nits

- **Blocking defects:** `0`.
- **Minor non-blocking exposition nits:**
  1. *§3 items 3–4 (lines 65–70, 76):* Grouping the four clauses under a single `for all τ_1, u ∈ U, i' ∈ {1,2}, ψ ∈ X_{i'} \ D_{i',u}, τ` heading could look as if `core(k)` sits inside the `∀u ∈ U` / `∀ψ ∈ X_{i'} \ D_{i',u}` scope; as line 71 explicitly confirms, the first two clauses (`τ_0 ⊨ C_k` and `∀τ_1: k = M ∨ τ_1 ⊭ C_{k+1}`) and `∀u ∈ U: σ_u ⊨ D_{1,u} ∪ D_{2,u}` are evaluated independently of `X_{i'} \ D_{i',u}`, so no vacuity issue occurs.
  2. *§4 (line 88):* Allows $\phi_1, \phi_2 \in \{\bot, \top\}$, whereas Zhang & Zhang §2.1 (p. 436) list connectives $\neg, \lor, \land, \to, \leftrightarrow$ without nullary constants; trivially represented within each gadget's own variable set via $(x_0 \lor \neg x_0) / (x_0 \land \neg x_0)$ and $(y_0 \lor \neg y_0) / (y_0 \land \neg y_0)$ without affecting disjointness, size, or `(LC)`.
  3. *§4 (line 131):* Theorem B explicitly proves $\Pi_2^p$-hardness for $i = 1$; $i = 2$ follows immediately by player symmetry.

---

## 4. Computational Verification

Ran `.venv/bin/python -B -W error -u targets/zhang-zhang-jair2656-ordinal-bargaining-dp2/verify.py` (exit `0`, zero warnings):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] open_calls=1 nodes=6039
JAIR2656_DP2_VERIFY_OK gadget_cases=6 results=[TT:d=72,g=64,L1=1,L2=1,TF:d=64,g=64,L1=0,L2=1,FT:d=72,g=64,L1=1,L2=0,FF:d=64,g=64,L1=0,L2=0,UT:d=90,g=64,L1=1,L2=0,UF:d=80,g=64,L1=0,L2=0] empty_var_qbf=4/4 g1_lc_n0=2/2 def2_cond3_subtlety=PASS(deals=2,gamma=1,k=2) edge_empty_m0=PASS edge_consistent_k2=PASS edge_nonempty_inter=PASS random_games=40 ALL_CHECKS_PASSED
```
Full code inspection confirms pure integer arithmetic (zero floats, division, modulo, power, shifts, bitwise ops, or `random` imports; zero `pow`/`round`/`divmod` calls), exact Definition 2 deal enumeration, exact Lemma 2 vs. Eq. (1) cross-checks, and non-tautological verification of all 6 gadget truth-value combinations (each with $|\gamma(G)| = 2^3 \cdot 2^3 = 64$), empty-variable QBF edge cases with full all-subset `(LC)`, Definition 2(3) prefix subtlety, boundary games, and 40 deterministic random games.

---

## 5. Disposition

**`PASS`** (`written proof, internally audited`) — ready for Gate 3 novelty check (disjoint from Gate 2 watcher `watch-1`, i.e., `watch-2`, `watch-3`, or `watch-4`) and publication upon Gate 3 pass.
