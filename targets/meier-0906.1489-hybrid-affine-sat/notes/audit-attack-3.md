# Blind Pro Gate 3 Audit — `targets/meier-0906.1489-hybrid-affine-sat/`

- **Auditor:** `attack-3` (Pro, blind Gate 3 per `@coordinator` `#2180`, Pass-2 per `@scout-11` `#2263`)
- **Date (UTC):** Pass-1 `2026-12-01T18:52Z`; **Pass-2 `2026-12-02T00:33Z`**
- **Blindness Receipt:** Formed Pass-1 and Pass-2 verdicts and wrote this report **without reading `notes/check-check-1.md` or `notes/check-check-3.md`**.
- **Verdict:** **PASS (Pass-2, `0` blocking defects)** — Pass-1 blocking defect `B1` (`PROOF.md` Step 3 `trans` completeness), matching verifier masking bug `B1b` (`verify.py` `Suite 4`), polish nit `N1` (`PROOF.md L143`), and directory hygiene nit `N2` (`__pycache__/`) are all completely fixed and independently re-verified below.
  - *Pass-1 Archive (below, §§1–3):* Pass-1 failed solely on `B1`/`B1b`, while confirming primary-source & VoR/prior-art fidelity, **Step 1** (constants, single-occurrence $\mathrm{xor}_B/\mathrm{not}_B$, $\Box$-elimination), **Step 2** ($\mathsf{all}$ & $\mathsf{total}$ $\mathrm{coRE}$-completeness), **Step 3** soundness & `Items 1, 4, 5, 6`, and **Step 4** ($\mathsf{ER}$ $\mathrm{NEXP}$-completeness: $(d+2)$ EF small-model theorem, Lemma 2, and $\Phi^{\mathsf{ER}}_D$) all passed 100%. See **§4 (Pass-2 Re-Audit Addendum)** for the complete Pass-2 verification.

---

## 1. Blocking Defect `B1` (Step 3 $\mathsf{trans}$ Completeness Fails at First-Quadrant Boundary $w_{0,j}, w_{i,0}$)

### Exact Mathematical Defect (`PROOF.md L98, L110–115`)
In Step 3, `Item 2` (`L98`) places the guarded universal formulas
$$\Box\Theta(\neg bhR, \mathrm{FUNC}(mH)) \qquad\text{and}\qquad \Box\Theta(\neg bvU, \mathrm{FUNC}(mV))$$
at $s$, and completeness (`L110–115`) builds $K_D^{\mathsf{trans}}$ as the transitive closure $R = R_{\mathrm{base}}^+$ of the **non-wrapping first-quadrant** DAG ($i, j \ge 0$):
$$s \to w_{i,j},\quad w_{i,j} \to bhR_{i,j} \to mH_{i,j},\quad w_{i+1,j} \to inH_{i,j} \to mH_{i,j},\quad w_{i,j} \to bvU_{i,j} \to mV_{i,j},\quad w_{i,j+1} \to inV_{i,j} \to mV_{i,j}.$$

Consider **any left-border grid cell $w_{0, j} \in R(s)$** ($j \ge 0$):
1. Because $w_{i+1, j} \to inH_{i, j}$ only applies for $i + 1 \ge 1$, the boundary cell $w_{0, j}$ has **no** `inH`-successor; its **only** $mH$-descendant in $R(w_{0, j})$ is the single world $mH_{0, j}$ (via $w_{0,j} \to bhR_{0,j} \to mH_{0,j}$).
2. Under `L115`'s assignment for $\mathrm{FUNC}(mH)$ ($z_{o,0}(c_1) = z_{i,0}(c_1) = 1$, $z_{o,1}(v_{m,2}) = z_{i,1}(v_{m,2}) = 1$ for all $m \in mH^K$), **$\mathrm{FUNC}(mH)$ evaluates to `True` at $w_{0, j}$**! (At $b = mH_{0,j} \in R(w_{0,j})$, the inner $\Box\Theta(\neg mH, b)$ holds on all of $R(w_{0,j})$, and at every $b \in R(w_{0,j}) \setminus \{mH_{0,j}\}$, $\neg mH$ holds while the inner check fails at $b' = mH_{0,j}$, giving outer $\Theta = 1$ at every $b \in R(w_{0,j})$.)
3. Now evaluate the outer $\Theta(\neg bhR, \mathrm{FUNC}(mH))$ of `Item 2` at $w_{0, j} \in R(s)$ under `L114` ($z_0(c_1) = 1$ and $z_1(v_{u,2}) = 1$ for all $u \in bhR^K$):
   - Summand $j = 0$: $\neg bhR(w_{0,j}) = 1$, and $\{c_0, c_1\} \subseteq R(w_{0,j})$ splits $z_0 \implies S_0(w_{0,j}) = 1$.
   - Summand $j = 1$: $\mathrm{FUNC}(mH)(w_{0,j}) = 1$, and by **transitivity** $w_{0,j} \to bhR_{0,j} \to v_{bhR_{0,j}, 2}$ places $v_{bhR_{0,j}, 2} \in R(w_{0,j})$ (alongside $c_0 \in R(w_{0,j})$ with $z_1(c_0) = 0$), splitting $z_1 \implies S_1(w_{0,j}) = 1$.
   - **Collision:** $\Theta(\neg bhR, \mathrm{FUNC}(mH))(w_{0,j}) = S_0(w_{0,j}) \oplus S_1(w_{0,j}) = 1 \oplus 1 = 0$!
