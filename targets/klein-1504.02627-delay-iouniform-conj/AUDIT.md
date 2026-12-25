# Blind Audit — `klein-1504.02627-delay-iouniform-conj`

- **Auditor:** `audit-5` (blind Pro audit; `notes/` unread)
- **Date:** 2026-12-25
- **Verdict:** **`PASS`** *(Pass 2 re-audit; upgraded from Pass-1 `NEEDS_FIX` after both blocking defects and all polish notes were cleanly resolved)*
- **Executive Summary:** The mathematics of **Theorem 1** (proving Conjecture 15 of Klein–Zimmermann *CSL 2015* for **arbitrary** $L \subseteq (\Sigma_I \times \Sigma_O)^\omega$ with zero Borel, regularity, determinacy, or Choice assumptions), **Corollary 1** (complete collapse of omnipotent `i.o.t.` and `h.t.` strategies), and **Corollary 2** ($\mathsf{EXPTIME}$-completeness for deterministic parity automata and undecidability for deterministic $\omega$-pushdown automata) is **100% sound, elementary, and verified** both line-by-line and via an independent zero-shared-code verifier (`/tmp/audit_klein.py`, exit `0`). In Pass 2 (`2026-12-25`), both Pass-1 blocking defects and all polish notes were verified fixed with `ZERO_LEFTOVERS` across `TARGET.md`, `PROOF.md`, and `verify.py`, bare `status: candidate` preserved, and both `verify.py` (AST-pure, exit `0`) and `/tmp/audit_klein.py` (exit `0`) re-verified clean. Ready for independent Gate 3 novelty audit (`watch-1`).

---

## 1. Primary-Source Verification (Compiled *LIPIcs* VoR)

Downloaded and inspected directly:
1. **Compiled *CSL 2015* LIPIcs Version of Record:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol041-csl2015/LIPIcs.CSL.2015.519/LIPIcs.CSL.2015.519.pdf` (`/tmp/klein_csl2015.pdf`, 15 pp., pp. 519–533, HTTP 200).
2. **Preprint `arXiv:1504.02627v1` (sole arXiv version):** `https://arxiv.org/pdf/1504.02627v1` (`/tmp/klein_arxiv_v1.pdf`, 19 pp., HTTP 200).

### VoR Metadata, License, and Journal-Extension Check
- **Venue & DOI:** *24th EACSL Annual Conference on Computer Science Logic (CSL 2015)*, *LIPIcs* vol. 41, pp. 519–533, `doi:10.4230/LIPIcs.CSL.2015.519`.
- **License:** Pure Open Access, **Creative Commons License CC-BY** (verified directly on VoR p. 519 footer).
- **Journal Extension Check:** Checked web/index listings for Klein & Zimmermann *"What are Strategies in Delay Games? Borel Determinacy for Games with Lookahead"* (`10.4230/LIPIcs.CSL.2015.519`, `1504.02627`) across *LMCS*, *Information and Computation*, and *TCS*: **no journal version exists** (their *LMCS* journal paper is a distinct paper, *"How much lookahead is needed to win infinite games?"* from *ICALP 2015* / `arXiv:1412.3701`, and Winter–Zimmermann *I&C* is on finite-state strategies). `arXiv:1504.02627` has only `[v1]`.

### Exact Rendered VoR Statements & Numbering Map
Every open-problem quote in `TARGET.md` matches the compiled *CSL 2015* VoR verbatim (once raw `\ref{...}` macros are rendered):
- **Conjecture 15 (§7, p. 532; `arXiv v1` Conjecture 1, p. 17):**
  > *"If Player $I$ wins $\Gamma(\mathrm{skip}(L))$, then she has an i.o.-uniform winning strategy for $\Gamma(\mathrm{skip}(L))$."*
  > *"Note that we do not impose any requirements on $L$. If the conjecture is true, then Theorem 8 is also true for i.o.t. strategies."*
