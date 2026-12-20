# Blind Adversarial Audit (`audit-1`) — `gyarfas-1509.05527-cross-free-sts`

**Verdict: `PASS`** *(Round 2 — all 3 blocking items and 3 minor cleanups from Round 1 verified repaired)*

## Target & Exact Primary Statement

- **Source:** András Gyárfás, *"Large cross-free sets in Steiner triple systems"*, `arXiv:1509.05527v1` (2015-09-18, sole version) / *Journal of Combinatorial Designs* **23**(8):321–327 (2015; online 2014, `doi:10.1002/jcd.21395`), Section 1 (`tools/.arxiv_cache/eprint/1509.05527.src` → `steinervegso.tex`, shared `[theorem]` counter L12–21; corroborated by DeBiasio–Tait `1908.00837.src` L688 `\cite[Conjecture 2, Conjecture 5]{G2}`).
- **Verbatim primary statements:**
  - **Conjecture 2** (`\label{conj1}`, L89): *For every positive integer $k$, $f(6k+1)=4k+2$, $f(6k+3)=4k+3$.*
  - **Conjecture 5** (`\label{conj2}`, L111): *$G(6k+3)=2k$, $G(6k+1)=2k-1$.* *(for all positive integers $k \ge 1$)*
- **Claimed Resolution:** **PROVED (`TRUE`)** unconditionally for every positive integer $k \ge 1$ (`CHARTER.md` L15 full-statement match — settles **both** Conjectures 2 and 5 simultaneously across all 6 residue classes of $n \pmod{18}$).

---

## Round 1 Findings & Round 2 Verification

Round 1 (`FAIL — REPAIRABLE`) caught 3 concrete literal errors (missed by `check-1`) plus 3 minor cleanups. Every single one has been independently re-checked in Round 2 and verified cleanly repaired:

1. **Shared-counter numbering (`TARGET.md`, `PROOF.md`, `verify.py`):** Fixed throughout to the paper's actual rendered numbers **Theorem 1** (`\label{main}`), **Conjecture 2** (`\label{conj1}`), **Lemma 3** (`\label{gn}`), **Theorem 4** (`\label{const}`), and **Conjecture 5** (`\label{conj2}`), plus full journal citation *J. Combin. Des.* **23**(8):321–327 (2015; online 2014).
2. **`PROOF.md` §2.3 L68–69 (`h_{18}` Check):** Swapped Color $0$ and Color $1$ repaired — L68 now correctly lists `{(i-1, q_1), (i, p_0)}` as color $0$ (matching L61) and L69 correctly lists `{(i-1, p_0), (i, q_1)}` as color $1$ (matching L62).
3. **`PROOF.md` §3 L88–119 ($n = 18t+19$ self-contradiction):** Scoped the $B$-closure / drop-$B$-internal-edges rule explicitly to Cases 1 & 2 (`18t+7`, `18t+13`, L90–98) and rewrote Case 3 (`18t+19`, L118–119) with its exact rule (keeping all edges of $E_f$ for every $f \in \mathbb{Z}_M$ except the $2t+1$ deleted edges) and a clean self-contained pair-coverage proof (removing the unedited *"Wait: ..."* note).
4. **Minor cleanups verified:** `verify.py` L616 updated to `range(0, 20)` (literally verifying all `t = 0..19` printed at L618); `PROOF.md` L206 reworded to *"The empty prefix `(0, any)` together with the 8 explicit non-empty prefix tables"*; `PROOF.md` L116 & L186 give the exact vertex maps for `STS13` (`3i+r \mapsto (i, b_r)`) and `STS15` (`4i+r \mapsto (i, b_r)`).

---

## Line-by-Line Mathematical Audit

1. **Cited Theorem 1 (`steinervegso.tex` L143–162):** Audited Gyárfás's proof of $f(6k+3) \ge 4k+3, f(6k+1) \ge 4k+2$ across Cases 1–4. Despite two minor typos in Gyárfás's original text (L152 writing $(C_1 \cap C_2)\setminus C_3$ instead of $(C_2 \cap C_3)\setminus C_1$; L157 writing $\le$ instead of $\ge$), all 4 cases are mathematically valid for every $k \ge 1$ (explicitly verified the convex upper bound on $\sum_{i=1}^4 \binom{|X_i|}{2}$ at all polytope extreme points in Case 4, and the no-triply-covered subcase in Case 3).
2. **Section 1 (`PROOF.md` L11–19):** Lemma 3 ($f(n) \le n - G(n)$) and the block-counting upper bounds $G(6k+3) \le 2k$ and $G(6k+1) \le 2k-1$ are self-contained and exact.
3. **Section 2 (`PROOF.md` L23–81):**
   - Standard factorizations $E_f$ (odd $M$) and $F_f$ (even $M+1$) and $\operatorname{fac}_M(u,v) = (u+v)\frac{M+1}{2} \bmod M$ are exact.
   - Gadgets $g_{18}$ (36 edges, 4 perfect matchings), $h_{18}$ (27 edges, 3 perfect matchings), and reusable 12-vertex block $L_m$ (8 distinct jumping factors skipping offsets $\{0,4,7,11\} \pmod{12}$; always invoked with $M \ge 13$) are exact.
