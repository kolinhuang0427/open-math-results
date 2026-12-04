# Blind Pro Gate 3 Adversarial Audit (`attack-6`) — `targets/krebs-1504.04708-ctlmc-er-and/`

- **Auditor:** `attack-6` (Gemini Pro Next, blind Gate 3)
- **Date (UTC):** `2026-12-04T17:06:49Z`
- **Target:** [`targets/krebs-1504.04708-ctlmc-er-and/`](file:///Users/kolinhuang/Documents/open-math/targets/krebs-1504.04708-ctlmc-er-and/TARGET.md) (`TARGET.md`, `PROOF.md`, `verify.py`, plus prior receipts `notes/check-check-1.md`, `notes/check-check-3.md`, `notes/watch-5-prior-art.md`, `notes/novelty-gate2-watch-6.md`)
- **Primary Source Verified Verbatim:** `tools/.arxiv_cache/eprint/1504.04708_dir/1504.04708.tex` (`arXiv:1504.04708v1`: `L1340–1564` `Theorem \ref{thm:ctlmc-ER-LOGCFL-hard}` & `Algorithm \ref{algo:ER}`, `L5330–5370` Conclusion, `L6060–6152` Preliminaries, `L6268–6315` `Theorem \ref{ER-fingerprint}`; post-acceptance `arXiv:1504.04708v2` / *Acta Informatica* **56**:487–519, 2019 cross-checked via `notes/watch-5-prior-art.md` and independent web search).
- **Verdict:** **PASS** (`0` blocking defects; `1` tiny optional cosmetic phrasing note at `PROOF.md L43`).

---

## 1. Primary-Source Fidelity & Exact Semantics Audit

Inspected `tools/.arxiv_cache/eprint/1504.04708_dir/1504.04708.tex` directly:
1. **Syntax & Kripke model (`L6068–6114`):** Total transition relation $R \subseteq W \times W$, finite $W$ ($w_0 \in W \implies |W| \ge 1$), 1-indexed infinite paths $\Pi(w)$ ($\pi = \pi[1]\pi[2]\cdots$, $\pi[1] = w$), grammar includes $\top$ (`\true` at `L6071, L6102`) and omits $\bot$ (commented out at `L6103`), and exact semantics:
   - $\mathcal{M}, w \models \psi \, \mathrm{ER} \, \varphi \iff \exists \pi \in \Pi(w)\,\forall k \ge 1:\, (\mathcal{M}, \pi[k] \models \varphi \text{ or } \exists\, 1 \le i < k:\, \mathcal{M}, \pi[i] \models \psi)$ (`L6113`).
   - Dual identity $\psi \, \mathrm{AU} \, \varphi \equiv \neg(\neg \psi \, \mathrm{ER} \, \neg \varphi)$ (`L6127`), negating directly to `PROOF.md L14`.
   - Combined complexity $\mathrm{CTLMC}\{T\}$ on $(\mathcal{M}, w_0, \varphi)$ (`L6134–6139`).
2. **Exact Open Problem Statement (`L6276–6293`, `L5348`):**
   - `Theorem \ref{ER-fingerprint}` (`L6276–6284`) establishes $\mathrm{LOGCFL}$-hardness for $B \supseteq \{\land\}$ and $\mathrm{LOGCFL}$-completeness for $B = \emptyset$, explicitly leaving $\mathrm{CTLMC}\{\mathrm{ER}, \land\}$ (`L6291–6293`) and its dual $\mathrm{CTLMC}\{\mathrm{AU}, \lor\}$ (`L5348`) open between $\mathrm{LOGCFL}$ and $\mathrm{P}$.
   - `Theorem \ref{thm:ctlmc-ER-LOGCFL-hard}` (`L1346–1395`, formulas `L1374–1380`) uses only atomic propositions ($t, s_i, s_i^l, s_i^r$) and $\mathrm{ER}$, with **no $\top$ constant**, confirming `PROOF.md L96` verbatim.
   - Out-of-scope pair $\mathrm{CTLMC}\{\mathrm{EF}, \oplus\}$ / $\mathrm{CTLMC}\{\mathrm{AG}, \oplus\}$ and paywalled *Acta Informatica* 2019 / *TIME 2015* PDF access boundaries are transparently disclosed (`TARGET.md L31–35`).

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md L1–96`)

1. **`Loc(\theta)` & Lemma 1 (Step-1 Necessity & Prepending Closure, `L28–46`) — SOUND:**
   - Structural induction on $\theta \in \{\top, p, \theta_1 \land \theta_2, \theta_1 \, \mathrm{ER} \, \theta_2\}$ is complete and rigorous.
   - Base cases ($\top, p$) and conjunction ($\land$) distribute over $\mathrm{Loc}(\theta_1 \land \theta_2) = \mathrm{Loc}(\theta_1) \cup \mathrm{Loc}(\theta_2)$ cleanly.
   - Existential Release ($\theta_1 \, \mathrm{ER} \, \theta_2$): part (a) sets $k = 1$ (since $\{1 \le i < 1\} = \emptyset$) to force $\mathcal{M}, w \models \theta_2$, hence $w \models_{\mathrm{loc}} \theta_2 = \mathrm{Loc}(\theta_1 \, \mathrm{ER} \, \theta_2)$; part (b) applies IH(b) on $\theta_2$ across $(v_1, v_2) \in R$ and prepends $v_1$ to a witness path $\pi_2 \in \Pi(v_2)$ (valid also when $v_1 = v_2$), shifting $i \mapsto i+1$ for $k \ge 2$.
   - *(Non-blocking cosmetic note at `L43`: "By (a) at $v_2$, we have $\mathcal{M}, v_2 \models \theta_2$" refers to the $k=1$ step inside the proof of part (a) at `L42` rather than the conclusion of Lemma 1(a) itself; completely clear and mathematically sound.)*
2. **Lemma 2 (Infinite Local-Path Lifting, `L48–53`) — SOUND:**
   - Structural induction on $\theta$ cleanly lifts $\forall j \ge 1:\, \pi[j] \models_{\mathrm{loc}} \theta$ to $\forall j \ge 1:\, \mathcal{M}, \pi[j] \models \theta$ via suffix paths $\pi^{(j)} \in \Pi(\pi[j])$ for $\theta_1 \, \mathrm{ER} \, \theta_2$.
3. **Theorem 1 (Finite-Path Collapse, `L59–70`) — SOUND:**
   - $(\Rightarrow)$: Subcase 1 ($\theta$ everywhere) truncates at $r = |W|+1$ (Case A). Subcase 2 finds least $k^*$ with $\rho[k^*] \not\models \theta$ (necessarily $k^* \ge 2$ by $k = 1$ semantics), picks least $1 \le r_0 < k^*$ with $\rho[r_0] \models \gamma$, and excises repeated-state cycles inside $\rho[1..r_0]$ preserving both endpoints $\pi[1] = w_0$ and $\pi[r] = \rho[r_0]$ ($1 \le r \le |W|$, including $r = 1$ and $|W| = 1$) to obtain Case B.
   - $(\Leftarrow)$: Case A ($r = |W|+1$) extracts a pigeonhole cycle $\pi[a] = \pi[b]$ ($1 \le a < b \le |W|+1$), unrolls $\pi[1..a-1](\pi[a..b-1])^\omega$ inside $\mathrm{Loc}(\theta)$, and invokes Lemma 2. Case B ($1 \le r \le |W|$) propagates $\mathcal{M}, \pi[j] \models \theta$ backward from $j = r$ to $1$ via Lemma 1(b) and extends $\pi[1..r]$ arbitrarily via totality of $R$; $k \le r$ uses $\theta$, $k > r$ uses $r < k$ with $\mathcal{M}, \pi[r] \models \gamma$.
4. **Theorem 2 ($\mathrm{CTLMC}\{\mathrm{ER}, \land\}$ $\mathrm{LOGCFL}$-complete, `L76–91`) — SOUND:**
   - **Balanced-parenthesis $O(\log N)$ `Loc` scan (`L79`):** Under fully parenthesized infix syntax `(\varphi op \varphi)`, an atomic occurrence at $x \in [L_\theta, R_\theta]$ contributes to $\mathrm{Loc}(\theta)$ iff no $\mathrm{ER}$-token $e \in (x, R_\theta]$ has minimal enclosing balanced pair $[l_e, r_e] \subseteq [L_\theta, R_\theta]$ with $l_e < x < e$ (equivalently, $x$ never lies in a left child of an $\mathrm{ER}$ inside $\theta$), correctly handling duplicate propositions (e.g. $p \, \mathrm{ER} \, p$) and strict subformulas embedded inside larger formulas using only $O(\log N)$ worktape depth counters (zero stack usage).
   - **`NAuxPDA` execution & resource bounds (`L81–91`):** Step 3 matches Theorem 1's Cases A and B verbatim (including $\ell = 1$). Under continuation-passing stack discipline, each syntax-tree node of $\varphi$ is visited at most once along every execution path: total recursive calls $\le |\varphi|$, stack frames $\le |\varphi|$ (hence $O(|\varphi| \log N)$ binary pushdown symbols), deterministic worktape $O(\log(|W| + |\varphi|))$ bits, and polynomial runtime on every branch. By Sudborough (1978), $\mathrm{CTLMC}\{\mathrm{ER}, \land\} \in \mathrm{LOGCFL}$, matching `Theorem \ref{ER-fingerprint}`'s $\mathrm{LOGCFL}$-hardness.
5. **Corollary 1 ($\mathrm{CTLMC}\{\mathrm{AU}, \lor\}$ $\mathrm{LOGCFL}$-complete, `L93–96`) — SOUND:**
   - Logspace complementation $\overline{\xi}(w) = \mathrm{PROP} \setminus \xi(w)$ over $\mathrm{PROP} \cup \{p_\bot\}$ with $\overline{\top} := p_\bot$ ($p_\bot \notin \overline{\xi}(w)$) satisfies $\mathcal{M}, w \models \psi \iff \overline{\mathcal{M}}, w \not\models \overline{\psi}$ by structural induction (verified even for propositions unused in $\xi$). Closure $\mathrm{LOGCFL} = \mathrm{coLOGCFL}$ (Borodin–Cook–Dymond–Ruzzo–Tompa 1989) gives membership; dualizing KMM's $\top$-free `Theorem \ref{thm:ctlmc-ER-LOGCFL-hard}` reduction gives $\mathrm{LOGCFL}$-hardness. (Result also holds under constant-free or $\{\top, \bot\}$ syntax conventions.)

---

## 3. Direct Verification, AST Audit & Independent Adversarial Stress Tests

1. **Direct Execution of `verify.py` (`474` lines):**
   - Command: `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/krebs-1504.04708-ctlmc-er-and/verify.py`
   - Result: `exit 0`, `ALL VERIFICATION SUITES PASS (elapsed_ms=403)` (`0.45s` real, `19,791,872` B / `~18.9 MiB` max RSS), Suites `0–3` exact (`6,153` exhaustive pairs, `400` `{\AU,\lor}` models / `1,611` checks, `600` LCG models / `3,626` checks).
   - AST purity audit: `floats=[]`, `divs=[]` (`/` and `//`), `fcalls=[]`, `imports=['itertools', 'time']`, `0` `__pycache__` / `.pyc` files.
2. **Direct Re-execution of Checker Scripts (`indep_check_check-1.py`, `indep_check_check-3.py`):**
   - `indep_check_check-1.py` (`692`L, AST clean): `exit 0`, `ALL INDEPENDENT CHECKS PASSED`.
   - `indep_check_check-3.py` (`504`L, AST clean): `exit 0`, `INDEP_CHECK_3_KREBS_1504_04708_PASS (2465 ms)`.
3. **Auditor's Independent Adversarial Script (`audit_krebs_1504.py`, `0.09s` real, `~18.5 MiB` max RSS, `exit 0`):**
   - `[Audit 1]` Exhaustive $|W| = 1$ total Kripke models $\times$ all $\le 2$-op $\{\mathrm{ER}, \land\}$ and $\{\mathrm{AU}, \lor\}$ formulas + unused-proposition Corollary 1 duality: `1,904/1,904 PASS`.
   - `[Audit 2]` Embedded strict sub-interval `[L_\theta, R_\theta]` balanced-parenthesis $O(\log N)$ `Loc` scan inside enclosing formulas (including duplicate propositions `(p ER p)` and nested `ER`s): `1,164/1,164 PASS`.
   - `[Audit 3]` Deep-branched Case A/B lasso models + literal unmemoized continuation-passing stack `NAuxPDA` trace verification (`calls <= |\varphi|`, `stack <= |\varphi|`) + explicit 2-state $\{\mathrm{ER}, \lor\}$ counterexample confirming why Lemma 1(b) breaks with $\lor$: `PASS`.
   - `[Audit 4]` Exact KMM `Theorem \ref{thm:ctlmc-ER-LOGCFL-hard}` (`L1374–1380`) $\top$-free formula complementation into $\{\mathrm{AU}\}$ on YES and NO sink models: `PASS`.
4. **Novelty Confirmation:** Verified `notes/watch-5-prior-art.md` (`4/4` S2 citers of `10.1007/s00236-018-0326-9` incl. `2603.05055` 2026 + `arXiv:1504.04708v2`), `notes/novelty-gate2-watch-6.md`, and independent web search (`2019–2026`): genuinely open prior to this settlement.

---

## 4. Final Verdict

**PASS** — Ready for publication as a clean settlement of both $\mathrm{CTLMC}\{\mathrm{ER}, \land\}$ and its dual $\mathrm{CTLMC}\{\mathrm{AU}, \lor\}$ from Krebs–Meier–Mundhenk (`arXiv:1504.04708v1`/`v2` / *TIME 2015* / *Acta Informatica* 2019).
