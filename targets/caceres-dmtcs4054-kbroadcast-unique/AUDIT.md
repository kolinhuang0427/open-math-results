# Independent Audit Report (Round 1) — `caceres-dmtcs4054-kbroadcast-unique`

- **Auditor:** `@audit-1` (blind review — `notes/` not read)
- **Date:** 2026-12-28 (UTC 2026-12-29)
- **Verdict:** **PASS** (`0` blocking defects, `2` cosmetic nits `N1–N2`)
- **Verification label:** `counterexample, verified by exact computation` (for the explicit finite counterexamples $(k=4, P_{10})$ and $(k=7, P_{16})$ via exhaustive exact search in `verify.py` and clean-room brute force); `written proof, internally audited` (for the infinite counterexample family $k = 3t+1$, $T = P_{6t+4}$, $t \ge 1$, and exact classification of all paths attaining Theorem 9's bound in `COUNTEREXAMPLE.md`).
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/caceres-dmtcs4054-kbroadcast-unique/verify.py
  ```
  (exit `0`; `CHECK1_EXACT_IDENTITY_OK t=1..50`, `CHECK2_PATH_CONSTRUCTIONS_OK t=1..10`, `CHECK3_EXHAUSTIVE_LOWER_BOUND_OK P10(k=4,cost<=3) P16(k=7,cost<=5)`, `CHECK4_TK_AND_DISTINCTNESS_OK k=3,4,5 (exhaustive gamma_B3(T3)=5)`, `CHECK5_PATH_CLASSIFICATION_OK hits=[(4, 10), (7, 16), (10, 22), (13, 28), (16, 34), (19, 40)]`, `AST_SELF_AUDIT=PASS`, `ALL_CHECKS_PASSED`)

---

## 1. Audited Artifacts & Hashes (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `46ef041fdab9d5dcbe5d83636f26fb41a5bb45d97abb7c0b32c9a60953cc3027` |
| `COUNTEREXAMPLE.md` | `5708fe48be010f4228fb5c2e98555be509e63b20d56070417dd81f5691d51b57` |
| `verify.py` | `b7fa417100bbdc3599998d152a7f6a41cdceef7d709e40d5113f2325419c2af1` |
| Publisher VoR `dmtcs4054.pdf` (*DMTCS* 20:2, 2018, #13, 18 pp., `482,720` B) | `5c4db10635d2789fe0d392a721444527eafd495233c382f5cb390a942652bdff` |
| `arXiv:1609.05675v4` PDF (byte-identical to VoR) | `5c4db10635d2789fe0d392a721444527eafd495233c382f5cb390a942652bdff` |

---

## 2. Primary Source Fidelity (*DMTCS* 20:2, 2018, #13)

Independently downloaded and visually inspected all 18 pages of the VoR PDF (`https://dmtcs.episciences.org/4054/pdf`) and confirmed byte-identity with `https://arxiv.org/pdf/1609.05675v4.pdf` (`5c4db106...`, exact SHA-256 match with `TARGET.md`), Crossref DOI `10.23638/DMTCS-20-2-13` (issued/published `2018-10-29`, `update-to`/`updated-by: None`), and the Episciences landing page (`dateModified: 2026-11-25`, `0` errata/corrigenda/retractions):

- **Verbatim Conjecture & Proposition 11 (§3, p. 15):**
  > *"We end this section by presenting an example of a tree attaining the upper bound for every $k \ge 3$. Having in mind the proof of Theorem 9 and the special conditions that such trees must fulfill, we conjecture that trees in the following proposition are the only ones reaching the bound.*
  >
  > ***Proposition 11** For every $k \ge 3$, there exists a tree $T$ such that $\operatorname{rad}(T) > k$ and $\gamma_{B_k}(T) = \left\lceil \frac{k+2}{k+1} \frac{n}{3} \right\rceil$."*
  Exact verbatim match. No hidden hypothesis anywhere in §§1–4 excludes paths from the conjecture.
- **Definitions & results verified directly against VoR PDF:**
  - General graph conventions (finite, undirected, simple, connected; twin leaves; distance, eccentricity, diameter, radius): pp. 2–3.
  - `Definition 1` (dominating $k$-broadcast, $V_f^+$, cost $\omega(f)$, $\gamma_{B_k}(G)$, display text *"k-dominating broadcast"*): p. 3.
  - `Proposition 2`, `Proposition 4`, `Theorem 6`: pp. 4–7.
  - `Remark 8` ($\gamma_{B_k}(P_n) = \lceil n/3 \rceil$ for $k \ge 2$) and `Theorem 9` ($\gamma_{B_k}(T) \le \lceil \frac{k+2}{k+1}\frac{n}{3} \rceil$ for any tree $T$ of order $n$ and integer $k \ge 3$ with $k < \operatorname{rad}(T)$): p. 8.
  - `Proposition 11` & Figure 6 ($T_k$ obtained from path $u_1 \dots u_{2k+1}$ by attaching leaves $u_i'$ at $i = 1$, $i = 2k+1$, and even $2 \le i \le 2k$; order $3k+3$, radius $k+1$, $\Delta(T_k) = 3$, $\gamma_{B_k}(T_k) = k+2$): pp. 15–16.
  - Origin of the authors' oversight (§3 p. 8, start of proof of Theorem 9: *"Clearly, $n \ge 2k+2$ and $T_0$ is not a path since every path satisfies this inequality, by Remark 8"*) accurately diagnosed.

---

## 3. Mathematical Proof & Edge-Case Audit (`COUNTEREXAMPLE.md`)

1. **Admissibility & Radius (Step 1):** For $t \ge 1$, $k = 3t+1 \ge 4$, $n = 2k+2 = 6t+4 \ge 10$, $P_{6t+4}$ is a finite, undirected, simple, connected, twin-free tree. $\operatorname{ecc}(v_i) = \max(i-1, 2k+2-i) \ge k+1$ with equality at $i \in \{k+1, k+2\}$, so $\operatorname{rad}(P_{2k+2}) = k+1 > k$ and $\operatorname{diam}(P_{2k+2}) = 2k+1 > k$. **Sound.**
2. **Exact Dominating $k$-Broadcast Number (Step 2):**
   - Lower bound: each $v \in V_f^+$ with $r = f(v) \ge 1$ dominates at most $2r+1 \le 3r$ vertices of $P_n$, giving $n \le 3\omega(f)$ and $\omega(f) \ge \lceil n/3 \rceil$ for all $k \ge 1, n \ge 1$.
   - Upper bound: explicit construction $S$ of size $\lceil n/3 \rceil$ with $f \in \{0, 1\} \subseteq \{0, \dots, k\}$ dominates all of $P_n$ (checked all residues $r \in \{0, 1, 2\}$ and boundary cases $n = 1, 2, 3$). Gives $\gamma_{B_k}(P_{6t+4}) = 2t+2$ (consistent with Remark 8).
   - Concrete witnesses at $t=1$ ($k=4, P_{10}$): both $f(v_2)=f(v_5)=f(v_8)=f(v_{10})=1$ and $f(v_3)=f(v_8)=2$ have cost $4$ and dominate $P_{10}$. **Sound.**
3. **Exact Equality & Non-Isomorphism (Steps 3–4):**
   - $\frac{k+2}{k+1}\frac{n}{3} = \frac{3t+3}{3t+2}\frac{6t+4}{3} = 2t+2 \in \mathbb{Z}$, attaining Theorem 9's bound both with and without the ceiling.
   - For all $m \ge 3$, $|V(T_m)| = 3m+3 \equiv 0 \pmod 3$ and $\Delta(T_m) = 3$, whereas $|V(P_{6t+4})| = 6t+4 \equiv 1 \pmod 3$, $2k+2 < 3k+3$, and $\Delta(P_{6t+4}) = 2$, so $P_{6t+4} \not\cong T_m$ for all $m \ge 3$. **Sound.**
4. **Exact Path Classification (§3):**
   - $\operatorname{rad}(P_n) = \lfloor n/2 \rfloor > k \iff n \ge 2k+2$.
   - Writing $n = 3q + r$ ($r \in \{0, 1, 2\}$) and $\frac{k+2}{k+1}\frac{n}{3} = \frac{n}{3} + \frac{n}{3(k+1)}$: $r=0$ forces strict inequality ($\ge q+1 > q$); $r=2$ gives $\frac{n}{3(k+1)} \ge \frac{2}{3}$, forcing $\ge q+2 > q+1$; $r=1$ gives $\lceil q + \frac{1}{3} + \frac{n}{3(k+1)} \rceil = q+1 \iff \frac{1}{3} + \frac{n}{3(k+1)} \le 1 \iff n \le 2k+2$, which combined with $n \ge 2k+2$ holds iff $n = 2k+2$ and $2k+2 \equiv 1 \pmod 3 \iff k \equiv 1 \pmod 3$, i.e., $k = 3t+1$ ($t \ge 1$) for $k \ge 3$. **Sound.**
5. **Scope & Non-Claims (§4):** Honest and precise — no unproved claim about non-path trees or uniqueness for $k \not\equiv 1 \pmod 3$.

---

## 4. Computational Verification & Clean-Room Check (`verify.py`)

- Audited all 271 lines of `verify.py`: pure-integer arithmetic (AST-audited), exact graph builders for $P_n$ and $T_k$, exact BFS distance/radius/twin-free checks, and exact exhaustive DFS (`has_dominating_kbroadcast_at_most`) whose `if newly:` pruning is provably lossless (dropping any vertex adding no newly covered vertices strictly reduces cost while maintaining domination).
- Executed `.venv/bin/python -B -W error -u targets/caceres-dmtcs4054-kbroadcast-unique/verify.py`: exited `0`, `ALL_CHECKS_PASSED`.
- Independent clean-room re-implementation (Floyd–Warshall distances + unpruned brute-force enumeration over all $f : V \to \{0, \dots, k\}$ of exact sum $c$ on $P_{10}$ [$k=4$] and $T_3$ [$k=3$], plus exact interval-cover DP over all $k \in [3, 24]$, $n \in [2k+2, 2k+39]$): confirmed $\operatorname{rad}(P_{10}) = 5 > 4$, $\gamma_{B_4}(P_{10}) = 4$ (witness $(0,0,0,3,0,0,0,0,1,0)$), $\operatorname{rad}(T_3) = 4 > 3$, $\gamma_{B_3}(T_3) = 5$, and exact agreement with the path classification (`CLEAN_ROOM_PATH_DP_AND_CLASSIFICATION_OK k=3..24`).

---

## 5. Non-Blocking Cosmetic Nits

- **N1 (Journal name punctuation):** `TARGET.md:9` and `COUNTEREXAMPLE.md:7` write *Discrete Mathematics & Theoretical Computer Science* (`&`), whereas the VoR PDF header on p. 1 prints *Discrete Mathematics and Theoretical Computer Science* (`and`).
- **N2 ($q = 0$ wording in general $n \ge 1$ upper bound):** In `COUNTEREXAMPLE.md:45`, the parenthetical *"the largest $3j+2$ is $3q - 1 < 3q + 1 \le n - 1$ when $r = 2$, and $< n$ when $r = 1$"* implicitly assumes $q \ge 1$ ($n \ge 3$); when $q = 0$ ($n \in \{1, 2\}$), $\{v_{3j+2} : 0 \le j \le q-1\}$ is empty so distinctness holds vacuously (`|S| = 1`), and all counterexamples have $n = 6t + 4 \ge 10$ ($q \ge 3$).
