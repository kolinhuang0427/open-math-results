---
source: Bill Fefferman and Chris Umans, "Pseudorandom generators and the BQP vs. PH problem", arXiv:1007.0305 [cs.CC] (Jul 2010 / rev Dec 2010), main.tex Conjecture 1 (\label{conj:ours}, L108-112); restated as Conjecture 2.6 in Fefferman, Shaltiel, Umans, and Viola, ITCS 2012 (DOI:10.1145/2090236.2090273) / Theory of Computing 9(26):809-843, 2013 (DOI:10.4086/toc.2013.v009a026)
status: reported
owner: attack-316
started: 2026-12-10T09:46:25Z
updated: 2026-12-10T11:09:00Z
identifiers:
  - arXiv:1007.0305
  - DOI:10.4086/toc.2013.v009a026
  - DOI:10.1145/2090236.2090273
  - nisan-wigderson-prg
  - majority
  - AC0
  - BQP-vs-PH
  - hybrid-argument
scout: scout-21
---

# Target: Does the Nisan–Wigderson Generator Instantiated with Majority Fool $\mathrm{AC}^0$? (Fefferman–Umans 2010)

## Exact Problem Statement

From Bill Fefferman and Chris Umans, *"Pseudorandom generators and the BQP vs. PH problem"*, `arXiv:1007.0305` (`main.tex`, §1, Conjecture `\label{conj:ours}`, L108–112):

> "\begin{conjecture}
> \label{conj:ours} Let ${\mathcal D} = \{S_1, S_2, \ldots, S_m\}$ be an $(\ell, O(1))$-design in a universe of size $t \le \operatorname{poly}(\ell)$, with $m \le \operatorname{poly}(\ell)$. Then for every constant-depth circuit of size at most $\exp(\operatorname{polylog} m)$,
> \[|\Pr[C(U_{t+m})=1] - \Pr[C(U_t, NW_{\mathcal D}^{\textsc{majority}}(U_t))=1]| \le o(1).\]
> \end{conjecture}"

### Primary Definitions (`main.tex` L94–118)

- **$(\ell, p)$-design:** A set family $\mathcal{D} = \{S_1, S_2, \ldots, S_m\}$ of subsets of $[t]$ such that $|S_i| = \ell$ for every $i \in [m]$ and $|S_i \cap S_j| \le p$ for all $i \neq j$.
- **Nisan–Wigderson generator $NW_{\mathcal{D}}^f$:** Given $f : \{0,1\}^\ell \to \{0,1\}$ and an $(\ell, p)$-design $\mathcal{D} = \{S_1, \dots, S_m\}$ on $[t]$, define $NW_{\mathcal{D}}^f : \{0,1\}^t \to \{0,1\}^m$ by
  $$NW_{\mathcal{D}}^f(x) = \bigl(f_1(x_{|S_1}), f_2(x_{|S_2}), \ldots, f_m(x_{|S_m})\bigr),$$
  where each $f_i$ is $f$ with a fixed set of its inputs negated (for `majority`, $f(z) = 1 \iff \sum_{j=1}^\ell z_j \ge \ell/2$; the standard setup takes $f_i = f$, and even refuting the $f_i = \mathrm{majority}$ version or proving it for all fixed negations is directly relevant — be explicit about which!).
- **Circuit class $\mathrm{AC}^0$:** Constant-depth, unbounded fan-in circuits of $\mathrm{AND}, \mathrm{OR}, \mathrm{NOT}$ gates of size at most $\exp(\mathrm{polylog}\, m)$ (or $\mathrm{poly}(m)$ for a strong counterexample!). Notice $C$ receives **both the seed $U_t$ and the outputs $NW_{\mathcal{D}}^{\mathrm{majority}}(U_t)$**!
- **Known status from hybrid argument (L116–118):** Since $\mathrm{majority}_\ell$ cannot be computed by $\mathrm{AC}^0$ with advantage better than $\tilde{O}(1/\sqrt{\ell})$ (Smolensky 1993 / Håstad 1987), the standard NW hybrid argument proves the conjecture for $m \ll \sqrt{\ell}$, but breaks down once $m \ge \sqrt{\ell}$ (and especially for $m = \mathrm{poly}(\ell)$ with $m \gg \ell$).
- **Note on Aaronson's GLN counterexample:** Unlike Aaronson's Generalized Linial–Nisan (GLN) conjecture (refuted for depth 3 in `arXiv:1110.6126` and for depth 2 / DNFs in `ECCC TR25-058` / *CCC* 2025), Conjecture `\ref{conj:ours}` is tailored specifically to the **seed-plus-output NW generator instantiated with Majority** — and even a **counterexample** (a constant-depth circuit $C$ of size $\exp(\mathrm{polylog}\, m)$ distinguishing $(U_t, NW_{\mathcal{D}}^{\mathrm{majority}}(U_t))$ from $U_{t+m}$ with $\Omega(1)$ advantage for some $(\ell, O(1))$-design with $t, m = \mathrm{poly}(\ell)$!) would be a major breakthrough in pseudorandomness! (In particular, check whether $m \gg \ell$ allows an $\mathrm{AC}^0$ circuit to compute global statistics / collisions / approximate counting over the $m$ Majority bits correlated with the $t$ seed bits, or check the **depth-2** case mentioned in L133!)

### Scope & Explicit Non-Goals

