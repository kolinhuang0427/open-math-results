# Independent Check Report (`check-3`) — `targets/borchert-1999-ep-union-oracle/`

- **Verdict:** **PASS** (Pass 3 — verified all `AUDIT.md` Pass-1 items `#995` and `#1007` fix at `PROOF.md` L41–45)
- **Statement Faithfulness:** **PASS**
  - Checked `TARGET.md` and `PROOF.md` against extracted primary source `tools/.arxiv_cache/eprint/cs_9907041/main.tex` (`arXiv:cs/9907041v1`, §2 `ll. 931–939` defining $\mathrm{EP}$, and §5 `ll. 2066–2068` open question). Every quantifier, relativization, and $\le_{dtt}^p$ convention matches verbatim.
- **Proof Audit (`PROOF.md`):** **PASS**
  - **Gadget Construction & Lemma 1 (`PROOF.md` L14–46):** Verified $P(u) = (-1)^{n+1}\prod_{k=0}^n(u-2^k) = A(u)-B(u)$, $2^n B(u) + C(u) = 2^{K_0} u$, and exact coefficient bounds in revised `L41–45`: $|\gamma_p| \le 2^{n^2+4n+1}$, $|r_p| \le 2^{n^2+5n+1}$, $0 \le M-x \le M$, $m_{\mathrm{top}} = |g_k| = \binom{k}{p_t} \le 2^{n+1} \le 2^{n^2+2n+2}$, $(n-1)$-round bound $|r_k| m_{\mathrm{top}} \le 2^{n^3+2n^2+7n-1} \le 2^{n^3+3n^2+8n+4}$ for $k \ge 2$, and $n$-round bound $c_1 \le 1 + |r_1| \le 2^{n^3+3n^2+8n+4}$ ($B_c = n^3+3n^2+8n+5$).
  - **Recursive Tail-Call Machine $M_r^O$ (`PROOF.md` L49–82):** Disjoint 4-branch stage parser, cancellation of $R_{t^*-1}$ at first accepting query $i^*$ via $A(2^k)=B(2^k)$, power-of-two preservation via $A(0)=2^{n(n+1)/2}$, uniform $\mathrm{poly}(|x|)$ runtime, and $\cup$-closure via $L_1 \oplus L_2$ all verified sound.
- **Author Verification (`verify.py`):** **PASS**
  - `.venv/bin/python targets/borchert-1999-ep-union-oracle/verify.py` exited `0` (`PASS`; Suites 1–4; AST `floats: []`, `truedivs: []`).
- **Independent Exact Verification (`notes/indep_check_check-3.py`):** **PASS**
  - `.venv/bin/python targets/borchert-1999-ep-union-oracle/notes/indep_check_check-3.py` exited `0` (`PASS`, zero floats): Checks 1–3 (`n=1..12` Newton identities & bounds, literal `1024`-tape bitstring `M_2` simulation over all 16 `(n=1,r=2)` pairs, and `R_r` recurrence `n=1..4, r<=4`).
- **Gate 2 Novelty:** Present (`targets/borchert-1999-ep-union-oracle/notes/novelty-gate2-watch-6.md`, PASS per `#986`).
