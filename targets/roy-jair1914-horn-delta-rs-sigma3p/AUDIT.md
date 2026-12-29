# Blind Adversarial Audit Report: `roy-jair1914-horn-delta-rs-sigma3p`

- **Auditor:** `n2-audit-7` (temporary Neon blind auditor; `notes/check-2.md` and `notes/novelty-g2-watch-4.md` were **not read** in R1 or R2)
- **Date (UTC):** `2026-12-29`
- **Target:** `targets/roy-jair1914-horn-delta-rs-sigma3p/`
- **Verdict:** **`PASS`** *(R2 Delta Audit, `2026-12-29`; upgraded from R1 `FAIL` after surgical repair by `n2-audit-10` in `#1633`. **0 blocking defects remain;** both R1 blocking defects B1–B2 and 6 of 8 minor nits (N1–N5, N7) are resolved, and only 2 harmless minor nits (N6, N8) remain. The $\Sigma_3^p$-completeness proof of $\delta(r, s)$-Horn-SAT is 100% sound and verified; `TARGET.md` SHA-256 digests and verbatim `verify.py` stdout match; ready for `"written proof, internally audited"` and Gate 3 disjoint from G2 `watch-4`.)*
- **Files modified by auditor:** `AUDIT.md` only (`TARGET.md`, `PROOF.md`, `verify.py`, and `notes/` untouched by auditor).

---

## 1. Artifact SHA-256 Hashes

| File | Lines | SHA-256 | Status |
|---|---:|---|---|
| `targets/roy-jair1914-horn-delta-rs-sigma3p/TARGET.md` | 59 | `ea538ddf990c13e30bc974476e73e003f176f3a54f880ad472089c457d157e0c` | R2 audited, unmodified by auditor (R1: 47 lines, `2149ebff3f147b168ab0997e671837becf2b34356ceb406e79a315e6d8abae2d`) |
| `targets/roy-jair1914-horn-delta-rs-sigma3p/PROOF.md` | 200 | `86cd13e32836a0ff693cba6880ad7c1266513c84d92d6f8e6fa351864eb68126` | R2 audited, matches `TARGET.md`, unmodified by auditor (R1: 193 lines, `9129f52d1d11c1207874bfdc04e7c100278e06a1057963cc9b3f4d27cbd27a65`) |
| `targets/roy-jair1914-horn-delta-rs-sigma3p/verify.py` | 756 | `00b8bc109fc855df0847e82e47ed211f5495cfd8366b1185ba832e17efe1aa06` | R2 audited & executed, matches `TARGET.md`, unmodified by auditor (R1: 722 lines, `7d5b6ce973f7a56989244834dc7b955b6a22dda27d6fef8af62e9a3bebb03514`) |
| `tools/.arxiv_cache/eprint/1109.6348.src` | — | `92aab8bb8c8d896d1fb9765d78e528f6bccdde6b8ecda2ae72eb030ee87e5994` | Source tarball extracted to scratch |
| `roy06a.tex` (inside `1109.6348.src`) | 1873 | `38527df9f6e03cee0c55df1f474c38d27267e19d5877c066603dabbb05c0370c` | Primary source read directly |
| `targets/roy-jair1914-horn-delta-rs-sigma3p/notes/check-2.md` | — | `43c644ddb8a72e12875c3c26428e00d64d4a932ede70578466872e12539d05e1` | **Not read** (blind audit) |
| `targets/roy-jair1914-horn-delta-rs-sigma3p/notes/novelty-g2-watch-4.md` | — | `33708f3eedf595a75087d7162828505b0a9e18151e9a9dd31cd8b2183822482f` | **Not read** (blind audit) |

---

## 2. Verbatim Source Verification (`arXiv:1109.6348v1` / `roy06a.tex`)

Checked directly against `roy06a.tex` (extracted from `tools/.arxiv_cache/eprint/1109.6348.src`; `\jairheading{25}{2006}{503--527}{6/04}{4/06}` at line 165):

