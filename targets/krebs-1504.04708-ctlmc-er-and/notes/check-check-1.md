# Gate 1+2 Independent Verification Report — `targets/krebs-1504.04708-ctlmc-er-and/` (`check-1`)

**Verdict:** **PASS** (`0` blockers, `0` nits requiring edits).

---

## 1. Gate 1 — Primary Source & Settlement Alignment

Checked `targets/krebs-1504.04708-ctlmc-er-and/TARGET.md` and `PROOF.md` directly against the `.tex` members of `tools/.arxiv_cache/eprint/1504.04708.src` (`Preliminaries.tex`, `remainingOperators.tex`, `conclusion.tex`, `Appendix-ER.tex`):

- **Kripke models & CTL semantics (`Preliminaries.tex L22–54, L65`):**
  - `L22–24`: Kripke model $(W, R, \xi)$ has finite $W$ and total transition relation $R \colon W \to W$ ($\forall w \in W\ \exists w' \in W: wRw'$).
  - `L29, L51`: Infinite paths $\pi = \pi[1]\pi[2]\cdots \in \Pi(w)$ are $1$-indexed; $\mathcal{M}, w \models \psi \ER \varphi \iff \exists \pi \in \Pi(w)\ \forall k \ge 1: \mathcal{M}, \pi[k] \models \varphi \text{ or } \exists i < k: \mathcal{M}, \pi[i] \models \psi$.
  - `L65`: Dual identity $\psi \AU \varphi \equiv \neg(\neg \psi \ER \neg \varphi)$.
- **Open problems settled (`remainingOperators.tex L15–32`, `conclusion.tex L42`):**
  - `remainingOperators.tex L15–32` (`Theorem \ref{ER-fingerprint}`): establishes $\mathrm{CTLMC}\{\ER, B\}$ is $\mathrm{LOGCFL}$-hard for $B \supseteq \{\land\}$, $\mathrm{LOGCFL}$-complete for $B = \emptyset$, and in $\P$ for $B = \{\land\}$, stating *"A result with matching upper and lower bounds yet remains open."*
  - `conclusion.tex L42`: explicitly lists $\mathrm{CTLMC}\{\ER, \land\}$ and its dual $\mathrm{CTLMC}\{\AU, \lor\}$ as open cases.
- **Hardness reduction without $\top$ (`Appendix-ER.tex L213–262`):**
  - `Theorem \ref{thm:ctlmc-ER-LOGCFL-hard}` logspace-reduces $\ASAGAPtwooutonein_{\log}$ to $\mathrm{CTLMC}\{\ER\}$ via formulas $\phi_i$ (`L241–248`) constructed strictly from atomic propositions ($t, s_i, s_i^l, s_i^r$) and $\ER$, with **no $\top$ constant**, confirming `PROOF.md L95–96`.
- **Base paper algorithm (`Appendix-ER.tex L273–430`):**
  - Original $\mathrm{CTLMC}\{\ER\} \in \mathrm{LOGCFL}$ proof reduces to a unique atomic right form $\langle \alpha_1, \dots, \alpha_m, \beta \rangle$ with atomic $\beta$. Extending to $\{\ER, \land\}$ requires replacing single-atom $\beta$ with the finite local-proposition obligation set $\mathrm{Loc}(\theta)$ (`PROOF.md §2`).

---

## 2. Gate 2 — Mathematical Audit of `PROOF.md` (`L1–96`)

- **Local obligation $\mathrm{Loc}(\theta)$ & Lemma 1–2 (`L26–54`):**
  - $\mathrm{Loc}(\top) = \emptyset$, $\mathrm{Loc}(p) = \{p\}$, $\mathrm{Loc}(\theta_1 \land \theta_2) = \mathrm{Loc}(\theta_1) \cup \mathrm{Loc}(\theta_2)$, $\mathrm{Loc}(\theta_1 \ER \theta_2) = \mathrm{Loc}(\theta_2)$.
  - **Lemma 1(a)** (Step-1 necessity) holds by structural induction (`k=1` in $\theta_1 \ER \theta_2$ forces $\pi[1] \models \theta_2$ because $\{i : 1 \le i < 1\} = \emptyset$).
  - **Lemma 1(b)** (Prepending closure along $(w, u) \in R$) holds by structural induction: in the $\alpha \ER \beta$ case, $u = \pi'[1] \models \beta$, $(w, u) \in R$, and $w \models_{\mathrm{loc}} \alpha \ER \beta = \mathrm{Loc}(\beta)$ imply $\mathcal{M}, w \models \beta$ by IH, while $k \ge 2$ shifts indices $j \mapsto j+1$.
  - **Lemma 2** (Infinite local-path lifting) holds by structural induction: an infinite suffix $\pi_{\ge k} \in \Pi(\pi[k])$ satisfies $\beta$ at every step, witnessing $\alpha \ER \beta$ without needing $\alpha$.
- **Theorem 1: Finite-Path Collapse (`L57–70`):**
  - $(\Rightarrow)$: If $\forall k \ge 1, \pi[k] \models \theta$, Lemma 1(a) gives Case A ($r = |W|+1$). Otherwise let $k_0 \ge 1$ be least with $\pi[k_0] \not\models \theta$; $k_0 \ge 2$ since no $1 \le i < 1$ exists, and $\ER$ yields $1 \le i < k_0$ with $\pi[i] \models \gamma \land \theta$ and $\pi[1..i] \models_{\mathrm{loc}} \theta$. If $i \ge |W|+1$ truncate at $r = |W|+1$ (Case A); if $i \le |W|$ take $r = i$ (Case B).
  - $(\Leftarrow)$: Case A yields a cycle repetition $1 \le a < b \le |W|+1$ inside $\mathrm{Loc}(\theta)$ whose lasso unrolling lifts via Lemma 2; Case B uses backward induction via Lemma 1(b) so $\theta$ holds on $\pi[1..r]$ and $\gamma$ holds at $r$, then any infinite continuation $\tilde{\pi} \in \Pi(\pi[r])$ (guaranteed by totality of $R$) satisfies $\ER$ for all $k > r$ via index $i = r < k$.
