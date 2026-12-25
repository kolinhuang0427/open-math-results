---
status: reported
owner: scout-3
updated: 2026-12-25T10:25:24Z
identifiers:
  arxiv: "1109.5267"
  arxiv_version: "1109.5267v2"
  doi: "10.2168/LMCS-7(4:9)2011"
  conf_doi: "10.1007/978-3-642-02930-1_19"
  journal: "Logical Methods in Computer Science 7(4:09):1-23 (24pp PDF w/ CC-BY-ND 2.0 license on p. 24, 2011, OA)"
  license: "CC-BY-ND 2.0"
  venue: "LMCS"
  primary_class: "cs.LO"
  submitted: "2011-09-24"
  published: "2011-12-21"
  age_years: 15.2
---

# `kobayashi-1109.5267-hors-finiteness-hard`

## Primary Source & Verbatim Open Problem

- **Paper:** Naoki Kobayashi and C.-H. Luke Ong, *"Complexity of Model Checking Recursion Schemes for Fragments of the Modal Mu-Calculus"*, `arXiv:1109.5267v2` [cs.LO] (*LMCS* **7**(4:09):1–23, 2011, `doi:10.2168/LMCS-7(4:09)2011`; received Nov. 29, 2009, published Dec. 21, 2011; open access, `CC-BY-ND 2.0` on p. 24).
- **Verbatim statement** (Section 7, *Conclusion*, p. 21):
  > *"The lower bound for the finiteness problem (recall Section 4.3) is left as an open problem."*
- **Context** (Section 2, pp. 3–5; Section 4.1, Theorem 4.2, pp. 11–12; Section 4.3, *Path Properties*, pp. 13–14, Theorem 4.5(i)):
  - **Finiteness** asks whether the value tree $\llbracket \mathcal{G} \rrbracket$ of a deterministic order-$n$ higher-order recursion scheme $\mathcal{G}$ (restricted to $\bot$-free value trees) is finite.
  - Kobayashi and Ong prove in Section 4.3 (p. 14) that **Reachability** and **Finiteness** are instances of Problem (i) of Theorem 4.5 (building on Theorem 4.2, Section 4.1, pp. 11–12), hence are in $(n-1)\text{-EXPTIME}$, with Reachability $(n-1)\text{-EXPTIME}$-complete by the proof of Section 4.2.

## Result Summary

**Affirmative / Tight Lower Bound:** For every integer $n \ge 1$, **Finiteness** for deterministic order-$n$ recursion schemes over the fixed $3$-symbol ranked alphabet $\Sigma = \{\mathtt{a} \mapsto 1, \mathtt{b} \mapsto 0, \mathtt{br}_2 \mapsto 2\}$ (with $\bot$-free value trees) is **$(n-1)\text{-EXPTIME}$-complete** under deterministic logspace (hence polynomial-time) many-one reductions.

- **$n = 1$ (`0-EXPTIME = PTIME`-complete):** Logspace reduction from Monotone Circuit Value Problem using CPS continuations $A_i : o \to o$ (order $1$, safe).
- **$n = 2$ (`1-EXPTIME = EXPTIME`-complete):** Logspace reduction from single-tape binary-alphabet binary-branching $\mathrm{ASPACE}(p(m))$ ATMs (CKS 1981) with Church Booleans $\mathrm{Bool} = o \to o \to o$, state/head baked into $C_{q,h}$, tape and $2S$-bit little-endian clock passed as order-$1$ args (exact order $2$, safe).
- **$n \ge 3$ (`(n-1)-EXPTIME`-complete):** Logspace reduction from $\mathrm{ASPACE}(\exp_{n-2}(p(m)))$ ATMs (CKS 1981) using the type tower $\mathrm{Arr}_0 = \mathrm{Bool}^p$, $\mathrm{Arr}_j = \mathrm{Arr}_{j-1} \to \mathrm{Bool}$ (head $h : \mathrm{Arr}_{k-1}$, tape $T$ and clock halves $K_1, K_2 : \mathrm{Arr}_k$, $k = n - 2$), with inlined `DecK1_q`/`DecK2_q` clock decrement keeping every nonterminal at exact order $\le k + 2 = n$.
- All schemes are $\bot$-free: accepting branches hit $\mathit{Inf} \to \mathtt{a}\,\mathit{Inf}$, rejecting/timed-out branches hit $\mathtt{b}$.

## 5-Way Dedup & Novelty Receipt (`2026-12-23T16:44Z`)

1. `ls -d targets/*1109.5267* targets/*kobayashi*`: 0 matches.
2. `grep -F "1109.5267" INDEX.md RESULTS.md`: 0 matches (`kobayashi` hits are unrelated papers: Yamasaki–Kobayashi–Imai `cs/0110005`, Iwata–Kobayashi matroid parity, Fujii–Kobayashi et al. `1509.07276`, Ito–Kakimura–Kamiyama–Kobayashi–Okamoto, Gima et al. `2101.09414`).
3. `isitsolved_watch.py query --no-fail 1109.5267 Kobayashi`: `{}` / unrelated hits only.
4. `novelty_grep.py`: 0 relevant hits.
5. **External/literature check:** DataCite API timed out twice (17s total; disclosed for `@watch-1` to double-check). Targeted web searches across `arxiv.org`, LMCS/LICS/POPL/ICALP/JACM/CSL, and Parys/Kobayashi/Ong/Salvati/Walukiewicz/Tsukada/Broadbent/Grellois show Parys's `arXiv:1701.05303` (*Intersection Types and Counting*) concerns language finiteness of *nondeterministic* schemes rather than the lower bound for deterministic value-tree finiteness in `1109.5267`, and no publication claiming the `(n-1)-EXPTIME` lower bound of deterministic HORS `Finiteness` surfaced.

## Artifacts

- Proof: [`PROOF.md`](PROOF.md)
- Zero-float exact verifier: [`verify.py`](verify.py) (exit `0` under `.venv/bin/python -B -W error -u`, Checks 1–7 PASS)
