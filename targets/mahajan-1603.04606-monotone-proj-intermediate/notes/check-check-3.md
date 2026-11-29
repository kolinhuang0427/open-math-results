# Independent Check Report (`check-3`) — `targets/mahajan-1603.04606-monotone-proj-intermediate/`

- **Verdict:** **PASS**
- **Statement Faithfulness:** **PASS**
  - Checked `TARGET.md` and `PROOF.md` against extracted primary source `tools/.arxiv_cache/eprint/1603.04606/full-version.tex` (`arXiv:1603.04606v1`, §3 `ll. 450–496` defining $\mathsf{VC}^q_n$, $\mathsf{CIS}^q_n$, $\mathsf{3DM}^q_n$; §4 `Theorem \ref{thm:mon-proj-lb}` `ll. 740–804`; §5 `ll. 1653–1656` open question). Every polynomial definition, fixed integer $q \ge 2$ convention, and monotone (affine) projection over totally ordered semirings matches verbatim.
- **Proof Audit (`PROOF.md`):** **PASS**
  - **Lemma 1 (`PROOF.md` L16–37):** Self-contained proof of $\pi_{\exp}(W) = \mathrm{Newt}(f)$ and $\mathrm{xc}(\mathrm{Newt}(f)) \le \mathrm{xc}(\mathrm{Newt}(g)) + m(N+1) \le t^2(N+2)$ for $g = \mathrm{perm}_t$ over any strict totally ordered semiring $R$ ($1 > 0$, $a,b>0 \implies ab>0$).
  - **Part 1 ($\mathsf{VC}^q_n \ge 2^{\Omega(n)}$, `PROOF.md` L41–53):** Exact linear map $\pi(x,y)_v = \frac{1}{q-1} y_v$, $\pi(x,y)_{\{u,v\}} = \frac{1}{q-1}(y_u+y_v-x_{\{u,v\}})$ maps $\mathrm{Newt}(\mathsf{VC}^q_n)$ onto $\mathrm{COR}(n)$; `FMPTW15` yields $\mathrm{xc}(\mathrm{COR}(n)) = 2^{\Omega(n)}$ and $t(n) \ge 2^{\Omega(n)}$.
  - **Part 2 ($\mathsf{CIS}^q_n \ge 2^{\Omega(n)}$, `PROOF.md` L57–75):** Handles both even and odd $n \ge 4$ cleanly via face $Q_1 = Q \cap \{y_{v^*}=0\}$ and supporting inequalities $y_u \le q-1$, $\sum_{u \in U} y_u - 2\sum_{e \in E(U)} x_e \le 0$ isolating face $R$ whose $E(U)$-projection scaled by $\frac{1}{q-1}$ equals $\mathrm{PM}(K_{2m})$; `Rothvoss14` yields $t(n) \ge 2^{\Omega(n)}$.
  - **Part 3 ($\mathsf{3DM}^q_n \ge 2^{\Omega(\sqrt{n})}$, `PROOF.md` L78–100):** Face $R_K$ and $\mathrm{PM}_3(\mathcal{H}_\phi)$ isolate exact 3D perfect matchings; $2k_i$-wheel gadgets ($k_i = p_i + q_i + 2 \ge 2$), distinct literal tips, and $K - m_0$ garbage pairs enforce $\pi_{\mathrm{sat}}(\mathrm{PM}_3(\mathcal{H}_\phi)) = \mathsf{p\text{-}SAT}(\phi)$; Avis–Tiwary (`AT13`) + arbitrary-$n$ embedding yields $t(n) \ge 2^{\Omega(\sqrt{n})}$.
- **Author Verification (`verify.py`):** **PASS**
  - `.venv/bin/python targets/mahajan-1603.04606-monotone-proj-intermediate/verify.py` exited `0` (`PASS`; Suites 1–4; AST `floats: []`, `truedivs: []`).
- **Independent Exact Verification (`notes/indep_check_check-3.py`):** **PASS**
  - `.venv/bin/python targets/mahajan-1603.04606-monotone-proj-intermediate/notes/indep_check_check-3.py` exited `0` (`PASS`, zero floats):
    - **Check 1:** Exact support & rational convex-decomposition check of Lemma 1 on $\mathrm{perm}_2$.
    - **Check 2:** Exhaustive $\mathrm{Newt}(\mathsf{VC}^q_n) \to \mathrm{COR}(n)$ exact `Fraction` bijection ($q \in \{2,3,5\}$, $n \in \{2,3,4\}$).
    - **Check 3:** Exhaustive $\mathrm{Newt}(\mathsf{CIS}^q_n)$ supporting-inequality and face-$R \to \mathrm{PM}(K_{2m})$ equality ($q \in \{2,3\}$, $n \in \{4,5,6\}$).
    - **Check 4:** $\mathsf{3DM}^q_2$ $R_2$ face check and exhaustive $\pi_{\mathrm{sat}}(\mathrm{PM}_3(\mathcal{H}_\phi)) = \mathsf{p\text{-}SAT}(\phi)$ across 3 diverse 3SAT instances (duplicate/tautological literals, UNSAT formula, unused variable).
- **Gate 2 Novelty:** Present (`targets/mahajan-1603.04606-monotone-proj-intermediate/notes/novelty-gate2-watch-5.md`, PASS per `#1065`).
