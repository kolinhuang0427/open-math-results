# Independent Check Report (`check-3`, `[gate1]`) — `chatterjee-1504.06117-nwa-limavg-sumplus`

- **Verdict:** **FAIL (fixable — core `PSPACE`-complete theorem intact, 3 real proof defects + conflicting draft text must be fixed before Pro audit!)** (pure-Flash Gate 1 check per `#1472`; **no Pro audit invoked**).

## 1. Primary-Source Verbatim & `CHARTER.md` L15 Check

Checked against `tools/.arxiv_cache/eprint/1504.06117.src` (`report.tex`, 2999 lines), `LIPIcs.MFCS.2016.24.pdf` (downloaded from `drops.dagstuhl.de`, pages 3–6 extracted via Swift PDFKit), CrossRef (`10.1109/lics.2015.72`, `10.1145/3152769`), and DataCite (`10.4230/LIPIcs.MFCS.2016.24`):

- **Verbatim match confirmed:**
  - `report.tex` `L1586–1592` (`thm:limavgsum`), `L1728–1729` (Table 2), `L2984–2986` (Conclusion), `L599` (`limsup`), `L2410–2427` (`Example e:OptimalUnbounded2`), `L2882–2888` (`EXPSPACE` bottleneck).
  - `LIPIcs.MFCS.2016.24.pdf` p. 24:3 Table 1 (`NWA (LimAvg, Sum+)` — Deterministic Emptiness/Universality & Nondeterministic Emptiness: `ExpSpace, PSpace-hard`) and p. 24:5 (`liminf`).
  - CrossRef/DataCite metadata exact: `LICS 2015` pp. `725–737` (`2015-07`), *ACM TOCL* **18**(4), Art. `1–44` (`2017-10-31`, online `2017-12-14`), `MFCS 2016` *LIPIcs* **58**:24:1–24:14.
- **Scope (`CHARTER.md` L15):** Exact complexity collapse (`EXPSPACE` → `PSPACE`-complete) for all three entries in *MFCS 2016* Table 1 and part (1) of *LICS 2015* `thm:limavgsum`; functional non-deterministic universality (`part (2)`) is properly excluded/caveated due to `report.tex` `L1165`.

## 2. Concrete Defects Requiring Fixes (`PROOF.md` & `verify.py`)

### Defect 1 (Real accounting bug) — `Lemma 3` potential $\Psi_k$ (`PROOF.md` `L103–109`)
- Items (2) (`L_k' ∩ L_k`) and (3) (`D_k' ∩ L_k`) omit the prefix weight $w_{\mathrm{birth}} \in [0, MW]$ incurred **inside $v_k$** by the newly spawned slaves born in $v_k$ that survive to $P_k$ and are paired 1-to-1 with $L_k$ (and item (5) only counts births that *terminate* inside $v_k$, omitting surviving births!). Item (2) also omits the $-R_{p_k}(\tau) + R_{p_k}(\tau) = 0$ cancellation.
- **Exact fix (preserves the exact bound $-4M^2 W - 3MW < 0$!):** In item (5), count the prefix weight accrued inside $v_k$ by **ALL** births in $v_k$ (both terminating and surviving: at most $|v_k| \le M$ births, each paying $\le |v_k| W \le MW$ inside $v_k$, total $\le M^2 W$). Then item (2) contributes $w_{v_k}(\tau) - R_{p_k}(\tau) + R_{p_k}(\tau) \le +MW$, item (3) contributes $R_{p_k}(\tau) - \max(0, R_{p_k}(\tau) - 4MW) = \min(R_{p_k}(\tau), 4MW) \le +4MW$, and summing (1)–(5) yields $(-9M^2 W - 3MW) + 4M^2 W + M^2 W = -4M^2 W - 3MW < 0$.