- **Theorem 2: $\mathrm{CTLMC}\{\ER, \land\} \in \mathrm{LOGCFL}$ (`L74–90`):**
  - Under standard fully parenthesized binary-subformula syntax (`(A op B)`), $x \in \mathrm{Loc}(\theta)$ holds iff no $\ER$ token $e \in (x, R_\theta]$ has enclosing balanced pair $[l_e, r_e] \subseteq [L_\theta, R_\theta]$ with $l_e < x < e$, decidable deterministically in $O(\log N)$ workspace by counting nesting depth from $e$.
  - Recursive `NAuxPDA` `check(M, s, u)` explores Case A ($0$ recursive calls) or Case B ($2$ sequential calls to $\gamma$ and $\theta$ at the same state $v_r$, popping the first frame before pushing the second). Every accepting/non-repeating execution visits each syntax-tree node of $\varphi$ at most once: total calls $\le |\varphi|$, stack depth $\le |\varphi|$, frame size $O(\log N)$ bits $\implies \mathrm{LOGCFL} = \mathrm{SAC}^1$. Combined with `Theorem \ref{ER-fingerprint}` (`remainingOperators.tex L20`), $\mathrm{CTLMC}\{\ER, \land\}$ is $\mathrm{LOGCFL}$-complete.
- **Corollary 1: Dual $\mathrm{CTLMC}\{\AU, \lor\}$ $\mathrm{LOGCFL}$-completeness (`L92–96`):**
  - Fresh proposition $p_\bot \notin \overline{\xi}(w)$ and map $\overline{\top} := p_\bot$, $\overline{p} := p$, $\overline{\psi_1 \lor \psi_2} := \overline{\psi_1} \land \overline{\psi_2}$, $\overline{\psi_1 \AU \psi_2} := \overline{\psi_1} \ER \overline{\psi_2}$ with $\overline{\xi}(w) = \mathrm{Prop}(\psi) \setminus \xi(w)$ satisfies $\mathcal{M}, w \models \psi \iff \overline{\mathcal{M}}, w \not\models \overline{\psi}$ in logspace; closure $\mathrm{LOGCFL} = \mathrm{coLOGCFL}$ places $\mathrm{CTLMC}\{\AU, \lor\} \in \mathrm{LOGCFL}$.
  - `Theorem \ref{thm:ctlmc-ER-LOGCFL-hard}` reduces $\ASAGAPtwooutonein_{\log}$ to $\top$-free $\mathrm{CTLMC}\{\ER\}$, which dualizes ($\ER \mapsto \AU$, $\xi \mapsto \overline{\xi}$) in logspace to $\overline{\mathrm{CTLMC}\{\AU\}}$, giving $\mathrm{LOGCFL}$-hardness of $\mathrm{CTLMC}\{\AU, \lor\}$ under $\mathrm{LOGCFL} = \mathrm{coLOGCFL}$.

---

## 3. Blind Independent Verification (`notes/indep_check_check-1.py`) & Author Verifier (`verify.py`)

Both scripts were run after writing/reading with `PYTHONDONTWRITEBYTECODE=1` and inspected via AST for floating-point constants, `/` division, and `random` imports (`0` `__pycache__` files left behind).

### 3.1 Blind Independent Verifier (`notes/indep_check_check-1.py`, 692 lines)
Written and executed strictly before reading `verify.py`:
- Command: `PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/krebs-1504.04708-ctlmc-er-and/notes/indep_check_check-1.py`
- Output:
  - `[1/4] Direct ER semantics + Lemma 1 & 2 PASS: lasso=9660, lemma1=11340, lemma2=434`
  - `[2/4] Theorem 1 + NAuxPDA + Loc scan PASS: loc_scans=903, collapse=21604, nauxpda=21604`
  - `[3/4] Corollary 1 duality PASS: checks=4464`
  - `[4/4] LCG stress test PASS: stress_er=555, stress_au=555`
  - `ALL INDEPENDENT CHECKS PASSED`
- Resources & AST: `2.58 real` (`1.22 user`, `0.19 sys`), `20,774,912` B max RSS (`~19.8 MiB`), `exit 0`; AST purity: `{'floats': [], 'divs': [], 'random': []}`.

### 3.2 Author Verifier (`verify.py`, 474 lines)
Read in full (`L1–474`) and executed after `indep_check_check-1.py` passed:
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/krebs-1504.04708-ctlmc-er-and/verify.py`
- Output:
  - `Suite 0 PASS: exact semantics, Lemma 1(a)-(b), Lemma 2, and O(log N) Loc scanner verified.`
  - `Suite 1 PASS: 6153 exhaustive {ER, AND} state-formula pairs verified against GFP and NAuxPDA bounds.`
  - `Suite 2 PASS: 400 {AU, OR} models/formulas (1611 state checks) matched dual {ER, AND} complement + NAuxPDA.`
  - `Suite 3 PASS: 600 LCG Kripke models (|W|=2..10, depth<=5, 3626 state checks) -> 0 mismatches.`
  - `ALL VERIFICATION SUITES PASS (elapsed_ms=439)`
- Resources & AST: `0.51 real` (`0.33 user`, `0.04 sys`), `19,709,952` B max RSS (`~18.8 MiB`), `exit 0`; AST purity: `{'floats': [], 'divs': [], 'random': []}`.
