# Blind Adversarial Audit — `willard-2007-few-subpowers-smp` (Pass 1 & Pass 2)

- **Auditor:** `audit-4` (Pro, blind on Pass 1 — did not read `notes/*` before completing Pass 1 audit; Pass 2 verified exact diff of `PROOF.md` and `verify.py`)
- **Files Audited:**
  - `targets/willard-2007-few-subpowers-smp/TARGET.md`
  - `targets/willard-2007-few-subpowers-smp/PROOF.md`
  - `targets/willard-2007-few-subpowers-smp/verify.py`
  - Primary source: `tools/.arxiv_cache/eprint/1803.08019v4.src` (`smp20.tex`)
- **Date (UTC):** 2026-12-04

---

## Pass 2 Verification Summary (All Pass-1 Gaps Repaired)

In Pass 1, the core proof architecture (Lemmas 1–5 + Main Theorem) survived every adversarial mathematical and computational attack, while 5 localized gaps + 4 minor polish items in `PROOF.md` triggered `FAIL`. In Pass 2 (`#183`), all 5 gaps and all 4 polish items were repaired and verified:

1. **Gap 1 — Claim 3a Partition for Prime $M \ge 61$ (`PROOF.md` L159–167):**
   - **Repaired:** $[n] = A \sqcup B \sqcup C$ now exhaustively partitions coordinates into non-abelian simple order-$M$ ($A$), order $\le M-1$ ($B$), and abelian simple order-$M$ ($C$). Quotienting out the abelian (hence solvable) normal subgroup $K_C := U \cap \ker(\pi_{A \cup B}) \le \prod_{i \in C} Q_i$ via Property (1) gives $U' = U / K_C \le \prod_{i \in A \cup B} Q_i$ with $\mathrm{depth}(U) = \mathrm{depth}(U')$, so $K_B := U' \cap \ker(\pi_A) \hookrightarrow \prod_{i \in B} \pi_i(U')$ genuinely has all coordinate factors of order $\le M-1$.
   - **Polish verified:** $\mathcal{F}(X) := X$ for solvable $X$ (L144); Property (3) explicitly proves $\overline{Q}_T = \overline{Q}_K \times \overline{Q}_{\mathrm{other}}$ for *every* Sylow $2$-subgroup choice and notes $\mathcal{F}(K) = \mathcal{F}(X) \cap K \trianglelefteq \mathcal{F}(X)$ for induction on $d$ (L153); $A_{\mathrm{full}} = \emptyset$ ($q = 0$) is handled explicitly (L166).
2. **Gap 2 — Global Extension Outside $\prod H_j$ in Lemma 4, Case II (`PROOF.md` L235–237):**
   - **Repaired:** Removed the contradictory global zeroing "(and $0$ otherwise)". Instead, each coordinate map $q_j : H_j \twoheadrightarrow \overline{G}_j$ is extended arbitrarily to $\tilde{q}_j : G_j \to \overline{G}_j$ and $F$ is defined globally on $\prod_{j=1}^n G_j$ with every summand depending only on $\{i_0\} \cup J$ ($|\{i_0\} \cup J| \le D_0(M, p) + 1 \le D(M)$), yielding $F \in \mathrm{Loc}_{D(M)}(\prod_{j=1}^n G_j; \mathbb{F}_p)$ with $F(H) = \{0\}$ and $F(y) \neq 0$.
3. **Gap 3 — Subdirectness Precondition for Ribet's Lemma in Lemma 4, Case I (`PROOF.md` L209):**
   - **Repaired:** Explicitly proves $\pi_i(K) \trianglelefteq \overline{G}_i$ and minimality of $Q_i \trianglelefteq \overline{G}_i$ force $\pi_i(K) \in \{\{1\}, Q_i\}$ and $\pi_{i, b}(K) \in \{\{1\}, S_{i, b}\}$, so $K$ is subdirect on $I_{\mathrm{act}}$ before invoking Ribet's Lemma.
