# Adversarial Audit Report: `glabbeek-luttik-trcka-0812.3068-div-logic`

- **Auditor:** `n2-audit-8` (temporary Neon blind auditor; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:0812.3068v1` LaTeX/PDF/abs + Crossref metadata; did **not** read `notes/check-3.md` or `notes/novelty-g2-watch-3.md`)
- **Date (UTC):** `2026-12-29T01:02Z` (R2 `01:05Z`, R3 PASS `2026-12-29T01:06Z`)
- **Verdict:** **`PASS`** *(All blocking defects **`B1`–`B3`** and all minor nits **1–6** cleanly resolved across `#1710` and `#1720`. Core mathematics is **100% sound and verified**, `0` blocking defects remain, `verify.py` passed (`exit 0`, `AST_NODES=2254`, `ALL_CHECKS_PASSED`), and all hashes match `TARGET.md:28–29`.)*

---

## 1. File Integrity & SHA-256 Hashes (Audited State)

| File | Lines | SHA-256 | Notes |
| --- | ---: | --- | --- |
| `TARGET.md` | 44 | `1cf73e99ce129d3690b507c80a26f419b9f32bf4551f0edd8f549966682cd9c7` | R3 (`#1720`; R2 `b579a7da...`, R1 `82c7b23c...`) |
| `PROOF.md` | 108 | `61d2ec7f65f4155be52d7331730b906484480ed62ddbf89b21176a343e11b96c` | R3 (`#1720`; R2 `d8d2d38f...`, R1 `4d259e9f...`); matches `TARGET.md:28` |
| `verify.py` | 256 | `88e1a0e7e4d0ec99a9d280a1c1f1f64b0cddddcdf4d0c136580e06637c33e23d` | Unchanged from R2 (`#1710`; R1 `c7660f1e...`); matches `TARGET.md:29` |
| `tools/.arxiv_cache/pdf/0812.3068v1.pdf` | 21 pp. | `8b3c90dd3e7b7b31a85fdd38720a47ae8715fecf2ebf3ffbe4873e4942a9a634` | Rendered primary source |
| Extracted `CoRR.tex` (from `0812.3068v1.src`) | 2,431 | `258cdfaacaa1d3f7600bb332f91e4f22e48a080f353be835f08dfeeded97cd0c` | LaTeX source inspected directly |

*(Existing `notes/` files were hashed without being opened: `notes/check-3.md` `2ed0e7525cc3accc5658030a928cbd5371f1d8eb264a186092842f78c7552e65`, `notes/novelty-g2-watch-3.md` `83b41a99fff05459df488d8fa934197caf8a4354404e862a85a08d19cb6deecb`.)*

---

## 2. Blocking Defects (R3 Status: **None Remaining**)

1. **`B1` — RESOLVED in R2 (`#1710`):** `Example 6.5` $\to$ `Example 6.1` (p. 20), `$\mathfrak{F}^\Delta_{jb}$` $\to$ `$\Phi^\Delta_{\mathit{jb}}$` (and `$\Phi^{\widehat{\Delta}}_{\mathit{jb}}$`), `$\approx^\Delta_b$` $\to$ `$\mathrm{BB}^\Delta$`, and `$\chi_1 \langle a \rangle \chi_2$` $\to$ `$\chi_1 a \chi_2$` (just-before modality `\runtil`, with explicit note on Example 6.1's `$\top \langle a_i \rangle \top \equiv \top a_i \top$` and `CoRR.tex:2151` equal expressiveness with `$\Phi^\Delta_u$`). Verified across full `git diff` and stale grep.

2. **`B2` — RESOLVED in R2 (`#1710`):** Removed `(equivalently on \mathrm{rk}(\theta))` in `PROOF.md` (now strictly structural induction on the well-founded syntax tree, synced in `TARGET.md:23`), and changed `for finite \gamma` $\to$ `for ordinal \gamma \le \alpha (\gamma \neq \infty)` in Lemma 2(3). *(Remaining `"for finite \beta"` in `PROOF.md:97` / `verify.py:127` refers strictly to the finite truncations $\alpha \in \{1..5\}$ and is accurate.)*

3. **`B3` — RESOLVED in R3 (`#1720`):** `PROOF.md:91` now states that for singular uncountable $\kappa$, since $\kappa^+$ is regular we have $\mathrm{rk}(\theta) < \kappa^+$ (and $\mathrm{rk}(\theta)$ can reach or exceed $\kappa$), so per-formula separation uses $\mathcal{L}_{\max(1,\mathrm{rk}(\theta))}$ of cardinality $\le \kappa$, and the single LTS $\mathcal{L}_{\kappa^+}$ separates $\varphi$ from all of $\Phi^\Delta_{\mathit{jb},\kappa}$ simultaneously. Verified directly on `PROOF.md:91` (`ZERO_B3_MATCHES`) and `TARGET.md:28` SHA-256 refreshed.

---

## 3. Verbatim Primary-Source Verification (`arXiv:0812.3068v1`)

Verified directly against `0812.3068v1.html`, `0812.3068v1.pdf` (21 pp.), and extracted `CoRR.tex` (2,431 lines), plus Crossref API (`10.3233/fi-2009-109`):

- **Metadata:** Rob van Glabbeek, Bas Luttik, and Nikola Trčka, *Branching Bisimilarity with Explicit Divergence*, `arXiv:0812.3068v1 [cs.LO]`, submitted `16 Dec 2008` (sole arXiv version; age to Dec 2026: **18.0 yr**). Published in *Fundamenta Informaticae* **93**(4):371–392 (2009), `doi:10.3233/fi-2009-109` (Crossref `refs_by: 54`; VoR PDF not inspected).
- **Verbatim conjecture (`0812.3068v1.pdf` p. 20; `CoRR.tex:2299–2303`):**
  > *"We conjecture that the formula of Example 6.1 is not equivalent to a formula in $\Phi^\Delta_{\mathit{jb}}$, and that, hence, replacing $\Delta$ by $\widehat{\Delta}$ in the modal logic for $\mathrm{BB}^\Delta$ yields a strictly more expressive logic."*
  where Example 6.1 (`CoRR.tex:2272–2285`) gives:
  $$\varphi = \widehat{\Delta}\!\left(\bigvee_{i=0}^\infty \bigl(\neg(\top \langle a_i \rangle \top) \land (\top \langle b_i \rangle \top)\bigr)\right)$$
  with `CoRR.tex:2273` listing $a_1, a_2, a_3, \dots$ and $b_0, b_1, b_2, \dots$ (the source's own minor index typo, already accurately flagged at `PROOF.md:14`).
- **LTS & logic semantics (`CoRR.tex:278–293, 402–438, 491–499, 1844–1863, 2238–2260`):**
  - LTS $(S, \to)$ over action set $A$ containing $\tau$; arbitrary set-sized $S$ and $A$ allowed; $s \xrightarrow{(a)} s'$ means $s \xrightarrow{a} s'$ or ($a = \tau$ and $s = s'$); $\twoheadrightarrow$ is $\xrightarrow{\tau}^*$.
  - $\Phi^\Delta_{\mathit{jb}}$ grammar: $\neg\varphi \mid \bigwedge \Psi \mid \varphi a \psi \mid \Delta\varphi$ (with set-sized $\Psi \subseteq \Phi^\Delta_{\mathit{jb}}$; `CoRR.tex:2376` confirms proper-class conjunctions are disallowed). Exact clauses (i)–(iv) and (iv$'$) for $\widehat{\Delta}$, plus $\Delta\varphi \equiv \top \tau \widehat{\Delta}\varphi$ (`CoRR.tex:2257–2259`).
  - Equivalence (Def. 2.3, `CoRR.tex:491–499`): $\varphi$ and $\psi$ are equivalent iff $s \models \varphi \Leftrightarrow s \models \psi$ for all states $s$ in **all** labelled transition systems (quantifying over all set-sized LTSs, explicitly discussed in the *Comment on Definition 2.3*, p. 21, `CoRR.tex:2352–2377`). **Matches `PROOF.md`'s semantics.**

---

## 4. Step-by-Step Mathematical & Edge-Case Audit

- **Operator rank (`PROOF.md:25–27`):** Well-defined ordinal by recursion on the well-founded syntax tree of $\theta$ (using Replacement in ZFC for $\sup_{\chi \in \Psi} \mathrm{rk}(\chi)$ when $\Psi$ is a set; $\sup \emptyset = 0$). **Sound.**
- **LTS $\mathcal{L}_\alpha$ (`PROOF.md:29–43`):** For any ordinal $\alpha \ge 1$, $S_\alpha$ is a set of cardinality $\max(\aleph_0, |\alpha|)$ (countable for $\alpha < \omega_1$). Note $a_0$ has no outgoing transitions anywhere (matching Figure 11 on p. 20), and at $\beta = 0$ the unique $\tau$-successor of $S_k(0)$ is $u_k$. **Sound.**
- **Lemma 1 (`PROOF.md:47–54`):** $\mathcal{U}_k$ is closed under $\xrightarrow{\tau}$, contains all immediate $\tau$-successors of $S_k(\beta)$ (including $\beta = 0$), and omits $S_k(\beta)$. Conversely, $S_k(\beta) \xrightarrow{\tau} u_k \xrightarrow{\tau} S_{k+1}(\gamma)$ reaches all $S_{k+1}(\gamma)$ (incl. $S_{k+1}(\infty)$), and iterating reaches all of $\mathcal{U}_k$. **Sound.**
- **Lemma 2 (`PROOF.md:56–65`):**
  - On $\mathrm{Reach}_\tau(S_k(\beta))$, reachable visible $a$-actions are $\{a_j : j \ge k + 1\}$ and $b$-actions are $\{b_j : j \ge k\}$; since all $a_j, b_j$ are pairwise distinct visible actions ($\neq \tau$), $S_k(\beta) \models \psi_i \iff i = k$, so $S_k(\beta) \models \psi$.
  - On $\mathrm{Reach}_\tau(u_k) = \mathcal{U}_k$, both sets equal $\{a_j : j \ge k + 1\}$ and $\{b_j : j \ge k + 1\}$, so $u_k \not\models \psi_i$ for all $i \in \omega$, hence $u_k \not\models \psi$.
  - $S_0(\infty) \xrightarrow{\tau} S_1(\infty) \xrightarrow{\tau} \cdots$ witnesses $S_0(\infty) \models \varphi$. For any ordinal $\beta \le \alpha$, any $\psi$-preserving $\tau$-path from $S_0(\beta)$ avoids every $u_m$ and therefore must take $S_r(\beta_r) \xrightarrow{\tau} S_{r+1}(\beta_{r+1})$ with strictly decreasing ordinals $\beta = \beta_0 > \beta_1 > \cdots$, impossible by well-foundedness of $\mathrm{Ord}$. (Fix `"finite \gamma"` wording per `B2`.) **Sound.**
- **Indistinguishability Theorem (`PROOF.md:69–86`):** By transfinite structural induction on $\theta$ (fixing `B2` parenthetical) and symmetry:
  - Case 1 ($\neg\chi$): immediate from IH on $\chi$.
  - Case 2 ($\bigwedge\Psi$): $\mathrm{rk}(\chi) \le \rho$ for all $\chi \in \Psi$, immediate from IH (including $\Psi = \emptyset$).
  - Case 3 ($\Delta\chi$): if $p_0 \in \mathcal{U}_k$, reuse $(p_j)$; if $p_0 = S_k(\beta_1)$, then $p_1 \in \mathcal{U}_k \subseteq \mathrm{Reach}_\tau(S_k(\beta_2))$ by Lemma 1(1)–(2), so the shifted sequence $(p_{j+1})_{j \in \omega}$ witnesses $S_k(\beta_2) \models \Delta\chi$. **Completely airtight** (does not even require $\beta_1, \beta_2 \ge \rho$ or IH).
  - Case 4 (just-before $\chi_1 a \chi_2$): $\rho_0 = \max(\mathrm{rk}(\chi_1), \mathrm{rk}(\chi_2)) < \rho = \rho_0 + 1 \le \alpha$ and $\rho_0 < \beta_2$. Subcase $s'' \in \mathcal{U}_k$ reuses $(s'', s')$. Subcase $s'' = S_k(\beta_1)$ gets $S_k(\beta_2) \models \chi_1$ by IH, then matches $a \neq \tau$ by $D$, reflexive $\tau$ by $S_k(\beta_2)$ (via IH), $u_k$ by $u_k$, and $S_{k+1}(\gamma)$ by $S_{k+1}(\gamma')$ where $\gamma' = \min(\gamma, \rho_0) \le \rho_0 < \min(\alpha, \beta_2)$ (matching directly if $\gamma \le \rho_0$, and via IH at $k + 1$ if $\gamma > \rho_0$, since both $\gamma, \rho_0 \in [\mathrm{rk}(\chi_2), \alpha] \cup \{\infty\}$). **Completely airtight.**
- **Corollary (`PROOF.md:88–91`):**
  - (1) For every set-sized $\theta \in \Phi^\Delta_{\mathit{jb}}$, $\alpha := \max(1, \mathrm{rk}(\theta))$ gives $S_0(\alpha) \models \theta \iff S_0(\infty) \models \theta$ while $S_0(\infty) \models \varphi$ and $S_0(\alpha) \not\models \varphi$.
  - (2) For regular uncountable $\kappa$, structural induction gives $\mathrm{rk}(\theta) < \kappa$ (using regularity at $\bigwedge\Psi$ and limit-ness at $+1$), so $\mathcal{L}_{\max(1, \mathrm{rk}(\theta))}$ has cardinality $< \kappa$ (countable for $\kappa = \aleph_1$), and the single LTS $\mathcal{L}_\kappa$ separates $\varphi$ from all of $\Phi^\Delta_{\mathit{jb}, \kappa}$ simultaneously. For $\kappa = \aleph_0$, $\mathrm{rk}(\theta) < \omega$, separated on countable $\mathcal{L}_\omega$.
  - (3) Via $\Delta\chi \equiv \top \tau \widehat{\Delta}\chi$, $\Phi^\Delta_{\mathit{jb}}$ embeds into $\Phi^{\widehat{\Delta}}_{\mathit{jb}}$, so $\Phi^{\widehat{\Delta}}_{\mathit{jb}}$ is strictly more expressive (and likewise $\Phi^{\widehat{\Delta}}_{\mathit{jb}, \kappa}$ vs. $\Phi^\Delta_{\mathit{jb}, \kappa}$ for every uncountable $\kappa$, including $\kappa = \aleph_1$). **Sound.**

---

## 5. Minor Nits (R3 Status: All Resolved)

*(In R2 `#1710`, verbatim quote `CoRR.tex:2299–2303`, finitary $\kappa = \aleph_0$ caveat, `a_0` / Figure 11 note, `k in 0..4` vs `0..5` clarification, tightened `verify.py` `ast_audit` allowlist/call-blacklist + `(float, complex)`, and `§6. Scope & Non-Claims` were all cleanly added.)*

1. **`TARGET.md:16`, `PROOF.md:5–7` (paraphrase vs. verbatim quote):** Blockquote is a faithful paraphrase rather than verbatim `CoRR.tex:2299–2303` (inlines $\varphi$, swaps `a formula` $\to$ `any formula`, `$\mathrm{BB}^\Delta$` $\to$ `$\approx^\Delta_b$`, plus `B1` items). Quote `CoRR.tex:2299–2303` verbatim alongside p. 20 citation.
2. **`PROOF.md:8, 90` (finitary fragment & singular cardinals):** Note clearly that for $\kappa = \aleph_0$, $\varphi$ itself lies in $\Phi^{\widehat{\Delta}}_{\mathit{jb}, \aleph_1} \setminus \Phi^{\widehat{\Delta}}_{\mathit{jb}, \aleph_0}$ (so the Corollary proves $\varphi$ has no finitary equivalent, not that finitary $\widehat{\Delta}$ is strictly more expressive than finitary $\Delta$). For singular uncountable $\kappa$ (e.g. $\aleph_\omega$), $\mathrm{rk}(\theta) < \kappa^+$ can reach or exceed $\kappa$ (per-formula separation uses $\mathcal{L}_{\max(1,\mathrm{rk}(\theta))}$ of size $\le \kappa$, not $< \kappa$; resolved in R3 via `B3`).
3. **`PROOF.md:14` (Figure 11 / `a_0`):** Worth noting that in $\mathcal{L}_\alpha$ (as in Figure 11, p. 20), $a_0$ has no outgoing transitions anywhere (so even if one replaces $i = 0..\infty$ by $i = 1..\infty$, shifting to $S_1$ yields the same proof).
4. **`PROOF.md:95` & `verify.py:114` (`k <= 5` wording):** The truncated LTS in `verify.py` has $k \in \{0, \dots, 5\}$ and back-and-forth checks cover $k \in \{0, \dots, 5\}$, whereas reachability and $\psi_i$ loops run `range(kmax)` ($k \in \{0, \dots, 4\}$).
5. **`verify.py` AST audit & coverage:** `ast_audit` (L37–58) checks `float` (not `complex`), uses an import blocklist (`BANNED_IMPORTS`) rather than allowlist (actual imports: `ast`, `pathlib`, `sys`), and does not blacklist `ast.Call` builtins (`float`, `pow`, `divmod`, `round`, `eval`, `exec`, `__import__`, `getattr`) — independent scan confirmed none occur. Also `verify.py` does not evaluate `HatDelta(psi)` GFP or nontrivial `Delta` formulas (the truncated LTS has no infinite $\tau$-paths); both are verified in §6.2 below.
6. **No dedicated Non-Claims section in `PROOF.md`:** Consider adding a brief scope/non-claims note (see §7).

---

## 6. Verification Runs

### 6.1 Repository `verify.py` (Verbatim Stdout & Exit Code)

Command:
```sh
.venv/bin/python -B -W error -u targets/glabbeek-luttik-trcka-0812.3068-div-logic/verify.py
```

Exit code: **`0`** (zero warnings, zero stderr)

Verbatim stdout (R2 re-run):
```text
ALL_CHECKS_PASSED AST_NODES=2254 ALPHAS=1..5 KMAX=5 PAIRS_CHECKED=840 TIGHTNESS_RANKS=2..5
```

*(Hand-checked `PAIRS_CHECKED = 6 * 2 * sum_{a=1}^5 C(a+2, 3) = 12 * (1 + 4 + 10 + 20 + 35) = 840`.)*

### 6.2 Independent Clean-Room Sanity Checks

An independent script (`clean_audit_glabbeek.py`, written from scratch in the session scratch directory) verified:
- External AST scan of `verify.py` (251 lines, zero `float`/`complex` constants, zero forbidden builtin calls).
- Lemma 1(1)–(3) and Lemma 2(1)–(2) across $\alpha \in \{1, \dots, 6\}$ for **all** $k \in \{0, \dots, k_{\max}\}$ (including $a_0$ absent everywhere and deadlocked $D$), plus exact greatest-fixed-point evaluation of $\widehat{\Delta}\psi$ (closing $S_{k_{\max}}(\infty)$ with a $\tau$-self-loop) confirming $S_0(\infty) \models \varphi$ and $S_0(\beta) \not\models \varphi$ for all $\beta \le \alpha$.
- Direct evaluation of **400 random $\Phi^\Delta_{\mathit{jb}}$ formulas** (including nested $\neg$, $\bigwedge$, just-before, and exact GFP $\Delta$, with **34** nontrivial $\Delta$ formulas) on a divergence-closed truncation of $\mathcal{L}_4$ (attaching a fresh $\tau$-cycle $Z$ to $u_{k_{\max}}$ preserving Lemma 1 at all $k$), confirming $S_k(\beta_1) \models \theta \iff S_k(\beta_2) \models \theta$ for all $\beta_1, \beta_2 \in [\mathrm{rk}(\theta), 4] \cup \{\infty\}$.
- Case 4 witness choice $\gamma' = \min(\gamma, \rho_0)$ on ordinal pairs $(a, b)$ representing $\omega \cdot a + b$ up to $\omega \cdot 2 + 3$ (exercising limit ordinals $\omega$ and $\omega \cdot 2$).

Verbatim stdout (exit code `0`):
```text
EXTERNAL_AST_OK lines=251
LEMMA1_2_PHI_GFP_OK alphas=1..6
RANDOM_FORMULAS_OK count=400 delta_nontrivial=34
LIMIT_ORDINAL_WITNESS_OK
CLEAN_AUDIT_GLABBEEK_ALL_PASSED
```

---

## 7. Non-Claims & Scope Boundaries

- **Infinitely branching LTSs & infinite alphabet:** Each $\mathcal{L}_\alpha$ is infinitely branching with infinitely many visible actions $\{a_j, b_j\}$ (required by Example 6.1 itself). Separation on finitely branching / image-finite LTSs or finite action alphabets is **not** claimed.
- **No single countable LTS for $\Phi^\Delta_{\mathit{jb}, \aleph_1}$:** As noted in `0812.3068v1` p. 21, every fixed countable LTS makes $\Phi^\Delta_{\mathit{jb}, \aleph_1}$ and $\Phi^{\widehat{\Delta}}_{\mathit{jb}, \aleph_1}$ equally expressive; separation uses a *per-formula* countable LTS $\mathcal{L}_{\max(1, \mathrm{rk}(\theta))}$ (or the single uncountable LTS $\mathcal{L}_{\omega_1}$).
- **Finitary fragment ($\kappa = \aleph_0$):** Strict expressiveness of $\Phi^{\widehat{\Delta}}_{\mathit{jb}, \aleph_0}$ over $\Phi^\Delta_{\mathit{jb}, \aleph_0}$ is **not** claimed ($\varphi \notin \Phi^{\widehat{\Delta}}_{\mathit{jb}, \aleph_0}$).
- **Set-theoretic foundation:** Works in standard ZFC (using Replacement for $\sup_{\chi \in \Psi} \mathrm{rk}(\chi)$ and cardinal arithmetic for $|S_\alpha|$).
- **Journal VoR & novelty scope:** Only `arXiv:0812.3068v1` (PDF + `CoRR.tex`) was verified verbatim; the *Fundamenta Informaticae* **93**(4):371–392 (2009) VoR PDF was not inspected (Crossref metadata checked: `refs_by: 54`). This audit ran only a bounded novelty spot-check (`tools/novelty_grep.py`, `tools/isitsolved_watch.py`, and targeted web searches, finding no prior resolution and noting no `CONTESTED.md`); exhaustive Gate 2/3 clearance across the ~54–61 citers (e.g., Geuvers–Groote `2210.07380`, `2309.07308`, `2403.00491`, and *Fund. Inform.* 2009 VoR) rests with the dedicated watchers.
- **No modifications / not Lean-checked / no publication:** `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/` were not modified; not formalized in Lean; nothing was published.