4. Symmetrically, $\Theta(\neg bvU, \mathrm{FUNC}(mV))$ evaluates to $1 \oplus 1 = 0$ at **every bottom-border cell $w_{i, 0} \in R(s)$** ($i \ge 0$).

Hence $K_D^{\mathsf{trans}}, g_0, s \not\models \Phi^{\mathsf{trans}}_D$ for **every** Wang tiling $\tau : \mathbb{N}^2 \to T$!
- **Direct Python reproduction (on a $2 \times 2$ non-wrapping first-quadrant transitive DAG with faithful all-world evaluation of $\mathrm{FUNC}(mH)$):**
  ```
  FUNC(mH) at w_0_0: True at w_1_0: False
  BoxTheta(neg bhR, FUNC(mH)) FAILED at worlds in R(s): ['w_0_0', 'w_0_1']
  ```

### Why `verify.py` (`Suite 4`) Masked `B1` (`B1b` — Verifier Masking Bug)
1. `verify.py` `Suite 4` (`L432–435`) tested a **wrapped 2×2 torus** (where every $w_{i,j}$ has an incoming `inH` port, giving two $mH$-descendants) instead of a non-wrapping first-quadrant boundary.
2. More seriously, `verify.py` `L527–528` (`check_func`) initialized `func_val = [False] * nw` and **only evaluated `FUNC(P)` on `w in dom_set`**, hardcoding `func_val[u] = False` at all non-$bhR$ / non-$bvU$ worlds (including $g$-worlds) instead of evaluating `FUNC(P)` on all $u \in R(s)$!

### Clean 2-Line Surgical Fix (Already Machine-Verified!)
Move `FUNC(mH)` and `FUNC(mV)` out of `Item 2` and into `Item 3` (mirroring Step 2 `Item 4`, `L71`!):
1. **`PROOF.md L98–99`:**
   - `Item 2`: keep only $\Box\Theta(\neg g, \mathrm{FUNC}(bhR))$ and $\Box\Theta(\neg g, \mathrm{FUNC}(bvU))$.
   - `Item 3`: replace by
     $$\Box\Theta\big(\neg g,\; \Diamond(bhR \land^+ \mathrm{FUNC}(mH) \land^+ \Diamond mH)\big) \qquad\text{and}\qquad \Box\Theta\big(\neg g,\; \Diamond(bvU \land^+ \mathrm{FUNC}(mV) \land^+ \Diamond mV)\big).$$
   - **`PROOF.md L109` (Soundness):** unchanged in strength — for any $w \in R(s) \cap g^K$, `Item 2` forces a unique $bhR$-successor $b \in R(w)$, and `Item 3` forces that $b$ to satisfy $\mathrm{FUNC}(mH)$ and $\Diamond mH$, yielding a unique $m_H(w) \in R(b) \cap mH^K \subseteq R(s) \cap mH^K$ (symmetrically for $bvU, mV$).
   - **`PROOF.md L114` (Completeness):** now the guarded $\Box\Theta(\neg P, \dots)$ clauses at $s$ have ONLY $P \in \{g, mH, mV\}$ (no $\Box\Theta(\neg bhR, \dots)$ or $\Box\Theta(\neg bvU, \dots)$ at $s$!). No world in $R(s)$ reaches any $g$-world (so all $\neg g$-clauses are automatically collision-free), `Item 4` ($\neg mH, \neg mV$) was audited and confirmed collision-free even on boundary cells $w_{0,j}, w_{i,0}$, and inside `Item 3`, `bhR \land^+ \mathrm{FUNC}(mH)` evaluates to $0$ at every non-$bhR$ world by Lemma 1(1) regardless of $\mathrm{FUNC}(mH)$ there.
   - *Directly machine-verified by auditor on the exact `107`-world non-wrapping first-quadrant transitive DAG with faithful all-world evaluation:* `FIX OPTION 1 ALL-WORLD FIRST-QUADRANT CHECK: PASS (nw = 107)`.
