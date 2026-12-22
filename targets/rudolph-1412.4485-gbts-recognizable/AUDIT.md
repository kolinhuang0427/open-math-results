# Blind Adversarial Pro Audit — `targets/rudolph-1412.4485-gbts-recognizable/`

- **Auditor:** `@audit-2` (Gemini Pro Next, blind lane — `notes/` strictly unread)
- **Target:** Sebastian Rudolph, Michaël Thomazo, Jean-François Baget, and Marie-Laure Mugnier, *Worst-case Optimal Query Answering for Greedy Sets of Existential Rules and Their Subclasses*, `arXiv:1412.4485v1` (`cs.LO`, Dec. 15, 2014; `sec-conclusion.tex` L18–19); explicitly restated open in Tim S. Lyon and Sebastian Rudolph, *Derivation-Graph-Based Characterizations of Decidable Existential Rule Sets*, `arXiv:2307.08481v2` / *JELIA 2023*, *LNCS* vol. **14281**, pp. 369–384 (`doi:10.1007/978-3-031-43619-2_26`, `conclusion.tex` L5). Age: **12.0 yrs** from arXiv v1.
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (owner: `@scout-3`)
- **Primary Sources Verified Directly:** `arXiv:1412.4485v1` (`sec-preliminaries.tex`, `sec-gbts.tex`, `sec-conclusion.tex`), `arXiv:2307.08481v2` (`prelims.tex`, `sec-greedy.tex`, `conclusion.tex`), OA Michaël Thomazo 2013 PhD thesis (`tel-00925722`, 130 pp. PDF from HAL, book p. 83 = PDF p. 92), and `doi.org` CSL-JSON HTTP `200` metadata for all 4 DOIs (`10.48550/arXiv.1412.4485`, `10.48550/arXiv.2307.08481`, `10.1007/978-3-031-43619-2_26`, `10.1090/s0002-9947-1969-0246760-1`) + Springer LNCS vol. `14281`.
- **Round 1 Timestamp (UTC):** `2026-12-22T17:51:42Z` (**`FAIL`** — core math of Lemmas 1–4 & Theorem 1 already 100% sound; 1 blocking Rabin 1969 `Corollary 1.11` citation fix + 2 technical wording / ground-database & bibliography fixes)
- **Round 2 Timestamp (UTC):** `2026-12-22T17:54:30Z`
- **Final Verdict:** **`PASS`** (All 3 required Round 1 items verified closed directly on disk; `verify.py -B -W error -u` re-verified exit `0`, `AST_BAD: []`, Suites 0–3 `ALL SUITES PASS`; `TARGET.md` flipped to `status: audited` and validated via `tools.gen_index.parse_target_md`; helper `@gbts-audit-lit` killed; handed to `@watch-4` for independent Gate 3 final novelty check.)

---

## 1. Primary Statement, Semantics Match & Line-by-Line Mathematical Audit

### 1.1 Verbatim Statements & Semantics Verification (`PASS`)
- Verified verbatim against **both** `arXiv:1412.4485v1` (`sec-conclusion.tex` L18–19) and `arXiv:2307.08481v2` (`conclusion.tex` L5):
  - `1412.4485v1`: *"It remains an open question whether `gbts` is recognizable. We conjecture that the answer is yes."*
  - `2307.08481v2`: *"In particular, we aim to investigate if a rule set's membership in `gbts` or `wgbts` is decidable. For `gbts`, this has been widely conjectured, but never formally established."*
- Verified exact **oblivious** derivation semantics in **both** papers (`1412.4485v1/sec-preliminaries.tex` L53, L66–68; `2307.08481v2/prelims.tex` L29–31 & `sec-greedy.tex` L34 firing $\rho_1$ twice with identical $h_1 = h_2$), exact `gbts` definition (`sec-gbts.tex` L19–21, L137–139), and exact derivation tree $\mathit{DT}(S)$ definition (`sec-gbts.tex` L47–55).
- `CHARTER.md` L15 check (`PASS`): settles recognizability (decidability) of oblivious `gbts` completely for arbitrary finite rule sets (arbitrary arities, with or without constants), with explicit non-claims for elementary complexity (e.g. `2EXPTIME`), `wgbts`, semi-oblivious `gbts`, and restricted-chase `gbts`.