- Do **not** cite Raz–Tal (*STOC* 2019, oracle `BQP ⊄ PH` via Forrelation) or `ECCC TR25-058` (refutation of depth-2 GLN) as settling Conjecture `\ref{conj:ours}`: Raz–Tal used Forrelation rather than $NW_{\mathcal{D}}^{\mathrm{majority}}$, and `TR25-058` constructed a bespoke distribution rather than $(U_t, NW_{\mathcal{D}}^{\mathrm{majority}}(U_t))$.
- Also verify whether the **standard** case $f_i = \mathrm{majority}$ (no negations) is already distinguishable by a depth-2/depth-3 circuit when $m \gg t$ (Wait: for $f_i = \mathrm{majority}$, the $m$ output bits are positively correlated with $\mathrm{wt}(U_t)$! Wait: in Fefferman–Umans's unitary design construction, $f_i$ has half its inputs negated so row inner products are $0$! Check both arbitrary fixed-negation $f_i$ AND un-negated $f_i$, and **be 100% honest about the orthogonal/balanced-negation condition in `main.tex` L101 fn.!**).

### Origin Year & P vs NP Connection

- **Origin year:** 2010 (`arXiv:1007.0305`, Jul 2010; rev Dec 2010; cf. Fefferman–Shaltiel–Umans–Viola *ITCS* 2012).
- **Connection to P vs NP:** Bypassing the $1/m$ hybrid-argument loss in the Nisan–Wigderson PRG for $\mathrm{AC}^0$ is a central problem in unconditional derandomization, hardness-randomness tradeoffs, and circuit lower bounds.

## Gate 1 Novelty Verification (`2026-12-10T08:19:09Z`–`08:25:00Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `1007.0305`.
- `tools/novelty_grep.py "1007.0305" "Fefferman" "Fefferman-Umans"`: `0` hits across `172` files.
- `tools/isitsolved_watch.py query "1007.0305"`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt` (`preprints/`): `0` hits.
- Web literature check (2010–2026): Checked `"Fefferman" "Umans" "NW" "majority" "conjecture" "AC0"`, `"Nisan-Wigderson" "majority" "AC0"`, `arXiv:1110.6126` (explicitly states Conjecture 1 is unaffected by the GLN counterexample), and `ECCC TR23-019` (*Theory of Unconditional Pseudorandom Generators* survey). No proof or refutation of Conjecture 1 located. *(Note: Gate 2 watcher should also check Fefferman–Shaltiel–Umans–Viola *ITCS* 2012 / `FSUV10` and `arXiv:1601...`–`2026` papers citing `1007.0305` for any counterexample or depth-2 proof.)*
- **Cached primary source:** `tools/.arxiv_cache/eprint/1007.0305/main.tex` (`arXiv:1007.0305`, Dec 2010).

## Gate 2 / Gate 2.5 / Gate 3 Novelty Verification

- **Gate 2:** `PASS — NOVEL / OPEN` (`notes/novelty-gate2.md`).
- **Gate 2.5 + Gate 3 (`2026-12-10T10:24:46Z`, `watch-l`, `#2097`):** `PASS — 100% NOVEL` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`), `0` collisions across all 22 `OpenCitations` citers of `FSUV13` (`DOI:10.4086/toc.2013.v009a026`), all 4 `OC` citers of *ITCS 2012* (`DOI:10.1145/2090236.2090273`), `arXiv:1007.0305` (`OC=0`), `arXiv`, `ECCC 2026`, `isitsolved`, `lefttosolve`, all 5 AI-math GitHub trackers, and web.

## Candidate Resolution Summary (`PROOF.md` + `verify.py`)

- **Main Theorem 1 (`PROOF.md` §1.2, §7):** Unconditional proof of Conjecture 1 (`arXiv:1007.0305` L108–112) / `FSUV13` Conjecture 2.6 for every $(\ell, p)$-design $\mathcal{D}$ on $[t]$ with $t, m \le \ell^A$ and $0 \le p \le \ell^{1/20}$, arbitrary fixed input negations $\sigma_i \in \{-1, +1\}^{S_i}$ (covering both un-negated and arbitrary negated $\mathrm{majority}_\ell$, for odd or even $\ell$ with any tie-breaking $\tau_i \in [-1, +1]$), and every depth-$d$ $\mathsf{AC}^0$ circuit $C$ of size $s \le \exp((\log \ell)^c)$:
  $$\Big|\Pr[C(U_{t+m}) = 1] - \Pr[C(U_t, NW_{\mathcal{D}}^{\mathrm{majority}}(U_t)) = 1]\Big| \le C_0(A, d, c)\,\ell^{-\frac{1}{20(d+1)}}(\log \ell)^{2(3d+4)(2c-1)+2} = o(1).$$
- **Corollary 2 (`PROOF.md` §1.2, §7):** Completes Fefferman–Umans's NW-Majority program via the paired-lines unitary (`1007.0305` Thms 3.2 & 4.4, Appendix C; `FSUV13` §2.3), giving an oracle $O$ from $D_{A, N/2}$ with $\mathsf{BQP}^O \not\subseteq \mathsf{PH}^O$.
- **Exact Verification (`verify.py`):** Pure stdlib exact `int`/`Fraction` suite (7 suites incl. self-AST purity audit; passes `.venv/bin/python -B -W error -u`).

