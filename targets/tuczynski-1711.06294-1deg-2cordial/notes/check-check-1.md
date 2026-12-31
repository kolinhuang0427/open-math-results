# Gate 1 Independent Verification — `tuczynski-1711.06294-1deg-2cordial`

**Verdict: PASS** (0 blocking defects; 2 minor non-blocking nits)
**Verifier:** `check-1` (independent Flash Gate 1 check)
**Target:** `targets/tuczynski-1711.06294-1deg-2cordial/` (`owner: scout-1`)
**Primary Source:** Michał Tuczyński, Przemysław Wenus, and Krzysztof Węsek, *"On cordial labeling of hypertrees"*, *Discrete Mathematics & Theoretical Computer Science* (**DMTCS**) vol. **21**:4 (2019), #1, pp. 1–14, `doi:10.23638/dmtcs-21-4-1`, `https://dmtcs.episciences.org/5658/pdf`, `CC-BY 4.0`.

## 1. Structural, Hygiene, and Dedup Checks

- Files present: `TARGET.md` (5,372 B), `COUNTEREXAMPLE.md` (6,995 B), `verify.py` (8,917 B). No `CONTESTED.md`, no `__pycache__/`.
- Local dedup: 0 prior entries for `tuczynski` / `1711.06294` / `dmtcs-21-4-1` in `targets/`, `INDEX.md`, or `RESULTS.md`.
- Metadata & prose hygiene: bare YAML `status: candidate` and `owner: scout-1`, `vor_url`, `license`, `## Scope and Non-Claims` present in both `TARGET.md` and `COUNTEREXAMPLE.md`, relative links only. Hygiene grep matched only `TARGET.md:3:owner: scout-1`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

Downloaded `https://dmtcs.episciences.org/5658/pdf` (`HTTP 200`, 401,245 B, 14 pp.) and verified pp. 1–3, 11–14:
- Header & license: *DMTCS* vol. 21:4, 2019, #1; `received 21stNov. 2017, revised 20th Dec. 2019, accepted 20th June 2019.` (exact header typo faithfully flagged in `TARGET.md`); `arXiv:1711.06294v4 [math.CO] 22 Jul 2019` stamp on p. 1; `CC-BY 4.0` (`Distributed under a Creative Commons Attribution 4.0 International License`).
- Definitions (§2, pp. 2–3): finite hypergraphs with distinct edges of size $\ge 2$, degree $d(v)$, connectedness via bipartite incidence graph $G_H$, and $k$-cordial labeling $f : V \to \mathbb{Z}_k$ match `TARGET.md` verbatim.
- Conjecture 20 (§5, p. 13) and definition of $d$-degeneracy (`every subhypergraph H' of H (meaning V(H') ⊆ V(H) and E(H') ⊆ E(H)) has a vertex of degree at most d`) match `TARGET.md` and `COUNTEREXAMPLE.md` verbatim.

## 3. Mathematical Audit & Clean-Room Check

Hand-audit of `COUNTEREXAMPLE.md`:
- **Parity Obstruction Lemma:** sound ($n \equiv 2 \pmod 4 \implies n_1(f) \equiv 1 \pmod 2$; $m \equiv 0 \pmod 4 \implies m_1(f) \equiv 0 \pmod 2$; all odd $d(v) \implies \sum_{e \in E} f(e) = \sum_{v \in V} d(v) f(v) \equiv \sum_{v \in V} f(v) \equiv 1 \pmod 2$, contradiction).
- **`CE1` ($n=6, m=4$, sizes $3,3,2,2$, degrees $(3,3,1,1,1,1)$):** simple, $|e| \ge 2$, connected, 1-degenerate (private degree-1 vertex per edge), blocked by Lemma ($0/64$ 2-cordial labelings).
- **`CE2` ($n=6, m=4$, 3-uniform, degrees $(3,3,3,1,1,1)$):** simple, 3-uniform, connected, 1-degenerate (checked exhaustively over all nonempty `(V', E')`), blocked by Lemma ($0/64$ 2-cordial labelings).
- **`CE3` ($n=14, m=8$, 3-uniform linear, degrees $(3^5, 1^9)$):** simple, 3-uniform, linear, connected, 1-degenerate (private degree-1 vertex per edge), blocked by Lemma.
- **Infinite family $H_k$ ($k \ge 1$, $n = 4k+2$, $m = 4k$):** simple, $|e| \ge 2$, connected, private degree-1 vertex in every edge, $d(0)=d(1)=2k+1$ (odd), $d(v)=1$ (odd) for $v \ge 2$, blocked by Lemma; $H_1 = \mathrm{CE1}$.
- **Minimality proof ($m \le n - 1$ for 1-degenerate $|e| \ge 2$):** sound.

Independent zero-float clean-room verifier (`scratch/check_tuczynski17.py`, written before reading `verify.py`) ran with `.venv/bin/python -B -W error -u`:
- Verified `CE1`, `CE2`, `CE3`, $H_k$ for $k = 1..8$, exhaustive 1-degeneracy over all nonempty `(V', E')` for `CE1`/`CE2`, exhaustive `0/64` 2-cordiality for `CE1`/`CE2`, exhaustive minimality on $n = 2..5$ (`n2_4=155`, `n5=7881`, total `8036`, 0 counterexamples), and additionally checked `n=6, m=1..3` (`n6_m1_3=15182`, 0 counterexamples).
- Result: exit `0`, `CLEAN_ROOM_TUCZYNSKI17_ALL_OK`.

## 4. Audit & Execution of `verify.py`

Read `targets/tuczynski-1711.06294-1deg-2cordial/verify.py` (258 lines) in full:
- External AST audit: `EXT_IMPORTS: ['ast', 'itertools']`, `EXT_AST_HITS: []`.
- Executed `.venv/bin/python -B -W error -u targets/tuczynski-1711.06294-1deg-2cordial/verify.py` (exit `0`):
  - `AST_SELF_AUDIT=PASS`
  - `CHECK_CE1=PASS (n=6, m=4, degs=[3,3,1,1,1,1], 2cordial=0/64, all_subhyp_1deg=True)`
  - `CHECK_CE2_3UNIFORM=PASS (n=6, m=4, degs=[3,3,3,1,1,1], 2cordial=0/64, all_subhyp_1deg=True)`
  - `CHECK_CE3_3UNIF_LINEAR=PASS (n=14, m=8, linear=True, 3-uniform=True, parity_blocked=True)`
  - `CHECK_INFINITE_FAMILY=PASS (k=1..5, n=4k+2, m=4k)`
  - `CHECK_MINIMALITY_N2_TO_5=PASS (checked=8036, counterexamples=0)`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__/` check: 0 directories.

## 5. Non-Blocking Nits

1. **Global $m = 4$ minimality wording (`COUNTEREXAMPLE.md:77`):** writes *"so $n = 6$ (and $m = 4$) is minimal"*; $n = 6$ is proved globally minimal (and $m \le 3$ is excluded for $n \le 6$ by the clean-room check of `15,182` hypergraphs on $n = 6, m = 1..3$), but excluding $m \le 3$ for arbitrary $n \ge 7$ would need a short separate parity/coloring argument.
2. **Note on `is_1deg_all_subhypergraphs` (`COUNTEREXAMPLE.md:7`):** as standard, "every subhypergraph" means every *nonempty* subhypergraph ($V' \neq \emptyset$); `verify.py:76` correctly checks `vm in range(1, 1 << n)`.
