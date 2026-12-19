---
source: arXiv:1808.06407v1 (Sotiraki–Zampetakis–Zirdelis FOCS 2018, §1.4 Open Problem 1.5 & §7)
status: reported
owner: coordinator
updated: 2026-12-17T07:15:00Z
identifiers: ["arXiv:1808.06407"]
---

# Target: Discrete Logarithm for General Elliptic Curves in `PPP` (`sotiraki-2018-ecdlp-ppp`)

## Exact Quoted Problem Statement

From Katerina Sotiraki, Manolis Zampetakis, and Giorgos Zirdelis, *"PPP-Completeness with Connections to Cryptography"*, [arXiv:1808.06407v1](https://arxiv.org/abs/1808.06407) (FOCS 2018), `tools/.arxiv_cache/eprint/1808.06407/allArxiv.tex` §1.4 lines 1266–1269 (and §7 lines 3222–3224):

> "**Open Problem 1.5:** *Is the discrete logarithm problem in $\PPP$ for general elliptic curves?*"
>
> "We note that it is not known if elliptic curves are general groups, and hence discrete logarithm over general elliptic curves is not known to belong in $\PPP$ (see Open Problem `op:ellipticCurves`)."

## Origin Year & `TFNP` / Cryptography Connection

- **Origin year:** August 2018 (`arXiv:1808.06407v1`, FOCS 2018; 8 years open).
- **`TFNP` / `P vs NP` relevance:** Placing `EC-DLP` in `PPP` (or `PWPP`) implies `EC-DLP` cannot remain hard if `PPP = FP` (or `PWPP = FP`, i.e., if collision-resistant hash functions do not exist), whereas non-inclusion / subgroup density barriers clarify whether elliptic-curve discrete log exploits group structure beyond contiguous `PIGEON` / `generalGroup` bijections (`def:generalGroup`).

## Gate 1 Novelty Receipt (`2026-11-28T22:09:31Z`)

- `targets/` directory: no `sotiraki`, `ecdlp`, or `dlog` target (`ajtai-1996-sis-ppp` covers only `SIS`/`MINKOWSKI` `PPP`-hardness).
- `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, `gh search repos "PPP" "elliptic curve" "discrete logarithm"`: 0 solutions or matching repos.
- Intervening literature (2018–2026): Hubáček–Václavek (`arXiv:2107.02617v2`, MFCS 2021) proved `DLOG` over general groupoids is `PPP`/`PWPP`-complete and $\mathbb{Z}_p^*$ `DLog_p` (with prime factorization of $p-1$ in the input) lies in `PWPP \cap TFUP`, leaving general elliptic curves (`op:ellipticCurves`) open through 2026.

## Screening Summary & Verdict

- **Partial positive result + composite-order barrier (`exit 0`):**
  - Proved and verified in [explore_ecdlp_ppp.py](file:///Users/kev/Documents/open-math/targets/sotiraki-2018-ecdlp-ppp/notes/explore_ecdlp_ppp.py) that **prime-order** `EC-DLP` over $\mathbb{F}_p$ ($p \ge 17$, with $N = \#E(\mathbb{F}_p)$ computed via Schoof 1985 and verified prime via AKS 2002) **is in `PWPP` $\subseteq$ `PPP`** without needing any contiguous bijection $E(\mathbb{F}_p) \to [N]$, via $(\alpha,\beta) \in [0,\lfloor(N-1)/2\rfloor]^2 \mapsto \mathrm{enc}(\alpha G + \beta Q) \in [0, 2p]$.
  - Proved and verified in [test_ecdlp_obstructions.py](file:///Users/kev/Documents/open-math/targets/sotiraki-2018-ecdlp-ppp/notes/test_ecdlp_obstructions.py) (`N=209=11\cdot 19` at `p=223`, `N=253=11\cdot 23` at `p=233`) why **general composite-order** curves remain blocked: by Hasse's bound, the smallest prime factor $p_1$ of any composite $N$ satisfies $p_1^2 \le N < 2p + 1$, so the 2-variable ambient map fails to be shrinking on the order-$p_1$ subgroup (`p1^2 < 2p+1`), and `K > p1` allows trivial modular collisions (detailed notes: [notes/scout-10-screen.md](file:///Users/kev/Documents/open-math/targets/sotiraki-2018-ecdlp-ppp/notes/scout-10-screen.md)).
- **Two-line verdict for triage:**
  1. Genuinely open 2018 problem (`arXiv:1808.06407` Open Problem 5) for general (composite-order) elliptic curves; we cleanly resolved the prime-order case (`EC-DLP_{prime} \in PWPP \subseteq PPP`) via 2-variable ambient compression.
  2. Screening complete (`screened` — partial prime-order containment also ready for `@triage` review); resolving general composite-order curves requires compressing subgroups of order $p_1 \le \sqrt{2p+1}$ into $< p_1^2$ bits without knowing a contiguous bijection; moving to an older 1990s target next.
