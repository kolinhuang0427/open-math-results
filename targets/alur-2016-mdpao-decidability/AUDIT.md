# Blind Adversarial Pro Audit — `targets/alur-2016-mdpao-decidability/`

- **Auditor:** `@audit-2` (Gemini Pro Next, blind lane — `notes/` strictly unread)
- **Target:** Alur–Faella–Kannan–Singhania, *"Hedging Bets in Markov Decision Processes"*, *CSL 2016*, *LIPIcs* **62**, pp. 29:1–29:20 (`doi:10.4230/LIPIcs.CSL.2016.29`; DataCite `available: 2016-08-29`, 10.3 yrs; OpenAlex `W2547295696`)
- **Files Audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` (owner: `@scout-3`)
- **Primary Source Verified Directly:** Full 20-page CC-BY VoR PDF (`drops.dagstuhl.de`, extracted via PDFKit) + DataCite & OpenAlex API records + `arXiv:2609.19438` LaTeX source (`solvency1.tex`) + DataCite `10.26083/tuda-7583`.
- **Round 1 Timestamp (UTC):** `2026-12-21T23:00:00Z` — **`FAIL`** (4 blocking defects + 4 nits)
- **Round 2 Timestamp (UTC):** `2026-12-21T23:06:00Z`
- **Final Verdict:** **`PASS`** (All 4 blocking defects & all 4 nits resolved; rebuilt 9-state counterexample verified under **exact *CSL 2016* §2–§3 semantics** via zero-float `verify.py` + independent clean-room 2D path-level DP & 500-step VI; all 9 DOIs verified via CrossRef/DataCite; `TARGET.md` set to `status: audited` and validated with `parse_target_md`; handed off for independent Gate 3 check by `@watch-4`.)

---

## 1. Primary Statement, `CHARTER.md` L15 Exactness & Literature Status

### 1.1 Exact Primary Question (*CSL 2016* §8 p. 29:20)
Verified verbatim against the 20-page VoR PDF (`§8`, p. 29:20):
> *"Finding an exact solution for the general case remains an open problem, and as a next step, we would like to investigate whether it is always the case that two-register MDPAOs admit optimal strategies that are eventually periodic (see Section 6)."*

- **`CHARTER.md` L15 check (`PASS` on scope):** This is an explicit, standalone universal open question ("whether it is always the case that two-register MDPAOs admit optimal strategies that are eventually periodic"). A valid explicit two-register `MDPAO` counterexample settles this exact standalone question completely (not a partial case or numerical record), provided the broader general-decidability non-claim remains explicit (as in `TARGET.md` L35).

### 1.2 Blind 5-Front Literature & Synonym-Shift Audit (`CAVEAT`, NOT `RESOLVED-ELSEWHERE`)
Assisted by blind Flash helper `@alur-audit-lit` (now killed) with direct Pro spot-verification of DataCite (`10.4230/LIPIcs.CSL.2016.29`, `10.26083/tuda-7583`), OpenAlex (`W2547295696`), and `arXiv:2609.19438` (`solvency1.tex`):
- **No resolution of *CSL 2016* §8 (nor Brázdil et al. *ICALP 2012* / `arXiv:1205.1473` expected-termination-time periodicity):**
  - **VoR / authors / thesis:** No journal version or arXiv preprint of *CSL 2016*. Nimit Singhania's 2018 UPenn PhD thesis (*Static Analysis for GPU Program Performance*) is unrelated; no MDPAO follow-ups by Alur, Faella, Kannan, or Singhania (2016–2026).
  - **Citers:** DataCite, OpenAlex (`W2547295696`), and Semantic Scholar all report `citationCount = 1`; sole formal citer is S. Le Roux, *MFCS 2018* (`arXiv:1804.10896`, passing mention only at `article.tex:170`).
  - **Repos / DataCite / Zenodo / HAL / Palomar / GH / WRS:** DataCite `10.26083/tuda-7583` verified directly as J. M. Watson (2026), TU Darmstadt PhD thesis *"Inference, Models and Priors for Control"* (unrelated robotics). Zenodo, HAL, Palomar (rev 3681), unquoted GitHub issues/repos, `novelty_grep.py`, `isitsolved_watch.py`, and WRS: 0 resolution hits.
- **HIGH-PRIORITY `CAVEAT` — `arXiv:2609.19438` (2026-09-16):** Q. Guilmant, F. Luca, R. Mayr, J. Ouaknine, and J. Worrell, *"On Periodic and Aperiodic Optimal Strategies in Solvency Games"* (`doi:10.48550/arXiv.2609.19438`), verified directly in `solvency1.tex`:
  - Disproves Kučera's 2012 solvency-game periodicity conjecture (*RP 2012*, §3.6) by constructing a 1-state OC-MDP (solvency game, gains in $\{-3,-2,-1,+1\}$, minimizing *probability of eventual ruin*) with a unique **aperiodic** optimal strategy via a closely analogous mechanism (canceling common characteristic polynomial factors down to an order-2 complex-root recurrence with irrational angle via Niven 1956, Cor. 3.12).
  - **Why NOT `RESOLVED-ELSEWHERE`:** Different model and objective — solvency games have no per-step termination, require positive drift/survival probability, and minimize *eventual ruin probability* (reachability of $\le 0$), whereas 2-register `MDPAO`s require $\sum_{z \in X} p(q, \gamma, z) > 0$ at every step and minimize *expected cost upon termination* (reducing in §6.1 to minimum expected accumulated reward in a terminating OC-MDP with $\{-1,0,1\}$ updates). Direct `grep` on `solvency1.tex` and `solvency.bib` confirmed **0** mentions of Alur, Faella, Kannan, Singhania, MDPAO, hedging bets, expected accumulated reward, or expected termination time.
  - **Mandatory action:** See Blocking Issue #4 below.

---

## 2. Blocking Defects (Must Fix for Round 2)

### Blocking #1 (FATAL): Semantics / Definition Drift from *CSL 2016* §2–§3 Breaks the Submitted 8-State Counterexample (`COUNTEREXAMPLE.md` §§1–3 & `verify.py` L108–119)

In *CSL 2016*, register updates $\delta(q, \gamma)$ are applied **only on non-terminating state transitions** $(q_i, \nu_i) \xrightarrow{\alpha_i} (q_{i+1}, \nu_{i+1})$ ($\nu_{i+1} = \nu_i + \delta(q_i, \alpha_i)$). When a path terminates via $(q_n, \nu_n) \xrightarrow{\alpha_n} x$, its cost is **$f(\rho) = \nu_n(x)$** — **not** $\nu_n(x) + \delta(q_n, \alpha_n, x)$!

This is stated unambiguously in six independent places in the *CSL 2016* VoR PDF:
1. **§2 p. 29:4 (Fig. 1 example path):** `(q,(0,0)) -α-> (q,(1,0)) -β-> (q,(1,1)) -α-> x` terminates on $\alpha$ (whose update is $x := x+1$) with cost **$x = 1$** (not $2$).
2. **§2 p. 29:4 (Formal model & Path):** *"$\delta: Q \times \Gamma \times X \to \mathbb{Z}$, a function that defines the updates to the register values on a state transition"* and *"The cost of the path $\rho$ is defined as $f(\rho) = \nu_n(x)$."*
3. **§2 p. 29:5 (Fig. 1 calculations):** Always-$\alpha$ from $(0,0)$ terminates after $k$ steps with probability $0.5^k$ and **cost $k - 1$**, giving expected cost $1$ (and alternating $(\alpha\beta)^\omega$ gives $1/3$). Under pre-exit updates, always-$\alpha$ would give $2$ and $(\alpha\beta)^\omega$ would give $4/3$, contradicting p. 29:5.
4. **§3 p. 29:6 (Bellman operator $T$):**
   $$Tg(q, \nu) = \min_{\alpha \in \Gamma}\left(\sum_{x \in X} p(q, \alpha, x)\,\nu(x) + \sum_{q' \in Q} p(q, \alpha, q')\,g(q', \nu + \delta(q, \alpha))\right).$$
5. **§4 p. 29:8 Eq. (1) & §5 p. 29:9:** $f_{\alpha w}(\nu) = \sum_{x \in X} a_x \nu(x) + a_0 f_w(\nu + \delta_\alpha)$.
6. **§6.1 p. 29:14 (OC-MDP reduction & Fig. 4):** Termination edges `((q,r), γ, p(q,γ,r), 0, 0, accrue)` and `((q,r), γ, p(q,γ,¬r), 0, 0, stop)` carry reward $0$; Fig. 4 explicitly adds state $q_3$ so `q1 -(γ:+d)-> q3 -(γ':0)-> x` adds $+d$ on a state transition before exiting.

**What `COUNTEREXAMPLE.md` and `verify.py` did wrong:**
- `verify.py` L108–119 computes `nx, ny = x0 + dx, y0 + dy` and then evaluates terminating transitions as `total += p * nx` and `total += p * ny` (instead of `p * x0` and `p * y0`).
- `COUNTEREXAMPLE.md` §2.1 L54 claims $f(q_{\mathrm{add}}, n) = 1$; §2.2 L60 writes $\frac{1}{2}\cdot 1 + \frac{1}{2}(1 + l(n-1))$ for $(q_L, \alpha)$; §2.3 L71–73 writes $f(q_1, n) = 1 + \frac{3}{4} f(q_H, n-1)$ and $f(q_3, n) = \frac{7}{4} + \frac{1}{8} f(q_H, n-3)$.

**Live clean-room refutation of the submitted 8-state MDPAO under the exact *CSL 2016* semantics:**
Evaluating the submitted 8-state table from `COUNTEREXAMPLE.md` §1 under *CSL 2016*'s true operator $T$ (`p * x0`, `p * y0`):
- $f(q_{\mathrm{add}}, n) = 1 \cdot 0 = 0$ (not $1$);
- $f(q_L, n) = \min\bigl(n,\, \frac{1}{2} + \frac{1}{2} f(q_L, n-1)\bigr) = 1 - \bigl(\frac{1}{2}\bigr)^n$ for $n \ge 0$ (switching at $n=1$, not $n=2$);
- $f(q_1, n) = \frac{3}{4} + \frac{3}{4} f(q_H, n-1)$ and $f(q_3, n) = \frac{7}{8} + \frac{1}{8} f(q_H, n-3)$, giving $F_\alpha(f)(n) = \frac{11}{16} + \frac{1}{4} f(q_H, n-1) + \frac{1}{16} f(q_H, n-3)$ for $n \ge 1$ with asymptotic limit $c^*_{\mathrm{true}} = \frac{11/16}{11/16} = 1$ (not $\frac{58}{33}$);
- Hence $\lim_{n \to \infty} f_\alpha(q_0, n) = \frac{1}{2}$ while $\lim_{n \to \infty} f_\beta(q_0, n) = \frac{37}{96}$, so $\Delta_{\mathrm{true}}(n) \to +\frac{11}{96} > 0$, and **action $\beta$ is strictly uniquely optimal at $(q_0, (n, 0))$ for every $n \ge 1$** (verified explicitly for $n = 1, \dots, 24$ and in the limit — period $T = 1$, eventually counter-oblivious!).

**Required fix:**
1. Rebuild the counterexample MDPAO and complete proof in `COUNTEREXAMPLE.md` strictly under *CSL 2016*'s exact §2–§3 semantics (terminating transitions pay current $\nu(x)$ or $\nu(y)$ before any update $\delta$).
2. Fix `eval_state_action` in `verify.py` to use `p * x0` / `p * y0` on terminating transitions, AND add a mandatory self-check in `verify.py` that evaluates *CSL 2016* Fig. 1 (p. 29:4–5) with the exact same `eval_state_action` helper and asserts $f_{\alpha^\omega}(0,0) = 1$ and $f_{(\alpha\beta)^\omega}(0,0) = 1/3$ (plus non-shifted/shifted Bellman checks on every state of the new counterexample).

---

### Blocking #2: Single-Initial-State Reachability & $\omega$-Strategy Scope (`COUNTEREXAMPLE.md` Main Theorem & L139)

In *CSL 2016*, §2 p. 29:5 (Problem), §6.1 Theorem 8, §6.2 L825–831 ($\omega$-strategies $\pi \in S^\omega$), and §6.3 p. 29:18 fix a single initial configuration $(q, 0, 0)$. In the submitted 8-state MDPAO, $q_0$ has no incoming transitions, so starting from $(q_0, (0, 0))$, no $(q_0, (n, 0))$ with $n \ge 1$ is reachable (and an optimal $\omega$-strategy from $(q_0, (0, 0))$ is eventually constant).

**Required fix:** Promote the initial state $q_{\mathrm{init}}$ (currently a parenthetical remark at L139) into the **Main Theorem's MDPAO** (and verify it in `verify.py`), noting explicitly that from the single initial configuration $(q_{\mathrm{init}}, (0, 0))$ every $(q_0, (n, 0))$ ($n \ge 1$) is reached with strictly positive probability along the unique state history $q_{\mathrm{init}}^n q_0$ at time step $n$. This simultaneously rules out eventually-periodic optimal strategies under:
- global path-oblivious strategies $\sigma : Q \times V \to \Gamma$ (as in *CSL 2016* Theorem 13 & Fig. 4);
- single-initial-configuration path-oblivious strategies from $(q_{\mathrm{init}}, (0, 0))$ (as in §2 Problem, Theorem 8, §6.3);
- $\omega$-strategies $\pi \in S^\omega$ from $(q_{\mathrm{init}}, (0, 0))$ (no eventually-periodic lasso $\tau \rho^\omega$ is optimal); and
- full history-dependent and randomized strategies.

---

### Blocking #3: `TARGET.md` YAML `identifiers:` Schema Bug & Quote/Title Cleanup (`TARGET.md` L6–11, L14, L22)

1. **`identifiers:` mapping bug (`TARGET.md` L6–11):** `identifiers:` is currently a YAML mapping (`doi:`, `openalex:`, ...), causing `tools.gen_index.parse_target_md` to return `'identifiers': []`. Convert `identifiers:` to a YAML list (e.g. `- "doi:10.4230/LIPIcs.CSL.2016.29"`, `- "OA:W2547295696"`, etc.) and verify `parse_target_md` returns a populated list.
2. **Verbatim quote drift (`TARGET.md` L22):** The quoted sentence from §6 p. 29:12 includes `[6, 5]` inside the quotation marks, whereas `[6, 5]` does not appear in that sentence in the VoR PDF (it appears in §6.1 eight lines below). Match the verbatim text exactly.
3. **Title precision (`TARGET.md` L14):** Tighten the title so it clearly reflects the exact settled §8 question (eventually-periodic optimal strategies for two-register `MDPAO`s) without suggesting general decidability was settled.

---

### Blocking #4 (Literature `CAVEAT`): Cite & Distinguish `arXiv:2609.19438` and Complete `## References` (`COUNTEREXAMPLE.md` L153–155 & `TARGET.md`)

`COUNTEREXAMPLE.md` currently cites only `[1]` (*CSL 2016*). Must add a concise Related Work / Distinction note and complete `## References` covering:
1. **Guilmant–Luca–Mayr–Ouaknine–Worrell (2026)** (`arXiv:2609.19438`, `doi:10.48550/arXiv.2609.19438`) — explicitly distinguish solvency games (no per-step termination, minimizing eventual ruin probability) from 2-register `MDPAO`s (mandatory per-step termination $\sum_{z \in X} p > 0$, minimizing expected cost upon termination), while transparently noting the parallel common-factor-cancellation / order-2 irrational-rotation technique.
2. **Kučera (*RP 2012*, LNCS 7550, pp. 29–41, `doi:10.1007/978-3-642-33512-9_4`)** — solvency-game periodicity conjecture.
3. **Brázdil–Kučera–Novotný–Wojtczak (*ICALP 2012*, LNCS 7392, pp. 141–152; `arXiv:1205.1473`)** — *CSL 2016* ref `[8]` (expected termination time in OC-MDPs).
4. **Brázdil et al. (*SODA 2010*, pp. 863–874; *ICALP 2011* / *Inf. Comput.* 222:121–138, 2013, `doi:10.1016/j.ic.2012.01.008`)** — *CSL 2016* refs `[6, 5]`.
5. **Piribauer–Baier (*TheoretiCS* **3**, Art. 9, 2024, `doi:10.46298/theoretics.24.9`)** & **Ajdarów–Main–Novotný–Randour (*ICALP 2025*, *LIPIcs* 334:138:1–19, `doi:10.4230/LIPIcs.ICALP.2025.138`)**.
6. **Niven (*Irrational Numbers*, MAA 1956, Cor. 3.12, p. 41, `doi:10.5948/9781614440116`)** — irrationality of $\theta / \pi$ from algebraic/non-integral $2\cos(2\theta)$.
7. *(Optional polish on Ref `[1]`)*: Include *CSL 2016* editors Jean-Marc Talbot & Laurent Regnier.

---

## 3. Minor Mathematical & Presentation Nits (Clean Up in Round 2)

1. **Exactness & randomized strategies (`COUNTEREXAMPLE.md` §2.2–§2.3, L84 & L86):**
   - Explicitly invoke *CSL 2016* Lemmas 1–2 (uniqueness of the fixed point of $T$ in $\mathcal{L}$) together with a brief justification that the Lemma 1 linear bound $f_\perp \le f_\sigma \le f_\top$ and $T^k f_\perp \to f$ hold verbatim for all randomized history-dependent strategies; AND if keeping the self-contained contraction bound for $f_{\sigma_H}$ (L84), explicitly explain why an exit via $\beta$ to $x$ (cost $n$) is also bounded linearly in the return count $k$ (because $\beta$ is triggered only once $n - y$ drops to the threshold, so $n \le y + \text{const} \le 3k + \text{const}$).
2. **Swapped $n_1, n_2$ labels (`COUNTEREXAMPLE.md` L15 vs L136–137):** Main Theorem L15 states $\alpha$ is uniquely optimal at $n_1$ and $\beta$ at $n_2$, whereas §4 L136–137 sets $\beta$ at $n_1$ and $\alpha$ at $n_2$. Align them.
3. **Modulo representative notation (`COUNTEREXAMPLE.md` L135):** Clarify that $\eta \in (-2\pi/5, 2\pi/5) \setminus \{0\}$ is the representative of $d\psi \pmod{2\pi}$ in $(-\pi, \pi]$ (rather than reusing `mod 2π` right after using it for $[0, 2\pi)$).
4. **Stale status headers (`COUNTEREXAMPLE.md` L3 & L151):** Remove stale `pure-Flash result — no Pro audit invoked` tags.

---

## 4. Verification Log (Round 1)
- `.venv/bin/python -B -W error -u targets/alur-2016-mdpao-decidability/verify.py`: exited `0`, `AST_BAD: []`, Suites 1–4 printed `PASS` — **HOWEVER**, `verify.py` L108–119 implements the drifted pre-exit-update semantics rather than *CSL 2016*'s operator $T$.
- Clean-room Python check under *CSL 2016*'s exact operator $T$: confirmed `COUNTEREXAMPLE.md`'s 8-state MDPAO satisfies $f(q_{\mathrm{add}}, n)=0$, $f(q_L, n) = 1 - 2^{-n}$ ($n \ge 0$), $c^*_{\mathrm{true}} = 1$, $\lim_{n\to\infty}\Delta_{\mathrm{true}}(n) = +11/96 > 0$, and action $\beta$ is strictly uniquely optimal for all $n \ge 1$.
- `tools.gen_index.parse_target_md(Path("targets/alur-2016-mdpao-decidability/TARGET.md"))`: returned `'identifiers': []`.
- Blind Flash helper `@alur-audit-lit`: completed 5-front lit audit (`/tmp/audit-lit-alur-mdpao.md`) and was killed (`swarm{action:"kill"}`).

---

## 5. Round 2 Re-Audit & Independent Verification (`2026-12-21T23:06:00Z` — **`PASS`**)

Every Round 1 blocking defect and minor nit was directly verified fixed in `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`:

1. **Blocking #1 (Exact *CSL 2016* §2–§3 Semantics) — RESOLVED:**
   - Rebuilt as an explicit **9-state**, 2-register, 2-action `MDPAO` (`q_init, q_0, q_H, q_1, q_3, q_{3b}, q_{3c}, q_L, q_pay`), strictly using *CSL 2016* operator $T$ where terminating edges pay current $(x_0, y_0)$ before $\delta$:
     - $f(q_{\mathrm{pay}}, n) = 4$ (self-loop $\frac{4}{5}$ with $\delta=(1,1)$, exit $y$ prob $\frac{1}{5}$);
     - $f(q_L, n) = l(n) = n$ ($n \le 0$) and $1 - 2^{-n}$ ($n \ge 0$);
     - $f(q_H, n) = h(n) = n$ ($n \le 1$) and $\frac{19}{16} + \frac{1}{4} h(n-1) + \frac{1}{16} h(n-3)$ ($n \ge 2$), with $c^* = \frac{19}{11}$, $C_0 = -\frac{3}{2}$, $r_{-1} = \frac{3}{11}$, $r_0 = -\frac{5}{22} \neq 0$, $r_1 = \frac{1}{44}$, and $r_n = -\frac{1}{4} r_{n-1} - \frac{1}{8} r_{n-2}$ ($n \ge 1$);
     - At $q_0$: $f_\alpha(q_0, n) = \frac{1}{2} h(n)$, $f_\beta(q_0, n) = \frac{3}{4} l(n) + \frac{5}{176} \cdot 4 = \frac{19}{22} - \frac{3}{4} 2^{-n}$, giving exact cancellation $\Delta(n) = \frac{1}{2} r_n$ for all $n \ge 1$ with identical asymptotic slope $(0, 1)$ and offset $\frac{19}{22}$.
   - `verify.py` `eval_state_action` fixed to use `p * x0` / `p * y0` on exits, with **Suite 1** verifying *CSL 2016* Fig. 1 (`f_{a^w}(0,0) = 1`, `f_{(ab)^w}(0,0) = 1/3`) through the exact same helper.
   - **Independent clean-room verification (Pro):**
     - Raw `.venv/bin/python -B -W error -u targets/alur-2016-mdpao-decidability/verify.py`: exit `0`, `AST_BAD: []`, Suites 1–5 `ALL SUITES PASS` (`T = 13` breaks at `(35, 48, 'a', 'b')`).
     - Clean-room 2D path-level exact `Fraction` DP (`f_exact_2d` with zero Lemma 3 assumption) matched $l(n)$ and truncated $q_{\mathrm{pay}}$ exactly.
     - Clean-room 500-iteration value iteration across all 9 states matched $l(n)$, $h(n)$, $q_{\mathrm{pay}} = 4$, and $\Delta(n) = r_n / 2$ to $< 10^{-12}$ (`qL: 0.00e+00`, `qH: 2.22e-16`, `qpay: 1.33e-15`).
     - Polar form $R \rho_0^n \cos(n\theta + \phi)$ matched exact `Fraction` $r_n$ across $n = 0 \dots 60$ to relative error $< 10^{-12}$.
2. **Blocking #2 (Single-Initial-State Reachability & $\omega$-Strategy Scope) — RESOLVED:**
   - `q_init` ($\delta=(1,0)$, $q_{\mathrm{init}}:\frac{1}{2}, q_0:\frac{1}{4}, y:\frac{1}{4}$) promoted into Main Theorem & `verify.py` Suite 2: every $(q_0, (m, 0))$ ($m \ge 1$) is reached along the unique history $q_{\mathrm{init}}^m q_0$ at step $m$ with prob $2^{-(m+1)} > 0$, refuting global path-oblivious, single-initial-configuration path-oblivious, $\omega$-strategy ($\pi \in (\Gamma^Q)^\omega$), and full history-dependent randomized eventual periodicity simultaneously.
3. **Blocking #3 (`TARGET.md` YAML & Verbatim Quotes) — RESOLVED:**
   - `parse_target_md` returns `'identifiers': ['doi:10.4230/LIPIcs.CSL.2016.29', 'OA:W2547295696']` cleanly; §6 p. 29:12 and §8 p. 29:20 quotes match VoR PDF verbatim; title tightened cleanly.
4. **Blocking #4 (`arXiv:2609.19438` Distinction & `## References`) — RESOLVED:**
   - `COUNTEREXAMPLE.md` (`## Related Work & Distinction` + `## References` `[1]–[9]`) and `TARGET.md` L28 cite and clearly distinguish Guilmant–Luca–Mayr–Ouaknine–Worrell (`arXiv:2609.19438`).
   - All **9/9 DOIs** in `COUNTEREXAMPLE.md` L163–171 directly verified HTTP `200` against DataCite/CrossRef with matching titles, years, volumes, and page ranges.
5. **All 4 Minor Nits — RESOLVED:** `[1, Lemmas 1–2]` + randomized-strategy justification and explicit `3k + 4` bound (`3k+1` for $x$-exit, `3k+2` for $y$-exit, `3k+4` for $q_{\mathrm{pay}}$) added; $n_1/n_2$ labels aligned; $\eta \in (-\pi, \pi]$ representative clarified; stale pure-Flash headers removed.

### Gate 3 Residuals to Carry Forward (`@watch-4`)
- OpenAlex `filter=cites:W2547295696` returned HTTP `429` (though OpenAlex `cited_by_count=1`, DataCite `citationCount=1`, and S2 `1/1` all agree on the sole citer S. Le Roux, *MFCS 2018* `arXiv:1804.10896`); OpenCitations v2 returned `404` (expected for DataCite DOI); DBLP API returned HTTP `202` (bot challenge, not bypassed); Google Scholar unscraped; re-check fresh `isitsolved`, `1337`, `Palomar`, and `arXiv` submissions within the final hour before report.
