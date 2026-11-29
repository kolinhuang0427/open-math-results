# Independent Adversarial Audit — `krajicek-1509.03048-gamma-subst`

- **Auditor:** `audit-1` (Pro, independent — read only primary sources `arXiv:1509.03048v1` `main.tex` and published *FoM Sigma* 2016 e15 excerpts via `notes/audit-lit-check.md`, `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-1.md`, and `notes/novelty-gate2-watch-6.md`; ignored author commentary/notes)
- **Audited UTC:** `2026-11-29T03:15:37Z`
- **Primary Source:** Jan Krajíček, *"Consistency of circuit evaluation, extended resolution and total NP search problems"*, `arXiv:1509.03048v1` (10 Sep 2015); published *Forum of Mathematics, Sigma*, Vol. 4, e15 (2016), DOI `10.1017/fms.2016.13`, §4 (*Concluding remarks*, `main.tex` L721–747; *FoM Sigma* p. 12, Open Problem Q2)
- **Verdict:** **PASS** — Unconditional negative resolution (**NO**) of Krajíček (2015/2016) §4 Open Problem Q2 under every sound formalization of $\Gamma(0, s, k)$.

---

## 1. Statement & Published-Version Faithfulness

Verified directly against both `tools/.arxiv_cache/eprint/1509.03048v1/main.tex` and the Gold Open Access published *Forum of Mathematics, Sigma* (2016) Vol. 4, e15 PDF (`notes/audit-lit-check.md`):

