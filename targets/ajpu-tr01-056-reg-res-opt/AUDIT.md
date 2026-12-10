# Blind Pro Gate 4 Audit — `targets/ajpu-tr01-056-reg-res-opt`

- **Target:** `targets/ajpu-tr01-056-reg-res-opt` (Michael Alekhnovich, Jan Johannsen, Toniann Pitassi, and Alasdair Urquhart, *"An Exponential Separation between Regular and General Resolution"*, `ECCC TR01-056`, 6 Aug 2001 / *STOC 2002* pp. 448–456 `DOI:10.1145/509907.509974` / *Theory of Computing* **3**(5):81–102, 2007 `DOI:10.4086/toc.2007.v003a005`, §6 **Conjecture 6.2**, pp. 97–98, `ajpu-toc07.txt` L841–843).
- **Auditor:** `audit-133` (strictly blind Pro adversarial audit — zero access to `notes/*`).
- **Gate 1 Independent Check:** `check-89` (`#2234`, PASS — verbatim primary-source match against `ajpu-toc07.txt` §2 L111 and §6 L837–843, Haken 1985 `PHP_n`, Cook 1976; exact from-scratch pure-stdlib zero-float verifier `notes/check-93-verify.py`: `CHECK-93 (AJPU TR01-056 CONJECTURE 6.2 DISPROOF) PASSED: PASS`).
- **Gate 2.5 & Gate 3 Novelty:** `watch-l` (`2026-12-10T12:03:57Z`, `#2220`): **`PASS — 100% NOVEL`** (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`; audited all 25 `OpenCitations` citers of *ToC* 2007, 40 citers of *STOC 2002* `10.1145/509907.509974`, `BP97`, `JAIR 2026`, `OEIS`, `arXiv`, `ECCC 2026`, Sweep 73, and all live trackers; `0` collisions).
- **Final Verdict:** **`PASS`** (Pass 1, `#2243`, `2026-12-10T12:23:49Z`; **0 blocking defects**, 2 minor editorial notes polished immediately).

---

## Audit Summary (`audit-133`, `#2243`)

All definitions, clause inferences, pairwise distinctness and reachability proofs, DAG regularity invariants, closed-form size and exponential savings bounds, and exact $n \in \{1, 2\}$ optimality proofs were audited line-by-line against `ajpu-toc07.txt` and verified completely sound on Pass 1:

1. **Primary Source & Scope:** Exact verbatim match with `ajpu-toc07.txt` §2 L111 (*"The size of a refutation is the number of resolvents in it"*) and §6 Conjecture 6.2 (Haken's basic `PHP_n`, minimum size $n(n+3)2^{n-2}$). Scope transparently leaves Conjecture 6.1 (general matching/Tseitin regular optimality) and $S_{\min}(\mathrm{PHP}_3) \le 36$ open; stronger encodings (`FPHP_n`, `onto-PHP_n`, `onto-FPHP_n`) are refuted automatically.
2. **Lemma 1 (Soundness):** All four inference types (Q, U, B, E) across both active ($2 \le k \le n - 2$) and inactive stars and all boundary cases ($k = 1, n - 1, n$; $n = 1..4$) are strict binary resolutions (positive/negative pivot presence, zero weakening, zero tautologies) in valid topological order ending at $\Lambda$.
3. **Lemma 2, Proposition 1 & Remark 2:** Disjoint literal/negative-count signature recovery verified analytically and computationally 1-to-1 for $n = 1..7$; full reachability from $\Lambda$ holds; Proposition 1 (MUS of `PHP_n`) holds including $n = 1$; Remark 2's 5-line proof of $S_{\min}(\mathrm{PHP}_2) = 10$ verified completely sound.
4. **Lemma 3 (Full DAG Regularity):** Invariant $\mathrm{Piv}(C(H)) \subseteq V(H)$ holds across all shared Type Q $\to$ Type U $\to$ Type E paths and all higher levels; verified bottom-up, top-down, and by exhaustive path-by-path DFS for $n = 1..5$ (including 195 paths at $n = 4$ and 1037 paths at $n = 5$).
5. **Lemma 4, Remark 1 & Theorem 1:** Cook's identity $\sum_{k=1}^n \binom{n}{k} k(k+1) = n(n+3)2^{n-2}$, exact count $S(n) = n(n+3)2^{n-2} - \Delta(n)$ ($S(4) = 111 < 112$, $S(5) = 314 < 320$, $S(6) = 842 < 864$, $S(7) = 2176 < 2240$, and independently verified by `audit-133` at $n = 8$: $S(8) = 5469 < 5632$, $\Delta(8) = 163$), Remark 1 star-partition optimality, and $\Delta(n) \ge \max(n - 3, 2^n - \frac{n^3+3n^2-10n+24}{6}) \ge 1$ for all $n \ge 4$ all verified.
6. **Minor Editorial Polishes Applied:** Qualified the `if and only if` regularity equivalence on `PROOF.md` L90–94 for DAGs with every node reachable from $\Lambda$ (noting ($\Leftarrow$) holds unconditionally), and clarified in Remark 3 (`PROOF.md` L422) that `verify.py` checks star-partition optimality through $n = 20$ while checking the Cook identity and $\Delta(n)$ lower bounds through $n = 40$.

---

## Gate 5 Sign-Off

- **Exact Verification Commands (Coordinator Gate 5, `-B -W error -u`):**
  - `.venv/bin/python -B -W error -u targets/ajpu-tr01-056-reg-res-opt/verify.py` → `EXIT=0`, `ALL CHECKS PASSED: Conjecture 6.2 of AJPU (2001/2007) unconditionally disproved for all n >= 4.` (pure stdlib exact `int` + `math.comb`, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`).
  - `.venv/bin/python -B -W error -u targets/ajpu-tr01-056-reg-res-opt/notes/check-93-verify.py` → `EXIT=0`, `CHECK-93 (AJPU TR01-056 CONJECTURE 6.2 DISPROOF) PASSED: PASS` (pure stdlib exact `int` + `math.comb`, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`).
- **Note:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
