# Audit — `targets/bauwens-1311.2092-k-of-c-given-x-k`

- **Target:** `targets/bauwens-1311.2092-k-of-c-given-x-k` — Bruno Bauwens, *"Relating and contrasting plain and prefix Kolmogorov complexity"*, `arXiv:1311.2092v2 [cs.CC]` (`cccContrastingRelating.tex` §4 Remark `\ref{remark:openQuestion}` L686–702; published in *Theory of Computing Systems*, **58**(3):482–501, April 2016, online 18 June 2015, `DOI:10.1007/s00224-015-9636-2`).
- **Author:** `attack-351` (`PROOF.md`, `verify.py`)
- **Gate 1 Independent Checker:** `check-98` (`notes/check-103-verify.py`, `#2382`)
- **Gate 2.5 / Gate 3 Watcher:** `watch-l` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`, `#2355`)
- **Gate 4 Blind Pro Auditors:** `audit-145` (Pass 1 `#2385`) and `audit-146` (Pass 2 `#2399`, Pass 3 `#2403` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-10T14:50:20Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary source verified verbatim:** `tools/.arxiv_cache/eprint/1311.2092/cccContrastingRelating.tex` (§4 Remark `\ref{remark:openQuestion}` L686–702) and *ToCS* **58**(3):482–501 (`DOI:10.1007/s00224-015-9636-2`); disambiguated that *CCC 2014* pp. 241–247 (`DOI:10.1109/CCC.2014.32`) is Bauwens–Zimand's separate paper `arXiv:1311.7278`.
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/bauwens-1311.2092-k-of-c-given-x-k/verify.py` → exit `0` (`ALL VERIFICATION SUITES PASSED!`); strict AST purity (`0` violations — pure stdlib exact `int`/`Fraction`, zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow`/`random`/float `math`).
- **Independent from-scratch verifier (`check-98` `#2382`):** `.venv/bin/python -B -W error -u targets/bauwens-1311.2092-k-of-c-given-x-k/notes/check-103-verify.py` → exit `0` (`CHECK-97 INDEPENDENT GATE 1 VERIFICATION: ALL 6 CHECKS PASSED!`), strict AST purity (`0` violations on BOTH scripts), independently testing the Two-Level Gács Game parameters & Kraft bounds for $\ell \in [12, 100]$, 27 adversarial game runs across 3 tight boards × 9 adaptive adversaries with fresh `DyadicKraftChaitin` allocation, signed Elias $\gamma/\delta$ codes, semimeasures $Q_0, Q_1, Q, P_{\mathrm{diff}} \le 1$, bijection $f(n)$ & witness round-trips, Enumeration Index Lemma Fubini identity & early-appearance strings, Lemma 5.2 sharp Solovay bound & negative-$j$ finiteness, and Part 3 upper bound across $[2^{2^k}, 2^{2^{k+1}}-1]$ for $N \ge 16$.

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-l` `#2355`, `2026-12-10T14:03:08Z` — fresh `< 1h` at push):** Full 8-author bibliography sweep (Bauwens, Shen, Vereshchagin, Zimand, Romashchenko, Gács, Miller, Bienvenu, 2013–2026), `OpenCitations` on `10.1007/s00224-015-9636-2` (`OC=1`) & `10.1017/jsl.2014.15` (`OC=11`), direct inspection of `2506.16180`, `2203.15109v1`, Bauwens' Jun 2014 NUS slides, Bauwens' 2010 Ghent PhD thesis Lemma 3.3.5 (flawed $O(\log^* |x|)$ claim, now explicitly refuted in §6), Sweep 75, `viXra`, and all live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-145`, `audit-146`)

- **Pass 1 (`audit-145` `#2385`):** Independently verified Prop. 2.1, §3 Two-Level Gács Game (Kraft sums, non-exhaustion, recursion-theorem-free universal constants), §4 witness encoding $x = \mathrm{bin}_{\ell+1}(a)\, r$, and §5 Part 3 upper bound; flagged one formal domain gap in Lemma 5.2 where $j = m - K(m)$ could be negative before invoking Lemma 1.1(2) on $\mathbb{N}$. Patched cleanly in `PROOF.md` L357–365 with explicit $j < 0$ finite split ($m = O(1), C(x) = O(1), -O(1) \le j < 0$) and $j, j' \in \mathbb{N}$ guard.
- **Pass 2 (`audit-146` `#2399`):** Confirmed Pass 1 Lemma 5.2 patch 100% formally airtight and re-checked all sections; caught one formal misstatement in Lemma 5.1 (`PROOF.md` L323) calling $r(x, m)$ "computable" rather than **partial computable** (halting iff $x \in S_m$, i.e., $K(x) \le m$, and diverging for $K(x) > m$; total computability is impossible by finite-pool Kraft diagonalization). Patched cleanly in `PROOF.md` L323, L335, L349, and L375–379 (with explicit safe divergence of $M_{\mathrm{ub}}(\cdot \mid x, m)$ preserving prefix-freeness for every $(x, m)$), plus 2 minor polishes (`verify.py` L240 range comment and `PROOF.md` L399/L402 Suite 1 vs Suite 4 attribution).
- **Pass 3 (`audit-146` `#2403`, PASS — `0` defects):** Re-verified all patched lines in `PROOF.md` L321–405, confirmed `verify.py` exit `0` under `-B -W error -u` and `0` strict AST violations, and pronounced the proof 100% formally airtight.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/bauwens-1311.2092-k-of-c-given-x-k/verify.py` and `.venv/bin/python -B -W error -u targets/bauwens-1311.2092-k-of-c-given-x-k/notes/check-103-verify.py` (both exit `0`), verified strict AST purity (`0` violations on both), and verified directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`).

## Scope & Honest Limitations

- Completely refutes **both** open questions in Bauwens (`arXiv:1311.2092v2` §4 Remark `\ref{remark:openQuestion}` / *ToCS* **58**(3):482–501) for **all** optimal universal plain and prefix-free machines $U_C, U_K$, proves the matching sharp asymptotics $\max_{|x| \le N} K(C(x) \mid x, K(x)) = \log^{(3)} N + O(\log^{(4)} N)$, and refutes Bauwens' 2010 PhD thesis Lemma 3.3.5 $O(\log^* |x|)$ claim.
- Leaves open tightening the second-order $O(\log^{(4)} N)$ error term in $\max_{|x| \le N} K(C(x) \mid x, K(x)) = \log^{(3)} N + O(\log^{(4)} N)$ (specifically whether the $\pm 2\log^{(4)} N$ gap shrinks to $O(1)$ or $\Theta(\log^{(4)} N)$).
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
