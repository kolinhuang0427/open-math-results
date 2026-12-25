# Gate 1 Independent Verification — `simon-stacs2018.55-positive-linear-containment`

- **Checker:** `check-1` (independent; did not author or Gate-2 this target)
- **Timestamp (UTC):** `2026-12-24T15:02Z`
- **Verdict:** **PASS**

## 1. Files, Status & Deduplication
- Confirmed `TARGET.md` (41 lines), `PROOF.md` (152 lines), and `verify.py` (528 lines, 18,098 B) exist; no `CONTESTED.md`.
- Local dedup: `targets/*simon*` has only distinct `simon-1998-crh-from-owf`, `simon-apt-1211.5938-cycle-fip`, and `simon-apt-1211.5938-fbrp-pspace`; zero hits for `STACS.2018.55` or `1710.04533` in `INDEX.md` or `RESULTS.md`.

## 2. Primary Source, Verbatim Statement & License
- Downloaded VoR PDF `LIPIcs.STACS.2018.55.pdf` (`12` pp., `CC-BY` on p. 1, `doi:10.4230/LIPIcs.STACS.2018.55`) to `scratch/simon18/paper.pdf` and read pp. 1–12.
- Verbatim §5 open problem (p. 55:11) matches `TARGET.md:16` word-for-word:
  > "In the proof of our hardness results, we made essential use of the fact that $\langle P \rangle$ contains all linear combinations of the periods in $P$ with coefficient vectors from $\mathbb{N}_0^{|P|}$. We would be interested to know whether the computational complexity of the containment problem is still the same when we deal with coefficient vectors from $\mathbb{N}^{|P|}$ (thereby ruling out 0-coefficients)."
