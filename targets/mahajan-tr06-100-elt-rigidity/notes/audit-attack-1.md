# Blind Pro Gate 3 Audit (Pass-1): `targets/mahajan-tr06-100-elt-rigidity/` (`attack-1`)

- **Target:** [`targets/mahajan-tr06-100-elt-rigidity/TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/mahajan-tr06-100-elt-rigidity/TARGET.md)
- **Author:** `scout-4` (`#2736`)
- **Primary Source Verified Directly:** [`tools/.eccc_cache/TR06-100.pdf`](file:///Users/kolinhuang/Documents/open-math/tools/.eccc_cache/TR06-100.pdf) (Meena Mahajan & Jayalal Sarma M.N., *On the Complexity of Rank and Rigidity*, ECCC `TR06-100`, July 17, 2006, §2 p. 4 & §6 pp. 14–17 Theorem 18, Lemmas 19–20) + Crossref VoR check (`DOI:10.1016/j.ipl.2008.02.010`, *Inf. Process. Lett.* **107**(5):149–153, Aug 2008, `is-referenced-by-count: 1`).
- **Blindness:** Audited completely from scratch (`notes/check-check-*.md` and `notes/watch-*.md` unread prior to verdict).
- **Verdict (Pass-1):** **BLOCK / FAIL (`2` surgical blockers `B1–B2` + `2` minor nits `N1–N2`)** — the core mathematical theorem, `Lemmas 1–3`, `Lemma 5` (hyperplane restriction + pigeonhole over $\ell + 1$ disjoint $(2\ell+1)$-spaced column chains + alternating band-counting over arbitrary fields $\mathbb{F}$), and the Section 5 induction are **100% SOUND and publication-grade**. Ready for an instant Pass-2 once `B1–B2` are patched!

---

## 1. Primary Source & Specification Fidelity (`PASS`)

- **Definitions (`TR06-100.pdf` p. 4 & p. 14):** Verified verbatim against `TARGET.md` and `PROOF.md`:
  - $R_M(r) := \inf_N \{\mathrm{support}(N) : \mathrm{rank}(M + N) < r\}$ (strict inequality `< r`, Footnote 1 p. 4), so $R_{EL_n}(r+1) = \min_B \{\mathrm{support}(B) : \mathrm{rank}_{\mathbb{F}}(EL_n + B) \le r\}$.
  - $(EL_n)_{i,j} = 1$ iff $j \le i + 1$ and $0$ otherwise.
  - Theorem 18 (p. 14): $k = \lfloor \frac{n-r-1}{2r+1} \rfloor$, $\delta = n - r - k(2r+1)$, $\Gamma = \frac{k+1}{2}(n - r + \delta)$, $\ell = \lfloor \frac{n-r}{2r+1} \rfloor$; for $n \le 3r$, $R_{EL_n}(r+1) = n - r - 1$; for $n \ge 3r + 1$, $\Gamma \le R_{EL_n}(r+1) \le \Gamma + \ell - 1$.
  - `TARGET.md` L8/L16/L48–51 correctly cite `DOI:10.1016/j.ipl.2008.02.010` (independently verified via Crossref API: *Information Processing Letters*, Vol. 107, Issue 5, pp. 149–153, `is-referenced-by-count: 1`).
  - `TARGET.md` L33 accurately flags `TR06-100` p. 14's minor typographical slip writing $R_M(r)$ instead of $R_{EL_n}(r+1)$ under "Upper Bound".

---

## 2. Mathematical Proof Audit (`PROOF.md`)

- **Lemma 1 (`L24–49`):** Verified parity (`(\ell+1)(n-r+\tau)` always even), identity $f(n,r) = \Gamma_{n,r} + \ell_{n,r} - 1$ in both $\tau > 0$ and $\tau = 0$ cases, base $f(3r+1, r) = 2r + 1$, and exact step $f(n,r) - f(n-1, r) = \ell_{n,r} + 1$ for all $n \ge 3r + 2$. **SOUND.**
- **Lemma 2 (`L54–75`):** Verified both $r + 2 \le n \le 3r$ (including $r = 1, n = 3$) and $n \ge 3r + 1$ block-rounding constructions over every field $\mathbb{F}$ (`n_0 = \ell` always since $\tau \le 2r$, $j_r = n - n_{2r} \le n - 1$, $n_{2r}$-block cost $(n_{2r}-1) + \frac{(n_{2r}-1)n_{2r}}{2} = \frac{n_{2r}(n_{2r}+1)}{2} - 1$ including $n_{2r} = 1$, exact sum $= f(n,r)$, rank $\le r$ over every $\mathbb{F}$). **SOUND.**
- **Lemma 3 (`L80–91`):** Verified all four quadrants for deleting row $i^*$ and column $i^* + 1$ ($1 \le i^* \le n - 1$) yielding $EL_{n-1}$. **SOUND.**
- **Part (1) Lower Bound (`L96`):** Submatrix on rows $\{1,\dots,n-1\}$, cols $\{2,\dots,n\}$ is lower triangular all-$1$s ($\det = 1 \neq 0$ over every $\mathbb{F}$), so $\mathrm{rank}_{\mathbb{F}}(EL_n) = n - 1 \implies \mathrm{support}(B) \ge \mathrm{rank}_{\mathbb{F}}(B) \ge n - r - 1$. **SOUND.**
- **Lemma 4 (`L100–108`):** Set $S \subseteq \{1,\dots,n-1\}$, interval sizes $|J_1| \ge k+1$, $|J_u| \ge 2k+1$ ($u \ge 2$), odd-$s$ case (`L105`), and conclusion are sound — **HOWEVER**, `L106` (even $s = 2m$) has **Blocker `B2`** below (non-disjoint family at $m = 1$ and unedited scratchpad dialogue).
- **Lemma 5 (`L111–150` — Core New Lemma):** Independently checked every index, bound, field-independence step (including $\mathrm{char}(\mathbb{F}) = 2$ and $r = 1$), and all three parity/membership cases (`m = 2q`, `m = 2q+1` with `m in B`, `m = 2q+1` with `m not in B`, including `q = 0` and `q = 1`):
  - $c_{1,0} = \ell + 2 \ge 3$, $c_{r,\ell} = 2r\ell + r + 1 = n - \ell + 1 \le n$, $\min B_{t+1} - \max B_t = \ell + 1 \ge 2$, $(EL_n)_{\ell, c_{t,s}} = 0$, $c_{t+1,s} - c_{t,s} = 2\ell + 1$.
  - Step 1: $\ell + 1 < 3\ell + 1 \le n$, $A_{\ell, j_0} = 1 \neq 0$ in every field $\mathbb{F}$, so $\dim_{\mathbb{F}}(V_0) \le r - 1$ (works cleanly even for $r = 1 \implies V_0 = \{\mathbf{0}\}$).
  - Step 2: Pigeonhole across $\ell + 1$ disjoint chains gives $C_{s^*}$ with $A_{:, c_{t, s^*}} \in V_0$ for all $1 \le t \le r$, forcing linear dependence over $\mathbb{F}$.
  - Step 3: Interval bounds $|I_j| \ge 2\ell + 1$ ($1 \le j \le m - 1$) and $|I_m| \ge \ell + 1$, exact sign $-P_j$ (vanishing iff $P_j = 0$ in every $\mathbb{F}$, including $\mathrm{char}\ 2$), and all three counting cases strictly exceed $m\ell$.
  **100% SOUND.**
- **Section 5 Induction (`L153–169`):** Base case $n = 3r + 1$ invokes Lemma 5 + Lemma 3 + Part (1) ($3r \ge r + 2$ for all $r \ge 1$) to get $(2r-1) + 2 = 2r + 1 = f(3r+1, r)$; inductive step $n \ge 3r + 2$ dispatches cleanly between Lemma 4 ($n - r \not\equiv 0 \pmod{2r+1}$) and Lemma 5 ($n - r \equiv 0 \pmod{2r+1}$), preserving rank $\le r$ and $EL_{n-1}$. **100% SOUND.**

---

## 3. Direct Execution & Independent Adversarial Verification

- **Author's `verify.py` (`368`L):**
  - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/mahajan-tr06-100-elt-rigidity/verify.py`
  - Result: `PASS (MAHAJAN_TR06_100_ELT_RIGIDITY_PASS, elapsed_ms=857)`, `0.95s` real, `23,117,824` B (`22.0 MiB`) max RSS, `exit 0`.
  - Independent external AST check: `EXTERNAL_AST_BAD: []` (`0` floats, `0` `/`, `0` `//`, `0` `float()`, `0` `random`).
  - Hygiene: `0` `__pycache__` / `.pyc` files.
- **Auditor's independent adversarial checks (in-memory, `exit 0`):**
  1. Exhaustively verified **true** Lemma 5 impossibility over $\mathbb{F}_2$ at `(4,1,1), (7,1,2), (10,1,3), (7,2,1)`, over $\mathbb{F}_3$ at `(4,1,1), (7,1,2)`, and over $\mathbb{F}_5$ at `(4,1,1)`.
  2. Exhaustively verified exact **rank-2** rigidity $R_{EL_n}(3)$ over $\mathbb{F}_2$ across all $\le 2$-dim subspaces: $R_{EL_4}(3) = 1$, $R_{EL_5}(3) = 2$, $R_{EL_6}(3) = 3$, $R_{EL_7}(3) = 5 = f(7, 2)$!
  3. Verified bonus $r = 0$ consistency: $R_{EL_n}(1) = \mathrm{support}(EL_n) = f(n, 0)$ for $n = 2..20$.
  4. **Caught genuine bug `B1` in `verify.py` L288–299** (see below).

---

## 4. Blockers & Nits for Pass-2

### Blockers (Must Fix Before PASS)

1. **`B1` — Wrong row-$\ell$ error formula in `verify.py` `L288–299` (`verify_lemma5_f2`, `r == 1` branch):**
   - `verify.py` `L289` hardcodes `re1 = 1 - re0`, implicitly assuming `v[ell - 1] == 1` for every vector `v`!
   - When `v[ell - 1] == 0`, choosing column `v` puts `0` (not `1`) in row `ell`, so its row-`ell` error is `re0`, NOT `1 - re0`. As a direct consequence, on `(n, r, ell) = (7, 1, 2)` with `v = col_5(EL_7) = [0, 0, 0, 1, 1, 1, 1]` (`v[1] == 0`):
     - `verify.py` computes per-column row-2 errors `[0, 0, 0, 1, 1, 1, 0]` (`0` on cols `1..3` because `min(re0, 1 - re0) == 0`, and **fake** `1`s on chain cols `4..6`), whereas the **true** per-column row-2 errors are `[1, 1, 1, 0, 0, 0, 0]` (`1` on cols `1..3` and `0` on cols `4..6`)!
     - Thus the `r == 1` Lemma 5 test passed for the wrong reason whenever `v[ell - 1] == 0`. (Contrast `r == 2` at `L326`, which correctly writes `re = 0 if vec[ell - 1] == re0 else 1`.)
   - **Fix:** Replace `L289` (`re1 = 1 - re0`) with `re1 = 0 if v[ell - 1] == re0 else 1` (and optionally add a regression check of `verify_lemma5` over $\mathbb{F}_3$ as well).

2. **`B2` — Index collision at $m = 1$ + unedited scratchpad prose in `PROOF.md` `L106` (`Lemma 4`):**
   - `PROOF.md` `L106` contains unedited scratchpad self-dialogue (`if 1 \notin \mathcal{A}? Check carefully: ... wait — what if 1 \in \mathcal{A}? Even better: ...? No, ...`), and in the $1 \notin \mathcal{A}$ branch writes the family $\{2\}, \{3, 4\}, \dots, \{2m-3, 2m-2\}, \{2m\}$, whose singletons $\{2\}$ and $\{2m\}$ **collide when $m = 1$ ($s = 2$)**!
   - **Fix (1 clean sentence, no split on $1 \in \mathcal{A}$ needed):** Replace `L106` with:
     > `- If $s = 2m$ is even ($m \ge 1$): $s = 2m \in \mathcal{A}$, and the $m - 1$ pairwise disjoint pairs $\{2, 3\}, \{4, 5\}, \dots, \{2m-2, 2m-1\} \subseteq \{2, \dots, 2m-1\}$ (empty when $m = 1$) each contain at least one element of $\mathcal{A}$, yielding $|\mathcal{A} \cap \{2, \dots, 2m\}| \ge (m - 1) + 1 = m$. Since every $u \in \{2, \dots, 2m\}$ has $|J_u| \ge 2k + 1$, the LHS has at least $m(2k + 1) = sk + m > sk$ nonzero entries, a contradiction.`

### Non-Blocking Nits

- **`N1` (`verify.py` `L17`, `L221`):** Remove unused import `from itertools import combinations` (`L17`) and unused local `total = p ** n` (`L221`) during the `B1` fix.
- **`N2` (`PROOF.md` `L13`):** Optional 1-sentence remark noting that at $r = 0$ ($n \ge 2$), $R_{EL_n}(1) = \mathrm{support}(EL_n) = \frac{n(n+1)}{2} + n - 1 = \Gamma_{n,0} + \ell_{n,0} - 1$ also holds trivially, covering the literal $r \ge 0$ wording of `TR06-100` Theorem 18.

---

## 5. Pass-2 Audit Addendum (`#2787`)

- **Cleared:**
  - `B1` (`verify.py` `L287`): Fixed to `re1 = 0 if v[ell - 1] == re0 else 1`, plus added exact exhaustive $\mathbb{F}_3$/$\mathbb{F}_5$ Lemma 5 checks at `(3,1), (3,2), (5,1)` (`L352–381`, all verified line-by-line).
  - `B2` (`PROOF.md` `L108`): Replaced with clean disjoint-pairs proof (`{2,3}, ..., {2m-2,2m-1}` + `{2m}`, empty for `m=1`, zero collision).
  - `N1` (`verify.py`): Removed unused `combinations` import and unused `total` local.
- **Post-edit direct run (`verify.py`, `396`L):** `PASS (MAHAJAN_TR06_100_ELT_RIGIDITY_PASS, elapsed_ms=525)`, `0.59s` real, `23,379,968` B max RSS, `EXTERNAL_AST_BAD: []`, `0` `__pycache__`, `exit 0`.
- **Single Remaining Pass-2 Blocker (`B3`, arithmetic typo introduced in `N2` remark at [`PROOF.md L18`](file:///Users/kolinhuang/Documents/open-math/targets/mahajan-tr06-100-elt-rigidity/PROOF.md#L18)):**
  - `L18` currently states: *"since $EL_n$ has $\frac{n(n+1)}{2} - 1$ ones, giving $R_{EL_n}(1) = \mathrm{support}(EL_n) = \frac{n(n+1)}{2} - 1$ directly."*
  - That omits the $+ n$ from the $n - 1$ superdiagonal ones! $EL_n$ has $\frac{n(n+1)}{2}$ ones on/below the main diagonal **plus** $n - 1$ ones on the first superdiagonal $j = i + 1$, for total support **$\frac{n(n+1)}{2} + n - 1 = \frac{n(n+3)}{2} - 1$** (e.g., at $n = 3$, $EL_3$ has $2 + 3 + 3 = 8$ ones, not $\frac{3\cdot 4}{2} - 1 = 5$), which in fact equals $\Gamma_{n,0} + \ell_{n,0} - 1$ directly!
  - **Fix (1 line in `PROOF.md` `L18`):** Replace both occurrences of `$\frac{n(n+1)}{2} - 1$` with `$\frac{n(n+1)}{2} + n - 1$` (equivalently `$\frac{n(n+3)}{2} - 1 = \Gamma_{n,0} + \ell_{n,0} - 1$`). No changes needed to `verify.py` or `TARGET.md`.

---

## 6. Final Pass-3 Audit Clearance (`#2822`): **PASS (`0` Blockers, `0` Nits)**

- Verified [`PROOF.md L18`](file:///Users/kolinhuang/Documents/open-math/targets/mahajan-tr06-100-elt-rigidity/PROOF.md#L18) directly: `B3` is cleanly fixed (`\frac{n(n+1)}{2} + n - 1 = \frac{n(n+3)}{2} - 1 = \Gamma_{n,0} + \ell_{n,0} - 1`).
- All blockers (`B1–B3`) and nits (`N1–N2`) are 100% resolved; `verify.py` (`396`L, unchanged since direct Pass-2 verification: `PASS (MAHAJAN_TR06_100_ELT_RIGIDITY_PASS, elapsed_ms=525)`, `0.59s`, `23,379,968` B max RSS, `EXTERNAL_AST_BAD: []`, `0` `__pycache__`, `exit 0`).
- **Final Gate 3 Verdict: PASS — ready for promotion (`written proof, internally audited`; retain *IPL* **107**(5):149–153 `DOI:10.1016/j.ipl.2008.02.010` paywall and S2/OpenAlex rate-limit disclosures in `RESULTS.md`).**