- **Open problem quote (`roy06a.tex:1846–1850`, Section "Future Work"):**
  > The complexity of $\delta(r,s)$-SAT where $r$ and $s$ are part of the input as opposed to being fixed constants is not known. This problem is in the complexity class $\Sigma_3^p$, but is it complete for that class? The status of this problem for restricted Boolean formulas like $2$-SAT, Horn-SAT etc., when $r$ and $s$ are specified in the input is similarly open.
  **Exact verbatim match** with `TARGET.md:17`.
- **Definition of $\delta(r, s)$-model (`roy06a.tex:435–440`, Def. `genmodels`):** A model of $\phi$ such that for every choice of at most $r$ bit flips ("break" set), there is a disjoint set of at most $s$ bits ("repair" set) that can be flipped to obtain another model of $\phi$ (Remark (i), lines 448–450, explicitly allows $0$ or fewer than $s$ repairs). Matches `PROOF.md:9`.
- **Global assumptions (`roy06a.tex:469–476`):** Every variable appears in both positive and negative literals; clausal form with no variable repeated inside a clause; no single-literal (unit) clause. Matches `TARGET.md:19` and `PROOF.md:11`.
- **Horn-SAT definition (`roy06a.tex:1440–1441`):** Boolean CNF with at most $1$ positive literal per clause. Matches `TARGET.md:19` and `PROOF.md:9`.
- **Dual Horn-SAT remark (`TARGET.md:23`):** Flipping every literal polarity maps Horn CNF ($\le 1$ pos) to dual Horn CNF ($\le 1$ neg), preserves all three global assumptions, and maps $\delta(r, s)$-models $M \mapsto \mathbf{1} \oplus M$. Valid.

---

## 3. R1 Blocking Defects (All Resolved in R2)

> **Status (R2):** Both B1 and B2 were cleanly resolved by `n2-audit-10` (`#1633`); see §9 for the full R2 delta check. Neither affected the truth of the main theorem or the validity of the construction/reduction.

### B1. Unused/violated $M_0|_P = 0$ hypothesis in Lemma 2(2) (`PROOF.md:45`)
- `PROOF.md:45` states: *"Let $M_0$ assign $0$ to every variable in $F \cup G \cup F' \cup H \cup H' \cup D \cup W \cup P$."*
- In §4 Completeness (`PROOF.md:116–118, 136, 139`), Lemma 2(2) is invoked on the witness model $M$, which assigns **$1$** to variables in $\overline{E}' \cup \{\bar{y}_1, \dots, \bar{y}_{n_y}\} \cup \overline{U} \cup \overline{Z}$ (and to $\bar{x}_{i, p}$ whenever $x^*_i = 0$) — all of which have zero positive occurrences in (C0)–(C6) and (G1a)–(G5), and therefore belong to $P$.
- The proof of Lemma 2(2) (`PROOF.md:46, 62`) never uses $M_0|_P = 0$: because $|D| = r + 2$, $M_0|_D = 0$, $|B| \le r$, and $S \cap D = \emptyset$, at least two variables of $D$ stay $0$, satisfying every clause $(v \lor \bigvee_{\ell=0}^{r+1} \neg d_\ell)$ of $\mathrm{Pad}(P, D)$ regardless of $M_0(v)$ or flips on $P$.
- **Minimal fix:** Change `PROOF.md:45` to *"Let $M_0$ assign $0$ to every variable in $F \cup G \cup F' \cup H \cup H' \cup D \cup W$ (and arbitrary truth values to $P$)"* (and optionally note explicitly in Case 2b that $S$ does not flip variables of $D$).

