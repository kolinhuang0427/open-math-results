# Blind Adversarial Audit — `preugschat-1303.5956-tlxf-complexity`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the compiled *LMCS* VoR PDF)
- **Target:** `targets/preugschat-1303.5956-tlxf-complexity/`
- **Primary Source Verified:** Sebastian Preugschat and Thomas Wilke, *Effective Characterizations of Simple Fragments of Temporal Logic Using Carton–Michel Automata*, *Logical Methods in Computer Science* **9**(2:08):1–22 (2013), `doi:10.2168/LMCS-9(2:08)2013` / `doi:10.2168/LMCS-9(2:8)2013`, `https://lmcs.episciences.org/909/pdf` (22 pp., `CC-BY-ND 2.0` verified p. 22; SHA-256 byte-for-byte identical to `arXiv:1303.5956v1`; extended version of *FoSSaCS 2012*, no paywalled journal extension).
- **Verdict:** **`PASS` (Pass 2 — all Pass-1 blocking defects and polish items resolved)**

---

## 1. Pass-2 Resolution Check

All Pass-1 blocking defects and non-blocking polish items from Pass 1 (`NEEDS_FIX`) were re-audited line by line across the patched `TARGET.md` (47 lines), `PROOF.md` (216 lines), and `verify.py` (685 lines):

1. **Defect 1 (raw `.tex` macros / `\ref{...}` / `.tex` line citations) — RESOLVED:**
   - Grep sweep across `TARGET.md`, `PROOF.md`, and `verify.py` returned zero raw `\ref{...}`, custom macros (`\Next`, `\Eventually`, `\StrictEvent`, `\TL`, `\TLFrag`, `\AutA`, `\AutPhi`, `\ClosQA`, `\Loop`, `\Lan`, `\Sub`), `.tex` filenames/line numbers, or `lem:anchor` tokens.
   - `TARGET.md` quotes Section 10 Open Problem (1) (p. 21) verbatim from the rendered *LMCS* VoR PDF, records the VoR URL (`https://lmcs.episciences.org/909/pdf`), byte-identity to `arXiv:1303.5956v1`, and license (`CC-BY-ND 2.0`, p. 22), preserves bare `status: candidate`, and aligns the general GCMA bound to $\mathrm{NSPACE}(O(\log|Q| + |\mathfrak{F}| + \log|A|))$.
   - All theorem/lemma/proposition/table citations in `TARGET.md` and `PROOF.md` match the compiled *LMCS* **9**(2:08):1–22 (2013) VoR PDF exactly: Lemma 2.2 (p. 4; extended to GCMAs in Section 2.3 p. 4), Lemma 2.4 (Section 2.5 p. 5), Proposition 2.7 (Section 2.8 pp. 7–8), Remark 3.1 (p. 8), Table 1 (p. 10), Theorem 7.1 (pp. 15–16), Theorem 9.1 (p. 19), Proposition 9.2 (pp. 19–20), Theorem 9.3 (p. 20), and Section 10 Open Problem (1) (p. 21).
2. **Defect 2 (false monoid-identity claim on full Cartesian product $M$ in `PROOF.md` §4.1) — RESOLVED:**
   - `PROOF.md` §4.1 now defines
     $$M := \bigl\{(\tau, \nu) \in (Q \to Q) \times (Q \to 2^{\mathfrak{F}}) : \forall q \in Q,\; \{F \in \mathfrak{F} : q \in F \lor \tau(q) \in F\} \subseteq \nu(q)\bigr\},$$
     proves closure under multiplication, associativity, and exact two-sided identity $1_M = (\mathrm{id}_Q, q \mapsto \{F \in \mathfrak{F} : q \in F\}) \in M$ with $\pi(A^*) \subseteq M$, and removes the contradictory parenthetical aside.
3. **Polish items — RESOLVED:**
   - `PROOF.md` L17 cleanly distinguishes atomic negated letters $\neg b$ (VoR §2.8 clause (ii), p. 7, $|\mathrm{sub}(\mathrm{NNF}(\phi))| \le 2|\mathrm{sub}(\phi)|$) from alphabet expansion $\neg a \equiv \bigvee_{b \neq a} b$ (VoR §2.5, p. 5).
   - `PROOF.md` L7 explicitly cites Immerman–Szelepcsényi ($\mathsf{NSPACE}(s) = \mathsf{coNSPACE}(s)$ for $s \ge \log n$).
   - `verify.py` L5 updates the docstring reference to Lemma 2.2.

---

## 2. Mathematical & Proof Soundness Summary

1. **Open problem match (VoR Section 10, Open Problem (1), p. 21):**
   > *(1) Our lower and upper bounds for the complexity of the $\{\mathsf{X}, \mathsf{F}\}$-fragment don't match. What is the exact complexity of this fragment?*
   Exact VoR bounds: Proposition 9.2 (pp. 19–20, `PSPACE`-hard over fixed alphabet $F = A_0 \cup \{c, d, e\}$) and Theorem 9.3 (p. 20, in `E`). Main theorem (`PROOF.md`): deciding expressibility in $\mathrm{TL}_A[\mathsf{X}, \mathsf{F}]$ is **`PSPACE`-complete** (with general GCMA complexity $\mathrm{NSPACE}(O(\log|Q| + |\mathfrak{F}| + \log|A|))$).
