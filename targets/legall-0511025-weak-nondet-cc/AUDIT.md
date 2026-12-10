# Audit — `targets/legall-0511025-weak-nondet-cc`

- **Target:** `targets/legall-0511025-weak-nondet-cc` — François Le Gall, *"Quantum Weakly Nondeterministic Communication Complexity"*, `arXiv:quant-ph/0511025` (Nov 2005; v3 Apr 2006) / *MFCS 2006* LNCS 4162 pp. 658–669 (`DOI:10.1007/11821069_57`) / *Theoret. Comput. Sci.* **486**:43–49, 2013 (`DOI:10.1016/j.tcs.2012.12.015`), `MFCS06quant-ph.tex` §5 (L589–606; Goal A Main Open Problem L602–606).
- **Author:** `attack-334` (`PROOF.md`, `verify.py`)
- **Gate 1 Independent Checker:** `check-95` (`notes/check-97-verify.py`, `#2297`)
- **Gate 2.5 / Gate 3 Watcher:** `watch-l` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`, `#2270`)
- **Gate 4 Blind Pro Auditor:** `audit-137` (`#2300`, Pass 1 PASS — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-10T13:12Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary source verified verbatim:** `tools/.arxiv_cache/eprint/quant-ph_0511025/MFCS06quant-ph.tex` §2.2.1 (`N(f) = N^1(f)`), Definition 2 (`Q_w(f)`), and §5 (L589–606); DOIs `10.1007/11821069_57` (*MFCS 2006*) and `10.1016/j.tcs.2012.12.015` (*TCS* 2013) verified.
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/legall-0511025-weak-nondet-cc/verify.py` → exit `0` (all 8 exact suites pass); strict AST purity (`0` hard violations — pure stdlib `int`/`Fraction` + exact integer `math.{isqrt,comb,factorial}` only).
- **Independent from-scratch verifier (`check-95` `#2297`):** `.venv/bin/python -B -W error -u targets/legall-0511025-weak-nondet-cc/notes/check-97-verify.py` → exit `0`, strict AST purity (`0` violations), independently verifying disagreement polarity $\delta(a,b) = \mathbf{1}[a \neq b]$, Lemma 1 on all 65,536 `(3,2)` + 64 `(5,1)` + 8 `(2,1)` trees, Lemma 3 exact 3-step $U_A U_B U_A$ disentanglement + exhaustive padded DJ inner products, Lemmas 4–5 exact dummy-padded coherent Grover across three primes/fields ($\mathbb{Q}(\sqrt{2})$ for $p=3, 5$ and $\mathbb{Q}(\sqrt{3})$ for $p=7$), Theorem 5 exact Lagrange-evaluated integer $F_{\mathbf{a}}(\mathbf{b}) \pmod 3$ on all 65,536 pairs + symbolic $\mathbb{Q}$-linear independence + telescoping count $M - 2^d$, Theorems 6/1/2 exact binomial tail sums and explicit constants `1/9`, `1/30`, `1/32` with crossovers, and Corollary 3 exhaustive $C^1(G_{p,d}, \mathbf{0}) = 2^d$.

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-l` `#2270`, `2026-12-10T12:45:38Z` — fresh `< 1h` at push):** Audited `Le Gall TCS 2013` (`10.1016/j.tcs.2012.12.015`, `OC=0`), `Le Gall MFCS 2006` (`10.1007/11821069_57`, `OC=5`, all 5 checked), `ECCC TR13-110` (Sun–Villagra, distinct multiparty strong `NQP` vs `QCMA`), `arXiv:2411.03296`, `LIPIcs.APPROX-RANDOM.2026.69`, 2026 bounded-error total-function papers (`2608.18784`, `2609.16726`, `2609.20763`), Sweep 74 (`12:37:11Z`), `viXra`, and all live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-137`, `#2300`)

- **Pass 1 PASS — `0` blocking defects:** Independently verified verbatim source match, exact $Q_w(f)$ / $N(f)$ definitions, DOIs, total Boolean function $\mathrm{GEQ}_{p,d,k'}$ with consistent polarity $\delta(a,b) = \mathbf{1}[a\neq b]$, Theorems 1 & 3 (pure padded DJ, exact prob-0 soundness against all cheating proofs on 0-inputs, prob-1 completeness, qubit count, constant `1/9` for all $d \ge 2$), Theorems 2 & 4 (3-child witness, garbage-free coherent oracle $W_v$, dummy-padded exact Grover at $\theta^* = \pi/(4 T_p)$, bounds `48 d^{3/2} b` / `52 d^{3/2} b`, constants `1/30`, `1/32` stress-tested for $d = 2..200$ and $p = 5, 7, 11$), Theorems 5–6 (diagonal rectangle reduction $A'_m = A_m \cap B_m$, indicator exactness, mod-$p$ orthogonality incl. $w_V(v^*) = p + 1$ hitting $c^* = 1$, telescoping $M - 2^d$, $p$-adic descent $\mathbb{Q}$-independence, binomial tail, $N(f_d) \ge d \cdot 2^d \log_2(p+1) - 1$), Corollary 3, §7 Goal B remarks, and AST-pure exit-0 `verify.py`.
- Minor version-tag nit (`v2 Apr 2006` → `v3 Apr 2006`) polished in `PROOF.md` L4 and `TARGET.md` L2.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/legall-0511025-weak-nondet-cc/verify.py` and `.venv/bin/python -B -W error -u targets/legall-0511025-weak-nondet-cc/notes/check-97-verify.py` (both exit `0`), AST purity (`0` violations on both), and directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`).

## Scope & Honest Limitations

- Completely and unconditionally resolves **Goal A (Main Open Problem, L602–606)** of Le Gall (2005 / *MFCS 2006* / *TCS* 2013), achieving stretched-exponential separations $N(f_d) > 2^{\frac{1}{9}\sqrt{Q_w(f_d)/\log_2(Q_w(f_d)+2)}}$ (pure padded DJ) and $N(f_d) > 2^{\frac{1}{30}(Q_w(f_d)/\log_2(Q_w(f_d)+2))^{2/3}}$ (coherent exact Grover, and `1/32` for proof-charged exact `QCMA_E^{cc}`).
- Leaves explicitly open: whether a **full exponential** separation $N(f) = 2^{\Omega(Q_w(f))}$ is achievable for a total Boolean function, and Le Gall's separate **Goal B** sub-conjecture ($N(\mathrm{HEQ}_{k, k'}) = \Omega(k k')$ for $1 \ll k' \ll k$, L591–600).
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
