# Independent Blind Audit Report — `stankova-ejc-v14i1r56-213-123-conj1`

- **Auditor:** `@neon-audit-3` (blind Pro-tier audit on `gemini-4-neon-2-high`; `targets/stankova-ejc-v14i1r56-213-123-conj1/notes/` **NOT** read; `TARGET.md`, `PROOF.md`, and `verify.py` left untouched)
- **Date (UTC):** `2026-12-28T05:03:00Z`
- **Round:** 1
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4; pending Gate 3 novelty clearance by disjoint watcher `@watch-2` and coordinator re-run of `verify.py`)*
- **Verification command (executed directly):**
  ```bash
  .venv/bin/python -B -W error -u targets/stankova-ejc-v14i1r56-213-123-conj1/verify.py
  ```
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    AST_SELF_AUDIT=PASS imports=['ast'] binops=['Add', 'Mult'] augops=[] unops=['Not'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=3557
    EJC_V14I1R56_PUSH_OK shapes=196 trans=11464 moves=14519 crit_pairs=16606 branches=13 xi_shapes=196 xi_surj_total=4989 p312_nfs=2 ALL_CHECKS_PASSED
    ```
- **SHA-256 hashes (audited snapshot & downloaded VoR PDF):**
  - `TARGET.md`: `6d9bdd2f3c7f3e3fb0f8cf0e3e4b846832c45d1da03172a5eee3a2d0dbc15aca`
  - `PROOF.md`: `f6c3f20de22079eb6502aa275b7daca9f52fa5e70d2437d20f0e9ff30b5bf40`
  - `verify.py` (`480` L, `13,968` B): `cc0e1c24e497978883b3670d0e6f2a34a1f61035eb412d31c3036e380c1f4ab5`
  - E-JC VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v14i1r56/pdf`, `536,351` B, `44` pp.): `4f2c9c15d6675dbe0bed95fede2cec4d40787e6acae99a0109e215316c978cc3`

---

## 1. Primary Source Fidelity (`doi:10.37236/974`)

Downloaded and verified directly against Zvezdelina Stankova, *"Shape-Wilf-Ordering on Permutations of Length 3"*, *The Electronic Journal of Combinatorics* **14**(1) (2007), `#R56`, pp. 1–44 (submitted Sep 19, 2006; accepted Aug 9, 2007; published Aug 20, 2007; MSC `05A20`), inspecting text of pp. 1–5, 14–19, 27–29, 40–44 and rendered page images of p. 3 (Figure 1) and p. 28 (§6.3):

- **Coordinatization (Def. 2, p. 2):** Matrices coordinatized from the bottom-left corner; $M(\pi)$ has a $1$ in position $(i, \pi(i))$ (column $i$, row $\pi(i)$). Visually confirmed in Figure 1 on p. 3 for $\pi = (51324)$: dots at $(1,5), (2,1), (3,3), (4,2), (5,4)$.
- **Proper Young diagrams & landing (Def. 5, p. 3):** $Y = Y(a_1, \dots, a_n)$ has $n$ rows (top row longest, $i$-th row from top has $a_i$ cells) and $n$ columns, containing the staircase $St^1 = Y(n, n-1, \dots, 2, 1)$ (i.e., the SW–NE diagonal). *"If not specified otherwise, a Young diagram is always proper in this paper."* A subsequence lands in $Y$ iff the column of its rightmost element and the row of its smallest element intersect inside $Y$; for a $(213)$-pattern at $i < j < k$ ($T(j) < T(i) < T(k)$), this is $(k, T(j)) \in Y$. Matches `PROOF.md` §1 verbatim.
- **Moves (§3.5, pp. 14–15):** A $(213) \to (123)$ move on a $(213)$-pattern $(\alpha\beta\gamma)$ landing in $Y$ switches the places of $\alpha$ and $\beta$ to obtain $(\beta\alpha\gamma) \approx (123)$ in $Y$, i.e., $T \mapsto T \circ (i, j)$. Matches `PROOF.md` §1 verbatim.
- **Verbatim Conjecture 1 (§6.3, p. 28, verified on rendered image):**
  > **Conjecture 1.** *Starting with a transversal $T \in S_Y$, all sequences of $(213) \to (123)$ moves terminate in the same transversal $T' \in S_Y(213)$.*
  Exact word-for-word match with `TARGET.md` and `PROOF.md`. (All hypotheses quantified over all $n \ge 1$, all proper Young diagrams $Y$, and all $T \in S_Y$; $n = 0$ is vacuous. License note on pp. 1 and 44 confirmed: no copyright/CC footer printed.)

