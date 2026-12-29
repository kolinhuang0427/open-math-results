# Blind Adversarial Audit — `ben-amram-lee-lmcs2009-sct-ranking-multiset`

- **Target:** `targets/ben-amram-lee-lmcs2009-sct-ranking-multiset/`
- **Primary Source:** Amir M. Ben-Amram and Chin Soon Lee, *Ranking Functions for Size-Change Termination II*, *Logical Methods in Computer Science* **5**(2:8), 2009, pp. 1–29 (`doi:10.2168/LMCS-5(2:8)2009`, `lmcs:1000`, `arXiv:0903.4382v4`; submitted 2008-11-13, published 2009-05-25; VoR PDF `344,873` B, `29` pp., `CC BY-ND 2.0`), §8 p. 28, Bullet 1.
- **Prior-Work Attribution (Bullet 2, not claimed):** Amir M. Ben-Amram, *Size-Change Termination, Monotonicity Constraints and Ranking Functions*, *LMCS* **6**(3:2), 2010 (`doi:10.2168/LMCS-6(3:2)2010`, `arXiv:1005.0253`, revised 2010-09-21 from 2010-07-11 original).
- **Auditor:** `n2-audit-9` (blind adversarial R1 pass + R2 delta audit, `gemini-4-neon-2-high`)
- **Audit Date (UTC):** `2026-12-29` (R1 FAIL `#1719`; repaired by `n2-audit-14` `#1747`; R2 PASS)
- **Verdict:** **`PASS`** *(0 blocking defects after R2 delta audit)*
- **Result Label:** `written proof, internally audited` *(not yet externally peer-reviewed and not formalized in Lean 4)*

> **Blindness & Integrity Statement:** `notes/` was **not** read. `TARGET.md`, `PROOF.md`, and `verify.py` were **not** modified. No repository index, status, or result files (`RESULTS.md`, `INDEX.md`, `STATUS.md`) were edited, and nothing was committed or pushed.

---

## Executive Summary

All core mathematical results in `PROOF.md` (Lemma 1.1 and Theorems 1–4, including the Non-empty MTP Lemma) are **mathematically true** and have sound proofs. Within Ben-Amram and Lee's formal framework ($V_f^B$, VSO functions, and cardinality-first DMO/MO), the resolution genuinely settles §8 Bullet 1: $\mathrm{Star}_n$ (fan-out free, DMO) and $\mathrm{Star}_n^t$ (fan-in free, MO) both have exact VSO image-size complexity $a(n) = \lfloor e \cdot (n-1)! \rfloor = 2^{\Theta(n \log n)}$ (exceeding $2^{n+1}$ at $n = 5$, i.e. $6$ variables, with matching $V_f^1$ upper bounds), proving the $2^n$ lower bound (Theorem 6.12) is loose. Theorem 3 cleanly proves the $2^{n-1}$ repeated-variable collapse on $\mathrm{Star}_n$, and Theorem 4 cleanly proves size-$1$ SMO ranking functions exist for simultaneously fan-in-free and fan-out-free positive SCT instances.

**R1 (`#1719`) → R2 Delta Summary:** R1 returned `FAIL` on three surgical non-core defects (B1: 3 wrong VoR citations; B2: 5 overstated checks in `verify.py` docstring; B3: Theorem 4 runtime missing $+ |\mathcal{G}|$ for empty cross-SCC graphs + Theorem 1/2 conclusion indexing/readout slips) plus 12 minor nits (N1–N12). `n2-audit-14` (`#1747`) patched `TARGET.md`, `PROOF.md`, and `verify.py` (leaving `AUDIT.md` and `notes/` untouched). Inspecting the full `git diff`, verifying zero stale citations via `grep`, checking updated line counts and SHA-256 hashes, and re-running `verify.py` (exit `0`, zero warnings) confirms **all three blocking defects B1–B3 and all applicable nits N1, N3–N12 are resolved** (with N2 retracted as a false alarm: `PROOF.md` L26 was already correct in R1). Only two tiny cosmetic residuals remain (neither affects correctness or meaning). **R2 verdict: `PASS`.**

---

## R2 Delta Verification (`#1747`)