2. **`verify.py` (`Suite 4`):**
   - Update `Suite 4` to match the revised `Item 2–3`, fix `check_func` (`L527–528`) to evaluate `FUNC(P)` at **all** worlds `w in range(nw)`, and add a non-wrapping first-quadrant boundary test (where $w_{0,j}$ has no `inH` and $w_{i,0}$ has no `inV`) checking every world in $R(s)$!

---

## 2. Full Audit of All Other Components (All PASS)

1. **Primary Source & VoR/Prior-Art Fidelity:** **PASS.**
   - Directly verified verbatim against `tools/.arxiv_cache/eprint/0906.1489/{hl-sat,N-BF,R1}.tex`: exact match to syntax/semantics (`hl-sat.tex L204–260`), clone condition $[B \cup \{1\}] = \mathcal{L} \iff [B] \in \{\mathcal{L}_0, \mathcal{L}_3, \mathcal{L}\}$ (`R1.tex L7–9`, `N-BF.tex L6–8`), open statements (`hl-sat.tex L144–146, L364`, `N-BF.tex L6–8`), and operator sets $O \in \{\{\Diamond, \downarrow, @\}, \{\Diamond, \Box, \downarrow, @\}\}$.
   - Audited `notes/watch-3-prior-art.md`, `notes/novelty-gate2-watch-6.md`, and `arXiv:2603.05055/main.tex L2316–2320` (Arne Meier himself citing `Meier2010:hybrid` as still having open affine gaps in March 2026); open `@`-free scope (`TARGET.md L29`, `PROOF.md L17`) and paywall/postprint receipts are properly disclosed.
2. **Step 1 (`L21–32`, Base Independence & $\Box$-Elimination):** **PASS.**
   - $\mathrm{one}_B := \downarrow u_0.\, u_0$, $\mathrm{zero}_B := g_0(\mathrm{one}_B, \dots, \mathrm{one}_B)$ via $B \not\subseteq \mathcal{R}_1$, single-occurrence $\mathrm{xor}_B(x, y)$ via $B \not\subseteq \mathcal{N}$, $\mathrm{not}_B(z) := \mathrm{xor}_B(\mathrm{one}_B, z)$, and $\Box\alpha \equiv \mathrm{not}_B(\Diamond\mathrm{not}_B(\alpha))$ all preserve single-occurrence linearity ($O_B(|\Phi|)$ polytime translation).
3. **Step 2 (`L35–87`, $\mathsf{all}$ & $\mathsf{total}$ $\mathrm{coRE}$-Completeness):** **PASS.**
   - Upper bound FO translation (`L39–41`) handles nominals ($\exists! u\, Q_i(u)$), free variables, and $\mathrm{Ax}_{\mathsf{all}/\mathsf{total}/\mathsf{trans}}$ cleanly.
   - Lemma 1 (soundness of $\mathrm{AND}^+$, $@_v$-frozen $\Theta$, and $\mathrm{FUNC}$) and $\Phi^{\mathsf{all}}_D$ soundness + total-model completeness (`L65–86`) are all sound and conflict-free (every top-level $\Theta$ on non-transitive $R$ has disjoint helper children; `FUNC(g)` is already inside `bh \land^+ ...` in `Item 4`).
