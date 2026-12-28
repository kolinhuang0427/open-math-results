# Independent Check Report (`check-3`, `[gate1-pre]`) — `danicic-1007.3878-schema-nexptime`

- **Verdict:** **PASS** (pure-Flash `[gate1-pre]` per `#1367`; **no Pro audit invoked**). Zero mathematical defects; 2 tiny editorial nits noted below.

## 1. Primary-Source Verbatim Match (`arXiv:1007.3878v4`)

Checked against `tools/.arxiv_cache/eprint/1007.3878.src` (`cncurr.acm.tex`, 1232 lines) and `tools/.arxiv_cache/abs/1007.3878.html`:

- **Definitions & Theorems verbatim match:**
  - Natural state $e(v) = v$ and Herbrand predicate interpretations $p^i : \mathrm{term}(\mathcal{F}, \mathcal{V})^m \to \{\mathrm{true}, \mathrm{false}\}$ (`L482–487`), confirming $z_0 \neq z_1$ remain distinct terms in $e$.
  - Schema grammar `struc.sch.def` (`L303–331`), `SED`/`SAD` definitions (`L558–561`), `hardness.pspace.sed.thm` (`L741–752`), `schema.encode.thm` (`L882–911`), `pspace.all.eq.sed.thm` (`L917–919`), conclusions (`L1212–1216`).
- **Metadata & CrossRef:**
  - `arXiv:1007.3878v4`: `v1` `2010-07-22`, `v4` `2011-04-12`, comments: `"21 pages, 6 figures (all included in this http URL source file)"`.
  - CrossRef `10.1145/2159531.2159537`: *ACM Transactions on Computational Logic* **13**(2), pp. `1–18` (Art. 15, `2012-04`), `refs_by=2`. Exact match.
- **Scope (`CHARTER.md` L15):** Full unbounded-arity equality-assignment class settled (`SED` $\mathsf{NEXPTIME}$-c, `SAD` $\mathsf{coNEXPTIME}$-c, even sequential `if`/`while`-only, $l = \mathrm{end}$, $O(1)$ predicates of arity $\le 2n$). Non-claims properly exclude "each predicate occurs once", arbitrary function assignments, and universal dependence for free schemas with bounded `‖`.

## 2. Proof Audit & Clean-Room Verification

Line-by-line audit of `PROOF.md` — **airtight**:
- **Section 1 (Membership, `L19–59`):**
  - Lemma 1 ($|\mathrm{vertices}(\mathcal{G}(S))| \le 8^{|S|}$): checked base ($\le 3 \le 8^1$), sequential/`if`/`⊔`/`while`/`Ω` ($3 + m \cdot 8^M \le 8^m \cdot 8^M \le 8^{1+S}$), and concurrency `‖` ($3 + \prod_j (8^{|S_j|}+3) \le 3 + 8^{\sum_j(|S_j|+1)} \le 8^{|S|}$).
  - Edge cases ($f \in \mathcal{F}$, $v \notin \mathcal{V}_S$, $f \notin \mathcal{V}_S$) handled accurately (incl. vacuous `SAD` when $l$ is unreachable).
  - Truth table $T_i$ over $\mathcal{V}_S^{\mathrm{arity}(p)}$ has $\le N \cdot N^N = N^{N+1} \le 2^{N^2}$ bits ($N \ge 4$); configuration graph $G_{S, T_i}$ has $\le 8^N N^N = 2^{O(N\log N)}$ vertices, out-degree $O(N)$, $\mathrm{poly}(N)$-computable transitions (even with `‖` via `schema.encode.thm`). BFS gives $\mathrm{SED} \in \mathsf{NTIME}(2^{O(N^2)}) \subseteq \mathsf{NEXPTIME}$ and $\neg \mathrm{SAD} \in \mathsf{NEXPTIME}$ (hence $\mathrm{SAD} \in \mathsf{coNEXPTIME}$).
- **Sections 2–3 (Hardness & Correctness, `L63–171`):**
  - Uses strictly `skip`, `y := x`, sequential composition, `if p(x)`, `while q(y)`; no `‖`/`⊔`/`Ω`; $O(1)$ predicates (`One`, `Ch`, $P_s$) of arity $\le 2n$; no repeated argument variables; all macros terminate cleanly in $2^n$ iterations when $\mathrm{One}^i(z_0)=\mathrm{false}$ and $\mathrm{One}^i(z_1)=\mathrm{true}$.
  - Pass 1 enforces exact unique symbol at every $(t, a) \in [0, 2^n - 1]^2$ and records `acc`. Pass 2 (guarded by `ok`) pins row $t = 0$ (incl. $x = \varepsilon$ via $m = 1, s_0 = (q_0, \sqcup)$) and checks all 3-cell local transitions (ignoring wrapped `a^-`/`a^+` when `a_zero`/`a_max` holds, sending left/right border hits to $q_{\mathrm{rej}}$, preserving unique head, stay-put $q_{\mathrm{acc}}/q_{\mathrm{rej}}$).
  - Guard `if One(z_0) then skip else (if One(z_1) then ...)` blocks all cheating interpretations with wrong `One(z_0)` or `One(z_1)`, yielding `v = z_0 ≠ f` for `SED` and `v = f` for `SAD`. Size is $\mathrm{poly}(|x|)$.

- **Clean-room script (run before reading author `verify.py`):**
  `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_danicic.py` (pure stdlib, exact integer arithmetic, zero floats) — exit `0`:
  `CLEAN_CHECK_DANICIC: PASS (macros n=2,3; all 8 choice sequences x {'0',''} incl. left-border->qrej on SED & SAD)`
- **Author `targets/danicic-1007.3878-schema-nexptime/verify.py` (483 lines):**
  - External `ast.parse` audit: `IMPORTS: ['ast', 'itertools']`, `AST_BAD: [(365, 'name float')]` (sole hit is `isinstance(node.value, float)` inside self-audit; zero real floats, complex, `/`, `//`, `**`, `eval`/`exec`).
  - Run `.venv/bin/python -B -W error -u targets/danicic-1007.3878-schema-nexptime/verify.py` → exit `0`:
    - `AST_BAD: []`
    - `SUITE 1 PASS: Lemma 1 flowchart-size (8^{|S|}) and truth-table (N^{N+1}<=2^{N^2}) bounds exact`
    - `SUITE 2 PASS: Binary-counter schema macros exact (n=2,3,4; INC/DEC/TEST_ZERO/MAX/CONST)`
    - `SUITE 3 PASS: Full literal equality-schema AST exact (NTM '10' & '11', all 2^3 Ch vectors, SED & SAD)`
    - `SUITE 4 PASS: 7/7 adversarial cheating interpretations rejected by S_x (SED) & S'_x (SAD)`
    - `PASS`

## 3. Minor Non-Blocking Nits
1. **`PROOF.md` L73–75 & L100–101:** total variables is `5n + 18` (not `5n + 16`) once the two loop-temp flags `tmp_t, tmp_a` from L100–101 are included (and unify `t_tmp` vs `tmp_t`).
2. **`TARGET.md` L18 & L30:** optionally add `v4` date `2011-04-12` alongside `v1` `2010-07-22`.
