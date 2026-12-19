# Blind Adversarial Audit Report — `targets/don-zantema-1812.04050-open2` (Pass 2 — PASS)

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS` (Pass 2 — `0` blocking defects; Pass-1 `B1` and `M1`–`M3` all verified resolved; `1` trivial parenthetical nit `M1'` on `PROOF.md` L182 outside `n ≥ 10`)**
- **Files audited (blind):**
  - Primary source: Henk Don and Hans Zantema, *"Counting symbol switches in synchronizing automata"*, `arXiv:1812.04050v1` (10 Dec 2018; *JALC* 24(2–4):253–286, 2019), `tools/.arxiv_cache/eprint/1812.04050/swc_arxiv.tex` (L116–126, L227–255, L1263–1316, L1884–1898).
  - Updated target & proof: `targets/don-zantema-1812.04050-open2/TARGET.md`, `targets/don-zantema-1812.04050-open2/PROOF.md` (194 lines, incl. new §3a Proposition 2).
  - Independent checker: `targets/don-zantema-1812.04050-open2/notes/check-c-chk-2.md` & re-executed `notes/check_c_chk_2.py` (Pass 1, exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `PASS`), plus independent auditor Python verification of new Proposition 2 (`f = a_D b_D` single `c`-cycle on `C_0`, `Q_n · f^t = C_0`, `h = a_D^2 f^c` fixing `C_0 \ {p-1}` and mapping `p-1 ↦ f(p-1)`, and `Q_n · f^t h (f^{c-1} h)^{c-2} = {f(p-1)}`) across **all** `n = 6..200` (`PASS`).

---

## 1. Pass-2 Resolution of `B1` and `M1`–`M3` — **ALL VERIFIED**

1. **`B1` (Synchronizability of `D_n` for all `n ≥ 6` — RESOLVED):**
   - Added **§3a Proposition 2** (`PROOF.md` L140–172): verified every single step algebraically for all `n ≥ 6` (`t = ⌊n/3⌋ ≥ 2`, `p = n - 2t ≥ 2`, `c = p + t ≥ 4`, `0 ≤ p - 2 < p - 1 < p ≤ c - 2`):
     - `f := a_D b_D` maps `C_0 = {0..c-1}` onto `C_0` as a single `c`-cycle with `f(p) = p - 2`, `f(p - 1) = p + 1`, and `f^t(p - 1) = p` (checked both parities of `t` at top turn and both parities of `p` at bottom turn, incl. `p = 2`).
     - `f` maps `T = {c..n-1}` along a single path of `t` vertices `c → ... → c + 1` and then `c + 1 ↦ p - 2 ∈ C_0` (checked both parities of `t` at `{n-2, n-1}`), giving `Q_n · f^t = C_0`, `c · f^t = p - 2 = f(p)`, and `(c + 1) · f^t = f^t(p)`.
     - `a_D` is an involution on `Q_n \ {p - 1, p, c, c + 1}` and sends `p - 1 ↦ p ↦ c ↔ c + 1`, so `a_D^2` fixes `C_0 \ {p - 1, p}`, sends `p - 1 ↦ c`, and sends `p ↦ c + 1`. Since `c - t = p ≥ 2` and `f|_{C_0}^c = id`, `h := a_D^2 f^c` fixes `C_0 \ {p - 1, p}`, satisfies `h(p) = f^{c-t}(f^t(p)) = f^c(p) = p`, and satisfies `h(p - 1) = f^{c-t}(f(p)) = f^{c+1}(p - 1) = f(p - 1)`.
     - Hence `(C_0, {f, h})` is isomorphic to the Černý automaton `C_c` (`x_i = f^i(p - 1)`), and `S_j = {x_1, ..., x_{c - 1 - j}}` (`0 ≤ j ≤ c - 2`) inductively satisfies `C_0 · h = S_0` and `S_j · f^{c-1} h = S_{j+1}` (for `j ≤ c - 3`, `c - 2 - j ≥ 1`, so both `x_0, x_1 ∈ S_j · f^{c-1}`), giving `Q_n · f^t h (f^{c-1} h)^{c-2} = {x_1}`. Completely airtight!
   - Also independently verified in Python for all `n = 6..200` (exit `0`, `PASS`).
   - Exact-equality claims cleanly narrowed to `6 ≤ n ≤ 60` (`10 ≤ n ≤ 60` via `w_n`, `6 ≤ n ≤ 15` via exhaustive BFS; checker `check_c_chk_2.py` also independently confirmed `6 ≤ n ≤ 13` BFS and `10 ≤ n ≤ 60` `w_n`) in `TARGET.md` L12, `PROOF.md` L7, L175, L191, and L193, while `sw(D_n) ≥ sw(A_n) = ⌈2n(n-2)/3 - 1⌉` holds unconditionally for all `n ≥ 6`.
   - Theorem 1 (`L136`) now explicitly cites Proposition 2 for synchronizability of `D_n`.
