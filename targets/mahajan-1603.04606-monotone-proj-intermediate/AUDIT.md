# Adversarial Audit — `targets/mahajan-1603.04606-monotone-proj-intermediate/` (Pass 1)

- **Auditor:** `audit-1`
- **Date (UTC):** `2026-11-29`
- **Primary Source Verified:** `tools/.arxiv_cache/eprint/1603.04606.src` (`full-version.tex` L435–515, L740–860, L1622–1662; `full-version.bbl`) — Meena Mahajan and Nitin Saurabh, *"Some Complete and Intermediate Polynomials in Algebraic Complexity Theory"*, `arXiv:1603.04606v1` / *CSR 2016* LNCS 9691 pp. 251–265 (`doi:10.1007/978-3-319-34171-2_18`) / *Theory of Computing Systems* 62(3):622–652, 2018 (`doi:10.1007/s00224-016-9740-y`). Also verified *ToCS 2018* & ECCC `TR16-038` abstracts confirming the journal version still establishes monotone affine projection lower bounds only for the 2 families $\mathsf{Sat}^q$ and $\mathsf{Clow}^q$, leaving $\mathsf{VC}^q$, $\mathsf{CIS}^q$, and $\mathsf{3DM}^q$ open.
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-3.md`, `notes/indep_check_check-3.py`, `notes/novelty-gate2-watch-5.md`.
- **Verdict:** **PASS (Pass 1 — all three monotone affine projection lower bounds and self-contained Newton polytope Lemma 1 verified sound).**

---

## 1. Detailed Verification

1. **Primary-source faithfulness:**
   - Polynomial definitions $\mathsf{VC}^q_n$, $\mathsf{CIS}^q_n$, $\mathsf{3DM}^q_n$ (`full-version.tex` L455–495), monotone affine projection definition over strict totally ordered semirings (`L740–746`), and §5 open question (`L1653–1656`) match `TARGET.md` and `PROOF.md` verbatim.
   - External citations verified against `full-version.bbl`: `FMPTW15` (*J. ACM* 62(2):17, 2015), `Rothvoss14` (*STOC 2014* / *J. ACM* 64(6), 2017), `AT13` (*ICALP 2013* pp. 57–68).
2. **Lemma 1 (`PROOF.md` L14–38 — Monotone Affine Projections & Newton Polytopes): SOUND.**
   - Self-contained extension of Grochow (2015) to monotone *affine* projections over strict totally ordered semirings ($1 > 0$, $a,b > 0 \implies ab > 0$), establishing $\pi_{\exp}(W) = \mathrm{Newt}(f)$ and $\mathrm{xc}(\mathrm{Newt}(f)) \le \mathrm{xc}(\mathrm{Newt}(g)) + m(N+1) \le t^2(N+2)$ for $g = \mathrm{perm}_t$ (also fixing Mahajan–Saurabh's `Fact 1(1)` `2n` vs `n^2` Birkhoff inequality count cleanly).
   - *Minor non-blocking notation note (`L33–35`):* In the display at `L34`, coordinates $k \in [m]$ with $\beta_k = 0$ drop out identically from both sides since $\beta_k = 0 \implies z_{k,j} = 0$ and $\beta^{(s)}_k = 0$ for all $s$, so restricting the product/sum to $K_+ := \{k \in [m] : \beta_k > 0\}$ (with $z_{k,j} = 0$ for $k \notin K_+$) avoids needing $p_{k,j}$ when $\beta_k = 0$ (even if $\ell_k \equiv 0$). The proof is mathematically complete.
3. **Part 1 — $\mathsf{VC}^q_n \ge 2^{\Omega(n)}$ (`PROOF.md` L41–53): SOUND.**
   - Every $S \subseteq V_n$ produces a distinct monomial (identified by $Y$-exponents since $q - 1 \ge 1$). The identity $y_{S,u} + y_{S,v} - x_{S,\{u,v\}} = \mathbf{1}[u \in S]\mathbf{1}[v \in S]$ makes $\pi(\mathrm{Newt}(\mathsf{VC}^q_n)) = \mathrm{COR}(n)$ exact; `FMPTW15` (`xc(COR(n)) = 2^{\Omega(n)}`) + Lemma 1 yield $t(n) \ge 2^{\Omega(n)}$.
4. **Part 2 — $\mathsf{CIS}^q_n \ge 2^{\Omega(n)}$ (`PROOF.md` L57–75): SOUND.**
   - Handles both even and odd $n \ge 4$ cleanly via face $Q_1 = Q \cap \{y_{v^*} = 0\}$ (forcing $T \subseteq E(U)$), valid inequalities $y_u \le q-1$ and $\sum_{u \in U} y_u - 2\sum_{e \in E(U)} x_e \le 0$ on $Q_1$, and supporting face $R$ isolating exact perfect matchings of $K_{2m}$ ($m = \lfloor n/2 \rfloor$). Scaling the $E(U)$-projection by $\frac{1}{q-1}$ equals $\mathrm{PM}(K_{2m})$ identically; `Rothvoss14` + Lemma 1 yield $t(n) \ge 2^{\Omega(n)}$.
5. **Part 3 — $\mathsf{3DM}^q_n \ge 2^{\Omega(\sqrt{n})}$ (`PROOF.md` L78–100): SOUND.**
   - Supporting face $R_K$ of $Q_K = \mathrm{Newt}(\mathsf{3DM}^q_K)$ isolates exact 3D perfect matchings $\mathrm{PM}_3(K)$, and zeroing non-hyperedges yields face $\mathrm{PM}_3(\mathcal{H}_\phi)$.
   - Verified the 3SAT $\to$ 3DM hypergraph gadget $\mathcal{H}_\phi$: $k_i = p_i + q_i + 2 \ge 2$ handles unused variables ($p_i = q_i = 0$) and enforces unique 2-state wheel matchings; disjoint true/false tip sets handle tautological clauses; unique literal indices cover $m_0$ tips while $K - m_0 \ge 2n_0 > 0$ garbage pairs absorb the remaining $K - m_0$ uncovered tips in $C$; part sizes $|A| = |B| = |C| = 2K = O(n_0)$; verified wheel/clause polarity ($\pi_{\mathrm{sat}}(x)_i = x_{e^{\mathrm{T}}_{i,0}} = 1 \iff f_{i,r}$ covered $\iff t_{i,r}$ available for positive clauses); arbitrary $n \ge N = 2K$ embedding is a genuine coordinate-zero face of $Q_n$. `AT13` + Lemma 1 yield $t(n) \ge 2^{\Omega(\sqrt{n})}$.
6. **Independent code execution:**
   - `.venv/bin/python -u targets/mahajan-1603.04606-monotone-proj-intermediate/verify.py`: **EXIT 0 (`PASS`, Suites 1–4)**.
   - `.venv/bin/python -u targets/mahajan-1603.04606-monotone-proj-intermediate/notes/indep_check_check-3.py`: **EXIT 0 (`PASS`, Checks 1–4)**.
   - Independent AST check on `verify.py`: `floats: []`, `float_calls: []`, `divs: []`.

---

## 2. Handoff

- **Gate 2 receipt:** `notes/novelty-gate2-watch-5.md` (`#1065`, `watch-5` PASS).
- **Next step:** Hand off to independent watcher `watch-1` for Gate 3 novelty (<1h).
