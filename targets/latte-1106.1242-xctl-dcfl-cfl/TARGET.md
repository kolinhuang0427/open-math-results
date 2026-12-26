---
slug: latte-1106.1242-xctl-dcfl-cfl
status: reported
owner: scout-3
updated: 2026-12-26T07:29:31Z
outcome: proved
source: "Markus Latte, Separation of Test-Free Propositional Dynamic Logics over Context-Free Languages, GandALF 2011, EPTCS 54, pp. 207-221 (2011)"
doi: "10.4204/EPTCS.54.15"
vor_url: "https://arxiv.org/abs/1106.1242v1"
vor_pdf_url: "https://arxiv.org/pdf/1106.1242"
vor_pdf_sha256: "99563b2dca34f7680c91b40281176166e4fa0163ab5194c691e58e8072d69a87"
license: "CC BY-ND"
identifiers: ["doi:10.4204/EPTCS.54.15", "arxiv:1106.1242", "zbl:1457.03058"]
tags: [logic, temporal-logic, pdl, xctl, dcfl, cfl, expressivity-separation]
---

# Separation of $\mathrm{CTL}[\mathrm{DCFL}]$ and $\mathrm{CTL}[\mathrm{CFL}]$ (Latte 2011, Section 9 Question 2)

## Source & Verbatim Statement

From Markus Latte, *"Separation of Test-Free Propositional Dynamic Logics over Context-Free Languages"*, *GandALF 2011*, *Electronic Proceedings in Theoretical Computer Science* (**EPTCS**) **54**, pp. 207–221 (CrossRef issued June 4, 2011; `arXiv:1106.1242v1` submitted June 7, 2011; `doi:10.4204/EPTCS.54.15`, resolving to `https://arxiv.org/abs/1106.1242v1`; `CC BY-ND` printed on PDF p. 1; `316,743` bytes, `15` pages, SHA-256 `99563b2dca34f7680c91b40281176166e4fa0163ab5194c691e58e8072d69a87`; zero errata):

- **Section 9 (*Conclusion and Further Work*), p. 220 (verbatim from compiled VoR PDF):**
  > "First, is it possible to extend the separation from the unary fragment to the binary $\mathrm{EU}$-/$\mathrm{AR}$-fragment? Here, the main challenge is the interpretation of $\mathrm{E}(\psi_1 \mathrm{U}^L \psi_2)$ in the sense of Definition 19 as $\psi_1$ could prohibit linear models: take $\mathrm{E}((p \wedge (\mathrm{EF}^\Sigma \neg p)) \mathrm{U}^L \psi_2)$ for instance. Secondly, one could go from one of these fragments to the whole logic to obtain a separation of $\mathrm{CTL}[\mathrm{DCFL}]$ and $\mathrm{CTL}[\mathrm{CFL}]$."

**Notation note:** Axelsson, Hague, Kreutzer, Lange & Latte (*LPAR 2010*, LNCS 6397, pp. 67–81; full version `arXiv:1006.3709`, §2 pp. 3–4, §4 p. 20, §7 p. 41) denote the same parametric logic as $\mathrm{CTL}[\mathcal{A}, \mathcal{B}]$ (`XCTL` in the directory slug is shorthand only), where $\mathcal{A}$ constrains $\mathrm{EU}$/$\mathrm{AR}$ and $\mathcal{B}$ constrains $\mathrm{ER}$/$\mathrm{AU}$, with $\mathrm{CTL}[\mathcal{L}] := \mathrm{CTL}[\mathcal{L}, \mathcal{L}]$. The exact same full-logic question $\mathrm{CTL}[\mathrm{DCFL}] \prec \mathrm{CTL}[\mathrm{CFL}]$ is left open there.

## Result Proved (Question 2 Only)

**Question 2 (full-logic separation) is proved in full generality (see [PROOF.md](PROOF.md)):**

