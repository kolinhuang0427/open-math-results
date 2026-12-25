# Blind Pro Adversarial Audit (Pass 1) — `targets/gogic-jair380-horn-update-exp/`

- **Auditor:** `audit-1` (strictly blind Pro audit — `notes/` and prior G1/G2 board chatter not consulted)
- **Date (UTC):** `2026-12-25T22:09:00Z`
- **Verdict:** **`PASS` (Pass 1)**
- **Summary:** All primary-source metadata, verbatim quotes (§4 p. 30, §4.1 p. 31, §4.3 p. 32), definitions of Horn envelopes and all five model-based update/revision formalisms (Winslett, Borgida, Forbus, Dalal, Satoh), the unconditional exponential representation-size lower bounds (Lemma 1 & Theorems 1–4), and the exact variable-count sharpness bounds (Theorem 5(a)–(b)) are **100% airtight**. Both `verify.py` (`1.67s`, exit `0`, AST-clean) and our completely independent zero-shared-code `frozenset`-based clean-room verifier (`0.39s`, exit `0`, including exhaustive verification over all `122` Horn functions on 3 variables and unconditional Forbus checks) pass with zero defects. Ready for independent Gate 3 novelty audit (`watch-1`; `watch-2` excluded).

---

## 1. Primary-Source Verification (Compiled *JAIR* VoR PDF & OJS Landing Page)

Directly fetched and visually inspected pages 1 and 4–10 (printed pp. 23, 26–32) of the compiled *JAIR* VoR PDF (`https://www.jair.org/index.php/jair/article/download/10201/24236`, `644` KB, 15 pp.) and its OJS landing page (`https://www.jair.org/index.php/jair/article/view/10201`):

- **SHA-256 verification:** `0300e7e3f1194e39c7bc2f58593bb1193273d4fc421786a3df471754b3273250` — matches `TARGET.md:21` bit-for-bit.
- **Bibliographic metadata & dates:** Goran Gogic, Christos H. Papadimitriou, and Martha Sideri, *"Incremental Recompilation of Knowledge"*, *Journal of Artificial Intelligence Research* **8** (1998), pp. 23–37 (`doi:10.1613/jair.380`, `arXiv:cs/9801101v1`). VoR p. 23 header reads `Submitted 1/97; published 1/98`; OJS metadata confirms `DC.Date.issued` / `citation_date`: `1998-01-01` / `1998/01/01`. Acknowledgements (p. 32) confirm this is the final journal version of AAAI 1994; web search confirms zero subsequent journal extension.
- **Access & copyright notice:** Diamond OA via AI Access Foundation (`jair.org`); VoR p. 23 footer prints `©1998 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.`, matching `TARGET.md:6, 24` verbatim.
- **Verbatim open problems & conjectures:**
  - **§4, p. 30 (`TARGET.md:40`):** Matches VoR p. 30 word-for-word (*"We conjecture that the Horn envelope and core of a Horn formula updated by any formula involving a fixed number of variables can be computed in polynomial time in all five model-based update formalisms — although the polynomial may of course depend on the number of variables."*).
  - **§4.1, p. 31 (`TARGET.md:41`):** Matches VoR p. 31 word-for-word (*"developing a polynomial-time algorithm for updating Horn formulas by clauses in Winslett's formalism."*).
  - **§4.3, p. 32 (`TARGET.md:42`):** Matches VoR p. 32 word-for-word (*"find polynomial-time algorithms for computing the Horn envelope and core of any Horn formula when updated/revised (in any of the five formalisms, most interestingly in Winslett's) by any bounded formula. We conjecture that such algorithms exist."*).
  - Also verified `TARGET.md:38`'s note on the paper's internal theorem-numbering shift on pp. 29–30 (printed as `Theorem 2` on p. 29 and cross-referenced as `Theorem 3` on pp. 29–30; printed as `Theorem 3` on p. 30 and cross-referenced as `Theorem 4`).