- **Diff scope (`git diff --stat`):** `3 files changed, 132 insertions(+), 88 deletions(-)` (`PROOF.md`, `TARGET.md`, `verify.py` only; `AUDIT.md` SHA-256 `926f90399227b560d232fae398cd0c4714fa18ca942345d0365435c52ef7237c` and `notes/` untouched).
- **B1 — RESOLVED:** `Theorem 6.6` → `Theorem 6.12` (`TARGET.md` L43, `PROOF.md` L8–9); `Definition 2.13` / `Def 2.13` → `Definition 2.16` / `Def 2.16` (`PROOF.md` L67, L144; `verify.py` L263); `§4.3` → `§4.4` (`PROOF.md` L220; `verify.py` L1081). All raw labels/macros expanded (`Def. 4.1`, `Def. 2.16`, `Thm. 2.8`, `Obs. 3.7`, `\mathrm{Val}`, `\Downarrow`). Confirmed `GREP_CLEAN` across all three files.
- **B2 — RESOLVED:** `verify.py` L3–76 rewritten to match exact executed checks (grid bounds `4, 3, 2` / `4, 3, 3` for `n = 2, 3, 4`; `prefixes[:3]` for `n = 5, 6` and `b_1 = u_list[0]`; `perms[:10]` for `m = 4` and two targets; `n = 2` exhaustive 2-graph unordered pairs = 29 positive SCT; 4 SC multi-flow-point cases + 1 non-SCC case; direct structural SMO bijection descent).
- **B3 — RESOLVED:**
  1. Theorem 4 runtime updated to $O(|\mathcal{G}| + n(|F| + \sum_{G \in \mathcal{G}} |G|)) \subseteq O(n|F| + n^2|\mathcal{G}|)$ (`TARGET.md` L48, `PROOF.md` L221, L240), accounting for empty cross-SCC graphs ($|G| = 0$) and explaining $|G| \ge 1$ inside non-trivial SCCs.
  2. Theorem 1 conclusion truncates $L(\vec v)$ at $2\min(\ell, n-1)-1$, citing $\mathrm{IH}(r)$(A) + Step 3 for $r < n - 2$ ($\{x_1\}$) and Step 2 for $r = n - 2$ ($\{\{x_1\}, \{x_1, x_0\}\}$, so subtracting $\{x_0\}$ gives $\{x_1\}$), plus $\ell \ge r + 1$ and $\ell \ge n - 1$ for $r = n - 1$. Verified (including $n = 2, r = 0$).
  3. Theorem 2 conclusion defines $L(\vec v) := (v[1], v[3], \dots, v[2\min(\ell, n-1)-1])$, citing $\mathrm{IH}^t(r)$(A) + Step 2 for $r \le n - 2$ and handling $r = n - 1$ cleanly independent of how $\{x_0, x_1\}$ appear after position $2(n-1)$.
- **Nits N1–N12:**
  - N1, N3–N12 addressed (`PROOF.md` §5 updated, §6 Scope & Non-Claims added, `TARGET.md` Scope & Non-Claims expanded and omitted 3rd bullet noted; `verify.py` L338 comment `1`, dead `sp[u] = s[1]` removed, `kosaraju_sccs_rev_topo` renamed + comment updated, `verify_size1_structural(scgs, rank)` supporting prepended `(idx, inner_vec)` SCC indices, and Case E non-SCC test with two parallel empty cross-SCC edges added).
  - **N2 retracted (auditor R1 misread):** `PROOF.md` L26 already read `\{i : a_i \ge v\} \subseteq \{i : b_i \ge v\}` in R1; no edit was needed.
  - **Tiny cosmetic residuals (non-blocking):** (i) `TARGET.md` L32 writes `*[\dots]*` outside math mode (renders literally as `[\dots]` in GFM rather than `[...]`); (ii) `PROOF.md` L110 still reuses `t` in `t''(x_{a_t}) = t(x_{a_t})` (L102 and L163 were fixed), and `m` is reused across Theorems 1–2 vs Theorem 4; (iii) `PROOF.md` L240 writes per-level work $O(|F| + \sum |G|)$ without repeating the charging remark that per-node variable-set initialization across active levels totals $O(n \sum |G|)$ because each node active in $L(f)$ non-trivial levels has an outgoing graph with $\ge L(f)$ arcs (the stated total bound $O(|\mathcal{G}| + n(|F| + \sum |G|))$ is accurate).

---

## SHA-256 Hashes (Audited Files & Artifacts)

| File | Lines / Bytes | SHA-256 |
|---|---:|---|
| `targets/ben-amram-lee-lmcs2009-sct-ranking-multiset/TARGET.md` (R2, final) | 85 L | `1dc6ab532d4c668ddc27327f46495c0f44e93cd4eeb34cd61341403f6e9d8e13` |
| `targets/ben-amram-lee-lmcs2009-sct-ranking-multiset/PROOF.md` (R2, final) | 270 L | `fde5609daa58422f4e92fb8168d312ebf507dbce66ad27c26e3d6f9f81be8d05` |
| `targets/ben-amram-lee-lmcs2009-sct-ranking-multiset/verify.py` (R2, final) | 1,362 L | `e816873f0a0732908b9efcde5700b99f2e955e6ab758b19914e6a6d7eba39c17` |
| `TARGET.md` / `PROOF.md` / `verify.py` (R1, superseded) | 83 / 253 / 1,337 L | `2edab1ac...e7e0` / `4c8db52f...2712` / `205fb4db...44db` |
| `lmcs1000.pdf` (downloaded from `https://lmcs.episciences.org/1000/pdf`) | 344,873 B | `2696236d8e49393bca1a65a37dd6dee89624242fc04f413e74766f01aeeba21a` |
| `arxiv1005.0253.pdf` (downloaded from `https://arxiv.org/pdf/1005.0253`) | — | `0ce39cb0a9a2a637f96bc533172f010b9b2e170a2514e52a5cbd913d8f2cda79` |
| `clean_check_bal09.py` (scratch dir, outside repo) | — | `9d845926e9d905f5461440efc0295dd9b2cc69b69cc6175753b64513229f89db` |