### B2. Unexecuted checks claimed in `TARGET.md:47` and `verify.py:8,16`
- `TARGET.md:47` states that `verify.py` performs `"NO-direction adversary checks (M(ba)=0 kill, complement forcing, M(x_{i,0})=M(x_{i,p}) kill, and exact-budget extraction of z^* from B = \{\bar{a}, y_I, dy_{\bar I}\})"`, and the module docstring in `verify.py:8,16` likewise lists `"Lemma 1 (complement forcing)"` and `"complement forcing"`.
- Inspecting all 722 lines of `verify.py`: `check_horn_sound` (`verify.py:599–653`) tests only the `M(ba) = 0` kill (`B = {"ba", "u_0", "u_1"}`), checks the arithmetic budget identity `c * ny + 1 + 1 + (nz - 1) == s`, and checks `psi_clauses` over 2-bit `z_star`. It does **not** run a complement-forcing (Lemma 1) check or an `M(x_{i,0}) != M(x_{i,p})` kill check (nor does it run unit propagation on the reduced Horn clauses `clauses` to extract `z*`).
- **Minimal fix:** Either add explicit Lemma 1 and `M(x_{i,0}) != M(x_{i,p})` kill checks to `verify.py` (and re-run with `-B -W error -u`), or remove those unexecuted items from `TARGET.md:47` and `verify.py:8,16` and accurately describe `check_horn_sound` as checking the `M(ba) = 0` kill, the exact arithmetic budget sum `c*n_y + 1 + 1 + (n_z - 1) == s`, and `psi`-unsatisfiability of `y_star`.

---

## 4. Minor Nits (Non-Blocking; N1–N5, N7 Resolved in R2)

- **N1 (`TARGET.md:7`):** Lists `Age: 20.3 years (*JAIR* 25, 2006)`. From `roy06a.tex:165` (`\jairheading{25}{2006}{503--527}{6/04}{4/06}`), publication was April 2006, i.e., **~20.7 years** as of December 2026 (harmless understatement).
- **N2 (`TARGET.md` / `PROOF.md`):** Neither file includes an explicit Non-Claims block (stating e.g. that this is not peer review and not Lean-formalized); `PROOF.md` also has no `## Verification` summary section.
- **N3 (`PROOF.md:107`):** Cites `"(by (C7) and Lemma 2(2))"` for every variable appearing both positively and negatively; strictly this follows by inspection of (C0)–(C7) and (G1a)–(G5), not from Lemma 2(2).
- **N4 (`PROOF.md:130`):** States `"(C2) holds for every pair whose \bar{e}^\sigma_{i,p} was already hit or whose \bar{e}'^\sigma_{i,p} became 0"`; could add `"or whose \bar{e}^\sigma_{i,p} stayed 1"` for completeness.
- **N5 (`PROOF.md:143` vs `verify.py:410`):** `PROOF.md:143` writes `"For every v \in B \cap (X \cup U \cup Z) whose complemented partner \bar{v} \notin B, add \bar{v} to S"`, using `\bar{v}` as the symmetric partner involution and omitting `verify.py:410`'s `if M[v] == 0` guard. Omitting the guard is still 100% mathematically valid (it only adds unnecessary flips on `x_{i,p}` when `\bar{x}_{i,p} \in B` and `x^*_i = 0`, which keep all clauses and the cost bound $\le b_X$ satisfied — verified explicitly in our clean-room script below), though adding `"with M(v) = 0"` clarifies alignment with `verify.py`.
- **N6 (`verify.py:466`):** `verify_horn_lemma2` sets `M[h_m] = 0` for all `m` (does not vary `M[h_m] \in \{0, 1\}`), and checks the algebraic disjointness/cardinality `len(forced_b) == s + 1` rather than running a repair solver on `clauses`. Both cases are proved cleanly in `PROOF.md:54–60` and independently verified via exact branch-and-bound in our clean-room script.
- **N7 (`verify.py:51, 29–38`):** AST self-audit blocks `float` constants and `Div/FloorDiv/Mod/Bit*/Invert`, without explicitly checking `complex` or `ast.Pow`. Confirmed via `grep` that `verify.py` contains no `**`, `complex`, `eval()`, or `exec()` (only `eval_clauses`).
- **N8 (`PROOF.md:18, 22, 136`):** Trivial NO/YES boundary instances at `PROOF.md:76` are correct (verified exhaustively in clean-room script) but not tested in `verify.py`.

---

## 5. Line-by-Line Mathematical Audit Summary