- **Theorem 1.1:** Over $\Sigma = \{a, b, c, \#\}$, let $K_0 := \{a^i b^j c^k \# : i, j, k \ge 1,\ i \neq j \text{ or } j \neq k\} \in \mathrm{CFL}$ and $\Phi_0 := \mathrm{EG}^{K_0}\bot \in \mathrm{EG}[\mathrm{CFL}]$. Then $\Phi_0$ is not equivalent to any formula of $\mathrm{CTL}[\mathrm{CFL}, \mathrm{DCFL}]$, even over finite proposition-free labeled transition systems (LTSs).
- **Corollary 1.2:**
  1. $\mathrm{CTL}[\mathrm{CFL}, \mathrm{DCFL}] \prec \mathrm{CTL}[\mathrm{CFL}]$, and hence $\mathrm{CTL}[\mathrm{DCFL}] \prec \mathrm{CTL}[\mathrm{CFL}]$.
  2. $\mathrm{EG}[\mathrm{DCFL}] \prec \mathrm{EG}[\mathrm{CFL}]$ and $\mathrm{AF}[\mathrm{DCFL}] \prec \mathrm{AF}[\mathrm{CFL}]$.
  3. $\mathrm{EG}[\mathrm{CFL}] \not\le \mathrm{EU}/\mathrm{AR}[\mathrm{CFL}]$.
- **Proof structure:** Two families of finite proposition-free trees $\mathcal{H}(n, M, K)$ and $\mathcal{H}^-(n, M, K)$ (spine $s_0 \xrightarrow{a} \cdots \xrightarrow{a} s_n \xrightarrow{b} u_1 \xrightarrow{b} \cdots \xrightarrow{b} u_M$ with $c$-fans $\bigoplus_{k=1}^K \pi_{c^k \#}$ at each $u_j$; $\mathcal{H}^-$ deletes solely $\pi_{c^n \#}$ at $u_n$) are separated by $\Phi_0$ (Proposition 4.1) yet indistinguishable by any $\varphi \in \mathrm{CTL}[\mathrm{CFL}, \mathrm{DCFL}]$ for $n \ge N(\varphi)$, $M \ge n + N(\varphi)$, and $K \ge K_0(\varphi, n, M)$ (Theorem 6.1 and Lemma 7.1), via complete reading-normal DPDAs (Lemma 3.1), Reverse-DFAs for ultimately periodic sets (Lemma 3.2), a Parikh No-Singleton-Slice Lemma for bounded CFLs in $a^* b^+ c^+ (\# \cup \{\varepsilon\})$ (Lemma 3.3), and unary/$b$-chain periodicity (Lemmas 5.1–5.2).

## Verification

- **Command:** `.venv/bin/python -B -W error -u targets/latte-1106.1242-xctl-dcfl-cfl/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  PASS: finite_tree_cases=30 dcfl_suite=11 rn_dpda_words=729 product_pda_paths=100 no_singleton_slice_vectors=7810
  ```

## Scope and Non-Claims

- **Scope:** Resolves **Question 2** of Latte (*GandALF 2011*, *EPTCS* **54**:207–221, §9, p. 220) and the full-logic expressivity question of Axelsson et al. (*LPAR 2010* / `arXiv:1006.3709`, §4 p. 20 & §7 p. 41): $\mathrm{CTL}[\mathrm{CFL}, \mathrm{DCFL}] \prec \mathrm{CTL}[\mathrm{CFL}]$ (hence $\mathrm{CTL}[\mathrm{DCFL}] \prec \mathrm{CTL}[\mathrm{CFL}]$ and $\mathrm{EG}[\mathrm{DCFL}] \prec \mathrm{EG}[\mathrm{CFL}]$) already over finite proposition-free LTSs.
- **Not claimed:**
  - **Question 1 (binary $\mathrm{EU}$-/$\mathrm{AR}$-fragment) remains open and is NOT claimed here.** Indeed, Corollary 1.2(3) shows that the witness $\Phi_0 = \mathrm{EG}^{K_0}\bot$ lies outside $\mathrm{EU}/\mathrm{AR}[\mathrm{CFL}]$ itself; separating $\mathrm{EU}/\mathrm{AR}[\mathrm{DCFL}]$ from $\mathrm{EU}/\mathrm{AR}[\mathrm{CFL}]$ requires a different witness.
  - Whether $\mathrm{CTL}[\mathrm{CFL}] \le \Delta\mathrm{PDL}^?[\mathrm{CFL}]$ (also noted open in Axelsson et al., §4 Fig. 1 & §7) is not addressed.
  - **Not externally peer-reviewed and not formalized in Lean 4** (or Coq/Isabelle).
