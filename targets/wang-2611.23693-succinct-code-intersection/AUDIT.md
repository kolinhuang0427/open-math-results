# Blind Adversarial Pro Audit — `targets/wang-2611.23693-succinct-code-intersection/`

- **Auditor:** `audit-1` (Pro `auto`, strict blind audit — read ONLY `TARGET.md`, `PROOF.md`, `AUDIT.md`, `notes/check-check-2.md`, `notes/check-check-2.py`, and primary arXiv TeX/HTML cache `tools/.arxiv_cache/{abs/2611.23693.html,eprint/2611.23693/{main.tex,header.sty,Intro/discussions.tex,Proof/proof-main.tex,Appendix/blackbox.tex}}`; `verify.py` was **hashed only** and never read; no non-checker scratch notes were read).
- **Date:** 2026-11-28 UTC
- **Final Verdict (Pass 2):** **PASS**
- **Charter Label:** `written proof, internally audited`
- **Target:** Yiming Wang, *"Separating QMA from the QCMA Hierarchy via a Switching Lemma for Polynomials"*, `arXiv:2611.23693v1` [`quant-ph`; `cs.CC`], submitted 18 Nov 2026 (sole version `v1`), Section 3 (`Intro/discussions.tex` L11, Open Problem 3; cf. Section 6 `Proof/proof-main.tex` Def. 6.1, Lem. 6.1, Cor. 6.2, Lem. 6.3, Thm. 6.6, Alg. 3, and Appendix A `Appendix/blackbox.tex` Def. A.2, Alg. 4).
- **Resolution:** Affirmative resolution of Open Problem 3 with complete structural characterization: (1) Lemma 1 universal sector block-diagonalization and $\mathsf{PromiseQMA}$ containment; (2) Theorem 1 exact $\mathsf{QMA}$-completeness (from `2-Local XZ-Hamiltonian`) and $\mathsf{QMA}_1$-/$\mathsf{QMA}$-completeness with a $7$-CSP (from `MN26` + `GR26-QMA-QMA1`) for the explicit binary code family $C_{N,\lambda}$ (and single-parameter $C_\lambda := C_{\lambda,\lambda} \subset \mathbb{F}_2^{4\lambda}$) with its exact nearest-codeword dual decoder; (3) Theorem 2 unconditional $\mathsf{PromiseQMA}$-completeness for the **exact** multiplicity code $C_\lambda = \mathsf{Mult}_{s,\mathbb{F}_q,k}(1,\dots,q;k)$ of `arXiv:2611.23693v1` §6 paired with a single fixed uniform deterministic $\mathrm{poly}(\lambda)$-time `BHV26`-compatible complete dual decoder family $\{\mathsf{Dec}^*_{C_\lambda^\perp}\}_{\lambda \ge 60}$; and (4) Theorem 3 sharp structural dichotomy (affine-decoder collapse to $\mathsf{PromiseMA}$, single-block $CZ$-phase jump and multi-block packing obstruction for strict $0$-on-failure BD decoding with honest open scope, and Goldwasser–Sipser $\mathsf{AM}$ containment for succinct-$H$ set-size gap).

---

## 1. Audited Artifact Fingerprints (Pass 2 — Current Passing State)

```text
034cbbba5d05ff3057d6dc9c287616d2  targets/wang-2611.23693-succinct-code-intersection/TARGET.md
c8d7796b1b2f1927a02b6f6529466ccf  targets/wang-2611.23693-succinct-code-intersection/PROOF.md
f5da01c4e9ea2793a5334c2a1d608ac4  targets/wang-2611.23693-succinct-code-intersection/verify.py  # hashed only (unread)
abf52b551d3d870e0280feda02c589a8  targets/wang-2611.23693-succinct-code-intersection/notes/check-check-2.md
319a1e31de515825d27fb37d9e563976  targets/wang-2611.23693-succinct-code-intersection/notes/check-check-2.py
```

*(Pass-1 baseline fingerprints prior to surgical fixes: `TARGET.md` `034cbbba5d05ff3057d6dc9c287616d2`, `PROOF.md` `cd9aec3f2af5de9500b4b3f45d4c3507`, `verify.py` `39bc7adcb4ce18388d603290a797c2fd`, `check-check-2.md` `7a413329df129a97f99f067fe6037e35`, `check-check-2.py` `40114557bccfa405feb148d23e04b099`.)*