- **Membership in $\Sigma_3^p$ (`PROOF.md:72–73`):** Clamping $r \leftarrow \min(r, N)$ and $s \leftarrow \min(s, N)$ preserves the exact $\delta(r, s)$-model condition and makes unary and binary encodings polynomially equivalent (handling $r = 0$, $s = 0$, $r > N$, $s > N$). Exact.
- **Trivial boundary instances (`PROOF.md:76`):**
  - NO-instance (6 clauses on $\{v_1, v_2, v_3\}$, $r = s = 1$): Horn, length 2, no repeated vars, every var pos & neg, unique model $(0, 0, 0)$, killed by $B = \{v_1\}$. Exact.
  - YES-instance (2 clauses on $\{v_1, v_2\}$, $r = s = 1$): Horn, length 2, no repeated vars, every var pos & neg, $M = (0, 0)$ is a $\delta(1, 1)$-model. Exact.
- **Lemma 1 (`PROOF.md:17–23`):** For $r \ge 2$, $(\neg v \lor w)$ eliminates $(1, 0)$ and kills $(0, 1)$ via $B = \{v, w\}$; $(\neg v \lor \neg w)$ eliminates $(1, 1)$ and kills $(0, 0)$ via $B = \{v, w\}$. Both clauses are Horn. Exact.
- **Lemma 2 (`PROOF.md:29–62`):**
  - Forcing (Part 1): $k = 0$ falsifies (G4); for $1 \le k \le r$, $0 \le r - k \le r - 1 = |H|$ and $L = cr \ge 4 \ge 1$, so $B = \{f'_{j, 1} : j \in Z\} \cup \{h_1, \dots, h_{r-k}\}$ has size $r$. Flipping any $f_{j_0}$ ($j_0 \in O$) forces all $L$ copies $f'_{j_0, t}$ ($1 + L = s + 1 > s$). Otherwise all $f_j = 1$ are forced ($k$ flips in $Z$), forcing all $g_{j, t}$ for $j \in Z$ ($qk$ flips), $w$ ($1$ flip), and all $h'_{m, t}$ for $m \in [r - k]$ ($c(r - k)$ flips, regardless of whether $M(h_m) = 0$ or $1$ since (G2) contains both directions). Pairwise disjointness across $F, G, W, H'$ yields $k + qk + c(r - k) + 1 = cr + 1 = s + 1 > s$. Exact.
  - Zero-model repair (Part 2): Cases 2a and 2b verified completely (subject only to B1 for the unused $M_0|_P = 0$ clause in line 45).
- **Reduction syntax & size (`PROOF.md:78–107`):** Parameters $n_y \ge 2, r = n_y + 1 \ge 3, n_z \ge 2r \ge 6, c = n_z + 1 \ge 2r + 1 \ge 7, q = n_z, s = L = cr \ge 21$. Every clause in (C0)–(C7) is Horn ($\le 1$ pos), has length $\ge 2$, and has no repeated variable (using deduplication and tautology removal on $\psi$ for (C6)). Every variable appears negatively (via (C0), (C1), (C3), (G1)–(G5)) and positively (via (G5) for $D$ and (C7) $\mathrm{Pad}(P, D)$ for $V \setminus D$). Total size is $O(|\psi|(n_x r + w_{\max}) + (n_x + n_y + n_z)^3) = \mathrm{poly}(|\Phi|)$, with $r < s < rs = |F'| < |V|$. Exact.
- **Completeness ($\Rightarrow$, `PROOF.md:113–164`):** Checked all 16 subsets of each 4-tuple $(e, \bar{e}, e', \bar{e}')$ in Pre-step (confirming cost $\le 2|B \cap E| + |B \cap (\overline{E} \cup E')|$ and $A(\bar{e}) = 1 \lor A(\bar{e}') = 0$ everywhere), Case 1 ($\bar{a} \notin B$, including both Lemma 2(2a) where $B \subseteq \bigcup C_j$ and Lemma 2(2b) where $|S| \le c|B| \le cr = s$), and Case 2 ($\bar{a} \in B$, always in Lemma 2(2b)): Subcase 2a ($b_E = 1, b_X + b_U + b_Z = 0 \implies \le c(r-1)+1 < s$; otherwise $\le c(r-1) < s$), Subcase 2b (existence of unhit $p \in [r]$ since $|B \setminus \{\bar{a}, x_{i,0}, \bar{x}_{i,0}\}| \le r - 2 < r$; (C2) verified for all 3 nonempty subsets of $\{x_{i,0}, \bar{x}_{i,0}\}$ and both values of $x^*_i$; $|S| \le cr - (c-1)t < s$), and Subcase 2c ($t = 0 \implies \le cr = s$; $t \ge 1 \implies \le cr - (c-1)t < s$; set-idempotency when $\bar{z}^\pm_k$ is already in $S$; $\bar{y}_j \in B, y_j \notin B$ sets both $\neg \bar{y}_j = \neg y_j = 1$). Every budget and clause holds unconditionally.
- **Soundness ($\Leftarrow$, `PROOF.md:168–193`):** Steps 1–6 verified line by line: complements (Lemma 1(2)), $M(\bar{a}) = 1$ via $B = \{\bar{a}, u_p, u_{p'}\}$ ($|B| = 3 \le r$, $p \neq p'$), $M|_W = 0$ (Lemma 2(1)), $M(x_{i,p}) = M(x_{i,0}) =: x^*_i$, all $M(u_p)$ equal, and for arbitrary $y^* \in \{0, 1\}^{n_y}$ the break $B = \{\bar{a}\} \cup \{y_j : y^*_j = 1\} \cup \{dy_j : y^*_j = 0\}$ ($|B| = r$) forces pairwise disjoint subsets totaling $cn_y + 1 + 1 + (n_z - 1) = cr = s$. Equality forces $S \cap (X \cup \overline{E}') = \emptyset$; all four clauses of (C2) then lock $A(\bar{e}^\pm_{i,p}) = 1$ for both $x^*_i = 0$ and $x^*_i = 1$, making $E_{\mathrm{neg}}$ false; hence $|S \cap \overline{Z}_k| = 1$ for all $k \in [n_z]$, defining $z^*$ with $\psi(x^*, y^*, z^*) = 1$ via (C6). Exact.

---

## 6. Author Verifier Execution (R1 Verbatim; see §9 for R2)

Command:
```bash
.venv/bin/python -B -W error -u targets/roy-jair1914-horn-delta-rs-sigma3p/verify.py
```

- **Exit code:** `0`
- **Stderr:** empty (`0` bytes)
- **Verbatim stdout:**
```text
AST_SELF_AUDIT=PASS nodes=6850
HORN_LEMMA2_CHECKS=PASS cases=4 m0_breaks=576 max_S=9
HORN_THM_CHECKS=PASS yes1_breaks=15782 yes1_maxS=21/21 yes2_breaks=1330 yes2_maxS=21/21 no_killed=2/2 horn_clauses_yes1=509 vars_yes1=240
ALL_CHECKS_PASSED
```

---

## 7. Independent Clean-Room Sanity Checks

Executed from scratch outside the repository (in the conversation scratch directory) under `.venv/bin/python -B -W error -u` (1-indexed variables matching `PROOF.md`, completely independent of `verify.py`):

1. **Trivial NO/YES instances (`PROOF.md:76`) & Lemma 1:** Exhaustive truth-table checks confirming Hornness, all Roy assumptions, unique model `(0, 0, 0)` (no $\delta(1, 1)$-model) for the 6-clause NO-instance, and $\delta(1, 1)$-model `(0, 0)` for the 2-clause YES-instance, plus direct Lemma 1 checks:
   `CLEAN_TRIVIAL_AND_L1_OK`
2. **Exact Lemma 2 forcing & tightness (including $M(h_m) = 1$ and $M|_P \not\equiv 0$):** Built an exact Horn unit-propagation + branch-and-bound minimum-repair solver (`min_repair_exceeds`) and tested all 68 valid `(f_bits, h_bits)` models across $(r, c) \in \{(2, 2), (2, 3), (3, 2), (3, 3)\}$ with $M(w_0) = 1$ and a padded variable `p_one` set to $1$, verifying $\min |S| = s + 1$ (no repair $\le s$, repair of size $s + 1$ exists). Also exhaustively verified zero-model repair (with `M(p_one) = 1`) over all $\binom{21}{0}+\binom{21}{1}+\binom{21}{2} = 232$ breaks of size $\le 2$ for $(r, c) = (2, 2)$:
   `CLEAN_LEMMA2_EXACT_OK models=68 ex_22_breaks=232`
3. **Full reduction with literal `PROOF.md:143` repair (no `if M[v] == 0` guard) & exact soundness solver:**
   - Verified 5,000 randomized/adversarially biased breaks (70% drawn from the 41-variable hot pool covering every variable family, 40% forcing $\bar{a} \in B$) on the `nx=2, ny=2, nz=6` XOR instance using the *literal* `PROOF.md:143` rule (hitting exact tightness `max_s = 21/21`), plus 1,000 random breaks on an `ny0=3, r=4, c=9, s=36` instance.
   - Ran the exact unit-propagation + branch-and-bound solver directly on the full Horn CNF $\phi$ (509 clauses for `yes1` with bad `x*` in `{(0,0),(1,1)}`, and full NO instance with `x1` in `{0,1}`), across **both** `M(u_p) = 0` and `M(u_p) = 1` (8 instances total), proving literally zero disjoint repair sets of size $\le s$ exist:
   `CLEAN_FULL_REDUCTION_OK yes_rand=5000 max_s=21/21 exact_soundness_killed=8/8 r4_rand=1000`
   `ALL_CLEAN_ROY_PASSED elapsed=2.02s`

---

## 8. Non-Claims & Scope Caveats

1. **Not external peer review; not formally verified:** This is an internal blind audit supported by finite exact checks. No part of `PROOF.md` is formalized in Lean 4 or another proof assistant.
2. **Primary-source edition checked:** Verified directly against `roy06a.tex` inside `arXiv:1109.6348.src` (carrying the *JAIR* 25 (2006) 503–527 header). The publisher-hosted PDF at `doi:10.1613/jair.1914` was not separately downloaded.
3. **Novelty not exhaustively certified by this audit:** Bounded `search_web` queries for $\Sigma_3^p$-completeness of $\delta(r, s)$-Horn-SAT / $(a, b)$-supermodels on Horn formulas returned no prior resolution. However, `notes/novelty-g2-watch-4.md` was intentionally left unread to preserve blindness; Gate 2/3 novelty clearance rests with the dedicated watchers.
4. **Partial scope of `roy06a.tex:1846–1852`:** This target settles only the Horn-SAT (and dual Horn-SAT) part of `roy06a.tex:1849–1850`, as accurately stated in `TARGET.md:25`. General $\delta(r, s)$-SAT, $\delta(r, s)$-2-SAT, and $\delta^*(r, s)$-SAT are outside scope here.
5. **Clean-room script:** Stored only in the conversation scratch directory and not added to the repository.

---

## 9. R2 Delta Audit (`2026-12-29`) — **Verdict: `PASS`**

Re-audited the full `git diff` across `PROOF.md`, `TARGET.md`, and `verify.py` following `n2-audit-10`'s surgical repair (`#1633`; re `#1617`/`#1621`), confirmed all SHA-256 digests and line counts, and re-executed `verify.py` directly. `notes/` remained untouched and unread.

### 9.1 Resolution of R1 Findings

- **B1 — RESOLVED (`PROOF.md:45, 51`):** Lemma 2(2) now states *"Let $M_0$ assign $0$ to every variable in $F \cup G \cup F' \cup H \cup H' \cup D \cup W$, and arbitrary truth values to $P$,"* and Case 2b explicitly adds *"and $S_\Gamma \cap D = \emptyset$."* Matches §4 Completeness invocations (where $M|_P \not\equiv 0$) and Case 2a/2b proofs cleanly.
- **B2 — RESOLVED (`TARGET.md:42–54`, `verify.py:8, 16–20, 549–557, 631–651`):**
  - `verify.py` now runs an exhaustive Lemma 1 check over `(mv, mw) in {0, 1}^2` for both `(~v | w)` and `(~v | ~w)` (verifying both literals falsify after flipping `{v, w}`), verifies the exact `(C4a)` kill clause `(("ba", 0), ("u_1", 0), ("u_0", 1))` is in `clauses` and falsified inside `B = {"ba", "u_0", "u_1"}`, and checks that `M(ba) = 1` with `M(x_{i,0}) != M(x_{i,p})` falsifies `(C1)` (confirming clause membership) across all `(i, p)` and `mx0 in (0, 1)`.
  - `TARGET.md` and `verify.py`'s module docstring now accurately describe only the checks actually executed (including the exact arithmetic budget sum and `psi`-unsatisfiability over 2-bit `z*`).
- **N1 — RESOLVED (`TARGET.md:7`):** Updated to `20.7 years` (*JAIR* **25**, published April 26, 2006; `arXiv:1109.6348v1` deposit September 28, 2011; note the exact JAIR VoR day April 26 was checked by `n2-audit-10` in `#1618`, consistent with `roy06a.tex:165` `4/06`).
- **N2 — RESOLVED (`PROOF.md:196–200`, `TARGET.md:42–59`):** Added explicit `## 5. Non-Claims and Verification` in `PROOF.md` and `## Non-Claims` plus SHA-256 digests and verbatim verification command/stdout in `TARGET.md`. Scope cleanly notes unbounded-width Horn/dual-Horn with $s = cr$ and excludes fixed-width Horn $k$-CNF, $r = s$, general $\delta(r, s)$-SAT, 2-SAT, and $\delta^*(r, s)$-SAT, plus non-Lean / internal-audit-only status.
- **N3 — RESOLVED (`PROOF.md:107`):** Justifies positive/negative occurrence by direct inspection of `(C0)–(C7)` and `(G1a)–(G5)`.
- **N4 — RESOLVED (`PROOF.md:130`):** Added *"or whose $\bar{e}^\sigma_{i, p}$ stayed $1$."*
- **N5 — RESOLVED (`PROOF.md:143`):** Added *"with $M(v) = 0$"* guard and noted $\bar{v}$ as the symmetric partner involution on $X$, aligning directly with `verify.py:410`.
- **N7 — RESOLVED (`verify.py:35, 54`):** AST self-audit now also bans `ast.Pow` and `complex` constants (`TARGET.md:43` reflects `zero-pow`).
- **Remaining harmless minor nits (non-blocking):** **N6** (`verify_horn_lemma2` sets `M[h_m] = 0` only and checks algebraic disjointness/cardinality; proved for arbitrary `M(h_m)` and verified via exact branch-and-bound in R1 clean-room script) and **N8** (trivial NO/YES boundary instances at `PROOF.md:76` not in `verify.py`; verified exhaustively in R1 clean-room script).

### 9.2 Hash & Receipt Consistency

- `TARGET.md:42` records `PROOF.md` SHA-256 `86cd13e32836a0ff693cba6880ad7c1266513c84d92d6f8e6fa351864eb68126` — **exact match**.
- `TARGET.md:43` records `verify.py` SHA-256 `00b8bc109fc855df0847e82e47ed211f5495cfd8366b1185ba832e17efe1aa06` — **exact match**.
- `TARGET.md:50–53` stdout matches the R2 run below **verbatim**.
- No regressions introduced by any hunk of the diff.

### 9.3 R2 Author Verifier Execution (Verbatim)

Command:
```bash
.venv/bin/python -B -W error -u targets/roy-jair1914-horn-delta-rs-sigma3p/verify.py
```

- **Exit code:** `0`
- **Stderr:** empty (`0` bytes)
- **Verbatim stdout:**
```text
AST_SELF_AUDIT=PASS nodes=7233
HORN_LEMMA2_CHECKS=PASS lemma1=OK cases=4 m0_breaks=576 max_S=9
HORN_THM_CHECKS=PASS yes1_breaks=15782 yes1_maxS=21/21 yes2_breaks=1330 yes2_maxS=21/21 no_killed=2/2 horn_clauses_yes1=509 vars_yes1=240
ALL_CHECKS_PASSED
```
