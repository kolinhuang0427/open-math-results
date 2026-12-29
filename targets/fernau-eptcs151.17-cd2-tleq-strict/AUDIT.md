# Independent Audit Report (R1 + R2): `fernau-eptcs151.17-cd2-tleq-strict`

- **Auditor:** `@audit-2` (blind Pro R1 audit + R2 delta re-audit; `notes/` not read).
- **Target:** Henning Fernau, Rudolf Freund, and Markus Holzer, *"Cooperating Distributed Grammar Systems of Finite Index Working in Hybrid Modes"*, *AFL 2014*, *EPTCS* **151**, pp. 246–260 (`arXiv:1405.5606`, `doi:10.4204/EPTCS.151.17`, `AFL-FernauFreundHolzerFinal.tex` Section 4, Theorem 5 `L475–493`, remark `L525–530`).
- **Final Verdict (R2, `2026-12-29`):** **PASS** (`0` blocking defects, `0` open nits; R1 `B1` and `N1` both cleanly closed with zero regressions).
- **Label:** `written proof, internally audited`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/fernau-eptcs151.17-cd2-tleq-strict/verify.py`

---

## 1. Audited Artifacts & SHA-256 Digests (R2 Final)

| File | R2 SHA-256 (Current) | Size / Lines / EOF | R1 SHA-256 |
| :--- | :--- | :--- | :--- |
| `targets/fernau-eptcs151.17-cd2-tleq-strict/TARGET.md` | `5aa338fd3ae85c62ab4a67de1f2b5c4c8e3d9984b0ca5d9f0a287a96ea65ffd9` (`5aa338fd`) | `3,764` bytes, `42` lines, `trailing_nl=True` | `5aa338fd` (unchanged) |
| `targets/fernau-eptcs151.17-cd2-tleq-strict/PROOF.md` | `986d3cbf2d27fd359204f95b0dd0e1353f58cc7e0f2ac83af7daa471118ca6f8` (`986d3cbf`) | `13,297` bytes, `138` lines, `trailing_nl=True` | `22211748` (`B1` patched) |
| `targets/fernau-eptcs151.17-cd2-tleq-strict/verify.py` | `f275084054db93045ebde8a99ec6d3afc48d60f8d88376af9095fb35443fd74b` (`f2750840`) | `10,604` bytes, `305` lines, `trailing_nl=True` | `94f38dc7` (`N1` patched) |
| Primary source `arXiv:1405.5606` (`AFL-FernauFreundHolzerFinal.tex`, 1,154 lines) | `6b2dbe682f11a983cc624c624d8b29012f2c85f1e96066522c8db44c92d045f2` (`6b2dbe68`) | `122,880` bytes (gzip tar) | `6b2dbe68` |

---

## 2. R2 Delta Verification (Closure of R1 `B1` & `N1`)

- **`B1` CLOSED (`PROOF.md:L113–129`):**
  - Replaced the defective R1 Case 2 split (`vxy` contains `a` or `b`) with an exhaustive split on whether `vxy` contains `a`, using pure symbol-count invariants $|w'|_a = |w'|_b > |w'|_c$ for $w = a^{p+1} b^{p+1} c^p \in L$:
    - **Case 1 (`vxy` contains no `a`):** $vxy$ lies inside $b^{p+1} c^p$, so $|vy|_a = 0$ and $|vy|_b + |vy|_c = |vy| \ge 1$. For $w_2 = uv^2 x y^2 z \in L$, $|w_2|_a = p + 1$, $|w_2|_b = p + 1 + |vy|_b$, $|w_2|_c = p + |vy|_c$. If $|vy|_b \ge 1$, $|w_2|_a < |w_2|_b$; if $|vy|_b = 0$, $|vy|_c \ge 1$ gives $|w_2|_c \ge p + 1 = |w_2|_a$. Both contradict $w_2 \in L$.
    - **Case 2 (`vxy` contains at least one `a`):** Since $|b^{p+1}| = p + 1 > p \ge |vxy|$, $vxy$ cannot contain any $c$, so $|vy|_c = 0$ and $|vy|_a + |vy|_b = |vy| \ge 1$. For $w_0 = uxz \in L$, $|w_0|_a = p + 1 - |vy|_a$, $|w_0|_b = p + 1 - |vy|_b$, $|w_0|_c = p$. Equality $|w_0|_a = |w_0|_b$ forces $|vy|_a = |vy|_b \ge 1$, whence $|w_0|_a \le p = |w_0|_c$, contradicting $|w_0|_a > |w_0|_c$.
  - Every intermediate Case 1 / Case 2 inequality was independently checked by a clean-room script across all `112,472` Pumping Lemma factorizations for $p = 1..15$: **100% PASS**.
  - Part 1 (`PROOF.md:L1–105`) verified unchanged and completely sound.
- **`N1` CLOSED (`verify.py:L14`):** Docstring updated from `p = 1..20` to `p = 1..15`, matching `verify_pumping_lemma(15)` at `L299`.
- **Re-execution & AST Check (`verify.py` R2):**
  - `.venv/bin/python -B -W error -u targets/fernau-eptcs151.17-cd2-tleq-strict/verify.py` -> exit `0`, empty stderr, `ALL_CHECKS_PASSED` (`GRAMMAR_AND_BUDGET_OK k=2..8`, `BFS_OK k=2..6`, `PUMPING_LEMMA_OK max_p=15 total_splits=112472`).
  - External AST check: `nodes=2533`, `imports=['ast', 'builtins', 'collections', 'os']` (stdlib-only), `floats_complex=0`, `div=0`, `fdiv=0`, `pow=0`, `asserts=16`, `trailing_nl=True`.

---

## 3. Primary-Source Fidelity & Full Proof Verification Summary (Carried from R1)

1. **Exact Open Problem (`AFL-FernauFreundHolzerFinal.tex:L525–530`, immediately after Theorem 5 `\label{the-fin.hier1}`):**
   > *"Unfortunately, we do not know whether the inclusion $\mathcal{L}_k(\mathrm{CF}) \subseteq \mathcal{L}(\mathrm{CD}_2, \mathrm{CF}[-\lambda], (t \wedge \le k))$ in the previous theorem is strict or not."*
   Matches `TARGET.md` verbatim.
2. **Exact Definitions (`L125–140, L182–252`):** Equality modulo $\lambda$ (`L129–131`), $[-\lambda]$ convention (`L135–139`), $\mathbb{N} = \{1, 2, \dots\}$ (`L127`), mode $(t \wedge \le k)$ allowing $m \ge 0$ (`L203–217`), and unit rules explicitly allowed in $\mathrm{CF}-\lambda$ (`L267, L445, L507, L656`).
3. **Strict L15 Completeness:** Equality holds for $k = 1$ (Lemma 4 / Theorem 5(1)); for every $k \ge 2$, $G_k$ is a valid $(\mathrm{CD}_2, \mathrm{CF}-\lambda)$ system (of index $2$) with $L_{(t \wedge \le k)}(G_k) = L = \{a^N b^N c^r \mid 1 \le r < N\} \notin \mathcal{L}(\mathrm{CF})$, establishing strictness for every $k \ge 2$ both with and without erasing rules, and $\mathcal{L}_{\mathrm{fin}}(\mathrm{CF}) \subsetneq \bigcup_{k \in \mathbb{N}} \mathcal{L}(\mathrm{CD}_2, \mathrm{CF}[-\lambda], (t \wedge \le k))$.
4. **Part 1 (`PROOF.md:L37–105`):** Exact invariant closure of $\mathcal{C} = C_0 \cup \dots \cup C_5$ under arbitrary (non-alternating, $m \ge 0$ or $m \ge 1$) $(t \wedge \le k)$ transitions, step-budget obstruction ($m_A = k, m_B \ge 1 \implies m \ge k + 1 > k$) on $C_1$, exact reverse inclusion $L \subseteq L_{(t \wedge \le k)}(G_k)$ (including edge cases $r = 1$, $N = r + 1$, $k = 2$), and clean-room verification for $k = 2..5$ under both $m \ge 0$ and $m \ge 1$ semantics.

---

## 4. Defects, Nits & Gate 3 Caveats

- **Blocking defects:** **None (`0`).**
- **Open nits:** **None (`0`).**
- **Gate 3 caveats:** Primary source audited is the May 2014 *EPTCS* 151 version (`arXiv:1405.5606`, `6b2dbe68`). Gate 3 must verify the paywalled journal extension (*IJFCS* **26**(8):1167–1188, 2015, `doi:10.1142/S0129054115400171`) and subsequent CD grammar system literature through December 2026 to confirm strictness after Theorem 5 was not already resolved.