- `lmcs1000.pdf` matches the SHA-256 and byte count (`344,873` B, `29` pp.) in `TARGET.md` L12/L23 exactly.
- R2 `PROOF.md` (`270` L) and `verify.py` (`1,362` L) match the line counts and SHA-256 hashes recorded in R2 `TARGET.md` L41 exactly.
- Episciences landing page (`https://lmcs.episciences.org/1000`) confirms publish date `2009-05-25`, `0903.4382`, `arxiv.org/licenses/nonexclusive-distrib/1.0`, and `0` errata; PDF p. 29 confirms `CC BY-ND 2.0`.

---

## Verbatim Source Fidelity & Novelty Check

- **§8, p. 28 quote (`TARGET.md` L29–31, `PROOF.md` L6):** Verified word-for-word against `lmcs1000.pdf` p. 28. Both bullets match verbatim. *(See N11 regarding the omitted third bullet.)*
- **Definitions verified against `lmcs1000.pdf`:**
  - **Def. 2.1–2.3 (pp. 4–5):** CFG, distinct `Var(f)` of common size `n`, `m = |F|`, SCGs with strict and non-strict arcs. Matches.
  - **Def. 2.6, Thm. 2.8, Thm. 2.11 (p. 6):** Positive SCT, equivalence to termination of `T_G`, idempotent-closure test. Matches.
  - **Def. 2.15–2.16 (p. 8):** SMO, DMO (ascending lex), MO (descending lex), and **explicit cardinality-first rule** (*"If $|A| > |B|$, we shall always consider $A$ to be bigger."*). Matches `PROOF.md` §0 and Theorems 1–2 exactly.
  - **Obs. 3.7 (p. 10):** $\mathcal{G}$ satisfies SCT iff $\mathcal{G}^t$ does. Matches.
  - **Def. 4.1–4.2 (p. 11):** $V_f^B$ even-length tuples, odd positions non-empty subsets partitioning `Var(f)` (no repeated variables), even positions integers in `{0, ..., B}` (`B` positive integer). Matches.
  - **Def. 4.12 (p. 15):** Domination and normal form. Matches.
  - **§4.4 (p. 17):** Non-strongly-connected CFG handled by prepending reverse-topological SCC index `i` to $\rho_f(\sigma)$. Matches Theorem 4.
  - **§6, Def. 6.1–6.2, §6.1, §6.4 (pp. 20–26):** VSO functions $\rho_f^* : S_n \to V_f^B$ (distinct variable values, $x_0$ maximal), Theorem 6.12 ($2^n$ DMO lower bound on $2n + 1$ variables), and Remark 2 (p. 26) explicitly posing the $2^{O(n)}$ vs $2^{\Theta(n \log n)}$ question under multisets beyond SMO. Matches. *(Note: `PROOF.md` lists $\pi = (p_1, \dots, p_n)$ by value order rather than `bal09` Def. 6.1's inverse permutation; this is a pure bijection on $S_n$.)*
- **Bullet 2 attribution (`arXiv:1005.0253`, *LMCS* 6(3:2) 2010):** Verified against `arxiv1005.0253.pdf` Theorem 6.17 (p. 28): constructs lexicographic ranking functions (without multisets) for general terminating MCS in $O(|\mathcal{B}| \cdot n^{2n+1})$ time with at most $B_n$ (ordered Bell number) vectors per flow point in $V^{m B_n}$. It does **not** address VSO+DMO/MO multiset bounds or §8 Bullet 1. (We also verified $B_n \le 2 n^{n-1}$ numerically for $n = 1..15$; p. 23 of `1005.0253` uses the same bound.)
- **Novelty spot check:** Independent web searches for `"Ranking Functions for Size-Change Termination II"`, `"dual multiset order" "size-change"`, and `"ordered Bell" "Ben-Amram"` plus inspection of `arXiv:1005.0253` found no prior resolution of §8 Bullet 1. *(Note: full citation-graph API sweep was not re-executed; see Scope & Non-Claims.)*

---

## R1 Blocking Defects (All Resolved in R2)

### B1. Wrong cross-reference numbers against the cited VoR `lmcs1000.pdf`
Three distinct citations in the target files point to the wrong numbered items in the published LMCS VoR PDF (`lmcs1000.pdf`, which shares a single counter per section):
1. **`TARGET.md` L42; `PROOF.md` L8, L9:** Cite **"Theorem 6.6"** (and raw label `thm-lb3`) for the $2^n$ DMO lower bound. In `lmcs1000.pdf`, this is **Theorem 6.12** (p. 24); item 6.6 is **Lemma 6.6** (p. 22, simple ranking functions).
2. **`PROOF.md` L67, L144; `verify.py` L256:** Cite **"Definition 2.13"** (`Def 2.13`) for the cardinality-first DMO/MO $\min/\max$ comparison. In `lmcs1000.pdf`, this is **Definition 2.16** (p. 8; see also Def. 2.15 and Def. 4.2); **Definition 2.13** (p. 7) is the definition of a global ranking function.
3. **`PROOF.md` L216; `verify.py` L1074:** Cite **"§4.3"** for prepending the reverse-topological SCC index on non-strongly-connected CFGs. In `lmcs1000.pdf`, this is **§4.4** (p. 17); **§4.3** (p. 15) is *The size of the ranking function*.

- **Fix:** Replace `Theorem 6.6` → `Theorem 6.12`, `Definition 2.13` / `Def 2.13` → `Definition 2.16` / `Def 2.16`, and `§4.3` → `§4.4` across `TARGET.md`, `PROOF.md`, and `verify.py` (and expand the raw LaTeX labels listed in N3 at the same time).

### B2. `verify.py` module docstring (L1–34) materially overstates executed checks
The header docstring of `verify.py` claims five checks that the script does not actually perform (or misstates their scope):
1. **L8–9:** Claims `"(and all symbolic orderings + critical boundary transitions for n = 2..6)"` for $\mathrm{Star}_n$ upper bound. `verify_upper_bounds_clean()` (L846–889) only tests worst-case successor transitions on bounded grids for $n \in \{2, 3, 4\}$ (`bound = 4, 3, 2`).
2. **L23–24:** Claims `"bounded integer states for n = 2, 3 and symbolic transitions for n = 2..6"` for $\mathrm{Star}_n^t$ upper bound. Actually runs $n \in \{2, 3, 4\}$ worst-case bounded grids (`bound = 4, 3, 2`) and **no** symbolic transitions for $n = 2..6$.
3. **L28:** Claims `"and on all critical transitions for n = 2..6"` for Theorem 3 (`rho_rep`). Actually runs $n \in \{2, 3, 4\}$ worst-case bounded grids (`bound = 4, 3, 3`).
4. **L31–32:** Claims `"(and all 2-graph instances for n = 3)"` for Theorem 4. `check_theorem4()` (L1197–1262) only runs all 2-graph pairs for $n = 2$ (plus 4 multi-flow-point cases). *(Our independent clean-room script did verify all 139 partial bijections / 1,695 positive SCT 2-graph pairs for $n = 3$, and all passed.)*
5. **L33:** Claims `"verifying strict decrease under SMO (hence simultaneously DMO and MO) on bounded integer states."` In reality, `verify_size1_on_states` (L1155–1194) ignores its `nodes`, `vars_map`, and `bound` parameters and performs direct structural SMO bijection verification (which is valid and stronger, but does not evaluate bounded integer states or invoke `eval_vec_dmo`/`eval_vec_mo`).

- **Fix:** Rewrite `verify.py` L1–34 to describe *only* the exact checks actually executed (including exact grid bounds, sampling in L397/L559/L729–730/L786–787, and structural SMO check for Theorem 4 — or, optionally, add the $n = 3$ 2-graph check, a non-SCC test, and concrete DMO/MO/SMO state checks). Re-run `verify.py` and update `TARGET.md` L40/L72 SHA-256 and `AST_SELF_AUDIT` node count.

### B3. Minor formal gaps in statement/conclusion lines (`TARGET.md` L47; `PROOF.md` L124, L178, L217, L236)
1. **Theorem 4 runtime bound with empty cross-SCC graphs (`TARGET.md` L47; `PROOF.md` L217, L236):** The claim $O\!\left(n \cdot \bigl(|F| + \sum_{G \in \mathcal{G}} |G|\bigr)\right)$ holds for every strongly connected positive SCT instance (since $\mathrm{MTP} \ne \emptyset$ forces $|G| \ge 1$ for every $G \in \mathcal{G}$, and each node $f$ active in $L(f)$ non-trivial recursive levels has an outgoing graph with $\ge L(f)$ arcs, so $n \sum_f L(f) \le n \sum_G |G|$). However, for a **non-strongly-connected** CFG, cross-SCC size-change graphs may be empty ($|G| = 0$), allowing $|\mathcal{G}|$ to be arbitrarily larger than $n(|F| + \sum_G |G|)$ (e.g., $|F| = 2$, $n = 1$, $K$ parallel empty graphs $f_1 \to f_2$ requires $\Omega(K)$ time to scan).
   - **Fix:** Write $O\!\left(|\mathcal{G}| + n \cdot \bigl(|F| + \sum_{G \in \mathcal{G}} |G|\bigr)\right)$ (or $O\!\left(n \cdot \bigl(|F| + |\mathcal{G}| + \sum_{G \in \mathcal{G}} |G|\bigr)\right)$); the inclusion $\subseteq O(n|F| + n^2|\mathcal{G}|)$ holds as written.
2. **Theorem 1 conclusion out-of-bounds index (`PROOF.md` L124):** Defines $L(\vec v) := (v[1] \setminus \{x_0\}, v[3] \setminus \{x_0\}, \dots, v[2(n-1)-1] \setminus \{x_0\})$. A vector $\vec v = \langle v_1, \dots, v_{2\ell} \rangle \in V_f^B$ can have $\ell < n - 1$ (e.g., $\vec v_\emptyset$ in Lemma 1.1 at $n = 5$ has $\ell = 3 < 4$), so $v[2(n-1)-1]$ need not exist.
   - **Fix:** Replace $n - 1$ in the upper index by $\min(\ell, n - 1)$ (noting $\ell \ge r + 1$ when $r \le n - 2$ by Step 3, and $\ell \ge n - 1$ when $r = n - 1$ by $\mathrm{IH}(n-1)$(A)).
3. **Theorem 2 conclusion imprecise readout (`PROOF.md` L178):** States *"$\mathrm{IH}^t(n-1)$(A) directly reads $\alpha$ from the singletons preceding $\{x_1\}$ in $\vec v_{\pi_\alpha}$."* When $r = n - 1$, $\mathrm{IH}^t(n-1)$(A) leaves $\{x_0, x_1\}$ unconstrained after position $2(n-1)$: they may merge into $\{x_1, x_0\}$ (so singleton $\{x_1\}$ never occurs) or appear as $\{x_0\}$ then $\{x_1\}$ (so $\{x_0\}$ also precedes $\{x_1\}$). Also, for $r \le n - 2$, $v_{\pi_\alpha}[2r+1] = \{x_1\}$ uses Step 2, not $\mathrm{IH}^t(n-1)$(A) alone.
   - **Fix:** Define $L(\vec v) := (v[1], v[3], \dots, v[2\min(\ell, n-1)-1])$ as in Theorem 1 (citing $\mathrm{IH}^t(n-1)$(A) and Step 2 for $r \le n - 2$): for $r \le n - 2$, $L(\vec v_{\pi_\alpha})$ begins with $(\{x_{a_1}\}, \dots, \{x_{a_r}\}, \{x_1\})$; for $r = n - 1$, $L(\vec v_{\pi_\alpha}) = (\{x_{a_1}\}, \dots, \{x_{a_{n-1}}\})$ never contains $\{x_1\}$.

---

## R1 Minor Non-Blocking Nits (All Resolved in R2 Except Retracted N2)

- **N1 (Draft prose, `PROOF.md` L122):** Contains self-questioning scratchpad wording `"(By choosing initial gaps ... rescaling? Better: ...)"`. Remove the draft question and keep only the clean transitivity argument.
- **N2 (Typo in SMO→DMO/MO proof, `PROOF.md` L26):** Writes `\{i : a_i \ge v\} \subseteq \{i : a_i \ge v\}` instead of `\{i : a_i \ge v\} \subseteq \{i : b_i \ge v\}`.
- **N3 (Raw LaTeX labels and undefined macros, `PROOF.md`):** `\val` (L23, L25, L55), `\deqsm` (L41, L42, L90, L136, L137, L174), `\deq` (L227); unexpanded labels `thm-lb3` (L9), `def-Vf` (L24 → Def. 4.1), `def-minmax` (L25 → Def. 2.16), `thm-sct` (L65 → Thm. 2.8), `obs-transp` (L139 → Obs. 3.7).
- **N4 (Boundary branch in Thm. 1 Step 4, `PROOF.md` L120):** Writes $s'(x_1) - 1 = s(x_{d_k}) - 1 \ge s(x_1) > s(x_1) - 1 = s'(x_{d_k})$, which is the $k + 1 < m'$ case; when $k + 1 = m'$ (i.e. $j = m', k = m' - 1$), $s'(x_1) = s(x_{d_k}) + 1$, giving $s'(x_1) - 1 = s(x_{d_k}) > s'(x_{d_k})$ and $s'(x_1) \le 610n + 1 < s'(x_0)$. Both branches work.
- **N5 (Well-foundedness wording, `PROOF.md` L55):** Parenthetical *"or $\mathbb{N}^{n+1}_{\mathrm{lex}}$ after sorting each odd set ascending"* omits the interleaved set-cardinality tags and $\{0, 1\}$ constants; the full lexicographic space $(\{1..n+1\} \times \mathrm{Val}^{\le n+1}_{\mathrm{asc}} \times \{0, 1\})^{\le n+1}$ is well-founded.
- **N6 ($V_f^0$ vs positive $B$, and normality remark):** `lmcs1000.pdf` Def. 4.1 requires a *positive* integer $B$; Theorem 4 writes $V_f^{m-1}$ ($B = 0$ at $m = 1$, trivially contained in $V_f^1$). `PROOF.md` L14 says *"even entries bounded by $m$"* (looser than $\{0, \dots, m-1\}$ in L215). Also, `TARGET.md` L44 / `PROOF.md` L11 describe $\{\vec v_\alpha\}$ as a *normal* set; this is true (the first differing odd position of $\vec v_\alpha \ne \vec v_\beta$ consists of distinct singletons), though `PROOF.md` omits the one-line check.
- **N7 (`PROOF.md` L250–252 verification-summary precision):** L250 says *"Every witness transition ... for $n = 2..6$"* without noting `verify.py` takes `prefixes[:3]` for $n = 5, 6$ and fixes `b1 = u_list[0]` (sufficient by leaf symmetry). L251 omits that `verify_pi_alpha_sc` slices `perms[:10]` for $m = 4$ and checks only two targets `[p0, tuple(reversed(elems))]`.
- **N8 (`verify.py` internal code/comment hygiene):**
  - L331 comment says `(R_alpha, 0 if R_alpha nonempty)`, while L360 appends `1` (matching `PROOF.md` L145).
  - L761 dead assignment `sp[u] = s[1]` immediately overwritten by L763 `sp[u] = s[1] - 1`.
  - L986 function `tarjan_sccs_rev_topo` implements Kosaraju's algorithm, and L994 says *"iterative-free clean recursion"* although L1020 uses an explicit stack.
  - L1155 `verify_size1_on_states` has unused parameters `nodes`, `vars_map`, `bound`, and the `len(sccs) > 1` branch of `build_size1_rank` (L1073–1085) is never exercised by `check_theorem4()` (and its `(idx, sub_rank[f])` output is incompatible with `verify_size1_on_states`).
- **N9 (Thm. 3 notation, `PROOF.md` L199, L204):** L199 says *"both $\min(\dots) = v > t$ and $\min(\dots) = v'$"* (before relating $v'$ to $t$ in L202–203); L204 reuses $e$ as a count (also Euler's constant in L30).
- **N10 (Minor variable reuse):** `t` is reused as both store and index in L102 and L163; `m` denotes $|U_\alpha|$ in Theorems 1–2 and $|F|$ in Theorem 4.
- **N11 (Omitted third bullet in `TARGET.md` L31):** `lmcs1000.pdf` p. 28 has a third open-problem bullet (*"How can the construction algorithm given in this paper be improved?..."*, also addressed by Ben-Amram 2010 `arXiv:1005.0253`); `TARGET.md` omits it without an ellipsis.
- **N12 (Explicit non-claim on general repeated-variable multisets and cross-orderings):** Add a line in `TARGET.md` / `PROOF.md` noting that repeated-variable multisets on *general* fan-out free SCT (beyond $\mathrm{Star}_n$), cross-pairings (e.g. fan-out free under MO), and non-cardinality-first Dershowitz–Manna MO remain outside the proved theorems.

---

## Line-by-Line Mathematical Audit

- **§0 Combinatorics & Prefix-Freeness (L20–32):** $a(n) = (n-1)! \sum_{k=0}^{n-1} 1/k! = \lfloor e(n-1)! \rfloor$ for $n \ge 2$ verified (remainder is strictly between $0$ and $\frac{1}{n(1-1/n)} = \frac{1}{n-1} \le 1$). Also verified that in $V_f^B$, no evaluated vector can be a proper prefix of another (since odd sets are non-empty and sum to $|\mathrm{Var}(f)| = n + 1$, equal prefixes of multisets enforce equal cardinalities).
- **Lemma 1.1 (`Star_n` upper bound & SCT, L46–67):** Every $\vec v_\alpha \in V_f^1$ is a valid partition with non-empty odd sets and constants in $\{0, 1\}$, and $\{\vec v_\alpha\}$ is normal. All four subcases (1a, 1b, 2a, 2b) produce strict SMO decrease at singleton positions, implying strict DMO decrease. Since the codomain is well-founded, `T_{Star_n}` terminates, so `Star_n` satisfies SCT by `bal09` Theorem 2.8. **Sound.**
- **Theorem 1 (`Star_n` lower bound, L69–128):**
  - Base case $r = 0$ vacuous. In the inductive step ($0 \le r \le n - 2$), $r$ variables are placed so at least $3$ variables remain; hence $A(\pi) = v_\pi[2r+1]$ exists and is non-empty.
  - Step 1 (L89–98): Reverse-order application of $H_{u_m}^x, \dots, H_{u_1}^x$ keeps all $s_k$ positive, distinct, $x_0$-maximal, with $\mathrm{Order}(s_k) = \pi'$ and $x_{a_t}$ fixed ($10(r+\ell) < 50n + \ell \le 51n - 1 < 99n + 1 \le 100n - k$). Forces $A(\pi') \in \{\{x_1\}, \{x_0\}, \{x_1, x_0\}\}$.
  - Step 2 (L100–107): Forward ($H_{b_1}^y$) and backward ($H_{b_1}^x$) transitions verified for all $p \in \{1..m\}$ and $r \in \{0..n-2\}$ (including $r = 0$ where $10(1) - 1 = 9 > 0$). Forces $|A(\pi_b)| = |A(\pi_p)|$, eliminates $\{x_0\}$, maps $\{x_1\} \mapsto \{x_{b_1}\}$ and $\{x_1, x_0\} \mapsto \{x_{b_1}, x_0\}$.
  - Step 3 (L109–113): For $r < n - 2$ ($m \ge 2$), both $\beta \ne \emptyset$ and $\beta = \emptyset$ cases eliminate $\{x_1, x_0\}$ and $\{x_{b_1}, x_0\}$. Note every $\pi_p$ with $\pi_p[r] = 1$ pairs with $\pi_b$ obtained by swapping positions $r$ and $r + 1$ ($\beta = \emptyset$), so $A(\pi_p) = \{x_1\}$ holds universally for $r < n - 2$.
  - Step 4 (L115–122): All three substeps verified; inequalities hold strictly for all $n \ge 3$, $1 \le r' \le n - 2$, $0 \le j \le m'$ (max leaf value $\le 610n + 1 < 9999n \le s(x_0)$; min moved leaf $\ge 499n > 10r'$). Transitivity of $\le_{\mathrm{lex}}$ on $\{0, \dots, B\}^{r'}$ forces $\vec c(\pi_1) = \vec c(\pi_2)$ without concatenating numeric stores.
  - Conclusion (L124–128): Holds once $L(\vec v)$ is truncated at $\min(\ell, n - 1)$ (B3.2). **Sound.**
