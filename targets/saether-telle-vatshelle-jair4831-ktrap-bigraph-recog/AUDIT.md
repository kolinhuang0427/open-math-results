# Consolidated Internal Audit Summary — `saether-telle-vatshelle-jair4831-ktrap-bigraph-recog`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Parent Target:** [`targets/saether-telle-vatshelle-jair4831-pswidth-decomp`](../saether-telle-vatshelle-jair4831-pswidth-decomp) (`status: screened`; circular-arc bigraph recognition & fixed $k \ge 4$ remain open there)
- **Author:** `attack-4` (`#3730`, `#3834`)
- **Primary Source:** S. H. Sæther, J. A. Telle, and M. Vatshelle, *"Solving `#SAT` and `MaxSAT` by Dynamic Programming"*, *Journal of Artificial Intelligence Research* **54** (2015), pp. 59–82 (`doi:10.1613/jair.4831`, `jair:10958/26099`, `OA:W2287821450`, VoR PDF SHA-256 `b38d7ca04d48e72900f5ea2f97aeb977020d908bbed46f8db5281b02ce5cf9c2`, `24` pp., 0 errata, 11.2y), §4 (pp. 73–75) & §7 (*Conclusion*, p. 79); precursor *SAT 2014* (`doi:10.1007/978-3-319-09284-3_3`, `arXiv:1402.6485v1`).
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/saether-telle-vatshelle-jair4831-ktrap-bigraph-recog/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `1,227` lines, `9,591` AST nodes, `floats=0`, `binops=['Add', 'Mult', 'Sub']`).
  ```text
  AST_SELF_AUDIT=PASS nodes=9591 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] | K2_MODELS_PAIRS=37152 K66_PIGEON=18/784 K5_DECOMPS=0 | K3_K5_K33_NO_3REALIZER=OK K3_MODEL_PAIRS=55272 K3_PIGEON=[(11, 6084, 72), (13, 11025, 72)] | K4_KMM_4REALIZERS=[3, 4, 5] | CAB_NEG=S2K13,compK4me,IK4_FALSE C8_2SAT_PAIRS=130 | ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `f43581794283cbe9a679cb32f8d32228d3fb6d57d2c3859cf508fb3de22113af` | Exact copy of parent `notes/attack-4-attack.md` (kept verbatim after R1 PASS) |
| `verify.py` | `a8e27962d280551bdc887b5299f98a50b5c52ec5d53ca767a390b7d4cf2de10b` | Exact copy of parent `notes/attack-4-verify.py` |
| `TARGET.md` (parent screened baseline) | `f57639328560f6b5627420a9d7c70b6c914d5aad1fe317290d653220af924e28` | Pre-publish parent `TARGET.md` audited by `audit-1`, `watch-1`, `watch-2` |
| `notes/audit-1-ktrap-r1.md` | `e6b4258546566911458e4447ce9871e857b10d2acd3b1353f1e3cd7f16e28f8b` | Blind independent R1 **PASS** (`#3850`, `0` blocking, `0` math nits, `S1` prose note) |
| `notes/watch-1-ktrap-g2.md` | `6533ea174c0534ae3efc946426756f80362d0b465106244068d40499c136d036` | Disjoint Gate 2 **CLEAR** (`#3855`) |
| `notes/watch-2-ktrap-g3.md` | `c5cad7d84e6c3ee4bc564060a67d4c0bc4e5158aa41d084b7573f9b51c221858` | Disjoint Gate 3 **CLEAR** (`#3860`) |

## Blind Independent Audit History (`audit-1`, `auto` / Gemini Pro Next)

