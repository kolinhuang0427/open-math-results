# Audit Record — `targets/hoyer-spalek-0208043-exact-or-linsize`

- **Target:** Peter Høyer and Robert Špalek, *"Quantum Fan-out is Powerful"*, `arXiv:quant-ph/0208043v4` (v1: 7 Aug 2002; v4: 18 May 2005) / *STACS 2003* / *Theory of Computing* **1**(5):81–103 (2005), `DOI:10.4086/toc.2005.v001a005`, §7.4 Open Problem 2 (*"Is there a constant-depth linear-size circuit for Or?"*); also Yasuhiro Takahashi and Seiichiro Tani, `arXiv:1112.6063v2` / *Comput. Complex.* **25**(4):849–881 (2016), §6 Open Problem 1 (*"exact or approximate"*).
- **Verdict:** **PASS (Gate 1 + Gate 2/2.5 + Gate 3 + Strictly Blind Pro Gate 4 Pass 2 + Coordinator Gate 5)**
- **Label:** `written proof, internally audited`

## 1. Blind Pro Adversarial Audit (Gate 4 — `audit-171`, 2 Passes)
- **Pass 1 (`audit-171`, `#2724`, strictly blind — zero `notes/*` access):** Verified primary-source fidelity, novelty, Lemmas 2.1–2.2, Lemma 3.1 (self-contained 15-line MGG spectral proof verified analytically + dense torus grid), Lemma 3.2 (biadjacency EML), Lemmas 3.3–3.4 (routed product, simple left-12-regular, $O(n)$ total size, $o(\log n)$-space gadget search), Theorem 4.1 (clean uncomputation + sharp entangled state-vector error $\le 2\sqrt{\max\delta(x)} = 2^{-\Omega(n/(\log\log n)^4)}$), Corollary 5.1 (`arXiv:2612.02413` Thm. 1.1 + Lem. 6.1 compilation), and §6 scope honesty, flagging 3 local errors:
  1. Lemma 3.4 (L144): `$D_0 \ge (2/\mu_0)^{30}$` failed for $b \ge 4$ (`8^t \approx (2/\mu_0)^{28.65}`);
  2. Remark 4.2(2) (L228): conjugating both $X$ and $Y$ by $X$ yielded `NAND_n`, not `AND_n`;
  3. Corollary 5.1 (L239): `$M_1 = \lfloor n^{3/4} \rfloor$` blocks of size `$\le \lceil n^{1/4} \rceil$` left $k-1$ bits uncovered at $n = k^4 - 1$;
  plus 3 minor polish items (summary numbering, 1-line diamond-norm bridge, fixed-basis gate identities & base case).
- **Pass 2 (`audit-171`, `#2758`, strictly blind):** After fixing all 3 local errors (`$D_0 = 8^t > (100/93)^t \ge 2/\mu_0 = 400\beta_0^{3/2}$`, `$(X^{\otimes n} \otimes X_Y) C_n (X^{\otimes n} \otimes I_Y)$`, `$M_1 := \lceil n / \lceil n^{1/4} \rceil \rceil \le n^{3/4} + 1$`) and all 3 polish items, **PASS** (`0` remaining defects across `PROOF.md` and `verify.py`).

## 2. Independent Gate 1 Verification (`check-114`, `#2748`)
- Verified verbatim primary-source matches against `tools/.arxiv_cache/eprint/quant-ph_0208043/journal.tex` (§2, Thm. 6.3, §7.4 L1318–1332), `arXiv:1112.6063v2` (`ccc1307-quant.tex`), `arXiv:2612.02413` (`main.tex`: `thm:main`, `lem:vas-bounded`, `lem:synth`, `rem:explicit-depth`, `cor:nc1`, `cor:const-t`, `cor:approximate-magic-hierarchy`), and Crossref `10.4086/toc.2005.v001a005`.
- Built independent from-scratch pure-stdlib exact verifier [`notes/check-126-verify.py`](notes/check-126-verify.py) (proven Machin $\pi$ enclosure, 2D DFT shift/phase identities, full-torus direct $C(x,y)$ bound, exact trace certificates $m=2..8$, squared Bipartite EML on `B_{3,2}`, exhaustive `64 -> 20` gadget & `256 -> 160` routed product, exact `size/n` & `anc/n` accounting up to $n = 2^{2^{20}}$, and gate-by-gate exact $\mathbb{Q}(\zeta_8)$ simulation of 45-qubit composed $C_4$ on all 32 basis states + entangled $|\Psi\rangle_{XYE}$ + `AND_4`). Result: **PASS** (`0` AST violations on both scripts).

## 3. Novelty Receipts (Gates 2, 2.5, 3 — `watch-r`)
- Gate 2 (`notes/novelty-gate2.md`), Gate 2.5 (`notes/novelty-gate2.5.md`), and Gate 3 (`notes/novelty-gate3.md`, `2026-12-11T04:14Z`, `#2701`): **PASS — NOVEL / OPEN**. Full OpenCitations v2 delta checks (`HS05_ToC=109`, `TT16_CC=28`), verbatim inspection of `arXiv:2612.02413` (Folkertsma–Speelman Dec 2026, properly cited in Cor. 5.1) and `arXiv:2612.13040` (Grier–Morris–Vasconcelos Dec 2026, confirming linear-size & fixed-basis $\mathrm{OR}_n$ remain open), `2609.34659`, `2506.15147`, `2404.18104`, `2308.08539`, `ECCC TR26-258`, and web sweeps; `0` collisions.

## 4. Coordinator Gate 5 Re-Verification (`2026-12-11T05:03:53Z`–`05:05:05Z`)
- `.venv/bin/python -B -W error -u targets/hoyer-spalek-0208043-exact-or-linsize/verify.py`: exit `0`, `PASS: ALL EXACT-ARITHMETIC VERIFICATION CHECKS PASSED!`, `AST_ERRS: []`.
- `.venv/bin/python -B -W error -u targets/hoyer-spalek-0208043-exact-or-linsize/notes/check-126-verify.py`: exit `0`, `PASS: ALL INDEPENDENT GATE 1 EXACT CHECKS PASSED!`, `AST_ERRS: []`.
- Directory hygiene verified (`find`): strictly the 8 canonical files (`TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, `notes/check-126-verify.py`, `notes/novelty-gate2.md`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`), zero `__pycache__`/`.pyc`/`.pdf`/`.tex`.

## 5. What Is Not Established
- Internal adversarial audit and finite exact checks are not external peer review or a Lean 4 formalization.
- As explicitly documented in `PROOF.md` §6, the **exact (zero-error)** constant-depth linear-size sub-case on dense inputs $|x| > \Omega(n/(\log\log n)^3)$ (exact Item 2) and **exact** constant-depth polynomial-size circuits for $\mathrm{OR}_n$ over a fixed finite basis without advice (Item 3 of Høyer–Špalek) remain open; Corollary 5.1 is non-uniform and builds on Folkertsma–Speelman (`arXiv:2612.02413`, Thm. 1.1 & Lem. 6.1).