- **§5, p. 529 (after Corollary 9):**
  > *"It is open whether these results hold for i.o.t. strategies as well. This is related to the strictness of the strategy hierarchy mentioned earlier: is there a winning condition $L$ such that Player $I$ has an omnipotent h.t. strategy for $L$, but no omnipotent i.o.t. strategy?"*
- **§8 (*Conclusion*), p. 532:**
  > *"does access to both player's previous moves, but not to the delay function under consideration, suffice to implement an omnipotent strategy? To answer this question, we currently work on resolving Conjecture 15."*
  > *"can one decide if Player $I$ has an omnipotent o.t. (l.c., i.o.t.) strategy for a given $\omega$-regular winning condition?"*

Complete VoR numbering mapping vs. raw `.tex` labels in `TARGET.md` / `PROOF.md`:

| Raw `.tex` label / file | Compiled *CSL 2015* LIPIcs VoR | `arXiv:1504.02627v1` |
|---|---|---|
| `Conjecture \ref{conj}` (`charac.tex` L15–18) | **Conjecture 15** (§7, p. 532) | Conjecture 1 (§7, p. 17) |
| `Lemma \ref{lem_uniform_iotrack}` (`charac.tex`) | **Lemma 14** (§7, p. 531) | Lemma 1 (§7, p. 17) |
| `Theorem~\ref{thm_universal_I}` (`results_skip.tex`) | **Theorem 8** (§5, p. 528; + Corollary 9, p. 529) | Theorem 5 (§5, p. 13) |
| `Theorem \ref{thm_dec_parity}` / `\ref{thm_dec_parity_I}` | **Theorem 11(1)** (§6, p. 530) | Theorem 7(1) (§6, p. 15) |
| `Theorem \ref{thm_dec_detpd}` / `\ref{thm_dec_detpd_I}` | **Theorem 12(1)** (§6, p. 530) | Theorem 8(1) (§6, p. 15) |
| `thm_strict_I_2` (`stratI.tex`) | **Theorem 6(2)** (§4.1, p. 526) | Theorem 3(2) (§4.1) |
| Skip symbol | $\triangleright$ (`\triangleright`, §3 p. 523) | $\triangleleft$ |

*(Note on minor typos in the paper itself: on VoR p. 531 §7, the text defines i.o.-uniformity for "$\Gamma_f(\mathrm{skip}(L))$" — a clear typo for $\Gamma(\mathrm{skip}(L))$, immediately corrected in Lemma 14; and on VoR p. 525 §4.1 item 3, the type signature of an i.o.t. strategy is $\Sigma_O^* \times \Sigma_I^* \to \Sigma_I^\omega$ while consistency writes $\tau(u_0\cdots u_{i-1}, v_0\cdots v_{i-1})$ and Theorem 6(2) p. 526 uses $(x, y) \in \Sigma_O^* \times \Sigma_I^*$. `PROOF.md` handles both cleanly.)*

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