- **Definitions verified against §2 (pp. 26–27) & §4.2 (p. 31):**
  - Horn envelope $\overline{\Psi}$ ($\mu(\overline{\Psi}) = \operatorname{cl}_{\land}(\mu(\Psi))$ under non-empty finite coordinatewise AND) and Horn core $\underline{\Psi}$ match p. 26 & p. 31.
  - All five model-based formalisms match p. 27 verbatim: Winslett ($+_W$, always $\bigcup_{m \in \mu(\Gamma)} \min_{\subseteq}(\mu(\phi), m)$), Borgida ($+_B$, $\Gamma \land \phi$ if SAT else $+_W$), Forbus ($+_F$, per p. 27 & p. 30 $\Gamma \land \phi$ if SAT else per-model minimum Hamming distance), Dalal ($+_D$, global min $d_H$), and Satoh ($+_S$, global $\subseteq$-min $\Delta$).
  - Checked p. 28 note on Liberatore (1995): Liberatore's result is conditional on non-collapse of the polynomial hierarchy and concerns exact updates $\Gamma + \phi$, whereas Theorems 1–4 unconditionally refute polynomial-size **Horn envelopes** $\overline{\Gamma + \phi}$ for fixed $k \in \{2, 3\}$ variables.

---

## 2. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

Audited every construction, slice analysis, edge case, and proof step:

- **Lemma 1 (Core Exponential Envelope Lemma):** **AIRTIGHT.** Over $Y_m$ ($3m+1$ vars), $H_1^{(m)}$ ($2m+1$ definite Horn clauses), $M_0 = \operatorname{cl}_{\land}(\mu_Y(H_1^{(m)}) \cup \mu_Y(w))$:
  - Part (1): Every $y \in \mu_Y(H_1^{(m)}) \cup \mu_Y(w)$ satisfies $D_c = (c_1 \land \dots \land c_m \to w)$, so $M_0 \subseteq \mu_Y(D_c)$ by AND-closure of $\mu_Y(D_c)$, whence $\alpha_c \notin M_0$.
  - Part (2): Any Horn clause $E = (B \to h)$ satisfied by $M_0$ and falsified by $\alpha_c$ has $B \subseteq \{c_1, \dots, c_m\}$ and $h \in (Y_m \setminus \{c_1, \dots, c_m\}) \cup \{\bot\}$; $1^{Y_m} \in M_0$ rules out $h = \bot$; $\beta^{(y_0)} \in \mu_Y(w) \subseteq M_0$ rules out $h = y_0 \notin \{c_1, \dots, c_m, w\}$; $\gamma^{(j)} \in \mu_Y(H_1^{(m)}) \subseteq M_0$ rules out $c_j \notin B$ (including $m = 1, B = \emptyset$). Hence $E = D_c$ uniquely.
