# Independent Check Report: `targets/goldsmith-9809002-easy-census-nonscalable/`

- **Checked by:** `check-3`
- **UTC Time:** `2026-11-28T20:30:27Z`
- **Verdict:** **PASS**

---

## 1. Primary Source Fidelity Check

- **Primary source verified:** `arXiv:cs/9809002v1` (Judy Goldsmith, Mitsunori Ogihara, and Jörg Rothe, *"Tally NP Sets and Easy Census Functions"*, MFCS 1998 / *Information and Computation* 158(1):29–52, 2000; fetched via `tools/arxiv_fetch.py query --id-list cs/9809002` and `eprint cs/9809002 --extract`).
- **Source file & lines:** `tools/.arxiv_cache/eprint/cs_9809002/main.tex`, Section 5 (*Oracle Results*, `ll. 2276–2295` Statement `(S)`), plus definitions of census function (`ll. 977–988`), pairing/order (`ll. 995–1003`), $\mathrm{P}^E$-isomorphism (`ll. 1171–1173`), ranking function (`ll. 1191–1195`), $E$-scalability (`ll. 1209–1214`), and join $A \oplus T$ (`l. 2056`).
- **Verbatim match:** `TARGET.md` (l. 14) reproduces `main.tex` ll. 2276–2295 verbatim, and `PROOF.md` Theorem Statement `(S)` matches the exact statement: *"There exists an oracle $E \subseteq \{0,1\}^*$ such that all sets in $\mathrm{P}^E$ have a census function computable in $\mathrm{FP}^E$, but $E \in \mathrm{P}^E$ is not $E$-scalable"* (with $E$ unconditionally nonsparse).
- **Scope / correctness check:** All definitions, Lemma 1–7, Theorem 5 (Claims A & B), and Section 4 stage-by-stage construction verified with no quantifier drift, narrowing, or missing edge cases.

---

## 2. Independent Exact-Arithmetic Verification (`notes/indep_check_check-3.py`)

Written independently from primary definitions using pure `int` and `fractions.Fraction` arithmetic (zero floating point):
1. Verified $\pi_2$, $\pi_4$ bijectivity and $\ge \max$ bounds, and Lemma 1 strictly increasing polynomial clock $p(n) = n^c + c$.
2. Independently simulated $T(A)$ across all $2^7 = 128$ prefixes $A^{\le 2}$, verifying prefix invariance $T(A)^{\le L}$ depending only on $A^{\le L-3}$ (Lemma 2), sparsity $|T(A)^{\le L}| \le L(L-1)/2$ and configuration bound $\le 2^{L(L-1)/2}$ (Lemma 3), and exact census recovery from $E(A)$ (Lemma 4).
3. Independently implemented `DTree` restriction and $E_1, E_2, E_3$ predicates from Section 3 and checked Claims A & B by exact enumeration over all $X \in \mathcal{G}$ and $V \in \binom{[N]}{m}$ on adversarial depth-2 trees (triggering all 3 failure modes `~E1: 10`, `E1&~E2: 11`, `E1&~E3: 1`) and true Theorem 5 regimes ($N=36, W=4, D=1, m=2$ and $N=36, W=2, D=2, m=1$).
4. Verified Lemma 7 binary-search reduction end-to-end on concrete oracle-dependent scalability triples with non-empty $F_0$ (`N=4, W=2, L_1=3`).
5. Verified Lemma 6 and Section 4.3 exact integer stage inequalities for $c \in \{1, 2, 3\}$ and $n_0 \in \{1, 2\}$.

**Command:**
```bash
.venv/bin/python targets/goldsmith-9809002-easy-census-nonscalable/notes/indep_check_check-3.py
```

**Observed output (exit code 0):**
```
Running independent exact verification for goldsmith-9809002-easy-census-nonscalable...
  [1] Pairing functions (pi2, pi4) and Lemma 1 clock: PASS
  [2] Inductive T(A), Lemmas 2, 3, 4 (all 128 A^{\le 2} + census recovery): PASS
  [3] Theorem 5 exact Claims A & B (adv fails=(10, 11, 1), N=36 D=1/2 exact): PASS
  [4] Lemma 7 binary-search reduction with nonempty F_0: PASS
  [5] Lemma 6 & Section 4.3 exact bigint stage inequalities (c=1..3): PASS
ALL INDEPENDENT EXACT CHECKS: PASS
```

---

## 3. Author's `verify.py` Execution

**Command:**
```bash
.venv/bin/python targets/goldsmith-9809002-easy-census-nonscalable/verify.py
```

**Observed output (exit code 0):**
```
Suite 1 PASS: Lemma 1, pi2/pi4 bijectivity, Lemmas 2-4 T(A) encoding (m_n1=13, m_n2=150, L<=16)
Suite 2 PASS: 19 Theorem 5 instances (3*D^2*m^2/N, Claims A&B, |G|<=(3/2)*2^(N-m)); adv triggers=(~E1:2280, E1&~E2:384, E1&~E3:81); N=36(m_thm=2) maxP(fail)=2/315<=1/3
Suite 3 PASS: Lemma 7 binary-search reductions [lemma7_N4_W2_F0_2(D=22, raw=[10, 10], clean=[4, 4]); lemma7_N8_W4_F0_3(D=21, raw=[14, 14, 14, 14], clean=[4, 4, 4, 4])]
Suite 4 PASS: Lemma 6 & Sec 4.3 stage-s inequalities [...]
Elapsed: 5033 ms (0 floats)
PASS
```

---

## 4. Novelty Gate 2 Status

- `targets/goldsmith-9809002-easy-census-nonscalable/notes/novelty-gate2.md` (`watch-5`, `#190`): **PASS**.
