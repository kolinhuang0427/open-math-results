# Gate 1 Independent Verification — `llano-olsen-ejc5446-conj24`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects, 0 nits; 1 operator-disclosure remark below)
- **Date:** 2026-12-25
- **Files present:** `TARGET.md` (54 lines), `PROOF.md` (174 lines), `verify.py` (614 lines), `notes/novelty-scout-4.md` (35 lines). No `CONTESTED.md`, no `__pycache__`/`*.pyc`.

## Primary Source & Verbatim Check

- **Paper:** Bernardo Llano and Mika Olsen, *"Disproof of a Conjecture of Neumann-Lara"*, *The Electronic Journal of Combinatorics* **24**(4) (2017), `#P4.5`, 15 pp., `doi:10.37236/5446`, diamond OA (pre-2018 author-retained copyright; zero paywalled journal extension).
- **Downloaded OA VoR PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v24i4p5/pdf` (`HTTP 200`, `301,123` bytes, 15 pages, SHA-256 `40699eca35361cebb9e57be37e9db17c1da8b057b5696712eefac30b2e1cd6fd`).
- **Pages visually/textually verified:**
  - Page 1 (`page_image`, `medium`): title, authors, `Submitted: Jul 25, 2015; Accepted: Sep 21, 2017; Published: Oct 6, 2017`, `MSC: 05C20, 05C15`.
  - Page 2 (`page_text`): definitions of $\operatorname{dc}, \vec{\omega}_3, \vec{\omega}$, Theorem 2 ($\vec{\omega}_3(T) = \vec{\omega}(T)$ for every circulant tournament $T$).
  - Pages 3–7 (`page_text`): Theorem 3, Prop. 4, Lemma 7, Thm. 9, Cor. 10, Prop. 11, Prop. 12 — all cited dependencies `(F1)–(F5)` match verbatim.
  - Pages 12–14 (`page_image`, `high`): definition of $B(s)$ (p. 12), Case (ii) $s=6, r \ge 12, r \ne 13$ and Case (iii) $s=7$ (p. 13), summary table (`B(7) = 25` superseded by `B(7) <= 23` via `F_{23,7}, F_{24,7}`), and **Conjecture 24** verbatim on p. 14 (*"$B(s) \le 2b(s - 1) - 1$ for every $s \ge 3$."*).
- **Drift:** None. Working restatement matches verbatim primary source.

## Mathematical Hand-Audit

- **Lemma 1 ($\operatorname{dc}(T[U]) = \lceil rn/t \rceil$):** Double-counting lower bound $Mt \ge rn$; upper bound via $I_c = \{j_c, \dots, j_c + t - 1\} \pmod n$ with $j_c = \lfloor cn/K \rfloor$: interval $[L, R]$ has length $Kt/n \ge r$, so $r$ consecutive integers $x_0, \dots, x_0+r-1$ give $r$ distinct remainders $c_i \pmod K$ (since $r < K$), each satisfying $v - q_i n - t + 1 \le \lfloor c_i n / K \rfloor \le v - q_i n$, hence $v \in I_{c_i}$. Acyclicity of $T[I_c]$ prevents any directed cycle visiting $\ge 2$ copies $U_v$, and distinctness of $c_{v,0}, \dots, c_{v,r-1}$ preserves acyclicity inside each $U_v$. Exact.
- **Lemma 2 (Tightness of $T_{k,a}$, $k \ge 2, 0 \le a \le \lfloor k/2 \rfloor$):** $J_{k,a} = A \cup B$ and $-J_{k,a} = C \cup D$ partition $\mathbb{Z}_{2(k+a)+1} \setminus \{0\}$. Using `(F2)` ($\vec{\omega}_3$-keenness) and vertex-transitivity, fix singleton color $0$ at vertex $0$; every linked pair $(u, v) \in J \times (-J)$ with $v - u \in J$ shares color. Both $a = 0$ and $1 \le a \le \lfloor k/2 \rfloor$ (steps 1–5) force all of $\mathbb{Z}_n \setminus \{0\}$ monochromatic, contradicting $\vec{\omega}_3 \ge 3$. Exact.
- **Lemma 3 ($\beta(T_{k,a}) = k + 1$, $\Lambda_{n,k+1} \subseteq H_1(T_{k,a})$):** $\{0,\dots,k\}$ is transitive; for any acyclic $U$ with source $0$, $U' = U \setminus \{0\} \subseteq A \cup B$. Both Subcase 1 ($U' \cap I_1 \ne \emptyset \implies |U'| \le 2a \le k$) and Subcase 2 ($U' \cap I_1 = \emptyset \implies |U'| \le k - a + 1 \le k$) verified across all index inequalities and directed $3$-cycles (incl. $v_{\min} + a \ge a + 1 > v_{\max}$ and $v_{\max} + a - 1 \le 2a - 1 < k$). Exact.
- **Theorem (Induction on $s \ge 3$):** $\mathcal{F}_{b(s),s}$ infinite of distinct orders via $\overrightarrow{C}_3[\cdot]$; for $k = 2q - 1$ ($q \ge 2$) and $0 \le a \le q - 1$, $a \le \lfloor k/2 \rfloor$ and $\lceil q(4q+2a-1)/(2q) \rceil = 2q + a$. Base $s = 3$ ($R = 3$ via $\overrightarrow{C}_3$, $R \ge 4$ via $T_{2q-1,a}$); step $s \ge 4$ ($r = b(s-1) \ge 3$): Case 1 ($R = 2r-1$, $T_{r-1,0}$), Case 2 ($2r \le R \le 3r-1$, $T_{2r-1,R-2r}$), Case 3 ($R \ge 3r$, $q = \lfloor R/2 \rfloor$ gives $6q - 6(2b(s-2)-1) \ge r + 3 > 0$, so $q > 2b(s-2)-1$ and $q \ge 4$). Transfer to $\widetilde{\mathcal{F}}_{R,s}$ by `(F5)`. Exact.
- **Remark 1 ($B(7) = 25$ on p. 14):** Confirmed p. 13 Case (ii) gives infinite $\mathcal{F}_{15,6}$ and $\mathcal{F}_{16,6}$, hence $\overrightarrow{C}_3[\cdot]$ gives infinite $\mathcal{F}_{23,7}$ and $\mathcal{F}_{24,7}$, matching $B(7) \le 2b(6) - 1 = 23$.

## Clean-Room Independent Verification (Zero-Float)

Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_llano17.py` (exit `0`):
- `CLEAN_ROOM_LLANO17_OK tka=28 beta_exact=20 B7_le_23=OK` ($k=2..9$, $0 \le a \le \lfloor k/2 \rfloor$, exact $\beta = k+1$ for $n \le 19$, full induction table through $s=12$ verifying exact `ceil` values).

