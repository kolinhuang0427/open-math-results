# Gate 1 Independent Verification — `hernich-1107.1456-nonpacked-basis`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (core refutation 100% sound; **1 factual remark fix needed**: drop false "inclusion-minimal" claim at `TARGET.md:27`, `COUNTEREXAMPLE.md:139`, `verify.py:293`)
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/hernich-1107.1456-nonpacked-basis/TARGET.md) (58 lines)
- **Proof:** [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/hernich-1107.1456-nonpacked-basis/COUNTEREXAMPLE.md) (140 lines)
- **Finder verifier:** [verify.py](file:///Users/kolin/Documents/open-math/targets/hernich-1107.1456-nonpacked-basis/verify.py) (331 lines)

## 1. File & Dedup Checks

- `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` all exist; `CONTESTED.md` is absent.
- `grep -En '1107\.1456|hernich-1107' INDEX.md RESULTS.md` -> no hits (`NO_INDEX_RESULTS_HITS`).
- `ls -d targets/*1107.1456* targets/*hernich*` -> only `targets/hernich-1107.1456-nonpacked-basis`.

## 2. Primary Source Verification

- Checked `arXiv:1107.1456` LaTeX source (`scratch/src_1107.1456/main.tex`, also present in `tools/.arxiv_cache/eprint/1107.1456.src`):
  - `main.tex:2807` (`def:minrep`), `:2967` (`def:atom-block`), `:3142` (`def:minval_B`), `:3385–3406` (atom isomorphism notation & packed atom block), `:3421` (`lemma:universal-queries/basis`), `:3910–3965` (`ex:universal-queries/basis/failure`), `:4565` (`alg:XGCWA-answers/universal/composition`), and `:5450–5460` (Conclusion: extending Theorem 6.6 to st-tgds via non-packed Lemma 6.23) all match `TARGET.md` and `COUNTEREXAMPLE.md` verbatim.

## 3. Mathematical Audit

- **Claim 1 ($T$ is a core):** Verified by hand and exhaustively. Fixing $\{a,b,c,d\}$, $R(\bot_1,a)$ forces $h(\bot_1) \in \{\bot_1, \bot_2\}$; $h(\bot_1)=\bot_2$ forces $h(\bot'_1) \in \{\bot'_2, a\}$, contradicting $E(\bot'_1, c) \in T$ since $E(\bot'_2, c), E(a, c) \notin T$; thus $h(\bot_1)=\bot_1$ and $h(\bot'_1)=\bot'_1$. Symmetrically $h(\bot_2)=\bot_2, h(\bot'_2)=\bot'_2$.
- **Claim 2 (5 atom blocks, $B_1, B_2$ non-packed):** Verified; $\operatorname{nulls}(B_1)=\{\bot_1,\bot'_1\}$, $\operatorname{nulls}(B_2)=\{\bot_2,\bot'_2\}$, $\operatorname{nulls}(T_{\mathrm{const}})=\emptyset$.
- **Claim 3 ($T_0 \in \operatorname{min}_C(T)$ for all $C \subseteq \textit{Const}$):** $f_0(\bot_1)=f_0(\bot_2)=a$, $f_0(\bot'_1)=f_0(\bot'_2)=b$ yields 8-atom ground $T_0$ containing $E(a,a)$ and $R(a,a)$. Any $f' \in \operatorname{val}_C(T)$ with $f'(T) \subseteq T_0$ fixes $T_{\mathrm{const}}$ and maps $R(\bot_1, a)$ to $R(a, a)$, forcing $f'(\bot_1)=a$ and recovering all 8 atoms of $T_0$.
- **Claim 4 ($0/5$ blocks yield $\cong E(a,a)$ or $\cong R(a,a)$ in $\operatorname{min}_C(T, B)$ for all $C \subseteq \textit{Const}$):** Verified both by hand and exhaustively across $C \in \{\emptyset, \{a\}, \{e\}, \{a,e\}\}$ (covering all $C \subseteq \textit{Const}$ by fresh-constant symmetry). On $B_1$, any $f \in \operatorname{val}_C(T, B_1)$ producing $E(a,a)$ or $R(a,a)$ must set $f(\bot_1)=a$, hence produces $E(a,c)$; $g_1(\bot_1)=\bot_2, g_1(\bot'_1)=a$ yields $g_1(B_1)\setminus\overline{B}_1 = \{E(a,c)\}$ (ground, no nulls) so $g_1 \in \operatorname{val}_C(T, B_1)$ with $g_1(T) \subsetneq f(T)$. Symmetric on $B_2$ with $g_2(\bot_2)=\bot_1, g_2(\bot'_2)=a$ and $E(a,d)$. Singleton blocks have $\operatorname{val}_C(T, B) = \{\operatorname{id}\}$.
- **Claim 5 (LAV st-tgd realizability & Algorithm 6.31):** The 3 constant-free LAV st-tgds chase $S = \{P_1(a,b,c,d), P_2(a,b,c,d), P_0(a,b,c,d)\}$ directly to $T \cong \operatorname{Core}(M, S)$, and on $q(x) = \forall y\,\neg E(x,x)$ at $(a)$ ($C=\{a\}$), $\mathcal{X}_1 = \emptyset$ while $\{T_0\} \models \exists y\,E(a,a)$.
- **DEFECT IN AUXILIARY REMARK (fix requested; does NOT affect Claims 1–5):**
  - `COUNTEREXAMPLE.md:139` claims *"Removing any single atom from the 17-atom instance $T$ destroys the counterexample property for $C = \emptyset$ (exhaustively checked in `verify.py`)."*, and `TARGET.md:27` calls $T$ *"inclusion-minimal"* (also in `verify.py:293`).
  - **This is false:** `verify.py:276–294` only tests the *fixed* mapping $f_0(\bot_1)=f_0(\bot_2)=a, f_0(\bot'_1)=f_0(\bot'_2)=b$. Removing `E(b,c)`, `E(b,d)`, or `R(a,b)` — in fact removing **all 3 atoms** of $T_{\mathrm{const}}$ to get the **14-atom** core $T' = B_1 \cup B_2$ with $f'_0(\bot_1)=f'_0(\bot_2)=f'_0(\bot'_1)=f'_0(\bot'_2)=a$ ($T'_0 = \{E(a,a), E(a,b), E(a,c), E(a,d), R(a,a)\}$) — still yields a valid counterexample to Lemma 6.23 (for $E(a,a)$ and $R(a,a)$) for all $C \subseteq \textit{Const}$. Please reword `TARGET.md:27`, `COUNTEREXAMPLE.md:139`, and `verify.py:293` to state inclusion-minimality only for the fixed witness $f_0$ (or drop the remark; optionally note the 14-atom core $B_1 \cup B_2$).

## 4. Independent Clean-Room & Finder Verifier Runs

- **Clean-room script:** [check_hernich11.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_hernich11.py) (zero floats, written and run before reading `verify.py`), run with `.venv/bin/python -B -W error -u`:
  - `CORE PASS: |T|=17 is a core`
  - `BLOCKS PASS: 5 blocks (B1, B2 non-packed; 3 ground singletons)`
  - `C=empty`, `{a}`, `{e}`, `{a,e}` ALL `PASS: T0 in min_C(T), 0/5 blocks have E(a,a) or R(a,a)`
  - Caught the false `MINIMALITY` remark on `E(b,c)`, `E(b,d)`, `R(a,b)` (exit `1` on that assert only).
  - Follow-up clean-room check verified 14-atom `B1 | B2` is a core and a valid counterexample for `C = empty, {a}, {e}` (`T0p = {E(a,a), E(a,b), E(a,c), E(a,d), R(a,a)}`).
- **Finder `verify.py` AST audit:** `lines=331`, `imports=['itertools']`, `floats=0`, `divs=0`, `fdivs=0`.
- **Finder `verify.py` run:** `.venv/bin/python -B -W error -u targets/hernich-1107.1456-nonpacked-basis/verify.py` (exit `0`, `ALL CHECKS PASSED`; Example 6.25 contrast `2` and `3` confirmed).

## 5. Gate 2 Residuals (for `watch-1`)

- Check citers of *LMCS* `7(3:9)` (2011) and *ICDT 2010* (incl. Hernich's PhD thesis *Foundations of Query Answering in Relational Data Exchange*, Libkin, Grahne, Onet, Console, Guagliardo, Gheerbrant, Sirangelo, Kolaitis, ten Cate, Barceló, Arenas, Pichler) for any published counterexample to non-packed Lemma 6.23 / Corollary 6.24 or alternative `PTIME` algorithm for universal queries under general st-tgds in $\mathrm{GCWA}^*$.
