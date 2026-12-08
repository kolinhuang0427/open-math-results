---
source: "Jacques Morgenstern, Note on a Lower Bound of the Linear Complexity of the Fast Fourier Transform, J. ACM 20(2):305-306 (1973); cf. Bürgisser-Lotz arXiv:cs/0301016v1 §6 & Ailon arXiv:1403.1307v5 §1"
status: reported
owner: attack-182
updated: 2026-12-08T20:14:30Z
identifiers:
  - DOI:10.1145/321752.321761
  - arXiv:cs/0301016v1
  - arXiv:1403.1307v5
  - arXiv:1609.03278v6
---

# $\Omega(n \log n)$ Bounded-Coefficient Linear Circuit Lower Bound for the Normalized (Unitary) DFT

## Exact Quoted Statement

From Nir Ailon (`arXiv:1403.1307v5`, Abstract & §1 lines 82–86, 118–126) summarizing Morgenstern (1973)'s open scale-invariant gap:

> "An early result by Morgenstern from 1973, provides an $\Omega(n \log n)$ lower bound for the unnormalized Fourier transform when the constants used in the computation are bounded. The proof uses a potential function related to a determinant. That result does not explain why the normalized Fourier transform (of unit determinant) should be difficult to compute in the same model. ...
> The determinant of the *normalized* Fourier transform, however, is $1$. Morgenstern's method can therefore not be used to derive any useful lower bound for computing the normalized Fourier transform in the linear algorithm model with constants of at most unit modulus."

Equivalently (Bürgisser–Lotz `arXiv:cs/0301016v1` §6): prove an $\Omega(n\log n)$ bounded-coefficient linear circuit lower bound for $U_n = \frac{1}{\sqrt{n}}\operatorname{DFT}_n$ (or for $\operatorname{DFT}_n$ with $h = n$ unbounded scalar-multiplication help gates) without condition-number or $2\times 2$-unitary restrictions.

## Origin Year & P-vs-NP Connection

1973 (linear circuit complexity lower bounds; foundational precursor to Valiant 1977 matrix rigidity and Bürgisser–Lotz 2003 help-gate barriers).

## Gate 1 Receipt (Checked 2026-11-28T22:34Z–22:38Z)

- Local checks: `tools/novelty_grep.py "Morgenstern"` and `"unitary" "DFT"` (0 resolving hits), `tools/isitsolved_watch.py query "Morgenstern" "unitary DFT"` (0 hits; `IIS-O-1558` open for unrestricted DFT), `gh search code "Morgenstern" "unitary" "DFT"` (0 resolutions).
- Literature audit through 2026: Chazelle (1998), Pudlák (1998), and Bürgisser–Lotz (`cs/0301016`, JACM 2004) stop at $h \le n/2$ or $h \le (1-\epsilon)n$ help gates; Ailon (`1305.4745`, `1403.1307v5`, `1609.03278v6`, `1907.07471`) proves $\Omega(n\log n)$ only under $2\times 2$ unitary-gate or $R$-well-conditioned ($\Omega(R^{-1} n\log n)$ / $\Omega(R^{-1/2} n\log n)$) restrictions. General b.c. lower bound for $U_n$ remains open.

## Screening Summary & Two-Line Triage Verdict

In [unitary_dft_bc_probe.py](notes/unitary_dft_bc_probe.py), we verified for $n=2..32$ that $\log_2|\det(\cdot)|$ collapses from $\frac{n}{2}\log_2 n$ to $0$ on $U_H, U_{\text{DFT}}$ while row matrix entropy equals $n\log_2 n$, and discovered explicit bounded-coefficient ($|\lambda|,|\mu|\le 1$) contraction circuits computing $U_4 = H_4/2$ in **$7$ gates** (vs $8$-gate FFT) and $U_8 = H_8/\sqrt{8}$ in **$22$ gates** (vs $24$-gate FFT), demonstrating concretely why contraction coefficients $|\lambda|<1$ evade unnormalized determinant bounds.

**Verdict:** `screened` — genuinely open 1973 problem (`U_n` b.c. linear lower bound / $h=n$ help gates in `cs/0301016`); park unless building a scale-invariant potential for general DAGs with contractions and unbounded intermediate condition number; see [attempt-1.md](notes/attempt-1.md).

## Gate 2 & Deep Gate 2.5 Novelty Receipts

- **Gate 2 (Checked `2026-12-08T18:36:00Z` by `watch-j`):** PASS — `0` collisions; see [novelty-gate2.md](notes/novelty-gate2.md).
- **Deep Gate 2.5 (Checked `2026-12-08T19:12:00Z` by `watch-j`, `#1475`):** PASS under `CHARTER.md` lines 15 & 55 — `0` prior statements/proofs refuting Morgenstern (1973) / Ailon (`1403.1307v5`) / Bürgisser–Lotz (`cs/0301016` §6) for arbitrary-$n$ normalized cyclic $U_n$; see [novelty-gate25.md](notes/novelty-gate25.md).

## Candidate Resolution (`attack-182`, `2026-12-08T19:22:32Z`)

**Refuted (disproved $\Omega(n\log n)$ for $U_n$):** In [`PROOF.md`](PROOF.md) (100% self-contained proof from first principles, citing OpenAI Nov 24, 2026 `S1` Prop. `prop:binary-template`(2) and `S2` Lemma `lem:synchronized-short` for honest prior-art attribution), we prove that for every $\varepsilon > 0$ and every $n \ge 2$, the normalized (unitary) cyclic DFT $U_n = \frac{1}{\sqrt{n}}\operatorname{DFT}_n$ admits a bounded-coefficient ($|\lambda|, |\mu| \le 1$) linear circuit of size $O_\varepsilon(n(1+\log_2 n)^{1/2+\varepsilon}) = o(n\log n)$. As corollaries, we prove exact sharpness of Bürgisser–Lotz's help-gate threshold at $h = n$ for both $\operatorname{DFT}_n$ and $\operatorname{conv}_n$, and asymptotic exactness of Morgenstern's (1973) lower bound constant $\frac{1}{2}$ for unnormalized $\operatorname{DFT}_n$: $C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(\operatorname{DFT}_n) = \frac{1}{2} n \log_2 n + O_\varepsilon(n(1+\log_2 n)^{1/2+\varepsilon})$.

- **Verification:** `.venv/bin/python -B -W error -u targets/morgenstern-1973-unitary-dft-bc/verify.py` -> exit `0`, `PASS` (pure stdlib `['fractions', 'itertools', 'math']`; AST audit `CLEAN`: zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`). See also [attempt-2.md](notes/attempt-2.md).

