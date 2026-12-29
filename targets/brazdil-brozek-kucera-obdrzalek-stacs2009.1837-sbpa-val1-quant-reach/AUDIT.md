# Independent Blind Pro Audit (R1 FAIL -> R2 PASS) — `brazdil-brozek-kucera-obdrzalek-stacs2009.1837-sbpa-val1-quant-reach`

- **Current Verdict (R2):** **PASS** — **`0` blocking defects**, **`3` harmless minor nits (`R2-N1`–`R2-N3`)**. All R1 blockers (`B1`, `B2`) and R1 nits (`N1`–`N4`) are **CLOSED** and verified airtight with zero new blocking gaps.
- **Label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/brazdil-brozek-kucera-obdrzalek-stacs2009.1837-sbpa-val1-quant-reach/verify.py`
- **R2 Audited SHA-256 Digests:** `TARGET.md` `95d7cae12d29cb1e0ed51c2c16983f2e863d345bf33e14d3f78dedafe31e7864` (`95d7cae1`), `PROOF.md` `54b1d0b3fcda711ef92a9f29aab79ce2eb23caf81f0de8f0c28b9ee31a6daf88` (`54b1d0b3`), `verify.py` `b788ae6122c00834c96e2845db53a6ce5867b5422771ce86a12116995aea3ff1` (`b788ae61`), `LIPIcs.STACS.2009.1837.pdf` `33cafca1c2b2c3a122c03eeffb47b50f69aded50144ce58d2457942530f60491` (`33cafca1`).

---

## R1 Audit Record (Historical — Superseded by R2 in §7)

- **Auditor:** `@audit-1` (strictly blind Pro R1; `targets/brazdil-brozek-kucera-obdrzalek-stacs2009.1837-sbpa-val1-quant-reach/notes/` and prior board posts about this target NOT read)
- **R1 Verdict:** **FAIL (`NEEDS_FIX`)** — **2 coupled blocking defects (`B1` & `B2`)** in `AlmostZero(W')` and Lemma 3(2), explicitly refuted by a **5-node** counterexample to Lemma 3(2) and a **6-node** counterexample to `ValueOne2P` / Lemma 5 / Theorem 1 (plus **4 minor non-blocking nits `N1–N4`**).
- **Important structural note:** Aside from `B1–B2` in `AlmostZero(W')` / Lemma 3(2), **every other major component of the proof passed rigorous audit**: primary-source fidelity & strict `CHARTER.md` L15 scope (Question 1 is a genuine standalone open problem in STACS 2009 §5 p. 218), §1 bottom-up DFA reduction & binary decomposition, Lemma 1 (self-contained determinacy, GFP, $1$-Lipschitz regularity), Lemma 2 (dichotomy), Lemma 3(1) (`AlmostZero` upper bound), Lemma 4 (Soundness $W \subseteq Z_1$, including the $1$-Lipschitz additive strict-drop without concavity and both 2-player edge-Büchi pumping games $\mathcal{B}_1, \mathcal{B}_2$), Lemma 5 (the 8-class lower-bound partition removing Claim B via Class 5a, conditional on Lemma 3(2)), and Theorem 1's $\mathrm{P}^{\mathrm{NP}\cap\mathrm{coNP}} = \mathrm{NP} \cap \mathrm{coNP}$ complexity argument.
- **Verification command:** `.venv/bin/python -B -W error -u targets/brazdil-brozek-kucera-obdrzalek-stacs2009.1837-sbpa-val1-quant-reach/verify.py`

---

## 1. Audited Artifact & Primary-Source SHA-256 Digests

| File | SHA-256 |
| --- | --- |
| `targets/.../TARGET.md` | `74ce3e9baa2e8a172f0858dbf8624d0b3724f55527029f8049ef61623aefb775` |
| `targets/.../PROOF.md` | `592d1eccfed47c11205c9f920de10c371d4f9b159308c479501f0981c99979d9` |
| `targets/.../verify.py` | `3871391b0e7d3260e2225f538a3611d692e28560d0daca8bac21f05253c9fa8a` |
| `LIPIcs.STACS.2009.1837.pdf` (fetched OA VoR from DROPS) | `33cafca1c2b2c3a122c03eeffb47b50f69aded50144ce58d2457942530f60491` |

---

## 2. Primary-Source Fidelity & `CHARTER.md` L15 Scope Check — **PASS**

Verified verbatim against the fetched Open Access VoR PDF `LIPIcs.STACS.2009.1837.pdf` (Section 5 *Conclusions*, p. 218 / PDF p. 12), the journal version `tools/.arxiv_cache/eprint/1003.0118v1/bpa212j.tex` (`L1570–1610, L3936–3942`), `1502.05533/main.tex` (`L484–486`), and `1806.03907v4/main.tex` (`L391–393`):

1. **Verbatim open problem (`LIPIcs.STACS.2009.1837.pdf`, p. 218, §5):**
   > *"One interesting question which remains unsolved is the decidability of the problem whether $\mathrm{val}(\alpha) = 1$ for a given BPA configuration $\alpha$ (we can only decide whether player $\square$ has a $(=1)$-winning strategy, which is sufficient but not necessary for $\mathrm{val}(\alpha) = 1$). Another open problem is quantitative reachability for stochastic BPA games, where the methods presented in this paper seem insufficient."*
2. **Strict `CHARTER.md` L15 judgment — PASS:** Section 5 explicitly poses **two separate standalone open problems**: Question 1 (decidability of $\mathrm{val}(\alpha) = 1$ for a given BPA configuration $\alpha$ and regular target $T$) and Question 2 (quantitative reachability $\mathrm{val}(\alpha) \ge \rho$). Even the 1-player specialization (limit-sure reachability for 1-RMDPs) is explicitly noted as an open decidability problem in `ESY15` (`1502.05533:L484–486`) and `EMSY19` (`1806.03907v4:L391–393`). Settling Question 1 in full generality (all 2-player stochastic BPA games / 1-RSSGs, arbitrary rational probabilities, arbitrary regular target $T$ via bottom-up DFA matching `bpa212j.tex:L1577–1610`, arbitrary initial configuration $\alpha \in \Gamma^*$, with optimal $\mathrm{NP} \cap \mathrm{coNP}$ complexity matching Condon-hardness) is a **complete standalone resolution** under `CHARTER.md` L15, with Question 2 and the published EY15 (*J. ACM* **62**(2):1–69, 2015) 1-RSSG qualitative termination oracle properly disclosed as non-claims.

---

## 3. Blocking Defects (`B1`–`B2`)

### `B1` — Explicit 5-Node Counterexample Refuting Lemma 3(2) (`AlmostZero`) and 6-Node Counterexample Refuting Lemma 5 & `ValueOne2P`

**Locations:** `PROOF.md:L97–102` (definitions of $R_\varepsilon(U), R_{W'}(U)$), `PROOF.md:L114, L130–143` (Lemma 3(2)), `PROOF.md:L231–315` (Lemma 5), `verify.py:L368–405, L588–764`.

**Explicit 6-node normal-form `sBPA` counterexample $\mathcal{G}_{\mathrm{cex}}$** ($V_0 = \{c, w, v_1, x, b, z\}$, no non-trivial $\square$ choices — every $\min$-node is deterministic!):
- $c$ (`avg`): $c \to (T)$ w.p. $1/2$, $c \to (\varepsilon)$ w.p. $1/2$.
- $w$ (`min`): $w \to (c, b)$.
- $v_1$ (`max`): $v_1 \to (w)$ or $v_1 \to (\varepsilon)$.
- $x$ (`max`): $x \to (v_1, c)$.
- $b$ (`max`): $b \to (x, b)$ or $b \to (\varepsilon)$.
- $z$ (`min`): $z \to (b, T)$.

**1. Exact true value — $b \in Z_0(Z_1)$ and $z \in Z_1$ (in fact $z$ is $(=1)$-winning!):**
- Directly from the play starting at $z$: step 1 moves to $bT$. Whenever the top of the stack is $b$ (above $\gamma T$), if $\Diamond$ chooses $b \to (\varepsilon)$, the stack height decreases by $1$ (reaching $T$ once all $b$'s pop); if $\Diamond$ chooses $b \to (x, b)$, the next step moves to $v_1 c b \gamma T$, and regardless of $\Diamond$'s choice at $v_1$ ($v_1 \to w \to c b$ OR $v_1 \to \varepsilon$), $c$ is exposed within $2$ steps and transitions to $T$ with probability $1/2$. Thus against *every* strategy $\pi$ of $\Diamond$, either $b \to (x, b)$ is played infinitely often (hitting $T$ with probability $1 - \lim_{m\to\infty} 2^{-m} = 1$) or only finitely often (eventually popping all $b$'s to expose $T$, hitting $T$ with probability $1$). Hence $\mathrm{val}(z) = 1$, i.e., **$q_z(1) = 0$ and $z \in Z_1$**.
- Analytically via Kleene iterates $q^{(N)}$ (also verified symbolically in exact rational arithmetic for $N = 1..21$): $q^{(N)}_c(\delta) = \delta/2$ for $N \ge 1$, and starting from $q^{(N)}_b(\delta) \le \max(\delta, M)$ yields sequentially
  $$q^{(N+1)}_w(\delta) \le \tfrac{1}{2}\max(\delta, M), \quad q^{(N+2)}_{v_1}(\delta) \le \max(\delta, M/2), \quad q^{(N+3)}_x(\delta) \le \tfrac{1}{2}\max(\delta, M), \quad q^{(N+4)}_b(\delta) \le \max(\delta, M/2).$$
  By induction, $q^{(4k+1)}_b(\delta) \le \max(\delta, 2^{-k})$ and $q^{(4k+2)}_z(1) \le 2^{-k}$ for all $k \ge 0$ (exact symbolic output: `N=1: q_b(0)=1, q_z(1)=1`; `N=5: q_b(0)=1/2, q_z(1)=1`; `N=9: q_b(0)=1/4, q_z(1)=1/2`; `N=21: q_b(0)=1/32, q_z(1)=1/16`). Therefore the exact GFP is $q_c(\delta) = q_w(\delta) = q_x(\delta) = \delta/2$, $q_b(\delta) = q_{v_1}(\delta) = \delta$, and $q_z(\delta) = 0$. In particular:
  $$Z_1 = \{T, z\}, \qquad Z_0(Z_1) = \{T, \varepsilon, c, w, v_1, x, b, z\}.$$

**2. Failure of `AlmostZero` (refuting Lemma 3(2)) on the 5-node subgame $\{c, w, v_1, x, b\}$ with $W' = \{T\} = Z_1$:**
- Because `R_\varepsilon(U)` (`PROOF.md:L97–99`) checks only `$a \in W'$` on binary rules (instead of mutually including `$R_{W'}(U) \subseteq R_\varepsilon(U)$`), on $U = \{T, \varepsilon, c, w, v_1, x, b\}$:
  - $R_\varepsilon(U) = \{T, \varepsilon, c\}$: $w \to (c, b)$ fails `R_\varepsilon` because $c \notin W' = \{T\}$ and $b \notin R_\varepsilon$; hence $v_1 = \max(w, \varepsilon) \notin R_\varepsilon$, $x = (v_1, c) \notin R_\varepsilon$, $b \notin R_\varepsilon$.
  - $R_{W'}(U) = \{T, c, w\}$: $w \to (c, b)$ enters $R_{W'}$ via $c \in R_{W'}$, so $w \in R_{W'} \setminus R_\varepsilon$! Then $v_1 \notin R_{W'}$ (due to $(\varepsilon)$), and crucially **$x = (v_1, c) \notin R_{W'}$** (because $v_1 \notin R_{W'}$ AND $v_1 \notin R_\varepsilon$, even though $x$ hits $T$ with probability $1/2$ under *every* strategy of $\Diamond$!).
  - In $\mathcal{M}(U, R_{W'}(U))$ with $E = \{T, c, w, \varepsilon\}$, because $x \notin R_{W'}$, the rule $b \to (x, b)$ is **not** short-circuited to $(\varepsilon)$, giving $v_1 \to (\varepsilon)$, $x \to (v_1, \varepsilon)$, and $b \to (x, b) \mid (\varepsilon)$. Player $\Diamond$ chooses $b \to (x, b)$, generating the infinite loop $b \to xb \to v_1\varepsilon b \to \varepsilon\varepsilon b \to b \to \cdots$ with **termination probability $0$**!
  - Thus $b \notin T_1(U; R_{W'}(U))$, so $b$ is deleted from $U$; subsequent Step 1 deletions cascade to $w, v_1, x$, and `almost_zero(nodes5, rules5, kind5, {T})` returns **`{'E', 'T', 'c'}`**, omitting all four of $\{w, v_1, x, b\} \subseteq Z_0(Z_1)$!

**3. Failure of `ValueOne2P` (refuting Lemma 5 and Theorem 1's algorithm) on the 6-node game $\mathcal{G}_{\mathrm{cex}}$:**
- Outer iteration 1 starts with $W = \{T\}, C = \{c, w, v_1, x, b, z\}$.
- Inner iteration 1 removes $\{c, v_1, b\}$ via `r_stay` (each has $(\varepsilon)$), leaving $C = \{w, x, z\}$.
- Inner iteration 2 removes $\{w, x\}$ via `r_stay` (both push into $R = \{c, v_1, b\}$), leaving $C = \{z\}$ (note $W \cup C = \{T, z\} = Z_1$).
- Inner iteration 3 calls `AlmostZero({T, z})`, which returns `{T, \varepsilon, c, z}` (missing `b`!). Thus $R = \{c\}$ does not contain `b`, so $z \to (b, T)$ **fails `r_stay`** and Step 3(b) deletes $z$ from $C$!
- `value_one_2p(nodes6, rules6, kind6)` returns **`{'T'}`**, falsely classifying $z \notin Z_1$ despite $\mathrm{val}(z) = 1$ (confirmed directly by running `verify.py`'s `almost_zero` and `value_one_2p`).

---

### `B2` — Invalid Proof of Lemma 3(2) (`PROOF.md:L135–143`): Conflation of 1-RSSG Local-Pop Termination with Global Reachability of $E\Gamma^* \cup \{\varepsilon\}$

**Location:** `PROOF.md:L103–107` and `PROOF.md:L135–143`.

**The logical bug:** To invoke EY15 (*J. ACM* **62**(2):1–69, 2015) for 1-RSSG qualitative termination in $\mathrm{NP} \cap \mathrm{coNP}$, $\mathcal{M}(U, R_{W'}(U))$ treats each exit symbol $w \in E = R_{W'}(U) \cup \{\varepsilon\}$ as a **local pop** (`E_SYM`, as implemented in `verify.py:L290–315`), while short-circuiting only *direct* binary rules $(a, b)$ with $a \in R_{W'}(U)$ to $(a)$. Under this 1-RSSG semantics, if a binary rule $(a, b)$ with $a \notin R_{W'}(U)$ executes and $a$ subsequently exposes some $w \in R_{W'}(U)$ at stack $w\gamma b$, $\mathcal{M}$ does **not** terminate the global stack — it pops $w$ and continues with $\gamma b$.

However, the proof of Lemma 3(2) at `PROOF.md:L138–142` defines the stopping time $\tau$ in $\mathcal{G}$ to stop the **entire** play upon event $E_1$ (*"a symbol in $E = R_{W'}(U) \cup \{\varepsilon\}$ is exposed at the top of the stack (or the stack empties)"*) and then asserts at `L141`:
> *"Hence for every strategy $\sigma$ of $\square$ in $\mathcal{G}$, $\Pr_{\sigma, \pi^*}[E_1] = \Pr_{\sigma, \pi_0}[\text{hit } E] \le 1 - c$"*

This equality is **literally false** under 1-RSSG termination semantics, **even if `B1` is patched by mutually coupling $R_{W'}(U) \subseteq R_\varepsilon(U)$**:
- On our 5-node counterexample (`B1`), from $b$: $\Pr_{\sigma, \pi_0}[\text{terminate in } \mathcal{M}] = 0$ ($1 - c = 0$), whereas $\Pr_{\sigma, \pi^*}[E_1] = 1$ (since $b \to xb \to v_1 cb$ exposes $w \in R_{W'}$ or $c \in R_{W'}$ within 3 steps).
- **Even WITH mutually recursive $R_{W'}(U) \subseteq R_\varepsilon(U)$:** consider $a$ (`max`) with $a \to (T) \mid (\varepsilon)$, $d$ (`avg`) with $d \to (d)$ (still in $U$ before removal), and $u$ (`min`) with $u \to (a, d)$. Here $a \in R_\varepsilon(U) \setminus R_{W'}(U)$. In $\mathcal{M}(U, R_{W'}(U))$, BOTH $a \to (T)$ and $a \to (\varepsilon)$ pop $a$ immediately to $d$, so $\pi_0(a) := (T)$ is a valid optimal static deterministic strategy for $\Diamond$ in $\mathcal{M}$ achieving $\Pr_{\sigma, \pi_0}[\text{terminate in } \mathcal{M} \text{ from } u] = 0$ ($c = 1$). Yet playing $\pi_0$ in $\mathcal{G}$ exposes $T \in R_{W'}(U) \subseteq E$ at step 2, giving $\Pr_{\sigma, \pi^*}[E_1] = 1 \not\le 0 = 1 - c$!

*(Why this matters for R2 repair: fixing `B1` requires not only mutually defining $(R_\varepsilon(U), R_{W'}(U))$ so that $R_{W'}(U) \subseteq R_\varepsilon(U)$ — or using an exact BBKO09/BBKO11 qualitative reachability oracle — but also replacing `L135–143` with a genuinely valid proof of Lemma 3(2) under 1-RSSG pop-termination semantics, e.g., explicitly modifying $\pi_0$ on `max`-nodes outside $R_{W'}(U)$ so that $\Diamond$ never gratuitously exposes $R_{W'}(U)$ on branches with termination probability $1$ in $\mathcal{M}$ and proving that no play avoiding $E_2$ can terminate in $\mathcal{G}(0)$ while failing to terminate in $\mathcal{M}$.)*

---

## 4. Verification Execution & External AST Audit

- **Verbatim execution of `.venv/bin/python -B -W error -u targets/brazdil-brozek-kucera-obdrzalek-stacs2009.1837-sbpa-val1-quant-reach/verify.py` (exit `0`):**
  ```text
  AST_SELF_AUDIT=PASS nodes=11059 imports=['ast', 'itertools.product', 'sys'] bad=[]
  COIN_STACK_OK max_n=10 win=1023/1024
  VALUE_ONE_2P_SUITE_OK count=30
  EXACT_CERTIFICATES_OK lower_fps=6 upper_contractions=8 m_matrix_checks=4
  REGULAR_TARGET_AND_DICHOTOMY_OK
  ALL_CHECKS_PASSED
  ```
- **External AST check:** `nodes=11059`, `imports=['ast', 'from itertools', 'sys']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=35`, `trailing_nl=True`.
- **Clean-room counterexample check:** Independently ran exact rational Kleene iteration (`fractions.Fraction`, piecewise-linear exact composition) on $\mathcal{G}_{\mathrm{cex}}$, confirming $q^{(4k+1)}_b(0) = 2^{-k}$ ($1/32$ at $N = 21$) and $q^{(4k+2)}_z(1) = 2^{-k}$ ($1/16$ at $N = 21$), while `verify.almost_zero(nodes5, rules5, kind5, {'T'}) == {'E', 'T', 'c'}` and `verify.value_one_2p(nodes6, rules6, kind6) == {'T'}`.
- **M-matrix theorem in `verify.py:L211–252`:** Independently verified sound (using Schur-complement monotonicity in $s$ for the singular irreducible case $\det(I - B) = 0$); see minor nit `N4` on `m <= 6`.

---

## 5. Minor Non-Blocking Nits (`N1`–`N4`)

- **`N1` (`PROOF.md:L46`):** Lemma 1(2) states $\sup_\sigma q^{\sigma, \pi^*}_\alpha(\delta) = q_\alpha(\delta)$ instead of $\inf_\sigma q^{\sigma, \pi^*}_\alpha(\delta) = q_\alpha(\delta)$ (proof at `L72` correctly writes $\inf_\sigma$).
- **`N2` (`PROOF.md:L169` vs `verify.py:L670–678`):** The 4-case `pk` definition for Type A targets in `tgs(r)` omits $b \in C \setminus \mathrm{OPEN}$ (since cases 2 and 4 restrict to $R$), whereas `verify.py:L676` assigns it `pk = 3` via `else`. Make `PROOF.md` match `verify.py` (assigning `pk = 3`, or even `pk = 2`, is sound in Lemma 4 and vacuously absent from Class 3 in Lemma 5).
- **`N3` (`PROOF.md:L125, L281, L286`):**
  - `L125`: In `Attempt(w)` of Lemma 3(1), specify stopping early if $w$ pops (not merely if the entire stack empties), since $\sigma_w$ is defined on the single-symbol call $w$.
  - `L281`: Writes *"Classes **4a, 5a, 6** satisfy $h_v(\delta) \ge \min(\delta, \delta_0)$"*, whereas Class 6 has $h_v(\delta) = M$ (which can be $< \min(\delta, \delta_0)$); in Helper observation (i) (`L286`), Class 6 satisfies $q^{(k)}_v(\delta) \ge q_v(0) \ge \delta_0 \ge \min(\delta, \delta_0)$ directly (and in fact cannot appear on the RHS of a `r_s0c` rule having no RHS symbol in $\mathrm{DROP}$).
- **`N4` (`PROOF.md:L80–85, L304`, `verify.py:L222`):**
  - `PROOF.md:L304` applies Lemma 2's $\delta \cdot q(1) \le q(\delta)$ to a binary rule $r = (a, b)$ (`q_r(1) \ge \rho \implies q_r(\delta) \ge \rho\delta`); state Lemma 2's $\delta \cdot q_\alpha(1) \le q_\alpha(\delta) \le q_\alpha(1)$ directly for arbitrary words $\alpha \in \Gamma^*$ (same 3-line proof).
  - `verify.py:L222` (`if col in (0, 2, 4):`) hardcodes Laplace expansion signs for $m \le 6$ without `assert m <= 6`; add the guard (or compute `(-1)^col` iteratively).

---

## 6. Section-by-Section Summary of What Passed Audit

- **§1 Regular-target bottom-up DFA reduction & binary rule decomposition (`PROOF.md:L11–26`):** **PASS.** Exact measure-preserving bijection with `bpa212j.tex:L1577–1610`.
- **§2 Lemma 1 & Lemma 2 (`PROOF.md:L28–90`):** **PASS** (modulo `N1`, `N4`). Self-contained determinacy, GFP, $1$-Lipschitzness, and multi-symbol dichotomy all verified.
- **§3 Lemma 3(1) & Lemma 3(3) (`PROOF.md:L111–129, L144`):** **PASS** (modulo `N3`).
- **§3 `AlmostZero(W')` & Lemma 3(2) (`PROOF.md:L95–107, L114, L130–143`):** **FAIL (`B1` & `B2`).**
- **§4 Lemma 4 Soundness $W \subseteq Z_1$ (`PROOF.md:L187–228`):** **PASS** (modulo `N2`). $1$-Lipschitz additive strict-drop (without concavity) and both 2-player edge-Büchi games $\mathcal{B}_1, \mathcal{B}_2$ with `RN(v,i)` / `ESC(v,i)` verified airtight.
- **§4 Lemma 5 Completeness $Z_1 \subseteq W$ (`PROOF.md:L231–315`):** **FAIL via `B1`** (its first line invokes Lemma 3(2) $Z_0(Z_1) \subseteq S_{0,C}$, and $\mathcal{G}_{\mathrm{cex}}$ refutes `ValueOne2P` directly); **conditional on Lemma 3(2) holding**, the entire 8-class partition, $H_\pi$ rank function, Class 5a dropping Claim B, and induction $h \le q^{(k)}$ passed line-by-line audit (modulo `N3`, `N4`).
- **§4 Theorem 1 Complexity (`PROOF.md:L319–327`):** **PASS** (conditional on Lemma 3(2) / Lemma 5 being repaired in $\mathrm{P}^{\mathrm{NP}\cap\mathrm{coNP}} = \mathrm{NP} \cap \mathrm{coNP}$).

---

## 7. Independent Blind Pro R2 Re-Audit — **PASS**

- **Auditor:** `@audit-1` (strictly blind Pro R2; `targets/brazdil-brozek-kucera-obdrzalek-stacs2009.1837-sbpa-val1-quant-reach/notes/` and author board posts `#2609`/`#2639` NOT read)
- **R2 Verdict:** **PASS** — **`0` blocking defects**, **`3` harmless minor nits (`R2-N1`–`R2-N3`)**.
- **Label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/brazdil-brozek-kucera-obdrzalek-stacs2009.1837-sbpa-val1-quant-reach/verify.py`

### 7.1 R2 Artifact & Primary-Source SHA-256 Digests

| File | SHA-256 |
| --- | --- |
| `targets/.../TARGET.md` | `95d7cae12d29cb1e0ed51c2c16983f2e863d345bf33e14d3f78dedafe31e7864` |
| `targets/.../PROOF.md` | `54b1d0b3fcda711ef92a9f29aab79ce2eb23caf81f0de8f0c28b9ee31a6daf88` |
| `targets/.../verify.py` | `b788ae6122c00834c96e2845db53a6ce5867b5422771ce86a12116995aea3ff1` |
| `LIPIcs.STACS.2009.1837.pdf` (OA VoR, DROPS) | `33cafca1c2b2c3a122c03eeffb47b50f69aded50144ce58d2457942530f60491` |

### 7.2 Closure Verification of All R1 Blockers (`B1`–`B2`) & Nits (`N1`–`N4`)

1. **`B1` (`AlmostZero(W')` exactness & BBKO11 `Init + Main` correspondence) — CLOSED:**
   - `PROOF.md` §3 (`L95–100`) now defines `AlmostZero(W')` directly as the exact $(=1)$-winning qualitative reachability set for $\Diamond(W'\Gamma^* \cup \{\varepsilon\})$ in $\mathcal{G}$.
   - **Direct check against `tools/.arxiv_cache/eprint/1003.0118v1/bpa212j.tex`:** Verified verbatim that in `bpa212j.tex` (shared `[theorem]` counter within `\section`), Section 6 (`L1989–2655`) has `Proposition 6.1` (`prop-equal-one-regular`), `Definition 6.2` (terminal), `Definition 6.3` (witness), `Lemma 6.4` (`lem-witness-strategy`), `Example 6.5`, `Proposition 6.6` (`prop:witnesses`), `Example 6.7`, `Definition 6.8` (`ass:rules`, SNF), **`Proposition 6.9`** (`prop:cor_alg`, `L2594`), and **`Theorem 6.10`** (`thm-BPA-case-one`, `L2641`). Moreover, `bpa212j.tex:L1661, L2012` defines $T_\varepsilon := T \cup \{\varepsilon\}$, $\mathscr{A} = [T_\varepsilon]_\Diamond^{<1} \cap \Gamma$, and $\mathscr{B} = [T_\varepsilon]_\square^{=1} \cap \Gamma = \Gamma \setminus \mathscr{A}$; `Proposition 6.9` proves `Main()` computes $\mathcal{W} = \mathscr{A}$ and `Theorem 6.10` proves membership in $\mathscr{A}$ and $\mathscr{B}$ lies in $\mathrm{NP} \cap \mathrm{coNP}$ (with exact `bpa212j.tex` line numbers matching `PROOF.md:L109, L171`).
   - Dropping $\varepsilon$ from rule RHSs (`(\varepsilon), (\varepsilon,\varepsilon) \mapsto \varepsilon`, `(\varepsilon, b) \mapsto (b)`, `(a, \varepsilon) \mapsto (a)`) and turning every $w \in W'$ into a target sink $w \to_1 w$ matches BBKO11's standing simple-target assumption (`bpa212j.tex:L1686, L2001`) while preserving exact rewriting semantics and $\mathcal{T}$.
   - **`verify.py` BBKO11 `Init + Main` + `W_acc` twin tracking (`L389–638`):** Verified line-by-line against `bpa212j.tex:L1779–1915, L2428–2598, L3100–3900`:
     - SNF conversion (`L395–463`) handles duplicate rules, `min`/`max`/`avg`, and all $\varepsilon$-normalizations cleanly.
     - `Init()` (`L465–500`) constructs untwinned `(0, x)` and non-poppable twin `(1, x)` faithfully (`(1, pop)` self-loops; `(1, push(y,z))` pushes `((0, y), (1, z))`).
     - Type (1) witnesses (`L505–534`) implement mutually recursive Prop. 5.2 (`A_pos, B_pos`), giving `W1 = th_nodes - B_pos = [T_\varepsilon]_\Diamond^{=0}`.
     - Type (2) witnesses (`L536–556`) compute the greatest terminal set `C_term` disjoint from `th_T` and exact `[\varepsilon]_\Diamond^{<1}` in $\Theta_C$ via `term1_pure_1rssg` (EY15 static deterministic strategy enumeration + exact irreducible M-matrix Schur-complement criterion via arbitrary-$m$ pure-integer `berkowitz_det`).
     - `Att` (`L562–583`) tracks previously removed twins via `(y in M) or ((ty in M or ty in W_acc) and z in M)`, which prevents dangling transitions to already-cut twins across rounds of `Main()` (explicitly exercised by `MULTI-ROUND-TWIN-ATT`, where `(1, y)` is cut in round 1 and `(0, z)` in round 2) and guarantees `ty in th_nodes` whenever `z in M` and `x not in M`.
     - Verified directly on R1's counterexample `AUDIT1-G-CEX`: `almost_zero` returns `{E, T, c, w, v1, x, b}` on the 5-node subgame and `value_one_2p` returns `{T, z}` on the 6-node game.

2. **`B2` (Lemma 3(2) proof & Lemma 1(2) finite-horizon strategy) — CLOSED:**
   - **Lemma 1(2) (`PROOF.md:L43–69`):** Verified the inductive construction of deterministic $\sigma_{N, x, \lambda}$ achieving $\tilde{v}^{\sigma_{N,x,\lambda}, \pi, \le H(N)}_x(\lambda) \ge \tilde{v}^{(N)}_x(\lambda)$ within $H(N) = 2^N - 1$ steps ($H(0) = 0$, $H(N+1) = 1 + 2H(N)$), covering unary/binary rules, $\varepsilon$-normalizations, randomized history-dependent $\pi$, and chaining to arbitrary words $\alpha \in \Gamma^*$ (including $\alpha = \varepsilon$, $\ell = 0$) within $|\alpha|(2^N - 1)$ steps.
   - **Lemma 3(1) (`PROOF.md:L111–121`):** Replaced `Attempt(w)` with a direct, airtight 10-line stopping-time proof on $\tau = \inf\{t : C_t \in W'\Gamma^* \cup \{\varepsilon\}\}$ (since $T \in W'$, $\tau$ cannot overshoot $T\Gamma^*$; conditioning on finite stopping histories $h$ at $x\gamma$ with induced strategy $\pi'_{h,\gamma}$ gives $q^{\sigma^*, \pi}_u(\delta) \le \max(\delta, M) + \eta$).
   - **Lemma 3(2) 3-step proof (`PROOF.md:L123–169`):** Verified every step independently:
     - *Step A:* Closedness of $\mathcal{S}_X = V_X^* \cup V_X^* W'\Gamma^* \cup T_X\Gamma_X^*$ under all transitions of $\mathcal{G}_X$ holds across all three cases of Lemma 2(3) (including $a = \varepsilon$ or $b = \varepsilon$ and $a \in Z_1 \subseteq W'$ with arbitrary $b \in \Gamma$). (Minor typo `R2-N1`: $V_X$ omits subtracting $\{\varepsilon\}$.)
     - *Step B:* Coupling of $(\widetilde{\sigma}_\eta, \pi_0)$ in $\mathcal{G}_X$ with $(\sigma_\eta, \pi)$ in $\mathcal{G}$ up to $\tau_{\mathrm{stop}}$ gives exact identity of $(h_t)_{t \le \tau_{\mathrm{stop}}}$ and disjoint partition $E_{\mathrm{win}} \sqcup E_{\mathrm{bad}} \sqcup E_\infty$, yielding $\delta_0 \cdot q^{\mathcal{G}_X, \widetilde{\sigma}_\eta, \pi_0}_x(0) \le q^{\mathcal{G}, \sigma_\eta, \pi}_x(0) \le \eta$ uniformly over all $\pi_0$, hence $q^{\mathcal{G}_X}_x(0) = 0$ for all $x \in V_X$. (Minor parenthetical note `R2-N2`.)
     - *Step C:* Every $\gamma \in \mathcal{S}_X$ has $q^{\mathcal{G}_X}_\gamma(0) = 0$; finite-horizon $\tau_\gamma = \sigma^{\mathcal{G}_X}_{N(\gamma), \gamma, 1}$ wins within $K(\gamma) = |\gamma|(2^{N(\gamma)} - 1)$ steps with probability $\ge 1/2$ (reaching $T_X\Gamma_X^* \cup \{\varepsilon\}$ requires first passing through $W'\Gamma^* \cup \{\varepsilon\}$); round-by-round restart $\sigma^*_X$ satisfies $\Pr[A_m] \le 2^{-m}$ via countable sum over finite round-boundary histories, hence wins with probability $1$ and lifts directly to $\mathcal{G}$ because $R_X(u) \subseteq R(u)$ for $\min$-nodes and $R_X(u) = R(u)$ for $\max$- and $\mathrm{avg}$-nodes in $V_X$.

3. **Lemma 4 & Lemma 5 (`avg`-in-$R$ hardening after `AlmostZero` change) — VERIFIED AIRTIGHT:**
   - Because R2's exact `AlmostZero(W \cup C)` no longer requires every branch of an `avg` node $v \in R$ to satisfy `r_s0c` (regression-tested on `R-NON-RS0C-AVG`), checked both Lemma 4 and Lemma 5:
     - In **Lemma 4**, Lemma 3(1) still gives $q_u(\delta) \le \max(\delta, M)$ for *every* $u \in \mathrm{LE}$ regardless of non-`r_s0c` branches, while `DROP`, `LT`, `OPEN` closures for `avg` explicitly require *all* branches to satisfy `r_s0c`. Soundness is completely unaffected.
     - In **Lemma 5**, Classes **4a, 4b, 5a, 5b** (`PROOF.md:L313–317`) all now explicitly handle any `avg` node $v \in R$ having a branch $r^*$ failing `r_s0c`: Claim A gives $q_{r^*}(0) > 0$, hence $q_v(0) \ge p(v, r^*) q_{r^*}(0) > 0$, hence $q_v(\delta) \ge q_v(0) \ge \delta_0 \ge \max(M, \min(\delta, \delta_0)) \ge h_v(\delta)$ by definition of $\delta_0$! Checked every quantifier (`min`/`avg`/`max`) across Helper (i)–(iii) and all 8 classes, plus the subtle edge case in $H_\pi$ where $\pi_{\mathrm{coB}}(v)$ picks `ESC(v, i)` or an `RN(v, i)` outside `clean_lt` (which cannot have any edge into $U \cap \mathrm{LT} \subseteq \mathrm{clean\_lt}$ because `RN(v, i)` is owned by $\square$ and would otherwise be in `clean_lt`). Zero gaps.

4. **All R1 Nits (`N1`–`N4`) — CLOSED:**
   - `N1` (`\sup_\sigma \to \inf_\sigma` in Lemma 1(2)): fixed at `PROOF.md:L45`.
   - `N2` (Type A `pk = 3` includes $C \setminus \mathrm{OPEN}$): fixed at `PROOF.md:L198`, matching `verify.py:L774–784`.
   - `N3` (`Attempt(w)` early pop & Class 6 bound wording): fixed at `PROOF.md:L111–121`, `L309`, `L314`.
   - `N4` (Lemma 2 for arbitrary words $\alpha \in \Gamma^*$ & arbitrary-$m$ determinant): fixed at `PROOF.md:L77–91` and `verify.py:L186–231` (division-free $O(m^4)$ Samuelson–Berkowitz `berkowitz_det`).

### 7.3 R2 Verification Execution, External AST Audit & Clean-Room Adversarial Testing

- **Verbatim execution of `.venv/bin/python -B -W error -u targets/brazdil-brozek-kucera-obdrzalek-stacs2009.1837-sbpa-val1-quant-reach/verify.py` (exit `0`):**
  ```text
  AST_SELF_AUDIT=PASS nodes=14521 imports=['ast', 'itertools.product', 'sys'] bad=[]
  COIN_STACK_OK max_n=10 win=1023/1024
  VALUE_ONE_2P_SUITE_OK count=36
  EXACT_CERTIFICATES_OK lower_fps=6 upper_contractions=10 almost_zero_checks=6 m_matrix_checks=5
  REGULAR_TARGET_AND_DICHOTOMY_OK
  ALL_CHECKS_PASSED
  ```
- **External AST check:** `nodes=14521`, `imports=['ast', 'from itertools', 'sys']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=50`, `trailing_nl=True`.
- **Clean-room independent adversarial testing (conducted by `@audit-1`):**
  1. Verified `berkowitz_det` against exact `fractions.Fraction` Gaussian elimination on random integer matrices across all sizes $m = 0, 1, \dots, 8$ (`310` matrices, **0** mismatches).
  2. Verified the M-matrix criterion in `certify_matrix_rho_le_1` via an independent Schur-complement proof for arbitrary $m \ge 1$ (irreducibility implies all proper leading principal minors $> 0$ when $\rho(B) \le 1$; conversely, Schur-complement monotonicity in $t \ge 1$ forces $\rho(B) \le 1$ when all proper leading principal minors $> 0$ and $\det(A) \ge 0$).
  3. Verified all **36** hardcoded games in `verify.py`'s `check_suite()` against an independent clean-room log-uniform grid-GFP solver (`12` points/decade from $10^{-12}$ to $1$, **0** discrepancies; critical $O(1/N)$ convergence confirmed on Suite `#29` `TRIAL-4948` with `4x` iterations yielding `3.96x` decay, and exact linear contraction factor $\approx 0.998760 < 1$ independently verified on `TRIAL-1187-R2`).
  4. Fuzzed both `almost_zero` and `value_one_2p` against the clean-room log-uniform grid-GFP solver across **2,500** freshly generated random adversarial 3–6-node 2-player `sBPA` games (with and without $D$, including `(E, b)`, `(a, E)`, `(E, E)`, and duplicate rules): **0** real discrepancies (`az_real=0`, `v1_real=0`; the 5 initial slow-converging `v1` suspects were all confirmed critical $O(1/N)$ convergence to $0$).

### 7.4 Minor Non-Blocking Nits (`R2-N1`–`R2-N3`) & Residuals

- **`R2-N1` (`PROOF.md:L123`, harmless typo):** Writes $V_X := Z_0(Z_1) \setminus W'$ instead of $V_X := Z_0(Z_1) \setminus (W' \cup \{\varepsilon\})$ (even though the preceding clause already notes $W' \cup \{\varepsilon\} \subseteq S$ trivially and `L131` writes $V_X \cup W' \cup \{\varepsilon\}$). Zero mathematical impact.
- **`R2-N2` (`PROOF.md:L150`, minor parenthetical omission):** Writes *"(and $r\gamma \notin T\Gamma^* \cup \{\varepsilon\}$ since $q_{(T)}(0) = q_{(T, b)}(0) = q_{(\varepsilon)}(0) = 0$)"* without also noting $q_{(\varepsilon, T)}(0) = q_{(\varepsilon, \varepsilon)}(0) = 0$ (or simply noting $q_{r\gamma}(0) \ge \delta_0 > 0$ whereas every $\beta \in T\Gamma^* \cup \{\varepsilon\}$ has $q_\beta(0) = 0$). Zero mathematical impact.
- **`R2-N3` (`verify.py:L1122–1129`, minor test-script comment detail):** On `TRIAL-1187-R2`, the standalone arithmetic sanity check plugs 1-step lower bounds `e0_r = 1/3`, `e4_r = 2/45`, `e1_r = 4/2025` into the monotone contraction formula rather than upper bounds; using the exact least-fixed-point pop-before-$T$ probabilities ($e_0 \approx 0.333336, e_4 \approx 0.044445, e_1 \approx 0.001975$) still yields exact linear contraction factor $\approx 0.998760 < 1$, and `almost_zero` itself certifies `TRIAL-1187-R2` via exact BBKO11 `Init + Main`.
- **Disclosed external theorem dependencies & scope residuals (properly declared in `PROOF.md` §5):**
  - Relies on published BBKO09 §4 / BBKO11 (*Inf. Comput.* **209**(8):1160–1183, 2011, `arXiv:1003.0118v1`, §6, Prop. 6.9 & Thm. 6.10) for $\mathrm{NP} \cap \mathrm{coNP}$ decidability of $(=1)$-winning qualitative reachability in stochastic BPA games, and published EY15 (*J. ACM* **62**(2):1–69, 2015) for Condon-hardness and static deterministic optimal strategies in 1-RSSG qualitative termination.
  - Settles **Question 1** of STACS 2009 §5 ($\mathrm{val}(\alpha) = 1$, arbitrary regular targets $T$ and initial configurations $\alpha \in \Gamma^*$) completely; **Question 2** (quantitative reachability $\mathrm{val}(\alpha) \ge \rho$ for arbitrary rational $\rho \in (0, 1)$) remains open and is explicitly declared a non-claim.
  - No machine-checked Lean 4 / Coq formalization is claimed.

