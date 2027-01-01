# Independent Blind Adversarial Audit: `dallago-martini-lmcs2012-cps-cbv-cbn-steps`

- **Target:** [`TARGET.md`](TARGET.md) — Ugo Dal Lago and Simone Martini, *"On Constructor Rewrite Systems and the Lambda-Calculus"*, *Logical Methods in Computer Science* **8**(3:12), pp. 1–27 (2012), `doi:10.2168/LMCS-8(3:12)2012`, `lmcs:1213`, `arXiv:1208.0515`, Section 5 (*Variations: Call-by-Name Reduction*, VoR PDF pp. 22–26; conjecture pp. 25–26, `wie.tex` L1932–1938).
- **Audited files (Pass 2):** [`TARGET.md`](TARGET.md) (`41L`), [`PROOF.md`](PROOF.md) (`206L`), [`verify.py`](verify.py) (`542L`, `17,289` B, `3,935` AST nodes, SHA-256 `2f6f8ac10afe2104f918e03970223253ce4cbc6eff4dae90ef4eb7b7f72deed0`). *(Pass 1 audited `TARGET.md` `47L`, `PROOF.md` `206L`, `verify.py` `531L`, `16,743` B, `3,836` AST nodes, SHA-256 `8c548d37a54f59dbd20cf78b4d534603c9e8bf0bb09f7f851c6ae5388d057730`.)*
- **Blindness:** Conducted strictly from scratch reading only `TARGET.md`, `PROOF.md`, `verify.py`, the compiled LMCS VoR PDF (`lmcs1213.pdf`), and the arXiv source (`1208.0515.src` / `wie.tex`), plus zero-credit web checks on the citing literature. No `notes/`, `scratch/`, `RESULTS.md`, or prior board history were read in Pass 1 or Pass 2, and zero OpenAlex credits were spent.
- **Verdict:** **`PASS`** (Pass 2 — `0` blockers, `0` nits; all 3 Pass-1 blockers and all 4 non-blocking nits are completely resolved with zero regressions, zero mathematical gaps, zero leaks, and deterministic pure-integer `verify.py` exit `0`).

---

## 1. Primary-Source Alignment Audit (`TARGET.md` / `PROOF.md` vs. Compiled VoR PDF `lmcs1213.pdf`)

Verified directly against the compiled LMCS VoR PDF (`lmcs1213.pdf`, 27 pp., `319,577` B, SHA-256 `0e87bdf400b0c70ff9e21619b0c00eb89832f67b9803f967a2ca551d7f9d1449`) and `1208.0515.src` (`wie.tex`):

- **Exact matches:** Authors (`Ugo Dal Lago`, `Simone Martini`), venue (`Logical Methods in Computer Science`, Vol. 8 (3:12), 2012, pp. 1–27), DOI (`10.2168/LMCS-8(3:12)2012`), `lmcs:1213`, `arXiv:1208.0515`, VoR PDF byte size (`319,577` B) and SHA-256, Section 5 heading (*Variations: Call-by-Name Reduction*), definitions of $|M|$, values, $\to_v$, $\to_h$, $\mathrm{Time}_v$, $\mathrm{Time}_h$, and `wie.tex` line citations (`L166–199`, `L1689`, `L1694–1705`, `L1923`, `L1932–1938`, `L1940`).
- **Mismatches (recorded in Blocker 2 & Nit 1):**
  - **License (`TARGET.md` L11):** Lists arXiv non-exclusive license instead of VoR PDF p. 27's **`Creative Commons Attribution-NoDerivs License`** (`CC BY-ND 2.0`, `http://creativecommons.org/licenses/by-nd/2.0/`).
  - **Published date (`TARGET.md` L12, L20):** Lists `2012-08-14` instead of VoR PDF p. 1's **`Published Aug. 13, 2012`** (Submitted Nov. 6, 2009).
  - **Verbatim quote (`TARGET.md` L24, `PROOF.md` L5):** Retains unexpanded raw LaTeX `~\cite{Plotkin75tcs}` and `` ``yes'' `` instead of compiled VoR PDF pp. 25–26 `[Plo75]` and `“yes”` / `"yes"`; VoR page numbers (`pp. 25–26`; Theorem 5.6 on `p. 25`) are missing.
  - **Title hyphenation (Nit 1):** VoR p. 1 uses `Lambda-Calculus` (hyphenated).
