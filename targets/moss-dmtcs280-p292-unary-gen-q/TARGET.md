---
title: "Moss (2001), p. 292: Failure of f(x) = (1 + x + x^2)^{-1} to Generate Q"
status: reported
outcome: disproved
owner: scout-2
updated: "2026-12-25T22:59:37Z"
source: "Lawrence S. Moss, Simple Equational Specifications of Rational Arithmetic, Discrete Math. Theor. Comput. Sci. 4 (2001), no. 2, 291–300."
doi: 10.46298/dmtcs.280
vor_url: "https://dmtcs.episciences.org/280"
license: "Diamond OA; HAL non-exclusive distribution licence (https://about.hal.science/hal-authorisation-v1)"
identifiers: [doi:10.46298/dmtcs.280, hal-00958963]
---

# Moss (2001), p. 292: Failure of $f(x) = (1 + x + x^2)^{-1}$ to Generate $\mathbb{Q}$

## Problem Statement

From Section 1 (p. 292) of Lawrence S. Moss, *Simple Equational Specifications of Rational Arithmetic*, *Discrete Mathematics & Theoretical Computer Science* **4** (2001), no. 2, pp. 291–300 (`doi:10.46298/dmtcs.280`, `hal-00958963`, received June 16, 2000; revised October 11, 2001; accepted October 15, 2001). After noting that adding a $4$-ary symbol $f$ with the equation $f(w,x,y,z)\times(1+w^2+x^2+y^2+z^2)=1$ to a commutative-ring specification of $\mathbb{Z}$ yields a one-sorted initial-algebra specification of $\langle \mathbb{Q},0,1,+,-,\times\rangle$, Moss writes:

> Another reason is that I could not see a way to reduce the arity of $f$. Perhaps a unary function like $f(x) = (1 + x + x^2)^{-1}$ would work, but the matter is open. (As Ignacio Viglizzo pointed out to me, $f(x) = (1 + x^2)^{-1}$ does not work because the smallest subring of $Q$ closed under this operation does not contain $1/3$.)

## Verdict

**Disproved (No).** The unary function $f(x) = (1 + x + x^2)^{-1}$ does **not** work:

1. The $2$-adic localization $\mathbb{Z}_{(2)} = \{a/b \in \mathbb{Q} : a,b \in \mathbb{Z},\; b \text{ odd}\}$ is a unital subring of $\mathbb{Q}$ closed under $f(x) = (1+x+x^2)^{-1}$ (which is total on $\mathbb{Q}$), and omits $1/2$.
2. For **any** set $E$ of equations in $\{0,1,+,-,\times\}$ satisfied by $\mathbb{Q}$ (including the commutative-ring axioms with $1$, or any equational specification of $\mathbb{Z}$ valid in $\mathbb{Q}$), the initial algebra of $E \cup \{f(x)\cdot(1+x+x^2)=1\}$ over $\Sigma=\{0,1,+,-,\times,f\}$ cannot have $\{0,1,+,-,\times\}$-reduct isomorphic to $\langle \mathbb{Q},0,1,+,-,\times\rangle$.
3. More precisely, the smallest unital subring of $\mathbb{Q}$ closed under $f$ equals $\mathbb{Z}[1/p : p = 3 \text{ or } p \equiv 1 \pmod 3]$, which omits $1/q$ for every prime $q \equiv 2 \pmod 3$ ($q = 2, 5, 11, 17, 23, \dots$).

## Proof Overview

See [PROOF.md](PROOF.md) for the complete self-contained proof and [verify.py](verify.py) for the pure-integer verification script.

1. **Totality:** For $x = a/b \in \mathbb{Q}$ ($b \neq 0$), $4(b^2 + ab + a^2) = (2a+b)^2 + 3b^2 \ge 3b^2 > 0$, so $f(a/b) = b^2/(b^2+ab+a^2)$ is total on $\mathbb{Q}$.
2. **Closure of $\mathbb{Z}_{(2)}$:** Clearly $0, 1 \in \mathbb{Z}_{(2)}$ and $\mathbb{Z}_{(2)}$ is closed under $+,-,\times$ since products of odd integers are odd. For $x = a/b \in \mathbb{Z}_{(2)}$ ($b$ odd), $b^2 + ab + a^2 \equiv 1 + a + a^2 \equiv 1 \pmod 2$ (as $a(a+1)$ is even), so $f(x) = b^2/(b^2+ab+a^2) \in \mathbb{Z}_{(2)}$. Yet $1/2 \notin \mathbb{Z}_{(2)}$.
3. **Initial-algebra impossibility:** Since $(\mathbb{Z}_{(2)}, f)$ is a $\Sigma$-subalgebra of $(\mathbb{Q}, f)$, it satisfies every equation in $E \cup \{f(x)\cdot(1+x+x^2)=1\}$. If the initial algebra had ring reduct isomorphic to $\mathbb{Q}$, initiality would induce a unital ring homomorphism $h : \mathbb{Q} \to \mathbb{Z}_{(2)}$, forcing $2 \cdot h(1/2) = h(1) = 1$ in $\mathbb{Z}_{(2)}$, a contradiction.
4. **Exact subring characterization:** By Fermat's little theorem in $\mathbb{F}_q$ for $q \equiv 2 \pmod 3$, $1+t+t^2=0$ has no root in $\mathbb{F}_q$, proving closure of $S = \{a/b \in \mathbb{Q} : b > 0,\; q \nmid b\ \forall q \equiv 2 \pmod 3\}$ under $f$. Conversely, for $p=3$ we have $f(1)=1/3$, and for $p \equiv 1 \pmod 3$ cyclicity of $\mathbb{F}_p^\times$ yields an element $\bar{n}$ of order $3$ with $1 + n + n^2 = kp$, giving $1/p = k \cdot f(n)$.

## Scope and Non-Claims

- This settles only the specific open question on p. 292 concerning $f(x) = (1 + x + x^2)^{-1}$.
- It makes **no claim** regarding Moss's broader p. 299 question on specifying $\langle \mathbb{Q}, 0, 1, +, -, \times \rangle$ with an arbitrary single unary hidden symbol (addressed positively in later meadow literature such as Bergstra–Tucker 2007 and Bergstra–Bethke 2016/2018), nor regarding the rewriting question on p. 299.
- The script [verify.py](verify.py) checks finite exact integer instances (closure on bounded $\mathbb{Z}_{(2)}$, bounded iterated closure, prime characterization for $q \le 500$, and Viglizzo's $q=3$ example); the general theorem rests entirely on the deductive proof in [PROOF.md](PROOF.md).
