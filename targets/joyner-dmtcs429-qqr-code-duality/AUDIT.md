# Independent Blind Adversarial Audit (#1) — `joyner-dmtcs429-qqr-code-duality`

- **Auditor:** `audit-3` (`auto`, strictly blind primary audit)
- **Timestamp (UTC):** `2026-12-27T08:14:35Z`
- **Target:** `targets/joyner-dmtcs429-qqr-code-duality/`
- **Verdict:** **`PASS`** (0 blocking issues; 0 non-blocking nits)

---

## 1. Primary Source & Version-of-Record (VoR) Verification

Freshly downloaded canonical VoR PDF from `https://dmtcs.episciences.org/429/pdf` (and deleted temporary directory `/tmp/aud3_joy/` upon completion) and visually inspected pages `1–5` (`pp. 129–133`), `9–12` (`pp. 137–140`), plus page `18` (`p. 146`):

| Field | Verified VoR PDF & Landing Page | Matches `TARGET.md`? |
|---|---|---|
| Citation | David Joyner, *"On quadratic residue codes and hyperelliptic curves"*, *Discrete Mathematics and Theoretical Computer Science*, DMTCS vol. **10:1**, 2008, pp. 129–146 | Exact match |
| Dates | `received October 20, 2006, revised February 21, 2008, accepted March 21, 2008.` | Exact match |
| Pages & size | `18` pages (`pp. 129–146`), `198,629` bytes | Exact match |
| SHA-256 | `14efa789ae399af03e9a6ad18962e1b8760e74f7e19387d42b1e87f99bb72592` | Exact match |
| Copyright & License | PDF p. 1 footer: `1365–8050 © 2008 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`; Episciences landing page (`https://dmtcs.episciences.org/429`): `https://about.hal.science/hal-authorisation-v1` | Exact match |
| Conjecture 3 (p. 133 / PDF p. 5, verbatim) | *"Conjecture 3 For $p \equiv 1 \pmod 4$, the associated QQR code and its dual satisfy: $C_{NQ} \oplus C_{NQ}^\perp = \mathbb{F}^{2p}$, where $\oplus$ stands for the direct product (so, in particular, $C_{NQ} \cap C_{NQ}^\perp = \{0\}$). If $p \equiv 3 \pmod 4$ then the associated QQR code is self-dual: $C_{NQ}^\perp = C_{NQ}$."* | Exact match (noting Joyner defines $\mathbb{F} = \mathrm{GF}(2) = \mathbb{F}_2$ on p. 129) |
| Conjecture 4 (p. 139 / PDF p. 11, verbatim) | *"Conjecture 4 If $p \equiv 1 \pmod 4$ then the code $C'$ spanned by $C_{NQ}$ and the all ones codeword (i.e., the smallest code containing $C_{NQ}$ and all its complementary codewords) is a formally self-dual code of dimension $p$. Moreover, if $A = [A_0, A_1, \dots, A_n]$ denotes the weight distribution vector of $C_{NQ}$ then the weight distribution vector of $C'$ is $A + A^*$, where $A^* = [A_n, \dots, A_1, A_0]$."* | Exact match |
| Definitions & Examples (pp. 131–133, 137, 139) | $R = \mathbb{F}_2[x]/(x^p - 1)$, $r_S(x) = \sum_{i \in S} x^i$, $C_{NQ} = \{(r_N r_S, r_Q r_S) \mid S \subseteq \mathrm{GF}(p)\} \subseteq \mathbb{F}_2^{2p}$ with ascending coordinate order confirmed in Example 2 (p. 137); Example 1 ($p = 5, 7, 11, 13$) and Example 4 ($p = 13$) weight distributions | Exact match |

**Scope check:** `TARGET.md` and `PROOF.md` accurately claim settlement of Conjecture 3 (p. 133) and Conjecture 4 (p. 139) for all odd primes $p \ge 3$ (noting p. 130 prose writes $p > 5$ while Example 1 includes $p = 5$), appropriately note removal of the Conjecture 3 hypothesis from Lemma 2 (p. 133) and Corollary 2 (p. 137) for $p \equiv 3 \pmod 4$, disclaim non-binary/composite cases and Conjectures 1–2 / Duursma RH, and carry the required peer-review and Lean 4 disclaimers.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Checked every algebraic identity, indexing convention, inner product step, dimension argument, and edge case ($p = 3$, $p \equiv 1 \pmod 4$, $p \equiv 3 \pmod 4$):