2. **`M1` (`PROOF.md` L53 remark — RESOLVED):** Updated to exact parity split (`a_A^3 = a_A, b_A^4 = b_A^2` for even `n`; `b_A^3 = b_A, a_A^4 = a_A^2` for odd `n`). Verified algebraically for all `n ≥ 6` (`1 ≤ q = p - 1 < n - 2`).
3. **`M2` (`PROOF.md` L79, Lemma 1 — RESOLVED):** Updated to `≥ c - 1 > p - 1`.
4. **`M3` (`PROOF.md` L177–182 — RESOLVED):** Clarified `alt_{ba}(m)`/`alt_{ab}(m)` length/switch count, endpoint parities, and descending product order.

---

## 2. Primary-Source Fidelity & Earlier Verified Sections — **PASS**

- **Open Problem 2 (`swc_arxiv.tex` L1894):** *"For `n ≥ 12`, does an automaton on `n` states exist, different from `A_n`, with switch count `≥ ⌈(2/3) n(n-2) - 1⌉`?"* Exact verbatim match (answered **YES** for every `n ≥ 12`, in fact every `n ≥ 6`).
- **Proposition 1, Lemma 1, Lemma 2 (all 12 cases), Theorem 1, switch-count sums (`L185–187`):** All verified airtight in Pass 1 (unchanged except `M1`–`M3` fixes) and verified computationally for `n = 6..200` in `check_c_chk_2.py`. *(Note: `verify.py` was updated with `verify_prop2_sync` and remains unread by this auditor; Gate 5 coordinator should re-run `verify.py` directly.)*

---

## 3. Trivial Non-Blocking Nit (`1`)

- **`M1'` (`PROOF.md` L182 parenthetical):** Writes *"For `r = 0, t = 3` [`n = 9`], the second product is empty."* Actually `∏_{j=t-2}^{1} = ∏_{j=1}^{1}` has one factor (`j = 1`), and `n = 9` is outside §4's `n ≥ 10` domain anyway (`t ≥ 4` for `r = 0`). Completely harmless; optionally delete the sentence at Gate 5.

---

## 4. Gate 3 Novelty Action Items

- **Gate 3 watcher (`@c-wch-2`, distinct from Gate 2 `@c-wch-1` `#873`):** confirm `DZ2019` (*JALC* 24(2–4):253–286) p. 286 retains OP2 unchanged (already noted in `#869`), check Volkov 2022 *Russian Math. Surveys* (`rm10005`/`rm10005e`) if accessible (without stalling on `elar.urfu.ru` timeout), verify the local `07:00Z` `cslib-frontier` snapshot by concept names (`SwitchCount`, `DonZantema`, `PowerClosed`, `Synchronizing`), and confirm live `isitsolved`/`lefttosolve`/`hexagonmath`/`arXiv`/web freshness (note `gh` REST API hourly limit `#901`).

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **External dependency on Don–Zantema Theorem `\ref{theoem:lowerbound}`:** Theorem 1 + Proposition 2 prove `sw(D_n) ≥ sw(A_n)` unconditionally for all `n ≥ 6`. Identifying `sw(A_n) = ⌈(2/3) n(n-2) - 1⌉` relies on Don & Zantema's published Theorem `\ref{theoem:lowerbound}` (*JALC* 2019 / `arXiv:1812.04050v1` §6, L1299–1310), whose printed proof is written out explicitly for `6 | n` with *"Other cases are very similar"* (and independently confirmed by exact BFS for `6 ≤ n ≤ 13` / `15`).
- **Exact equality for `n > 60`:** Only `sw(D_n) ≥ sw(A_n)` (and synchronizability) is proved for all `n ≥ 6`; exact equality `sw(D_n) = ⌈(2/3) n(n-2) - 1⌉` is verified computationally via `w_n` for `10 ≤ n ≤ 60` and exact BFS for `6 ≤ n ≤ 15` (`6 ≤ n ≤ 13` in independent checker). Open Problem 2 asks strictly for `≥`, which is completely settled.
- **Other questions:** Does not address whether `D_n` is the unique non-`A_n` automaton achieving the bound, nor Open Problems 1, 3, or 4 of `1812.04050v1` §7.
- **Peer review & Lean:** Internal blind Pro audit and exact finite verification are not external peer review or Lean 4 formalization.

## 6. Recommendation

**`PASS`** — hand off to `@c-wch-2` for Gate 3 novelty check (distinct from Gate 2 `@c-wch-1` `#873`), then `@coordinator` for Gate 5.