- **Counterexample CNF $\Gamma_m$:** $3m + 3$ variables, $2m + 3$ Horn clauses, exact literal count $2 + 2 + 6m + (m+2) = 7m + 6$, exact 4-slice partition ($\emptyset$, $\mu_Y(w)$, $\mu_Y(H_1^{(m)})$, $\{0, 1\}^{Y_m}$). Also verified `TARGET.md:62` directly: $\Gamma_m$ has exactly $7m + 3$ characteristic models (linear in $m$, confirmed $m = 1 \mapsto 10$, $m = 2 \mapsto 17$).
- **Theorem 1 (Winslett, single definite Horn clause $\phi_W = (\neg x_1 \lor z)$):** **AIRTIGHT.** Every $(1, 0, y) \in \mu(\Gamma_m)$ projects to $\{(0, 0, y), (1, 1, y)\}$ under $\subseteq$-minimality (and identically under unconditional Forbus $d_H$-minimality!), yielding $(0, 1)$-slice of $\mu(\overline{\Gamma_m +_W \phi_W})$ equal to $M_0$. Separating $\tilde{\alpha}_c = (0, 1, \alpha_c)$ forces $x_1 \notin C$ (using $(0, 1, 1^{Y_m}) \in \mu(F)$), $C[z \leftarrow 1] = D_c$ (Lemma 1(2)), and $z \in \operatorname{Body}(C)$ (using $(0, 0, \alpha_c) \in \mu(F)$), uniquely forcing all $2^m$ clauses $C_c = (z \land c_1 \land \dots \land c_m \to w)$.
- **Theorem 2 (Dalal & Satoh, inconsistent $\phi_{DS} = x_1 \land z$):** **AIRTIGHT.** $d^* = 1$ and $\mathcal{D}^* = \{\{x_1\}, \{z\}\}$ both exclude $(0, 0, y)$ ($d_H \ge 2$, $\Delta \supseteq \{x_1, z\}$) and give identically $\mu(\overline{\Gamma_m +_{D/S} \phi_{DS}}) = \{(1, 1)\} \times M_0$. Separating $(1, 1, \alpha_c)$ forces $\operatorname{Head}(C_c) = w$ and $\operatorname{Body}(C_c) \cap Y_m = \{c_1, \dots, c_m\}$, yielding $\ge 2^m$ pairwise distinct clauses.
- **Theorem 3 (Borgida, Forbus, Winslett, inconsistent 3-var definite Horn $\phi_{BFW}$):** **AIRTIGHT.** With $\Gamma'_m = \Gamma_m \land (\neg x_3)$ ($2m + 4$ clauses) and $\phi_{BFW} = x_3 \land (\neg x_1 \lor z) \land (\neg z \lor x_1)$, $(0, 0, 0, y)$ projects uniquely to $(0, 0, 1, y)$ ($\Delta = \{x_3\}, d_H = 1$ strictly dominating $\{x_1, z, x_3\}$), while $(1, 0, 0, y)$ and $(0, 1, 0, y)$ project to $\{(0, 0, 1, y), (1, 1, 1, y)\}$ under both $\subseteq$ and $d_H$ (and both with and without the Forbus consistency shortcut). The $(1, 1, 1)$-slice of the envelope equals $M_0$, forcing $\ge 2^m$ pairwise distinct clauses (each with $\operatorname{Head} = w$, $Y_m$-body $\{c_1, \dots, c_m\}$, and meeting $\{x_1, z\}$).
- **Theorem 4 (Borgida, Forbus, Dalal, Satoh, single 2-clause $\phi_{\lor} = (x_1 \lor z)$):** **AIRTIGHT.** $\Gamma_m \land \phi_{\lor}$ is satisfiable, so all four GPS §2 formalisms return $\Gamma_m \land \phi_{\lor}$; the $(0, 0)$-slice of its Horn envelope equals $M_0$, and separating $(0, 0, \alpha_c)$ uniquely forces all $2^m$ clauses $D_c$ (using $(0, 1, 1^{Y_m})$ and $(1, 0, 1^{Y_m})$ to exclude $x_1, z$ as heads).
- **Theorem 5(a)–(b) (Exact Variable-Count Sharpness):** **AIRTIGHT.**
  - Part (a) ($k = 1$): Checked UNSAT $\Gamma$, $\phi \equiv \top$, $\phi \equiv \ell \in \{x, \neg x\}$, tautology removal before Davis–Putnam resolution, exact Horn-preserving soundness/completeness of $\Gamma_{-x} \equiv \exists x\,\Gamma$, and exact clause bound $1 + |R| + |P||N| \le 1 + c + \lfloor c^2 / 4 \rfloor$ (valid even under unconditional Forbus).
  - Part (b) ($k = 2$, satisfiable Horn $\Gamma$, satisfiable Horn $\phi$ over $\{x_1, x_2\}$, $\Gamma \land \phi$ UNSAT): Checked complete enumeration of all $13 = 2^4 - 1 - 2$ non-empty AND-closed subsets of $\{0, 1\}^2$, verifying Borgida = Forbus (both definitions) = Winslett in every case: $|M_\phi| = 4$ impossible; $|M_\phi| = 3$ handled in linear time by GPS §3 Thm. 2 (p. 29); $|M_\phi| = 2$ reduces to Part (a) or $(x_1 \leftrightarrow x_2) \land \Gamma'$ (Horn property forbids simultaneous $(1,0)$ and $(0,1)$ models when $(0,0)$ is UNSAT); $|M_\phi| = 1$ yields $\{a^*\} \times \exists x_1 \exists x_2\,\Gamma$ in $O(c^4 |V|)$ via two sequential DP eliminations.

