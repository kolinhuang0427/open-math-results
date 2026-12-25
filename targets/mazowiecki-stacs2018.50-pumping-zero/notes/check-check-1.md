# Gate 1 Independent Verification — `mazowiecki-stacs2018.50-pumping-zero`

- **Checker:** `check-1` (independent; did not author or Gate-2 this target)
- **Timestamp (UTC):** `2026-12-24T14:58Z`
- **Verdict:** **PASS**

## 1. Files, Status & Deduplication
- Confirmed `TARGET.md` (68 lines), `PROOF.md` (129 lines), and `verify.py` (500 lines, 14,841 B) exist; no `CONTESTED.md`.
- Local dedup: `targets/*mazowiecki*` has only distinct `mazowiecki-1504.01709-copyless-cra-closure` and `mazowiecki-1505.02444-nonlinear-containment`; zero hits for `STACS.2018.50` or `2001.06272` in `INDEX.md` or `RESULTS.md`.

## 2. Primary Source, Verbatim Statement & License
- Downloaded VoR PDF `LIPIcs.STACS.2018.50.pdf` (`14` pp., `CC-BY` on p. 1, `doi:10.4230/LIPIcs.STACS.2018.50`) to `scratch/mazowiecki18/paper.pdf` and read pp. 1–10.
- Verbatim §3 open question matches `TARGET.md:28` word-for-word (note minor page-number nit: it appears on **p. 50:7**, PDF p. 7, right after Lemma 11 — not `p. 50:9`).
- Theorem 7 (p. 50:5) and $\mathbb{N}_{+,\times}$ definitions (p. 50:3) match `TARGET.md` and `PROOF.md` exactly (note `v != \epsilon` follows from `|v| >= N >= 1`).

## 3. Hand Audit of Proofs (`PROOF.md`)
- **Step 1 (Degenerate cases & Lemma 1, $\infty$-isolation):**
  - $Q = \emptyset$ and $\Sigma = \emptyset$ handled cleanly ($N = 1$).
  - $3|Q|$-state construction $\mathcal{B} = \mathcal{A}' \sqcup \mathcal{A}^\infty$: verified base case $w = \epsilon$ (including $I(q)=\infty, F(q)=0$ and $\infty\cdot 0 = 0$), inductive step $k \to k+1$ (finite $>0$ stays in $Q_0$, $\infty$ transitions $Q_0 \to Q_1$, nonzero stays in $Q_1$), $F^\infty$ ($q_0$ maps $\infty\mapsto\infty$, $q_1$ maps $\neq 0\mapsto\infty$), and $\llbracket\mathcal{B}\rrbracket(w) = \llbracket\mathcal{A}'\rrbracket(w)+\llbracket\mathcal{A}^\infty\rrbracket(w) = \llbracket\mathcal{A}\rrbracket(w)$ for both $\infty = +\infty$ and $\infty = -\infty$. Exact.
- **Step 2 (Lemma 2, finiteness of non-good tree $T$):**
  - $\pi : \mathbb{N}^{Q\times Q} \to \mathbb{B}^{Q\times Q}$ is a monoid homomorphism (no $\infty$, no negatives).
  - Nonempty (all words of length $\le 2$, incl. $\epsilon$, belong to $T$).
  - Prefix-closed ($\pi(D)\pi(R'M_s) = \pi(D)\pi(R')\pi(M_s) = \pi(R')\pi(M_s) = \pi(R'M_s)$).
  - No infinite path: infinite Ramsey 2-coloring $c(i,j)=\pi(M_{a_{i+1}\cdots a_j})$ yields $(i_s)_{s\ge 1}$ and idempotent $E = E^2$; pigeonhole on $\pi(M_{a_1\cdots a_{i_s}})$ yields $(j_k)_{k\ge 1}$ and $F_0$; self-contained Dickson's lemma (tail minima across $|Q|^2$ coordinates) yields $1 \le k_1 < k_2$ with $M_{a_1\cdots a_{j_{k_1}}} \le M_{a_1\cdots a_{j_{k_2}}}$; setting $l=j_{k_1}, r=j_{k_2}, n=j_{k_2+1}$ gives $1 \le l < r \le n-1$ satisfying (1) $P \le PD$, (2) $\pi(P)=\pi(PD)$, (3) $\pi(D)\pi(R)=E^2=E=\pi(R)$.
  - Kőnig's lemma gives finiteness of $T$; $N = 1 + \max_{v\in T}|v| \ge 3$ depends only on $\{M_a\}_{a\in\Sigma}$ (independent of $I, F, u, w$). Exact (see minor nit 2 on $j_a, j_b$ indexing).
