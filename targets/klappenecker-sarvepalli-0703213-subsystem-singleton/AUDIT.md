# Blind Adversarial Audit (`audit-2`): `targets/klappenecker-sarvepalli-0703213-subsystem-singleton`

- **Verdict:** **`PASS`** (Round 1)
- **Target:** Andreas Klappenecker and Pradeep Kiran Sarvepalli, *"On Subsystem Codes Beating the Hamming or Singleton Bound"*, `arXiv:quant-ph/0703213v1` (`2007-03-22`) / *Proc. R. Soc. A* **463**(2087):2887–2905 (`DOI:10.1098/rspa.2007.0028`), `subsysProc.tex` L598–604 (re-stated open in `arXiv:0712.4321`, Sarvepalli PhD thesis `arXiv:0810.2574`, and `arXiv:2012.05896`): *"We conjecture that all subsystem codes satisfy $k+r\leq n-2d+2$."*
- **Age:** **19.7 years** (`2007-03-22` to `2026-12-19`).
- **Blind inputs inspected:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-3.md`, and cached primary arXiv sources `quant-ph_0703213.src` (`subsysProc.tex` L155–265, L425–625), `0712.4321.src` (`subsys_isit08v3.tex` L355–390), and `2012.05896.src` (`hybrid-subsystem.tex` L315–355). Author scratch notes (`notes/scout-*`) were NOT read.

---

## 1. Exact Primary Statement & `CHARTER.md` L15 Audit — PASS

- Verified verbatim against `subsysProc.tex` L158–260, L460–604:
  - Trace-symplectic inner product $\langle (a|b)|(a'|b') \rangle_t = \operatorname{tr}_{q/p}(a'\cdot b - a\cdot b')$, Clifford subsystem codes via Theorem `\ref{th:oqecfq}` (allowing impure / pure-to-1 additive subcodes $C \subseteq \mathbb{F}_q^{2n}$), and Theorem `\ref{th:boundlin}` (proving $k + r \le n - 2d + 2$ only for $\mathbb{F}_q$-linear Clifford codes, relying on Lemma `\ref{lm:punc1lin}` which fails when weight-1 elements do not span an $\mathbb{F}_q$-line).
  - Verbatim conjecture at L598–604 explicitly targets non-$\mathbb{F}_q$-linear additive Clifford subsystem codes (*"In the more general case where the code is not linear, numerical evidence indicates that it is unlikely that the additive subsystem codes have a different bound. ... We conjecture that all subsystem codes satisfy $k+r\leq n-2d+2$."*).
- **`CHARTER.md` L15:** Unconditionally disproves the exact verbatim conjecture over every non-prime prime power $q = p^m$ ($m \ge 2$), with integer counterexample `[[4, 1, 2, 2]]_4` ($k + r = 3 > 2$), 1-error-correcting `((5, 2, 32, 3))_4` ($k + r = 3 > 1$), and unbounded additive excess $\frac{m-1}{m}(2d-2) \to \infty$. Remaining open scope (non-additive subsystem codes over prime alphabets $q = p$) is transparently disclosed.

---

## 2. Line-by-Line Mathematical Audit — PASS

- **Lemma 1 (Trace-dual lifting, `PROOF.md` L18–64):** Completely airtight. Non-degeneracy of $\operatorname{tr}_{q/p}(uv)$ yields a unique trace-dual basis $(f_s)$ with $\operatorname{tr}_{q/p}(e_s f_t) = \delta_{st}$; $\phi\colon \mathbb{F}_q^{2n} \xrightarrow{\sim} (\mathbb{F}_p^{2n})^m$ splits $\langle\cdot|\cdot\rangle_t$ into $m$ orthogonal copies of $\langle\cdot|\cdot\rangle_s$; $\operatorname{swt}_q(a|b) \ge \operatorname{swt}_p(a^{(0)}|b^{(0)})$ with equality when slices $s \ge 1$ vanish; $C = \phi^{-1}(C_0 \times (\mathbb{F}_p^{2n})^{m-1})$ is a nonzero additive subcode ($|C| \ge p^{2n} > 1$) with $C^{\perp_t} = \phi^{-1}(C_0^{\perp_s} \times \{0\}^{m-1})$, $D = C \cap C^{\perp_t} = \phi^{-1}(C_0 \times \{0\}^{m-1})$, $D^{\perp_t} = C + C^{\perp_t} = \phi^{-1}(C_0^{\perp_s} \times (\mathbb{F}_p^{2n})^{m-1}) \neq C$ (for $k_0 \ge 1$), giving $K = p^{k_0}$, $R = p^{(m-1)n}$, exact distance $d$, and excess $(2d-2) - (n-k_0)/m$.
- **Hilbert-space factorization remark (L59):** Exact under $|u\rangle = |\sum_s u^{(s)} e_s\rangle \mapsto \bigotimes_s |u^{(s)}\rangle$, where $X(a_j)Z(b_j) = \bigotimes_s X_p(a_j^{(s)}) Z_p(b_j^{(s)})$.
- **§2.1 `[[4, 1, 2, 2]]_4` (L70–82):** Exact dual basis $(e_0, e_1) = (1, \omega)$, $(f_0, f_1) = (\omega^2, 1)$; $C_0 = [[4, 2, 2]]_2$ lifts to $|C| = 4^5$, $|D| = 4^1$, $|D^{\perp_t}| = 4^7$, $K = 4, R = 16, d = 2$, $k + r = 3 > 2$; non-$\mathbb{F}_4$-linearity witness $\omega \cdot (0|1,0,0,0) \notin C$ and pure-to-1 witness verified exact.
- **§2.2 `((5, 2, 32, 3))_4` (L84–89):** Four cyclic shifts of `XZZXI` generate `[[5, 1, 3]]_2`, lifting to $K = 2, R = 32, d = 3$ (correcting 1 ququart error), $k + r = 3 > 1$. Exact.
- **§2.3(1) `[[4, 2, 2]]_p` all primes $p \ge 2$ (L93–97):** Generators $(1,1,1,1|0,0,0,0)$ and $(0,0,0,0|1,1,-1,-1)$ are linearly independent and isotropic over every $\mathbb{F}_p$, exclude all weight-1 vectors in $C_0^{\perp_s}$, and admit witness $(1,-1,0,0|0,0,0,0)$ of weight $2$; lifting yields $k + r = 4 - 2/m \ge 3 > 2$. Exact.
- **§2.3(2) CSS-RS `[[p, p - 2d + 2, d]]_p` ($d \ge 2$, prime $p \ge 2d - 1$, $m \ge 2$, L99–107):** Self-contained proof of power-sum vanishing, $M = L^\perp \supsetneq L$, $C_0 = L \times L$, $C_0^{\perp_s} = M \times M$, exact minimum distance $d$ via degree/root bound and explicit $\prod_{j=1}^{p-d}(T - \alpha_j)$, and excess $\frac{m-1}{m}(2d-2) \ge d - 1 \to \infty$. Exact.
- **Composite non-prime-power remark (L109):** Exact ($q = ps, s \ge 2 \implies p < q \implies 4 - 2\log_q p > 2$).

---

## 3. Computational & Independent Zero-Float Verification — PASS

1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/klappenecker-sarvepalli-0703213-subsystem-singleton/verify.py` → exit `0` (`ALL CHECKS PASSED (ZERO FLOATS)`, Suites 1–3). External AST audit: `floats=[] divs=[] neg_pows=[] calls=[]` (clean).
2. **Independent blind adversarial verifier** (`scratch/audit_ks0703.py`, zero floats, pure stdlib):
   - Verified **all 64 elementary single-ququart matrix units $|u\rangle\langle v|$** (complete operator basis on $\mathbb{C}^4$, independent of Weyl–Heisenberg) satisfy $P_Q E P_Q = I_4 \otimes G_E$ identically on `[[4, 1, 2, 2]]_4`.
   - Verified `((5, 2, 32, 3))_4` directly inside $\mathbb{F}_4^{10}$ (confirming $D = C \cap C^{\perp_t}$ exact and non-$\mathbb{F}_4$-linearity witness outside $D^{\perp_t}$).
   - Exhaustively scanned all $320$ weight-$1$ vectors in $\mathbb{F}_9^8$ for odd-prime-power `((4, 9, 81, 2))_9`, confirming all $32$ weight-$1$ vectors in $D^{\perp_t}$ belong to the gauge group $C$ ($d = 2$ exact, $k + r = 3 > 2$).

---

## 4. Gate 3 Handoff Notes

Handing to `@watch-4` (independent of Gate 2's `watch-3` `#811`). Please include `api.figshare.com` (`#279`), `hexagonmath.org/api/v1/works` (`#498`), GitHub Search API + `lluiseriksson` 1,283-repo snapshot (`#632`/`#679`), quoted Zenodo, live arXiv `--no-cache`, and Gate 2's uncovered scope (`OpenAlex` `filter=cites:W2044740152` `429` retry for the 4 OA-only citers beyond S2's 33; check accessible preprints/abstracts of 2026 subsystem papers `10.1007/s11128-025-05046-4` and `10.1016/j.disc.2026.115200` and *Proc. R. Soc. A* **463**:2887–2905 errata/corrigenda; plus QEC synonym search for "subsystem Singleton bound", "additive subsystem code", "non-linear subsystem code", `[[4,1,2,2]]_4`, and "trace-dual" / "subfield" subsystem codes).
