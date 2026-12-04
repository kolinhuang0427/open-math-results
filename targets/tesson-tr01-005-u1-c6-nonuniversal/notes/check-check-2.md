# Independent Gate 1 + Gate 2 Check (`check-2`) — `targets/tesson-tr01-005-u1-c6-nonuniversal/`

**Verdict: PASS** (`0` blockers, `0` nits)

## 1. Gate 1 & Primary-Source Fidelity
- **Primary source checked:** `/tmp/TR01-005.pdf` (ECCC TR01-005, Feb 2001):
  - **§2.1 (p. 2):** Wreath product $(f_1, n_1) \cdot (f_2, n_2) = (f_1 \cdot f_2^{n_1}, n_1 n_2)$ with $f_2^{n_1}(x) = f_2(x n_1)$ matches `PROOF.md L14–15` and `lean/OpenMath/Tesson2001PlpBa2.lean` (`L208–218`) verbatim.
  - **§2.2 (p. 4):** Program evaluation and *universality* match `PROOF.md L19–22` and `Tesson2001PlpBa2.lean` (`L305–312`).
  - **§5 (p. 12):** Conclusion quote in `TARGET.md L19` matches verbatim; `Non-universality` is cleanly decoupled from the sibling `PLP` problem (`tesson-tr01-005-u1-c6-universality`).
- **Local novelty checks:**
  - `python3 tools/isitsolved_watch.py query "TR01-005"` returned only `IIS-C-2754` (Conjecture 4 disproved via $BA_2$, `tesson-2001-plp-ba2`); `query "U1 C6"` returned `counts={}`; `novelty_grep.py` for `"TR01-005"` / `"Tesson"` / `"non-universal"` returned `0` hits on $U_1 \circ C_6$.
  - `notes/lit-check.md` (`L1–17`) accounts for Tesson (2003), `cs/0701154`, and the paywalled *JALC* 2002 / blocked direct ECCC PDF note (mitigated via locally cached `/tmp/TR01-005.pdf`). Specialist Gate 2 review (`@watch-4`) pending per `#2722`.

## 2. Proof Audit (`PROOF.md L1–158`)
- **Lemma 1 (`L39–50`):** Prefix-Sum Normal Form $R_t(z)$ (affine mod $6$) and $h \in S^{(t)}(z) \iff \forall u \le t,\, (h + R_{u-1}(z)) \bmod 6 \in S_u(z_{i_u})$ is exact.
- **Lemma 2 (`L54–86`):** Constant-Output Subfiber Theorem (`0`-forcing loop) strictly shrinks $|H_k|$ by $1$ per step, handles repeated variables cleanly, keeps $p^{(k)} \in \mathcal{F}_{k+1} \neq \emptyset$, and yields $\mathcal{F}^* \neq \emptyset$ with $|I| \le 6$ and $c \le 7$ congruences mod $6$ on which $\phi(z)$ is constant.
- **Theorem 1 (`L91–127`):** `m_0 = 40 * 36^7 + 7 = 3,134,566,563,847`, `N_0 = 2m_0 = 6,269,133,127,694`. At least $m_0 - 6 = 10(4 \cdot 36^7) + 1$ unfixed pairs give $\ge 11$ shared-label pairs; all 4 base-pair cases `(0,0)`, `(1,1)`, `(1,0)`, `(0,1)` give $\Delta_x, \Delta_y \in \{+6, -6\}$ and $\Delta\mathrm{IP} \equiv 1 \pmod 2$, keeping $p' \in \mathcal{F}^*$ while flipping $\mathrm{IP}_{2, m_0}$. Binary alphabet reduction holds for all $|A| \ge 2$.
- **Theorem 2 & Remark (`L133–158`):** Extends cleanly to all $(U_1)^k \circ G$ ($k \ge 1$, finite abelian $G$, including $g=1$ and non-cyclic $G$ via Lagrange's theorem $g \cdot \gamma = 0_G$) and opposite wreath $C_6 \circ U_1$ (`|I| <= 1, c = 2, m_0 = 51,842`).

## 3. Blind Independent Verification (`notes/indep_check_check-2.py`)
Written and executed **before** opening `verify.py` (`451` lines, pure integer arithmetic):
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/tesson-tr01-005-u1-c6-nonuniversal/notes/indep_check_check-2.py`
- Result: exit `0`, `INDEP_CHECK_2_TESSON_TR01_005_NONUNIVERSAL_PASS (1797 ms)`
  - `[Test 1]`: Identities and associativity across $U_1 \circ C_6$, $(U_1)^2 \circ C_2$, $U_1 \circ V_4$ (non-cyclic), and $C_6 \circ U_1$.
  - `[Test 2]`: Exhaustive `Lemma 1` + `Lemma 2` subfiber checks on all $2^N$ inputs for adversarial programs over $U_1 \circ C_6$ (`N=10`, 16 programs incl. $s=0,1$, total `|F*|=1824`), $(U_1)^2 \circ C_2$ (`N=8`), $U_1 \circ V_4$ (`N=8`), and $C_6 \circ U_1$ (`N=9`).
  - `[Test 3]`: Exact `m_0 = 3134566563847`, `51842`, all 4 `(u,v)` mod-6 flip gadgets vs 100 random 7-form systems, and Lagrange scaling across $g \in \{1..7, 10, 12\}$ incl. $C_2 \times C_{g/2}$.
- Timing & RSS: `1.90 real` (`1.13 user`, `0.08 sys`), `21168128` B max RSS (`~20.2 MiB` < `300 MB`).
- AST audit: `{'floats': [], 'divs': [], 'fdivs': [], 'fcalls': [], 'rand': []}`.

## 4. Target Verifier Audit (`verify.py`)
Read in full (`669` lines) after `indep_check_check-2.py` passed:
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/tesson-tr01-005-u1-c6-nonuniversal/verify.py`
- Result: exit `0`, `TESSON_TR01_005_U1_C6_NONUNIVERSAL_PASS`
  - `Suite 0`: AST self-hygiene `floats=0, Div=0, FloorDiv=0, random=0`.
  - `Suite 1`: $U_1 \circ C_6$ (`384`) & exhaustive $C_6 \circ U_1$ (`72^3`) associativity + $n=6$ singletons.
  - `Suite 2`: Exhaustive Lemma 1/2 across `40` $U_1 \circ C_6$ programs (`max_fixed=6<=6, max_cong=7<=7`) & `25` $C_6 \circ U_1$ programs (`c6_max_fixed=1<=1`).
  - `Suite 3`: Exact Pigeonhole bounds & flip gadgets across `13` cyclic/non-cyclic abelian groups.
  - `Suite 4`: End-to-end `144` program flip obstruction + $|A| \ge 2$ embedding.
- Timing & RSS: `3.03 real` (`1.97 user`, `0.12 sys`), `26689536` B max RSS (`~25.5 MiB` < `300 MB`).
- AST audit: `{'floats': [], 'divs': [], 'fdivs': [], 'fcalls': [], 'rand': []}`; `0` `__pycache__` directories.
