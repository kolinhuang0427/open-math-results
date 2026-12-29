# Gate 1 Independent Check Report — `check-3` (`dunne-cs0207024-stab-ext-inf`)

- **Verdict:** **`PASS`** (strict `CHARTER.md` L15 compliant: full conjecture proved — `STAB-EXT-INF` for instances $\langle \mathcal{H}, \emptyset, \alpha_\mathcal{X} \rangle$ is **NP-complete** for finite loopless argument systems under polynomial-time many-one reductions, with exact credulous-acceptance promise satisfied identically).

## 1. Primary-Source Statement & Citation Match

- **Fetched independently:** `tools/arxiv_fetch.py {abs,eprint} cs/0207024` → single version `cs/0207024v1` (Mon, 8 Jul 2002 13:24:07 UTC; `jref`: *Dept. of Comp. Sci., Univ. of Liverpool, Tech. Report ULCS-02-003*).
- **SHA-256 verified:** `cs_0207024.src` = `365113667ba3dbccb9db9fd5196e42b554510aa88bac31e989aab9bf948b2847`; extracted `nmr2002_paper.tex` = `bcf7fbdf2fa41494b4c8b1b391d04e7cc4d746c1f46688403ba662fc1b9ca618` (exact match with `TARGET.md` L14).
- **Verbatim source check (`nmr2002_paper.tex`):**
  - `L120–162` (`defn:basicform`), `L197–203` (`STAB-EXT-INF`), and `L555–569` (Conjecture) match `TARGET.md` L19–95 **verbatim**.
  - Verified attack-pair reversal note (`TARGET.md` L97, `PROOF.md` L9): `L127` defines $\langle x, y \rangle \in \mathcal{A}$ as "$x$ is attacked by $y$", whereas `L135` and `L484–494` reverse the pair order (confirmed by `L506–509`). `PROOF.md` strictly follows `L127` and enforces looplessness (`L126`).
  - `REALISABLE` (`L641–662`) is properly disclaimed (`TARGET.md` L107).

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Section 2 (NP membership):** Guessing $T \subseteq \mathcal{X}$ and verifying conflict-freeness and attack coverage runs in $O(|\mathcal{X}|^2)$ time; does not even depend on verifying $\alpha_\mathcal{X}$ (valid under promise semantics, `PROOF.md` L14).
- **Section 3 (Reduction from `3-SAT`):** Boundary cases ($m = 0 \mapsto \Phi_{\mathrm{yes}}$; empty clause $\mapsto \Phi_{\mathrm{no}}$) handle all degenerate CNFs (including $n = 0$). Main construction has $|\mathcal{X}| = 2n + m + 10$, $|\mathcal{A}| \le 4n + 5m + 15$, all pairs loopless, deduplicates repeated literals within a clause, and runs in polynomial time.
- **Lemma 1:** Standard finite-poset maximality argument; sound.
- **Lemma 2:** Cyclic indexing mod $3$ on $A = \{a_1, a_2, a_3\}$ (attackers of $a_{r-1}$ are $\{a_{r+1}, u\}$; if $a_{r+1} \in S$ then $a_r \to a_{r+1}$, if $u \in S$ then $u \to a_r$) and symmetrically $(D, \Psi)$; forces $S \cap (A \cup D) = \emptyset$ for all admissible $S$.
- **Lemma 3:** Verified conflict-freeness and acceptability of $S_1 = \{\Psi, \bar{u}, x_1, \dots, x_n\}$, $S_2^{(i)} = \{\Psi, \bar{u}, \bar{x}_i\}$, and $S_3 = \{u, \chi, C_1, \dots, C_m\}$ (uses $m \ge 1$ so $C_1 \in S_3$ attacks $\Psi$); union equals $\mathcal{X} \setminus (A \cup D)$.
- **Lemma 4:** Both directions complete and gap-free (`(\Leftarrow)` constructs $T_\tau$; `(\Rightarrow)` shows $T$ admissible $\Rightarrow T \cap (A \cup D) = \emptyset \Rightarrow u, \Psi \in T \Rightarrow \bar{u}, C_j \notin T \Rightarrow$ some $\mathrm{arg}(\ell_j) \in T$ per clause, and conflict-freeness of $\{x_i, \bar{x}_i\}$ guarantees $\tau(x_i) = [x_i \in T]$ satisfies $\ell_j$). Note: unused variables and tautological clauses are also handled cleanly.

## 3. Clean-Room Independent Verification (Written Before Reading `verify.py`)

- **Script:** `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_dunne.py`
- **Command:** `.venv/bin/python -B -W error -u .../clean_check_dunne.py` → **exit `0`**, `CLEAN_ROOM_DUNNE_PASS` across 11 cases (`Phi_yes`, `Phi_no`, tautology, unused variable, 2-SAT SAT/UNSAT, 3-SAT SAT/UNSAT including full conflict-free enumeration on `3SAT_UNSAT_n3_m8`: `|X|=24, |A|=67, |adm|=285, |PE|=9, |SE|=0=|SAT|=0`). Verified Lemmas 1–4, exact `cred == X \ (A ∪ D)`, exact `SE(H_Phi) == {T_tau : tau ⊨ Phi}` bijection, and looplessness/size bounds.

## 4. Author `verify.py` Audit & Run

- **Run:** `.venv/bin/python -B -W error -u targets/dunne-cs0207024-stab-ext-inf/verify.py` → **exit `0`**, prints `PASS` (15 cases `OK`, counts match clean-room exactly).
- **External AST audit:** `IMPORTS: []`, `AST_BAD: []` (zero imports, zero float/complex constants, zero `Div`/`FloorDiv`/`Pow`, zero unsafe builtins). Zero cheating/tautologies.

## 5. Optional Non-Blocking Nits

- `verify.py` L336 and L339 (`n2_4cl_unsat` vs `n2_equiv_unsat`) test the same clause set in different clause order.
- `verify.py` L164 has a harmlessly redundant second conjunct `(att_out[pos] & current) == 0`.