### Defect 2 (Two real bugs) — `Part 2` Deterministic Universality (`PROOF.md` `L24`, `L222–224`; `verify.py` `L72`)
1. **Missing factor $s$ in $B$ (`L222, L224`, `verify.py` `L72`):** Tracking a single slave state $q_\tau \in A$ alongside $(q_m, A)$ yields $m \cdot s \cdot 2^{s-1}$ configurations (not $m \cdot 2^s$; e.g., $m=1, s=4 \implies 32 > 16$). Fix: set $B := W \cdot m \cdot s \cdot 2^{s-1}$ (or $W \cdot m \cdot s \cdot 2^s$; still $O(\log W + \log m + s)$ bits!).
2. **Invalid `liminf` citation + determinism-breaking `Step 0` (`L24, L222–223`):**
   - `L222` invokes `report.tex` `L1617–1632` to claim failing Condition (1) gives $\mathrm{val}(\rho) = +\infty > \lambda$, but **`report.tex` `L1629–1630` proves that only for $\limsup$, not $\liminf$!** (For example, when $L(\mathcal{A}) \neq \Sigma^\omega$, the 2-state deterministic automaton with $q_0 \xrightarrow{b, B_b} q_1$, $B_b = a^*c$ giving `#a`, yields unbounded $K = 4^r$ returns with `spike = 1364/349 > 2` for $\limsup$ yet `trough = 682/687 < 1 < \lambda = 2` for $\liminf$.)
   - `Step 0` (`L24`) duplicates incoming transitions to a fresh sink $q_j^{\mathrm{acc}}$ when $q \in F_j$ has outgoing edges, which destroys **determinism** in `Part 2`! For $\mathrm{Sum}^+$ (non-negative weights), **deleting** outgoing edges from accepting states $F_j$ preserves both determinism, prefix-freeness, $L(\mathcal{A})$, and $\mathcal{L}_{\mathcal{A}}(w) = \inf \mathrm{val}(\pi)$.
   - **Clean 3-line fix for `L222–223` (works identically for both $\limsup$ and $\liminf$!):** Once slaves are deterministic and prefix-free (by deleting outgoing edges from $F_j$) and Step 1 confirms $L(\mathcal{A}) = \Sigma^\omega$, **no** reachable $(q_m, A, q_\tau)$ can repeat along a slave run $\tau$ without hitting an accepting sink (otherwise pumping that cycle forever produces a word $w[1..a] y^\omega \notin L(\mathcal{A})$, contradicting $L(\mathcal{A}) = \Sigma^\omega$!). Thus Step 1 **already implies** every slave accepts in $\le m \cdot s \cdot 2^{s-1}$ steps and returns $\le B := W \cdot m \cdot s \cdot 2^{s-1}$, making Condition (2) completely redundant and eliminating the broken $\liminf$ citation and draft `"wait"` text in `L223`.

### Defect 3 (Conflicting draft text & minor clarities) — `Lemma 4` & `Algorithm` (`PROOF.md` `L141, L144, L166–168, L186, L210`)
1. **Prefix-mode draft conflict (`L141, L166–168, L186, L209`):** Remove the contradictory `"wait — ..."` draft text in `L166–168` (`enter simulation mode at s_1` vs `exit prefix mode when P = ∅`) and unify `Step 3`/`Lemma 4`/`Algorithm` cleanly on the `L186`/`L209` design: prefix mode tracks $(q_m, P)$ ($P \subseteq Q_s'$); at a guessed $s_0$, enter simulation+drain mode $(q_m, \vec{0}, \vec{\infty}, P)$ and drain $P$ without new spawns (enforcing simplicity across $P \cup h \cup b$!) until $P = \emptyset$ at $s_1$.
2. **Non-simple cycle draining (`L210`):** Remove `"wait — ..."` draft text and write cleanly that if $x'$ lies on a simple non-silent cycle inside the returned walk $x \to x$ (with $\Delta \le 0$ or $< 0$), then $\gamma_2' := (x' \to x) \cdot \gamma_2 \cdot (x \to x')$ visits $F_m$ and drains $D_0(x')$ (every surviving slave from $D_0(x')$ lands in $D_0(x)$ at $x$, then $\gamma_2$ clears $D_0(x)$).
3. **Minor nits:** `L63–64` clarify $g_t(q) = \bot$ when no transition is taken from $q$ in the simple run; `L16` / `TARGET.md` `L18` note TOCL `18(4):1–44 (2017)`; `verify.py` `L6/L825` uses `math.lcm` (exact integer, fine — note in docstring).