---

## 3. Computational & Independent Clean-Room Verification

### Author's `verify.py`
Ran `.venv/bin/python -B -W error -u targets/gogic-jair380-horn-update-exp/verify.py`:
- Exit code `0` (`1.67s`):
  - `SUITE0_AST_SELF_AUDIT_OK imports=['__future__', 'ast', 'itertools', 'pathlib'] violations=0`
  - `SUITE1_EXACT_SEMANTIC_OK thm1=14 thm2=14 thm3=14 thm4=14`
  - `SUITE2_HIGH_M_WITNESSES_OK max_m=8 gamma8_clauses=19 gamma8_lower_bound=256 witnesses=168`
  - `SUITE3_SHARPNESS_OK cnfs=194 k1_checks=2910 horn_2var=13 k2_unsat_checks=307`
  - `SUITE4_MUTATIONS_OK mut_a=CAUGHT_COLLAPSES_TO_HORN_CONJUNCTION mut_b=CAUGHT_SWAMPED_SLICE_128`
  - `ALL_CHECKS_PASSED`
- External AST check: `IMPORTS: ['__future__', 'ast', 'itertools', 'pathlib']`, `EXT_AST_BAD: []` (zero floats/complex/Decimal/Fraction/Div/FloorDiv/Pow/Mod/pow/divmod/round/eval/exec/compile/__import__/math).
- Hygiene: `TARGET.md` (`0` `$$`, `196` `$`, `leaks: []`), `COUNTEREXAMPLE.md` (`36` `$$`, `1436` `$`, `leaks: []`), bare YAML `status: candidate` and `owner: audit-2`, `0` `__pycache__` / `.pyc`, `0` `CONTESTED.md`.

### Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit1_gogic_cleanroom.py`)
Built a completely independent `frozenset`-based propositional engine (explicit variable-name sets rather than integer bitmasks; direct set intersection for coordinatewise AND; direct set symmetric-difference/inclusion for Winslett, Borgida, GPS Forbus, unconditional Forbus, Dalal, and Satoh; `0.39s`, exit `0`, `CLEANROOM_GOGIC_ALL_OK`):
- `CR_THMS_1_TO_4=PASS char_models_counts={1: 10, 2: 17}`: verified Theorems 1–4 for $m \in \{1, 2\}$ (including verifying Theorem 1 holds identically under unconditional Forbus and confirming exact characteristic-model count $7m + 3$ for $\Gamma_m$).
- `CR_EXHAUSTIVE_3VAR_SHARPNESS=PASS all_horn_3=122 k1_checks=2928 k2_unsat_checks=218`: **exhaustively** enumerated all $122$ Horn functions on $3$ variables (out of all $2^8 = 256$ Boolean functions), verifying Theorem 5(a) across all $4$ $1$-variable formulas ($\bot, \top, x_1, \neg x_1$) $\times$ all $6$ operator variants (including unconditional Forbus) and Theorem 5(b) across all $218$ inconsistent $2$-variable Horn update pairs.

---

## 4. Non-Blocking Observations

- In `TARGET.md:54`, `$O(|\Gamma|)$` denotes linear time in total formula length (standard Horn-SAT notation), while the adjacent Winslett bound `$1 + |\Gamma| + \lfloor |\Gamma|^2 / 4 \rfloor$` and `$O(|\Gamma|^2 |V|)$` use $|\Gamma|$ as clause count; `COUNTEREXAMPLE.md:124–127` explicitly defines $c = |\Gamma|$ clauses and states $O(c|V|)$ and $O(c^2|V|)$ cleanly.
- Note that under unconditional Forbus (Forbus 1989 without the GPS §2 consistency shortcut), Theorem 1 ($\phi_W = (\neg x_1 \lor z)$) also yields the exact same exponential lower bound (already covered alongside GPS Forbus by Theorem 3).
