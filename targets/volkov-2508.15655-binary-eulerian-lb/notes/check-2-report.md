# Independent Verification Report (`check-2`) — `volkov-2508.15655-binary-eulerian-lb`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py`)
- **UTC:** `2026-12-12T23:55Z`
- **Verdict:** **PASS** (100% airtight proof; zero-float verification green including full backward BFS at `n = 13`; 1 tiny item-number citation typo flagged: `A7` → `A6`)

## 1. Verbatim Statement Fidelity Check

Primary sources inspected directly:
- `tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex` (Volkov, `arXiv:2508.15655v4`, 14 Jan 2026):
  - **L416:** **exact word-for-word match** with `TARGET.md` L28 and `PROOF.md` L5.
  - **Minor citation typo (non-blocking):** `TARGET.md` L2/L17/L21/L27/L53 and `PROOF.md` L3 call this *"Item **A7**"*. In `livelist1_preprint.tex`, L402 is **`A6. Eulerian automata`** (whereas `A7. Automata with a letter of small rank` begins at L422).
- `tools/.arxiv_cache/eprint/1604.02879/eulerian-arxiv.tex` (Szykuła–Vorel, `arXiv:1604.02879v2`, 2016):
  - **L63–64:** matches `TARGET.md` L31 verbatim (Gusev's `(n^2 - 3n + 4)/2`; Martyugin's unpublished series conjectured `(n^2 - 5)/2`, no proof).
  - **L508:** confirms exhaustive check for `n ∈ {5, 7, 8, 9, 11}` (unique for Martyugin's series; unreachable for `n ∈ {6, 10}`).
- **Scope:** Unconditionally proves `rt(M_n) = (n^2 - 5)/2` for our explicit strongly connected binary Eulerian family `M_n` on all odd `n = 2k + 1 ≥ 5` (beating Gusev 2011 by `(3n - 9)/2`, coinciding up to isomorphism with Martyugin for `n = 5, 7, 9, 11` by Szykuła–Vorel's uniqueness result). Even `n` and the general upper bound `⌊(n^2 - 5)/2⌋` remain open, transparently disclosed.

## 2. Independent Zero-Float Verification

Script: `targets/volkov-2508.15655-binary-eulerian-lb/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/volkov-2508.15655-binary-eulerian-lb/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact integer / bitmask arithmetic only.

- **Eulerianness, strong connectivity, `ba`-cycle action, `(P1)–(P6)`, complement duality (1), Lemma 1 (`P_r` cardinalities, pairwise distinctness, all transitions on `I_t, J_t, E_r`), `D_n = 2k^2 + 2k - 2 = (n^2 - 5)/2`, and Lemma 2 (`U` closed & `φ(γ(S)) - φ(S) ≤ 1` for every `S ∈ U` and `γ ∈ {α, β}`):** Verified for all **`k = 2..16` (`n = 5..33`)** — **PASS**.
- **Forward reset `δ(Q, w_k) = {1}` and `|w_k| = (n^2 - 5)/2`:** Verified for all **`k = 2..25` (`n = 5..51`)** — **PASS**.
- **Independent full power-automaton backward BFS:** `n = 5 → 10`, `n = 7 → 22`, `n = 9 → 38`, `n = 11 → 58`, **`n = 13 → 82`** — **PASS**.
- **Gusev (2011) gap `(3n - 9)/2 > 0`:** Verified for all odd `n = 5..101` — **PASS**.

## 3. Notes for Blind Auditor

- Verify `Item A6` vs `Item A7` in `livelist1_preprint.tex` L402–422.
- Check the boundary `k = 2` (`n = 5`), `r = 2` (no dead-end arm), `r = 2k` (`I_0 = [0, 2k-1], I_1 = [1, 2k], G_1 = {2}`), and `r ≡ 0, 2 (mod 4)` self-loop cases in Lemma 1(3) (all double-checked by hand and by script).