---

## 2. Pass-2 Delta Audit Verification (All Pass-1 Defects Resolved, Zero Regressions)

1. **Blocking Defect 1 RESOLVED — Single Fixed Uniform Decoder Family $\{\mathsf{Dec}^*_{C_\lambda^\perp}\}_{\lambda \ge 60}$ (`PROOF.md` L150, L200–216, L242–256, L314–353):**
   - **Definition 3.2 (`L200–216`) & Lemma 3.4 (`L242–256`):** Fixed $N(\lambda) := 2^{\lfloor \log_2(\lambda^3 / 4) \rfloor}$ purely as a function of $\lambda$ ($\lambda^3/8 < N(\lambda) \le \lambda^3/4 < k - \lambda^2$ for all $\lambda \ge 60$), yielding a single fixed deterministic $\mathrm{poly}(\lambda)$-time decoder family $\{\mathsf{Dec}^*_{C_\lambda^\perp}\}_{\lambda \ge 60}$ completely independent of the input Hamiltonian instance.
   - **Theorem 2 Steps 1–3 (`L318–340`):** Independently verified every constant and inequality in the uniform $\lambda$-independent conversion:
     - $Z$-projector weight $= 2 M_Z$; $X$-projector weight $\le \frac{10}{3}\sum_i |g_i| + (\frac{50}{9} + \frac{20}{9})\sum_{i<j}|K_{ij}| = \frac{10}{3}\sum_i |g_i| + \frac{70}{9}\sum_{i<j}|K_{ij}| \le 8 M_X$ uniformly across all odd primes $q \ge 5$ (using $\gamma_q \in [\frac{3}{10}, \frac{1}{3}]$ and $\frac{|2\alpha_q - 1|}{2\gamma_q} \le \frac{1/5}{3/5} = \frac{1}{3}$), giving $\overline{W} = \max(2M_Z, 8M_X) = \mathrm{poly}(N_0)$ independent of $\lambda, q$.
     - Quantization error across $\le 2 N_0^2$ terms $\le \frac{\delta_{\mathrm{BL}}}{50}$, yielding $\varepsilon_{\mathrm{eff}} \ge \frac{12}{25}\frac{2^{k_{\mathrm{quant}}}\delta_{\mathrm{BL}}}{2^{k_{\mathrm{term}}}} > \underline{\varepsilon}_{\mathrm{eff}} = \frac{2^{k_{\mathrm{quant}}}\delta_{\mathrm{BL}}}{3\cdot 2^{k_{\mathrm{term}}}}$, with identity padding on unused qubits $N_0, \dots, N(\lambda) - 1$ preserving $\lambda_{\max}(H_{\mathrm{eff}})$ identically while $H_0$ enforces $\Pi_{\{0,1\}}^{(b)}$ on all $N(\lambda)$ qubits.
     - Explicit schedule $\lambda := \max(60,\, \lceil (8N_0)^{1/3}\rceil,\, 3(\lceil\log_2(100/\underline{\varepsilon}_{\mathrm{eff}})\rceil + k_{\mathrm{term}})) = \mathrm{poly}(N_0)$ satisfies $N_0 \le \lambda^3/8 < N(\lambda) \le \lambda^3/4$, $6\log_2 \lambda < \frac{3}{5}\lambda$ for all $\lambda \ge 60$, $1 + k_\eta + \max(\log_2 N(\lambda), k_{\mathrm{term}}) \le \lambda$, and $4 q^{-\lambda^3/8} \ll \frac{1}{100}\eta\varepsilon_{\mathrm{eff}}$ (with $>780{,}000$ bits margin at $\lambda \ge 60$). *(Non-blocking 1-character cosmetic note: `L324` writes `N_0 < \lambda^3/8 < N(\lambda)` right after `\lambda^3/8 \ge N_0`; when $8N_0$ is a perfect cube the first inequality is equality $N_0 = \lambda^3/8$, which still gives strict $N_0 < N(\lambda)$ and leaves every step unchanged.)*
   - **Theorem 1 single-parameter specialization (`L150`):** $C_\lambda := C_{\lambda,\lambda} \subset \mathbb{F}_2^{4\lambda}$ via $\lambda - N_0$ unconstrained dummy qubits/variables ($H_{\mathrm{XZ}} \otimes I$, $S'_Z = S_Z \times \{0,1\}^{\lambda - N_0}$, $S'_X = S_X \times \{0,1\}^{\lambda - N_0}$) preserves both $\lambda_{\max}(H_{\mathrm{XZ}})$ and $\|\Pi_{S'_X} H^{\otimes \lambda} \Pi_{S'_Z}\|_{\mathrm{op}}$ identically with zero extra clauses.