2. **Step-by-step audit (`PROOF.md` §§1–6):**
   - **§2 (`ACTIVE` & `EQUIV`):** Active-state closure under $a \cdot \_$, preservation of $\equiv_{\mathcal{A}_\phi}$ and unique anchors $u^\circlearrowleft$ under trimming to $Q'$, and Claim 1 (`ACTIVE(q)` and `¬EQUIV(p, q)` via right-to-left guessing) are airtight, including $\mathfrak{F} = \emptyset$ and $|A| = 1$.
   - **§3 (Pattern `(T4)` in `PSPACE`):** Matches VoR Theorem 7.1(B)(a) & Lemma 7.2 (pp. 15–16) and Remark 3.1 (p. 8) exactly; sequential right-to-left guessing of $z, x, y \in A^+$ is airtight.
   - **§4.1–§4.3 (Transition monoid $M$, syntactic semigroup $S_f \in \mathbf{LJ}_1$, Conjugacy Lemma, Lifted Failure):** Properly works over semigroups $S = \pi(A^+)$ and $S_f = A^+ / {\sim_f}$ (never including $\epsilon$ in $E(S)$ or $E(S_f)$), accurately applies Brzozowski–Simon (1973) / McNaughton (1974) / Zalcstein (1972) on $S(L_c)$ and pseudovariety closure of $\mathbf{LJ}_1$ via $S_f \hookrightarrow \prod_c S(L_c)$ and $S_f \twoheadrightarrow S(L_c)$. Lemmas 2–3 are airtight.
   - **§5–§6 ($w^{2k}$ Idempotent-Lift Lemma & 10-/12-state `NPSPACE` machine):** Lemma 4 (`e = w^{2k}` with $2k \ge 2$ forces $\nu_e(u) = \nu_w(u) \cup \nu_w(v)$ whenever $\tau_w(u) = v = \tau_w(v)$), Lemma 5 (exact 10-state and 12-state witness chains for $exez$ vs. $exexez$ and $exeyez$ vs. $eyexez$, noting $exez, \dots \in A^+$ even when $z = \epsilon$ and automatic $q_1, q_2 \in Q'$ via Claim 2(3)), and Section 6 (`NPSPACE` = `PSPACE` = `coPSPACE`) are airtight.

---

## 3. Verification Runs

- **Target verifier (Pass-2 re-run):** `.venv/bin/python -B -W error -u targets/preugschat-1303.5956-tlxf-complexity/verify.py` -> exit `0` (verbatim stdout):
  ```
  lit_a                |Sub|=1 |Q'|= 2 |Q'/=|= 2 |S|=  2 |Sf|=  2 T4=False LI=True  LC=True 
  F_a                  |Sub|=2 |Q'|= 3 |Q'/=|= 2 |S|=  3 |Sf|=  2 T4=False LI=True  LC=True 
  XF_a                 |Sub|=3 |Q'|= 4 |Q'/=|= 3 |S|=  4 |Sf|=  2 T4=False LI=True  LC=True 
  GF_a                 |Sub|=3 |Q'|= 5 |Q'/=|= 2 |S|=  3 |Sf|=  2 T4=False LI=True  LC=True 
  FG_a                 |Sub|=3 |Q'|= 5 |Q'/=|= 2 |S|=  3 |Sf|=  2 T4=False LI=True  LC=True 
  a_and_XFb            |Sub|=5 |Q'|= 4 |Q'/=|= 3 |S|=  4 |Sf|=  3 T4=False LI=True  LC=True 
  GF_a_and_Xb          |Sub|=6 |Q'|=11 |Q'/=|= 2 |S|= 10 |Sf|=  3 T4=False LI=True  LC=True 
  aUb_abc              |Sub|=3 |Q'|= 4 |Q'/=|= 2 |S|=  5 |Sf|=  3 T4=True  LI=True  LC=False
  one_b_per_d          |Sub|=6 |Q'|=11 |Q'/=|= 3 |S|= 19 |Sf|=  6 T4=True  LI=False LC=False
  a_before_b           |Sub|=7 |Q'|=15 |Q'/=|= 3 |S|= 29 |Sf|=  7 T4=True  LI=False LC=False
  FG_one_b_per_d       |Sub|=7 |Q'|=17 |Q'/=|= 2 |S|= 19 |Sf|=  6 T4=False LI=False LC=False
  FG_a_before_b        |Sub|=8 |Q'|=23 |Q'/=|= 2 |S|= 29 |Sf|=  7 T4=False LI=False LC=False
  aUbXc_abc            |Sub|=7 |Q'|= 7 |Q'/=|= 3 |S|= 11 |Sf|=  5 T4=True  LI=False LC=False
  FG_not_a_bUa         |Sub|=6 |Q'|=17 |Q'/=|= 2 |S|= 19 |Sf|=  5 T4=False LI=True  LC=True 
  FG_b_imp_XnotaUb     |Sub|=8 |Q'|=17 |Q'/=|= 2 |S|= 16 |Sf|=  4 T4=False LI=True  LC=True 
  OK: all exact checks passed. saw_T4=True saw_not_LI=True saw_not_LC=True
  ```
- **AST audit (`verify.py`):** 685 lines, 0 `float`, 0 `complex`, 0 `ast.Div`, 0 `ast.FloorDiv`.
- **Independent zero-shared-code check (`/tmp/audit4_preugschat_independent.py`):** exit `0` (`INDEPENDENT_PREUGSCHAT_AUDIT_PASSED`), directly simulating the Section 6 `NPSPACE` 10-/12-state phase-reachability machine letter-by-letter without building $S$ and matching exact $S_f \in \mathbf{LJ}_1$ on 4 handcrafted GCMAs (including $|A| = 1, m = 0$).