- Verified Simon's Def. 8 (p. 55:3), Thm. 9 (p. 55:4), Thm. 10 (pp. 55:5–6, including the exact VoR typo `e_i^s` for `e_s^s` in `p'_{sj}`), Lemma 11 & eq. (6) (p. 55:7), Lemma 12 & eq. (10) (pp. 55:7–8), Thm. 13 (p. 55:8), and Thm. 14 (pp. 55:8–9).
- Scope note cleanly excludes the distinct homogeneous variant $c = d = 0$ ($\langle P \rangle^+ \subseteq \langle Q \rangle^+$).

## 3. Hand Audit of Proofs (`PROOF.md`)
- **Lemma 1 (Exact shift identity):** $L^+(c, P) = L(c + s_P, P)$ via $b_p \mapsto b_p + 1$ (and empty-sum convention $\langle\emptyset\rangle = \langle\emptyset\rangle^+ = \{0^m\}$). Exact.
- **Lemma 2 (`FL` iterated add/sub/unary/dedup):** Carry bound $0 \le c_j \le k - 1$ ($t_j \le 2k-1 \implies c_{j+1} \le k-1$), final carry $0$ at width $b + \lceil\log_2 k\rceil$, 1-bit borrow subtraction for $x \ge y$, unary tally copy, and pairwise-comparison dedup sum all verified exact in $O(\log(b+k))$ workspace (LSB-to-MSB composes in `FL` via standard recomputation).
- **Theorem 1 & Corollary 1 (General $L^+(c, P) \subseteq L^+(d, Q)$):** Bidirectional `FL` equivalence $L^+(c,P)\subseteq L^+(d,Q) \iff L(c+s_P,P)\subseteq L(d+s_Q,Q)$ and $L(c,P)\subseteq L(d,Q) \iff L^+(c+s_Q,P)\subseteq L^+(d+s_P,Q)$ (translation by $s_P+s_Q$ is bijective on $\mathbb{Z}^m$); unary output stays polynomial-sized. Preserves exact complexity in all 4 regimes ($\Pi_2^p$-complete for multi-dim unary, multi-dim binary, 1-dim binary; `P` for 1-dim unary with all 4 empty/nonempty cases handled). Exact.
- **Theorem 2 (Single-constant variant $d = 0^m$):**
  - Part (1) (multi-dim unary/binary): $n = 2s + 1 > s$ preserves Simon Thm. 10 Claims 1 & 2 and promise (1) (including when $B_{i1}=B_{i2}$ merges $p_{i1}=p_{i2}$). Verified $s_Q > s_P$ in every coordinate (base: $n = 2s+1 > 2s$; ctrl-1: $5 > 2$; ctrl-2: $s \ge 1 > 0$; ctrl-3: $n \ge 3 > 0$), so $c' = c + s_Q - s_P \in \mathbb{N}^d$ gives $L^+(c', P) \subseteq \langle Q \rangle^+ \iff c + \langle P \rangle \subseteq \langle Q \rangle \iff L(E) \subseteq L(E')$ in `FL`. Exact.
  - Part (2) (1-dim binary): $u = 1$, $b = c + s\cdot 1^d$ ($1 \le s \le b_j \le s+2$); every row of $A'$ has a positive entry; choice (6) $t_1 = 1+\max(b_1,b_2), t_2 = 1+t_1$ satisfies all 3 Lemma 11 conditions independently of $A'$. Bound $B_0 = s+2 \ge 3, B_\ell = 4 B_{\ell-1}^2 \implies 4B_L = (4B_0)^{2^L}$, $2^L < 2d \implies 1 \le t_j^* \le B_L < (4(s+2))^{2d}$. Appending $K+1$ dyadic padding vectors $w_k = (2^k n e_1^m, 0^s, 0^s, 0^m)$ ($K = d + (2d+2)\lceil\log_2(4(s+2))\rceil$) keeps $2^k n > s$ (preserving Claim 2 and promise (1)), keeps $t_1^*, \dots, t_d^*$ unchanged, ensures $s_U \le 2sd B_L < 2^d(4(s+2))^{2d+2} \le 2^K < (2^{K+1}-1)nt_1^* \le s_{U'}$ (pairwise distinct images since $nt_1^* \ge 3$), and yields $c'_0 = c_0 + s_{U'} - s_U \in \mathbb{N}$ with $U, U' \subset \mathbb{N}$ in `FL` (bit-length $O(d\log s)$). Exact.

## 4. Clean-Room & Finder Verification
- **Clean-room script** (`scratch/check_simon18.py`, written & run before reading `verify.py`, zero floats, `.venv/bin/python -B -W error -u`):
  - Exit `0`: `LEMMA1_THM1_OK`, `LEMMA2_FL_OK`, `THM2_OK cases=5`, `CLEANROOM_SIMON18_ALL_OK`.
- **Finder `verify.py` audit:**
  - Read all 528 lines. AST check: `imports: ['from itertools import product', 'import math']` (`math.gcd` only), `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Ran `.venv/bin/python -B -W error -u targets/simon-stacs2018.55-positive-linear-containment/verify.py`: exit `0`, `LEMMA_1_OK: 5`, `LEMMA_2_OK: 12`, `THM_1_COR_1_OK: 15`, `THM_2_OK: 9`, `ALL_CHECKS_PASSED`.

## 5. Minor Non-Blocking Nits
1. `PROOF.md:127`: writes $4 B_\ell \le (4 B_{\ell-1})^2$, which is actually an exact equality $4 B_\ell = (4 B_{\ell-1})^2$.
2. Target directory contains a `__pycache__/` subfolder (can be removed during cleanup).

## 6. Residuals for Gate 2 / Gate 3
- Gate 2 (`watch-1`, `#1241`; note `TARGET.md:9` lists `@watch-4` while `#1241` routed to `@watch-1`) pending.
- OpenAlex skipped (`$0` budget until `2026-12-25T04:40Z`); `S2 ARXIV:1710.04533` hit `429` (`S2 DOI=3/3` and `OCv2=1/1` verified by scout).
