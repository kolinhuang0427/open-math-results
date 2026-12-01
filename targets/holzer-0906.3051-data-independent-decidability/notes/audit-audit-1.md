# Independent Adversarial Gate 3 Audit (Pass 1) — `holzer-0906.3051-data-independent-decidability`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Target:** `targets/holzer-0906.3051-data-independent-decidability/`
- **Primary Source:** Markus Holzer, Martin Kutrib, & Andreas Malcher, *"Multi-Head Finite Automata: Characterizations, Concepts and Open Problems"*, *EPTCS* **1**, pp. 94–113 (2009), `arXiv:0906.3051v1` (`tools/.arxiv_cache/eprint/0906.3051/csp.tex` `L205–275, L880–1034`, Open Problem (2)); reprinted in *Theoretical Computer Science* **412**(1–2):83–96 (2011), `doi:10.1016/j.tcs.2010.08.024`.
- **Verdict:** **FAIL (Pass 1 — `2` blocking defects `B1`–`B2`, both straightforward 1-pass surgical fixes in `PROOF.md`; core `1DIFA(2)` reduction, binary encoding, DI-testing gadget, primary source, prior art, and both verifiers are 100% sound).**

---

## 1. Primary-Source & Open-Status Verification (PASS)

- **Verbatim Primary-Source Audit (`tools/.arxiv_cache/eprint/0906.3051/csp.tex`):**
  - `L211–273`: Exact 9-tuple $\langle S, A, k, \delta, \triangleright, \triangleleft, s_0, F \rangle$, left endmarker $\triangleright$ at square $0$, right endmarker $\triangleleft$ at square $n+1$, initial configuration $(w, s_0, (1, \dots, 1))$, halting when $\delta$ is undefined, and acceptance upon halting in $s \in F$.
  - `L884–916`: Data-independent / oblivious definition ($f_M(|w|, i, t)$ depending only on $i, t, |w|$) and `Theorem \ref{equivalence-for-di}` ($\mathcal{L}(\mathrm{1DIFA}(k)) = \mathcal{L}(\mathrm{1NIFA}(k))$, $\mathcal{L}(\mathrm{2DIFA}(k)) = \mathcal{L}(\mathrm{2NIFA}(k))$).
  - `L927–928`: Every deterministic multi-head FA on unary inputs is data-independent.
  - `L1025–1034`: Open Problem (2) reproduced verbatim in [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/holzer-0906.3051-data-independent-decidability/TARGET.md) `L13–14`, with Open Problems (1) and (3) accurately scoped out as resolved elsewhere.
