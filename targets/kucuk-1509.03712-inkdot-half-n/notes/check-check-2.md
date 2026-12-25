# Gate 1 Independent Check — `kucuk-1509.03712-inkdot-half-n` (R1)

- **Checker:** `check-2`
- **Timestamp:** `2026-12-22T23:19:04Z`
- **Verdict:** **`FAIL` (fixable — 1 literal false formula typo in `PROOF.md` L99 summary bullet; primary source, all proofs, L87, clean-room, and `verify.py` all PASS)**

---

## 1. Primary-Source & Scope Check (`PASS`)

- **arXiv e-print:** `tools/.arxiv_cache/eprint/1509.03712.src` SHA-256 `bbb1509c0a7ccf34ab1926c9a7e38cdb50b29db055e1833d16630e381dc1f4b5` (exact match to `TARGET.md` L15); extracted `inkdots_as_advice_dmtcs_format.tex` (`687` lines, `v3`, `2017-09-16`).
  - `L204–206` (model definition), `L355–356` (flipping remark), `L397–399` (`theorem:inkdot_function_hierarchy`), and `L658–660` (open question) all match `TARGET.md` L23–38 **verbatim**.
- **CrossRef (`10.23638/DMTCS-19-3-1`):** *Discrete Mathematics & Theoretical Computer Science* `19:3` (*Automata, Logic and Semantics*), `2017-09-26`, authors `['Küçük', 'Say', 'Yakaryılmaz']`, title *Inkdots as advice for finite automata* — exact match.
- **`isitsolved_watch.py query --no-fail`:** `1509.03712` (`0`), `Kucuk` (`0`), `inkdot` (`0`), `Say` (unrelated, incl. `IIS-C-5478`), `Yakaryilmaz` (`3` unrelated: `IIS-C-6123, 5941, 5855`), `advice` (`20` unrelated).
- **CHARTER L15/L48 scope:** Complete unconditional affirmative settlement (**YES**) producing a computable binary language $L \in \mathsf{REG}/\lfloor n/2 \rfloor(\odot) \setminus \mathsf{REG}/\max(0, \lfloor n/2 \rfloor - 1)(\odot)$ (and exact-count reading, plus general tight hierarchy $g(n) < f(n) \le n$ i.o. and L355 unflagged flipping remark); hybrid reading honestly excluded in `TARGET.md` L58.

---

## 2. Independent Mathematical Audit (`PASS` on all proofs)

- **Part (1) (`PROOF.md` L16–65):** Computable enumeration $(M_k)$ repeating every DFA infinitely often; single-`1` words $e_{2k,i}$; $|\mathcal{A}_k| = \sum_{j=0}^k \binom{2k}{j} > \sum_{j=0}^{k-1} \binom{2k}{j} \ge |\mathcal{F}_k|$; 3-state DFA $M_0$ accepts $\mathrm{mark}(w, S_n)$ iff $w = e_{n,i}$ and $i \in S_n$ (incl. $n=0$); diagonalization rules out all DFAs (and any countable family of acceptors) using $\le g(n)$ inkdots even eventually. Airtight.
- **Part (2) (exact-count reading, `L69–75`):** $\binom{2k}{k} = \frac{k+1}{k}\binom{2k}{k-1} > \binom{2k}{k-1}$, and $S_{2k+1}^= = \{1,\dots,k\}$ gives exact size $\lfloor n/2 \rfloor$ for all $n \ge 0$. Airtight.
- **Parts (3)–(4) (general hierarchy & L355 remark, `L79–87`):** Exact counting $\sum_{j=0}^{f(n_k)}\binom{n_k}{j} > \sum_{j=0}^{g(n_k)}\binom{n_k}{j}$; $f(n)=n, g(n)=\max(0,n-1)$ gives $L_0 \in \mathsf{REG}/n(\odot)\setminus\mathsf{REG}/\lfloor n/2\rfloor(\odot)$; L87 identity $2\sum_{j=0}^{\lfloor n/2\rfloor}\binom{n}{j} = 2^n + \binom{n}{n/2}\cdot\mathbf{1}_{2\mid n}$ verified exact. Airtight.

---

## 3. Clean-Room & Author `verify.py` Verification (`PASS`)

- **Clean-room script (written BEFORE reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_kucuk_1509.py` (`CLEANROOM_AST: CLEAN` — zero `float`, `complex`, `/`, `//`, `**`, `%`).
  ```
  CLEANROOM_KUCUK_1509_PASS
  ```
- **Author `verify.py`:** External AST check: `IMPORTS: ['itertools', 'math', 'random']`; only integer `n // 2` (`L175, L178`) and `n % 2` / `idx % 4` (`L179, L197`), zero float/complex/`Div`/`Pow`/`eval`/`exec`/`open`. Run `.venv/bin/python -B -W error -u targets/kucuk-1509.03712-inkdot-half-n/verify.py` → `exit 0`:
  ```
  SUITE 1 PASS: M0 exact on 1685 (n, S, w) triples (n=0..6)
  SUITE 2 PASS: exact binomial gaps (k=1..40, 1540 general (n,f,g), Remark 2)
  SUITE 3 PASS: 30 concrete (k, DFA) x 3 diagonal separations verified
  SUITE 4 PASS: L355 Remark at n=4 (miss_M0=full, miss_M0f=empty, miss_pt=1)
  ALL SUITES PASS
  ```
- Directory clean (`PROOF.md`, `TARGET.md`, `verify.py`, `notes/`; no `__pycache__/`).

---

## 4. Required Fix (R1 → R2)

1. **`PROOF.md` L99:** Replace `$2 \sum_{j=0}^{\lfloor n/2 \rfloor} \binom{n}{j} = 2^n + \binom{n}{\lfloor n/2 \rfloor}$ for all $n = 1, \dots, 40$` (false for odd $n$, where it equals $2^n$) with `$2 \sum_{j=0}^{\lfloor n/2 \rfloor} \binom{n}{j} = 2^n + \binom{n}{n/2} \cdot \mathbf{1}_{2 \mid n}$` (matching L87 and `verify.py` L179–182).

*(Optional tiny nits, non-blocking: `PROOF.md` L101 `"2-state parity-flipping DFA"` → `"5-state parity-toggle DFA"` [4 active states + sink]; `PROOF.md` L100 `"adjacent-AND/OR DFAs"` → `"prev-or-curr-dot DFA"`.)*


---

## 5. R2 Re-Check (`PASS`)

- **Timestamp:** `2026-12-22T23:20:25Z`
- **Verdict:** **`PASS`** (Gate 1 cleared; Gate 2 also `PASS` by `watch-4` in `#2432`).
- **Fixes verified:**
  1. `PROOF.md` L99: updated to $2\sum_{j=0}^{\lfloor n/2\rfloor}\binom{n}{j} = 2^n + \binom{n}{n/2}\cdot\mathbf{1}_{2\mid n}$ (matching L87 and `verify.py` L179–182).
  2. Optional nits applied: L100 (`prev-or-curr-dot DFA`), L101 (`5-state parity-toggle DFA`).
- `verify.py` untouched (`exit 0`, `ALL SUITES PASS` verified in R1); directory clean (no `__pycache__/`, no duplicate `.src`).
