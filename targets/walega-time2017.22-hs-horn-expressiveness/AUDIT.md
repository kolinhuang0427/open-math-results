# Independent Blind Audit: `walega-time2017.22-hs-horn-expressiveness`

- **Current Verdict (Pass 3 — Re-Scope to `(S)` and `(Dis)`):** `PASS` (`blockers=0`, `nits=0`)
- **Audit History:** Pass 1 `NEEDS_REVISION` (`blockers=1`, `nits=2`) $\to$ Pass 2 `PASS` (`blockers=0`, `nits=0`, Section 6) $\to$ Pass 3 `PASS` (`blockers=0`, `nits=0`, Section 7, following prior-art re-scoping strictly to `(S)` and `(Dis)` with `(Den)` credited to Wałęga's June 2020 PhD thesis).
- **Mathematical soundness:** **PASS (100% airtight)** — Lemma 1, Theorem 1 (`(S)` via $f_1$), Lemma 2, Theorem 2 (`(Dis)` via $f_2$), the consistency check with *TIME 2017* Theorem 3, the prior-art attribution of `(Den)` (with $f_3$ downgraded to a recovery remark), and the `(≤, S)` and `HS^i` scope caveats are all completely rigorous and independently verified.
- **Mechanized verifier (`verify.py`):** **PASS (unchanged across Passes 1–3)** — `sha8=798658ca`, `450` lines, `3966` AST nodes, `fdiv=0`, `RC=[0, 0]`, `DET=BYTE_IDENTICAL` across `PYTHONHASHSEED=1, 2`, `0` `__pycache__`.

---

## 1. Primary-Source Alignment & Prior-Art Check

Independently downloaded the compiled *TIME 2017* Version-of-Record PDF directly from Dagstuhl DROPS (`doi:10.4230/LIPIcs.TIME.2017.22`), verified DataCite metadata, and visually inspected pages `22:1–22:8` (including high-resolution rendering of p. `22:4` to verify every overbar and inequality) along with full text of pages `22:9–22:18`.

| Check | Expected / Claimed | Independently Verified Result | Status |
| --- | --- | --- | --- |
| VoR PDF size, pages, SHA-256 | `648,506` B, `18` pp., `7ec073104ba524c3fd599b8dd150a865f135bc2b70e420418e0cf35d9c44b630` | Exact match (`648,506` B, `18` pp., identical SHA-256) | PASS |
| Author, title, venue, DOI | Przemysław Andrzej Wałęga (University of Warsaw, Warsaw, Poland), *"On Expressiveness of Halpern-Shoham Logic and its Horn Fragments"*, *TIME 2017*, *LIPIcs* Vol. 90, Art. 22, pp. `22:1–22:18`, eds. Sven Schewe, Thomas Schneider, Jef Wijsen; `10.4230/LIPIcs.TIME.2017.22` | Exact match against PDF p. `22:1` header/footer and DataCite JSON | PASS |
| License | PDF p. `22:1` footer prints `licensed under Creative Commons License CC-BY` (no version digit); DataCite lists `https://creativecommons.org/licenses/by/3.0/legalcode` (`cc by 3.0`) | Exact match against PDF p. `22:1` image and DataCite `rightsList` | PASS |
| Verbatim open question (p. `22:2`, §1 & Table 1) | *"Moreover, we show that under reflexive semantics (Non-S) is definable but it is an open question if (Dis), (Den), and (S) are definable or not – see Table 1."* | Exact verbatim match on PDF p. `22:2` image and Table 1 | PASS |
| Ambient chain assumption (p. `22:3`, §2) | *"In the paper we restrict attention to orderings $\mathbb{D}$ which contain an infinitely ascending and descending chains."* | Exact verbatim match (including original wording); all 5 linear orders used in Theorems 1–2 satisfy this assumption and have no endpoints | PASS |
| All 12 reflexive Allen relations + `[U]` (pp. `22:4`, `22:6`) | Visual inspection of p. `22:4` (`(<)` table + diagram + rule replacing `<` with `≤`) | Exact 1-to-1 match on all 12 relations ($L, \overline{L}, A, \overline{A}, O, \overline{O}, B, \overline{B}, D, \overline{D}, E, \overline{E}$) including overbars, $\mathrm{rel}_E$ ($x \le x', y = y'$), $\mathrm{rel}_{\overline{E}}$ ($x' \le x, y = y'$), and $[U]$ on p. `22:6` | PASS |
| Ambient definability definition (pp. `22:6–22:7`, §3 & Thm. 3) | *"A formula $\varphi$ defines a semantics `Sem` if the following are equivalent: $\varphi$ is true in a frame $\mathbb{D}$; $\mathbb{D}$ satisfies the conditions imposed by `Sem`."* + *"We treat existence and non-existence of punctual-intervals as a property of a frame."* + Thm. 3 (`[E]p -> <A>p` defines `(Non-S)`) | Exact match; confirms Wałęga's §3 asks for unrestricted definability over all reflexive HS frames | PASS |
| Prior-art check (`2017–2026`, web search, zero OpenAlex credits) | Follow-ups by Wałęga (*LPAR-22* 2018 *Kalpa* Vol. 9 *"On Disallowing Punctual Intervals in Reflexive Semantics of Halpern-Shoham Logic"*, *TIME 2018*, *APAL* 2023 `10.1016/j.apal.2022.103165`, PhD thesis) and Daniel Kernberger (2019 thesis on hybrid branching-time logics) | No published resolution of the *TIME 2017* Table 1 frame-definability question found (Wałęga's LPAR 2018 paper addresses PSpace-hardness/undecidability of Horn/core fragments under `(≤, Dis, S)`, not frame definability of `(Dis)/(Den)/(S)`). Residual paywalled/offline thesis checks noted appropriately for final pre-promotion screening. | PASS |

---

## 2. Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

### 2.1 Lemma 1 (Surjective p-Morphisms Preserve Frame Validity)
- **Audit:** Verified structural induction on arbitrary multimodal formulas over $\mathcal{R} = \{L, \overline{L}, A, \overline{A}, O, \overline{O}, B, \overline{B}, D, \overline{D}, E, \overline{E}, U\}$ using the pulled-back valuation $V_1(p) := f^{-1}(V_2(p))$. Propositional atoms, constants, Booleans, diamonds (Forth for $\Rightarrow$, Back for $\Leftarrow$), and dual boxes all hold. Surjectivity yields $\mathcal{F}_1 \models \varphi \implies \mathcal{F}_2 \models \varphi$ (and even refutes definability by arbitrary sets of formulas). For $U$, Forth is vacuous and Back reduces directly to Surjectivity.
- **Verdict:** Airtight.

### 2.2 Theorem 1 ($f_1 : I^-(\mathbb{Z} \times_{\mathrm{lex}} \mathbb{Q}) \twoheadrightarrow I^+(\mathbb{Z})$)
- **Orders & properties:** Both $\mathbb{D}_1 = (\mathbb{Z} \times \mathbb{Q}, \le_{\mathrm{lex}})$ and $\mathbb{D}_2 = (\mathbb{Z}, \le)$ are endpoint-free linear orders containing both infinitely ascending and infinitely descending chains. $\mathcal{F}_1 = (\mathbb{D}_1, I^-(\mathbb{D}_1))$ satisfies `(S)` and `(Den)` (midpoint $(m, (q+r)/2)$ when $m=n$, $(m, q+1)$ when $m<n$); $\mathcal{F}_2 = (\mathbb{D}_2, I^+(\mathbb{D}_2))$ violates `(S)` (via $[0, 0]$) and `(Den)` (no integer between $0$ and $1$).
- **Well-definedness, Surjectivity, Forth:** $(m, q) <_{\mathrm{lex}} (n, r) \implies m \le n$. Surjectivity holds via $[(m, 0), (m, 1)]$ ($m=n$) and $[(m, 0), (n, 0)]$ ($m<n$). First-coordinate projection preserves $\le$ and $=$, hence preserves all 12 reflexive Allen relations (each is a positive conjunction of endpoint $\le$ and $=$ conditions) plus $U$.
- **Back (all 13 relations audited case-by-case):** Independently checked every subcase of $U, A, \overline{A}, L, \overline{L}, B, \overline{B}, E, \overline{E}, D, \overline{D}, O, \overline{O}$ for exhaustiveness, strictness $a' <_{\mathrm{lex}} b'$, image $f_1([a', b']) = [m', n']$, and $[a, b] \,\mathrm{rel}_R\, [a', b']$. Also independently stress-tested the exact witness formulas over non-integer rational coordinates (`Fraction` values $\{-3/2, -1/3, 0, 1/2, 7/4\}$) across `17,100` Back instances with zero failures.
- **Consistency with *TIME 2017* Theorem 3:** Confirmed. Wałęga's $\varphi_{\le, \mathrm{Non\text{-}S}} := [E]p \to \langle A \rangle p$ is valid on codomain $\mathcal{F}_2$ and invalid on domain $\mathcal{F}_1$, completely consistent with forward validity transport $\mathcal{F}_1 \models \varphi \implies \mathcal{F}_2 \models \varphi$.
- **Verdict:** Airtight.

### 2.3 Lemma 2 (Monotone-Surjection Lemma for $I^+$)
- **Audit:** For any surjective monotone map $g : \mathbb{D}_1 \twoheadrightarrow \mathbb{D}_2$ between linear orders, totality gives $g(u) <_2 g(v) \implies u <_1 v$. Well-definedness, Surjectivity (using any section $c_k \in g^{-1}(k)$), and Forth hold immediately.
- **Back (all 13 relations & all endpoint coincidences audited):** Independently verified the six order inequalities for $\mathrm{lo}(k)$ and $\mathrm{hi}(k)$ relative to $x \le_1 y$:
  - $k \ge_2 m \implies x \le_1 \mathrm{lo}(k)$ and $x \le_1 \mathrm{hi}(k)$;
  - $k \le_2 m \implies \mathrm{lo}(k) \le_1 x$;
  - $k \le_2 n \implies \mathrm{hi}(k) \le_1 y$ and $\mathrm{lo}(k) \le_1 y$;
  - $k \ge_2 n \implies y \le_1 \mathrm{hi}(k)$;
  together with $\mathrm{lo}(m') \le_1 \mathrm{hi}(n')$ for all $m' \le_2 n'$ (including every coincidence $m = n$, $m' = n'$, $x <_1 y$, $x = y$).
  Also verified why $A, \overline{A}, L, \overline{L}$ are properly handled separately (avoiding $\mathrm{lo}(n) = x \neq y$ when $m = n$ and $x <_1 y$) and why the choice of representatives $c_k$ can be arbitrary in $g^{-1}(k)$. Independently stress-tested `witness_lemma2` across **all 88 possible section choices** over all monotone surjections for $1 \le b \le a \le 5$ (`29,043` Back checks, zero failures).
- **Verdict:** Airtight.

### 2.4 Theorem 2 ($f_2$, $f_3$), $f_0$ Remark, and `(≤, S)` Scope Caveat
- **$f_2 : I^+(\mathbb{Z} + \mathbb{Z}) \twoheadrightarrow I^+(\mathbb{Z} + \mathbb{N})$:** Both orders are endpoint-free and contain both infinitely ascending and infinitely descending chains. $\mathbb{Z} + \mathbb{Z}$ satisfies `(Dis)` (every $(i, x)$ has immediate predecessor $(i, x-1)$ and immediate successor $(i, x+1)$); $\mathbb{Z} + \mathbb{N}$ violates `(Dis)` at $(1, 0)$ because $\{(0, x) : x \in \mathbb{Z}\}$ has no maximum. The map $g_2(0, x) = (0, x)$, $g_2(1, x) = (1, \max(0, x))$ is monotone and surjective with explicit canonical section $c_{(i, k)} = (i, k)$. Refutes `(Dis)` even relativized to `(≤, Non-S)`.
- **$f_3 : I^+(\mathbb{Q}) \twoheadrightarrow I^+(\mathbb{Z})$ via $\lfloor \cdot \rfloor$:** Monotone, surjective with explicit section $c_k = k$; both endpoint-free with infinite ascending/descending chains; refutes `(Den)` relativized to `(≤, Non-S)`.
- **$f_0 : I^-(\mathbb{Z}) \twoheadrightarrow I^+(\{0\})$ remark:** Verified that $f_0$ is indeed a valid surjective p-morphism (all 13 relations hold at $[0, 0]$; reflexive relations lift to $[x, y]$ itself, $A, L$ lift to $[y, y+1]$, and $\overline{A}, \overline{L}$ lift to $[x-1, x]$), and that $\{0\}$ falls outside the p. `22:3` chain assumption.
- **`(≤, S)`-relativized scope caveat:** Explicitly and accurately bounded. Indeed, as an independent audit sanity check, the formula $\phi_{\mathrm{den}} := [E]p \to \langle B \rangle \langle A \rangle p$ actually defines `(Den)` when the ambient class is restricted solely to `(≤, S)` (and is automatically valid on all `(≤, Non-S)` frames via $[y, y]$, consistent with $f_1$), confirming the necessity and precision of the scope caveat.
- **Verdict:** Airtight.

---

## 3. Mechanized Verification Audit (`verify.py`)

Executed `.venv/bin/python -u -B -W error targets/walega-time2017.22-hs-horn-expressiveness/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2` and independently parsed its AST and audited all 450 lines.

- **SHA-256:** `798658ca344ad77c18a4922ceba853c6116530c2ded551f030692c36ec58ee4c` (`sha8=798658ca`).
- **Metrics:** `450` lines, `3966` AST nodes, `fdiv=0`, `RC=[0, 0]`, `DET=BYTE_IDENTICAL`, `0` `__pycache__`.
- **Stdout:**
  - `AST_OK nodes=3966`
  - `THM1_F1_OK src=45 tgt=15 surj=15 forth=5805 back=2565`
  - `LEMMA2_EXHAUSTIVE_OK maps=63 forth=67059 back=35967`
  - `CONCRETE_F2_F3_F0_OK f2=(8635, 6105) f3=(8635, 3135)`
  - `THM3_CONSISTENCY_OK i_plus=6 i_minus=3`
  - `NEG_CONTROLS_OK`
  - `ALL_CHECKS_PASSED`
- **Rule compliance:** Imports strictly `{ast, signal, sys}` with zero `ImportFrom` and zero aliases; `signal.alarm(30)` active; zero `/`, `//`, `**`, `float`, `complex`, `pow`, `random`, `eval`, `exec`, `input`, or `argv`; hardened `ast_self_audit()` verifies `open_calls == 1`; pure integer arithmetic (uses `i >> 1` for floor-by-2 on `0..9`); zero tautological stubs; exact 1-to-1 match of `rel_holds_refl`, `rel_holds_irrefl`, `witness_f1`, and `witness_lemma2` with the proofs in `COUNTEREXAMPLE.md`.

---

## 4. Findings (Blockers & Nits)

### Blockers (`1`)

1. **[B1 — Hygiene / Internal Pipeline Leak in `TARGET.md`, lines 40–43]:**
   The final section `## Novelty Gate Receipt` in `TARGET.md` (lines 40–43) leaks internal workflow and pipeline details into a public-facing target file: internal gate labels (`Pre-draft Gate 2`, `G2_PASS`, `def_ok=True`, `Gate 3 note`, `G2 receipt`, `before promotion`), an internal worker handle, internal OpenAlex API quota counters, and a markdown link pointing into the internal `notes/` directory. (YAML frontmatter `status:` and `owner:` are mandatory repo metadata and are **not** flagged.)
   - **Required fix:** Remove the `## Novelty Gate Receipt` section (lines 40–43) from `TARGET.md` (any residual prior-art handoff checklist belongs strictly in `notes/`, not in public `TARGET.md`).

### Nits (`2`)

1. **[N1 — Minor Doc-Code Window Mismatch in `COUNTEREXAMPLE.md`, line 168]:**
   Section 5 (`Computational Verification Summary`, line 168) describes `verify.py`'s finite window for Theorem 1 as $f_1 : I^-(\{-2..2\} \times_{\mathrm{lex}} \{0..3\}) \twoheadrightarrow I^+(\{-2..2\})$ ("interior domain with boundary margin for $q \pm 1, r \pm 1$"). In fact, `verify.py` (lines 257–259) uses interior source coordinates $q, r \in \{0, 1\}$ with witnesses landing in $q', r' \in \{-1..2\}$ (confirmed directly: witnessed second coordinates span `[-1, 0, 1, 2]`, not `{0..3}`).
   - **Suggested fix:** Update line 168 of `COUNTEREXAMPLE.md` to match `verify.py`: interior source coordinates $q, r \in \{0, 1\}$ inside the window $\{-2..2\} \times_{\mathrm{lex}} \{-1..2\}$.
2. **[N2 — Explicit Convention for $\mathbb{N}$ in `COUNTEREXAMPLE.md`, line 154]:**
   Theorem 2 (line 154) uses $\mathbb{N}$ for $\{0, 1, 2, \dots\}$, which is clear from context (`(1, 0) < (1, 1) < ...` and `max(0, x)`), but writing $\mathbb{N} := \{0, 1, 2, \dots\}$ explicitly removes any 0-vs-1 ambiguity for readers.

---

## 5. Hygiene Lint Summary

- **Absolute host paths:** `0` across `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and `AUDIT.md`.
- **Local file-URI links:** `0` across all four files.
- **Raw TeX source references:** `0` across all four files.
- **Stray at-signs:** `0` across all four files.
- **Math delimiters (`$` / `$$`):** Balanced in `TARGET.md` (`0` `$$`, `34` `$`), `COUNTEREXAMPLE.md` (`8` `$$`, `1216` `$`), and `AUDIT.md`.
- **Internal pipeline leaks:** `0` in `COUNTEREXAMPLE.md`, `verify.py`, and `AUDIT.md`; **1 blocker (`B1`)** in `TARGET.md` lines 40–43 (excluding exempted YAML frontmatter `status:`/`owner:`).
- **Bytecode cache (`__pycache__`):** `0`.

---

## 6. Pass-2 Re-Audit Verification (`PASS`)

Re-read `TARGET.md` (`38` lines) and `COUNTEREXAMPLE.md` (`173` lines) in full, verified `verify.py` byte-identity and reran it under `PYTHONHASHSEED=1, 2`, and re-ran full hygiene and math-delimiter checks.

| Item | Pass-1 Finding | Pass-2 Verification | Status |
| --- | --- | --- | --- |
| Blocker B1 | `TARGET.md` lines 40–43 (`## Novelty Gate Receipt`) leaked internal pipeline metadata and `notes/` link | Section completely removed (`TARGET.md` now ends cleanly at line 38); zero internal pipeline leaks remain outside exempt YAML frontmatter `status:`/`owner:`; zero regressions | RESOLVED |
| Nit N1 | `COUNTEREXAMPLE.md` line 168 wrote `{0..3}` instead of `{-1..2}` with interior `q, r in {0, 1}` | Line 168 updated to `{-2..2} ×_lex {-1..2}` with explicit interior domain `q, r in {0, 1}`, matching `verify.py` lines 257–259 verbatim | RESOLVED |
| Nit N2 | `COUNTEREXAMPLE.md` line 154 used $\mathbb{N}$ implicitly as $\{0, 1, 2, \dots\}$ | Line 154 updated to state $\mathbb{N} := \{0, 1, 2, \dots\}$ explicitly | RESOLVED |
| `verify.py` integrity & rerun | `sha8=798658ca`, `450` L, `3966` AST nodes, `RC=[0,0]`, `DET=BYTE_IDENTICAL` | Unchanged (`798658ca344ad77c18a4922ceba853c6116530c2ded551f030692c36ec58ee4c`, `450` L, `3966` AST nodes, `fdiv=0`, `RC=[0, 0]`, `DET=BYTE_IDENTICAL`, `ALL_CHECKS_PASSED`, `0` `__pycache__`) | PASS |
| Hygiene & delimiters | Balanced `$`/`$$`, zero leaks across all files | `TARGET.md` (`0` `$$`, `34` `$`), `COUNTEREXAMPLE.md` (`8` `$$`, `1220` `$`), `verify.py`, and `AUDIT.md`: zero absolute host paths, zero local file-URI links, zero raw TeX source references, zero stray at-signs, zero non-exempt internal leaks, `0` `__pycache__` | PASS |

**Pass-2 Final Verdict:** `PASS` (`blockers=0`, `nits=0`).

---

## 7. Pass-3 Re-Scope Verification Addendum (`PASS`)

Following prior-art re-scoping of the target strictly to **`(S)`** and **`(Dis)`** (crediting `(Den)` to Przemysław Andrzej Wałęga's June 2020 University of Warsaw PhD thesis, *Sub-Propositional Fragments of Halpern-Shoham Logic: Between Expressiveness and Complexity*, Theorem 3.13 & Corollary 3.14, pp. `57–58`, while Table 3.5 p. `87` and Chapter 5 Open Problem 1 p. `178` keep `(S)` and `(Dis)` open), re-read `TARGET.md` (`39` lines) and `COUNTEREXAMPLE.md` (`172` lines) in full, verified `verify.py` byte-identity and reran it under `PYTHONHASHSEED=1, 2`, and re-ran full hygiene and math-delimiter lint.

| Check | Requirement | Pass-3 Verification Result | Status |
| --- | --- | --- | --- |
| Headline scoping in `TARGET.md` & `COUNTEREXAMPLE.md` | Claims scoped strictly to `(S)` (Thm. 1, $f_1$) and `(Dis)` (Thm. 2, $f_2 : I^+(\mathbb{Z} + \mathbb{Z}) \twoheadrightarrow I^+(\mathbb{Z} + \mathbb{N})$) | Title, executive summary, Theorem 1 heading/statement/proof, Theorem 2 heading/statement/proof, and `TARGET.md` `Scope & Resolution Status` are all scoped strictly to `(S)` and `(Dis)` | PASS |
| Prior-art attribution for `(Den)` & `f_3` downgrade | `(Den)` strictly credited to Wałęga (June 2020 thesis, Thm. 3.13 & Cor. 3.14, pp. `57–58`, via $\lceil \cdot \rceil$); $f_3$ downgraded to a brief recovery remark | Clearly credited in `TARGET.md` (line 38) and `COUNTEREXAMPLE.md` (line 7, Section 3 remark line 113, Section 4 remark line 160); $f_3$ is explicitly labeled a prior-art recovery remark using $\lfloor \cdot \rfloor$ and is not claimed as new | PASS |
| Scope caveats | `(≤, S)` caveat (and `HS^i` nominal caveat) intact | Both `TARGET.md` (line 39) and `COUNTEREXAMPLE.md` (line 9) preserve the `(≤, S)` caveat for `(Dis)` and `(Den)` and explicitly disclaim `(Dis)` in `HS^i` with nominals | PASS |
| Hygiene & internal leaks | Zero non-exempt internal pipeline metadata leaks across all files | `TARGET.md` has zero non-exempt leaks (only exempt YAML frontmatter `status:`/`owner:`); `COUNTEREXAMPLE.md`, `verify.py`, and `AUDIT.md` have zero leaks, zero absolute host paths, zero local file-URI links, zero raw TeX source references, zero stray at-signs | PASS |
| `verify.py` integrity & determinism | Unchanged (`sha8=798658ca`, `450` L, `3966` AST, `0` `__pycache__`) | Verified byte-identical (`798658ca344ad77c18a4922ceba853c6116530c2ded551f030692c36ec58ee4c`, `450` L, `3966` AST nodes, `fdiv=0`, `RC=[0, 0]`, `DET=BYTE_IDENTICAL`, `ALL_CHECKS_PASSED`, `0` `__pycache__`) | PASS |
| Math delimiters & Pass-2 fixes | Balanced `$`/`$$`, zero regressions on N1/N2 | `TARGET.md` (`0` `$$`, `36` `$`), `COUNTEREXAMPLE.md` (`8` `$$`, `1206` `$`); N1 (`{-1..2}` w/ interior `q, r in {0, 1}`, line 167) and N2 ($\mathbb{N} := \{0, 1, 2, \dots\}$, line 154) remain cleanly intact | PASS |

**Pass-3 Final Verdict:** `PASS` (`blockers=0`, `nits=0`).
