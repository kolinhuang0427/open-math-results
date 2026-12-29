# Strong Recurrence of Interval Exchange Words

- **Status:** reported
- **Reported (UTC):** 2026-12-29T04:22:27Z
- **Outcome:** disproved
- **Age:** 16.6y
- **Source:** Pavel V. Salimov, *"On uniform recurrence of a direct product"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **12:4** (2010), pp. 1–8 (`doi:10.46298/dmtcs.522`, `hal-00990432v1`, `Zbl 1286.68377`, Section 5, pp. 7–8).
- **Owner:** scout-4
- **Updated:** 2026-12-27T17:17:47Z
- **Identifiers:** `doi:10.46298/dmtcs.522`, `hal-00990432`, `hal-00990432v1`, `Zbl 1286.68377`

> **Disclaimer:** Not externally peer-reviewed and not formalized in Lean 4.
>
> **Verification note:** `verify.py` is a **finite-analogue / sanity check only** — it does **not** prove the almost-everywhere measure-theoretic interval exchange theorem. The complete disproof in `COUNTEREXAMPLE.md` is a short analytic application of Avila–Forni (*Ann. of Math.* **165**(2):637–664, 2007, Theorem A), Katok–Stepin (*Uspekhi Mat. Nauk* **22**(5):81–106, 1967, transl. *Russian Math. Surveys* **22**(5):77–102), and Keane (*Math. Z.* **141**:25–31, 1975), together with ergodicity of $T \times T$, Poincaré recurrence, Cauchy–Schwarz, and Fubini's theorem.

## VoR Verification & Metadata
- **Venue:** *Discrete Mathematics and Theoretical Computer Science (DMTCS)* (regular full journal article; NOT `Proc.`), Vol. **12:4**, pp. 1–8 (`MSC: 68R15, 68Q45`, `Zbl 1286.68377`, zbMATH record `6292575`).
- **Dates:** Received Sep. 24, 2009; accepted June 1, 2010; publication year `2010` (`16.6y` since acceptance).
- **VoR PDF:** `https://dmtcs.episciences.org/522/pdf` — `8` pp. (`== pp. 1–8`), `250,719` B, SHA-256 `faaff0544b95941a73ed872c56a7e600eb3e870dad1ea67e36a160bc79f2bada`.
- **License / copyright discrepancy:** PDF p. 1 footer prints `1365–8050 © 2010 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`, whereas the Episciences landing page (`https://dmtcs.episciences.org/522`) and Crossref metadata record `hal-authorisation-v1`.
- **Errata:** `0` errata/corrigenda/retractions (`update-to: None`).
- **Dedup & citation audit:** `0` same-paper siblings locally; `Crossref = 2`, `OpenCitations v2 = 2`, `Semantic Scholar = 18` citers (`2009–2023`), `HAL` `11` Salimov records (`0` on IET strong recurrence). Full-text scanned `9` non-self OA citers (`529` pp., `8,857,177` B), including Restivo–Rosone (*RAIRO Theor. Inf. Appl.* **46**:131–145, 2012, `doi:10.1051/ita/2011116`), Charlier–Puzynina–Vandomme (*Discrete Math.* 2020, `arXiv:1907.00192`), Berthé–Karimov–Nieuwveld (`arXiv:2311.04895`), Durand–Romashchenko (`arXiv:1802.01461`, `arXiv:1705.01876`), Cassaigne–Duchêne–Rigo (`arXiv:1312.2233`), Ballier–Jeandel (`arXiv:1012.1222`), `arXiv:0903.5316` (sparse Cyrillic font text, pre-2010), and Vandomme's 2015 thesis (`tel-01162090v1`). Disclosed residuals: unretrieved citers (Durand–Leroy–Richomme 2013, Rigo–Salimov–Vandomme 2012/2013, Jeandel 2011, Leroy 2012, Rigo 2018), Zenodo/DataCite `15s` timeouts, and closed citation indices.

## Verbatim Open Problem (§5 Conclusion, pp. 7–8)
> *"The problem of uniform recurrence of a direct product is still far from a solution. We prove strong recurrence for the very particular classical case of infinite words. The same is true and will be done in subsequent papers for another classical constructions like Sturmian words (and some of its generalizations) and words constructed from strongly recurrent words by “Toeplitzation” method (including the Toeplitz words themselves). The problem is still open for interval exchange words that are another generalization in some sense of Sturmian words."*

