# Blind Pass-1 Adversarial Audit — `say-lmcs2014-nl-lintime-2nfa`

**Verdict: `PASS`**

**Auditor:** `audit-4` (strictly blind Pass 1; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *LMCS* VoR).

**Summary:** The proof in `PROOF.md` (Proposition 1, Lemmas 1–2, Theorem 1, and Corollary 1) is **mathematically sound, complete, and airtight**. It settles Say and Yakaryılmaz's Section 7 (p. 13) open question in the affirmative via the binary matrix–transpose language $L_{\mathrm{tr}} \in \mathrm{L} \subseteq \mathrm{NL}$ and an elementary, self-contained block-epoch splicing lower bound ruling out linear-time recognition by any $\mathrm{2nfa}(k)$ ($k \ge 1$) — even under the weak linear-time acceptance condition, stationary moves, arbitrary finite accepting sets, and head-to-head coincidence sensing. Scope and non-claims are clearly and accurately stated in both `TARGET.md` and `PROOF.md`. Zero blocking defects found.

---

## 1. Primary-Source Verification (*LMCS* **10**(3:6), 2014, pp. 1–17)

Fetched the canonical *LMCS* landing page (`https://lmcs.episciences.org/724`, `HTTP 200`, `61,692` B, `0` errata/corrigenda/retractions) and canonical VoR PDF (`https://lmcs.episciences.org/724/pdf`, `HTTP 200`, `252,078` B, `17` pp., SHA-256 `086208d8b40e324ba6aa7f91f47ab8c2de48b220ae248d235eb2d65198e27dc6` — exact match to `TARGET.md` line 10). Read all 17 pages (`page_text`) and visually inspected pp. 2–3 and pp. 13–14 (`page_image`):

- **Metadata:** A. C. Cem Say and Abuzer Yakaryılmaz, *Finite State Verifiers with Constant Randomness*, *Logical Methods in Computer Science* **10**(3:6), 2014, pp. 1–17 (`Submitted Oct. 31, 2012`, `Published Aug. 19, 2014`, `DOI:10.2168/LMCS-10(3:6)2014`, `CC BY-ND 2.0`, p. 17). Exact match to `TARGET.md` lines 3, 7–11, 19.
- **Verbatim §7 p. 13 open question:** Verified character-for-character against p. 13 image and `PROOF.md` line 5:
  > "Does there exist a language in $\mathrm{NL}$ which cannot be recognized in linear time by any $\mathrm{2nfa}(k)$?"
- **Exact `2nfa(k)` & linear-time definitions (§2 pp. 2–5, §7 p. 13):**
  - *Model:* Standard $k$-head two-way nondeterministic finite automaton (Hartmanis 1972; Holzer–Kutrib–Malcher 2011; Macarie 1997) with $k$ read-only heads on the input tape flanked by endmarkers `¢` (`◊ = {-1, 0, +1}`, allowing stationary moves, no movement past endmarkers; configuration = state plus $k$ head positions). No non-standard head jumps or auxiliary tapes exist in the paper's model.
  - *Generality of `PROOF.md` §1 (line 23):* Handles both shared (`¢`) and distinct (`▷, ◁`) endmarkers, stationary moves, arbitrary fixed initial head tuples depending only on $N$, arbitrary accepting state sets $F$, head-to-head coincidence sensing, weak linear-time acceptance ($T(w) \le cN$ on at least one accepting run per member; any $cN + c_0$ bound is absorbed into integer $c \ge 1$ for $N \ge 1$), and binary alphabet $\Sigma = \{0, 1\}$.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Proposition 1 (`L_tr ∈ L ⊆ NL`, `PROOF.md` lines 29–41)