- **Prior-art check:** Checked the citing papers flagged in `TARGET.md` L31 (`10.1145/2784731.2784753` = Avanzini–Dal Lago–Moser *ICFP 2015*; `10.1109/lics52264.2021.9470630` = Accattoli–Condoluci–Sacerdoti Coen *LICS 2021*; `10.4230/lipics.csl.2022.4` = Accattoli–Leberle *CSL 2022*) and broader Plotkin/Accattoli/Dal Lago/Forster CPS cost-model literature; no published resolution of this specific conjecture was found.

---

## 2. Line-by-Line Mathematical Proof Audit (`PROOF.md`)

- **Section 1 & Lemma 1 (Substitution Lemma, L28–55) — SOUND.** Standard structural induction on $M$ for both LTR and RTL Plotkin CPS translations; $\to_v$'s exact one-step diamond property holds on all (open and closed) $\lambda$-terms because every $\to_v$-redex $(\lambda x.\, P)\, V$ has $V \in \{y, \lambda z.\, Q\}$ containing zero weak-CbV redexes, so distinct $\to_v$-redexes are always strictly disjoint.
- **Theorem 1 (Closed Terms, L59–103) — SOUND.**
  - Part (1) ($|\llbracket M \rrbracket| \le 7|M| - 3$, $|\llbracket M \rrbracket\, I| \le 7|M|$): exact structural induction (with one tiny prose-counting nit at L71; see Nit 2).
  - Part (2) (Continuation Lemma & $\mathrm{Time}_h(\llbracket M \rrbracket\, I) = 6\,\mathrm{Time}_v(M) + 2$): strong induction on $n$ verified step by step ($1 + (6n_1+1) + 1 + (6n_2+1) + 1 + 1 + (6n_3+1) = 6n + 1$, plus $1$ for $I\, \Psi(V) \to_h \Psi(V)$). Because $M$ is closed, every $\to_v$-normal form is a closed abstraction, so no stuck applications arise and substitutions are capture-free.
  - Part (3) (Divergence equivalence for closed terms): sound by induction on $T \in \mathbb{N}$ (the 3-way split on closed $M_1\, M_2$ is genuinely exhaustive because closed normal forms are values).
  - Part (4) (RTL variant): sound symmetrically under $\to_{vr}$.
