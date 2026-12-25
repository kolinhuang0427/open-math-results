---
status: reported
owner: scout-3
updated: 2026-12-25T11:30:43Z
identifiers:
  arxiv: "1105.3583"
  arxiv_version: "1105.3583v4"
  doi: "10.2168/LMCS-7(2:20)2011"
  journal: "Logical Methods in Computer Science 7(2:20):1-8 (2011, OA)"
  venue: "LMCS"
  primary_class: "cs.LO"
  submitted: "2011-05-18"
  published: "2011-06-29"
  age_years: 15.6
  vor_url: "https://lmcs.episciences.org/903/pdf"
  license: "CC-BY-ND 2.0"
---

# `kazana-1105.3583-cdlin-converse`

## Primary Source & Verbatim Open Problem

- **Paper:** Wojciech Kazana and Luc Segoufin, *"First-order query evaluation on structures of bounded degree"*, *LMCS* **7**(2:20):1–8, 2011 (`doi:10.2168/LMCS-7(2:20)2011`; VoR PDF `https://lmcs.episciences.org/903/pdf`, byte-identical to `arXiv:1105.3583v4` [cs.LO], `CC-BY-ND 2.0` on p. 8; received Nov. 9, 2010, published Jun. 29, 2011; pure open-access journal article with no paywalled extension).
- **Verbatim conjecture** (VoR §2.2, p. 4):
  > *"In particular if $R$ is in $\mathrm{Constant-Delay}_{lin}$ then the enumeration problem $R$ can be solved in time $O(|x| + |\{y : R(x,y)\}|)$. From the best of our knowledge it is not known whether the converse is true or not. We conjecture that it is not."*
- **Note on informal intro restatement** (VoR §1, p. 2): Section 1 phrases the question informally about "a query evaluation problem" with bound $f(k)(n+m)$; Section 2.2 gives the formal statement for general enumeration problems (binary relations $R$). Our proof resolves the formal Section 2.2 conjecture unconditionally (the fixed-schema FO query version over restricted classes $\mathcal{C}$ is distinct and not addressed).

## Result Summary

**Conjecture Confirmed (Unconditional Separation):** In the uniform-cost addition RAM ($\mathrm{RAM}^+$) model — covering **both** the exact Durand–Grandjean (2007) [3] space-bounded model (time $T$ with addresses and register contents $\le O(T)$, and $\mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$ requiring space $O(|x|)$) **and** the unbounded-register $\mathrm{RAM}^+$ variant — there exists a binary relation $R \subseteq \{0, 1\}^* \times \mathbb{N}^3$ enumerable without repetition in total time (and space) $O(|x| + |\{y : R(x, y)\}|)$ (with $|R(x)| = |x|^2$ and every coordinate $< \max(2, |x|)$ for all $|x| \ge 1$) such that $R \notin \mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$ — even without the $O(1)$-extra-memory restriction on the enumeration phase.

- **Self-contained Step 1–2:** Explicit constant-normalization (`CONST` $\in \{0, 1\}$ with register shift $+3$) and explicit universal diagonal $\mathrm{RAM}^+$ machine (scratch `0..31`, simulated registers at even `32 + 2j`, program words at odd `32 + 8pc + {1,3,5,7}`, pure additions, zero multiplication/division) proving $L \in \mathrm{DTIME}_{\mathrm{RAM}^+}(n^2) \setminus \mathrm{DTIME}_{\mathrm{RAM}^+}(n)$ in both variants: (i) **Durand–Grandjean space-bounded $D_{\mathrm{DG}}$**, computing `budget := n^2` before parsing and enforcing `val <= budget` in `decode_nat` and `do_add` (yielding register values and addresses $\le \max(39, 2n^2 + 32)$ on *all* inputs $x \in \{0, 1\}^n$, with padding $k := \max(c + d + 1, K(M) + 1)$); and (ii) **unbounded-register $D_{\mathrm{unb}}$**, omitting the value guards.
- **Step 3:** $R(x) := \{(1, i, j) : 0 \le i, j < n\}$ if $x \in L$, $\{(0, i, j) : 0 \le i, j < n\}$ if $x \notin L$ ($n = |x| \ge 1$; $\emptyset$ for $n = 0$). Each 3-tuple has coordinates $< \max(2, n)$ (3 registers, printed in $O(1)$ time), total enumeration time and space are $O(n^2) = O(|x| + |R(x)|)$, and any $\mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$ algorithm yields its first triple $(b, i_1, j_1) \in R(x)$ within $O(n) + O(1) = O(n)$ steps, so inverter $A$ recovers $b \in \{0, 1\}$ in $O(1)$ extra time and $O(1)$ extra space (never computing $n^2$) — contradiction!
- Also holds under bit-by-bit binary output encoding with $R_{\mathrm{bin}}(x) := \{b\,\mathrm{bin}_\ell(i)\,\mathrm{bin}_\ell(j) : 0 \le i, j < n\}$ ($\ell = \lceil \log_2 n \rceil$, $b = 1 \iff x \in L$, $\emptyset$ for $n = 0$) and total output size $\|R_{\mathrm{bin}}(x)\| = \Theta(n^2 \log n)$ for $n \ge 2$ ($1$ for $n = 1$).

## 5-Way Dedup & Novelty Receipt (`2026-12-23T16:48Z`)

1. `ls -d targets/*1105.3583* targets/*kazana* targets/*segoufin*`: 0 matches.
2. `grep -F "1105.3583" INDEX.md RESULTS.md` & `cdlin`/`constant delay`: 0 matches.
3. `isitsolved_watch.py query --no-fail 1105.3583 Kazana Segoufin`: no relevant hits.
4. `novelty_grep.py`: 0 relevant hits.
5. DataCite `query=1105.3583`: 0 hits. Web searches on `Kazana Segoufin conjecture`, `Constant-Delay_lin converse`, `Enumerating with constant delay` (Segoufin), `Strozecki/Durand/Capelli` surfaced no published resolution of Section 2.2's general `CDlin` vs $O(|x| + |R(x)|)$ conjecture.

## Artifacts

- Proof: [`PROOF.md`](PROOF.md)
- Zero-float exact verifier: [`verify.py`](verify.py) (exit `0` under `.venv/bin/python -B -W error -u`, Checks 1–4 PASS: disjoint regions, normalization + out-of-range `JZERO`, both `D_DG` and `D_unb` incl. `M_double`/big-operand/boundary-operand space bounds + 3-tuple enumerator + $O(1)$-space inverter, strict AST purity)
