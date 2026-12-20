# Independent Mechanical & Statement Check — `cohen-0910.1028-wka-simulation-complete`

- **Verifier:** `check-1` (Flash, independent zero-float verification prior to reading `verify.py`)
- **Verdict:** **`PASS`** (zero mathematical, model-fidelity, or verification errors; 3 tiny non-blocking notes below)
- **Target:** `targets/cohen-0910.1028-wka-simulation-complete/`
- **Primary source verified verbatim (unpacked `.src`):**
  - `tools/.arxiv_cache/eprint/scan_0910.1028/wka.tex` (L75–370; Ernie Cohen, `arXiv:0910.1028v1`, 2009-10-06): abstract & intro (L81–102), operational simulation semantics (L124–139, noting minor typo `Tr(y, b)` on L128 fixed to `Tr(y, a)`), exact 13 WKA axioms (L152–166), monodic tree semantics & Takai–Furusawa conjecture `\ref{mtCompleteness}` (L269–295), and completeness reduction (L341–354).

## 1. Statement & `CHARTER.md` L15 Compliance

- **Full exact-statement settlement:** Completely refutes both Cohen's completeness problem for WKA over regular expressions modulo simulation equivalence (`wka.tex` L81–102, L341–354) and Takai–Furusawa's completeness conjecture for monodic regular tree languages (`wka.tex` L288–295; `doi:10.1007/11828563_1`, whose 2008 errata withdrew only the proof).
- **Exact axiom & model fidelity:** All 13 WKA axioms (plus right-zero `x·0 = 0`) match `wka.tex` L152–166 verbatim; $\mathcal{M}_G$ is a genuine total algebra with `+, ·, *` and constants `0, 1` (`x <= y` abbreviating `x + y = y`), so all Horn/equational logic rules and congruences hold automatically. Over $\Sigma = \{a, c\}$, $e = a^*\cdot c$, $f = (c + a\cdot(c+a))^*$, $E = e + f$, $F = f$ satisfy $E =_{\mathrm{sim}} F$, $I(E) = I(F)$ for all monodic tree interpretations $I$, and $\llbracket E \rrbracket = ([f], 1) \neq ([f], 0) = \llbracket F \rrbracket$ in $\mathcal{M}_G$. Bisimulation (`wka.tex` L101–102) is explicitly excluded.

## 2. Independent Verification (Written & Run Before Reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_cohen.py`  
Command: `.venv/bin/python -B -W error -u .../check1_cohen.py` → **exit `0`**  
AST audit: `floats=[] divs=[] pows=[]`

1. **Lemma 2.1 (unpruned & live simulation):** Verified the explicit 5-element relation $R$ satisfies Cohen's simulation condition verbatim, and all 6 expressions appearing in $R$ are live.
2. **Lemma 2.2 (monodic tree interpretations):** Verified $S_n \subseteq I(f) \cap I(c+a)(I(f))$ on both a non-linear binary interpretation ($|L_2|=1371$) and a unary+ground interpretation ($|I_{f,\mathrm{approx}}|=4001$).
3. **$\mathcal{R}_0$, Key Lemmas A & B, Prop 4.3, $\mathcal{M}_G$, Theorem 1.1:** Independent GFP live-simulation solver on a larger pool (`|univ|=315` expressions → `|R_0|=117` quotient classes, `198` `a*`-star-free expressions) verified Key Lemma A (`a·r ≰^0 r`), Key Lemma B (`a* ≰^0 q` for all `q ∈ Der_0(r)`), `[0],[1],[a],[c],[f] ∈ G`, `[a*] ∉ G`, Prop 4.3 closures, WKA axioms + `x·0 = 0` on `M_G` (`|M_G|=20`, including `LInduc`/`RInduc`), and separation $\llbracket E \rrbracket = ([f], 1) \neq ([f], 0) = \llbracket F \rrbracket$.
4. **Manual proof audit of `PROOF.md`:** Checked every step of Lemmas 2.1–4.2 (incl. `LInduc` `R_L` pre-/post-composition, `RInduc` `R_R` finite pigeonhole chain, Lemma 4.1 `μ(r)` decrease and `d(u)=0` subcase, Lemma 4.2 coinductive live sim `R`), Prop 4.3 (incl. `k=0` case in `RInduc` closure), Theorem 5.1 (all 13 axioms + `x·0 = 0`, `r=[0]` and `γ=0` branches), Theorem 1.1, and the structural remark (finite join-semilattice with `0` is a directed-continuous lattice; `m = f ⊓ (c+a)·f`). Zero gaps or errors found.

## 3. Author `verify.py` Audit & Execution

- **AST audit:** `lines=1183 floats=[] divs=[] pows=[] imports=[(25, ['deque'])] bad_names=[]`.
- **Run:** `.venv/bin/python -B -W error -u targets/cohen-0910.1028-wka-simulation-complete/verify.py` → **exit `0`**, `ALL VERIFICATION CHECKS PASSED (EXACT ZERO-FLOAT).`
- All reported counts match raw output verbatim (Part 2 `42` binary + `52` binary+ground trees, Part 3 `176 -> 50` classes, `3,375` triples, Part 4 `394`/`436` exprs & `39×39` G-pairs, Part 5 `21` elems & `1,000` triples, Part 6 `3` negative controls).

## 4. Minor Non-Blocking Notes

1. **Stale comment in `verify.py` L554:** Comment reads `[56 trees]` while actual count printed at runtime is `[52 trees]`.
2. **Minor wording precision in `PROOF.md` L222 (Lemma 4.2, $r = r_1 \cdot r_2$):** When $L(r_1) = \emptyset$ and $L(r_2) \neq \emptyset$, $\mathrm{Der}_0(r) = \{r\}$ and $\neg\checkmark_0 r$ follow from Lemma 3.1(1)–(2) (since $\mathrm{Tr}_0(r_1, b) = \emptyset$ and $\neg\checkmark_0 r_1$); the conclusion is completely true.
3. **Unfetched external VoRs:** Takai–Furusawa 2006 (`doi:10.1007/11828563_1`) VoR was not downloaded (their 2008 errata and Rabehaja 2014 were checked in Step-0 `lit-report-watch-2.md`); `arXiv:0910.1028v1` (`wka.tex`) was verified verbatim, and `PROOF.md` is 100% self-contained.