- **Lemma 2 (`ws` and `bs_lam` invariance, L107–126) — SOUND.** Both substitution preservation ($\mathrm{ws}(t\{V/x\}) = \mathrm{ws}(t)$, $\mathrm{bs}_{\lambda}(t\{V/x\}) \le \max(\mathrm{bs}_{\lambda}(t), \mathrm{bs}_{\lambda}(V))$) and $\to_v$-monotonicity ($\mathrm{bs}_{\lambda}(t') \le \mathrm{bs}_{\lambda}(t)$) hold for all open terms because $\to_v$ never reduces under $\lambda$.
- **Theorem 2 Part (1) (Open-Term Polynomial Bound, L128–151) — SOUND.** Lexicographic induction on $(n, \mathrm{ws}(M))$ verified across all 5 cases with exact step-count arithmetic (notably Case 5: $4 + 4b(n_1 + n_2 + n_3) + 4(\mathrm{ws}(M_1) + \mathrm{ws}(M_2)) + 4\mathrm{ws}(P) \le 4b(n - 1) + 4\mathrm{ws}(M) + 4b = 4bn + 4\mathrm{ws}(M)$) and verified capture-avoidance on open values.
- **Theorem 2 Part (2) (Open-Term Divergence, L15, L121, L152–154) — FALSE (see Blocker 1).**
- **Proposition 3 (Tightness Family $M_{k,m} = \mathrm{church}(k)\, S_m\, I\, x$, L156–172) — SOUND.** Independently verified $|M_{k,m}| = 2k + 3m + 14$, $\mathrm{Time}_v(M_{k,m}) = 2k + 3$, and $\mathrm{Time}_h(\llbracket M_{k,m} \rrbracket\, I) = (6k + 18) + km + 6(k - 1) + 10 = 12k + km + 22 = 6\,\mathrm{Time}_v(M_{k,m}) + 2 + (km + 2)$ (with one minor continuation-index notation slip at L170; see Nit 3).

---

## 3. Concrete Blockers (`B = 3`)

### Blocker 1 (Mathematical Error — Theorem 2(2) is FALSE on Open Terms; `PROOF.md` L15, L121, L152–154; `TARGET.md` L36)

`PROOF.md` Theorem 2(2) (and L15 summary, plus `TARGET.md` L36 *"and divergence preservation"*) claims that for every (possibly open) $\lambda$-term $M$:
$$\mathrm{Time}_v(M) = \omega \implies \mathrm{Time}_h(\llbracket M \rrbracket\, I) = \omega.$$

**This implication is false.** Take the open term
$$M := (x\, y)\, \Omega,$$
where $x, y$ are free variables and $\Omega = (\lambda w.\, w\, w)(\lambda w.\, w\, w)$ (or $M = (x\, I)\, \Omega$).
- Under weak call-by-value $\to_v$ (and $\to_{vl}$), $M$ has a single $\to_v$-redex $\Omega$ and reduces $M \to_v M \to_v \cdots$ forever, so **$\mathrm{Time}_v(M) = \omega$**.
- Under weak call-by-name $\to_h$, letting $K_1 := \lambda m.\, \llbracket \Omega \rrbracket\, (\lambda n.\, m\, n\, I)$, we get:
  $$\llbracket (x\, y)\, \Omega \rrbracket\, I \to_h^1 \llbracket x\, y \rrbracket\, K_1 \to_h^1 \llbracket x \rrbracket\, (\lambda m'.\, \llbracket y \rrbracket\, (\lambda n'.\, m'\, n'\, K_1)) \to_h^4 x\, y\, K_1,$$
  which is a stuck $\to_h$-normal form! Thus **$\mathrm{Time}_h(\llbracket (x\, y)\, \Omega \rrbracket\, I) = 6 < \omega$** (independently confirmed in Python with `verify.py`'s exact `step_v_ltr`, `step_h`, and `cps_v`).
- **Root cause in `PROOF.md` L152–154:** The 3-case split for a diverging open application $M_1\, M_2$ omits the fourth case where **$M_1$ terminates at a stuck non-value application $S_1$ and $M_2$ diverges**: once $\llbracket M_1 \rrbracket\, K_1$ stalls at $S_1$'s head variable, the continuation $K_1$ containing $\llbracket M_2 \rrbracket$ is never invoked. (By contrast, the converse direction $\mathrm{Time}_h(\llbracket M \rrbracket\, I) = \omega \implies \mathrm{Time}_v(M) = \omega$ IS true — it is the immediate contrapositive of Theorem 2(1) — and full equivalence holds on closed terms by Theorem 1(3).)

- **Minimal fix:**
  1. In `PROOF.md` L15, L121, L152–154: replace Theorem 2(2) with the true implication $\mathrm{Time}_h(\llbracket M \rrbracket\, I) = \omega \implies \mathrm{Time}_v(M) = \omega$ (immediate contrapositive of Part (1)), and add a 1-sentence remark noting that the converse fails on open terms via $M = (x\, y)\, \Omega$ ($\mathrm{Time}_v(M) = \omega$, $\mathrm{Time}_h(\llbracket M \rrbracket\, I) = 6$).
  2. In `TARGET.md` L36: replace `(and divergence preservation)` with `(and divergence reflection $\mathrm{Time}_h(\llbracket M \rrbracket\, I) = \omega \implies \mathrm{Time}_v(M) = \omega$; the converse fails on open terms via $(x\, y)\, \Omega$)`.
  3. In `verify.py` Suite 3: add an explicit check on $M = (x\, y)\, \Omega$ confirming `step_v_ltr(M) == M` ($\mathrm{Time}_v = \omega$) while $\mathrm{Time}_h(\llbracket M \rrbracket\, I) = 6$.

---

### Blocker 2 (VoR License, Published Date, and Unexpanded Raw LaTeX in Verbatim Quotes; `TARGET.md` L11–12, L20, L22–24; `PROOF.md` L3–5, L24)

- **`TARGET.md` L11:** `license: "https://arxiv.org/licenses/nonexclusive-distrib/1.0"` disagrees with the compiled LMCS VoR PDF (`lmcs1213.pdf` p. 27), which explicitly grants **`CC BY-ND 2.0`** (`Creative Commons Attribution-NoDerivs License`, `http://creativecommons.org/licenses/by-nd/2.0/`).
- **`TARGET.md` L12, L20:** `published: "2012-08-14"` is off by one day from compiled LMCS VoR PDF p. 1 (`Published Aug. 13, 2012`).
- **`TARGET.md` L24 & `PROOF.md` L5:** Verbatim quotes contain unexpanded raw TeX `~\cite{Plotkin75tcs}` and `` ``yes'' `` instead of the compiled VoR PDF pp. 25–26 text `[Plo75]` and `“yes”` / `"yes"`. Additionally, `TARGET.md` L3/L22 and `PROOF.md` L3 omit the compiled VoR page numbers (`pp. 1–27`, Section 5 `pp. 22–26`, quote `pp. 25–26`), and `PROOF.md` L24 cites raw TeX label `` `thm:mainw` `` instead of `Theorem 5.6` (VoR p. 25).
- **Minimal fix:** Update `TARGET.md` L11 (`CC BY-ND 2.0`), L12 & L20 (`2012-08-13`), expand the verbatim quote in `TARGET.md` L24 and `PROOF.md` L5 to `[Plo75]` and `"yes"`, and cite VoR pp. 25–26 and `Theorem 5.6` (p. 25).

---

### Blocker 3 (Stale Pre-Solve `Initial Tractability Note` & Unresolved/Misattributed Prior-Work TODO; `TARGET.md` L31, L41–47)

- **`TARGET.md` L31:** Retains an unresolved TODO (*"Follow-up checks should verify `10.1145/2784731.2784753` / `10.1145/2858949.2784753`, `10.4230/lipics.csl.2022.4`, and `10.1109/lics52264.2021.9470630` (e.g. Accattoli–Guerrieri ICFP 2015 / LICS 2021)"*) and misattributes two DOIs (`10.1145/2784731.2784753` is Avanzini–Dal Lago–Moser *ICFP 2015*; `10.1109/lics52264.2021.9470630` is Accattoli–Condoluci–Sacerdoti Coen *LICS 2021*; `10.4230/lipics.csl.2022.4` is Accattoli–Leberle *CSL 2022*).
- **`TARGET.md` L41–47:** Retains the stale pre-solve `## Initial Tractability Note` (`HIGH_SIGNAL`, `"Easy 5-minute Python simulator test + inductive proof!"`).
- **Minimal fix:** Remove `## Initial Tractability Note` and replace the L31 TODO with the verified citation outcomes (noting none of those papers resolves this CPS step-count conjecture).

---

## 4. Minor Non-Blocking Nits (`N = 4`)

1. **Title hyphenation (`TARGET.md` L3, L20; `PROOF.md` L3):** Compiled VoR PDF p. 1 uses *"On Constructor Rewrite Systems and the Lambda-Calculus"* (hyphenated `Lambda-Calculus`).
2. **Parenthetical tally typo (`PROOF.md` L71):** `(count: 3 lambdas, 3 applications, and m, n, k, plus 1 for applying [[M_1]] ... and 1 for applying [[M_2]] ...)` sums to `11` rather than `10` (there are `2` inner applications `m n` and `(m n) k`, plus `2` outer applications, giving `3 + 2 + 3 + 2 = 10`; the explicit formula `1 + (|A| + 1 + (1 + (|B| + 1 + (1 + 5)))) = |A| + |B| + 10` immediately following is exact).
3. **Continuation index notation (`PROOF.md` L170, Proposition 3 proof):** Writes `K^{(m)}` at every intermediate layer $j \in \{k - 1, \dots, 1\}$, whereas after $k - j$ peels the accumulated continuation is $K^{((k - j)m)}$ (reaching $K^{(km)}$ after $k$ peels; the step counts are unaffected).
4. **`verify.py` self-AST audit completeness (`verify.py` L56–60):** `ast_self_audit()` checks `("eval", "exec", "__import__", "compile", "float", "complex")` and could also explicitly ban `"pow"`, `"input"`, and `ast.Attribute` `.attr == "argv"` (none appear in `verify.py`).

---

## 5. `verify.py` Execution, Purity, & Hygiene Audit — **PASS (modulo Blocker 1 open-divergence test & Nit 4)**

- **Determinism & SHA-256:**
  - `shasum -a 256 targets/dallago-martini-lmcs2012-cps-cbv-cbn-steps/verify.py`: `8c548d37a54f59dbd20cf78b4d534603c9e8bf0bb09f7f851c6ae5388d057730` (`531L`, `3,836` AST nodes — matches `TARGET.md` L38 and `PROOF.md` L178).
  - `.venv/bin/python -u -B -W error targets/dallago-martini-lmcs2012-cps-cbv-cbn-steps/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`: exit `0`, empty `stderr`, byte-for-byte identical `stdout` (`AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=3836`, `SUITE1_SUBST=PASS checked=80 ltr_rtl=OK`, `SUITE2_CLOSED=PASS count=130 max_sv=45 min_7M3_slack=3 div=4/4 ltr_rtl=OK`, `SUITE3_OPEN=PASS count=130 bs_neg_7_9_to_7_1=OK max_excess=11 tight_pairs=10`, `ALL_CHECKS_PASSED`).
- **Purity:** Independent AST scan confirmed imports strictly `['ast', 'signal', 'sys']`, zero `ImportFrom`, zero `ast.Div` (`/`), zero `ast.FloorDiv` (`//`), zero `ast.Pow` (`**`), zero `float`/`complex` constants, `signal.alarm(30)` active, no `sys.argv`/CLI flags, `open` called once on `__file__` inside `ast_self_audit()`, and zero `__pycache__` / `.pyc` files.
- **Leak & lint audit:** `PROOF.md` (`206L`) and `verify.py` (`531L`) have **0** internal pipeline/path leaks; `TARGET.md` (`47L`) has only standard repo YAML (`status: candidate`, `owner: scout-1`). All inline and display LaTeX math delimiters are balanced and all relative links resolve.

---

## 6. Pass-2 Re-Audit Addendum — **`PASS` (`blockers=0`, `nits=0`)**

Re-audited the revised [`TARGET.md`](TARGET.md) (`41L`), [`PROOF.md`](PROOF.md) (`206L`), and [`verify.py`](verify.py) (`542L`, `17,289` B, `3,935` AST nodes, SHA-256 `2f6f8ac10afe2104f918e03970223253ce4cbc6eff4dae90ef4eb7b7f72deed0`) strictly against the compiled LMCS VoR PDF (`lmcs1213.pdf`) and Pass-1 findings:

- **Blocker 1 — RESOLVED:** `PROOF.md` (L15, L117, L121, L152) and `TARGET.md` (L39) replace the false open-term divergence implication with the sound contrapositive $\mathrm{Time}_h(\llbracket M \rrbracket\, I) = \omega \implies \mathrm{Time}_v(M) = \omega$ (divergence reflection) and explicitly prove and record the counterexample $M = (x\, y)\, \Omega$ ($\mathrm{Time}_v(M) = \omega$, $\mathrm{Time}_h(\llbracket M \rrbracket\, I) = 6$). No trace of the false converse remains anywhere in `PROOF.md` or `TARGET.md`. `verify.py` L516–521 adds a non-tautological check (`open_div_6=OK`) confirming `step_v_ltr(m_open_div) == m_open_div` and `eval_steps(A(cps_v(m_open_div, False), ID), step_h, 20) == (True, ..., 6)`.
- **Blocker 2 — RESOLVED:** `TARGET.md` L11 records `CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/; verified VoR PDF p. 27)`; `TARGET.md` L12 & L20 record `2012-08-13` (VoR PDF p. 1); verbatim quotes in `TARGET.md` L24 and `PROOF.md` L5 expand `[Plo75]` and `"yes"` with VoR PDF `pp. 25–26` (and Section 5 `pp. 22–26`); `PROOF.md` L24 cites `Theorem 5.6, VoR PDF p. 25`.
- **Blocker 3 — RESOLVED:** Stale `## Initial Tractability Note` removed from `TARGET.md`; `TARGET.md` L31 records the verified DOIs and authors (`10.1145/2784731.2784753` Avanzini–Dal Lago–Moser *ICFP 2015*, `10.1109/lics52264.2021.9470630` Accattoli–Condoluci–Sacerdoti Coen *LICS 2021*, `10.4230/lipics.csl.2022.4` Accattoli–Leberle *CSL 2022*) with no unresolved TODO.
- **Nits N1–N4 — ALL RESOLVED:** Title hyphenation `Lambda-Calculus` restored (`TARGET.md` L3, L20; `PROOF.md` L3); `PROOF.md` L71 node tally corrected to `3 + 2 + 3 + 1 + 1 = 10`; `PROOF.md` L170 continuation indexing corrected to $K^{((k - 1 - j)m)} \to_h^m \llbracket W_j\, x \rrbracket\, K^{((k - j)m)}$ across $j = k - 1, \dots, 0$; `verify.py` L57–64 `ast_self_audit()` hardened to ban `argv`, `pow`, and `input`.
- **Pass-2 `verify.py` execution & hygiene:**
  - `shasum -a 256 targets/dallago-martini-lmcs2012-cps-cbv-cbn-steps/verify.py`: `2f6f8ac10afe2104f918e03970223253ce4cbc6eff4dae90ef4eb7b7f72deed0` (`542L`, `17,289` B, `3,935` AST nodes — exact match in `TARGET.md` L41 and `PROOF.md` L178).
  - `.venv/bin/python -u -B -W error targets/dallago-martini-lmcs2012-cps-cbv-cbn-steps/verify.py` on `PYTHONHASHSEED=1` and `2`: exit `0`, empty `stderr`, byte-identical `stdout` (`AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=3935`, `SUITE1_SUBST=PASS checked=80 ltr_rtl=OK`, `SUITE2_CLOSED=PASS count=130 max_sv=45 min_7M3_slack=3 div=4/4 ltr_rtl=OK`, `SUITE3_OPEN=PASS count=130 bs_neg_7_9_to_7_1=OK max_excess=11 tight_pairs=10 open_div_6=OK`, `ALL_CHECKS_PASSED`).
  - Independent AST scan confirms strictly `['ast', 'signal', 'sys']`, zero `ImportFrom`, zero forbidden BinOps (strictly `Add`/`Sub`/`Mult`), zero `float`/`complex`, zero `argv`, single self-`open`, `signal.alarm(30)`, zero `__pycache__`, zero leaks (`TARGET.md` preserves standard YAML `status: candidate`, `owner: scout-1`), and balanced `$`/`$$` across all files.