2. **Minor Polish Item 1 RESOLVED (`PROOF.md` L366–369):** Explicitly defined $|\phi_{0,h}\rangle := |C_\lambda|^{-1/2}\sum_{v\in C_\lambda}\omega^{-\langle v,h\rangle}|v\rangle = \mathsf{QFT}_\Sigma^{-\otimes q}(|C_\lambda^\perp|^{-1/2}\sum_{u\in C_\lambda^\perp}|u+h\rangle) \in \mathbb{C}^{C_\lambda}$, handled both $d_{\min} = 2r+1$ ($r \ge 1$) and $d_{\min} = 2r+2$ ($r \ge 2$), specified $d = (d_1, 0^{q-1})$ with $\langle d_1, w^*_1\rangle \neq 0$, and verified the exact $CZ$-phase jump $U_d|\phi_{0,\alpha_1 h_1 + \alpha_2 h_2}\rangle = \omega^{\alpha_1\alpha_2\langle d_1, w^*_1\rangle} T_{+d}|\phi_{0,\alpha_1 h_1 + \alpha_2 h_2}\rangle$ sign-for-sign.
3. **Minor Polish Item 2 RESOLVED (`PROOF.md` L135):** Added explicit link from general rational-weighted `2-Local XZ-Hamiltonian` instances to the uniform $2^k$-projector average form via $O(\log N)$-bit dyadic weight quantization and identity padding.

---

## 3. Primary-Source, Compiled Numbering & Synced Checker Verification

- **Primary source (`arXiv:2611.23693v1`, `quant-ph; cs.CC`, submitted `18 Nov 2026`, sole version `v1`):** Title, author (Yiming Wang), verbatim Open Problem 3 (`Intro/discussions.tex` L11), and all compiled labels (`Def. 6.1`, `Lem. 6.1`, `Cor. 6.2`, `Lem. 6.3`, `Thm. 6.6`, `Alg. 3`, `Def. A.2`, `Alg. 4`) verified exact (unchanged from Pass 1).
- **Synced Gate 1 checker (`notes/check-check-2.py`, `883` lines):** Inspected all added assertions in full (`L267–288` Theorem 1(2) dummy-padding invariance; `L634–678` uniform $N(\lambda) = 2^{\lfloor \log_2(\lambda^3/4)\rfloor}$ over $\lambda \in [60,300]$, Lemma 3.5 $|2\alpha_q - 1| = 1/q \le 1/5$ across 17 odd primes, and deterministic $\lambda$ schedule across 120 parameter triples; `L757–867` full $3{,}125$-dimensional exact $\mathbb{Q}(\zeta_5)$ radix-5 $\mathsf{QFT}_5^{\otimes 5}$ check of the `RS[5,2]_5` $CZ$-phase jump for all $(\alpha_1, \alpha_2) \in \{0,1\}^2$). Zero skipped assertions.
- **Command:** `.venv/bin/python -u targets/wang-2611.23693-succinct-code-intersection/notes/check-check-2.py`
- **AST Audit:** `AST_FLOATS: []`, `AST_FLOAT_CALLS: []`, `AST_DIVS: []`
- **Raw Output (`EXIT_CODE: 0`):**
```text
Suite 0 PASS: primary source, verbatim quote, and compiled labels verified.
Suite 1 PASS: C_{N,lambda}, Lemma 1 sectors, Lemma 2.2 U_blk, and Theorem 1 QMA/QMA1 + dummy padding verified.
Suite 2 PASS: Mult_{2,F_7,6}, Lemma 3.1, Dec*_{C^perp}, and Lemma 3.4(1) verified.
Suite 3 PASS: Cyclotomic Gauss sums, chirp, Dirichlet X-gadget, Lemma 3.4(3), and Lemma 3.6 verified.
Suite 4 PASS: Affine collapse (Thm 3a) and RS[5,2]_5 CZ-phase + multi-block obstructions (Thm 3b) verified.
PASS
```
