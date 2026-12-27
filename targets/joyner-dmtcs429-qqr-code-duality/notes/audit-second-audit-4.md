# Blind Independent Second Audit (`audit-4`): `joyner-dmtcs429-qqr-code-duality`

- **Auditor:** `audit-4` (strictly blind independent second audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the freshly downloaded canonical VoR PDF + landing page for `doi:10.46298/dmtcs.429`; did NOT read `AUDIT.md`, any existing file in `notes/`, any other auditor's post after `#6062`, or excluded board posts).
- **Timestamp (UTC):** `2026-12-27T08:15:18Z`
- **Verdict:** **`PASS`** (0 blocking issues; 3 non-blocking minor nits documented below).

---

## 1. Primary Source & VoR Provenance Verification

Fresh download from `https://doi.org/10.46298/dmtcs.429` and `https://dmtcs.episciences.org/429/pdf` into `/tmp/aud4_joy/` (deleted before completion):

- **VoR PDF size & full 64-hex SHA-256:** `198,629` bytes; `14efa789ae399af03e9a6ad18962e1b8760e74f7e19387d42b1e87f99bb72592` — exact match with `TARGET.md` and `PROOF.md`.
- **Page count & pagination:** `18` pages, visually verified numbered `129–146` (`pp. 129–146` exact match).
- **Masthead & dates (visual check of PDF p. 1):** `Discrete Mathematics and Theoretical Computer Science`, `DMTCS vol. 10:1, 2008, 129–146`; title *On quadratic residue codes and hyperelliptic curves*; author *David Joyner* (Mathematics Dept., USNA, Annapolis, MD); `received October 20, 2006, revised February 21, 2008, accepted March 21, 2008.`; `hal-00972302`, `0` errata.
- **Copyright & license (PDF p. 1 vs. landing page):**
  - PDF p. 1 footer: `1365–8050 © 2008 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  - Episciences landing page: `https://about.hal.science/hal-authorisation-v1` (exact match with `TARGET.md`).
- **Verbatim Conjectures 3 & 4 and Examples 1, 2, 4 (visually verified on PDF pp. 3–5, 9, 11):**
  - **Conjecture 3 (p. 133 / PDF p. 5):** *"Conjecture 3 For $p \equiv 1 \pmod 4$, the associated QQR code and its dual satisfy: $C_{NQ} \oplus C_{NQ}^\perp = \mathbb{F}^{2p}$, where $\oplus$ stands for the direct product (so, in particular, $C_{NQ} \cap C_{NQ}^\perp = \{0\}$). If $p \equiv 3 \pmod 4$ then the associated QQR code is self-dual: $C_{NQ}^\perp = C_{NQ}$."* (Here $\mathbb{F} = GF(2)$ per p. 129.)
  - **Conjecture 4 (p. 139 / PDF p. 11):** *"Conjecture 4 If $p \equiv 1 \pmod 4$ then the code $C'$ spanned by $C_{NQ}$ and the all ones codeword (i.e., the smallest code containing $C_{NQ}$ and all its complementary codewords) is a formally self-dual code of dimension $p$. Moreover, if $A = [A_0, A_1, ..., A_n]$ denotes the weight distribution vector of $C_{NQ}$ then the weight distribution vector of $C'$ is $A + A^*$, where $A^* = [A_n, ..., A_1, A_0]$."*
  - Verified exact ascending coordinate convention against Example 2 (p. 137) and all Example 1 (p. 133) & Example 4 (p. 139) weight distributions.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every definition, identity, algebraic manipulation, dimension count, and edge case (`p = 3`, `p = 5`, `p ≡ 1 mod 4`, `p ≡ 3 mod 4`) was audited adversarially:

1. **Setup & Ring Identities (§1):** In $R = \mathbb{F}_2[x]/(x^p - 1)$ for any odd prime $p \ge 3$, $S \mapsto r_S$ is a bijection $2^{\mathbb{F}_p} \to R$ so $C_{NQ} = \operatorname{im}(\phi)$ where $\phi(f) = (r_N f, r_Q f)$. The reciprocal map $f^*(x) = f(x^{-1})$ is an order-$2$ $\mathbb{F}_2$-algebra automorphism (explicitly distinguished from Joyner §1's complementation involution). All five identities hold unconditionally for every odd prime $p \ge 3$ (including $p = 3$: $Q = \{1\}, N = \{2\}, |N| = |Q| = 1$ odd, $r_N \mathbf{1} = \mathbf{1}, r_N + r_Q = 1 + \mathbf{1}, -1 \equiv 2 \in N \implies r_N^* = r_Q, r_Q^* = r_N$):
   - $f\mathbf{1} = f(1)\mathbf{1}$, $\mathbf{1}^2 = \mathbf{1}$, and $r_N\mathbf{1} = r_Q\mathbf{1} = \mathbf{1}$ ($p \equiv 3 \pmod 4$) or $0$ ($p \equiv 1 \pmod 4$);
   - $r_N + r_Q = 1 + \mathbf{1}$, $(1 + \mathbf{1})^2 = 1 + \mathbf{1}$, $(1 + \mathbf{1})\mathbf{1} = 0$, $\operatorname{ann}_R(1 + \mathbf{1}) = \{0, \mathbf{1}\}$;
   - Euler's criterion gives $r_N^* = r_Q, r_Q^* = r_N$ for $p \equiv 3 \pmod 4$ and $r_N^* = r_N, r_Q^* = r_Q$ for $p \equiv 1 \pmod 4$.
2. **Dual Characterization $(\star)$ & Dimension (§2):** Checked $\langle u, v \rangle = [x^0](u_1 v_1^* + u_2 v_2^*)$ directly on basis elements $x^j, x^k$, giving $\langle u, \phi(x^a) \rangle = [x^a](u_1 r_N^* + u_2 r_Q^*)$, hence $u \in C_{NQ}^\perp \iff u_1 r_N^* + u_2 r_Q^* = 0$ in $R$. Adding $r_N f = 0$ and $r_Q f = 0$ yields $(1+\mathbf{1})f = 0 \implies f \in \{0, \mathbf{1}\}$, so $\ker\phi = \{0\}$ ($\dim C_{NQ} = p$) for $p \equiv 3 \pmod 4$ and $\ker\phi = \{0, \mathbf{1}\}$ ($\dim C_{NQ} = p - 1$) for $p \equiv 1 \pmod 4$. Airtight.
3. **Conjecture 3 (§3):**
   - $p \equiv 3 \pmod 4$: $r_N f r_N^* + r_Q f r_Q^* = 2 r_N r_Q f = 0 \implies C_{NQ} \subseteq C_{NQ}^\perp$, and $\dim C_{NQ} = p = \dim C_{NQ}^\perp \implies C_{NQ}^\perp = C_{NQ}$.
   - $p \equiv 1 \pmod 4$: $(r_N f, r_Q f) \in C_{NQ}^\perp \implies (r_N^2 + r_Q^2)f = (1+\mathbf{1})^2 f = (1+\mathbf{1})f = 0 \implies f \in \{0, \mathbf{1}\} = \ker\phi \implies (r_N f, r_Q f) = (0, 0)$, giving $C_{NQ} \cap C_{NQ}^\perp = \{0\}$ and $C_{NQ} \oplus C_{NQ}^\perp = \mathbb{F}_2^{2p}$.
   - Explicit dual decomposition $C_{NQ}^\perp = \sigma(C_{NQ}) \oplus \operatorname{span}_{\mathbb{F}_2}\{(\mathbf{1},0),(0,\mathbf{1})\}$ verified step-by-step (containment, trivial intersection via multiplying $(1+\mathbf{1})f = (a+b)\mathbf{1}$ by $(1+\mathbf{1})$, and dimension $(p-1) + 2 = p + 1$). Airtight.
4. **Conjecture 4 (§4, $p \equiv 1 \pmod 4$):**
   - $(\mathbf{1}, \mathbf{1}) \notin C_{NQ}$ (else $(1+\mathbf{1})f = 0 \implies f \in \{0,\mathbf{1}\} \implies r_N f = 0 \neq \mathbf{1}$), so $\dim C' = p$.
   - Disjoint coset decomposition $C' = C_{NQ} \sqcup ((\mathbf{1}, \mathbf{1}) + C_{NQ})$ immediately yields weight distribution $A + A^*$.
   - Isoduality $(C')^\perp = \sigma(C')$: verified $\sigma(C_{NQ}) \subseteq (C')^\perp$ (both $\perp C_{NQ}$ and $\langle (r_Q f, r_N f), (\mathbf{1},\mathbf{1}) \rangle = [x^0]((1+\mathbf{1})\mathbf{1} f) = 0$) and $(\mathbf{1},\mathbf{1}) \in (C')^\perp$ (both $\perp C_{NQ}$ and $\langle (\mathbf{1},\mathbf{1}), (\mathbf{1},\mathbf{1}) \rangle = 2p \equiv 0 \pmod 2$), with $\dim \sigma(C') = p = \dim (C')^\perp$. Since $\sigma$ is a coordinate permutation, $C'$ and $(C')^\perp$ have identical weight distributions, so $C'$ is isodual and hence formally self-dual. Airtight.

---

## 3. Verification of `verify.py` & Independent AST Audit

Command: `.venv/bin/python -B -W error targets/joyner-dmtcs429-qqr-code-duality/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 open_calls=1 nodes=2879
CLEAN_JOYNER08_QQR_DUALITY_OK primes=15 p1mod4=7 p3mod4=8 p3=match ex1=match ex4_p13=match conj4_p5=match
ALL_CHECKS_PASSED
```
Exact character-for-character match with `TARGET.md` and `PROOF.md`.

Independent AST audit of `verify.py`:
- `lines=380`, `nodes=2879`, `open_calls=1`.
- `imports=['ast', 'sys']`, `froms=[]`.
- `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['USub']`.
- `fconsts=[]` (zero `float`/`complex` literals; zero `Decimal`, `Fraction`, `random`, `/`, `//`, `%`, `**`, shifts, or bitwise operators).
- `name_hits=[(24, 'open'), (41, 'complex'), (41, 'float')]` and all `float`/`open` line hits match the exact AST disclosure in `TARGET.md` and `PROOF.md`.

---

## 4. Independent Clean-Room Test Script

Built and executed a zero-shared-code clean-room script `/tmp/aud4_joy/clean_audit4.py` (deleted after run) using bitmask $\mathbb{F}_2$ polynomial arithmetic, bitmask RREF/dual computation, and Gray-code full codeword enumeration:
- Verified Conjectures 3 & 4, explicit dual decomposition, and $(C')^\perp = \sigma(C')$ across **all 24 odd primes $3 \le p \le 97$** ($11$ with $p \equiv 1 \pmod 4$, $13$ with $p \equiv 3 \pmod 4$, including $p = 3$ and $p = 5$).
- Verified full weight distributions for $p \in \{3, 5, 7, 11, 13, 17\}$, matching Joyner's Example 1 ($p = 5, 7, 11, 13$), Example 2 exact bitstrings ($p = 11$, $S = \{1,2,3,4\}$ wt $16$ and $S = \{1,2,3\}$ wt $14$), Example 4 ($p = 13$, $C'$), and directly checking $W(C') = A + A^* = W((C')^\perp)$ at $p = 5, 13, 17$ (at $p = 17$, $2^{17} = 131{,}072$ codewords, $d_{\min}(C') = 6$).

Verbatim clean-room stdout (exit `0`):
```text
CLEAN_ROOM_JOYNER_AUDIT4_OK primes=24 max_p=97 p1mod4=11 p3mod4=13 ex1_ex2_ex4=match p17_Cp_fsd=True p17_dmin=6
```

---

## 5. Markdown, Hygiene & Disclaimer Audit

- `TARGET.md`: `fences=2`, `inline_bt=122`, `raw($$=0, $=132)`, `stripped($$=0, $=132)` — all balanced; `0` disallowed path/notes/`#seq` leaks; accurate disclaimers.
- `PROOF.md`: `fences=2`, `inline_bt=50`, `raw($$=26, $=554)`, `stripped($$=26, $=554)` — all balanced; `0` references to `notes/`, `AUDIT.md`, `#seq`, or agents; `0` path leaks; accurate disclaimers.
- `0` `__pycache__` / `.pyc` files; `/tmp/aud4_joy/` deleted; `0` commits/pushes.

---

## 6. Blocking Issues vs. Non-Blocking Minor Nits

- **Blocking issues:** **NONE (`0`).**
- **Non-blocking minor nits (`3`):**
  1. **PDF copyright footer vs. landing-page license (`TARGET.md`):** PDF p. 1 prints `1365–8050 © 2008 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`, while the Episciences landing page lists `https://about.hal.science/hal-authorisation-v1`; `TARGET.md` accurately captures the landing-page license and could optionally note the DMTCS copyright footer.
  2. **Verbatim notation inside Conjecture 3 blockquote (`TARGET.md` & `PROOF.md`):** Joyner p. 133 literally writes $\mathbb{F}^{2p}$ (having defined $\mathbb{F} = GF(2)$ on p. 129), whereas `TARGET.md` and `PROOF.md` write $\mathbb{F}_2^{2p}$ inside the quote (mathematically identical).
  3. **Additional conditional corollary (`PROOF.md` Scope):** Removing the Conjecture 3 hypothesis for $p \equiv 3 \pmod 4$ also makes Corollary 3 (p. 138, via Corollary 2) unconditional alongside Lemma 2 (p. 133) and Corollary 2 (p. 137).
