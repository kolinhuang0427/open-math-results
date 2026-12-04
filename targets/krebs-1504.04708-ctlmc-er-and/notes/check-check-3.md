# Independent Gate 1+2 Check (`check-3`): `targets/krebs-1504.04708-ctlmc-er-and/`

- **Checked by:** `check-3` (`2026-12-02`)
- **Primary source verified:** `tools/.arxiv_cache/eprint/1504.04708_dir/1504.04708.tex` (`arXiv:1504.04708v1`, Andreas Krebs, Arne Meier, & Martin Mundhenk, *"The model checking fingerprints of CTL operators"*, Conclusion `L5348` & Theorem `\ref{ER-fingerprint}` `L6276–6293`, semantics `L6066–6140`, `Algorithm \ref{algo:ER}` `L1546–1562`, `Theorem \ref{thm:ctlmc-ER-LOGCFL-hard}` `L1346–1395`; *TIME 2015* `DOI:10.1109/time.2015.13`; *Acta Informatica* **56**:487–519, 2019, `DOI:10.1007/s00236-018-0326-9`)
- **Target & Proof files:** `targets/krebs-1504.04708-ctlmc-er-and/TARGET.md` (`L1–40`), `PROOF.md` (`L1–96`), `verify.py` (`L1–474`), `notes/novelty-gate2-watch-6.md` (`L1–14`), `notes/watch-5-prior-art.md`
- **Verdict:** **PASS** (`0` blockers, `0` nits)

---

## 1. Statement Faithfulness (Verbatim Check vs. `1504.04708.tex`)

1. **Kripke Model & CTL Syntax/Semantics (`L6066–6140`) vs. `PROOF.md L5–16`:**
   - Total transition relation $R \subseteq W \times W$, infinite paths $\Pi(w)$, syntax including $\top$ (`\true` in `L6071`), exact existential release semantics $\mathcal{M}, w \models \psi \, \mathrm{ER} \, \varphi \iff \exists \pi \in \Pi(w) \forall k \ge 1: (\mathcal{M}, \pi[k] \models \varphi \text{ or } \exists i < k: \mathcal{M}, \pi[i] \models \psi)$ (`L6113`), and dual $\psi \, \mathrm{AU} \, \varphi \equiv \neg(\neg \psi \, \mathrm{ER} \, \neg \varphi)$ (`L6127`) match `1504.04708.tex` verbatim.
2. **Open Problem Statement (`Theorem \ref{ER-fingerprint}` `L6276–6293`, Conclusion `L5348`) vs. `TARGET.md L14–23`:**
   - Verbatim match: `CTLMC{ER, \land}` (`LOGCFL`-hard, previously in `P`) and its dual `CTLMC{AU, \lor}` are settled unconditionally as **`LOGCFL`-complete** (`= SAC^1`); the remaining open pair `CTLMC{EF, \oplus}` / `CTLMC{AG, \oplus}` (`L5348`), non-peer-review status, and paywalled Springer/IEEE VoR PDF gaps are honestly disclosed (`TARGET.md L31–35`).

---

## 2. Proof Audit (`PROOF.md L1–96`)

1. **Lemma 1 (Step-1 Necessity & Prepending Closure, `L32–46`) & Lemma 2 (Infinite Local-Path Lifting, `L48–53`):**
   - Sound. Simultaneous structural induction proves $\mathcal{M}, w \models \theta \implies w \models_{\mathrm{loc}} \theta$ and $(v_1, v_2) \in R, \mathcal{M}, v_2 \models \theta, v_1 \models_{\mathrm{loc}} \theta \implies \mathcal{M}, v_1 \models \theta$ (using $k = 1$ emptiness of $\{1 \le i < 1\}$ for $\mathrm{ER}$ base step and path prepending $v_1 \cdot \pi_2$ for $k \ge 2$). Infinite local-path lifting holds trivially by structural induction on $\theta$.