- Block encoding $\mathrm{enc}(0) = 00$, $\mathrm{enc}(1) = 11$, $\mathrm{enc}(\#) = 01$ (`10` forbidden) is injective on $\{0, 1, \#\}^*$; valid $w_A$ has length $N = 2(2r^2 + 1) = 4r^2 + 2 \ge 6$.
- Deterministic logspace machine validates even length $\ge 6$, valid $2$-bit blocks with unique `01` separator and $L_1 = L_2 \ge 1$, checks $L_1 = r^2$ via repeated addition with early abort (bounded by $O(\log N)$ bits), and for every $(i, j) \in \{0, \dots, r - 1\}^2$ computes $1$-based block indices $p_A = 1 + ir + j \in [1, r^2]$ and $p_B = r^2 + 2 + jr + i \in [r^2 + 2, 2r^2 + 1]$ in $O(\log N)$ space and verifies equal bits. **Airtight.**

### 2.2 Theorem 1 (`L_tr` Not in Linear-Time `2nfa(k)`, `PROOF.md` lines 46–120)
- **Parameters & strip partition (lines 51–65):** $c \ge 1$ integer, $B = 24 c k^2 + 1$, $E = 6 c B$, $M_0 = B^2 E (2 q \cdot 8^k B^{2k})^E$, $2^{t_0} \ge M_0$ ($t_0 \ge 1$), $b = 2\max(t_0, 2kE)$, $r = Bb$, $\Delta = br$, $N = 4r^2 + 2 \le 6r^2$. Disjoint intervals $I_0, \dots, I_{B-1}$ of length $2br$ cover $\{1, \dots, 2r^2\}$, separator `#` occupies $\{2r^2 + 1, 2r^2 + 2\}$, and $J_0, \dots, J_{B-1}$ of length $2br$ cover $\{2r^2 + 3, \dots, 4r^2 + 2\}$. Entry $A_{i, j}$ lies in $I_\alpha \iff \alpha b \le i < (\alpha + 1)b$, and $(A^T)_{j, i} = A_{i, j}$ lies in $J_\beta \iff \beta b \le j < (\beta + 1)b$; $|M_{\alpha, \beta}| = b^2$. **Exact.**
- **Lemma 1 (Exterior agreement, lines 67–74):** For $A_1, A_2$ agreeing outside $M_{\alpha, \beta}$ and $w_{\mathrm{bad}} = \mathrm{enc}(\mathrm{row}(A_1)\,\#\,\mathrm{row}(A_2^T))$, every position outside $J_\beta$ matches $w_{A_1}$ (since $J_{\beta'}$ for $\beta' \neq \beta$ encodes entries $(i, j) \notin M_{\alpha, \beta}$) and every position outside $I_\alpha$ matches $w_{A_2}$ (since $I_{\alpha'}$ for $\alpha' \neq \alpha$ encodes entries $(i, j) \notin M_{\alpha, \beta}$), including endmarkers and `#`. **Airtight.**
- **Epoch decomposition & Lemma 2 (Block-pair budget, lines 76–94):**
  - Every accepting run $\rho(A)$ has length $T \le cN \le 6cr^2 = E\Delta$, partitioned into $e_{\mathrm{acc}}(A) \in \{1, \dots, E\}$ epochs with $\mathcal{T}_e(A) = \{t \in \mathbb{Z} : (e - 1)\Delta \le t \le \min(T, e\Delta) - 1\}$.
  - *Off-by-one check:* Within any epoch $e$ (even with $T$ adjoined for $e = e_{\mathrm{acc}}$), any $t_1, t_2$ satisfy $|t_1 - t_2| \le \Delta = br$, so $|h_u(t_1) - h_u(t_2)| \le br$ ($\Delta + 1$ contiguous cells). Since $I_{\alpha_1}$ and $I_{\alpha_3}$ with $\alpha_3 \ge \alpha_1 + 2$ are separated by $\ge 2br + 1 > br$ (an entire strip of length $2br$ lies strictly between them), each head visits $\le 2$ strips in $A$ and $\le 2$ strips in $A^T$ per epoch (even when crossing `#` or touching endmarkers).
  - Union over $k$ heads and $\le E$ epochs gives $\le 4k^2 E = 24 c k^2 B < (24 c k^2 + 1) B = B^2$ covered pairs, guaranteeing an unshared pair $(\alpha^*(A), \beta^*(A)) \in \{0, \dots, B - 1\}^2$. **Airtight.**
- **Tag counting & double pigeonhole (lines 96–111):**
  - Tag $(\alpha^*, \beta^*, e_{\mathrm{acc}}, (f_e)_{e=1}^{e_{\mathrm{acc}}}, (C_e)_{e=1}^{e_{\mathrm{acc}}})$ has at most $B^2 E (2 q \cdot 8^k B^{2k})^E b^{2kE} = M_0 b^{2kE}$ values (since $q(N + 2)^k = q(4r^2 + 4)^k \le q(8r^2)^k = q \cdot 8^k B^{2k} b^{2k}$ for $r \ge 1$).
  - Since $b = 2\max(t_0, 2kE)$ is even, $b^2/2 = b(b/2)$ satisfies both $b^2/2 \ge 2t_0 > t_0$ (so $2^{b^2/2} > 2^{t_0} \ge M_0$) and $b^2/2 \ge 2kE \cdot b$ (so $2^{b^2/2} \ge (2^b)^{2kE} > b^{2kE}$), giving $2^{b^2} > M_0 b^{2kE}$.
  - First pigeonhole yields a same-tag family $|\mathcal{F}| > 2^{r^2 - b^2}$; second pigeonhole yields distinct $A_1, A_2 \in \mathcal{F}$ agreeing outside $M_{\alpha^*, \beta^*}$ (hence differing at some $(i_0, j_0) \in M_{\alpha^*, \beta^*}$, so $w_{\mathrm{bad}} \notin L_{\mathrm{tr}}$ by injectivity of $\mathrm{enc}$). **Airtight.**
- **Epoch splicing & boundary check (lines 113–120):**
  - Splicing $\sigma_e$ from $\rho(A_1)$ when $f_e = 0$ ($\beta^* \notin S_B(e)$) and $\rho(A_2)$ when $f_e = 1$ ($\alpha^* \notin S_A(e)$) starts at $C_1 = C_0$, matches endpoints $C_e \to C_{e+1}$ for $1 \le e < e_{\mathrm{acc}}$, and ends at an accepting state in $F$ on epoch $e_{\mathrm{acc}}$ (even if $T = 0$, or if acceptance inspects scanned cells at $t = T$ by adjoining $T$ to $\mathcal{T}_{e_{\mathrm{acc}}}$).
  - *Boundary configuration check:* Even if a head lands in $I_{\alpha^*}$ at the end of epoch $e$ ($t = e\Delta - 1 \to e\Delta$), that transition only reads cells at $t = e\Delta - 1 \in \mathcal{T}_e$, while $t = e\Delta$ is the first step of $\mathcal{T}_{e+1}$ (forcing $\alpha^* \in S_A(e + 1)$ and hence $f_{e+1} = 0$, so epoch $e + 1$ reads $w_{A_1} = w_{\mathrm{bad}}$ on $I_{\alpha^*}$). Head-to-head coincidences match $\rho(A_{\ell_e})$ identically at every step. Thus $M$ accepts $w_{\mathrm{bad}} \notin L_{\mathrm{tr}}$, contradiction. **Airtight.**
- **Corollary 1 (lines 122–125):** $\bigcup_{k \ge 1} \mathcal{L}(\mathrm{2nfa}(k), \mathrm{linear\text{-}time}) \subseteq \mathrm{NL}$ (Hartmanis 1972 / Fact 2.1) and $L_{\mathrm{tr}} \in \mathrm{L} \setminus \bigcup_{k \ge 1} \mathcal{L}(\mathrm{2nfa}(k), \mathrm{linear\text{-}time})$, yielding strict inclusion in $\mathrm{NL}$ and non-containment of $\mathrm{L}$. **Airtight.**

### 2.3 Minor Non-Blocking Cosmetic Note
- `PROOF.md` line 77 writes `Choose the unique integer e_acc(A) \in {1, ..., E} such that (e_acc(A) - 1)\Delta \le T \le e_acc(A)\Delta` and immediately disambiguates the non-strict tie $T = e\Delta$ in the next parenthetical (`if T = e\Delta with 1 \le e \le E, take e_acc(A) = e`). The definition is completely unambiguous; writing `(e_acc - 1)\Delta < T \le e_acc\Delta` for $T \ge 1$ would merely tighten the wording.

---

## 3. Computational & Hygiene Verification

- **Repo `verify.py`:** `.venv/bin/python -B -W error -u targets/say-lmcs2014-nl-lintime-2nfa/verify.py` exited `0` with verbatim stdout matching `TARGET.md` lines 48–56:
  ```text
  AST_SELF_AUDIT=PASS nodes=4269
  PARTITION_AND_LEMMA1_OK pairs=13
  LEMMA2_BUDGET_OK c=1..5 k=1..5
  THRESHOLDS_OK cases=3 toy_direct=PASS
  CONCRETE_SPLICE_OK r=2 B=2
  LOGSPACE_CHECKER_OK valid_matrices=530 corrupted=11
  ALL_CHECKS_PASSED
  ```
- **Independent AST audit of `verify.py`:** `557` lines, `4269` AST nodes, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unaryops=['Not']`, `banned=[]`, `floats=[]`, `divmod_mod_shifts_bitwise=[]` (zero floats, divisions, modulo, exponentiation, bitwise ops, shifts, or banned calls/names).
- **Independent zero-shared-code clean-room check:** Written from scratch in `/tmp/` (deleted afterward), exhaustively checking the off-by-one visited-strip bound (every window of diameter $\Delta = br$, i.e., $\Delta + 1$ contiguous cells, across $5$ parameter pairs = `572` windows), verifying exact tag-count bounds $t_0 + 2kEb < b^2$ and $4k^2 E < B^2$ across `4` tuples $(q, k, c)$, and running a full $2$-head sensing 2NFA simulator (with endmarkers, stationary moves, and head-coincidence sensing) over $r = 4, B = 2, b = 2, \Delta = 8, T = 56$ verifying that splicing accepts $w_{\mathrm{bad}} \notin L_{\mathrm{tr}}$ while genuinely reading both differing cells $(5, 51)$ of $M_{0, 1}$. Verbatim stdout:
  ```text
  CLEAN_ROOM_SAY_LMCS14_OK strip_checks=572 tag_checks=4 sensing_splice_T=56 diff_pos=(5,51)
  ```
- **Indexing, formatting, siblings, and cleanup:**
  - `tools/gen_index.parse_target_md`: clean (`status='candidate'`, flat non-empty `source:`).
  - `TARGET.md`: `69` lines, `$$=2`, `$=168` (balanced), `## Scope and Non-Claims` present (lines 61–69, explicitly states not externally peer-reviewed / not formalized in Lean 4), `leaks=[]`.
  - `PROOF.md`: `143` lines, `$$=38`, `$=948` (balanced), `## Scope and Non-Claims` present (lines 139–143), `leaks=[]`.
  - Siblings across `targets/*/TARGET.md`: `0` (`EXACT_SIBLINGS: []`).
  - `/tmp/audit4_say_*` deleted (`TMP_CLEAN`), `0` `__pycache__` / `*.pyc`, and `TARGET.md`, `PROOF.md`, `verify.py` left untouched.