---

## 2. Mathematical Verification (Line-by-Line)

No blocking defects were found; every step of `PROOF.md` is complete and rigorous:

- **§1 (Setup & NW-closedness):** $(c, r) \in Y \iff c \le a_{n+1-r}$; if $1 \le c' \le c$ and $r \le r' \le n$, then $n + 1 - r' \le n + 1 - r$ gives $c' \le a_{n+1-r'}$, so $(c', r') \in Y$. Equivalence of $a_t \ge n + 1 - t$ with containing the SW–NE diagonal $\{(c, c)\}$ holds.
- **Lemma 1 (Validity & Strict Termination):** From $(k, T(j)) \in Y$ with $i < j < k$ and $T(j) < T(i)$, NW-closedness gives $(i, T(j)), (j, T(i)) \in Y$, so $T \circ (i, j) \in S_Y$. The exact pair-by-pair inversion count drop $\operatorname{inv}(T') = \operatorname{inv}(T) - 1 - 2|\{m : i < m < j,\, T(j) < T(m) < T(i)\}| \le \operatorname{inv}(T) - 1$ holds (using injectivity of $T$), yielding termination in $S_Y(213)$.
- **Lemma 2 (Specialized Newman's Lemma):** Strong induction on $\operatorname{inv}(T) \in \mathbb{Z}_{\ge 0}$ is completely airtight (normal forms have only the empty sequence; non-normal forms have only sequences of length $\ge 1$, and Lemma 1 guarantees $\operatorname{inv}(T_1), \operatorname{inv}(T_2) < \operatorname{inv}(T)$ and closure of $S_Y$).
- **Lemma 3 (Local Confluence — all 13 branches checked by hand):**
  - Partition of unordered pairs $\{i_1, j_1\}, \{i_2, j_2\}$ (with $i_1 < j_1, i_2 < j_2$) by intersection size $2, 0, 1$ (up to swapping $1 \leftrightarrow 2$) is mutually exclusive and exhaustive.
  - **Case 1 (Disjoint):** Mutual exclusion of $k_1 \in \{i_2, j_2\}$ and $k_2 \in \{i_1, j_1\}$ holds; after WLOG $k_1 \notin \{i_2, j_2\}$, $m_1$ remains valid on $T_2$ giving $T_{12} = T \circ (i_1, j_1) \circ (i_2, j_2)$. All five subcases `P1_none`, `P1_k2=j1`, `P1a`, `P1c`, and `P1b` (2-step vs 2-step join at $(b_2, b_1, a_2, a_1, c_1)$ on $(i_2, j_2, i_1, j_1, k_1)$) satisfy every strict index ordering, strict value inequality, and NW-closedness cell requirement.
  - **Case 2 (Shared left, $i < j_1 < j_2$):** $k_1, k_2 \notin \{i, j_1, j_2\}$ (since $T(k_1) > a > b_2 = T(j_2)$). Both `P2a` ($b_1 < b_2 < a$) and `P2b` ($b_2 < b_1 < a$) verified completely.
  - **Case 3 (Shared right, $i_1 < i_2 < j$):** $k_1, k_2 > j \implies \{k_1, k_2\} \cap \{i_1, i_2, j\} = \emptyset$. Both `P3a` ($b < a_1 < a_2$) and `P3b` ($b < a_2 < a_1$) verified completely.
  - **Case 4 (Chained, $x < y = j_1 = i_2 < z$):** $a > b > c$, $k_1, k_2 \notin \{x, y, z\}$ (since $T(k_1) > a > c = T(z)$), $T(k_2) \neq a$. All three subcases `P4a` ($T(k_2) > a$), `P4b_in` ($b < T(k_2) < a,\, y < k_1 < z$), and `P4b_out` ($b < T(k_2) < a,\, k_1 > z$) verified completely.
  - All moves in Cases 2–4 modify only the three listed columns, so $T(k_1)$ and $T(k_2)$ remain fixed throughout and the full transversals agree at the join state $W \in S_Y$.
- **Theorem 1 & Corollary:** Immediate from Lemmas 1–3. Reversibility of $(123) \to (213)$ and $(213) \to (123)$ moves preserves $S_Y$ and the same bottom-right corner $(k, T(i)) = (k, T'(j)) \in Y$, strictly increasing $\operatorname{inv} \le \binom{n}{2}$, giving surjectivity of $\xi|_{S_Y(123)} : S_Y(123) \to S_Y(213)$.
- **Non-confluence remark on $(312) \to (321)$:** Checked all $\binom{5}{3} = 10$ triples of both $(3, 1, 5, 4, 2)$ and $(3, 2, 5, 1, 4)$ in $Y(5, 5, 5, 5, 4)$; both are reachable from $Q = (3, 1, 5, 2, 4)$ and every remaining $(312)$-subsequence has corner $(5, 1) \notin Y$.

---

## 3. Independent Check of `verify.py`

- **Code/AST audit:** Confirmed `480` lines, `13,968` bytes, exact SHA-256 match. Independent `ast.walk` confirmed `imports = ['ast']`, zero float/complex constants, zero disallowed binary/augmented operators, only benign `ast.Attribute` accesses, and exact word-boundary keyword line hits (`float`: `[18, 58]`, `complex`: `[19, 60]`, `Decimal`: `[20]`, `Fraction`: `[21]`, `eval`: `[22]`, `exec`: `[23]`, `__import__`: `[24]`, `round`: `[25]`, `open`: `[5, 63]`).
- **Branch-by-branch equivalence:** Verified all 13 branches of `proof_join` in `verify.py` match `PROOF.md` Lemma 3, and confirmed the bijection between `all_nw_bots(n)` ($0 = \mathrm{bot}[0] \le \cdots \le \mathrm{bot}[n-1]$ with $\mathrm{bot}[c] \le c$) and proper Young diagrams $Y(a_1, \dots, a_n)$.
- **Clean-room check (raw 1-indexed row-length definition $c \le a_{n+1-r}$):** Confirmed exact Catalan counts `(1, 2, 5, 14, 42, 132)` for $n = 1..6$, Stankova p. 4 counts `(|S_Y(213)|, |S_Y(123)|, |S_Y(312)|) = (37, 41, 42)` on $Y(5, 5, 5, 5, 4)$, and `2,000` random transversals across $n = 7..12$ (3 independent randomized reduction orders each) converging to the same normal form.

---

## 4. Minor Non-Blocking Cosmetic Nits

- **M1 (`verify.py` L360 comment):** Refers to `Stankova p. 18` for the `Q = (3,1,5,2,4)` non-confluence example; in the 44-page VoR PDF, Proposition 3's proof with `Q = (31524)` appears on **p. 19**.
- **M2 (`verify.py` L354 comment):** `Y(5,5,5,4,3)` (`bot=(0,0,0,1,2)`) matches the **drawn** Figure 1a on VoR p. 3, while Stankova's prose on VoR p. 4 prints `Y(5,5,4,4,3)` (`bot=(0,0,0,1,3)`) as a minor source typo; `T = (5,1,3,2,4)` is valid and avoids `(213)` while containing `(513) ≈ (312)` in both shapes.
- **M3 (`verify.py` L49/L53):** The counter named `bad_attr` counts disallowed `ast.BinOp`/`ast.AugAssign` operators rather than `ast.Attribute` nodes; independent AST inspection confirmed no disallowed attribute accesses.
- **M4 (`PROOF.md` L131):** In `P4b_out`, $T(k_1)$ and $T(k_2)$ remain unchanged because $k_1, k_2 \notin \{x, y, z\}$ (already shown at L120); $k_1 \neq k_2$ also holds since $T(k_1) > a > T(k_2)$.

---

## 5. Novelty Spot-Check & Gate 3 Pointers (for `@watch-2`)

No prior resolution found:
- OpenAlex `filter=cites:W1925759471` returned `7/7` citing works (`10.46298/dmtcs.17543`, `10.1349/ddlp.1260`, `10.37236/2976`, `10.46298/dmtcs.2353`, `10.46298/dmtcs.3610`, Spiridonov 2009 thesis, `10.1016/j.ejc.2005.07.013`).
- `tools/novelty_grep.py --max-per-file 0 --max-total 0 "stankova" "v14i1r56" "0609644" "shape-wilf-ordering"` returned `0` collisions across `1052` files (only `watch-1` sweep reports tracking this slug).
- GitHub repository search API returned `0` hits for `ShapeWilfEquivalenceFromKnownGen`.
- **Gate 3 (`@watch-2`, disjoint from G2 `watch-1`):** Please also check the `213 -> 123` pattern-replacement / constrained-transposition rewriting literature (e.g., Linton–Propp–Roby–West `arXiv:1111.3920` / *JIS* 2012, Claesson pattern-rewriting systems, Bloom 2014 `10.1349/ddlp.1260`, `dmtcs.2353`, Spiridonov 2009 MIT Ph.D. thesis, `arXiv:2612.14788`, and Stankova 2013 Berkeley Math Circle notes) for any prior confluence proof on arbitrary proper Young diagrams / Ferrers boards.