4. **Section 3 (`PROOF.md` L84–136, $n = 6k+1$):**
   - `18t+7` ($M = 6t+1$, $B = \{0\}$, `STS(7)` base), `18t+13` ($M = 6t+3 = 3q$, $B = \{0,q,2q\}$ closed under $\operatorname{fac}_M$, explicit cross-free `STS13`), and `18t+19` ($M = 6t+5$, $B = \{0,1,2,3,4\}$, 24-edge simple graph $U_{15}(\beta)$ + 6 base blocks covering $E \times E$ and avoided colors $\{i, i+1\}$ on $(i,1)$ and $\{i, 3\}$ on $(i,3)$) cover every pair once with zero cross blocks for all $t \ge 0$.
5. **Section 4 (`PROOF.md` L139–221, $n = 6k+3$):**
   - `18t+3` ($M = 6t-1$, $t \ge 1$): odd $t$ via $W \cup \bigcup L_{6+12j}$; even $t$ via $W$, $C_m$ ($m=6,\ldots,3t$), $D_{m'}$ ($m'=3t+6,\ldots,6t-6$), with consecutive edges landing in the exact skipped offsets $+0$ of $D_{m+3t}$, $+2,+5$ of $C_{m'-3t}$, and unused $1 \bmod (6t-1)$.
   - `18t+9` ($M = 6t+1$, $t \ge 0$): explicit `t=0` (`STS(9)`), `t=1`, even `t >= 2` ($\bigcup L_{12j+1}$), $t = 4r+3$ ($r \ge 0$, $3t+2 = (12r+7)+4$ skipped at $+4$ in $L_{12r+7}$), and $t = 4r+1$ ($r \ge 1$, $3t+4 = 12r+7$ skipped at $+0$ in $L_{12r+7}$), plus $e_0 = \{0,\infty\}$ and 9 base blocks.
   - `18t+15` ($M = 6t+3 = 3q$, $t \ge 0$): $F_0, F_q, F_{2q}$ restrict to $K_4$ on $B = \{0,q,2q,\infty\}$; explicit base cases `t=0` (`STS15`), `t=1` (`STS33_EXTRA`), `t=3,5,7` ($W_3, W_5, W_7$); exact `fac_{3q}(u,v)` formula (L199) verified algebraically via $2f \equiv u+v \pmod{3q}$ for both even and odd $a_1+a_2$: whenever $6s \ge t_0$, odd-sum factors lie inside $[r+1, r+12s] = [r+1, q-1]$ with zero coset carry and offset $(d - t_0 + 6s) \bmod 12$ depending only on $s \bmod 2$; all 12 residues $t \pmod{12}$ are covered with $6s \ge t_0$ in every row of L208–219.

---

## Independent Verification & Synonym-Shift Check

- **Author `verify.py` (re-run Round 2):** `.venv/bin/python -B -W error -u targets/gyarfas-1509.05527-cross-free-sts/verify.py` → **exit `0`** (`GADGET_g18: PASS`, `GADGET_g15: PASS`, `ALL_6_CLASSES_MOD_18: PASS`, `PREFIX_LIFTING_LEMMAS: PASS`, `AST_AUDIT: PASS`).
- **Independent clean-room zero-float verifier** (`/Users/kolin/.gemini/antigravity/brain/6a0b33da-53df-44dd-bc47-1924674259d3/scratch/audit1_gyarfas.py`, reading only constant tables from `verify.py` via `ast.literal_eval` and transcribing `PROOF.md` L49–52, L61–63, L129–132 verbatim), re-run Round 2 → **exit `0`**:
  - External AST audit of `verify.py`: `lines=621, imports=[(13, ['ast'])], bad=0` (zero floats/complex/`ast.Div`/`ast.Pow`/`eval`/`exec`).
  - Exact edge-set equality & proper colorings confirmed for $g_{18}$ (36 edges), $U_{15}$ (24 edges + avoided colors), and $h_{18}$ (27 edges).
  - All 8 non-empty `PREFIX_18T15` tables verified algebraically (exact vertex partition, zero odd-sum edges in `(2, None)` and `(4, None)`, distinct even/odd factors, `6s >= t0`, offsets in `{0, 4, 7, 11} mod 12`, and brute-force check of L199 `fac_{3q}` at $s_{\min}, s_{\min}+2, s_{\min}+4$).
  - Full block-by-block `STS(n)` + cross-free + Lemma 3 3-coloring BFS (`max_comp == n - m`) verified for `18t+7/13/19` (`t=0..10`), `18t+3` (`t=1..12`), `18t+9` (`t=0..12`), and **`18t+15` for EVERY `t=0..31`**.
- **`#1245` synonym-shift check:** Independently inspected `1908.00837.src` (DeBiasio–Tait 2020, L158–187, L684–705) confirming Conjectures 2 & 5 are restated open under the synonym `"3-partite hole"`, plus `search_web` checks with zero prior resolutions found.
