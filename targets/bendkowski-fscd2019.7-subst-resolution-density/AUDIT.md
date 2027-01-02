# Independent Blind Audit — Pass 2

- **Target:** `targets/bendkowski-fscd2019.7-subst-resolution-density/`
- **Verdict:** **PASS** (`0` blockers, `0` minor nits)
- **Prior Pass:** Pass 1 `NEEDS_REVISION` (`1` blocker, `4` minor nits; prior `AUDIT.md` SHA8 `44d14cbf`)
- **OpenAlex credits used:** `0`

## 1. Audited Artifacts & Exact Digests

| File | SHA-256 (first 8) | Full SHA-256 | Size / Lines | Notes |
| --- | --- | --- | --- | --- |
| `TARGET.md` | `659ad1c7` | `659ad1c75a7ff090310807b01ee7dc9ffa41916c46e1268da49539913b498f67` | `5,610` B / `42` lines | Patched B1 (L28), N1 (L21–22), updated `verify.py` metadata (L32) |
| `PROOF.md` | `acd77137` | `acd7713705f1729f1dc0bb6dd30b71963975fa30c2c0c46c7c749df3058bcf82` | `24,528` B / `186` lines | Patched B1 (L42, L153), N1 (L7), N2 (L180), N3 (L52), N4 (L169), `verify.py` metadata (L9, L175) |
| `verify.py` | `f01a09ad` | `f01a09ad39897c5084c0656461427294677cdbaffdcc276b88dda3f4749f1f4a` | `20,937` B / `583` lines | Patched N2 (L522 comment); `5,705` AST nodes, `0` floor-division ops |

## 2. Primary Source Verification (Confirmed from Pass 1)

- **Compiled VoR PDF:** Maciej Bendkowski, *"Towards the Average-Case Analysis of Substitution Resolution in $\lambda$-Calculus"*, *4th International Conference on Formal Structures for Computation and Deduction (FSCD 2019)*, *LIPIcs* **131**, Article No. 7, pp. `7:1–7:21` (2019), `doi:10.4230/LIPIcs.FSCD.2019.7`, PDF SHA-256 `dcb982704ff720f3232dd49ef489df94a1fe0e4b912aaa51d58e59775ce4df07` (`631,322` bytes, all 21 pages verified visually via `page_image`).
- **License:** Page 1 (`7:1`) footer prints *"© Maciej Bendkowski; licensed under Creative Commons License CC-BY"*, and the embedded PDF XMP metadata encodes `creativecommons.org/licenses/by/3.0/` (`CC BY 3.0` confirmed).
- **Problem statement & formal setup:** Conjecture (20) (Section 8, p. `7:15`), grammar (Figure 1a, p. `7:3`; Example 2.7, p. `7:5`), all seven $\upsilon$-rules without `(Beta)` (Figure 1b, p. `7:3`), termination (Section 2.1, pp. `7:3–7:4`), leftmost-outermost strategy and reduction grammars $\mathcal{G}_k$ (Sections 3–5, Table 1, Example 5.10, Appendix B), natural additive size notion (Figure 5, p. `7:11`), and generating functions / existence of $\mu_k$ (Propositions 6.2–6.4, Theorem 6.5, Remark 6.7, Figure 6, Appendix C) all match verbatim.

## 3. Pass-2 Verification of Pass-1 Findings

### B1 (Pass-1 Blocker) — RESOLVED COMPLETELY

- **`PROOF.md` lines 40–42 (Definition 1 Condition 2):** Now explicitly requires that *"no strict ancestor of that subterm $(S^r\underline{0})[\square/]$ along the path from the root of $C[\square]$ to $\square$ has the form $(S^{r'}\underline{0})[t/]$ with $r' \ge 1$ and $t$ containing $\square$ (equivalently, no ancestor along the root-to-$\square$ path has the form $(S^{r'}\underline{0})[t/]$ with $r' \ge 1$ and $t \neq \square$ strictly containing $\square$)"*. The literal self-contradiction is completely eliminated, and $(S\underline{0})[\square/] \in \mathcal{P}$ as well as Lemma 2's 7-case decomposition hold strictly under the stated definition.
- **`PROOF.md` line 153 (Theorem 1 disjointness):** Aligned cleanly (*"a closure $(S^r\underline{0})[t/]$ ($r \ge 1$) in $C_2$ whose slash argument $t$ strictly contains $p_2$ (i.e., $t \neq \square$), sitting strictly above $C_2$'s own shielding subterm along the root-to-$p_2$ path and contradicting minimality condition 2 of Definition 1 for $C_2$"*).
- **`TARGET.md` line 28:** Updated consistently to specify *"no strict ancestor of that subterm $(S^r\underline{0})[\square/]$ having the form $(S^{r'}\underline{0})[t/]$ with $r' \ge 1$ and $t$ containing $\square$"*.

