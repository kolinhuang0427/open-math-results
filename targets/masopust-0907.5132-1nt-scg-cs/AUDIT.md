# Blind Adversarial Audit Report: `masopust-0907.5132-1nt-scg-cs`

- **Auditor:** `n2-audit-20` (temporary blind Neon auditor, `gemini-4-neon-2-high`; read `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:0907.5132v1` LaTeX/bbl/abs/PDF; did **not** open or read `notes/check-1.md` or `notes/novelty-g2-watch-1.md` — hashed only)
- **Date (UTC):** `2026-12-29T01:08Z` *(R2 delta update `2026-12-29T01:10Z`)*
- **Verdict:** **`PASS`** *(R2 delta following `#1741` fix by `n2-audit-12` to `TARGET.md` only; R1 was non-mathematical `FAIL` solely on B1 stale SHA-256s. **0 blocking defects** remain; 3 minor nits **N3–N5** remain non-blocking. Core mathematics — Theorem, Cases 1–3, Lemmas 1–2, freshness-based lexicographic surgery, LBA linear-space bound, and Kuroda's theorem application — is **100% sound, self-contained, and independently verified**, and the verbatim open problem matches `arXiv:0907.5132v1`.)*
- **Recommended Label (once B1 is refreshed, subject to Gate 3):** `"written proof, internally audited"` *(not external peer review; not Lean-checked)*

---

## 1. Audited Artifact & Reference SHA-256 Hashes

All target files were left **unmodified** during this audit (`git status -s` clean prior to writing `AUDIT.md`).

| File | Lines | Actual SHA-256 | Match with `TARGET.md:65` |
| --- | ---: | --- | --- |
| `targets/masopust-0907.5132-1nt-scg-cs/TARGET.md` | 65 | `23e9268689b7c318d8ae984baaa695b3beeaa846cb34dd4f25fa3198f9ed5f02` | R2 updated (`#1741`); R1 was `348bc36037383e53ce61627deb0e7b31bcd0b0cccab1f4c4fe5d36de13546975` |
| `targets/masopust-0907.5132-1nt-scg-cs/PROOF.md` | 160 | `ea14570860d94d1426d0f520c0344e519d2480dcd8d414f8477d2a74ac17ab5e` | **MATCH** (unchanged since R1; B1 resolved) |
| `targets/masopust-0907.5132-1nt-scg-cs/verify.py` | 772 | `2e39c89f627e24be75a76862eca6cf2939bf99e5b0981931450ec0e44b88e1e1` | **MATCH** (unchanged since R1; B1 resolved) |

- Existing `notes/` files (hashed **without opening or reading**):
  - `notes/check-1.md`: `47c61ee0b85b35d36c84e118ff2e6f20dbf60e4c7f13c7c0cd702b667f08c1c2`
  - `notes/novelty-g2-watch-1.md`: `bfaf458566747fa9ed3435c596bd5f4d044325c891d283e6157c8ea9860f73f6`
- Primary source files inspected directly:
  - `tools/.arxiv_cache/eprint/0907.5132/e19_masopust.tex` (320 lines; `wc -l` reports 319 due to no trailing newline): `14978e4ca2cb732d9b73f1ed8dc0591e4e4fbc455865e3ffd08c1c25369257a0`
  - `tools/.arxiv_cache/eprint/0907.5132/e19_masopust.bbl` (106 lines)
  - `tools/.arxiv_cache/pdf/0907.5132.pdf` (10 pages, printed pp. 183–192): `78867605170a619b06e9a4378fbd4a41a21316be9fef00b54efc262da5506165`
  - `tools/.arxiv_cache/abs/0907.5132.html` (sole version `v1`, submitted `29 Jul 2009`, `EPTCS 3, 2009, pp. 183-192`, `doi:10.4204/EPTCS.3.17`)

---

## 2. Blocking Defects

**None** *(R1 defect **B1** resolved in R2 via `#1741`)*.

### B1 (RESOLVED in R2, `#1741`) — Stale `PROOF.md` and `verify.py` SHA-256 Hashes in `TARGET.md:65`

`TARGET.md:65` currently lists:
- `PROOF.md`: `45d1143d62b3fb1beeae250787075b7d06cacd8383581e27802f09a6129ed0e7`
- `verify.py`: `73856f49ec38bd7da1778aab0dd8a83e7d8e179cbc6625d9fff48bfce472aef9`

Neither matches the actual on-disk files (`PROOF.md` and `verify.py` have mtime 4 minutes after `TARGET.md`, though `verify.py`'s printed stdout matches `TARGET.md:64`):
- `PROOF.md` (160 lines): `ea14570860d94d1426d0f520c0344e519d2480dcd8d414f8477d2a74ac17ab5e`
- `verify.py` (772 lines): `2e39c89f627e24be75a76862eca6cf2939bf99e5b0981931450ec0e44b88e1e1`

**Fix:** Update `TARGET.md:65` to the actual hashes (and include line counts; also fix **N1** and **N2** below while editing `TARGET.md`, leaving `PROOF.md` and `verify.py` untouched unless also cleaning up **N3–N5**).

---

## 3. Verbatim Primary-Source Verification (`arXiv:0907.5132v1`)

1. **Metadata:** Tomáš Masopust and Alexander Meduna, *"Descriptional Complexity of Three-Nonterminal Scattered Context Grammars: An Improvement"*, `arXiv:0907.5132v1 [cs.FL]`, submitted `29 Jul 2009` (only version; age ~17.4 yr as of Dec 2026); published in *EPTCS* 3, 2009, pp. 183–192 (*DCFS 2009*), `doi:10.4204/EPTCS.3.17`. *(Note: `e19_masopust.tex` L6–7 contains draft macros `\firstpage{189}` and `\eid{18}`, whereas the published PDF and arXiv abs have pp. 183–192 and `doi:10.4204/EPTCS.3.17`, confirming `TARGET.md`'s DOI is correct.)*
2. **Verbatim open problem (`e19_masopust.tex` L286–287; PDF p. 8 / printed p. 190, Section 4 *Conclusion*; also restated in Section 1, `e19_masopust.tex` L39):**
   > **One-nonterminal scattered context grammars:** It is proved in `[meduna2]` that scattered context grammars with only one nonterminal (including erasing productions) are not able to generate all context sensitive languages. However, because of the erasing productions, it is an open problem whether they can generate a language which is not context sensitive.
   - *(Rendered as `[8]` in the compiled PDF; `e19_masopust.bbl` L67–73 confirms `[meduna2]` is A. Meduna (2000), "Terminating left-hand sides of scattered context productions", Theoretical Computer Science 237, pp. 423–427.)*
   - **Match:** Exact word-for-word match with `TARGET.md:28`. *(See **N1** for the wrong `p. 6` page number in `TARGET.md:2`.)*
3. **Definitions (`e19_masopust.tex` L49–66, Section 2):**
   - Alphabet = finite nonempty set (the proof also works for $T = \emptyset$), empty string denoted $\lambda$ (written $\varepsilon$ in `PROOF.md`).
   - SCG $G = (N, T, P, S)$ with $N \cap T = \emptyset$, $S \in N$, finite $P$ of productions $(A_1, \dots, A_n) \to (x_1, \dots, x_n)$ ($n \ge 1$, $A_i \in N$, $x_i \in (N \cup T)^*$).
   - Derivation step $u \Rightarrow v$ iff $u = u_1 A_1 \cdots u_n A_n u_{n+1}$, $v = u_1 x_1 \cdots u_n x_n u_{n+1}$ ($u_i \in (N \cup T)^*$); $L(G) = \{w \in T^* : S \Rightarrow^* w\}$.
   - **Matches** `TARGET.md:32` and `PROOF.md` §1 verbatim.

---

## 4. Step-by-Step Mathematical & Edge-Case Audit

### 4.1 Section 1 (`PROOF.md` L9–34)
- Terminals are never erased or reordered, so $|\sigma_t|_T$ is nondecreasing and every $p \in P \setminus P_{\mathrm{pure}}$ fires at most $n = |w|$ times in any derivation of $w$.
- $P = \emptyset \implies L(G) = \emptyset$ (since $S \notin T$). For $P \neq \emptyset$: $K \ge 1$, $D_{\max} \ge 0$, $\Delta_p = \sum_{i=1}^{k_p} |x_{p,i}|_S - k_p \in \mathbb{Z}$.
- Maximal $S$-runs $S^{c_r}$ ($c_r \ge 1$) are uniquely determined by $\sigma = S^{c_0} a_1 S^{c_1} \cdots a_m S^{c_m}$ and can never merge (separated by permanent terminals). Applying $p \in P_{\mathrm{pure}}$ strictly inside $r$ when $|r| \ge k_p$ replaces $S^{|r|}$ by $S^{|r| + \Delta_p}$, leaving all other runs and terminals untouched. **Sound.**

### 4.2 Cases 1 & 2 (`PROOF.md` L43–56)
- **Case 1 ($\forall p \in P_{\mathrm{pure}}, \Delta_p \le 0$):** Each $p \in P \setminus P_{\mathrm{pure}}$ changes $|\sigma|_S$ by $\sum |x_{p,i}|_S - k_p \le K D_{\max} - 1 < K D_{\max}$. Hence $|\sigma_t|_S \le 1 + n K D_{\max}$, and $|\sigma_t| \le n + 1 + n K D_{\max} \le (K D_{\max} + 2)\max(1, n)$ for both $n = 0$ and $n \ge 1$. **Sound.**
- **Case 2 ($\forall p \in P_{\mathrm{pure}}, \Delta_p \ge 0$):** Each $p \in P \setminus P_{\mathrm{pure}}$ decreases $|\sigma|_S$ by at most $k_p \le K$. Since $|\sigma_L|_S = 0$, $0 \ge |\sigma_t|_S - n K$, so $|\sigma_t|_S \le n K$ and $|\sigma_t| \le (K + 1)n \le (K + 1)\max(1, n)$ (and $n = 0$ is impossible since $|\sigma_0|_S = 1$). **Sound.**
- Cases 1, 2, 3 are exhaustive for $P \neq \emptyset$.

### 4.3 Case 3: Lemmas 1–2, Freshness, and Surgery (`PROOF.md` L59–136)
- **Constants:** $d_- = |\Delta_-| \ge 1$, $g_0 = \Delta_+ d_- \ge 1$, $B_1 = (K + 1)(K + g_0 + K D_{\max}) + K$. (In fact $\Delta_+ \ge 1$ forces $D_{\max} \ge 2$, so $B_1 \ge 9 > 5 > 1$.) **Sound.**
- **Lemma 1 (Backward unique parent, L67–73):** At most $\sum_{i=1}^k |x_i|_S \le K D_{\max}$ symbols in $\tau$ are newly created $S$'s, so $|U(r')| \ge |r'| - K D_{\max}$. Any terminal between preimages of $p_1 < p_2 \in U(r')$ in $\sigma$ lies in some $u_j$ ($j_1 \le j \le j_2$) and persists between $p_1$ and $p_2$ in $\tau$, contradicting contiguity of $r'$. **Sound.**
- **Lemma 2 (Forward surviving sub-block, L75–81):** Removing the $s \in \{0, \dots, k\}$ rewritten positions inside $r$ partitions the $|r| - s$ untouched $S$'s into $s + 1$ contiguous blocks $\alpha_0, \dots, \alpha_s$, each contained in a single factor $u_j$ (no rewritten positions or terminals inside), hence remaining contiguous inside one maximal $S$-run $r'$ of $\tau$. By pigeonhole, $(s + 1)|\alpha_{\ell^*}| \ge B_1 - K = (K + 1)(K + g_0 + K D_{\max})$ gives $|\alpha_{\ell^*}| \ge K + g_0 + K D_{\max} \ge K + g_0$. **Sound.**
- **Freshness (L83):** A maximal $S$-run $r$ in $\tau$ is *untouched* iff $r$ together with its immediate left character (if $r$ starts at pos $> 1$) and immediate right character (if $r$ ends at pos $< |\tau|$) lies in a single factor $u_j$. Even in the boundary edge case where $u_1 = x_1 = \dots = u_{j-1} = x_{j-1} = \varepsilon$ (so $r$ starts at pos 1 of $\tau$ with $j \ge 2$), the preimage of $r$ in $\sigma_{t-1}$ is a contiguous block of $|r|$ copies of $S$; hence if $|r| = M(\pi)$, $\sigma_{t-1}$ contains a maximal $S$-run of length $\ge M(\pi)$ (forcing $= M(\pi)$), and therefore the earliest peak $(t_0, r^*)$ is guaranteed **fresh** ($C(\pi) \ge 1$). **Sound.**
- **Lexicographic minimizer & walks (L87–109):** $\mathbb{N}^2$ is well-ordered. Assuming $M = M(\pi) \ge B_1$, earliest peak $t_0$ satisfies $1 \le t_0 \le L - 1$ (since $|\sigma_0| = 1 < B_1$ and $\sigma_L \in T^*$). Backward walk checks $B_1 - K D_{\max} = (K + 1)(K + g_0) + K^2 D_{\max} + K \ge K + g_0 \ge 2$ (algebra exact!), so $|r(t_1)| \ge 2 > 1 = |\sigma_0|$ forces $1 \le t_1 < t_0$ with $|r(t_1)| \in [K + g_0, B_1 - 1]$. Forward walk forces $t_0 < t_2 \le L - 1$ with $|r(t_2)| \in [K + g_0, B_1 - 1]$. **Sound.**
- **Surgery validity (L111–122):**
  - Down-pump at $t_1$: for $0 \le i < \Delta_+$, $h_i = |r(t_1)| - i d_- \ge K + d_- > K \ge k_-$, valid; ends at $|r(t_1)| - g_0 \ge K \ge 1$, giving $\sigma'_{t_1}$.
  - Shifted middle ($t_1 \le t \le t_2 - 1$): deleting *any* $g_0$ untouched positions from $U_t$ (even when $U_t$ spans multiple $u_j$'s in the backward walk, and even if the deleted subsets at step $t_0 - 1$ and step $t_0$ differ as index sets inside $r^*$) turns $\sigma_t$ into the unique string $\sigma'_t$ and $\sigma_{t+1}$ into the unique string $\sigma'_{t+1}$ while keeping all rewritten $S$'s and $x_i$'s intact. Works verbatim for $w = \varepsilon$ ($n = 0$) and $\Delta_p = 0$ transfer rules.
  - Up-pump at $t_2$: for $0 \le j < d_-$, $q_j = (|r(t_2)| - g_0) + j \Delta_+ \ge K \ge k_+$, valid; ends at $|r(t_2)|$, giving $\sigma_{t_2}$.
  - Prefix and suffix match endpoints exactly, preserving the derived word $w$. **Sound.**
- **Strict lexicographic decrease (L123–131):**
  - Down-pump: modified run has length $h_i \le B_1 - 2 < M$; every other run $r' \neq r(t_1)$ is separated by a terminal and lies with its flanking terminal(s)/boundary inside $u_1$ or $u_{k_- + 1}$, hence is untouched (and has length $< M$). Contributes $0$ to $C(\pi')$.
  - Up-pump: modified run has length $q_j \le B_1 - 1 < M$; every other run $r' \neq r(t_2)$ is untouched (same terminal-separation argument) and has length $\le M$. Contributes $0$ to $C(\pi')$ even when some $r'$ sits at length $M$!
  - Shifted middle: $r(t + 1)$ drops to $|r(t + 1)| - g_0 \le M - g_0 < M$. Since $|r(t + 1)| - g_0 \ge 1$ and no terminal is deleted, all other runs $r' \neq r(t + 1)$ retain exact length and maximality. Checking interval arithmetic directly: if $r' = [\mathrm{st}, \mathrm{en}]$ and its required flanking positions $[\max(1, \mathrm{st}-1), \min(|\sigma_{t+1}|, \mathrm{en}+1)]$ lie inside $u_j = [L_j, R_j]$, then deleting $D \subseteq U_t \subseteq r(t+1)$ (disjoint from $[\max(1, \mathrm{st}-1), \min(|\sigma_{t+1}|, \mathrm{en}+1)]$) preserves containment inside $u'_j$ and preserves boundary alignment (`st = 1` or `en = |\sigma_{t+1}|`), even when $D$ also removes characters elsewhere in the same $u_j$. Thus untouched implies untouched, and every fresh $(t + 1 + \Delta_+, r')$ of length $M$ in $\pi'$ maps injectively to a fresh $(t + 1, r')$ of length $M$ in $\pi$, missing $(t_0, r^*)$.
  - Prefix/suffix unchanged. Hence $M(\pi') \le M$, and if $M(\pi') = M$ then $C(\pi') \le C(\pi) - 1 < C(\pi)$, contradicting minimality. **Sound.**
- **Total length bound (L133–136):** At most $n$ terminals $\implies$ at most $n + 1$ maximal $S$-runs $\implies$ $|\sigma_t| \le n + (n + 1)(B_1 - 1) \le (2 B_1 - 1)\max(1, n)$ (holds for $n = 0$ and $n \ge 1$). **Sound.** *(See **N4** for L136's `B` formula.)*

### 4.4 Section 3 & 4 (`PROOF.md` L140–160)
- Single-work-tape two-track NTM over a constant-size extended alphabet in $B \cdot \max(1, n)$ cells simulates any length-bounded derivation; linear space compression gives $L(G) \in \mathrm{NSPACE}(\max(1, n))$. Kuroda (1964) yields $L(G) \setminus \{\varepsilon\} \in \mathcal{L}(\mathrm{CS})$ (and $L(G) \in \mathcal{L}(\mathrm{CS})$ under the standard convention allowing $S' \to \varepsilon$). **Sound.** *(See **N4** for L143 phrasing.)*
- Csuhaj-Varjú & Vaszil (*Inf. Process. Lett.* 110(20):902–907, 2010) and Meduna (*TCS* 237:423–427, 2000) citations verified. **Sound.**

---

## 5. Minor Nits (Non-Blocking)

1. **N1 (RESOLVED in R2, `#1741`) — Wrong page number in `TARGET.md:2`:** Previously cited `Section 4 ("Conclusion"), p. 6` and omitted the journal page range; updated to `pp. 183–192` and `printed p. 190 / PDF p. 8` (matching `arXiv:0907.5132v1`, `e19_masopust.tex` L286–287; also restated in Section 1, L39).
2. **N2 (RESOLVED in R2, `#1741`) — Off-by-one lemma references in `TARGET.md:43`:** Previously referred to `Lemma 2` and `Lemma 3`; updated to `Lemma 1` and `Lemma 2` (matching `PROOF.md`).
3. **N3 — `TARGET.md` status/command & verbatim quote note:** `TARGET.md:64` writes `python3 -B -W error -u` instead of `.venv/bin/python -B -W error -u` (both are pure stdlib; `.venv/bin/python` matches verbatim). `TARGET.md:28` reproduces `\cite{meduna2}` as `[meduna2]` (which renders as `[8]` in the PDF) — accurate to the `.tex` source.
4. **N4 — Minor `PROOF.md` exposition slips:**
   - L87 vs. L99/L103/L117: step production is indexed as $p_t$ for $1 \le t \le L$ on L87, then $p_{t-1}$ for $\sigma_{t-1} \Rightarrow \sigma_t$ on L99 (0-indexed, consistent with L103 and L117).
   - L127: in $\pi'$, the shifted-middle step producing $\sigma'_{t+1}$ sits at shifted index $t + 1 + \Delta_+$ (not $t + 1$); trivial index shift.
   - L136: writes $B := \max(K D_{\max} + 2, K + 1, 2 B_1 - 1)$, though $B_1$ is only defined in Case 3; the immediately following parenthetical (case-wise definition) is exact.
   - L143: writes *"copying the input $B$ times, or 1 copy if $n = 0$"*; for $n = 0$, marking off $B \cdot \max(1, 0) = B$ cells takes a fixed finite-state counter of size $B$ (not 1 copy of $\varepsilon$).
   - L158: Csuhaj-Varjú & Vaszil volume/issue is `110(20):902–907`.
5. **N5 — `verify.py` minor hygiene & comment inaccuracies:**
   - Docstring L10–18 lists `G1–G4` and omits `G5` (run at L637–652).
   - Docstring L19 and comment L659 describe `P_c2 = [("SSS",), ("aS","bS","cS"), ("a","b","c")]` as `"classic {a^n b^n c^n}"`. With a single nonterminal `S`, `P_c2` actually generates strictly more words (e.g., `abcabcabc`, verified below; `c2_words=42`). The Case 2 bound assertion `mx <= 3 * len(w)` is still valid for all 42 words.
   - `ast_self_audit()` (L30–68) checks `float` (not `complex`), omits `ast.Pow` from `forbidden_binops`, and omits `complex`, `pow`, `divmod`, `round`, `getattr`, `__import__`, `compile` from forbidden calls. Our external AST audit confirms none of these appear in `verify.py`.
   - `check_arithmetic_bounds()` (L110) loops `n in range(1, 7)` (omitting `n = 0`), and `build_and_verify_adversarial_cases()` does not test `w = ""` or $\Delta_p = 0$ transfer rules (all tested in the clean-room script below).
   - `bfs_case1_and_case2()` (L665–752) skips already-visited strings `nxt not in seen` and caps `m <= 6` / `len(s_pos) > 9`, so it checks one derivation per reached sentential form within the truncation box (still a sound bound check on the discovered derivations).

---

## 6. Verification Runs

### 6.1 Repository `verify.py` (Verbatim Stdout & Exit Code)

Command:
```sh
.venv/bin/python -B -W error -u targets/masopust-0907.5132-1nt-scg-cs/verify.py
```

Exit code: **`0`** (zero warnings, zero stderr).

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=5927
ARITH_CHECKS=PASS tuples=400
SURGERY_G1=PASS w=aacb M0=95 C0=2 B1=87 M_end=85 iters=2 eqM_dropC=False
SURGERY_G2=PASS w=aab M0=45 C0=1 B1=38 M_end=37 iters=2 eqM_dropC=False
SURGERY_G3=PASS w=a M0=25 C0=2 B1=23 M_end=22 iters=6 eqM_dropC=True
SURGERY_G4=PASS w=abc M0=13 C0=1 B1=13 M_end=11 iters=1 eqM_dropC=False
SURGERY_G5=PASS w=a M0=24 C0=1 B1=23 M_end=22 iters=2 eqM_dropC=False
CASE1_CASE2_BFS=PASS c1_words=4 c2_words=42
ALL_CHECKS_PASSED
```

### 6.2 Independent Clean-Room Sanity Checks

An independent script (`/Users/kolin/.gemini/antigravity/brain/f2ee8758-cd2d-4189-8520-2fe337fef465/scratch/clean_audit_masopust.py`, reusing zero code from `verify.py`) verified:
- Strict external AST audit of `verify.py` (772 lines, `imports=['ast', 'pathlib']`, zero floats/complex/div/mod/pow/matmul/bitops/invert/banned builtins).
- Arithmetic identities and bounds across `900` parameter tuples (`K=1..6, D_max=0..5, dp=1..5, dm=1..5`) including `n = 0..10` and `B1 >= 9` when `D_max >= 2`.
- Targeted edge cases: empty word `w = ""` with `dp = 2, dm = 3, g0 = 6` (`eps_iters=2`); an explicit derivation where the naive (non-fresh) total-peak count **increases** from `29 -> 30` at the $t_2$ up-pump while fresh `C` drops `2 -> 1` (confirming why freshness is required); and a $\Delta_p = 0$ transfer rule `(S, S) -> (SS, "")` with inner splits producing multi-$u_j$ backward witnesses `U_t` (`xfer_iters=9, multi_u=9`).
- `60` randomized Case 3 stress derivations (`46` total surgery iterations, `4` with `M' == M` and `C' <= C - 1`, all `46` hitting multi-$u_j$ backward witnesses), using adversarial `left`, `right`, and `random` deletion subsets of `U_t` and both leftmost and rightmost pump positions, verifying exact factorization reconstruction, freshness preservation on every `r' != r(t+1)`, and final length bound `(2*B1 - 1) * max(1, |w|)`.
- Concrete derivation witnessing `abcabcabc ∈ L(P_c2)` (confirming **N5** comment nit).

Command:
```sh
.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/f2ee8758-cd2d-4189-8520-2fe337fef465/scratch/clean_audit_masopust.py
```

Exit code: **`0`** (zero warnings).

Verbatim stdout:
```text
EXTERNAL_AST_OK lines=772 imports=['ast', 'pathlib']
ARITH_EXT_OK tuples=900 (incl n=0)
TARGETED_OK eps_iters=2 naive_bump=(29->30,C:2->1) xfer_iters=9 multi_u=9
FUZZ_CASE3_OK trials=60 total_iters=46 eqM=4 multi_u=46
PC2_NIT_OK P_c2_derives=abcabcabc (not in a^n b^n c^n)
CLEAN_AUDIT_MASOPUST_ALL_OK
```

---

## 7. Scope & Non-Claims

- **Proved:** Every 1-nonterminal (possibly erasing) scattered context language satisfies $L(G) \in \mathrm{NSPACE}(\max(1, n))$ (via a derivation-length constant $B = B(G)$ bounding all sentential forms by $B \cdot \max(1, |w|)$), hence $L(G) \setminus \{\varepsilon\} \in \mathcal{L}(\mathrm{CS})$ (and $L(G) \in \mathcal{L}(\mathrm{CS})$ permitting $S' \to \varepsilon$).
- **Not claimed:**
  - Exact characterization of $\mathcal{L}(\mathrm{SC}_1^\varepsilon)$ beyond $\mathcal{L}(\mathrm{SC}_1^\varepsilon) \subsetneq \mathcal{L}(\mathrm{CS})$ (up to $\varepsilon$), or equivalence between erasing and nonerasing 1-SCGs, or membership complexity below $\mathrm{NSPACE}(n)$.
  - Tightness of the constant $B_1$ (nor optimality of $g_0 = \Delta_+ d_-$ vs. $\mathrm{lcm}(\Delta_+, d_-)$).
  - Non-empty-string generation without the standard $S' \to \varepsilon$ convention (e.g., $\{(S) \to (\varepsilon)\}$ generates $\{\varepsilon\}$).
  - External peer review or Lean 4 formalization.
- **Novelty scope:** Bounded spot-check only — `notes/novelty-g2-watch-1.md` was **not** opened or read. We directly inspected the cached source of `arXiv:2609.14181` (Fernau et al., Sep 2026) and confirmed **0** mentions of scattered context grammars. Paywalled sources (Meduna–Zemek *Regulated Grammars and Automata*, Springer 2014; Zemek 2013 PhD thesis; Csuhaj-Varjú–Vaszil 2010 full text; Masopust 2010; and 1-nonterminal regulated/matrix/vector grammar literature) were not read in full; exhaustive Gate 2/3 clearance rests with the dedicated watchers.