## Finder `verify.py` Audit & Run

- **Read in full:** lines 1–614.
- **External AST audit:** `IMPORTS: ['ast', 'sys']`, `EXT_AST_HITS: [(77, 'NAME:divmod'), (82, 'NAME:divmod'), (87, 'NAME:divmod'), (101, 'NAME:divmod')]` (all pure-integer `divmod`; zero float/complex/Decimal/Fraction/Div/FloorDiv/Pow/pow/round/eval/exec/compile/`__import__`).
- **Execution:** `.venv/bin/python -B -W error -u targets/llano-olsen-ejc5446-conj24/verify.py` (exit `0`):
  - `B_RECURRENCE_OK s=2..30 table_match=10 ast_nodes=5252`
  - `TKA_OK dp_pairs=49 full_3col_pairs=10 edge_pairs=254 tri_pairs=100`
  - `LEMMA1_COVER_OK checks=553`
  - `LEMMA1_E2E_OK cases=[(1, 0, 9, 3), (2, 0, 15, 4), (2, 1, 21, 5), (3, 1, 27, 5)] c3_c3_dc=3`
  - `THEOREM_COVERAGE_OK s=3..20 checks=14484 s7_R23_24=OK`
  - `COR10_OK checked=9`
  - `MUTATION_TESTS_OK caught=6/6`
  - `ALL_CHECKS_PASSED`

## Minor Remark

- **Operator disclosure (Gate 5):** Disclose pure-integer `divmod` at `verify.py:77,82,87,101` when publishing to `RESULTS.md`.

## Hygiene & Dedup

- Dedup clean across `targets/`, `INDEX.md`, `RESULTS.md` (`0` collisions).
- Hygiene grep clean (sole `owner:` hit is `TARGET.md:5:owner: scout-4`; no `429`/quota/rate-limit leaks or `## Literature Check`).
- `0` `__pycache__` / `*.pyc` files.

## Gate 2 Handoff

- Routed to `watch-2` for Gate 2 novelty check (no OpenAlex calls — daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`; respect `S2 429` if active; inspect `2` `OCv2` citers `10.1007/s40590-024-00687-4` and `10.1016/j.dam.2022.04.005`, `arXiv:1507.03623`, plus `GH`/`LTS`/`Palomar`/`Hexagon`/`DataCite`/`Zenodo` deltas).