### N1 (Pass-1 Minor Nit) — RESOLVED COMPLETELY

- Both `TARGET.md` (lines 21–22) and `PROOF.md` (line 7) now restore `"in a random $\lambda\upsilon$-term of size $n$"` verbatim from the VoR PDF (p. `7:15`), and `TARGET.md` line 21 includes `\tag{20}`.

### N2 (Pass-1 Minor Nit) — RESOLVED COMPLETELY

- Both `verify.py` (line 522) and `PROOF.md` (line 180) now accurately record that Negative Control 3 uses two distinct minimal contexts of size `10` colliding at `n = 11 <= 2 * 10`.
- `TARGET.md` (line 32) and `PROOF.md` (lines 9 and 175) accurately update `verify.py`'s digest (`f01a09ad`) and byte size (`20937`).

### N3 (Pass-1 Minor Nit) — RESOLVED COMPLETELY

- `PROOF.md` line 52 (Lemma 1(2)) now explicitly states the redex-existence biconditional (*"$t$ has a $\upsilon$-redex if and only if $t[\star \mapsto u]$ does"*), making Lemma 1(3)'s induction step fully self-contained from the statement of Part 2.

### N4 (Pass-1 Minor Nit) — RESOLVED COMPLETELY

- `PROOF.md` line 169 (Remark after Theorem 1) was independently re-derived for arbitrary positive additive constructor weights $w_0, w_S, w_\lambda, w_A, w_C = |[\cdot]|, w_/ = |/|, w_\Uparrow, w_\uparrow \in \mathbb{Z}_{\ge 1}$:
  $$\Phi_T(z, T) = N(z) + z^{w_\lambda} T + z^{w_A} T^2 + z^{w_C} T \cdot \frac{z^{w_\uparrow} + z^{w_/} T}{1 - z^{w_\Uparrow}}, \qquad A(z) = \partial_T \Phi_T(z, T(z)) - z^{w_C + w_/} N_+(z).$$
  Hence $1 - A(z) = (1 - \partial_T \Phi_T(z, T(z))) + z^{|[\cdot]| + |/|} N_+(z) \to \zeta^{|[\cdot]| + |/|} N_+(\zeta) > 0$ as $z \to \zeta^-$ whenever $1 - \partial_T \Phi_T(z, T(z)) \to 0$ and $N_+(\zeta) > 0$ (with $\zeta < 1$ guaranteed by positive additive weights), giving $P(z) = \frac{z^{|[\cdot]| + |/|} N_+(z)}{1 - A(z)} \to 1$. Together with the explicitly stated hypotheses (existence of $\mu_k$, $|\mathcal{T}_{n-c}|/|\mathcal{T}_n| \to \zeta^c$, and analyticity of $P(z)$ on $|z| < \zeta$), the updated remark is exact and introduces zero new inaccuracies.

## 4. Verification Script Re-Execution & Determinism (`verify.py`, SHA8 `f01a09ad`)

- Executed `.venv/bin/python -u -B -W error targets/bendkowski-fscd2019.7-subst-resolution-density/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
  - `RC=0` for both seeds, empty stderr, byte-identical stdout (`263` bytes).
  - Zero `__pycache__` directories created.
- Independent AST inspection confirms:
  - `5,705` AST nodes, imports strictly `['ast', 'signal', 'sys']`.
  - `0` `ImportFrom`, `0` import aliases, `0` `FloorDiv` (`//`), `0` `Div` (`/`), `0` `Pow` (`**`), `0` float/complex literals, `0` `pow`/`random`.
  - Exactly `1` `open()` call (on `__file__`, line 50) and `signal.alarm(30)` present (line 572).

## 5. Hygiene & Formatting Check

- **Internal/process leakage:** Clean across `TARGET.md` (exempt YAML frontmatter only), `PROOF.md`, and `verify.py`.
- **Math delimiters:** Balanced across all files (`TARGET.md`: `$$=2`, `$=148`; `PROOF.md`: `$$=54`, `$=928`).
- **Workspace cleanliness:** Zero `__pycache__` directories and zero stray temporary files in the target directory.

## 6. Final Verdict

**PASS** (`0` blockers, `0` minor nits). All definitions, lemmas, Theorem 1, citations, remarks, and deterministic verification checks are completely sound and ready to accept.