- **Prior-Art & Novelty Receipts:** Reviewed [`notes/novelty-gate2-watch-1.md`](file:///Users/kolinhuang/Documents/open-math/targets/holzer-0906.3051-data-independent-decidability/notes/novelty-gate2-watch-1.md), [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/holzer-0906.3051-data-independent-decidability/notes/novelty-gate2-watch-6.md), and [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/holzer-0906.3051-data-independent-decidability/notes/lit-check.md) (`50/50` *TCS* 2011 + `35/35` *EPTCS* 2009 S2 citers, `41`/`14` OC records, `16` full arXiv sources). Confirmed Open Problem (2) is genuinely open through Dec 2026; Elsevier *TCS* 2011 VoR paywall properly disclosed.

---

## 2. Blocking Defects (`FAIL` — Require Surgical Pass-2 Patch)

### `B1` (`PROOF.md` `L18`, Theorem 1 Part (3)) — Literally False Arithmetic-Hierarchy Completeness Claim for Unary `2DIFA(2)` Infiniteness & Finiteness
- **False statement in `PROOF.md` `L18`:**
  > *"non-emptiness and **infiniteness are $\Sigma_1^0$-complete** and emptiness/**finiteness are $\Pi_1^0$-complete** already for unary $\mathrm{2DIFA}(2)$"*
- **Why this is mathematically false:**
  - By decidability of membership (`Lemma 1`), $|L(M)| = \infty \iff \forall N\, \exists n \ge N\, (a^n \in L(M))$ sits in $\Pi_2^0$ (not $\Sigma_1^0$) and $|L(M)| < \infty \iff \exists N\, \forall n \ge N\, (a^n \notin L(M))$ sits in $\Sigma_2^0$ (not $\Pi_1^0$).
  - **Explicit $\Pi_1^0$-hardness disproof of $\Sigma_1^0$-membership:** Given any deterministic 1-tape TM $T$, effectively construct $T'$ that simulates $T$ and sweeps an ever-growing marker across its tape after every step (so $T'$ halts iff $T$ halts, and if $T$ never halts its space grows unboundedly), then apply Minsky's effective simulation to obtain a deterministic 2-counter machine $C'$ that halts iff $T$ halts and satisfies $\sup_t \max(c_1(t), c_2(t)) = \infty$ whenever $T$ does not halt. Let $M'_T$ be the unary `2DIFA(2)` (= unary `2DFA(2)`) that on $a^n$ moves both heads from $(1,1)$ to $(0,0)$ ($\triangleright$), simulates $C'$ using head positions $p_1, p_2 \in \{0, \dots, n\}$, **accepts** if either counter overflows (hits $\triangleleft$), and **rejects** if $C'$ halts. Then:
    - If $T$ does **not** halt, $C'$ eventually overflows every $n \ge 0$, so $L(M'_T) = \{a\}^*$ (infinite and universal);
    - If $T$ **halts** (with finite maximum counter value $N_{\max}$), $M'_T$ rejects every $n \ge N_{\max}$, so $L(M'_T) \subseteq \{a^0, \dots, a^{N_{\max}-1}\}$ (finite and non-universal).
  - Therefore, for unary `2DIFA(2)`:
    - **Infiniteness** is $\Pi_1^0$-hard (as well as $\Sigma_1^0$-hard), so **$\notin \Sigma_1^0$** (hence **NOT $\Sigma_1^0$-complete**; in fact $\Pi_2^0$-complete);
    - **Finiteness** is $\Sigma_1^0$-hard (as well as $\Pi_1^0$-hard), so **$\notin \Pi_1^0$** (hence **NOT $\Pi_1^0$-complete**; in fact $\Sigma_2^0$-complete).
  - *(Note: independently tested $M'_T$ computationally in Python on halting `N_max=3` vs. unbounded incrementing 2CMs — `acc == (n < 3)` vs. `acc == True` for all $n = 0..11$, `PASS`.)*
- **Required Fix:** Correct `PROOF.md L18` so it asserts only what is true and proved: for unary `2DIFA(2)`, **non-emptiness** is $\Sigma_1^0$-complete, **emptiness** is $\Pi_1^0$-complete, and **infiniteness** / **finiteness** are undecidable ($\Sigma_1^0$-hard and $\Pi_1^0$-hard; optionally noting the $\Pi_2^0$ / $\Sigma_2^0$ upper bounds). *(Bonus: including the 5-line $M'_T$ construction above also proves **universality, equivalence, and inclusion** are $\Pi_1^0$-complete already for unary **`2DIFA(2)`**, strengthening `L18`/`L131` and `TARGET.md L28` without needing a 3rd head!)*

### `B2` (`PROOF.md` `L16, L28–33, L131`) — Unproved Claims in `Lemma 1` (`1NIFA(k)` Membership) & Incomplete Sketch in §4.2 Item 6 (Unary `2DIFA`)
1. **`1NIFA(k)` membership bounds (`L16` vs. `L28–33`):** `Theorem 1` Part (2) (`L16`) states $O(2^{|S|} \cdot k|w|)$ time / $O(|S| + k \log |w|)$ space for `1NIFA(k)`, but `Lemma 1` (`L28–33`) contains zero proof of any `1NIFA(k)` bound (and `L30` writes $O(|S| kn)$ and $O(|S| n^k)$, which vanish at $n = 0$). Add the explicit 2-sentence proof in `Lemma 1` (e.g., powerset/subset simulation $R_t \subseteq S$ along the fixed oblivious trajectory: $O(|S|^2 \cdot 2^{|S|} k(n+1))$ or $O(2^{|S|} k(n+1))$ with prebuilt powerset `1DIFA(k)` — or even $O(|S|^3 k(n+1))$ by bounding non-looping stationary runs — and $O(|S| + k \log(n+2))$ space storing $R_t$, $k$ head positions, and a step counter up to $|S|(kn+1)$) and write $O(|S| k(n+1))$ / $O(|S|(n+2)^k)$ cleanly for $n \ge 0$.
2. **Unary `2DIFA` reduction details (`L131`):**
   - Explicitly include the initial `(-1, -1)` reset from $(1, 1)$ to $(0, 0)$ ($\triangleright$), since `csp.tex L240` initializes all heads at square $1$ (not $0$; already implemented as `CM_RESET` in `verify.py L634–640`).
   - Explicitly state the acceptance/rejection polarity for unary universality/equivalence/inclusion (either the 3rd-head $n$-step clock rejecting on 2CM halt and accepting on timeout or counter overflow for `2DIFA(3)`, or the cleaner overflow-accepting unbounded-2CM machine $M'_T$ for `2DIFA(2)`).

---

## 3. Verified Sound Core (`PROOF.md` §2–§4.2 Items 1–5) & Exact Verification Results

Everything in the core **one-way `1DIFA(2)`** proof (`PROOF.md` §3–§4.2 Items 1–5) was audited adversarially from scratch prior to consulting `notes/check-check-3.md` and is **100% mathematically sound**:
- **Exponentially padded trace encoding (§3.1, `L39–60`) & $2:1$-speed `1DIFA(2)` verifier (§3.2, `L62–111`):** Verified by strong induction that boundary propagation (`L89`) forces $x_s.\mathrm{first}=1 \iff s = 2^d$, $x_s.\mathrm{last}=1 \iff s = 2^{d+1}-1$, non-$\#$ at both block endpoints $2^d$ and $2^{d+1}-1$, unique head per block, exact left/stay/right transition verification across inter-cell `#` runs via `(pending_R, pending_L, head_seen)`, and exact $n = 2^{m+1}-1$ enforcement; for each $m \ge m_0$ there is a unique accepted trace $w_m$. Strict $T \times Q$ length-only data-independence holds for every $w \in A^n$ ($n \ge 0$).
- **Binary `{0,1}` macro-cycle $M_{\mathrm{bin}}$ (§4.1, `L117–122`) & Corollaries (§4.2 Items 1–5, `L125–130`):** Verified non-emptiness ($\Sigma_1^0$-complete), emptiness/universality/equivalence/inclusion ($\Pi_1^0$-complete via halting complement $\overline{M}_{\mathrm{bin}}$), infiniteness ($\Sigma_1^0$-hard), finiteness/regularity/context-freeness ($\Pi_1^0$-hard via Parikh non-semilinearity of $\{B(2^{m+1}-1) : m \ge m_0\}$), and `1DFA(2)` data-independence testing ($\Pi_1^0$-complete via `saw_q_acc_prev` + 1-step pause against $0^N$ with $\mathrm{enc}(x_1) \neq 0^B$; verified no forged `q_acc` can trigger before `ok` becomes `False` on any length $N$, even non-multiples of $B$).
- **Direct Execution & External AST Audit (`exit 0`, clean):**
  - [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/holzer-0906.3051-data-independent-decidability/verify.py) (`1,000` lines, `37` asserts): `exit 0` (`3.18s`), Suites `0–3` `ALL VERIFICATION SUITES PASS`; external AST `Div=[] FloorDiv=[] float=[] random=[]`.
  - [`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/holzer-0906.3051-data-independent-decidability/notes/indep_check_check-3.py) (`659` lines, `38` asserts): `exit 0` (`0.24s`), `INDEP_CHECK_3_HOLZER_0906_3051_PASS`; external AST `Div=[] FloorDiv=[] float=[] random=[]`.
  - **Extra independent adversarial checks (`exit 0`):** Tested `verify.py`'s binary `m_bin` exhaustively across all $2^n$ binary strings for $n = 0..8$ (`511` words) and diverse patterns across $n = 9..44$, plus `46` forged `q_acc` injections into `m_gadget_loop` — `100%` strictly data-independent (`PASS`).

---

## 4. Non-Blocking Nits & Publication Disclosures (Polish in Same Pass)

- **N1 (`PROOF.md` `L30, L64`):** Include left endmarker $\triangleright$ in the formal 9-tuple $\langle S, A, k, \delta, \triangleright, \triangleleft, s_0, F \rangle$ to match `csp.tex L212–213` verbatim (noting one-way machines never move left to read $\triangleright$).
- **N2 (`PROOF.md` `L68, L83`):** Transitioning from $s_0$ to $q_{\mathrm{rej}}$ at $n = 0$ halts at $t = 1$ (as in `verify.py L378`), not $t = 0$ (unless $\delta(s_0, (\triangleleft, \triangleleft))$ is undefined directly with $s_0 \notin F$).
- **N3 (`PROOF.md` `L130`):** Keep coordinates consistent when describing the `1DFA(2)` DI-testing gadget on $M_{\mathrm{bin}}$ (binary square $(2^m - 1)B + 1$ at offset `0` of `BIN_A`, or $(2^m)B$ after decoding $x_{2^m}$ in `BIN_FINAL_FIRST` matching `verify.py L565–566`, rather than symbol square $2^m$).
- **N4 (`PROOF.md` `L33`):** Clarify that the $\Pi_1^0$ check on $p_M(w, t)$ for $t \le |S|(kn+1)$ records both head positions and halting status (covering both halting-time matching and stationary-after-halt conventions, since any run still alive at step $|S|(kn+1)$ is permanently stationary).
- **N5 (Publication disclosures for `RESULTS.md`):** Carry the standard non-peer-review label and Elsevier *TCS* **412**(1–2):83–96 (2011, `doi:10.1016/j.tcs.2010.08.024`) paywalled VoR disclosure (verbatim verification performed against open-access *EPTCS* **1** / `arXiv:0906.3051v1/csp.tex`).


---

## 5. Pass-2 Re-Audit (`2026-12-01`, post-`#2171` patch)

- **Pass-2 Verdict:** **FAIL (1 tiny residual blocking gap `B3` introduced during the `B1` fix; all other Pass-1 defects `B1` false $\Sigma_1^0/\Pi_1^0$-completeness, `B2`, and `N1–N4` are completely and cleanly resolved).**

### Verified Fixed in Pass 2
- **Pass-1 `B1` (false $\Sigma_1^0 / \Pi_1^0$-completeness):** Removed; added the complete, sound overflow-accepting unbounded-2CM construction $M'_T$ (`PROOF.md L136`, `TARGET.md L28`, `verify.py L621–672, L988–999`), establishing $\Pi_1^0$-completeness of universality/equivalence/inclusion and simultaneous $\Sigma_1^0$- and $\Pi_1^0$-hardness of infiniteness/finiteness already for unary `2DIFA(2)`.
- **Pass-1 `B2` (`1NIFA(k)`/`2NIFA(k)` membership & unary 2CM details):** `Lemma 1` Part 2 (`PROOF.md L31`) now gives a complete, rigorous active-subset simulation proof for `1NIFA(k)` ($O(|S|^2 2^{|S|} k(n+1))$ time, $O(|S| + k \log(n+2))$ space) and `2NIFA(k)` ($O(|S|^2 2^{|S|} (n+2)^k)$ time, $O(|S| + k \log(n+2))$ space), with non-vanishing `(n+1)` / `(n+2)` bounds; `L134–136` includes the explicit `(-1,-1)` reset to `(0,0)` and accept/reject polarity.
- **Pass-1 `N1–N4`:** All four nits (9-tuple $\triangleright$ at `L30, L66`, $n=0$ halting at $t=1$ at `L70, L85`, binary coordinate $2^m B$ at `L132`, halting-status $\widehat{p}_M(w, t)$ at `L34`) cleanly resolved.
- **Fresh Script Re-Run & AST Audit (`exit 0`, AST clean):**
  - [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/holzer-0906.3051-data-independent-decidability/verify.py) (`1,011` lines, `39` asserts, `3.79s`): `ALL VERIFICATION SUITES PASS` (Suites `0–3`, including `M'_T` halting `{a^n : n < 3}` and unbounded `{a}^*`); external AST `Div=[] FloorDiv=[] float=[] random=[]`.
  - [`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/holzer-0906.3051-data-independent-decidability/notes/indep_check_check-3.py) (`659` lines, `38` asserts, `0.23s`): `INDEP_CHECK_3_HOLZER_0906_3051_PASS`; external AST `Div=[] FloorDiv=[] float=[] random=[]`.

### Residual Blocking Defect `B3` (`PROOF.md` `L18, L136` & `TARGET.md` `L28`) — Unproved $\Pi_2^0$-Completeness / $\Sigma_2^0$-Completeness Claim
- **Defect:** `PROOF.md L18` (`Theorem 1` Part 3), `PROOF.md L136`, and `TARGET.md L28` assert that unary `2DIFA(2)` infiniteness is **$\Pi_2^0$-complete** and finiteness is **$\Sigma_2^0$-complete** (*"Together with `Lemma 1` Part 3, ... infiniteness is both $\Sigma_1^0$-hard and $\Pi_1^0$-hard (and $\in \Pi_2^0$, in fact $\Pi_2^0$-complete, hence $\notin \Sigma_1^0$)"*). While mathematically true, **$\Pi_2^0$-hardness / $\Sigma_2^0$-hardness is never proved in `PROOF.md`** — being both $\Sigma_1^0$-hard and $\Pi_1^0$-hard plus belonging to $\Pi_2^0$ does **not** imply $\Pi_2^0$-completeness (e.g., $\mathrm{HALT} \oplus \overline{\mathrm{HALT}} \in \Delta_2^0 \subsetneq \Pi_2^0$).
- **Two Clean 1-Minute Fixes (choose either):**
  - **Option A (trim to what is proved):** Remove *"indeed $\Pi_2^0$-complete and $\Sigma_2^0$-complete respectively"* (`PROOF.md L18`), *"in fact $\Pi_2^0$-complete"* / *"in fact $\Sigma_2^0$-complete"* (`PROOF.md L136`), and *"$\Pi_2^0$-complete and $\Sigma_2^0$-complete"* (`TARGET.md L28`), stating only the fully proved *"both $\Sigma_1^0$-hard and $\Pi_1^0$-hard (hence outside $\Sigma_1^0 \cup \Pi_1^0$), with $\Pi_2^0$ / $\Sigma_2^0$ upper bounds."*
  - **Option B (add the 6-line proof of $\Pi_2^0$-hardness from `TOT`):** Given TM $T$, build 2CM $C_{\mathrm{TOT}}$ simulating $T(0), T(1), T(2), \dots$ sequentially (passing through `DONE_X` after each $T(x)$ halts, with cumulative peak counter $N_x \ge 2^x \to \infty$). Let unary `2DIFA(2)` $M_{\mathrm{TOT}}$ reset to $(0, 0)$, maintain a 1-bit flag `hit_n` (set to `True` whenever an `INC` lands at square $n$, tested by probing $+1$ for $\triangleleft$ and stepping $-1$ back), reject on $\triangleleft$ overflow, and **accept** upon reaching `DONE_X` with `hit_n == True`. Then $T \in \mathrm{TOT} \implies L(M_{\mathrm{TOT}}) \supseteq \{a^{N_x} : x \ge 0\}$ is infinite, while $T \notin \mathrm{TOT}$ (least diverging $x_0$) $\implies L(M_{\mathrm{TOT}}) \subseteq \{a^0, \dots, a^{N_{x_0 - 1}}\}$ is finite.
- **Minor non-blocking script nit (`verify.py` `L985`):** `if n >= 1:` was accidentally unindented 4 spaces out of the `for n in range(0, 12):` loop (so `assert hit_loop` only checks `n = 11` instead of `n = 1..11`); re-indent 4 spaces in the same pass.


---

## 6. Pass-3 Final Re-Audit (`2026-12-01`, post-`#2185` patch)

- **Final Verdict:** **PASS (`0` blocking defects remaining; ready for publication).**
- **Verified fixed in Pass 3:**
  - `B3` cleanly resolved via Option A across [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/holzer-0906.3051-data-independent-decidability/TARGET.md#L28) (`L28`) and [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/holzer-0906.3051-data-independent-decidability/PROOF.md#L18) (`L18, L136`): all unproved $\Pi_2^0$/$\Sigma_2^0$-completeness wording removed, retaining strictly what is proved (non-emptiness $\Sigma_1^0$-complete, emptiness/universality/equivalence/inclusion $\Pi_1^0$-complete, and infiniteness/finiteness both $\Sigma_1^0$-hard and $\Pi_1^0$-hard — hence outside $\Sigma_1^0 \cup \Pi_1^0$ — with $\Pi_2^0$/$\Sigma_2^0$ upper bounds, already for unary `2DIFA(2)`).
  - Script nit fixed at [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/holzer-0906.3051-data-independent-decidability/verify.py#L985-L986) (`L985–986`): `if n >= 1: assert hit_loop` re-indented inside `for n in range(0, 12):`.
- **Fresh post-edit execution & external AST audit (`exit 0`, clean):**
  - `verify.py` (`1,011` lines, `39` asserts, `3.66s`): Suites `0–3` `ALL VERIFICATION SUITES PASS`; external AST `Div=[] FloorDiv=[] float_const=[] float_call=[] random=[]`.
  - `notes/indep_check_check-3.py` (`659` lines, `38` asserts, `0.21s`): `INDEP_CHECK_3_HOLZER_0906_3051_PASS`; external AST `Div=[] FloorDiv=[] float_const=[] float_call=[] random=[]`.
- **Disclosures for `RESULTS.md`:** Carry the standard non-peer-review label, Elsevier *TCS* **412**(1–2):83–96 (2011, `doi:10.1016/j.tcs.2010.08.024`) paywalled VoR disclosure (verbatim audited against open-access *EPTCS* **1** / `arXiv:0906.3051v1/csp.tex`), and Open Problems (1) & (3) out-of-scope note (solved elsewhere by Kutrib–Malcher–Pighizzini 2014 and Ďuriš–Královič–Pardubská 2020).
