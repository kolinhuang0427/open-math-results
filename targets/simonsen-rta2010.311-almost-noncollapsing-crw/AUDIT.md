# Adversarial Blind Audit (Pass 1) — `simonsen-rta2010.311-almost-noncollapsing-crw`

- **Auditor:** `audit-5` (Pro, blind Pass 1; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary *LIPIcs* VoR PDF/landing page)
- **Date:** 2026-12-26
- **Verdict:** **`PASS`** (zero blocking defects; every hypothesis, definition, metric bound, ordinal-induction step, and strengthening in `PROOF.md` is mathematically airtight, `verify.py` is zero-import pure exact integer/symbolic Python passing with zero warnings, and an independent zero-shared-code position-oracle verifier confirms all constructions).

---

## 1. Primary-Source Verification (*LIPIcs* VoR PDF & Landing Page)

- **LIPIcs landing page:** `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2010.311` — confirms `doi:10.4230/LIPIcs.RTA.2010.311`, `urn:nbn:de:0030-drops-26609`, publication date `2010-07-06`, status `Published`, license `https://creativecommons.org/licenses/by-nc-nd/3.0/legalcode` (`CC BY-NC-ND 3.0`), zero errata.
- **VoR PDF:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol006-rta2010/LIPIcs.RTA.2010.311/LIPIcs.RTA.2010.311.pdf` downloaded to `/tmp/audit5_simonsen_rta2010.pdf` (`164,746` bytes, `14` pages = printed pp. 311–324).
- **SHA-256 (exact match with `TARGET.md`):**
  `30051f39912aed0b763529f46a9eae428fcb73236286a49927b91c1d28a9bba6`
- **Full 14-page inspection (high-res visual on PDF pp. 1, 4–5, 13; full text on all 14 pages):**
  - **PDF p. 1 (printed p. 311):** confirms author Jakob Grue Simonsen, title *Weak Convergence and Uniform Normalization in Infinitary Rewriting*, *RTA 2010* (Edinburgh, July 2010), *LIPIcs* **6**:311–324, `DOI: 10.4230/LIPIcs.RTA.2010.311`.
  - **PDF p. 14 (printed p. 324):** confirms exact license `Creative Commons Attribution Non-Commercial No Derivatives License ... by-nc-nd/3.0/`.
  - **PDF pp. 4–5 (printed pp. 314–315, high-res visual + text):** confirms exact Definitions 2.1–2.6:
    - **Def. 2.1–2.2 (positions, metric, iTRS):** root position $\epsilon$ ($|\epsilon| = 0$), subterm at $i \cdot p$, $d(s, t) = 2^{-k}$ ($k$ = length of shortest differing position), $\mathrm{Ter}^\infty(\Sigma, V)$ metric completion, iTRS rules $l \to r$ with finite non-variable $l$, $r \in \mathrm{Ter}^\infty(\Sigma, V)$, $\mathrm{Var}(r) \subseteq \mathrm{Var}(l)$, collapsing iff $r \in V$. **Confirmed:** erasing rules are explicitly allowed (Simonsen's own orthogonal Example 2.5 on p. 315, $\{f(g(x), a) \to a, f(a, x) \to g(x)\}$, is erasing!).
    - **Def. 2.4 (orthogonal):** left-linear + non-overlapping at all non-variable positions (allowing only $p = \epsilon$ with identical rule).
    - **Def. 2.6 (weak & strong convergence):** $s \twoheadrightarrow_w t$ = closed weakly (Cauchy) continuous transfinite reduction $(s_\beta)_{\beta < \alpha'+1}$ (without requiring redex depths to tend to $\infty$; see also Example 2.8 & Fig. 1, pp. 315–316); $s \twoheadrightarrow_s t$ additionally requires contracted redex depth $d_\beta \to \infty$ at every limit ordinal (hence $s \twoheadrightarrow_s t \implies s \twoheadrightarrow_w t$).
  - **PDF p. 13 (printed p. 323, high-res visual + text):** confirms **Conjecture 5.1** verbatim match with `TARGET.md` line 25:
    > **Conjecture 5.1.** Let $R$ be an orthogonal iTRSs such that (i) $R$ has a finite set of rules, and (ii) $R$ is almost non-collapsing (that is, $R$ has at most one collapsing rule $l \to x$ and the only variable occurring in $l$ is $x$). Then, $CR^\infty_{\mathrm{w}}(R)$.
    > If (ii) does not hold, then $CR^\infty_{\mathrm{w}}(R)/{\sim_h}$ where $\sim_h$ is equivalence modulo identification of hypercollapsing subterms (see for example [11, 9] for definitions).
    *(Confirmed: 0 collapsing rules trivially satisfies "at most one collapsing rule"; Conjecture 5.2 is explicitly excluded from this target.)*

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Section 1 (`R_3` hypotheses, lines 30–46):** Airtight. $R_3 = \{r_1: f(g(x,y)) \to f(y),\; r_2: h(c(x)) \to h(x),\; r_3: h(d) \to e\}$ over $\Sigma_3 = \{f/1, g/2, h/1, c/1, d/0, e/0\}$ is a finite ($|R_3| = 3$), valid iTRS (finite non-variable LHSs, finite RHSs, $\mathrm{Var}(r_i) \subseteq \mathrm{Var}(l_i)$), left-linear, right-linear, strictly non-collapsing ($0$ collapsing rules), and non-overlapping (root symbols $\{f, h\}$ are disjoint from all strict non-variable subterm roots $\{g, c, d\}$, and at $\epsilon$ only $l_2, l_3$ share root $h$ but clash at position $1$: $c \neq d$).
- **Section 2 (Cauchy construction of $T_n, U, E$, lines 48–69):** Airtight. Verified $d(T_{n, m_1}, T_{n, m_2}) = 2^{-m_1}$, $d(W_{m_1}, W_{m_2}) = 2^{-m_1}$, $d(c^{m_1}(d), c^{m_2}(d)) = 2^{-m_1}$, $d(E_{m_1}, E_{m_2}) = 2^{-m_1}$, continuity equations $T_n = g(h(c^n(d)), T_{n+1})$, $U = g(h(c^\omega), U)$, $E = g(e, E)$, and complete position tables for $f(T_n)$, $t_1 = f(U)$, $t_2 = f(E)$.
  - *Minor non-blocking phrasing nit (line 57):* Writing "$g(h(c^m(d)), W_m)$ and $W_{m+1}$ agree at all positions except $2^j \cdot 1 \cdot 1^{m+1}$ ($0 \le j \le m$, minimal length $m + 2$)" omits mentioning their strict child extensions $2^j \cdot 1 \cdot 1^{m+2}$ (where $W_{m+1}$ has $d$ and the left term has no node); the *minimal* differing positions are indeed $2^j \cdot 1 \cdot 1^{m+1}$ of minimal length $m + 2$, so $d(g(h(c^m(d)), W_m), W_{m+1}) = 2^{-(m+2)} \to 0$ is exact.
- **Section 3 (Branch 1: $s \twoheadrightarrow_w t_1$, lines 70–84):** Airtight. $s_n = f(T_n) \xrightarrow{r_1, \epsilon} f(T_{n+1}) = s_{n+1}$ uses valid infinite substitution $\theta_n(y) = T_{n+1}$ (Def. 2.3); minimal differing positions $q_{n,k} = 1 \cdot 2^k \cdot 1 \cdot 1^{n+k+1}$ have length $n + 2k + 3$, uniquely minimized at $k = 0$ with $d(s_n, t_1) = 2^{-(n+3)} \to 0$, giving a length-$\omega$ closed weakly continuous reduction $s \twoheadrightarrow_w t_1$.
- **Section 4 (Branch 2: $s \twoheadrightarrow_s t_2$, lines 86–98):** Airtight. Triangular schedule $N_k = k(k+1)/2$ contracts $r_2$ $k$ times and $r_3$ once at position $p_m = 1 \cdot 2^k \cdot 1$ (depth $k + 2$); for all $m \in [N_k, N_{k+1})$, exact distance $d(u_m, t_2) = 2^{-(k+2)} \to 0$ and redex depth $k + 2 \to \infty$, giving $s \twoheadrightarrow_s t_2$ (hence $s \twoheadrightarrow_w t_2$) of length $\omega$.
- **Section 5 (Non-joinability: Lemmas 1–2, lines 100–124):** Airtight.
  - **Lemma 1:** Exhaustive check of every valid position in $t_1 = f(U)$ and $t_2 = f(E)$ shows every 1-step reduct of $t_1$ equals $t_1$ (root $r_1$ and $1 \cdot 2^k \cdot 1$ $r_2$ are exact self-loops) and every 1-step reduct of $t_2$ equals $t_2$ (root $r_1$ only).
  - **Lemma 2:** Transfinite induction over arbitrary ordinals $\alpha$ (including limit ordinals via metric continuity $d(t, z_\gamma) = \lim_{\delta \to \gamma} d(z_\delta, z_\gamma) = 0 \implies z_\gamma = t$) proves $t_i \twoheadrightarrow_w u \implies u = t_i$.
  - Exact separation at position $1 \cdot 1$ (length 2): $h \neq e \implies d(t_1, t_2) = 2^{-2}$. And since $R_3$ has 0 collapsing rules, $\sim_h$ is equality, so $\mathrm{CR}^\infty_w(R_3)/{\sim_h}$ fails too.
- **Strengthening $R_4$ (Finite Ground Starting Term, lines 126–144):** Airtight. Adding $r_4 : G(x) \to g(h(x), G(c(x)))$ over fresh $G/1$ preserves finiteness ($|R_4| = 4$), orthogonality, and non-collapsingness (and `PROOF.md` accurately does NOT claim right-linearity for $R_4$). Starting from finite ground term $s_{\mathrm{fin}} = f(G(d))$, verified:
  - Branch 1 ($3$-step cycles $r_4, r_4, r_1$): exact shortest differing position length $k + j + 1$ ($j \in \{0, 1, 2\}$) since $k + 2i + 3 \ge k + 3 \ge k + j + 1$, giving $d(v_{3k+j}, t_1) = 2^{-(k+j+1)} \to 0$.
  - Branch 2 (unfold $r_4$ at $1 \cdot 2^k$ depth $k + 1$, then $r_2^k, r_3$ at $1 \cdot 2^k \cdot 1$ depth $k + 2$): exact redex depth $\ge k + 1 \to \infty$ and $d(\cdot, t_2) \le 2^{-(k+1)} \to 0$, giving $f(G(d)) \twoheadrightarrow_s t_2$.
  - Neither $t_1$ nor $t_2$ contains $G$, so Lemmas 1–2 hold verbatim in $R_4$.
- **Scope and Non-Claims (lines 148–152):** Accurately scopes to Conjecture 5.1, excludes Conjecture 5.2 (noting $t_1 \sim_c t_2$), and verifies consistency with Corollary 4.2 and Proposition 2.13. *(Minor non-blocking note: the standard "not externally peer-reviewed / not Lean 4" bullet is present in `TARGET.md` line 55 and absent from `PROOF.md` lines 148–152; also note $r_1$ is erasing, which is fully allowed by Conjecture 5.1 and neither file claims a non-erasing counterexample.)*

---

## 3. Verification Script, AST Audit & Independent Clean-Room Check

### 3.1 Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/simonsen-rta2010.311-almost-noncollapsing-crw/verify.py` (exit `0`, zero warnings):
```text
[OK] R_3: 3 rules, valid iTRS, non-collapsing, orthogonal, right-linear
[OK] R_4: 4 rules, valid iTRS, non-collapsing, orthogonal
[OK] Cauchy convergence of T_{n,m}, W_m, E_m verified: exact diff depth = m_1
[OK] R_3 Branch 1 (s_n -> s_{n+1}, n=0..25): exact diff depth = n + 3 to t_1
[OK] R_3 Branch 2 (91 steps, stages k=0..12): exact redex & diff depth = k + 2 to t_2
[OK] R_4 finite-start Branch 1 (51 steps from f(G(d))): exact diff depth k + j + 1 to t_1
[OK] R_4 finite-start Branch 2 (104 steps from f(G(d))): exact redex & diff depth to t_2
[OK] Invariance verified up to depth 20: 211 positions in t_1 (20 self-loops), 40 positions in t_2 (1 self-loop); separation d(t_1, t_2) = 2^(-2)
ALL CHECKS PASSED
```