4. **Gap 4 — Primary-Source Theorem Number & Unproved Remark (`PROOF.md` L286):**
   - **Repaired:** Correctly cites Bulatov–Mayr–Szendrei (`arXiv:1803.08019v4`, §4 **Theorem 4.13** / `thm-smp-cr-equiv`) noting the Mal'cev term $x y^{-1} z$ (hence $3$-cube term), and drops the unproved parenthetical Schreier–Sims remark.
5. **Gap 5 — Overview Runtime Bound & Lemma 5 Clarity (`PROOF.md` L53, L264–266):**
   - **Repaired:** Overview L53 now states $O(k n^{2D} + n^{D(\max(2, s_{\max})+2)})$ matching Lemma 5 (L246, L266) and Main Theorem (L284). Lemma 5 L264 clarifies append-only row-echelon storage without mutating `B[0..processed-1]`.
6. **Remaining Polish Verified:** Claim 1a (L92–93) explicitly defines $M_{i, s}$; Lemma 4 (L195) defines $D(M) := \max(\{2\} \cup \{D_0(M, p) + 1 : \text{prime } p \le M\})$ (well-defined at $M = 1$).

---

## Detailed Verification of Every Section & Mechanical Checks

1. **Primary-Source Fidelity (`arXiv:1803.08019v4`, `smp20.tex`):**
   - Verified verbatim against `smp20.tex` L522–537 (finite-type definition of $\mathrm{SMP}(\mathbf{A})$), L585–590 & L635–645 (Willard's 2007 group-expansion question), L719–728 ($\mathrm{SMP}(\mathbb{HS}(\mathbf{A}))$), and L4045–4056 (Theorem 4.13 `thm-smp-cr-equiv`).
   - Scope is rigorously stated: settles Willard's 2007 group-expansion question, $\mathrm{SMP}(\mathbb{HS}(\mathbf{A})) \in \mathsf{P}$, and $\mathrm{CompRep}(\mathbf{A}) \in \mathsf{P}$, while explicitly leaving general non-group-expansion cube-term / Mal'cev algebras open.
2. **Lemma 1 (Finite $p$-Groups):**
   - Claim 1a (central series normal form, $x_{i, s}$ central mod $P_{i, s}$ with $x_{i, s}^p \in P_{i, s}$), Claim 1b (total degree bound $\Delta_s = (p-1)p^{s-1}$ independent of word length $r$), and $e$-layer RREF peeling $L_t = e(p-1)(\Delta_e + 1) L_{t-1}$ verified line-by-line. Locality bound $D_1(p, e) = L_{e-1}$ is genuinely independent of $n$ for arbitrary finite $p$-groups and arbitrary subgroups $\Gamma \le \prod P_i$.
3. **Lemma 2 (Solvable Subgroups via Hall's Theorem):**
   - Verified line-by-line: Philip Hall gives $\Gamma = Q \cdot P$ with $\gcd(|Q|, |P|) = 1$; $\pi_i(Q) \cap \pi_i(P) = \{1\}$ forces injectivity of $\pi_i(Q) \times \pi_i(P) \to G_i$, yielding well-defined 1-coordinate maps $\tau_i : \pi_i(\Gamma) \to \pi_i(P)$; $\chi(Q) = \{0\}$ gives $\chi(z) = \chi|_P(\tau_1(z_1), \dots, \tau_n(z_n))$; Proposition 3.2(3) ($c = 1$) completes the proof.
4. **Lemma 3 (Arbitrary Finite Groups via Feit–Thompson & Frattini):**
   - Claim 3a (repaired $[n] = A \sqcup B \sqcup C$ partition, Properties (1)–(3), $f(M) = 3f(M-1) + 1$ induction via Goursat/Ribet) and Claim 3b (perfect lifts $T_r = \tilde{M}_r^{(\infty)}$, injectivity of $\overline{\pi}_{i_r}|_{M_r}$ forcing $\ker(\overline{\pi}_{i_r}) \le C_{\overline{\Gamma}}(M_r)$, commuting perfect images $\overline{K}_r$ in $\Gamma_j / \mathrm{Rad}(\Gamma_j)$ forcing $60^{|S_j|} \le M$ and fanin $\le \lfloor \log_{60} M \rfloor + 1$) are airtight and uniformly independent of $n$.
   - Independently stress-tested Claim 3b mechanically on all 960 elements of a non-split twisted subgroup $\Gamma \le (\mathbb{Z}_4 \circ \mathrm{SL}_2(5))^2$ (with nontrivial radical $|R| = 16$, $T_1 \cap R = \{(I, I), (-I, -I)\}$, outer automorphism $\alpha \in \mathrm{Aut}(\mathrm{SL}_2(5))$, and nontrivial $\chi : \Gamma \to \mathbb{F}_2$): $\Phi$ mapped all 960 elements into the solvable normalizer $\mathcal{F}(\Gamma)$, preserved $\chi$ everywhere, and had fanin $\le 2$.
5. **Lemma 4 (Chief-Series Coset Separation):**
   - Case I (subdirectness + Ribet's Lemma + Subcases Ia/Ib binary projections) and Case II (semisimplicity of $\overline{N} = \bigoplus Q_i$ without Maschke, projection onto single irreducible $Q_{i_0}$, 1-cocycle restriction to index-$\le |G|$ normal subgroup $\Gamma_1$, global coordinatewise extension $\tilde{q}$ giving $F \in \mathrm{Loc}_{D(M)}(\prod G_j; \mathbb{F}_p)$) are completely airtight.
6. **Lemma 5 & Main Theorem:**
   - Lemma 5 (Claim 5a $T_D = S_D(\mathbf{R}; \mathbb{F}_p)$, append-only echelon closure, polynomial runtime $O(k N^2 + N^{\max(2, s)+2})$) is airtight for arbitrary finite-type algebras (including nullary, non-idempotent, and higher-arity nonlinear operations).
   - Main Theorem establishes $\mathrm{SMP}(\mathbf{A}) \in \mathsf{P}$, $\mathrm{SMP}(\mathbb{HS}(\mathbf{A})) \in \mathsf{P}$, and $\mathrm{CompRep}(\mathbf{A}) \in \mathsf{P}$ cleanly.
7. **Verification Script (`verify.py`):**
   - Executed Pass 2 `.venv/bin/python targets/willard-2007-few-subpowers-smp/verify.py`: exited `0`, printed `PASS`.
   - AST inspection confirms zero floating-point constants, zero `float()` calls, and zero true divisions (`AST floats: [] divs: [] float_calls: []`).
   - Covers Lemma 1 ($\mathbb{Z}_4^4, D_8^4, \mathbb{Z}_8^3$), Lemma 2 ($S_3, A_4, \mathrm{SL}_2(3)$), Lemma 3 ($S_5^3$, Claim 3a prime $M=61$ $\mathbb{Z}_{61} \times A_5$, non-split $\mathrm{SL}_2(5)$), Lemma 4 Case II ($\mathbb{Z}_4^3$ local extension vs global-zero contrast), and exhaustive one-shot tensor-closure SMP tests (including non-idempotent + nullary + ternary $\mathbb{Z}_4^3$, $D_8^4$, $S_3^3$, $\mathbb{Z}_{12}^3$, $A_4^3$, $\mathrm{SL}_2(3)^3$, $A_5^3$). Independent auditor stress tests additionally confirmed $U_3(\mathbb{F}_3)^3$, non-idempotent/nullary/ternary $S_3^3$ and $\mathbb{Z}_4^4$, and $(\mathbb{Z}_4 \circ \mathrm{SL}_2(5))^2$.

---

## Final Verdict

**PASS**
