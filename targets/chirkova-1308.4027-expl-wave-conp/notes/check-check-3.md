# Independent Check Report (`check-3`, `[gate1]`) — `chirkova-1308.4027-expl-wave-conp`

- **Verdict:** **PASS** (pure-Flash Gate 1 check per `#1644`; **no Pro audit invoked**). Zero mathematical defects; 2 tiny non-blocking metadata/precision nits noted below.

## 1. Primary-Source Verbatim & `CHARTER.md` L15 Check (`arXiv:1308.4027v2`)

Checked against `tools/.arxiv_cache/eprint/1308.4027.src` (`icdt14arxiv.tex`, 5062 lines), `tools/.arxiv_cache/abs/1308.4027.html` (`v1`: `2013-08-19`, `v2`: `2014-08-13`), and CrossRef:

- **Verbatim match confirmed:** `icdt14arxiv.tex` `L1399–1407` (`expl-wave-def`) and `L1409` (`co-NP` tightness open problem) match `TARGET.md` `L19–23` verbatim.
- **Definitions confirmed (`icdt14arxiv.tex`):**
  - `CCQ` syntax (`L498–530`), `GCM` conditions 1–3 (`L804–826`, confirming no injectivity required on `M_copy` and no restriction between set/multiset variables, corroborated by `L4956–4958`), `Q_ce` (`L1048–1049`), `noncopy-permuting` and `agree on M_noncopy` (`L1395`, incl. `M_noncopy = \emptyset` convention).
- **CrossRef metadata verified:**
  - `10.1016/j.jcss.2015.11.001`: *J. Comput. System Sci.* **82**(3), pp. `395–465`, `2016-05` (`refs_by=2`).
  - `10.1093/comjnl/bxt032`: *The Computer Journal* **57**(5), pp. `775–795`, `2013-04-01`.
  - `10.1145/2274576.2274604`: *Proc. 15th ICDT*, pp. `262–273`, `2012-03-26`.
- **Scope (`CHARTER.md` L15):** Completely settles the open problem at `L1409` (recognizing explicit-wave CCQ queries is `coNP`-complete), plus constant-free (Cor 1) and constant-free Boolean (Cor 2) strengthenings.

## 2. Proof Audit & Clean-Room Verification

Line-by-line audit of `PROOF.md` — **airtight**:
- **Membership (`L26`):** Valid pair $(\mu_1, \mu_2)$ witnessing non-explicit-wave is poly-time checkable (`coNP`).
- **Main Theorem (`L28–56`, log-space `3-COLORING` $\le_m^L$ complement):** Connected, safe, Boolean ($\bar{X}=\emptyset$), copy-sensitive-only ($Q_{ce}=Q_G$), $M_{\mathrm{noncopy}}=\emptyset$, unique copy variables and unique relational templates (no duplicate templates for simple graphs; self-loops add 1 atom $e(v_k, v_k)$ and correctly make Case 2 empty). Constants fixed by GCM (2); $f(z)$ forces $\mu(z)\in\{z,0\}$; $a(c_k, v_k)$ forces $\mu(v_k)\in\{v_k,0,1,2\}$. Case 1 ($\mu(z)=z$) forces $\mu=\mathrm{id}$; Case 2 ($\mu(z)=0$) forces proper 3-coloring of $G$; converse $\mu_\chi$ valid and separated on $f(z; i_f)$. $V=\emptyset$ handled cleanly.
- **Corollary 1 (`L62`):** Replacing constants with head vars $\bar{X}=(r,g,b,c_1,\dots,c_n)$ preserves safety, connectivity, and pointwise fixing via GCM (1).
- **Corollary 2 (`L64–78`):** Fixed 6-predicate schema $\{e/2,f/1,h/2,a/2,t/1,p/2\}$, constant-free and Boolean, $M_{\mathrm{noncopy}}=\{r,g,b,c_1,\dots,c_n\}$. `t` restricts $\pi$ bijectively to $\{r,g,b\}$ and hence $\{c_1,\dots,c_n\}$; directed path `p` fixes every $c_k$ ($n=1$ trivial); complete $3\times 3$ `h` + symmetric `K_3`, `f`, `a`, `t` ensure exact GCM count $6(1 + 3 \cdot \#\text{3col})$ and non-explicit-wave iff $G$ is 3-colorable (checking all pairs agreeing on any $\pi \in S_3$).

- **Clean-room script (run before reading author `verify.py`):**
  `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_chirkova.py` (pure stdlib, zero floats/div/pow) — exit `0`:
  `CLEAN_CHECK_CHIRKOVA: PASS (14 graphs x 3 variants + Ex 4.1 exact)`
  *(Brute-force enumerates ALL valid GCMs incl. explicit copy-variable mapping, checks connectedness, unique templates, exact counts `1+#3col` & `6(1+3#3col)`, self-loops, isolated vertices, `n=1..4`, plus `Example 4.1`.)*
- **Author `targets/chirkova-1308.4027-expl-wave-conp/verify.py` (455 lines):**
  - External `ast.parse` audit: `IMPORTS: ["collections:['deque']", 'itertools']`, `AST_BAD: []`.
  - Run `.venv/bin/python -B -W error -u targets/chirkova-1308.4027-expl-wave-conp/verify.py` → exit `0`:
    - `Suite 1`: 20 graphs (incl. `self_loop`, `K4`, `C5`, `W5_odd`, `Moser_spindle`, `K33`, `E3`) × 3 variants, exact `#GCM(M/C1/C2)` = `1+#3col` / `1+#3col` / `6(1+3#3col)` and exact explicit-wave match.
    - `Suite 2`: `Example 4.1` (`#GCM=4`, non-explicit-wave).
    - `Suite 3`: relational + copy-sensitive query (`Q_ce != Q`, `#GCM=1`, explicit-wave).
    - `ALL SUITES PASS`
  - Zero cheating or tautologies.

## 3. Minor Non-Blocking Nits
1. **`TARGET.md` L2/L17 & `PROOF.md` L3:** `arXiv:1308.4027v2` date is `2014-08-13` (`2013-08-19` is `v1`).
2. **`PROOF.md` L37:** `$5n + 2|E| + 11$` is exact for simple graphs; with $s$ self-loops it is $5n + 2|E| - s + 11 \ge 16$ (`verify.py` L234 already handles `u == v` correctly).