- **Step 3 (Pumping dichotomy for all $i \ge 0$):**
  - (S1) $\pi(PD^i) = \pi(P)$ and (S2) $\pi(D^i R) = \pi(R)$ hold by induction for all $i \ge 0$, locking supports of $x^T D^i$ and $D^i y$ (verified with $0\cdot\infty = 0$ and no cancellation).
  - $x^T D = x^T + \Delta$ with $\Delta \in \mathbb{N}^Q$ gives $(\ast)$ $f(\hat{u}\hat{v}^{i+1}\hat{w}) = f(\hat{u}\hat{v}^i\hat{w}) + \Delta D^i y$ and $x^T D^i \ge x^T$ for all $i \ge 0$.
  - Case 1 ($x^T y = \infty$): $(x^T D^i)(s) \ge x(s) > 0$ forces $x^T D^i y = \infty$ for all $i \ge 0$ (both $\infty = \pm\infty$).
  - Case 2 ($x^T y \in \mathbb{N}, \Delta y = 0$): (S2) forces $\Delta D^i y = 0$ for all $i \ge 0$, so constant for all $i \ge 0$.
  - Case 3 ($x^T y \in \mathbb{N}, \Delta y \neq 0$): (S1) forces $x^T D^i y \in \mathbb{N}$ for all $i \ge 0$, hence $(\ast)$ forces $\Delta D^i y \in \mathbb{N}$ for all $i \ge 0$, and (S2) on any $q_0$ with $\Delta(q_0) \ge 1, y(q_0) \neq 0$ forces $\Delta D^i y \ge 1$ for all $i \ge 0$ — strictly increasing in $\mathbb{N}$ for all $i \ge 0$ (independent of whether $\infty = +\infty$ or $-\infty$). Exact.
- **Scope note (`TARGET.md:49`):** Honestly notes $N$ depends on integer weights in $\{M_a\}_{a\in\Sigma}$ (not solely on $\mathbb{B}_\infty^{Q\times Q}$), remaining independent of $I, F, u, w$ and fully permitted by Theorem 7.

## 4. Clean-Room & Finder Verification
- **Clean-room script** (`scratch/check_mazowiecki18.py`, written & run before reading `verify.py`, zero floats, `.venv/bin/python -B -W error -u`):
  - Exit `0`: `LEMMA1_OK checks=1395` (random 1–3-state WAs with $\infty$ in $I, M_a, F$, all words length $\le 4$), `TREE_OK` on `D1_single` (`N=4`), `perm_swap` (`N=4`), `zero_ab` (`N=3`), `upper_tri` (`N=5`), `mixed_2x2` (`N=12`), `PUMPING_ALL_OK tests=620 cases=['eq', 'inf', 'lt']`, `CLEANROOM_MAZOWIECKI18_ALL_OK`.
- **Finder `verify.py` audit:**
  - Read all 500 lines. AST check: `imports: ['import ast', 'import itertools', 'from pathlib import Path']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Ran `.venv/bin/python -B -W error -u targets/mazowiecki-stacs2018.50-pumping-zero/verify.py`: exit `0`, `AST_CLEAN_OK`, `LEMMA11_COUNTEREXAMPLES_OK seq1=[2, 1, 2, 4, 8] seq2=[1, 1000002, 2003, 2005, 2007]`, `INFTY_ISOLATION_OK checks=62`, `8` WA families + `ISO_WA_PUMP_OK N=9`, `TRIPLE_CHECKS_OK checks=7408`, `ALL_CHECKS_PASSED`.

## 5. Minor Non-Blocking Nits
1. `TARGET.md:27` & `PROOF.md:10`: cite *STACS 2018* §3 **`p. 50:9`**; the verbatim paragraph is on **`p. 50:7`** (PDF p. 7, immediately below Lemma 11).
2. `PROOF.md:67` (Lemma 2, Step 3–4): `j_a, j_b` slightly overloads `(j_k)` when picking indices inside the Dickson subsequence; writing $l = j_{k_1}, r = j_{k_2}, n = j_{k_2+1}$ with $1 \le k_1 < k_2$ makes it completely spotless.

## 6. Residuals for Gate 2 / Gate 3
- Gate 2 (`watch-3`, `#1237`) pending — priority checks: `2502.07356`, `2101.05895`, `XieHS24` (`s00224-024-10169-9`), `OCv2=4/6`, `S2=20/20`.
- OpenAlex skipped (`$0` budget until `2026-12-25T04:40Z`).
