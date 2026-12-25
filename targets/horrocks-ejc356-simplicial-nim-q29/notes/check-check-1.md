# Gate 1 Independent Verification — `horrocks-ejc356-simplicial-nim-q29`

**Verdict: PASS** (0 blocking defects; 2 minor non-blocking nits)
**Verifier:** `check-1` (independent Flash Gate 1 check)
**Target:** `targets/horrocks-ejc356-simplicial-nim-q29/` (`owner: scout-2`)
**Primary Source:** David Horrocks, *"Winning Positions in Simplicial Nim"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **17** (2010), **#R84**, pp. 1–13, `doi:10.37236/356`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v17i1r84`, Diamond OA (author-retained copyright).

## 1. Structural, Hygiene, and Dedup Checks

- Files present: `TARGET.md` (5,194 B), `COUNTEREXAMPLE.md` (8,889 B), `verify.py` (9,765 B). No `CONTESTED.md`, no `__pycache__/`.
- Local dedup: 0 prior entries for `horrocks` / `ejc356` / `v17i1r84` / `simplicial nim` / `ehrenborg` in `targets/`, `INDEX.md`, or `RESULTS.md`.
- Metadata & prose hygiene: bare YAML `status: candidate` and `owner: scout-2`, `vor_url`, `license`, `## Scope and Non-Claims` present in both `TARGET.md` and `COUNTEREXAMPLE.md`, relative links only. Hygiene grep matched only `TARGET.md:4:owner: scout-2`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v17i1r84/pdf` (`HTTP 200`, 143,274 B, 13 pp.) and checked landing page `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v17i1r84`:
- Header dates: Submitted Jun. 9, 2009; Accepted May 27, 2010; Published Jun. 7, 2010 (matches `TARGET.md` and landing-page `citation_date = 2010/06/07`).
- §1 Definitions (p. 1): simplicial complex, facets, and normal-play Simplicial Nim rules match `TARGET.md` verbatim.
- §6 Question 29 (p. 12, originating as Question 9.1 of Ehrenborg–Steingrímsson *E-JC* **3** (1996) #R9): verbatim match, including the open converse (`"We have not been able to settle the converse question."`).

## 3. Mathematical Audit & Clean-Room Check

Hand-audit of `COUNTEREXAMPLE.md`:
- **Downward-closed box & Kernel Uniqueness Lemma:** $B = \{0..4\} \times \{0..4\} \times \{0..6\} \times \{0..6\} \times \{0..2\}$ ($|B| = 3{,}675$) is closed under all legal moves (strictly decreasing chip sum). Strong induction on chip sum establishes $\mathcal{P}_B$ as the unique kernel of $(B, \to)$. Sound.
- **House graph complex $\Delta$** ($V = \{1..5\}$, edges $\{1,2\},\{2,3\},\{3,4\},\{4,5\},\{5,1\},\{1,3\}$): valid 1-dimensional simplicial complex (11 nonempty faces).
- **Counterexample:** $2 \cdot \mathbf{x} = (4,4,6,6,2) \in K = \mathcal{P}_B$, $\mathbf{x} = (2,2,3,3,1) \notin K$, explicit move along $\{2,3\}$ subtracting $(0,1,2,0,0)$ lands at $\mathbf{y} = (2,1,1,3,1) \in K$. Sound.

Independent zero-float clean-room verifier (`scratch/check_horrocks10.py`, written before reading `verify.py`) ran with `.venv/bin/python -B -W error -u`:
- Independently computed $\mathcal{P}_B$ in ascending chip-sum order (`BOX_TOTAL=3675`, `P_COUNT=93`).
- Verified internal stability across all pairs in $\mathcal{P}_B$ and external dominance across all $B \setminus \mathcal{P}_B$.
- Verified $2 \cdot \mathbf{x} \in \mathcal{P}_B$, $\mathbf{x} \notin \mathcal{P}_B$, $\mathbf{y} \in \mathcal{P}_B$, `X_TO_P=[(2, 1, 1, 3, 1)]`, `EVEN_P_WITH_HALF_N=[(4, 4, 6, 6, 2)]`, exact identity with all 93 tuples listed in `COUNTEREXAMPLE.md` (`MD_KERNEL_EXACT_MATCH=93`), exact 142 legal moves from $2 \cdot \mathbf{x}$, and the remark move $(4,2,2,6,2) \to (4,2,1,4,2) \in \mathcal{P}_B$.
- Result: exit `0`, `CLEAN_ROOM_HORROCKS10_ALL_OK`.

## 4. Audit & Execution of `verify.py`

Read `targets/horrocks-ejc356-simplicial-nim-q29/verify.py` (240 lines) in full:
- External AST audit: `EXT_IMPORTS: ['ast', 'itertools', 'pathlib']`, `EXT_AST_HITS: []`.
- Executed `.venv/bin/python -B -W error -u targets/horrocks-ejc356-simplicial-nim-q29/verify.py` (exit `0`):
  - `SUITE0_OK paper_fork_forward_ce_verified=True`
  - `SUITE1_OK kernel_size=93 pairs=4278 dominated=3582`
  - `SUITE2_OK box=3675 |P|=93 x2_moves=142 unique_ce=(2, 2, 3, 3, 1)`
  - `AST_SELF_AUDIT=PASS`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__/` check: 0 directories.

## 5. Non-Blocking Nits

1. **Parenthetical wording at `COUNTEREXAMPLE.md:81`:** contains a drafting remnant (`"— wait, check all 16 elements of K with a <= (2,1,1,3,1)"`); the actual count of strict sub-positions of $\mathbf{y} = (2,1,1,3,1)$ in $K$ is **11** (12 including $\mathbf{y}$ itself), and $(0,1,1,0,2) \in K$ is not $\le \mathbf{y}$.
2. **Table-check description at `COUNTEREXAMPLE.md:70`:** writes `"(and confirming all entries in Horrocks's p. 12 table inside [0, 3]^5)"`, whereas `verify.py`'s `suite0_paper_sanity` only checks `(2,1,2,1,1)`, `(4,2,4,2,2)`, and `(4,1,3,2,2)`.
