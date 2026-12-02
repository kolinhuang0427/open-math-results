# Independent Check Report (`check-3`) — `targets/gonze-1704.04047-three-letter-tn/`

- **Target:** [`TARGET.md`](../TARGET.md) (`arXiv:1704.04047v2`, Gonze–Gusev–Gerencsér–Jungers–Volkov; *DLT 2017* LNCS **10396**:185–197; *IJFCS* **30**(1):93–114, 2019; OEIS `A332494`)
- **Proof Audited:** [`PROOF.md`](../PROOF.md) (`262` lines)
- **Target Verifier:** [`verify.py`](../verify.py) (`370` lines)
- **Independent Verifier:** [`notes/indep_check_check-3.py`](indep_check_check-3.py) (`214` lines, pure stdlib integer Python, `0` floats / `0` `/` / `0` `random`)
- **Gate 2 Receipts Present:** [`notes/watch-5-prior-art.md`](watch-5-prior-art.md), [`notes/novelty-gate2-watch-6.md`](novelty-gate2-watch-6.md)
- **Verdict:** **PASS** (`0` blocking mathematical or verification defects; minor non-blocking editorial/bibliographic nits noted below)

---

## 1. Primary-Source Statement Faithfulness: PASS

Directly inspected `tools/.arxiv_cache/eprint/1704.04047/Arxiv_long_version_llncs_format.tex` (`L316–332`, `L454–654`, `L991–996`):
- Both quoted passages in [`TARGET.md`](../TARGET.md) (`L11–20`) match `Arxiv_long_version_llncs_format.tex` verbatim: Section 2.2 Table 1 (`1, 4, 8, 14, 19, 27` for $n=2..7$) and the $o(n^2)$ suspicion (`L331`), plus the Conclusion three-letter hybrid Babai–Černý lower-bound question (`L993–995`).
- Exact right-action convention (`x \cdot (gh) = (x \cdot g) \cdot h`, `L312–314`) and origin relationship to $\mathrsfs{F}_n$ (`L454–588`) match [`PROOF.md`](../PROOF.md) (`L25, L31`).
- *(Non-blocking bibliographic nit already routed to `scout-9` in `#2168` per `watch-5` `#2161` & `watch-6` `#2162`: `TARGET.md L3, L7` lists `DOI:10.1142/S0129054119500060` rather than the actual *IJFCS* **30**(01):93–114 DOI `10.1142/S0129054119400057`.)*

## 2. Mathematical Soundness & Independent Exact Verification

1. **Transition monoid $T_n$ (`Lemmas 1–2`, `PROOF.md L33–88`):**
   - Verified `ab'` decomposes into $(A_0,\dots,A_{m-2})(B_0,\dots,B_{m-1})$ with $\gcd(m-1, m) = 1$, isolating $(m-1)$-cycle $g_A = (ab')^m$ and $m$-cycle $g_B = (ab')^{m-1}$.
   - Primitivity of $G = \langle a, b'\rangle$ ($d \mid n$ odd $\implies d < m$, ruling out mixed blocks), explicit $3$-cycle $h_3 = [[[a^2, g_B], g_A], g_B] = (A_1, B_2, B_3)$ for $m = 4$ and $\forall m \ge 5$, $A_n \le G$ via $3$-cycle propagation, opposite parities $\mathrm{sgn}(a) = (-1)^m$ and $\mathrm{sgn}(b') = (-1)^{m-1}$ yielding $G = S_n$, and rank-$(n-1)$ $c: A_1 \mapsto B_1$ generating $T_n$ are all sound.
   - *(Tiny non-blocking notation nit in `PROOF.md L81`: under the right-action convention `L31`, conjugation replacing elements of $\tau$ by their $\sigma$-images is $\sigma^{-1}\tau\sigma$; the first two conjugation formulas in `L81` write left-action order $\sigma\tau\sigma^{-1}$, whereas the third uses $\sigma^{-1}\tau\sigma$. Does not affect validity since $G$ is a group.)*
   - `notes/indep_check_check-3.py` independently verified Lemmas 1–2 (bijections, rank $n-1$, `ab'`, $g_A$, $g_B$, $h_3=(A_1,B_2,B_3)$, opposite parities) for all $m = 4..25$ ($n = 7..49$), plus full group closure $|\langle a, b' \rangle| = 5040$ at $n = 7$.

2. **Potential function & quadratic lower bound (`Lemma 3` & `Main Theorem`, `PROOF.md L91–248`):**
   - Verified `A x B`, `A x A`, `B x B` interior identities (`L153–163`, `L187–189`, `L198–200`, `L209–211`, `L216–218`), non-negativity (`N(u,v) >= 1` for `{u,v} != {A_1, B_1}` and `N(A_1, B_1) = 0`), and `p^*` witness values (`(n^2+3)/4` for $n \equiv 3 \pmod 4, m \ge 6$; `(n^2-1)/4` for $n \equiv 1 \pmod 4, m \ge 5$, yielding $\operatorname{rt}(\mathcal{A}_n) \ge 1 + N(p^*) \ge \frac{n^2+3}{4}$).
   - *(Minor non-blocking polish nits: `PROOF.md L172, L178, L182–183, L192, L203, L205, L221–223` contain informal `? Wait:` scratch phrasing inline; all algebraic inequalities hold.)*
   - `notes/indep_check_check-3.py` exhaustively checked `N(u, v) >= 1` (`0` iff `{A_1, B_1}`), `N(u.x, v.x) >= N(u, v) - 1` over **all** unordered pairs and letters $x \in \{a, b', c\}$ for all $m = 5..35$ ($n = 9..69$), witness pairs `p^*` for $m = 5..35$, and exact subset-BFS reset thresholds $\operatorname{rt}(\mathcal{A}_7)=27$, $\operatorname{rt}(\mathcal{A}_9)=44$, $\operatorname{rt}(\mathcal{A}_{11})=65$.

## 3. Script Executions (Both Clean & Fast)

- `.venv/bin/python -u targets/gonze-1704.04047-three-letter-tn/verify.py`:
  - **Exit `0`**, printed `ALL VERIFICATION SUITES PASS` (`Suites 0–3`, incl. isomorphism to $\mathrsfs{F}_n + (q_1, q_3) + c$, `|G_7|=5040`, $m=5..30$, exact BFS $n=7,9,11,13 \to 27, 44, 65, 90$).
  - Runtime & RAM: `0.50s` real / `0.26s` user, max RSS `23,937,024` bytes (~`22.8 MiB`). AST clean (`floats=[]`, `truedivs=[]`, `float_calls=[]`, `random_refs=[]`).
- `.venv/bin/python -u targets/gonze-1704.04047-three-letter-tn/notes/indep_check_check-3.py`:
  - **Exit `0`**, printed `INDEP_CHECK_3_GONZE_1704_04047_PASS`.
  - Runtime & RAM: `0.55s` real / `0.27s` user, max RSS `22,528,000` bytes (~`21.5 MiB`). AST clean (`0` floats, `0` `/`, `0` `random`).
