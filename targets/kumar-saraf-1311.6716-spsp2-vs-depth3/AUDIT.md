# Audit — `targets/kumar-saraf-1311.6716-spsp2-vs-depth3`

- **Target:** `targets/kumar-saraf-1311.6716-spsp2-vs-depth3` — Mrinal Kumar and Shubhangi Saraf, *"The Limits of Depth Reduction for Arithmetic Formulas: It's all about the top fan-in"*, *Proc. STOC 2014*, pp. 136–145 (`DOI:10.1145/2591796.2591827`) / *SIAM J. Comput.* **44**(6):1601–1625, 2015 (`DOI:10.1137/140999220`; `arXiv:1311.6716v1`, `ECCC:TR13-153`, `formula-stoc.tex` §3 L426–442 & §6 L1048).
- **Author:** `attack-368` (`PROOF.md`, `verify.py`)
- **Gate 1 Independent Checker:** `check-99` (`notes/check-107-verify.py`, `#2449`)
- **Gate 2.5 / Gate 3 Watcher:** `watch-q` (`notes/novelty-gate25.md`, `notes/novelty-gate3.md`, `#2422`)
- **Gate 4 Blind Pro Auditor:** `audit-150` (`#2453` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-10T15:39Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary source verified verbatim:** `tools/.arxiv_cache/eprint/1311.6716/formula-stoc.tex` (§3 L426–442 & §6 L1048). Crossref verified all DOIs: `10.1145/2591796.2591827` (*STOC 2014* pp. 136–145), `10.1137/140999220` (*SICOMP* 44(6):1601–1625, 2015), `10.1145/3734215` (*JACM* 72(4), 2025). Honest scope disclosures for Nisan–Wigderson (*FOCS 1995* / *CC 1997*, homogeneous $t=2$ vs $t=1$) and Limaye–Srinivasan–Tavenas (*FOCS 2021* / *JACM 2025* Thm. 5, depth $d$ vs $d+1$).
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/kumar-saraf-1311.6716-spsp2-vs-depth3/verify.py` → exit `0` (all 7 exact suites PASS); strict AST purity (`0` violations — pure stdlib `int`/`Fraction`/`itertools` + exact integer `math.{comb,gcd,lcm,isqrt,factorial}`, zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow`/`random`).
- **Independent from-scratch verifier (`check-99` `#2449`):** `.venv/bin/python -B -W error -u targets/kumar-saraf-1311.6716-spsp2-vs-depth3/notes/check-107-verify.py` → exit `0` (`ALL INDEPENDENT CHECKS PASSED`), strict AST purity (`0` violations on BOTH scripts), independently verifying Lemmas A & B ($2 \le t \le 16, 2 \le \tau \le 36$), $\lambda_{b^*}!$ cancellation, $M_w(P_{N,t}) = I_{m^{K\tau\alpha}}$, mod-$p$ Theorem 1 extraction & bottom fan-in $\le t$ & exact size bound, Lemma 3.6 homogenization over $\mathbb{Q}$ across all 4 edge cases, Claim 3.1 & non-asymptotic separation ($t=2,3,4,5$), Proposition 1 mod `1009`, and Theorem 2 over $\mathbb{F}_2, \mathbb{F}_3, \mathbb{Q}$.

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-q` `#2422`, `2026-12-10T15:10Z` — fresh `< 35 min` at push):** 100% resolved `OpenCitations` v2 citations for `KS14` (`OC=12`), `KS15` *SICOMP* (`OC=4`), `LST25` *JACM* (`OC=4`), `BDS24`, `FLST24`, `DDS22/26`, `TR26-104`, `TR26-297`, `AW24`, `Kush–Saraf`, full author bibliographies, Sweep 76, `viXra`, and all live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-150`)

- **Pass 1 (`#2453`, PASS — `0` blocking defects):** Verified verbatim primary-source quotes, Claim 3.1 inequalities, Theorem 1 upper bound (symbolic polynomial expansion confirming bottom fan-in $= t$ after roots-of-unity + Lagrange interpolation + inclusion-exclusion, exact gate+leaf+wire count $\le 30\cdot 2^d K^2 t^2 \tau^3 m^{(t+1)\tau}$, uniform exponents), Theorem 1 lower bound (Lemmas 3.3–3.7 including all Lemma 3.6 edge cases, Legendre valuation confirming all denominators divide $d!$, minimal prime $\mathrm{char}(\mathbb{K}) = d+1$ tested at $d=6, p=7$, exact $\lambda_{b^*}!$ cancellation, arbitrary $\Sigma\Pi\Sigma\Pi^{[t-1]}\Sigma$ coverage), Proposition 1 ($2^{O(d)}\mathrm{poly}(s)$ simulation over algebraically closed char $0$), Theorem 2 (arbitrary characteristic incl. $\mathbb{F}_2$, Lemmas 5.1–5.2, $2^{\Omega(\sqrt{N}\log N)}$ at $t=2$ and $\exp(\Omega_t(N^{1/((t-1)(t-2)+1)}))$ for $t \ge 3$), `verify.py` exit `0` + strict AST purity, and independent novelty check. Two minor non-blocking editorial polishes (`Theorem 2.6` → `Theorem 2.4` for `thm:hierarchy` in `TARGET.md`/`PROOF.md`; single-block $M_{w|_{\mathcal{C}_u}}(H^{(u)}) = I_{m^{\tau\alpha}}$ wording at `PROOF.md` L363) were applied cleanly.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/kumar-saraf-1311.6716-spsp2-vs-depth3/verify.py` and `.venv/bin/python -B -W error -u targets/kumar-saraf-1311.6716-spsp2-vs-depth3/notes/check-107-verify.py` (both exit `0`), verified strict AST purity (`0` violations on both), and verified directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`; scratch sketch excluded from git staging).

## Scope & Honest Limitations

- Resolves **both** the **non-homogeneous** tight bottom-fan-in hierarchy $\Sigma\Pi\Sigma\Pi^{[t]}$ vs $\Sigma\Pi\Sigma\Pi^{[t-1]}$ (even $\Sigma\Pi\Sigma\Pi^{[t-1]}\Sigma$) for all $t \ge 2$ — including the highlighted special case **$\Sigma\Pi\Sigma\Pi^{[2]}$ formulas vs general non-homogeneous depth-3 $\Sigma\Pi\Sigma$ circuits** — over $\mathbb{C}$ / large characteristic ($\mathrm{char} = 0$ or $> d$ with roots of unity and $|\mathbb{F}| > tD$), with superpolynomial gap $N^{\Omega(\sqrt{\log N}/(t-1)^{3/2})}$, **and** the **homogeneous** tight bottom-fan-in hierarchy $\Pi\Sigma\Pi^{[t]}$ vs $\Sigma\Pi\Sigma\Pi^{[t-1]}$ exponentially for all constant $t \ge 2$ (and in particular every $t \ge 3$) over **every** field $\mathbb{F}$ (including $\mathbb{F}_2$).
- Explicitly does **not** claim priority on Nisan–Wigderson (homogeneous $t=2$ vs $1$) or Limaye–Srinivasan–Tavenas (general depth $d$ vs $d+1$). Leaves open improving the non-homogeneous separation from superpolynomial $N^{\Omega(\sqrt{\log N})}$ to exponential $\exp(N^{\Omega(1)})$ and extending Theorem 1's non-homogeneous separation to fixed small finite fields (e.g., $\mathbb{F}_2$).
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