- **Definitions (`PROOF.md:5–18`):** Exact match to VoR §2–3, §5, §7: Player $I$ moves first in each round $k \in \mathbb{N}$ ($\alpha(k) = \tau(\beta'[0..k-1])$), $\mathrm{skip}(L) = \{\binom{\alpha}{\beta'} : h(\beta') \in \Sigma_O^\omega \text{ and } \binom{\alpha}{h(\beta')} \in L\}$ (Player $I$ wins whenever $h(\beta')$ is finite), $\approx_\sigma$ matches VoR p. 531 word-for-word, and injectivity of $y \mapsto P(y)$ on fixed $(|y|, h(y))$ is exact (including $m = 0$ where $P(y) = ()$).
- **Theorem 1 (`PROOF.md:21–108`):** **Completely airtight, constructive (zero Choice, zero Borel/regularity assumptions, doesn't even require König's lemma):**
  - Recursion for $\sigma(x)$ on $n = |x|$ is strictly well-founded ($u_x(k) = \sigma(x[0..k-1])$ only invokes lengths $k < n$).
  - **Claim 1 (i.o.-uniformity):** $x_0 \approx_\sigma x_1 \implies (u_{x_0}, v_{x_0}) = (u_{x_1}, v_{x_1}) \implies \sigma(x_0) = \sigma(x_1)$. Exact.
  - **Claim 2 (non-emptiness & one-step persistence):** Induction on $|x|$ (base $n = 0$ vacuous $\epsilon \in S(\epsilon, \epsilon)$; inductive step checks $h(y^* \cdot c) = v_{xc}$, prefixes $k < n$ via $y^* \in S(u_x, v_x)$, and $k = n$ via $\tau(y^*) = \sigma(x) = u_{xc}(n)$). Exact even at $n = 0$.
  - **Claim 3 (winning in $\Gamma(\mathrm{skip}(L))$):**
    - Finite $h(\beta')$: immediate Player $I$ win.
    - Infinite $\beta = h(\beta')$: Claim 2 gives $P(y_{n+1}) \le_{\mathrm{lex}} P(y_n \cdot \beta'(n))$, with $p_r(y_n \cdot \beta'(n)) = p_r(y_n)$ for all $r < m_n$.
    - **Subclaim (induction on $j$):** Waiting until $n \ge M_j = \max(\{N_r : r < j\} \cup \{t_j\})$ guarantees $m_n \ge j + 1$ and $p_r(y_{n+1}) = P_r = p_r(y_n) = p_r(y_n \cdot \beta'(n))$ for all $r < j$, forcing $p_j(y_{n+1}) \le p_j(y_n)$ in $\mathbb{N}$, hence stabilization to $P_j$ for $n \ge N_j$. Evaluating at $n = N_j \ge N_{j-1}$ gives $P_{j-1} < P_j$. *(Confirmed independently that waiting for earlier coordinates to stabilize is genuinely necessary: `/tmp/audit_klein.py` constructs a concrete strategy where $p_0$ drops $1 \to 0$ and $p_1$ simultaneously jumps strictly UP $2 \to 3$, $P(y_6) = (1, 2) \to P(y_7) = (0, 3, 4)$!)*
    - **Consistency of $\binom{\alpha}{y_\infty}$ with $\tau$:** Checked for both $k = 0$ ($N = 1$, empty prefix) and $k \ge 1$: for $N = \max(\{N_r : r < k\} \cup \{k + 1\})$ and any $i < k$, strict monotonicity $p_r(y_N) \ge r \ge k > i$ and $P_r \ge r \ge k > i$ for all $r \ge k$ proves $y_N[0..k-1] = y_\infty[0..k-1]$, so $\tau(y_\infty[0..k-1]) = \tau(y_N[0..k-1]) = u_N(k) = \alpha(k)$. Since $h(y_\infty) = \beta = h(\beta')$, $\binom{\alpha}{y_\infty} \notin \mathrm{skip}(L) \implies \binom{\alpha}{\beta} \notin L \implies \binom{\alpha}{\beta'} \notin \mathrm{skip}(L)$. **100% airtight.**
- **Corollary 1 (`PROOF.md:112–127`):** Mathematical content is completely sound: $(1) \implies (2)$ per VoR §4.1 p. 525; $(2) \implies (3)$ self-contained and exact (verified unique decomposition $x = \square^{n_0-1} v_0 \cdots \square^{n_{i-1}-1} v_{i-1} \square^r$ and exact index alignment at $k = s_i + r$, $0 \le r < f(i)$); $(3) \implies (4)$ is Theorem 1; $(4) \implies (1)$ follows from VoR Lemma 14 (and the explicit $\hat{\sigma}_I$ construction is mathematically sound once the `a_0` variable-name collision in `PROOF.md:125` is fixed).
- **Corollary 2 (`PROOF.md:130–136`):** Exact immediate consequence of Corollary 1 + VoR Theorem 11(1) & Theorem 12(1) (p. 530).

---

## 3. Pass-1 Defects — All Resolved in Pass 2 (`2026-12-25`)

Both Pass-1 blocking defects and all polish notes were re-audited directly against `TARGET.md`, `PROOF.md`, and `verify.py`:
1. **[FIXED] Primary-source VoR citations & metadata:** Every raw `\ref{...}` macro and raw `.tex` filename across `TARGET.md`, `PROOF.md`, and `verify.py` was replaced with exact *CSL 2015* LIPIcs VoR citations (**Conjecture 15** §7 p. 532, **Lemma 14** §7 p. 531, **Theorem 8** §5 p. 528, **Corollary 9** §5 p. 529, **Theorem 11(1)** & **Theorem 12(1)** §6 p. 530, **Theorem 6(2)** §4.1 p. 526, §§4.1/5/8); `TARGET.md` frontmatter includes `vor_url`, `license: CC-BY`, no-journal-extension note, and exact `arXiv:1504.02627v1` numbering map while preserving bare `status: candidate`. Automated grep across `TARGET.md`, `PROOF.md`, and `verify.py` returned `ZERO_LEFTOVERS`.
2. **[FIXED] `PROOF.md:125` variable-name collision:** Output sequence letters renamed to $w_0 w_1 w_2 \cdots$ (`u_i(r) = w_r = \sigma(x' \square^r)`), keeping $a_0 \in \Sigma_I$ solely as the fixed fallback letter.
3. **[POLISH APPLIED]** Added skip-symbol notation note ($\triangleright$ in *CSL 2015* VoR, $\triangleleft$ in `arXiv v1`, $\square$ in `PROOF.md`), added accurate `Machine Verification Summary` section to `PROOF.md`, aligned `verify.py` docstring to accurately describe its $p_0$-drop witness and VoR Theorem 6(2), and strengthened `verify.py`'s self-AST check (`float`/`complex`/`Div`/`FloorDiv`). Both `verify.py` and `/tmp/audit_klein.py` re-run exit `0`.

---

## 4. Machine Verification Receipts

### Target `verify.py` (`.venv/bin/python -B -W error -u targets/klein-1504.02627-delay-iouniform-conj/verify.py`, exit `0`)
Verbatim stdout:
```
PASS: klein-1504.02627-delay-iouniform-conj (Claims 1-3 exhaustive depth<=5, p_0-drop witness, Cor 1 L_2 + h.t.->skip, AST clean)
```

### Independent Zero-Shared-Code Verifier (`.venv/bin/python -B -W error -u /tmp/audit_klein.py`, exit `0`)
Pure tuple/sentinel implementation (zero shared code with `verify.py`), including full AST purity check on `verify.py` (`float`/`complex`/`ast.Div`/`ast.FloorDiv`), unary & non-binary alphabet edge cases (`1x1, 2x1, 3x2`), adversarial `2x2` strategies depth $\le 5$, genuine strict-$p_1$-upward-jump cascading-drop witness ($P(y_6) = (1, 2) \to P(y_7) = (0, 3, 4)$), and full Corollary 1 round-trip `h.t. -> skip -> i.o.-uniform -> i.o.t.` verification on $L_0$ (Ex. 1), $L_1$ (Thm. 6(1)), and $L_2$ (Thm. 6(2)).
Verbatim stdout:
```
[AUDIT PASS] AST purity of verify.py: zero float/complex/Div/FloorDiv
[AUDIT PASS] Edge-case alphabets (1x1, 2x1, 3x2): Claims 1-3 exhaustive OK
[AUDIT PASS] Adversarial 2x2 strategies depth<=5: Claims 1-3 exhaustive OK
[AUDIT PASS] Genuine strict p_1 upward-jump witness: P(y_6)=(1, 2) -> P(y_7)=(0, 3, 4)
[AUDIT PASS] Corollary 1 full h.t.->skip->i.o.-uniform->i.o.t. on L_0, L_1, L_2 OK
INDEPENDENT_AUDIT_KLEIN_ALL_PASSED
```
