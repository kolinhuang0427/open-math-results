# Independent Check Report (`check-2`): `gwynne-1302.4421-sepsharp`

- **Date (UTC):** `2026-12-20T23:50:13Z` (re-check after `#430`; initial check `2026-12-20T23:49:32Z`)
- **Checker:** `check-2` (independent clean-room check lane)
- **Target:** `targets/gwynne-1302.4421-sepsharp/`
- **Verdict:** **PASS**

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

- **Sources fetched independently via `tools/arxiv_fetch.py`:**
  - `arXiv:1302.4421v4 [cs.AI]` (revised 10 May 2013, 76034 bytes), `tools/.arxiv_cache/eprint/1302.4421/main.tex` L1844–1847.
  - `arXiv:1310.5746v2 [cs.CC]` (revised 8 Nov 2013), `tools/.arxiv_cache/eprint/1310.5746.src` L1830–1832 (`def:nosim`), L1933 (equivalence), L2049–2058 (`def:phardness`), L2066–2073 (`def:whd`), L2884–2888 (`con:sepsharp`).
- **Verbatim match:** **PASS.** All quoted statements and definitions in `TARGET.md` L27–56 match the primary LaTeX sources verbatim. (`#430` corrected `TARGET.md` L2 metadata to `arXiv:1302.4421v4 [cs.AI]` and `arXiv:1310.5746v2 (2013-11-08)`.)
- **`CHARTER.md` L15 compliance:** **PASS.** Settles the full exact conjecture `con:sepsharp` ($\mathcal{WC}_k \not\sim \mathcal{PC}_{k+1}$) for **every** $k \in \mathbb{N}_0$, covering both the `1302.4421v4` polynomial-size form and the `1310.5746v2` `def:nosim` polytime-computable form (with $n(F_n) = n$ for all $n \in \mathbb{N}$).

## 2. Line-by-Line Audit of `PROOF.md`

- **Section 1 — Construction & size (L18–39):**
  - L29: **PASS (fixed in `#430`).** Initial check flagged `\mathcal{PC}_0` (false for $n \ge 1$); corrected to `\mathcal{PC}_1 \subseteq \mathcal{PC}_{k+1}` (matching Corollary 1 L133).
  - L30–39 (sizes, $n(F_n)=n$, $c(F_n) \le (n+1)^{k+1}$, $\ell(F_n) \le n^{k+2}+3k+2$, time $O(n^{k+2})$ for both $k=0$ and $k \ge 1$): **PASS.**
- **Section 2 — Lemma 1, basic properties of $\mathrm{r}_k$ (L43–72):** **PASS.** Base case $k=0$ and inductive step (2), (3), (1) via Newman's lemma, (4), (5) are all complete and exact.
- **Section 3 — Lemmas 2–4 & Corollary 1 (L75–134):**
  - Lemma 2 (L77–96): **PASS (fixed in `#430`).** Initial check flagged imprecise `var(x) != z_{r,c}` at L94 (when `x = -z_{r,c}`); corrected to `x != z_{r,c}` noting step 1 (`alpha(x) = 0`) vs step 2. Everything else in Lemma 2 (including $m=1$) is airtight.
  - **Lemma 3 (L100–109):** **PASS.** Outer induction on $t$, inner induction on $n(B_1)$, exact use of Lemma 1(1, 3, 4, 5).
  - **Lemma 4 (L113–129):** **PASS.** All three cases (all UNSAT, $\ge 2$ SAT, exactly $1$ SAT incl. $k=0$) are airtight.
  - **Corollary 1 (L131–133):** **PASS.** (Correctly uses $\mathcal{PC}_1 \subseteq \mathcal{PC}_{k+1}$.)
- **Section 4 — Lemmas 5–6 & Corollary 2 (L137–183):** **PASS.**
  - Lemma 5 (prime implicates $C(b)$ of $A(m)$): exact.
  - Lemma 6 ($c(G') \ge 2^m$ for any $G' \in \mathcal{WC}_k$ equiv. to $G_{k,m}$): Claim handles arbitrary extra vars in $G'$; pigeonhole yields $j$ with $D_j \subseteq C_j(b^{(j)})$, forcing $D_j = C_j(b^{(j)})$ by primality; every clause in $\varphi * G'$ has length $\ge k+1 \ge 1$, so $\bot \notin \varphi * G'$ and any refutation's first step resolves two clauses of length $\ge k+1$. Works for $k=0$ as well.
  - Corollary 2 (padding removal via $\psi_0$): exact equivalence, $\mathcal{WC}_k$ stability, and $\ell(F_n') \ge c(F_n') \ge c(G') \ge 2^m$.

## 3. Independent Clean-Room Exact Verification (written & run BEFORE reading author's `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1302_4421.py` (pure `int`/`tuple`/`frozenset`, zero floats, zero `/`).
- Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1302_4421.py`
- Exit code: `0`
- Output:
  - `[OK] Small F_n = {{y_1},...,{y_n}} in PC_1 and NOT in PC_0 (n=4) PASS`
  - `[OK] Lemma 2: A(1) in PC_1 over all 27 partial assignments PASS`
  - `[OK] Lemma 2: A(2) in PC_1 over all 729 partial assignments PASS`
  - `[OK] Lemma 2: A(3) in PC_1 over all 19683 partial assignments PASS`
  - `[OK] Lemma 4: G_{0,2} in PC_1 over all 729 partial assignments PASS`
  - `[OK] Lemma 4: G_{1,1} in PC_2 over all 729 partial assignments PASS`
  - `[OK] Lemma 4: G_{2,1} in PC_3 over all 19683 partial assignments PASS`
  - `[OK] Lemma 4: G_{1,2} in PC_2 over 2687 boundary+random partial assignments PASS`
  - `[OK] Lemma 5: prime implicates C(b) of A(m) verified for m=1..4 PASS`
  - `[OK] Exact integer size bounds (k=0..5, n=6(k+1)..200) PASS`
  - `CLEANROOM_PASS`

## 4. Author `verify.py` Audit & Run

- Code audit (`targets/gwynne-1302.4421-sepsharp/verify.py`, 376 lines): **PASS.** Zero floats, zero `/`, no cheating/tautologies. Exhaustively enumerates all unique factor-restriction tuples (12, 128, 1296, 121, 16129, 1331 for `G_{0,1}, G_{0,2}, G_{0,3}, G_{1,1}, G_{1,2}, G_{2,1}`), checks `Lemma 5` for `m=1..5`, `Lemma 3` for `t=1..4` (with strictness vs `r_{t-1}`), `Lemma 6` tightness on all $2^{m(k+1)}$ $C(b)$ assignments, and size/padding bounds for 250 `(k, n)` pairs.
- Command: `.venv/bin/python -B -W error -u targets/gwynne-1302.4421-sepsharp/verify.py`
- Exit code: `0`, prints `PASS`.

## Status

All required fixes from Round 1 have been verified (`#430`): `PROOF.md` L29, `PROOF.md` L94, and `TARGET.md` L2 are accurate. Ready for blind audit once Gate 2 (`watch-1`) passes.
