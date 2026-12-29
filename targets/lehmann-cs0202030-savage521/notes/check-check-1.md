# Gate 1 Check Report — `lehmann-cs0202030-savage521` (`check-1`)

**Verdict: `PASS`**

- **Target:** `targets/lehmann-cs0202030-savage521/` (`@scout-1`, `#2551`)
- **Primary source:** `arXiv:cs/0202030v1` (`tools/.arxiv_cache/eprint/cs_0202030.src`, gzipped tar containing `CoRR.tex` `1086` lines, SHA-256 `7461c03f085b02adb0d622a4ab7c8847e97f063eb43f80074c6c4fd6fff4b488` — exact match). No DOI (UAI 1996 pp. 381–388 proceedings).
- **`isitsolved_watch.py` check:** `0202030`, `cs/0202030`, `1408.1481` — `{}`; `Lehmann` (`IIS-C-3034` Manin's Conjecture) and `qualitative probability` — `0` relevant hits.

## 1. Primary-Source Statement Match & Scope (`CHARTER.md` L15)

- `CoRR.tex` Subsection 5.2 `\label{sec:S5.2.1}` (`L907–924`): exact verbatim match (*"I could not prove that this is implied by (Q1)--(Q6) and I conjecture it is not, but I still lack a counter-example."*).
- Axioms `(Q0)–(Q6)` (`L210–468`, noting `L216–220` explicitly does not require completeness of $\le_A$), `def:null` (`L272–276`), `(Q'4)` (`L400–403`), `w_A^{c,d}` (`L489–492`), `def:plaus` (`L548–556`), and `(Q7)` (`L935–947`): exact matches.
- Full conjecture settled by an explicit 6-state, 3-consequence counterexample (strictly stronger: satisfies `(Q'4)`, no nonempty null events, induces a standard g.q.p., and gives $f \not\le_S g$ and $g \not\le_S f$).

## 2. Independent Proof Audit & Clean-Room Check

Clean-room script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_savage521.py` (zero floats, run before reading author's `verify.py`).
Output: `CLEANROOM_SAVAGE521_PASS size3=6 q34_pairs=1764`.

Verified independently:
- **Partitions & intersections:** $\{F_0,F_1,F_2\}$ and $\{G_0,G_1,G_2\}$ partition $S=\{0,\dots,5\}$ into size-$2$ blocks with $F_i \cap G_i = \emptyset$, $|U_i|=4$, and $U_i \cap U_j \neq \emptyset$ for all $i,j$.
- **Structural Lemma (`COUNTEREXAMPLE.md:38–58`):** Exhaustively confirmed across all $3^6 = 729$ acts and all $64$ subsets $A \subseteq S$: $\approx_A$ preserves $\sum_A$, every component is a clique under single $\approx_A^0$ steps, and on $A=S$ there are exactly `6` size-$3$ classes ($T_{d,c}^{(1)}, T_{d,c}^{(2)}$ for $(d,c) \in \{(0,1),(1,2),(0,2)\}$).
- **Postulates `(Q0)–(Q6)` & `(Q'4)`:** All hold (since no two $U_i, U_j$ are disjoint, `(Q3)`/`(Q'4)` equiv-cases reduce cleanly; only $\emptyset$ is null; $0 < 1 < 2$).
- **Event equivalence & refutation:** $F_i \sim G_i$ for $i=0,1,2$ via single $\approx_{U_i}^0$ swaps for all three $d < c$ pairs; induced plausibility relation satisfies `def:qualprop` and standardness on all $64$ subsets; for $f=(0,0,1,2,1,2)$ and $g=(1,2,0,0,2,1)$, $f^{-1}(i)=F_i$, $g^{-1}(i)=G_i$, $\sum_S f = \sum_S g = 6$, and $f$ is a singleton $\approx_S$-class (takes all $3$ values on each $U_i$), giving $f \not\le_S g$ and $g \not\le_S f$.
- **`(Q7)` failure witness (`COUNTEREXAMPLE.md:105`):** Confirmed on $f_0=(1,1,1,2,1,2)$, $g_0=(1,2,1,1,2,1)$ with $A=F_0, B=G_0, D=S, d=1, c=0$.

## 3. Author `verify.py` Execution & AST Audit

- Command: `.venv/bin/python -B -W error -u targets/lehmann-cs0202030-savage521/verify.py` → exit `0`, `PASS` (`total_swap_edges=144`, `S_nontriv_classes=(size2:63, size3:6)`, `q3_checks=594`, `q4_checks=594`, `sum(f)=6`, `sum(g)=6`, `f<=_S g: False`, `g<=_S f: False`, `Q7 fails on (F_0,G_0): True`).
- AST audit (`432` lines): `IMPORTS: []`, `FLOATS: []`, `AST_BAD_OPS: []`, `AST_BAD_NAMES: []`. Zero imports, zero floats, zero `/`, `//`, `**`, `%`.

## 4. Optional Non-Blocking Nits

1. `COUNTEREXAMPLE.md:73`: omits stating the trivial `u =_{A \cup B} v \implies u =_A v \implies u \le_A v` branch before `u \neq_{A \cup B} v`.
2. `verify.py:333–335`: checks `leq(0, (), ())` inside an unused `for c in VALS: for d in VALS:` loop.