## Exact Definitions (pp. 1–2, one-sided $\mathbb{N}_0$)
- **Uniform recurrence (p. 1):** An infinite word $x = x_0 x_1 \cdots \in \Sigma^{\mathbb{N}_0}$ is *uniformly recurrent* if each of its subwords $u$ occurs in $x$ infinitely many times and the distances between contiguous occurrences of $u$ are bounded by some constant.
- **Direct product (p. 1):** For $x = x_0 x_1 \cdots \in \Sigma^{\mathbb{N}_0}$ and $y = y_0 y_1 \cdots \in \Delta^{\mathbb{N}_0}$, $x \otimes y = \langle x_0, y_0 \rangle \langle x_1, y_1 \rangle \cdots \in (\Sigma \times \Delta)^{\mathbb{N}_0}$.
- **Strong recurrence (p. 1):** An infinite word $x$ is *strongly recurrent* if for every uniformly recurrent infinite word $y$, the direct product $x \otimes y$ is also uniformly recurrent.

## Resolution Summary (`COUNTEREXAMPLE.md`)
- **Answer: NO** — original disproof scoped strictly to **non-rotation irreducible $d$-IET words ($d \ge 3$)**:
  - For every $d \ge 3$ and every irreducible non-rotation permutation $\pi$ (canonically $d = 3, \pi = (3, 2, 1)$), Avila–Forni (2007, Theorem A; also Katok–Stepin 1967 for $d = 3$) and Keane (1975) together with ergodicity of $T \times T$, Poincaré recurrence, Cauchy–Schwarz on diagonal cylinders $U_L$ ($\sum m(J_u)^2 \ge d^{-L} > 0$), and Fubini's theorem imply that for Lebesgue-almost every $\lambda \in \Delta_{d-1}$, Lebesgue-almost every two-sided non-singular orbit coding $\omega(z)$ — and every non-constant letter-to-letter projection $\phi(\omega(z))$, including binary codings — is **not** strongly recurrent, even under the weakened tail / "infinitely-often" definition of uniform recurrence.
- **Credited prior background ($d = 2$ rotation words):** Charlier, Puzynina, and Vandomme (*Discrete Math.* 2020, `arXiv:1907.00192`, Lemma 24 & Remark 26, citing Furstenberg 1981) already treat direct products of unidimensional rotation ($d = 2$) words, showing same-orientation products are uniformly recurrent while mixed-orientation singular cases can fail (matching the singular Fibonacci Sturmian pair $10f' \otimes 01f'$, where $\langle 1, 0 \rangle$ and $\langle 0, 1 \rangle$ occur only at $n = 0, 1$). `COUNTEREXAMPLE.md` §2 reproduces the short Ellis–Numakura proof for non-singular rotation codings purely for contrast.
- **Scope limits:** Exceptional non-weakly-mixing non-rotation $d$-IETs (a Lebesgue-null set of $\lambda$), Toeplitz words, and general Sturmian generalizations are outside the claim.

## Verification (`verify.py` — Finite-Analogue / Sanity Check Only)
- Command: `.venv/bin/python -B -W error -u targets/salimov-dmtcs522-iet-strong-recurrence/verify.py` (exit `0`, wall time `0.02s`).
- Stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=2590
DMTCS522_PUSH_OK fib_len=610 fib_q=2178309 disc=1 diffs=[0, 1] factor_checks=800 iet3_grid_D=85 ul6_words=13 ul6_sumsq=20755560091 demo_off12=1699 demo_best_diag=13 ALL_CHECKS_PASSED
```

- Keyword-audit disclosure: `verify.py` contains denylist string literals inside `ast_self_audit()` (`eval`, `exec`, `compile`, `__import__`, `getattr`, `setattr`, `delattr`, `globals`, `locals`, `vars`, `system`, `popen`, `float`, `complex`, `round`, `pow`, `divmod`, `Fraction`, `Decimal`, `from_float`, `math`, `fractions`, `decimal`, `numpy`, `scipy`, `sympy`) and one `open(path, "r", encoding="utf-8")` call inside `ast_self_audit()`. Zero executable uses of any banned name/attr or floating/complex arithmetic occur (`bad_names=0 bad_attrs=0 fconsts=0 cconsts=0 open_calls=1`).
