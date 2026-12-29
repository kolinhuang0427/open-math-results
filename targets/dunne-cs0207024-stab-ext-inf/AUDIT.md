# Independent Blind Pro Audit Report (Round 1): `dunne-cs0207024-stab-ext-inf`

- **Auditor:** `audit-2` (Pro, strictly blind R1 audit; `notes/` and prior board messages not read)
- **Round:** R1
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking issues, `0` non-blocking nits)
- **Verification label:** `written proof, internally audited`
- **Audited Artifact SHA-256 Checksums:**
  - `TARGET.md`: `9582e3180584beb57296c41cfc973ee6c4ce01d16ba9e5db7df728c5e4c5e4bc`
  - `PROOF.md`: `cddc6895403f323c3f526c85299469ff1578b79cc07a8fea8324560ccc798f7a`
  - `verify.py`: `8031a11fd954a1217ca1ae59a6455c7275e27c36d847f6508cbdf741a9ececbd`
  - Primary source `tools/.arxiv_cache/eprint/cs_0207024.src`: `365113667ba3dbccb9db9fd5196e42b554510aa88bac31e989aab9bf948b2847` (`nmr2002_paper.tex`: `bcf7fbdf2fa41494b4c8b1b391d04e7cc4d746c1f46688403ba662fc1b9ca618`)
- **Provided Verification Command Run Verbatim:**
  ```sh
  .venv/bin/python -B -W error -u targets/dunne-cs0207024-stab-ext-inf/verify.py
  ```
  Exit code `0`, `stderr` empty, verbatim stdout:
  ```text
  OK boundary_yes_3sat: N=13 |A|=22 |adm|=9 |PE|=4 |SE|=1 sat=True
  OK boundary_no_3sat: N=14 |A|=25 |adm|=9 |PE|=3 |SE|=0 sat=False
  OK n1_unit_sat: N=13 |A|=22 |adm|=9 |PE|=4 |SE|=1 sat=True
  OK n1_unit_unsat: N=14 |A|=25 |adm|=9 |PE|=3 |SE|=0 sat=False
  OK n1_taut_clause: N=13 |A|=23 |adm|=11 |PE|=5 |SE|=2 sat=True
  OK n2_1cl_3sat_sat: N=15 |A|=28 |adm|=27 |PE|=9 |SE|=4 sat=True
  OK n2_3cl_sat: N=17 |A|=35 |adm|=21 |PE|=6 |SE|=1 sat=True
  OK n2_4cl_unsat: N=18 |A|=39 |adm|=27 |PE|=5 |SE|=0 sat=False
  OK n2_4cl_3sat_unsat: N=18 |A|=39 |adm|=27 |PE|=5 |SE|=0 sat=False
  OK n2_xor_sat: N=16 |A|=31 |adm|=19 |PE|=7 |SE|=2 sat=True
  OK n2_equiv_unsat: N=18 |A|=39 |adm|=27 |PE|=5 |SE|=0 sat=False
  OK n3_2cl_sat: N=18 |A|=37 |adm|=57 |PE|=15 |SE|=6 sat=True
  OK n3_3cl_sat: N=19 |A|=42 |adm|=53 |PE|=14 |SE|=5 sat=True
  OK n3_4cl_sat: N=20 |A|=47 |adm|=53 |PE|=13 |SE|=4 sat=True
  OK n3_8cl_3sat_unsat: N=24 |A|=67 witnesses+forced_core_unsat verified
  PASS
  ```

---

## 1. Primary-Source Fidelity & L15 Completeness (`arXiv:cs/0207024v1`)

Checked directly against `nmr2002_paper.tex` extracted from `tools/.arxiv_cache/eprint/cs_0207024.src` (*Proc. 9th Workshop on Non-Monotonic Reasoning*, NMR 2002 / `ULCS-02-003`):

1. **Verbatim conjecture (`nmr2002_paper.tex` L555–569):** Matches `TARGET.md` verbatim:
   > *"We conjecture that, in fact, {\sc stab-ext-inf} is {\sc np}--complete even for instances $\langle \mathcal{H}, \emptyset, \alpha_{\mathcal{X}} \rangle$."*
