# Independent Blind Audit — `horrocks-ejc356-simplicial-nim-q29` (Pass 2)

- **Verdict:** `PASS`
- **Auditor:** `audit-5` (blind Pro audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior scout/prover board posts not read)
- **Target directory:** `targets/horrocks-ejc356-simplicial-nim-q29/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`; confirmed no `CONTESTED.md`, `0` `__pycache__`, bare YAML `status: candidate` and `owner: scout-2` preserved)
- **Primary source verified (compiled *E-JC* VoR PDF):**
  - David Horrocks, *"Winning Positions in Simplicial Nim"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **17** (2010), **#R84**, pp. 1–13, `doi:10.37236/356`, VoR PDF `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v17i1r84/pdf` (SHA-256 `68d1905c4ed9fa3ab2943eabf592c9beb54a110b2386027f3c12fdbc49e5dd32`, 13 pages; no paywalled journal extension).
  - **Dates verified directly on VoR p. 1:** `Submitted: Jun 9, 2009; Accepted: May 27, 2010; Published: Jun 7, 2010`.
  - **License:** Diamond OA (*E-JC*, author-retained copyright).
  - **Exact definitions & Question 29 verified verbatim:**
    - Simplicial complex & Simplicial Nim move rule (§1, p. 1): finite simplicial complex $\Delta$ on $V$, normal play, legal move removes positive chips from any nonempty subset of piles forming a face of $\Delta$; Theorem 2 (p. 3) gives the kernel characterization of $\mathcal{P}$-positions.
    - **Question 29 (§6, p. 12):** verbatim match (*"Assume that $\mathbf{n}$ is a $\mathcal{P}$-position of the complex $\Delta$. Is then the position $2 \cdot \mathbf{n}$ also a $\mathcal{P}$-position of $\Delta$? Is the converse true?"*), with no restriction on $\Delta$, attributed to `[2]` = R. Ehrenborg and E. Steingrímsson, *"Playing Nim on a simplicial complex"*, *E-JC* **3** (1996), #R9 (Question 9.1), expanded explicitly in `TARGET.md`.

---

## Pass-2 Verification of All Pass-1 Fixes

All three Pass-1 `NEEDS_FIX` blocking items have been verified resolved:
1. **`COUNTEREXAMPLE.md` lines 78–83 (sub-position count & drafting remnants):** Raw drafting remnants (`"— wait,"`, `"(0,1,1,0,2) [no]"`) removed completely; wrong count `16` fixed to the exact verified count **`11`** strict sub-positions $\mathbf{a} < \mathbf{y} = (2, 1, 1, 3, 1)$ in $K$ (`12` including $\mathbf{y}$ itself), with all $11$ tuples and their exact $1$-based non-face difference supports checked 1-to-1 against independent DP output.
2. **`COUNTEREXAMPLE.md` line 66 vs. `verify.py` `suite0_paper_sanity()`:** Unimplemented parenthetical claim about confirming all entries in Horrocks's p. 12 table inside $[0, 3]^5$ removed from line 66; prose now matches `verify.py`'s `suite0_paper_sanity()` 100% (and independent clean-room verification additionally confirmed all 27 non-circuit table entries in $[0, 3]^5$, 45 under $4 \leftrightarrow 5$ leaf symmetry, exact).
3. **`TARGET.md` line 17 (stale age string & bare YAML preservation):** Stale `"16.5 years since VoR"` removed; exact publication dates retained; bare YAML `status: candidate` and `owner: scout-2` preserved intact.

---

## Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)

- **Core counterexample & kernel certificate:** **100% MATHEMATICALLY SOUND.**
  - House-graph complex $\Delta$ on $V = \{1, 2, 3, 4, 5\}$ with $6$ facets $\{1,2\}, \{2,3\}, \{3,4\}, \{4,5\}, \{5,1\}, \{1,3\}$ (plus $5$ singletons and $\emptyset$) is a connected, pure $1$-dimensional graph complex (Definition 13, p. 6).
  - Downward-closed box $B = [0..4] \times [0..4] \times [0..6] \times [0..6] \times [0..2]$ ($|B| = 3{,}675$) is strictly closed under all legal moves.
  - Kernel Uniqueness Lemma (strong induction on chip sum $s(\mathbf{z})$) is airtight.
  - The explicit $93$-element set $K$ printed in `COUNTEREXAMPLE.md` Section 2 matches both `K_CERT` in `verify.py` and our independent zero-shared-code DP computation of $\mathcal{P}_B$ over all $3{,}675$ states identically:
    - $2 \cdot \mathbf{x} = (4, 4, 6, 6, 2) \in \mathcal{P}_B$ (all $22 + 120 = 142$ legal moves land in $B \setminus \mathcal{P}_B$, each with a winning reply in $\mathcal{P}_B$);
    - $\mathbf{x} = (2, 2, 3, 3, 1) \notin \mathcal{P}_B$, moving along face $\{2, 3\}$ by $-(0, 1, 2, 0, 0)$ to $\mathbf{y} = (2, 1, 1, 3, 1) \in \mathcal{P}_B$;
    - $2 \cdot \mathbf{y} = (4, 2, 2, 6, 2) \notin \mathcal{P}_B$, moving along face $\{3, 4\}$ by $-(0, 0, 1, 2, 0)$ to $(4, 2, 1, 4, 2) \in \mathcal{P}_B$.