### 3.2 External Full AST Audit & Bytecode Check
- **Imports:** `[]` (**zero imports**).
- **Banned constants/ops/calls:** `[]` — zero `float`/`complex` constants, zero `Div`/`FloorDiv`/`Pow`/`Mod`, zero banned calls (`float`, `complex`, `Decimal`, `Fraction`, `pow`, `round`, `divmod`, `eval`, `exec`, `compile`, `__import__`).
- **Shift/bitwise ops across `BinOp` + `AugAssign` + `UnaryOp`:** `{}` (**0** ops).
- **Bytecode hygiene:** `find targets/simonsen-rta2010.311-almost-noncollapsing-crw -name "__pycache__" -o -name "*.pyc"` returned empty (`0` files).

### 3.3 Independent Zero-Shared-Code Clean-Room Verification (`/tmp/audit5_simonsen_clean.py`)
Built a completely independent coinductive **position-oracle** model (`pos tuple -> symbol | None`, zero AST/HOLE code shared with `verify.py`) and ran under `.venv/bin/python -B -W error -u /tmp/audit5_simonsen_clean.py` (exit `0`, zero warnings):
```text
CLEAN_R3_B1 PASS: 21 position-oracle steps f(T_n)->f(T_{n+1}), exact diff depth n+3
CLEAN_R3_B2 PASS: 105 steps (k=0..13), exact redex & diff depth k+2 to t2
CLEAN_INV PASS: depth<=22 invariance t1 (254 pos, 22 self-loops), t2 (44 pos, 1 self-loop), sep=2^-2
CLEAN_R4 PASS: finite ground f(G(d)) B1=60 steps (k+j+1), B2=119 steps (strong to t2)
```

---

## 4. Hygiene & Metadata Check

- **`tools/gen_index.py:parse_target_md`:** parsed `targets/simonsen-rta2010.311-almost-noncollapsing-crw/TARGET.md` cleanly (`slug='simonsen-rta2010.311-almost-noncollapsing-crw'`, `status='candidate'`, `owner='scout-2'`, `identifiers=['doi:10.4230/LIPIcs.RTA.2010.311', 'urn:nbn:de:0030-drops-26609']`).
- **LaTeX `$` delimiter parity (outside code spans/blocks, ignoring `\$`):**
  - `TARGET.md` (`55` lines, `6,723` B): `$$=2` (even), single `$=214` (even).
  - `PROOF.md` (`152` lines, `18,682` B): `$$=18` (even), single `$=1046` (even).
- **Leak check:** zero occurrences of `file://`, `notes/`, `## Literature Check`, `OpenAlex`, `429`, or `503` in `TARGET.md` or `PROOF.md`.