- **Theorem 2 (`Star_n^t` dual, L132–179):**
  - Upper bound (2) (L145–153): All 4 cases checked; every $\vec w_\alpha \in V_f^1$ is valid and normal; for every $\beta \in \mathcal{A}_n$ and transition, there exists $\alpha \in \mathcal{A}_n$ with $\sigma'(\vec w_\beta) <_{\mathrm{SMO}} \sigma(\vec w_\alpha)$, so $\max_{\alpha} \sigma(\vec w_\alpha)$ strictly drops under MO. **Sound.**
  - Lower bound (1) (L155–178): Steps 1–4 verified (note Step 4 bullet 3 swaps $x_1$ and $x_{d_k}$ under $H_{d_k}^{x,t}$ validly since $s(x_1) > s(x_{d_k})$ gives $s'(x_1) = s(x_{d_k}) < s(x_1)$ and $s'(x_{d_k}) = s(x_1) \le s(x_1)$; values stay $\ge 500n - 10 - 10m' > 100n$ and $s(x_0) \ge 1000n + 98m' > 900n$). Conclusion holds once clarified per B3.3. **Sound.**
- **Theorem 3 (Repeated-variable sharpness on `Star_n`, L182–206):** $\min_{T \subseteq \{2..n\}}$ independently selects $\min(\sigma(x_1), \sigma(x_j))$ per $j \in \{2..n\}$ (works under arbitrary ties). Case 1 ($H_j^x$) drops weakly via SMO on the $(n-1)$-multiset and strictly on $x_0$. Case 2 ($H_j^y$) threshold-counting argument with $d + e \le n - 2$ rigorously forces strict DMO decrease at 1-indexed position $d + e + 1$ even when $x_1$ and $x_0$ increase arbitrarily. Properly scoped to $\mathrm{Star}_n$ only. **Sound.**
- **Theorem 4 (Simultaneously fan-in/out free, L210–237):**
  - Non-empty MTP Lemma (L219–222): Sound (including trivial 1-node 0-edge SCC where $P_1 = P_0 \ne \emptyset$; when $\mathrm{MTP}(\mathcal{G}) = \emptyset$, $f_0$ must have at least one outgoing graph, so $M_1$ is non-empty and $C = M_1 N_1$ is a non-empty cycle with no complete thread; any infinite thread in $C^\omega$ must span an entire copy of $C$).
  - Induction (L224–235): Constant $|P_f| = k \ge 1$, bijectivity of $\phi_G$, zero cross-edges, DAG check when $k = n$, SCC decomposition of $(F, \mathcal{G}_P)$ when $k < n$, trivial 1-node SCC handling, and preservation of positive SCT on $\mathcal{V} \setminus P$ within each non-trivial $C_i$ are all completely sound. Note strict decrease holds under SMO, and because $\le_{\mathrm{SMO}}$ is a partial order, $\sigma'(P_g) \le_{\mathrm{SMO}} \sigma(P_f)$ splits cleanly into equality (tie-broken by subsequent coordinates) or $<_{\mathrm{SMO}}$ (which implies both $<_{\mathrm{DMO}}$ and $<_{\mathrm{MO}}$).
  - Non-SCC extension (L216) matches `bal09` §4.4 (cited as §4.3, B1.3). Runtime bound needs $+ |\mathcal{G}|$ for empty cross-SCC graphs (B3.1). **Sound modulo B1.3 and B3.1.**

