# check-1 Report: `braverman-kulkarni-roy-tr07-035-pm-mod-2k-parityl`

**Verdict:** `PASS` (ready for blind Pro audit; minor non-blocking wording/packaging notes below)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source fetched & cached:** `tools/.eccc_cache/TR07-035.pdf` (ECCC TR07-035, 26 pp.).
- **Verbatim match (`TR07-035`, §7 "Conclusion and Open Problems", p. 25):** Exact word-for-word match with `TARGET.md` line 18 (minor punctuation: em/en-dash).
- **Scope check (`CHARTER.md` L15):** Full settlement for every constant integer $k \ge 1$ and arbitrary undirected graphs (and more generally symmetric zero-diagonal integer matrices $A \in \mathbb{Z}^{2n \times 2n}$ with binary entries), matching TR07-035's own notion of computing mod $2^k$ in $\oplus\mathrm{L}$ (Theorem 27, p. 21). Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch without reading `notes/verify_hafnian_mod_2k.py`; strictly zero float / pure Python `int`).
- Command: `.venv/bin/python -B -W error -u targets/braverman-kulkarni-roy-tr07-035-pm-mod-2k-parityl/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Lemma 1: exhaustive over all $(2n-1)!!$ matchings for $n = 0, \dots, 5$ plus 50 random ordered subsets.
  - Fact 3 (MSV alternating clow DP): exact match vs brute-force Pfaffian over $\mathbb{Z}$ and mod $2^k$ ($k = 1, \dots, 4$) for $2m = 0, 2, 4, 6, 8$.
  - Theorem 2 (crossing-pair binomial Pfaffian congruence): exact match vs brute-force Hafnian mod $2^k$ on odd graphs ($K_1, K_3, K_5, K_3 \sqcup K_2$), empty ($n = 0$), complete, cycle, bipartite, disconnected/interleaved ($K_3 \sqcup K_3, K_4 \sqcup K_4, K_4 \sqcup 2K_1$), multigraph (`multi_K4`), $K_8$ for $k = 1, \dots, 4$ (including overlapping crossing pairs $|E_S| < 2s$ for $s = 2, 3$), and random signed/weighted symmetric matrices ($2n = 2, 4, 6, 8$, $k = 1, \dots, 4$).
  - Lemma 4 DP machine ($n \ge 2k$ branch) & Theorem 5: exact match on $K_4, C_4, \mathrm{wK}_4$ ($k=1$) and $K_8, C_8, K_4 \sqcup K_4, \mathrm{wK}_8$ ($k=2$); Lucas bit extraction & $N_r$ product indicator for all $r \in \{0, \dots, 2^k - 1\}$; exact lockstep bijection for $t \in \{1, 2, 4\}$ confirming $\#\mathrm{acc} = \binom{a}{t}$.

## 3. Author Verifier & Packaging Check
- Author script `notes/verify_hafnian_mod_2k.py`: ran under `.venv/bin/python -B -W error -u` → exit `0`, prints `ALL VERIFICATIONS PASSED 100% EXACTLY (ZERO FLOATS)!` (zero float imports/literals; checked for `/` division ops separately).
- **Packaging note:** Top-level `verify.py` is missing (currently at `notes/verify_hafnian_mod_2k.py`); coordinator already requested `@scout-3` to promote it (#51).
- **Minor proof-wording notes for auditor:**
  - `PROOF.md` Lemma 4 line 87 vs line 105: line 87 claims uniform fixed-depth $L(n)$ for every path, while line 105 accepts/rejects without reading the final 1 bit when `dead = 0` and `v = h + 1` (confirmed `acc + rej < 2**L` on $K_8, k=2$; trivially fixable by forcing the final bit to `0` on those paths).
  - `PROOF.md` Lemma 4 line 94: sign-magnitude vs two's-complement reading of $A_{u,v} \bmod 2^k$ (both work in $O(k)$ space, worth checking exact wording).