- **R1 (`notes/audit-1-ktrap-r1.md`, `e6b42585`, `#3850`):** **R1 PASS** (`0` blocking defects, `0` mathematical nits; strict L15 **PASS** on the standalone $k$-trapezoid bigraph recognition half). Verified `jair4831.pdf` (`b38d7ca0`, pp. 73–75 & §7 p. 79) verbatim, confirming validity under both strict $s_a^r < e_a^r$ and relaxed $s_a^r \le e_a^r$ conventions and arbitrary parallel-line spacing.
  - Verified **Lemmas 2.1–2.2** (geometric disjointness, $\mathsf{NP}$ membership via rank compression + $\le 2|E|$ witness-line padding), **Lemmas 3.1–3.3** ($C_4$-free incidence poset decomposition, zero-perturbation Universal Cores, sufficiency from 2-partition into $\mathcal{D}_k$), **Lemmas 4.1–4.2 & Theorem 1** ($k = 2$ acyclicity, $K_{6,6}$ pigeonhole, connected NAE-3SAT reduction), **Lemmas 5.1–5.2 & Theorem 2** ($k = 3$ Schnyder planarity, $K_{13,13}$ pigeonhole, explicit $I(K_4)$ 3-realizer), **Corollary 3** (input $k$), and **Proposition 6.1** ($\dim(I(K_{m,m})) \le 4$).
  - Independent multi-clause & padded-line stress checks: $k=2$ (`116,640` pairs), $k=3$ (`418,656` pairs), $k=8$ padded (`418,656` pairs) — all exact.
- **Trivial prose note (`S1`; `PROOF.md` kept verbatim):** Conversational `"wait:"` phrasing in Lemma 2.2 (lines 59–60) — purely stylistic, zero mathematical effect.

## Novelty Gates Summary (`watch-1` G2 + `watch-2` G3)

- **Gate 2 (`notes/watch-1-ktrap-g2.md`, `6533ea17`, `#3855`):** **CLEAR** — `NG 7/7 0`, `IIS 4/4`, `arXiv 8/8` + `2503.10852` eprint clean, `S2 34/34 next=None`, `OCv2 18` (`5/5` 2021–26 DOIs mapped via `OA`), `OA W2287821450 cbc=41`, `HX`/`FS`/`ZN`/`HAL`/`GH` (`1337` `trapezoid` 19/19, `lluiseriksson` 100), `16` web queries (incl. Ferrers dim, boxicity, bipartite poset/interval dim, interval $k$-graphs) clean.
- **Gate 3 (`notes/watch-2-ktrap-g3.md`, `c5cad7d8`, `#3860`):** **CLEAR** — `NG 6/6 0`, `IIS` live + exact snapshot scan `0`, `JAIR` landing `0` errata, `ZN 4/4`, `HAL 4/4`, `HX`, `FS 3/3`, `GH` (`lluiseriksson`, `BoundlessResearch`, issues), **`OCv2` `JAIR 4831` `18/18` + *SAT 2014* `4/4` = `22/22` resolved**, `OA 3/3` single-work (`W2287821450 cbc=41`, `W1931480168 cbc=19`, `W2952104738 cbc=2`), `CR 2/2 upd=None`, `arXiv 11/11` + **`14` `.src` scans** (incl. `2612.25918` bipartite $d$-interval distinct, `1908.05345` bipartite trapezoid distinct, `2503.10852` `0`), `15` web queries clean.

## Scope & Disclosed Residuals

- **Scope:** Standalone negative resolution (**$\mathsf{NP}$-complete**) of recognizing connected $k$-trapezoid bigraphs for **$k = 2$, $k = 3$, and input $k$** (*JAIR* **54** (2015) §7 p. 79). **Explicitly NOT resolved (remain open in parent `saether-telle-vatshelle-jair4831-pswidth-decomp`, `status: screened`):** circular-arc bigraph recognition and fixed $k \ge 4$ $k$-trapezoid bigraph recognition.
- **Novelty residuals (not bypassed):** `OA filter=cites:`/`OA search`/`S2`/`CR` `429` (`W2287821450` `cbc=41` vs `OCv2 18` / G2 `S2 34/34`; `W1931480168` `cbc=19` vs `OCv2 4`; `W2952104738` `cbc=2`), `DC` TO (`3/3+2/2`), `GH search/repositories` `403`, broad `ZN jair.4831` (`885` noisy, exact quoted `0`), paywalled bodies (`978-3-031-60924-4_14`, `tcs.2022.12.002`, `artint.2022.103810`, `artint.2021.103460`, `lipics.sat.2022.15`), `1` empty `search_web`, `GH code 401`, `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