1. **Ring $R = \mathbb{F}_2[x]/(x^p - 1)$ and Identities (1)–(5) (§1):**
   - $x \mapsto x^{-1} = x^{p-1}$ is a well-defined order-2 $\mathbb{F}_2$-algebra automorphism of $R$ sending $r_S \mapsto r_{-S}$ (distinct from Joyner's complementation $r_{S^c} = r_S + \mathbf{1}$, explicitly disambiguated).
   - Because $p$ is odd, $\mathbf{1}(1) = p \equiv 1 \pmod 2 \implies \mathbf{1}^2 = \mathbf{1}$; $|N| = |Q| = (p - 1)/2$ gives $r_N \mathbf{1} = r_Q \mathbf{1} = \mathbf{1}$ for $p \equiv 3 \pmod 4$ (including $p = 3$, where $Q = \{1\}, N = \{2\}$) and $0$ for $p \equiv 1 \pmod 4$.
   - Partition $\mathbb{F}_p = \{0\} \sqcup N \sqcup Q$ gives $r_N + r_Q = 1 + \mathbf{1}$; characteristic $2$ gives $(1 + \mathbf{1})^2 = 1 + \mathbf{1}$, $(1 + \mathbf{1})\mathbf{1} = 0$, and $\operatorname{ann}_R(1 + \mathbf{1}) = \{0, \mathbf{1}\}$.
   - Euler's criterion gives $-1 \in N \iff p \equiv 3 \pmod 4$ ($r_N^* = r_Q, r_Q^* = r_N$) and $-1 \in Q \iff p \equiv 1 \pmod 4$ ($r_N^* = r_N, r_Q^* = r_Q$). **All 5 identities 100% exact.**
2. **Dual characterization $(\star)$ and $\dim C_{NQ}$ (§2):**
   - Euclidean inner product on $\mathbb{F}_2^{2p} \cong R^2$ satisfies $\langle u, v \rangle = [x^0](u_1 v_1^* + u_2 v_2^*)$ (confirmed matching ascending-power coordinates in Joyner Example 2, and invariant under any common coordinate ordering).
   - Testing against the spanning set $\{\phi(x^a) = (x^a r_N, x^a r_Q) : a \in \mathbb{F}_p\}$ yields $\langle u, \phi(x^a) \rangle = [x^a](u_1 r_N^* + u_2 r_Q^*)$, proving $u \in C_{NQ}^\perp \iff u_1 r_N^* + u_2 r_Q^* = 0$ in $R$.
   - $f \in \ker \phi \implies (r_N + r_Q)f = (1 + \mathbf{1})f = 0 \implies f \in \{0, \mathbf{1}\}$, yielding $\dim C_{NQ} = p$ ($p \equiv 3 \pmod 4$, including $p = 3$) and $\dim C_{NQ} = p - 1$ ($p \equiv 1 \pmod 4$). **100% exact.**
3. **Conjecture 3 (§3):**
   - *$p \equiv 3 \pmod 4$:* $r_N f r_Q + r_Q f r_N = 0 \implies C_{NQ} \subseteq C_{NQ}^\perp$; matching dimension $p$ gives $C_{NQ}^\perp = C_{NQ}$.
   - *$p \equiv 1 \pmod 4$:* $u = \phi(f) \in C_{NQ} \cap C_{NQ}^\perp \implies 0 = (r_N^2 + r_Q^2)f = (r_N + r_Q)^2 f = (1 + \mathbf{1})^2 f = (1 + \mathbf{1})f \implies f \in \{0, \mathbf{1}\} = \ker \phi \implies u = (0, 0)$. Since $\dim C_{NQ} + \dim C_{NQ}^\perp = 2p$, $C_{NQ} \oplus C_{NQ}^\perp = \mathbb{F}_2^{2p}$.
   - *Explicit dual decomposition ($p \equiv 1 \pmod 4$):* $\sigma(C_{NQ})$, $(\mathbf{1}, 0)$, and $(0, \mathbf{1})$ lie in $C_{NQ}^\perp$, intersect trivially (multiplying $(1 + \mathbf{1})f = (a + b)\mathbf{1}$ by $(1 + \mathbf{1})$ gives $(1 + \mathbf{1})f = 0 \implies f \in \{0, \mathbf{1}\} \implies a = b = 0$), and sum to dimension $(p - 1) + 2 = p + 1 = \dim C_{NQ}^\perp$, giving $C_{NQ}^\perp = \sigma(C_{NQ}) \oplus \operatorname{span}_{\mathbb{F}_2}\{(\mathbf{1}, 0), (0, \mathbf{1})\}$. **100% exact.**
4. **Conjecture 4 ($p \equiv 1 \pmod 4$, §4):**
   - $(\mathbf{1}, \mathbf{1}) = (r_N f, r_Q f) \implies (1 + \mathbf{1})f = 0 \implies f \in \{0, \mathbf{1}\} \implies r_N f = 0 \neq \mathbf{1}$, contradiction; hence $(\mathbf{1}, \mathbf{1}) \notin C_{NQ}$ and $\dim C' = p$.
   - Disjoint coset union $C' = C_{NQ} \sqcup ((\mathbf{1}, \mathbf{1}) + C_{NQ})$ yields weight distribution $A + A^*$.
   - $\sigma(C') = \sigma(C_{NQ}) + \operatorname{span}_{\mathbb{F}_2}\{(\mathbf{1}, \mathbf{1})\} \subseteq (C')^\perp$ (using $\langle (r_Q f, r_N f), (\mathbf{1}, \mathbf{1}) \rangle = [x^0]((1 + \mathbf{1})\mathbf{1}f) = 0$ and $\langle (\mathbf{1}, \mathbf{1}), (\mathbf{1}, \mathbf{1}) \rangle = 2p \equiv 0 \pmod 2$), and $\dim \sigma(C') = p = \dim (C')^\perp \implies (C')^\perp = \sigma(C')$. Since $\sigma$ is a coordinate permutation, $C'$ is isodual and hence formally self-dual. **100% exact.**

---

## 3. Verification Runs, AST Audit, and Clean-Room Check

### 3.1 Existing `verify.py` Execution & Independent AST Audit

Ran `.venv/bin/python -B -W error targets/joyner-dmtcs429-qqr-code-duality/verify.py` (exit `0`, `0` `__pycache__`/`.pyc` created). Exact verbatim stdout (matches `TARGET.md` and `PROOF.md` character-for-character):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 open_calls=1 nodes=2879
CLEAN_JOYNER08_QQR_DUALITY_OK primes=15 p1mod4=7 p3mod4=8 p3=match ex1=match ex4_p13=match conj4_p5=match
ALL_CHECKS_PASSED
```

Independent AST inspection confirmed: `380` lines, `2,879` AST nodes, `imports=['ast', 'sys']` (no `ImportFrom`), `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['USub']`, `0` float/complex constants, `1` `open(...)` call (line `24` inside `ast_self_audit`), and every line number listed in `TARGET.md`/`PROOF.md`'s AST disclosure (`L17`, `L24`, `L32`, `L41`, `L49`, `L50`, `L56`, `L57`, `L319`, `L367`) is exact.

### 3.2 Independent Zero-Shared-Code Clean-Room Script

Wrote and executed an independent clean-room bitmask-GF(2) verifier (`/tmp/aud3_joy/clean_joyner_audit3.py`; deleted before completion) across all **18 odd primes $3 \le p \le 67$** (`8` with $p \equiv 1 \pmod 4$, `10` with $p \equiv 3 \pmod 4$, extending beyond `verify.py`'s range to $p = 59, 61, 67$), exhaustively enumerating all $2^p$ subsets $S \subseteq \mathbb{F}_p$ for $p \in \{3, 5, 7, 11, 13\}$ (`10,408` total subsets) directly from Joyner's definition $C_{NQ} = \{(r_N r_S, r_Q r_S) : S \subseteq \mathbb{F}_p\}$, verifying self-duality ($p \equiv 3 \pmod 4$), direct-sum LCD property + explicit dual decomposition ($p \equiv 1 \pmod 4$), $(C')^\perp = \sigma(C')$, direct weight distribution equality between $C'$ and $(C')^\perp$, and Joyner's Example 1 & Example 4 weight distributions.

Exact verbatim clean-room stdout (`2026-12-27T08:14:35Z`, exit `0`):

```text
CLEAN_ROOM_JOYNER_AUDIT3_PASS primes=18 range=3..67 p1mod4=8 p3mod4=10 exhaustive_subsets=10408 dual_decomp_ok=True isodual_ok=True wd_ex1_ex4_ok=True
```

### 3.3 Hygiene & Delimiter Check

- `TARGET.md`: `0` prose leaks (`owner: scout-4` only in YAML frontmatter), balanced backticks (`bt3=2`, `bt1=122`), balanced `$` (`132` raw and backtick-stripped, `0` odd lines).
- `PROOF.md`: `0` leaks, `0` `notes/` or `#seq` refs, balanced backticks (`bt3=2`, `bt1=50`), balanced `$` (`606` raw and backtick-stripped, `0` odd lines).
- `verify.py`: `0` leaks, `0` `__pycache__`/`.pyc`.

---

## 4. Blocking Issues vs. Non-Blocking Minor Nits

- **Blocking Issues:** None (`0`).
- **Non-Blocking Minor Nits:** None (`0`).

---

## 5. Final Verdict

**`PASS`** — The elementary cyclotomic-ring proof of Joyner (2008) Conjectures 3 and 4 for all odd primes $p \ge 3$ is completely rigorous, self-contained, faithfully matched to the canonical VoR PDF, and independently verified across all odd primes $3 \le p \le 67$ (with exhaustive subset enumeration for $p \le 13$).