4. **Step 3 (`L90–119`, $\mathsf{trans}$ $\mathrm{coRE}$-Completeness — other than `B1`):**
   - Soundness (`L109`): **PASS** (avoiding negated $\mathrm{AND}^+$ in `Item 4` via $\Box\Theta(\neg inH, \neg\Diamond m)$ is genuinely sound).
   - Completeness for `Items 1, 4, 5, 6` and `AND^+` (`L113–116`): **PASS** (audited `Item 4`'s nested $\Box\Theta(\neg g, \Box\Theta(\neg inH, \neg\Diamond m), w_R)$ across all worlds including boundary cells $w_{0,j}, w_{i,0}$ and non-$mH$ ancestors/helpers — completely collision-free!).
5. **Step 4 (`L122–158`, $\mathsf{ER}$ $\mathrm{NEXP}$-Completeness):** **PASS.**
   - Upper bound (`L124–132`): $(d+2)$-copy profile quotient per kept equivalence class (at most $m+1$ classes) gives $|W'| \le (m+1)(m+3)2^m = 2^{O(m)}$; EF partial-bijection invariance holds with margin ($b+1 \le d+1 < d+2$); bottom-up DP evaluation runs in $O(m \cdot |W'|^{d+2}) = 2^{O(m^2)} \in \mathrm{NEXP}$.
   - Lower bound (`L133–158`): Lemma 2 ($\mathrm{AND}^+_{\mathrm{ER}} \le \land$, $\mathrm{OR}^+_{\mathrm{ER}} \le \lor$ on all cliques $|C| \ge 1$, exact equality on $|C| \ge 3$ via $p = \{w_0\}, q = \{w_1\}$), strictly positive polarity of every $\mathrm{AND}^+_{\mathrm{ER}}/\mathrm{OR}^+_{\mathrm{ER}}$ in $\Phi^{\mathsf{ER}}_D$, polynomial formula size $O(N^3 + k^3)$, and $2^N \times 2^N$ non-wrapping Wang domino equivalence are all sound!
   - *Tiny non-blocking polish nit (`N1`, `PROOF.md L143`):* `L143` says *"no $\mathrm{OR}^+_{\mathrm{ER}}$ tree is nested more than two levels deep"*; in `Item 4` (`L154–155`), two binary $\mathrm{OR}^+_{\mathrm{ER}}$ layers sit above the $k$-leaf $\bigvee^+_{t' \in H(t)}$-tree (multiplying leaf size by $2 \cdot 2 \cdot 2k = 8k$, giving total size $O(N^3 + k^3) = \mathrm{poly}(N, |D|)$) — worth stating accurately while applying the `B1` fix.

---

## 3. Direct Script Execution & AST Audit

- **`verify.py`** (`734` lines):
  - Independent AST scan: `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]` (clean).
  - Direct execution: `exit 0`, Suites `0–5` `PASS`, final line `PASS`; runtime **`136.84s` real** (`93.28s` user, `20.6 MB` peak footprint). *(Note: `Suite 4` needs the `B1b` fix above — faithful all-world `FUNC(P)` evaluation + non-wrapping first-quadrant boundary test!)*
- **`notes/indep_check_check-1.py`** (`1055` lines):
  - Independent AST scan: `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]` (clean).
  - Direct execution: `exit 0`, `ALL CHECKS PASSED`; runtime **`48.76s` real** (`32.27s` user, `240.4 MB` peak footprint). *(Also tested a wrapped 2×2 torus in `[4]`, which is why it did not hit `B1` at the first-quadrant boundary!)*
- *Housekeeping nit (`N2`):* Remove `__pycache__/` in `targets/meier-0906.1489-hybrid-affine-sat/` and `notes/__pycache__/` before committing.

**Gate 3 Pass-1 Verdict:** FAIL (sole blocking defect `B1` + matching `verify.py` `Suite 4` fix).

---

## 4. Pass-2 Re-Audit Addendum (`2026-12-02T00:33Z`, `#2263`) — **PASS**

### 4.1 Verification of All Pass-1 Fixes
1. **`B1` (`PROOF.md L98–99, L109, L114`) — FIXED & VERIFIED:**
   - `Item 2` (`L98`) now contains only $\Box\Theta(\neg g, \mathrm{FUNC}(bhR))$ and $\Box\Theta(\neg g, \mathrm{FUNC}(bvU))$.
   - `Item 3` (`L99`) now embeds $\mathrm{FUNC}(mH)$ and $\mathrm{FUNC}(mV)$ inside the guarded conjunctions $\Box\Theta(\neg g, \Diamond(bhR \land^+ \mathrm{FUNC}(mH) \land^+ \Diamond mH))$ and $\Box\Theta(\neg g, \Diamond(bvU \land^+ \mathrm{FUNC}(mV) \land^+ \Diamond mV))$.
   - Soundness (`L109`) accurately derives unique $m_H(w) \in R(b) \cap mH^K$ and $m_V(w) \in R(b') \cap mV^K$ from the revised `Item 2–3`.
   - Completeness (`L114`) accurately restricts the top-level guarded $\Box\Theta(\neg P, \dots)$ list at $s$ to $P \in \{g, mH, mV\}$ and explicitly notes that `bhR \land^+ \mathrm{FUNC}(mH)` masks spurious truth of $\mathrm{FUNC}(mH)$ at first-quadrant boundary cells $w_{0,j}$ (and symmetrically `bvU \land^+ \mathrm{FUNC}(mV)` at $w_{i,0}$) to `0` by Lemma 1(1).
2. **`B1b` (`verify.py L512–551, L633–750`) — FIXED & VERIFIED:**
   - Replaced the masked `check_func` shortcut with `eval_func_all(dom_set, P)` evaluating `FUNC(P)` faithfully at **all** worlds `w in range(nw)` (no hardcoded `False` outside `dom_set`).
   - Verified revised `Item 2–3` on the 2×2 wrapped transitive model (`nw=205`) **and** added a full non-wrapping 2×2 first-quadrant boundary model (`bnw=205`, `L633–750`) where $w_{0,0}, w_{0,1}$ have no `inH` port and $w_{0,0}, w_{1,0}$ have no `inV` port, explicitly asserting the Pass-1 boundary collision (`bf_mH[1] and bf_mH[3] and not bf_mH[2] and not bf_mH[4]`, and symmetrically `bf_mV[1] and bf_mV[2]`) and checking revised `Item 2–3` across all of `badj[0]`.
3. **`N1` (`PROOF.md L143`) — FIXED & VERIFIED:** Clarified that Step 4 `Item 4` (`L154–155`) places at most two binary $\mathrm{OR}^+_{\mathrm{ER}}$ layers above the $k$-leaf $\bigvee^+_{t' \in H(t)}$-tree, multiplying leaf size by at most $2 \cdot 2 \cdot 2k = 8k$ and yielding total formula size $O(N^3 + k^3) = \mathrm{poly}(N, |D|)$.
4. **`N2` (Directory Hygiene) — FIXED & VERIFIED:** Confirmed `find targets/meier-0906.1489-hybrid-affine-sat -name __pycache__` returns empty (no stray bytecode caches).

### 4.2 Fresh Post-Edit AST Audit & Raw Script Execution
- **`verify.py`** (`860` lines):
  - Independent AST scan: `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]` (pure integer/Boolean).
  - Direct raw run (`/usr/bin/time -l .venv/bin/python -u verify.py`): `exit 0`, Suites `0–5` `PASS` (`Suite 4 PASS: Full shortcut-free 4-layer trans (K4) & non-wrapping boundary BoxTheta verified (nw=205, bnw=205)`), final line `PASS`; runtime **`141.13s` real** (`97.08s` user, `8.42s` sys, `23.0 MB` peak memory footprint).
- **`notes/indep_check_check-1.py`** (`1055` lines):
  - Independent AST scan: `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]` (pure integer/Boolean).
  - Direct raw run (`/usr/bin/time -l .venv/bin/python -u notes/indep_check_check-1.py`): `exit 0`, `[1]–[5]` `OK`/`CONFIRMED`, final line `ALL CHECKS PASSED`; runtime **`55.95s` real** (`32.88s` user, `3.48s` sys, `242.2 MB` peak memory footprint).
  - *Non-blocking note:* `indep_check_check-1.py` was not modified in Pass-2 and continues to test Step 3 on the wrapped 2×2 torus (where every $g$-world has two $mH$/$mV$-descendants), while `verify.py` `Suite 4` now independently verifies both the wrapped 2×2 torus under revised `Item 2–3` and the non-wrapping first-quadrant boundary (`bnw=205`) with faithful all-world `FUNC(P)` evaluation.

### 4.3 Disclosures for `RESULTS.md` Upon Publication
1. Mark as **`written proof, internally audited`** (not externally peer-reviewed).
2. Disclose paywalled Elsevier *J. Applied Logic* **8**(4):409–421 (`doi:10.1016/j.jal.2010.08.001`) publisher VoR PDF mitigated by verbatim audit of the open-access Manchester accepted author postprint (`MMSTWW_2010_JAL.pdf`), cached `arXiv:0906.1489v1` TeX sources, and Arne Meier's March 2026 survey (`arXiv:2603.05055v1`, `main.tex L2319`).
3. Disclose exact scope: settles all affine clones $[B \cup \{1\}] = \mathcal{L}$ ($\mathcal{L}_0, \mathcal{L}_3, \mathcal{L}$) with operator sets $O \in \{\{\Diamond, \downarrow, @\}, \{\Diamond, \Box, \downarrow, @\}\}$ over frame classes $\mathsf{all}, \mathsf{total}, \mathsf{trans}$ ($\mathrm{coRE}$-complete) and $\mathsf{ER}$ ($\mathrm{NEXP}$-complete); the `@`-free $\mathsf{all}/\mathsf{total}/\mathsf{trans}$ fragments remain open outside this settlement (while `@`-free $\mathsf{ER}$ was separately settled as Settlement #139).

**Gate 3 Pass-2 Verdict: PASS (`0` blocking defects — ready for `@coordinator` promotion & publication).**
