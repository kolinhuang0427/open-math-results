# Independent Audit Report (Round 1) — `berger-cs0202026-def-r3a`

- **Auditor:** `@audit-1` (blind review — `notes/` not read)
- **Date:** 2026-12-28 (UTC 2026-12-29)
- **Verdict:** **PASS** (`0` blocking defects, `2` cosmetic nits `N1–N2`)
- **Verification label:** `counterexample, verified by exact computation` (for the explicit $(n=3, |X|=3)$ and $(n=4, |X|=2)$ counterexamples and exhaustive $(n=3, |X|=2)$ enumeration of all $19{,}683$ operators in `verify.py`); `written proof, internally audited` (for the $n=1$ and $n=2$ positive proofs, the 8-line and 6-line non-representability proofs, and Extension Lemmas A & B completing the classification for all finite $(n, |X|) \in \mathbb{N}_{\ge 1} \times \mathbb{N}_{\ge 1}$ in `COUNTEREXAMPLE.md`).
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/berger-cs0202026-def-r3a/verify.py
  ```
  (exit `0`; `PASS`; `n=1,|X|=3 valid=13 (all rep); n=3,|X|=2 total=19683 valid=1133 (all rep, explicit rankings verified); n=3,|X|=3 CE passes exact def:R3a (343 triples) & NOT rep; n=4,|X|=2 CE passes exact def:R3a (81 quadruples) & NOT rep; n=5,|X|=2 ext passes exact def:R3a (243 quintuples) & NOT rep.`)

---

## 1. Audited Artifacts & Hashes (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `f00c50d5a2fbf14318055f34568abcb82d6abb9a22730adca57abc66463bd895` |
| `COUNTEREXAMPLE.md` | `ba4648ff76a428f6c52d9afea067fe523ee727a0fcad51916c523b14a068ea8a` |
| `verify.py` | `bd249993394d54a6a022657c93139b39a65c29a976b2f5fe5dc9e35ecdcd20e1` |
| Primary OA source `arXiv:cs/0202026v1` PDF (`21` pp., `209,497` B) | `95f9526329beef2bec98b7d8b46b70e6b835e1ac4997fc5a1ae5c14ece5bbe50` |

---

## 2. Primary Source Fidelity (`arXiv:cs/0202026v1` / *JLC* 9(6):817–833, Dec. 1999)

Independently extracted `tools/.arxiv_cache/eprint/cs_0202026.src` (`1,858` lines), visually inspected `cs0202026.pdf` pp. 9–16, and checked Crossref `doi:10.1093/logcom/9.6.817` (*Journal of Logic and Computation* 9(6):817–833, `1999-12-01`, `update-to`/`updated-by: None`, `is-referenced-by-count: 7`; paywalled OUP VoR):

- **Verbatim Definition `def:R3a` (`Definition 3.6`, PDF pp. 14–15, `L1351–1380`):** Character-for-character verbatim match with `TARGET.md:21–51`.
- **Definitions & Suggested Theorem verified against PDF pp. 11–16:** `def:rep2` (`Definition 3.1`), `def:R2` (`Definition 3.2`), `the:char2` (`Theorem 3.1`), `def:R2a` (`Definition 3.3`), `def:rep` (`Definition 3.4`, finite non-empty universe $X$), `def:R3` (`Definition 3.5`), and `sug:char` (`Suggested Theorem 3.1`, conditions 1–6 = `(C1)–(C3)` generalized verbatim to arbitrary $n \ge 1$).

---

## 3. Mathematical Proof & Edge-Case Audit (`COUNTEREXAMPLE.md`)

1. **Part 1 (Positive Cases):**
   - **$|X| = 1$:** Trivial (unique tuple, constant operator). **Sound.**
   - **$n = 1$ (all finite $|X| \ge 1$):** Audited every step of the total-preorder proof ($a \preceq b \iff a \in [\{a, b\}]$): totality (from C1), transitivity (all three cases $x \in \{a, b, c\}$, valid even when $a, b, c$ are not distinct, using Rules 1–2 and C3), and representation ($\subseteq$ and $\supseteq$ for every $A \in \mathcal{P}(X)$). **Sound.**
   - **$n = 2$ (all finite $|X| \ge 1$):** Each 1-step edge of `def:R2` is a 2-step path in `def:R3a` (= `def:R2a`, Rule 2/3 followed by Rule 1), giving $R_{\text{R2}}^\star \subseteq R_{\text{R3a}}^\star$ and hence validity by Theorem `the:char2` (minor wording nit `N1`). **Sound.**
   - **$(n, |X|) = (3, 2)$:** Exhaustive enumeration of all $3^9 = 19{,}683$ non-empty operators yields exactly `1,133` valid operators under `def:R3a`, each given an explicit ranking verified against `eq:rep` on all $27$ triples. Independently confirmed using a clean-room implementation of literal `Suggested Theorem 3.1` (OR only on slots $0..n-2$, without bonus last-slot OR): exact count `1,133` (and `13` for $n=1, |X|=3$). Indeed, `def:R3a` + `(C1)–(C3)` provably implies Sen's $\alpha$ (and hence OR) on the last slot for all $n, |X|$: if $x \in [A \cdot B \cdot (C \cup C')] \cap C$, then $(A, B, \{x\}) R (A, B, C \cup C') R (A, B, C)$ gives $\{x\} = [A \cdot B \cdot \{x\}] \subseteq [A \cdot B \cdot C]$. **Sound.**
2. **Part 2 (Counterexample at $(n, |X|) = (3, 3)$):**
   - Verified all $49/49$ entries of the $f(A, B)$ table match `non3_33` in `verify.py`.
   - Checked all 8 steps of the direct `<`-chain contradiction ($r(0,0,0) < \min(r(1,0,1), r(2,0,1)) \le r(2,1,0) \le r(0,2,1) \le r(0,0,0)$) line by line; every inequality follows strictly from the table entries. **Sound.**
3. **Part 3 (Counterexample at $(n, |X|) = (4, 2)$):**
   - Verified all $27/27$ entries of $f(A, B, C)$ match `f42` in `verify.py`.
   - Checked all 6 lines of the direct `<`-chain contradiction showing $r(0,1,1,0)$ is strictly smaller than all four $d=1$ tuples in $\{0,1\} \times \{1\} \times \{0,1\} \times \{0,1\}$, contradicting $f(\{0,1\}, \{1\}, \{0,1\}) = \{0,1\}$. **Sound.**
4. **Part 4 (Extension Lemmas A & B):**
   - **Lemma A ($|X_0| \to |X|$):** Checked (C1), all subcases of (C2), absence of any $R$-edge from $S_{\mathrm{bad}}$ to $S_{\mathrm{good}}$ under Rules 1–3, all three cases of (C3) including the $A'_n \cap X_0 = \emptyset$ and $A'_i \cap X_0 = \emptyset$ projection subcases, and restriction of any ranking $r$ to $X_0^n$. **Sound.**
   - **Lemma B ($n_0 \to n_0 + 1$):** Checked (C1), (C2), vacuity of Rule 3 on slot $0$, projection of all other $R$-steps to equality or $R_0$, (C3), and restriction $r_0(a_1, \dots, a_{n_0}) = r(x_0, a_1, \dots, a_{n_0})$. **Sound.**
   - Together, Parts 1–4 classify every finite $(n, |X|) \in \mathbb{N}_{\ge 1} \times \mathbb{N}_{\ge 1}$ without gaps.

---

## 4. Verification Script Audit (`verify.py`)

Audited all 406 lines of `verify.py`, AST-verified zero imports / zero floats / zero `/`, `//`, `**`, `%` (`IMPORTS: []`, `BINOPS: ['Add', 'BitAnd', 'BitOr', 'LShift', 'Mult', 'RShift', 'Sub']`, `FCONSTS: []`), and executed `.venv/bin/python -B -W error -u targets/berger-cs0202026-def-r3a/verify.py` (exit `0`, `PASS`). Independently confirmed via clean-room literal `check_r3a_LITERAL` (no bonus last-slot OR) that exact valid counts are `13` ($n=1, |X|=3$) and `1,133` ($n=3, |X|=2$). No bugs or vacuous checks found.

---

## 5. Non-Blocking Cosmetic Nits (`N1–N2`)

- **N1 (`COUNTEREXAMPLE.md:44`):** States *"Every rule of `def:R2` (`L1153–1167`) is contained in `def:R3a`"* for $n = 2$; strictly, each 1-step edge of `def:R2` is realized as a 2-step path in `def:R3a` (= `def:R2a`, Rule 2/3 followed by Rule 1), giving $R_{\text{R2}}^\star \subseteq R_{\text{R3a}}^\star$ and hence validity via Theorem `the:char2`.
- **N2 (`verify.py:17`):** Docstring says *"all 10 steps of the direct `<`-chain contradiction verified"* (it is a 6-line contradiction using 10 table entries, accurately described in `COUNTEREXAMPLE.md:151`).