2. **Theorem 1 (Finite-Path Collapse, `L59–70`):**
   - Sound. For $(\Rightarrow)$, either $\theta$ holds everywhere on $\rho$ (yielding Case A prefix of length $|W| + 1$) or at minimal $k^* \ge 2$ with $\rho[k^*] \not\models \theta$, some $1 \le r_0 < k^*$ satisfies $\rho[r_0] \models \gamma$; cycle excision strictly inside $\rho[1..r_0]$ keeps $\pi[1] = w_0$, preserves the endpoint state $\pi[r] = \rho[r_0]$ (if $b = r_0$, $\rho[a] = \rho[r_0]$), and yields $1 \le r \le |W|$ satisfying Case B. For $(\Leftarrow)$, Case A repeats the pigeonhole cycle and applies Lemma 2, while Case B propagates $\theta$ backward from $\pi[r]$ via Lemma 1(b) and extends $\pi[1..r]$ using totality of $R$.
3. **Theorem 2 (`CTLMC{ER, \land} \in LOGCFL`, `L76–91`) & Corollary 1 (`CTLMC{AU, \lor}`, `L93–96`):**
   - Sound. Balanced-parenthesis `Loc(\theta)` checking uses $O(\log N)$ deterministic worktape space without the pushdown stack (`x` lies in a left child of an enclosing `ER` token `e > x` iff `l_e < x < e` inside `[L_\theta, R_\theta]`). The `NAuxPDA` algorithm `check(M, s, u)` visits each subformula node of $\varphi$ at most once along any execution (`total_calls <= |\varphi|`, `stack_depth <= |\varphi|`, polynomial time).
   - Complement-duality (`\overline{\top} := p_\bot` with $p_\bot \notin \overline{\xi}(w)$) computes a logspace reduction from `CTLMC{AU, \lor}` to $\overline{\mathrm{CTLMC}\{\mathrm{ER}, \land\}}$; since `Theorem \ref{thm:ctlmc-ER-LOGCFL-hard}` (`L1347–1395`) uses no $\top$, the same map gives `LOGCFL`-hardness via $\mathrm{LOGCFL} = \mathrm{coLOGCFL}$ (Borodin–Cook–Dymond–Ruzzo–Tompa 1989).

---

## 3. Independent & Author Verification Runs

1. **Blind Independent Verifier (`notes/indep_check_check-3.py`, written before reading `verify.py`):**
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/krebs-1504.04708-ctlmc-er-and/notes/indep_check_check-3.py`
   - Output:
     - `Suite 0 (O(log N) Loc scan, Lemma 1(a)-(b), Lemma 2): 64738 checks PASS`
     - `Suite 1 (144 total |W|=2 models x all <=2-op ER/and + NAuxPDA): 68256 checks PASS` (verified against both GFP and independent reachable-lasso/cycle evaluator, checking `total_calls <= f.size()` and `max_stack_depth <= f.size() + 1`)
     - `Suite 2 (300 LCG |W|=2..10 ER collapse & AU<->ER duality): 10746 checks PASS` (both `ER` collapse and `AU` least-fixpoint vs. dual `ER` on complemented model $\overline{\mathcal{M}}$)
     - `INDEP_CHECK_3_KREBS_1504_04708_PASS (2935 ms)`
   - Resources: `3.29 real`, `24068096` bytes max RSS (`~23 MB`), `exit 0`.
   - AST audit: `lines=504 floats=0 div=0 floordiv=0 random=0`.

2. **Author Verifier (`verify.py`):**
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/krebs-1504.04708-ctlmc-er-and/verify.py`
   - Output:
     - `Suite 0 PASS: exact semantics, Lemma 1(a)-(b), Lemma 2, and O(log N) Loc scanner verified.`
     - `Suite 1 PASS: 6153 exhaustive {ER, AND} state-formula pairs verified against GFP and NAuxPDA bounds.`
     - `Suite 2 PASS: 400 {AU, OR} models/formulas (1611 state checks) matched dual {ER, AND} complement + NAuxPDA.`
     - `Suite 3 PASS: 600 LCG Kripke models (|W|=2..10, depth<=5, 3626 state checks) -> 0 mismatches.`
     - `ALL VERIFICATION SUITES PASS (elapsed_ms=478)`
   - Resources: `0.54 real`, `19873792` bytes max RSS (`~19 MB`), `exit 0`.
   - AST audit: `lines=474 floats=0 div=0 floordiv=0 random=0`.

3. **Gate 2 & Prior-Art Status:**
   - `notes/novelty-gate2-watch-6.md` (`2026-12-02T23:18..23:55Z`) and `notes/watch-5-prior-art.md` (`2026-12-03T00:25:00Z`) are both present and record **PASS**.