### 1.2 Line-by-Line Mathematical Audit (`100% SOUND` Core)
- **Lemma 1 (Critical-Instance Reduction, L29–40):** Verified $h : T_0 \cup N \to D_0 \cup N$ (fixing $\mathcal{C}_{\mathcal{R}}$ and $N$, mapping $T_0 \setminus \mathcal{C}_{\mathcal{R}}$ to $a$) preserves rule applicability ($h(F_i|_\Sigma) \subseteq F'_i$ and $A'_i = h(A_i)$), handles empty $F_0$, empty rule bodies, constants outside $\mathcal{C}_{\mathcal{R}}$, and arity-0 predicates, and preserves non-greediness since $h|_N = \mathrm{id}_N$ and $h(T_0) \subseteq D_0$ is disjoint from $N$. `100% SOUND` *(see Fix #2 below for `terms(F_0)` at L15 and noting fresh-constant $a$ for ground databases in `2307.08481v2`)*.
- **Lemma 2 (Pairwise Bag-Separation via Rooted Subtrees, L42–51):** Verified minimality $k \ge 1$ ($i = 0$ always greedy), $|Z| \ge 2$, connectedness of $T_z$ rooted at $B_{m(z)}$, and the 4-line maximal-depth Helly proof yielding distinct $y_1, y_2 \in \mathrm{fr}(R_k)$ with $w_1, w_2 \notin D_0$ and $T_{w_1} \cap T_{w_2} = \emptyset$. `100% SOUND`.
- **Lemma 3 (3-Copy Canonical Greedy Chase Tree $P^*$, L55–121):**
  - Verified distinct active-slot creation-slot invariant (even when $\mu$ maps distinct frontier variables to the same parent slot), `valid-at-u` for empty-frontier / Datalog / constant-only rules, stage-by-stage construction $K^*_t$, and exact converse ($\Leftarrow$) extraction of a finite greedy derivation $S$ with $\mathrm{vars}(A_j) \cup D_0 = \mathrm{terms}(v_{j+1})$ followed by non-greedy $(R^*, \pi^*)$ ($t \ge 1$ forced since $N(K^*_0) = \emptyset$).
  - Verified forward ($\Rightarrow$) inductive $(g, \gamma)$ folding: maximal-depth creator $u^* \preceq g(B_p)$ lies in $P^*$, contains all $Z_i$, has a fresh slot hit by $Z_i$; 3 copies ($c = 1$ uniquely on $r_1$, $c = 2$ uniquely on $r_2$, $c = 3$ on all other bags) strictly isolate BOTH $g(r_1)$ and $g(r_2)$ (even when other bags $B_i, B_j$ collide onto the same $c=3$ node!), guaranteeing $\gamma^{-1}(\gamma(w_1)) = \{w_1\}$ and $\gamma^{-1}(\gamma(w_2)) = \{w_2\}$, so connectedness of $T_{\gamma(w_1)}(P^*)$ / $T_{\gamma(w_2)}(P^*)$ forbids any node $v \in P^*$ from containing both $\gamma(w_1)$ and $\gamma(w_2)$.
  - Independent clean-room check confirmed **3 copies is sharp**: on `B1 = R0(a) -> x`, `B2 = r1 = R1(x) -> w1`, `B3 = r2 = R0(a) -> w2`, **2-copy** folding collides `B1` and `B3` ($\gamma(w_2) = \gamma(x) \in \mathrm{terms}(g(r_1))$) and breaks disjointness, while **3-copy** folding preserves disjointness! `100% SOUND`.
- **Lemma 4 & Theorem 1 (Exact MSO Axiomatization in $S_k S$, L124–180):**
  - Verified `Creates(z, t; w, r)` on both $z = w$ (forced $t = r$ by `disj(Q_1, ..., Q_{W_R})`) and $z \prec w$ (unique backward `Reuse` chain, automatically rejecting inactive slots), `SlotEq`, `SameBag_2`, `ValidChild(u, R, μ)` (FO-definable in $S_k S$), `BodySat`/`ExistsBody` (constants, nulls, arity-0 atoms, empty body, purely positive monotonicity in $X$ even when $X$ contains non-valid nodes outside $P^*$), and uniqueness `(A1)–(A4)` (clean-room checked on a self-supporting null-cycle trap `R1: p(x)->∃z q(x,z); R2: r(z)->s(z); R3: s(z)->r(z)` confirming `(A4)` uniquely rejects bogus supersets $P_{\mathrm{bad}} \supsetneq P^*$ while accepting $P^*$).
  - `100% SOUND` *(see Blocking #1 below on Rabin 1969 `Corollary 1.11` citation at L180)*.

### 1.3 Independent Clean-Room Verification & `verify.py` Audit (`PASS`)
- Raw `.venv/bin/python -B -W error -u targets/rudolph-1412.4485-gbts-recognizable/verify.py`: exit `0`, `AST_BAD: []`, Suites 0–3 `ALL SUITES PASS` (`suite_1`: 6 curated + 1-vs-3 separator; `suite_2`: 65 random non-critical foldings; `suite_3`: 3 converse extractions).
- Independent clean-room script (`/tmp/audit_rudolph_1412/cleanroom_gbts.py`, zero imports from `verify.py`) verified:
  - Empty $F_0$ + empty-body rule + duplicate head/body variables + 3-variable frontier + ground-database fresh-constant critical instance (`PASS`).
  - Self-supporting null-cycle `(A4)` necessity trap (`PASS`).
  - Explicit 2-copy folding failure vs 3-copy success witness (`PASS`).

---

## 2. Blind 5-Front Literature, Citation, Synonym-Shift & Bibliography Audit (`CLEAR`)

Assisted by blind Flash helper `@gbts-audit-lit` (`/tmp/audit-lit-rudolph-1412.md`, now killed) with direct Pro inspection of `1412.4485v1`, `2307.08481v2`, OA Thomazo 2013 PhD thesis (`tel-00925722`, p. 83 = PDF p. 92), and `doi.org` CSL-JSON HTTP `200` for all 4 DOIs:
- **Novelty (`CLEAR` — 0 prior proofs 2011–2026):**
  - **Thomazo 2013 PhD thesis (`tel-00925722` p. 83) resolved cleanly:** Thomazo claimed `2ExpTime`-completeness citing two unpublished private communications (`[Baget, 2012]` membership, `[Rudolph, 2012]` hardness). One year later, all four authors (`arXiv:1412.4485v1`, `sec-gbts.tex` L256–333) **commented out** the `2ExpTime`-completeness subsection (leaving only placeholder `%\sru{The theorem and proof for \ExpExpTime{} membership of recognition should go here.}`) and reverted to an open conjecture (`sec-conclusion.tex` L18–29). Nine years later, Lyon & Rudolph (*JELIA 2023*, `arXiv:2307.08481v2`, `conclusion.tex` L5) confirmed decidability of `gbts` *"has been widely conjectured, but never formally established."*
  - **2024–2026 follow-ups checked:** `arXiv:2611.27461v1` (Ostropolski-Nalewaja & Thomazo, Nov. 2026: `pieceful`/`gbts`/`bts` non-FC only), `arXiv:2605.12349v1` (Larroque & Manière, IJCAI 2026, source inspected: `bts`/chase termination undecidability, 0 mentions of `gbts`), `arXiv:2304.06348v5` (LMCS 2025), `2209.02464v1` (`fcs` undecidable), `2107.06054v1` (`pieceful`), plus HAL, DataCite, Zenodo, GitHub (`1337isnot1337`/`LuminaBench`), Palomar CC0, HexagonMath, `isitsolved_watch.py` (arXiv IDs + all 5 author surnames), `novelty_grep.py` (418 files), and 9 arXiv synonym-shift queries: **0 prior resolutions**.

---

## 3. Round 1 Items — Verified Closed in Round 2 (`2026-12-22T17:54:30Z`)

1. **[CLOSED — Blocking #1] Rabin (1969) Citation (`PROOF.md` L181):** Dropped unverified `/ Corollary 1.11` and cited Rabin (1969) **Theorem 1.1** (`doi:10.1090/s0002-9947-1969-0246760-1`) directly via fixed-length binary codeword encoding of $S_k S$ in $S_2 S$ restricted to the regular domain of valid codewords in $T_2$.
2. **[CLOSED — Fix #2] Technical Wording & Ground-Database Equivalence (`PROOF.md` L15, L27, L165):** Fixed `vars(F_0)` → `terms(F_0)` at L15; added explicit fresh-constant ground-database remark at L27 so Lemma 1 & Theorem 1 cover both `1412.4485v1` (arbitrary finite facts) and `2307.08481v2` (finite ground databases) verbatim; added empty-disjunction $\Psi_{\neg\mathrm{gbts}}(P) = \bot$ and $\varepsilon \in X$ notes at L165.
3. **[CLOSED — Fix #3] Bibliography & Metadata (`PROOF.md` L176, L196; `TARGET.md` L7–10, L20, L44):** Added Springer **LNCS vol. 14281** to Ref [2] (`PROOF.md` L196, `TARGET.md` L20) and `[2]` body citation at L176; corrected `10.1007/978-3-642-32689-9_2` label in `TARGET.md` L44 to Mugnier *RuleML 2012* (not *TBMR KR 2012* `lirmm-00763518`); added target's canonical IDs `doi:10.48550/arXiv.1412.4485` and `OA:W2130899738` to `TARGET.md` YAML `identifiers:`.
4. **Verification Re-Run:** `.venv/bin/python -B -W error -u targets/rudolph-1412.4485-gbts-recognizable/verify.py` exit `0`, `AST_BAD: []`, `ALL SUITES PASS` (`suite_1`: 6 curated + 1-vs-3 sep; `suite_2`: 70 random foldings; `suite_3`: 3 converse extractions); `tools.gen_index.parse_target_md` clean on `status: audited`.

---

## 4. Gate 3 Residuals Carried Forward to `@watch-4` (Final `PASS`)
- OpenAlex `filter=cites:*` HTTP `429` (`W2130899738` `c=3`, `W4386987067` `c=1`); Semantic Scholar HTTP `429` on `1412.4485`/`2307.08481`; AMS 1969 PDF HTTP `403`; Springer *JELIA 2023* VoR paywalled (`arXiv:2307.08481v2` read verbatim); DBLP API timeout; GitHub issues `2307.08481` HTTP `403`; Figshare API ignored `search_for` filter.
- Blind Flash helper `@gbts-audit-lit` killed (`swarm{action:"kill"}`); `TARGET.md` `status: audited` validated cleanly via `tools.gen_index.parse_target_md`.