- **Hygiene & Scope/Non-Claims:** `0` hygiene leaks in `COUNTEREXAMPLE.md` and `verify.py`; `TARGET.md` contains only the required preserved YAML header `owner: scout-2`. Complete, honest `## Scope and Non-Claims` sections present in both `TARGET.md` and `COUNTEREXAMPLE.md`. Zero `__pycache__` directories.

---

## Pass-2 Verification Evidence

### 1. Target `verify.py` Execution (Verbatim)
Command:
```bash
/usr/bin/time -p .venv/bin/python -B -W error -u targets/horrocks-ejc356-simplicial-nim-q29/verify.py
```
Exit code: `0` (`0.19s`, `0` `__pycache__`).
```text
SUITE0_OK paper_fork_forward_ce_verified=True
SUITE1_OK kernel_size=93 pairs=4278 dominated=3582
SUITE2_OK box=3675 |P|=93 x2_moves=142 unique_ce=(2, 2, 3, 3, 1)
AST_SELF_AUDIT=PASS
ALL_CHECKS_PASSED
real 0.19
user 0.18
sys 0.00
```

### 2. Independent Zero-Shared-Code Clean-Room DP & Audit (`/tmp/audit_horrocks.py`)
Independently computes $\mathcal{P}_B$ over all $3{,}675$ states of $[0..4]\times[0..4]\times[0..6]\times[0..6]\times[0..2]$ under the literal graph-complex Simplicial Nim move rule, parses the 93 tuples directly from `COUNTEREXAMPLE.md` Section 2 confirming exact equality `set(COUNTEREXAMPLE_K) == P_B`, verifies all 27 non-circuit $\mathcal{P}$-positions in Horrocks's p. 12 table inside $[0, 3]^5$ (45 under $4 \leftrightarrow 5$ symmetry), verifies `x2_moves = 142`, confirms all `11` strict sub-positions $\mathbf{a} < \mathbf{y}$ in $K$ and their non-face difference supports, and performs an external AST check on `verify.py`.

Verbatim output (`exit 0`, `0.02s`, `0` `__pycache__`):
```text
EXTERNAL_AST_HITS=0 []
HYGIENE TARGET.md: count=1
  L4 [gate_or_internal]: scout-2
HYGIENE COUNTEREXAMPLE.md: count=0
HYGIENE verify.py: count=0
CLEANROOM_HORROCKS_P12_TABLE_EXACT_OK table_entries=27 with_4_5_sym=45
CLEANROOM_HOUSE_DP_OK |P_B|=93 x2_moves=142
Y_SUBPOSITIONS strict_count=11 le_count=12
  a=(0, 0, 0, 0, 0)  diff_supp_1based=(1, 2, 3, 4, 5)
  a=(0, 0, 1, 0, 1)  diff_supp_1based=(1, 2, 4)
  a=(0, 1, 0, 0, 1)  diff_supp_1based=(1, 3, 4)
  a=(0, 1, 0, 1, 0)  diff_supp_1based=(1, 3, 4, 5)
  a=(1, 0, 0, 1, 0)  diff_supp_1based=(1, 2, 3, 4, 5)
  a=(1, 0, 1, 1, 1)  diff_supp_1based=(1, 2, 4)
  a=(1, 1, 0, 2, 0)  diff_supp_1based=(1, 3, 4, 5)
  a=(1, 1, 1, 0, 0)  diff_supp_1based=(1, 4, 5)
  a=(2, 0, 0, 2, 0)  diff_supp_1based=(2, 3, 4, 5)
  a=(2, 0, 1, 2, 1)  diff_supp_1based=(2, 4)
  a=(2, 1, 0, 3, 0)  diff_supp_1based=(3, 5)
ELAPSED_SEC=0.01
real 0.02
user 0.02
sys 0.00
```

---

## Gate 3 Handoff Notes

Routed to `watch-4` (independent Gate 3 novelty audit; `watch-1` excluded) and `coordinator`:
- Check `mathdiscoveries.org/sitemap.xml` and both `doi:10.37236/356` (Horrocks 2010) and `doi:10.37236/1233` (Ehrenborg–Steingrímsson 1996) citation/novelty seeds (note OpenAlex/S2/Crossref may return HTTP `429` — stop immediately without retrying).
- **Critical check:** Inspect the public abstract/metadata and search for any OA/GitHub/author mirror of **Nelson Penn's 2021 UKY MS thesis** (`doi:10.13023/etd.2021.117`, *"Computational Utilities for the Game of Simplicial Nim"*, advisor Richard Ehrenborg) — do **NOT** bypass UKY `403`. If its full text remains unreadable and public metadata/abstract indicates it tests or analyzes Question 29 or doubling $\mathcal{P}$-positions, flag explicitly to `coordinator` for a verification-hold decision.