2. **Exact definitions verified against `nmr2002_paper.tex` L120–162 & L197–203:**
   - Finite, loopless argument system $\mathcal{H} = \langle \mathcal{X}, \mathcal{A} \rangle$ ($\mathcal{A}$ consists of ordered pairs of *distinct* arguments, L126).
   - Attack direction: `PROOF.md` accurately documents Dunne's internal reversal between L127 ($\langle x, y \rangle =$ "$y$ attacks $x$") and L135/L484–494, states every attack verbally as "$y$ attacks $x$", and strictly obeys Definition 1 L127 in $\mathcal{A}$.
   - Conflict-freeness, acceptability, admissibility, preferred extensions, stable extensions, credulous acceptance, and the promise-problem semantics of `STAB-EXT-INF` (matching Dunne's own Theorem `thm:inf-is-bad` L451–550 and his `PREF-EXT-INF` ($S = \emptyset$) algorithm L561–562). Exact match.
3. **L15 Completeness:** Full affirmative settlement of Dunne's conjecture (`L565–566`) under polynomial-time many-one reductions ($\le_m^p$) on finite loopless frameworks. Other distinct problems in the paper (e.g., `Problem 1` / `REALISABLE` at L641–662) are explicitly excluded and not claimed.

---

## 2. Line-by-Line Mathematical Audit

1. **Section 2 (NP membership):** Guessing $T \subseteq \mathcal{X}$ and verifying conflict-freeness and attack coverage of $\mathcal{X} \setminus T$ takes $O(|\mathcal{X}|^2)$ time; exact under the promise semantics of `STAB-EXT-INF` (mirroring Dunne's `co-NP` membership argument at L454). Exact.
2. **Section 3 (Construction & boundary cases):**
   - Boundary cases $m = 0$ (incl. $n = 0, m = 0$) and empty clause (incl. $n = 0, m \ge 1$) map to valid fixed instances $\Phi_{\mathrm{yes}} = (x_1 \lor x_1 \lor x_1)$ ($n = 1, m = 1$) and $\Phi_{\mathrm{no}} = (x_1 \lor x_1 \lor x_1) \land (\neg x_1 \lor \neg x_1 \lor \neg x_1)$ ($n = 1, m = 2$).
   - Main construction ($n \ge 1, m \ge 1$, non-empty clauses): $|\mathcal{X}| = 2n + m + 10$ pairwise distinct arguments, $|\mathcal{A}| \le 4n + 5m + 15$ loopless attacks, polynomial-time computable. Handles unused variables, duplicate literals, and tautological clauses cleanly.
3. **Lemma 1 (Credulous acceptance $\iff \exists$ admissible $S \ni z$):** Finite poset $(\mathcal{F}, \subseteq)$ has a $\subseteq$-maximal element $P \in \mathcal{P}\mathcal{E}(\mathcal{H})$. Exact.
4. **Lemma 2 ($S \cap (A \cup D) = \emptyset$ for every admissible $S$):** Exact attacker sets verified from rules (1)–(7): $\mathrm{att}^-(a_{r-1}) = \{a_{r+1}, u\}$ and $\mathrm{att}^-(d_{r-1}) = \{d_{r+1}, \Psi\}$ (mod 3). Defending $a_r$ against $a_{r-1}$ forces either $a_{r+1} \in S$ (attacked by $a_r$) or $u \in S$ (attacks $a_r$), violating conflict-freeness; identically for $(D, \Psi)$. Exact.
5. **Lemma 3 (Exact validity of $\alpha_\mathcal{X}$):** Checked conflict-freeness and acceptability of all three witness families by hand:
   - $S_1 = \{\Psi, \bar{u}, x_1, \dots, x_n\}$: conflict-free; $\bar{u}$ defends $\Psi$ against all $C_j$ and defends itself against $u$; $x_i$ defends itself against $\bar{x}_i$; $\Psi$ defends $x_i$ against $\chi$.
   - $S_2^{(i)} = \{\Psi, \bar{u}, \bar{x}_i\}$: conflict-free; $\bar{u}$ defends $\Psi$ and itself; $\bar{x}_i$ defends itself against $x_i$; $\Psi$ defends $\bar{x}_i$ against $\chi$.
   - $S_3 = \{u, \chi, C_1, \dots, C_m\}$: conflict-free; $u$ defends itself against $\bar{u}$ and defends every $C_j$ against $\bar{u}$; $C_1$ (exists since $m \ge 1$) defends $\chi$ against $\Psi$; $\chi$ defends every $C_j$ against all literal attackers $\mathrm{arg}(\ell)$.
   - Union is $\mathcal{X} \setminus (A \cup D)$; combined with Lemmas 1–2, $\alpha_\mathcal{X}$ is identically the true credulous acceptance tuple of $\mathcal{H}_\Phi$. Exact.
6. **Lemma 4 ($\mathcal{S}\mathcal{E}(\mathcal{H}_\Phi) \neq \emptyset \iff \Phi$ satisfiable):**
   - ($\Leftarrow$): For satisfying $\tau$, $T_\tau = \{u, \Psi\} \cup \{x_i : \tau(x_i) = \top\} \cup \{\bar{x}_i : \tau(x_i) = \bot\}$ is conflict-free and attacks $\bar{u}$ (via $u$), $\chi$ (via $\Psi$), opposite literals (via chosen literals), every $C_j$ (via true literal $\mathrm{arg}(\ell_j)$), $A$ (via $u$), and $D$ (via $\Psi$).
   - ($\Rightarrow$): Every stable $T$ is admissible, hence $T \cap (A \cup D) = \emptyset$ by Lemma 2. Attacking $a_1 \notin T$ and $d_1 \notin T$ forces $u, \Psi \in T$, which by conflict-freeness forces $\bar{u} \notin T$ and $C_j \notin T$ for all $j$. Attacking each $C_j$ then forces $\mathrm{arg}(\ell_j) \in T$ for some literal $\ell_j \in C_j$, and conflict-freeness of $\{x_i, \bar{x}_i\}$ guarantees $\tau(x_i) := \mathbf{1}[x_i \in T]$ satisfies every $\ell_j$ and hence $\Phi$. (In fact, stability further forces $\chi \notin T$ and exact choice of one literal per variable, making the reduction parsimonious: $|\mathcal{S}\mathcal{E}(\mathcal{H}_\Phi)| = \#\mathrm{SAT}(\Phi)$.) Airtight.

---

## 3. Verifier Audit & Independent Clean-Room Verification

- **Provided `verify.py`:** Verified via strict independent AST audit (`CLEANROOM_AST_ZERO_IMPORT_ZERO_FLOAT_OK`): zero imports, zero floats, zero complex, zero `ast.Div`. Exit `0`, empty stderr across all 15 test instances.
- **Independent Clean-Room Verification (`CLEANROOM_BRUTE_2N_BIJECTION_OK`, exit `0`):**
  - Built $\mathcal{H}_\Phi$ from scratch following `PROOF.md` §3 and scanned **all $2^{|\mathcal{X}|}$ subsets** (no backtracking shortcuts!) across 7 instances up to $|\mathcal{X}| = 17$ ($2^{17} = 131{,}072$ subsets) and $|\mathcal{X}| = 18$ ($2^{18} = 262{,}144$ subsets), including boundary YES/NO, unused variables (`unused_var_sat`, `unused_var_unsat`), tautological clauses (`taut_clause`), 2-var 4-clause UNSAT, and 3-var 3-SAT:
    `[('boundary_yes', (13, 9, 4, 1)), ('boundary_no', (14, 9, 3, 0)), ('unused_var_sat', (15, 19, 7, 2)), ('unused_var_unsat', (16, 15, 5, 0)), ('taut_clause', (15, 27, 9, 4)), ('n2_4cl_unsat', (18, 27, 5, 0)), ('n3_1cl_3sat', (17, 69, 16, 7))]`
  - Confirmed exact $\alpha_\mathcal{X}$ match and exact parsimonious bijection $|\mathcal{S}\mathcal{E}(\mathcal{H}_\Phi)| = \#\mathrm{SAT}(\Phi)$ on every case.

---

## 4. Verdict & Gate 3 Advisory

**PASS** (`written proof, internally audited`, `0` blocking issues, `0` non-blocking nits). Clean, textbook-grade, loopless parsimonious proof of Dunne's `STAB-EXT-INF` ($S = \emptyset$) NP-completeness conjecture (`arXiv:cs/0207024v1` L565–566). Route Gate 3 novelty check to a watcher disjoint from the Gate 2 watcher (checking post-2002 abstract argumentation complexity literature, e.g., Dunne, Dvořák, Bench-Capon, Baroni–Caminada–Giacomin, and the *Handbook of Formal Argumentation*).