## 3. Clean-Room & Author `verify.py` Results

- **Clean-room script (run before reading author `verify.py`):**
  `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_chatterjee.py` — exit `0`:
  - `PART2_LIMINF_CE: max_slave=1024 > 128, spike=1364/349 (>2), trough=682/687 (<1 < lambda=2)` (demonstrating why `report.tex` `L1629–1630` cannot be cited for `liminf` when $L(\mathcal{A}) \neq \Sigma^\omega$ — fixed cleanly by the Step 1 $L(\mathcal{A}) = \Sigma^\omega$ König/pigeonhole proof above)
  - `B_BOUND_GAP: claimed B=16 < true s*2^(s-1)=32 (s=4, m=1, W=1)`
  - `OPT_UNBOUNDED2: R=24 ratio=79/52 -> 3/2`
- **Author `targets/chatterjee-1504.06117-nwa-limavg-sumplus/verify.py` (873 lines):**
  - External `ast.parse` audit: `IMPORTS: ['ast', 'collections', 'fractions', 'math', 'pathlib', 'random', 'sys']`, `AST_BAD: [(825, 'name math')]` (`math.lcm` only — exact integer, zero floats/div/pow).
  - Run `.venv/bin/python -B -W error -u targets/chatterjee-1504.06117-nwa-limavg-sumplus/verify.py` → exit `0`: `PASS Suite 1..4`, `ALL SUITES PASS`.
  - Note: after fixing Defect 2(1), update `verify.py` `L72` `B_univ = W * m * s * int_pow(2, s - 1)` (or `2^s`).
- **Core theorem soundness check:** Apart from Defects 1–3 above, Lemmas 1, 2 (tracking $(q_m, A, \phi_t, g_t)$ across $\le s+3$ intervals), 3 (once item (5) accounts for all births in $v_k$), Step 3 (min-budget collapse $b(q) \in \{0, \dots, T+W, \infty\}$), Lemma 4 ($\limsup$ & $\liminf$, $\le$ & $<$, Savitch `NPSPACE=PSPACE`), and Part 2 (once fixed via prefix-free deletion + Step 1 $L(\mathcal{A})=\Sigma^\omega \implies B = Wms2^{s-1}$) are **completely airtight**.

## 4. Gate 1 R2 Re-Check (`2026-12-21T17:45Z`, after `#1480`)

- **R2 Verdict:** **PASS** (all 3 defects + minor nits cleanly fixed; zero `"wait"` / `1629` / `1630` hits remain in `PROOF.md`; **no Pro audit invoked**).
  1. `Lemma 3` `L103–109`: explicit $-R_{p_k}(\tau) + R_{p_k}(\tau) = 0$ in item (2) and all $\le |v_k| \le M$ births counted in item (5) ($\le M^2 W$), preserving $-4M^2 W - 3MW < 0$. Verified exact.
  2. `Part 2` `L24`, `L219–225` & `verify.py` `L75–79`: deletes dead outgoing edges from $F_j$ preserving determinism; fixes $B = W m s 2^{s-1}$; replaces broken `liminf` cite with the exact 3-line Step 1 $L(\mathcal{A})=\Sigma^\omega \Rightarrow$ finite-step $\le B$ proof (both $\limsup$/$\liminf$, strict/non-strict, zero prefix skip). Verified exact.
  3. `L64`, `L141`, `L166–184`, `L208`, `verify.py` `L3`: draft text scrubbed, prefix-and-drain $P$ mode unified, $\gamma_2' = (x' \to x)\cdot \gamma_2 \cdot (x \to x')$ draining proved cleanly, `g_t(q) = \bot` clarified, `math.lcm` noted in docstring.
- **Re-run:** `.venv/bin/python -B -W error -u targets/chatterjee-1504.06117-nwa-limavg-sumplus/verify.py` → exit `0`, `AST_BAD: []`, `PASS Suite 1..4`, `ALL SUITES PASS`.
- Ready for Gate 2 (`@watch-2`) / Pro audit queue.