1. **Exact Open Problem Q2:** Both `arXiv:1509.03048v1` (`main.tex` L721–747) and the published *FoM Sigma* 2016 e15 (p. 12) pose **verbatim** the question whether $\Gamma(0, s, k)$ (with $n = 0$ inputs) reduces by a clause-substitution to $\Gamma(0, s', k')(C)$ for some $k' = k^{O(1)}$ and some specific 0-input size-$s'$ circuit $C$. (The published journal version did **not** change $n = 0$ to $n > 0$ and did **not** withdraw Q1 or Q2.)
2. **Formalization Clarifications (`PROOF.md` §1, L11–18):** Confirmed directly against both `main.tex` L246–324 and *FoM Sigma* pp. 3–5 that all three clerical omissions in $\gamma 1$–$\gamma 4(a)$ (untied $\mathbf{p}_{3r-2}, \mathbf{p}_{3r-1}, \mathbf{p}_{3r}$; missing $j = 0$ in $\gamma 4(a)$; missing tautology guard / surviving-literal transfer in $\gamma 4(a)$) persist in the published 2016 paper (which also adds *"We also allow that both a variable and its negation occur in a clause"* on p. 3, directly matching `PROOF.md`'s **Way B**). `PROOF.md` explicitly handles both sound repairs (**Way A** and **Way B**, and in fact the same induction works for any sound formalization of resolution), under which Lemma 1.1 (UNSAT) and Theorem 2.1 both hold.
3. **Quantifier Faithfulness:** `PROOF.md` allows $C$, $s' \le k'/3$, $k' \le k^c$, and the clause-substitution $\sigma_2$ (with no width restriction beyond the automatic $2|X| = O(k^2)$ cap) to be completely non-uniform per $(s, k)$.

---

## 2. Adversarial Line-by-Line Proof Audit

- **Lemma 1 (Variables & Antecedent Width):** For $s \ge 1, k \ge 3s$, $\Gamma(0, s, k)$ has $(2s+1)k + k \cdot t = O(k^2)$ variables ($t = \lceil 3\log_2 k \rceil$). In $\Gamma' = \Gamma(0, s', k')(C)$, every remaining clause ($\gamma 3, \gamma 4, \gamma 5$) has at most $t' + 1$ variables in its antecedent ($\gamma 3, \gamma 4(c)$: $\le t'$; $\gamma 4(a), \gamma 4(b)$: $\le t' + 1$; $\gamma 5$: $1$). **Airtight.**
- **Lemma 2 (Constant-Depth Derivation of $\sigma_2(\Gamma')$ from $\Delta$):**
  - Every clause-substitution $\sigma_2$ from $X$ to $Y$ automatically satisfies $|L_y| \le 2|X| = O(k^2)$.
  - For each $D \in \Gamma'$, $\sigma_2(D)$ is a depth-$2$ DNF of size $O(k^2 k')$.
  - Case (a) (1-axiom) is a depth-$2$ tautology of size $O(k^2 k')$.
  - Case (b) ($\Pi, \bigvee E \to \bigvee F, \Sigma$ with $E \subseteq F$) is equivalent to $(\bigwedge_{\lambda \in E} \neg \lambda) \lor (\bigvee_{\mu \in F} \mu) \lor \cdots$, derived in depth $2$ and size $O(|E|\cdot|F|) = O(k^4)$ from $\{\neg \lambda \lor \lambda : \lambda \in E\}$.
  - Case (c) ($\sigma_2(D)$ contains a clause $A \in \Delta$ as a subset of its top-level literals — necessary for search-problem soundness `main.tex` L524–529): every clause of the CNF distribution ($\le \prod_{a=1}^e |L_{\ell_a}| \le (2|X|)^{t'+1} = k^{O(\log k')}$ clauses) contains $A \in \Delta$, and factoring back one antecedent position $a = e, \dots, 1$ at a time derives $\sigma_2(D)$ from $\Delta$ in depth $\le 3$ and size $k^{O(\log k')} \cdot k'$. *(Remark: directly weakening $A$ to $\sigma_2(D)$ in Frege even gives polynomial size $O(k^2 k')$, so `PROOF.md`'s quasipolynomial bound is conservative and completely valid.)*
- **Lemma 3 (Constant-Depth Pullback Refutation of $\Gamma(0, s, k)$):**
  - Because $C$ is a **0-input** size-$s'$ circuit, it has a unique deterministic evaluation $v \in \{0, 1\}^{s'}$, and $T(v) = \{0\} \cup \{r : v_r = 1\} \cup \{-r : v_r = 0\}$ hits every clause of $\mathrm{Def}_C^{0, s'}$ ($u \le 3s'$), making $C_u := \bigvee_{i \in T(v)} \sigma_2(q^u_i) \equiv 1$ for $u \le 3s'$.
  - Depth check: $C_u$ is a depth-$1$ disjunction over $X$; $\Phi_{u, \ab}$ is depth-$2$ CNF; $\neg \Phi_{u, \ab} \lor C_u$ is depth-$2$ DNF.
  - Checked all four induction cases ($\gamma 3$, $\gamma 4(c)$, $\gamma 4(b)$, and $\gamma 4(a)$ under both Way A and Way B, for both $v_r = 1$ and $v_r = 0$): cutting the $s' + 1$ depth-$1$ disjuncts $\sigma_2(q^e_j)$ against $C_e$ keeps every intermediate formula at depth $\le 3$ and derives $\Phi_{u, \ab} \to C_u$.
  - Eliminating $\mathbf{p}_u$ across all $2^{t'} \le (k')^3$ assignments $\ab \in \{0, 1\}^{t'}$ via bottom-up cuts on $\sigma_2(p_{u, m+1})$ derives $C_u$ in depth $\le 3$.
  - Cutting $C_{k'}$ against $\Delta \vdash \neg \sigma_2(q^{k'}_i)$ ($i \in T(v)$, from $\gamma 5$) derives $\bot$ in depth $d_0 \le 4$ and total size $k^{O(\log k)}$. *(Remark: taking $\sigma_2 = \mathrm{id}$ even yields an $O((k')^5)$-size **Resolution** refutation of $\Gamma(0, s', k')(C)$ for every fixed 0-input circuit $C$, also refuting Q1 of Krajíček 2015/2016.)*
- **Main Theorem (Pullback via Theorem 2.1 to $\mathrm{PHP}_n$):**
  - $\mathrm{PHP}_n$ ($n+1$ pigeons, $n$ holes, $N = n(n+1)$ variables, width $n$) has polynomial-size $\mathrm{ER}$ refutations (Cook 1976 / Buss 1987; minor non-fatal citation slip at L28/L76 writing "Cook 1975" for Cook 1976 alongside Buss 1987).
  - Krajíček's Theorem 2.1 (`main.tex` L397–404; *FoM Sigma* p. 7) reduces $\mathrm{PHP}_n$ to $\Gamma(0, s, k)$ ($k = O(Nm) = \mathrm{poly}(n)$, $s \le k/3$) via a clause-substitution $\sigma_1$ of width $\le n$. Verified directly against `main.tex` L420–506 that Theorem 2.1 holds under both Way A and Way B (using a tautology-free ER refutation of $\mathrm{PHP}_n$) and with $j = 0$ included in $\gamma 4(a)$ (where $E_u = E_e \cup E_f$ puts all three $j = 0$ clauses into Case (b)).
  - *(Minor non-fatal parenthetical note at `PROOF.md` L78: under the $j = 0$ fix in $\gamma 4(a)$, $\sigma_1(q^u_0)$ enters the antecedent in $\gamma 4(a)$ as well as $\gamma 4(b)$ — still under Case (b) — and Case (b) sequents of width $\le n$ take depth $2$ and size $O(n^2)$, rather than $O(n)$, which leaves the total proof size $2^{O(\log^2 n)}$ and depth $d \le 5$ completely unaffected.)*
  - Applying $\sigma_1$ to the depth-$d_0$ refutation of $\Gamma(0, s, k)$ gives a depth-$d$ ($d \le 5$) $\mathsf{AC}^0$-Frege refutation of $\mathrm{PHP}_n$ of size $2^{O(\log^2 n)}$, contradicting Pitassi–Beame–Impagliazzo (1993) / Krajíček–Pudlák–Woods (1995) ($2^{\Omega(n^{\epsilon_d})}$). **Airtight.**

---

## 3. Verification & Novelty

- **Target `verify.py`:** Re-ran `.venv/bin/python targets/krajicek-1509.03048-gamma-subst/verify.py` -> exited `0`, printed `PASS` (exact PySAT UNSAT verification of all base cases, exhaustive $2^t$ inductive transitions, and final contradiction on 6 fixed circuits across $(s, k) \in \{(1, 4), (1, 5), (2, 7), (2, 8), (3, 10)\}$ under both `wayA` and `wayB`).
- **Independent checker (`notes/check-check-1.md`):** **PASS** (independent pure-Python DPLL script `notes/indep_check_check-1.py` passed).
- **Gate 2 Novelty (`notes/novelty-gate2-watch-6.md`) & Independent Published-Version/Citation Audit (`notes/audit-lit-check.md`):** Both **PASS** — inspected published *FoM Sigma* 2016 e15, Krajíček's homepage/bibliography/post-2015 preprints, 30 Semantic Scholar / 32 OpenAlex citing records (Beckmann–Buss 2017, Goldberg–Papadimitriou 2018, Arteche–Khaniki–Pich–Santhanam 2024, Khaniki 2024), arXiv, ECCC, `isitsolved.com`, and local snapshots; zero prior settlements found.

---

## 4. Final Ruling

**PASS.** Ready for fresh Gate 3 novelty check (<1h before report) and handoff to `@coordinator`.
