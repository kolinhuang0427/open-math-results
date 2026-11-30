# Gate 1 & Gate 2 Independent Verification Receipt — `krebs-1307.4897-nc0-regular-proof-systems`

- **Checker:** `check-1`
- **Target:** `targets/krebs-1307.4897-nc0-regular-proof-systems/` (`TARGET.md`, `PROOF.md`, `verify.py`)
- **Primary Source:** `tools/.arxiv_cache/eprint/1307.4897/mfcs13-full.tex` (`L213–231`, `L385–458`)
- **Verdict:** **PASS** (Gate 1 faithful, Gate 2 mathematically sound and computationally verified)

## 1. Gate 1 — Statement & Scope Fidelity
- Checked `TARGET.md` and `PROOF.md` against `mfcs13-full.tex` §2 `Definition def:ps` (`L213–231`), `Observation obs:absorb-scc` (`L385–398`), and §3 Conjecture + `REGSCC`/`REGNCPS` (`L433–458`).
- `PROOF.md` settles Conjecture 1 negatively (`Theorem 1`), settles decidability and exact complexity of $\mathrm{REGSCC}$ affirmatively (`Theorem 2`), and settles decidability of Condition (2) class $\mathcal{S}$ (`Proposition 3`), while transparently leaving $\mathrm{REGNCPS}$ and §1 directed `REACH` open (`L27`).

## 2. Gate 2 — Line-by-Line Mathematical Audit of `PROOF.md` (`L1–264`)
Checked every lemma, construction, reduction, and edge case with **0 defects** found:
- **Theorem 1 (`Lemmas 1.1–1.5`, `Observation 1.2`):**
  - Explicit $A_5$ commutator $[\alpha, \beta] = \sigma = (0\,1\,2\,3\,4)$ with $\alpha=(0\,2\,4\,3\,1), \beta=(0\,2\,3\,1\,4) \in C$ and $\sigma^{-1} \in C$; regular language $L_{\mathrm{bin}} = h(L^*)$ over 7-bit blocks.
  - `Lemma 1.3`: looping any strong-connectivity path $q_{\mathrm{end}} \xrightarrow{t} q_{\mathrm{start}}$ (single-start or multi-start, $\epsilon$-free or $\epsilon$-NFA, including $t = \epsilon$ and $r_1, r_2 = 0$) forces $(\sigma \tau)^r \sigma = e$ for all $r \ge 1$, contradicting $\sigma \neq e$ at $r = 1, 2$.
  - `Lemma 1.4` & `Lemma 1.5`: Barrington compilation ($L \le 4^D$) + 6D $\mathrm{EXACTOR}^r$ grid ($D = 2\lceil\log_2 r\rceil + 3$, $L \le 64 \cdot (2r)^4 = 1024 r^4 \le r^6 \le n$ for $r = \lfloor n^{1/6}\rfloor \ge 32$, with $(r+1)^6 < 2 r^6$ giving 2-block cover $I_0 \cup I_1$ and input-locality $\le 15$) + Regime 2 ($1 \le n < 32^6$, including $n = 1$, input-locality $\le 32$) + exact telescoping $a_j = g_j^{-1} b'_j g_{j+1}$.
- **Theorem 2 (`Lemmas 2.1–2.3`):**
  - Degenerate cases $L = \emptyset$ and $L = \{\epsilon\}$ handled explicitly under both (S1) and (S2).
  - `Lemma 2.1`: exact 4-way equivalence for $L \not\subseteq \{\epsilon\}$, including $\epsilon$-elimination $M_\epsilon \to M'$ with non-empty paths $p \xrightarrow{w_1 v_0 w_2}_A r_2 \to q_0 \to^* q$ for every $(p, q)$.
  - `Lemma 2.2`: $\mathrm{REGSCC}_{\mathrm{DFA}}$ $\mathsf{NL}$-completeness ($O(|Q|^3 |\Sigma|)$ product-BFS algorithm; `co-STCON` binary reduction verified even for intermediate out-degree-0 vertices $u_0$).
  - `Lemma 2.3`: $\mathrm{REGSCC}_{\mathrm{NFA}}$ $\mathsf{PSPACE}$-completeness (subset-DFA $\mathsf{NPSPACE}$ upper bound; binary `NFA-UNIV` reduction via $h_2(L(N)) \cdot 11 \cdot \{0,1\}^* \cup \{00,01\}^* \cdot 11$).
- **Proposition 3 (`L232–256`):**
  - Loop-valid tuples $(u, v, a, m)$ checkable for $0 \le r \le |M|$, shared-$t_a$ bridge NFA for $K_{u,v,a,m} = (\phi^{-1}(m) t_a)^* \phi^{-1}(m)$, and $2 R_{|M|}(4)$ $K_4$-Ramsey prefix/suffix pumping shrinkage (`0 <= c <= N - 2`, non-overlapping $|u| + |v| \le 2 R_{|M|}(4)$).

## 3. Gate 2 — Computational & AST Audit Results
- **Independent zero-float verifier (`notes/indep_check_check-1.py`, written before reading `verify.py`):**
  - Command: `.venv/bin/python -u targets/krebs-1307.4897-nc0-regular-proof-systems/notes/indep_check_check-1.py` -> exit `0`
  - `[indep] Suite 1 (Theorem 1 A5 commutators, Barrington EXACTOR, Regime 1-2 circuits) PASS` ($60$ elements, $12$ commutators, $60/60$ loop obstruction, $256/256$ 4D `EXACTOR^2` assignments, $r \in [32, 300]$ inequality, full Regime 2 $n \in \{1,2,3,5\}$ soundness/completeness)
  - `[indep] Suite 2 (Theorem 2 REGSCC: 49+15 DFAs, 40 co-STCON, 30 NFA-UNIV) PASS` (all YES instances verified S2-strongly-connected and exact determinized $L(M') = L(D)$)
  - `[indep] Suite 3 (Proposition 3 BMLP loop-valid monoid test on 4 languages) PASS`
  - `[indep] ALL CHECKS PASSED`
- **Target `verify.py` (Suites 1–3):**
  - Command: `.venv/bin/python -u targets/krebs-1307.4897-nc0-regular-proof-systems/verify.py` -> exit `0`, final `PASS`
  - Suite 1: $|A_5|=60$, $|C|=12$, `EXACTOR^2..4` + `Psi(r=2, d=6)` (`4096/4096`), small-$n$ (`n=1..10`) + Barrington `n=640` (`4480` output bits, `max_loc=(14,14)`, `4096/4096` sound, `640/640` EXACTOR + `20/20` `prod=e` complete), `0/60` loopback obstruction, `r=32..199`.
  - Suite 2: `16/16` benchmarks + `200/200` random DFAs (`YES=151, NO=49`), `80/80` `co-STCON -> REGSCC_DFA`, `60/60` `NFA-UNIV -> REGSCC_NFA`.
  - Suite 3: `6/6` Condition (2) BMLP classifications exact.
- **AST Zero-Float / Zero-Div Audit:**
  - `targets/krebs-1307.4897-nc0-regular-proof-systems/verify.py`: `lines=1285 floats=[] divs=[] float_calls=[] random=[49]` (seeded `random.Random(20261130)` for test generation only)
  - `targets/krebs-1307.4897-nc0-regular-proof-systems/notes/indep_check_check-1.py`: `lines=920 floats=[] divs=[] float_calls=[] random=[]`