---

## Verbatim Verification Output

### 1. Target `verify.py` (R2, final)

Command:
```sh
.venv/bin/python -B -W error -u targets/ben-amram-lee-lmcs2009-sct-ranking-multiset/verify.py
```

Exit code: `0` (zero warnings)

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=10638
STAR_UPPER_OK dmo_checked=336 mo_checked=408 rep_checked=1074
STAR_LOWER_OK a2=2 a3=5 a4=16 a5=65 a6=326
SIZE1_FIOF_OK sct_pairs_n2=29 multi_cases=4 non_scc_cases=1
ALL_CHECKS_PASSED
```
*(R1 output before docstring/Case E edits was identical except `nodes=10552` and without `non_scc_cases=1`.)*

### 2. Independent Clean-Room Sanity Check (`clean_check_bal09.py`)

Written from scratch without reusing code from `verify.py`, covering:
- `a(2..12)` and ordered Bell bound `B_n <= 2 n^{n-1}` for `n = 1..15`.
- Fan-out/fan-in freedom (`n = 2..6`) and idempotent-closure SCT (`n = 2..4`).
- Lemma 1.1 and Theorem 2(2) $V_f^1$ membership, normality (`n = 2..4`), exhaustive all-`(s, sp)` transitions + per-vector SMO witness at `n = 2` (`0..3`), and worst-case transitions at `n = 2` (`0..4`), `n = 3` (`0..3`), `n = 4` (`0..2`), and `n = 5` (all `6! = 720` strict permutations).
- All Theorem 1 and Theorem 2 lower-bound witness transitions for **all** `r`, **all** prefixes `alpha`, **all** `b_1`, and **all** `p` at `n = 2..5`, plus Step 4 paths across **all** ordered pairs `(sigma, tau)` for `m' = 1, 2, 3` with non-empty prefix `alpha'` using the exact constants from `PROOF.md`.
- Theorem 3 `rho_rep` direct and `min_T` descent for `n = 2` (`0..4`), `n = 3` (`0..3`), `n = 4` (`0..2`).
- Theorem 4 clean-room Tarjan + MTP implementation verified on **all** 2-graph pairs for `n = 1` (1 positive SCT), `n = 2` (29 positive SCT), **all** 3-graph triples for `n = 2` (76 positive SCT), **all** 2-graph pairs for `n = 3` (139 partial bijections, 1,695 positive SCT), empty 1-node instance, a 4-node non-SCC instance with empty cross-SCC edge, and `verify.py` Case D (confirming 3-level partition `{0: 3, 1: 3, 2: 3}`), checking both structural SMO and concrete bounded-state SMO/DMO/MO descent.
- Brute-force confirmation at `n = 2` that no single vector in $V_f^B$ ranks $\mathrm{Star}_2$ or $\mathrm{Star}_2^t$ under DMO or MO.

Command:
```sh
.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/44a705d0-93c0-4a11-bdff-27f7779c0849/scratch/bal09/clean_check_bal09.py
```

Exit code: `0`

Verbatim stdout:
```text
SEQ_OK a2..6=[2, 5, 16, 65, 326] B1..6=[1, 3, 13, 75, 541, 4683]
DEG_SCT_OK
UB_OK n2_all_pairs=1616 wc_cnt=15122
LB_WITNESS_OK wit_cnt=962 step4_pairs=1320
REP_OK rep_cnt=1662
THM4_OK n1_pairs=1 n2_pairs=29 n2_triples=76 n3_pairs=1695 caseD_levels={0: 3, 1: 3, 2: 3}
OPT_N2_OK
CLEAN_ROOM_ALL_OK
```

---

## Scope and Non-Claims

- This audit checks mathematical soundness, source fidelity, and verification accuracy for §8 Bullet 1; it does **not** constitute external peer review and does **not** include a Lean 4 formalization.
- §8 Bullet 2 (general SCT ranking complexity) is credited to Ben-Amram (*LMCS* **6**(3:2), 2010, `arXiv:1005.0253`) and is not claimed as a new result; §8 Bullet 3 (algorithmic construction time) is likewise not claimed.
- The lower bounds in Theorems 1 and 2 hold within Ben-Amram and Lee's formal VSO + $V_f^B$ (non-repeating subset partitions) framework under cardinality-first DMO (fan-out free) and cardinality-first MO (fan-in free), per `bal09` Defs. 2.16, 4.1, and 6.2. They do **not** rule out $2^{O(n)}$-size ranking functions under: (a) repeated-variable multisets for *general* fan-out free SCT (Theorem 3 handles $\mathrm{Star}_n$ only), (b) cross-pairings such as fan-out free + MO (not proved here, though `n = 2` is checked), (c) non-cardinality-first Dershowitz–Manna multiset order, or (d) non-VSO / free-form program representations (`bal09` §6.5).
- Novelty verification in this audit consisted of targeted web searches and inspection of `arXiv:1005.0253`; it did not re-query Crossref/OpenAlex/Semantic Scholar citation APIs or read `notes/`.
