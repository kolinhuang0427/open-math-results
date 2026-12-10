# Audit — `targets/kauers-1212.5324-sos-hypercube-isoperimetry`

- **Target:** `targets/kauers-1212.5324-sos-hypercube-isoperimetry` — Manuel Kauers, Ryan O'Donnell, Li-Yang Tan, and Yuan Zhou, *"Hypercontractive inequalities via SOS, and the Frankl–Rödl graph"*, `arXiv:1212.5324v3` (Dec. 2012; v3 Mar. 2016) / *SODA 2014* pp. 1644–1658 (`DOI:10.1137/1.9781611973402.119`) / *Discrete Analysis* **2016:4**, 20 pp. (`DOI:10.19086/da.612`), §6 Conclusions (toy hypercube vertex-isoperimetry question).
- **Author:** `attack-347` (`PROOF.md`, `verify.py`)
- **Gate 1 Independent Checker:** `check-96` (`notes/check-101-verify.py`, `#2357`)
- **Gate 2.5 / Gate 3 Watcher:** `watch-l` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`, `#2331`)
- **Gate 4 Blind Pro Auditor:** `audit-141` (`#2358` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-10T14:13Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary source verified verbatim:** `tools/.arxiv_cache/eprint/1212.5324/frankl-rodl-SODA-full.tex` (v3 Mar 2016) and published *Discrete Analysis* **2016:4** (`kauers16c.pdf`) §Conclusions, plus Bafna–Hsieh–Kothari (*STOC 2025* pp. 631–642, `DOI:10.1145/3717823.3718137`, `arXiv:2405.10238` Def. 6.2/6.3/8.1, Thm 8.3, Cor 8.4). Verified all DOIs via Crossref (`10.1137/1.9781611973402.119`, `10.19086/da.612`, `10.1145/3717823.3718137`).
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/kauers-1212.5324-sos-hypercube-isoperimetry/verify.py` → exit `0` (`ALL 5 VERIFICATION SUITES PASSED: PASS`); strict AST purity (`0` violations — pure stdlib exact `int`/`Fraction`/`math.{comb,factorial}`, zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow`/`random`).
- **Independent from-scratch verifier (`check-96` `#2357`):** `.venv/bin/python -B -W error -u targets/kauers-1212.5324-sos-hypercube-isoperimetry/notes/check-101-verify.py` → exit `0` (`CHECK-101 INDEPENDENT VERIFICATION PASSED: PASS`), strict AST purity (`0` violations on BOTH scripts), independently verifying Lemma 2.1 ($Q_2\dots Q_7$, $\mathbb{Q}(\sqrt{n})$ closed form, certified $\lambda_0 > \frac{1}{2}\exp(2r/\sqrt{n})$ for $n=2..24$, diagonal bounds), Theorem 1 (symbolic `(3.4)` in $\mathbb{Q}[a,b]$ on $n=2,3,4$, all $1 \le d \le n$, symbolic `(3.2)–(3.3)` in $\mathbb{Q}[u,v]$), Theorem 2 (symbolic `(4.3)–(4.4)` on $n=2$ and Fourier Lagrange on $n=3,4$), Corollaries 1 & 2 (symbolic degree-2 identities on $n=2..4$, full strict Putinar degree-6 SSVE Steps 1–3, $p(z)=5z-17z^2+22z^3-9z^4$ on $[0, 2/17]\supset[0, 1/32]$), and Proposition 3 (Schrijver $\vartheta'$ matrix $M_1$ across 23 fresh $(n,m)$ pairs, Krawtchouk PSD through $n \le 40$, and degree-6 FKN + Lukács `(6.7)–(6.8)` symbolic checks).

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-l` `#2331`, `2026-12-10T13:45:08Z` — fresh `< 1h` at push):** Audited *Discrete Analysis* **2016:4** (`10.19086/da.612`, `OC=1`), *SODA 2014* (`10.1137/1.9781611973402.119`, `OC=5`), Bafna–Hsieh–Kothari (`2405.10238` / *STOC 2025* §7–§8), `2404.10961`, `2610.11741v1`, `1911.01411`, `FKP19`, Barak–Steurer, full 12-author bibliography sweeps (`Kauers`, `O'Donnell`, `Tan`, `Zhou`, `Bafna`, `Hsieh`, `Kothari`, `Barak`, `Steurer`, `Hopkins`, `Schramm`, `Mohanty`), Sweep 75 (`13:34:40Z`), `viXra`, and all live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-141`)

- **Pass 1 (`#2358`, PASS — `0` blocking defects):** Verified Lemma 2.1, Theorems 1–2, Corollaries 1–2 (including full 8-variable symbolic check of strict Putinar degree-6 SSVE on $Q_2, r=2$ giving exact `0`, plus $p([0,1])\subseteq[0,1]$), Proposition 3 (including full 4-variable degree-6 symbolic expansion on $\mathrm{FR}(2,1)$ giving exact `0`, and both Lasserre/Schrijver formulations), primary source fidelity, all 9 references & 3 DOIs, `verify.py` exit `0` + strict AST purity, and independent novelty sweep. Two cosmetic notes (L131 `<` → `\le` in `\vdash_2`; noting $n \ge 5$ nonempty for $\gamma \in [2/\sqrt{n}, 1)$ in Cor. 2(2)) were polished cleanly.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/kauers-1212.5324-sos-hypercube-isoperimetry/verify.py` and `.venv/bin/python -B -W error -u targets/kauers-1212.5324-sos-hypercube-isoperimetry/notes/check-101-verify.py` (both exit `0`), verified strict AST purity (`0` violations on both), and verified directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`).

## Scope & Honest Limitations

- Unconditionally resolves KOTZ12 §6's explicit hypercube vertex-isoperimetry open question in optimal degree $2$ (all the way down to the sharp Harper threshold $d = \omega(\sqrt{n})$), plus degree-$4$ SoS Chung–Grigor'yan–Yau (Theorem 2), degree-$2$ threshold Frankl–Rödl $G_{\ge(1-\gamma)n}$ (Corollary 1), and degree-$2$ IS / degree-$6$ $(6, 1/32)$-SSVE on the $\gamma$-noisy hypercube $G_{\le\gamma n}$ exponentially improving Bafna–Hsieh–Kothari (*STOC 2025* §8) from degree $n^{O(\sqrt{n})}$ (Corollary 2).
- **Still open (explicitly disclosed):** KOTZ12's separate exact-distance Frankl–Rödl question at $\gamma = \sqrt{(\log n)/n}$ remains open; Proposition 3 proves the exact structural boundary (Schrijver $\vartheta'/2^n > \frac{1}{2} - (e+2)\gamma$ degree-$2$ barrier vs. degree-$6$ SoS refutation $W^1[2f-1] \le \frac{97}{100}$ ruling out any degree-$6$ lift of $M_1$).
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
