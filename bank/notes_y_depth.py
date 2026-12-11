"""In-depth TMUA notes: the underlying ideas explained more fully, and two further worked examples per topic.
Merged into each topic after the earlier notes files."""

H = "In depth: the ideas behind it"


def T(body, traps=(), worked=()):
    return {"sections": [{"h": H, "body": body}], "traps": list(traps), "worked": [{"q": q, "a": a} for q, a in worked]}


NOTES = {
"indices-surds": T(r"""- Every index law follows from $a^m a^n=a^{m+n}$: $a^0=1$ because $a^0a^n=a^n$; $a^{-n}=1/a^n$ because $a^{-n}a^n=1$; $a^{1/n}$ is the number whose $n$th power is $a$.
- Surds: $\sqrt{ab}=\sqrt a\sqrt b$ for $a,b\ge0$, but $\sqrt{a+b}\ne\sqrt a+\sqrt b$. Rationalise $\frac{1}{\sqrt a-\sqrt b}$ by multiplying by $\sqrt a+\sqrt b$.
- Nested surds: $\sqrt{a+2\sqrt b}=\sqrt m+\sqrt n$ when $m+n=a$ and $mn=b$.
- Ordering numbers: compare logs, compare powers with a common index, or compare squares (only valid when both are positive).""", [],
    [(r"Simplify $\sqrt{7+4\sqrt3}$.", r"Want $m+n=7$, $mn=12$: $m=4$, $n=3$. So $\sqrt4+\sqrt3=2+\sqrt3$."),
     (r"Which is larger: $2^{1/2}$ or $3^{1/3}$?", r"Raise both to the 6th power: $2^3=8$ and $3^2=9$. So $3^{1/3}$ is larger.")]),
"quadratics": T(r"""- $ax^2+bx+c=a\left(x+\frac{b}{2a}\right)^2-\frac{b^2-4ac}{4a}$: the vertex is at $x=-\frac{b}{2a}$ and the discriminant controls the number of roots.
- Root location: for $a>0$, both roots exceed $p$ iff discriminant $\ge0$, vertex $>p$ and $f(p)>0$.
- Sum and product of roots ($-b/a$, $c/a$) answer symmetric-function questions without solving.
- Quadratics in disguise: $x+\frac1x$, $\sin^2x$, $e^{2x}$, $x^4$ – substitute and remember the range of the new variable.""", [],
    [(r"For which $k$ are both roots of $x^2-2kx+k+2=0$ positive?", r"Need real roots: $4k^2-4(k+2)\ge0$, so $k\le-1$ or $k\ge2$. Sum $2k>0$ and product $k+2>0$, so $k>0$. Hence $k\ge2$."),
     (r"Find the least value of $x^2+\frac{1}{x^2}$ for $x\ne0$.", r"$x^2+\frac1{x^2}=\left(x-\frac1x\right)^2+2\ge2$, with equality when $x=\pm1$. Least value 2.")]),
"simultaneous-inequalities": T(r"""- A line meets a curve where their equations agree: substitute and count real solutions (discriminant for a quadratic).
- Tangency means a repeated root: discriminant $=0$.
- Inequalities with $|x|$: square both sides when both are non-negative, or split into cases.
- Combining inequalities: intersection (and) vs union (or); draw a number line.""", [],
    [(r"For which $m$ does $y=mx$ touch $y=x^2+1$?", r"$x^2-mx+1=0$ has a repeated root: $m^2-4=0$, so $m=\pm2$."),
     (r"Solve $|x-3|<2x$.", r"Need $2x>0$. Then $-2x<x-3<2x$: $x>1$ and $x>-3$. So $x>1$.")]),
"polynomials": T(r"""- Factor theorem: $f(a)=0\iff(x-a)$ is a factor. Remainder theorem: remainder on dividing by $(x-a)$ is $f(a)$.
- A polynomial of degree $n$ has at most $n$ real roots and at most $n-1$ turning points.
- Counting roots: sketch, or use the sign of $f$ at points and its turning points.
- Repeated root at $x=a$: $f(a)=0$ and $f'(a)=0$.""", [],
    [(r"$x^3+ax+b$ has a repeated root at $x=1$. Find $a$ and $b$.", r"$f(1)=1+a+b=0$ and $f'(1)=3+a=0$. So $a=-3$, $b=2$."),
     (r"How many real roots has $x^3-3x+1=0$?", r"Turning points at $x=\pm1$: $f(-1)=3>0$, $f(1)=-1<0$. So three real roots.")]),
"functions": T(r"""- Domain and range: identify restrictions (division by zero, square roots of negatives, logs of non-positives).
- Composite and inverse functions: $f^{-1}(f(x))=x$; graph of $f^{-1}$ is the reflection in $y=x$.
- Transformations: vertical changes act on outputs ($f(x)+a$, $af(x)$); horizontal changes act on inputs and work 'backwards' ($f(x+a)$ moves left, $f(ax)$ squashes).""", [],
    [(r"$f(x)=2x+1$ and $g(x)=x^2$. Solve $fg(x)=gf(x)$.", r"$2x^2+1=(2x+1)^2=4x^2+4x+1$, so $2x^2+4x=0$, $x=0$ or $x=-2$."),
     (r"Find the range of $f(x)=\frac{1}{x^2+1}$.", r"$x^2+1\ge1$, so $0<f(x)\le1$.")]),
"sequences-series": T(r"""- Arithmetic: constant difference; sum $\frac{n}{2}(\text{first}+\text{last})$. Geometric: constant ratio; sum to infinity $\frac{a}{1-r}$ when $|r|<1$.
- Recurrence relations: compute a few terms to spot periodic or convergent behaviour; a limit $L$ satisfies $L=f(L)$.
- Sigma notation: $\sum_{r=1}^n(ar+b)=a\frac{n(n+1)}{2}+bn$.""", [],
    [(r"$u_{n+1}=\frac{1}{1-u_n}$, $u_1=2$. Find $u_{100}$.", r"$u_2=-1$, $u_3=\tfrac12$, $u_4=2$: period 3. $100=3\times33+1$, so $u_{100}=u_1=2$."),
     (r"Find $\sum_{r=1}^{20}(3r-1)$.", r"$3\times210-20=610$.")]),
"binomial": T(r"""- $(a+b)^n=\sum\binom nr a^{n-r}b^r$. The general term finds a specific coefficient quickly.
- Coefficients of $x^k$ in a product: sum over pairs of terms whose powers add to $k$.
- Setting $x=1$ gives the sum of coefficients; $x=-1$ gives the alternating sum.""", [],
    [(r"Find the coefficient of $x^3$ in $(1+2x)^5$.", r"$\binom53 2^3=10\times8=80$."),
     (r"Find the sum of the coefficients of $(3x-1)^4$.", r"Set $x=1$: $2^4=16$.")]),
"straight-lines": T(r"""- Gradient, intercept, parallel ($m_1=m_2$) and perpendicular ($m_1m_2=-1$) lines.
- Distance from point $(x_0,y_0)$ to $ax+by+c=0$: $\frac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}$.
- Areas of triangles from coordinates: shoelace formula.""", [],
    [(r"Find the area of the triangle with vertices $(0,0)$, $(4,1)$, $(1,3)$.", r"$\tfrac12|4\times3-1\times1|=\tfrac{11}{2}$."),
     (r"Find the distance from $(1,2)$ to $3x+4y-1=0$.", r"$\frac{|3+8-1|}{5}=2$.")]),
"circles": T(r"""- Equation $(x-a)^2+(y-b)^2=r^2$; complete the square to find centre and radius.
- Tangent at a point is perpendicular to the radius. Length of tangent from an external point $P$: $\sqrt{|PC|^2-r^2}$.
- Two circles: compare the distance between centres with $r_1+r_2$ and $|r_1-r_2|$.""", [],
    [(r"Find the length of the tangent from $(7,1)$ to $x^2+y^2=25$.", r"$\sqrt{49+1-25}=5$."),
     (r"How many points do $x^2+y^2=4$ and $(x-3)^2+y^2=1$ share?", r"Distance between centres 3 = sum of radii, so they touch externally: one point.")]),
"trig-triangles": T(r"""- Sine rule, cosine rule, area $\tfrac12ab\sin C$. Ambiguous case: two possible triangles when given two sides and a non-included acute angle.
- Exact values: $\sin30°=\tfrac12$, $\sin45°=\tfrac{\sqrt2}2$, $\sin60°=\tfrac{\sqrt3}2$.""", [],
    [(r"Find the area of a triangle with sides 5 and 8 and included angle 30°.", r"$\tfrac12\times5\times8\times\tfrac12=10$."),
     (r"$a=7$, $b=5$, $C=60°$. Find $c$.", r"$c^2=49+25-35=39$, $c=\sqrt{39}$.")]),
"trig-functions": T(r"""- Graphs and periods; symmetries ($\sin(180°-x)=\sin x$, $\cos(-x)=\cos x$).
- Identities: $\sin^2+\cos^2=1$; $\tan=\sin/\cos$.
- Counting solutions: sketch over the interval.""", [],
    [(r"How many solutions has $\sin2x=\tfrac12$ for $0\le x<360°$?", r"$2x$ ranges over $[0,720°)$, giving 4 solutions."),
     (r"Find the maximum of $3\sin x+4\cos x$.", r"$\sqrt{9+16}=5$.")]),
"exp-logs": T(r"""- Logs: $\log_ab=c\iff a^c=b$; laws for products, quotients and powers. Change of base: $\log_ab=\frac{\log b}{\log a}$.
- Log inequalities: the direction is preserved for base $>1$.""", [],
    [(r"Solve $\log_2x+\log_2(x-2)=3$.", r"$x(x-2)=8$, $x=4$ (reject $-2$)."),
     (r"Find $\log_49\times\log_316$.", r"$\frac{\ln9}{\ln4}\times\frac{\ln16}{\ln3}=\frac{2\ln3}{2\ln2}\times\frac{4\ln2}{\ln3}=4$.")]),
"differentiation": T(r"""- Derivative as gradient; stationary points; increasing and decreasing functions.
- Tangents and normals; second derivative test.""", [],
    [(r"Find where $y=x^3-6x^2+9x$ is decreasing.", r"$y'=3(x-1)(x-3)<0$ for $1<x<3$."),
     (r"Find the equation of the tangent to $y=x^2$ at $x=3$.", r"$y-9=6(x-3)$, so $y=6x-9$.")]),
"integration": T(r"""- Integration as area; definite integrals; areas between curves; areas below the axis are negative.""", [],
    [(r"Find $\int_0^2(x^2-2x)\,dx$.", r"$\left[\tfrac{x^3}3-x^2\right]_0^2=\tfrac83-4=-\tfrac43$."),
     (r"Find the area enclosed by $y=x^2$ and $y=4$.", r"$\int_{-2}^2(4-x^2)\,dx=16-\tfrac{16}3=\tfrac{32}3$.")]),
"graphs": T(r"""- Sketch from features: intercepts, asymptotes, symmetry, behaviour for large $|x|$.
- Transformations and modulus graphs.""", [],
    [(r"How many solutions has $|x^2-4|=3$?", r"$x^2=7$ or $x^2=1$: four solutions."),
     (r"Find the asymptotes of $y=\frac{2x+1}{x-1}$.", r"$x=1$ and $y=2$.")]),
"number": T(r"""- Primes, factors, HCF and LCM; divisibility rules; modular arithmetic.""", [],
    [(r"Find the last digit of $7^{2026}$.", r"Last digits cycle 7, 9, 3, 1. $2026\equiv2\pmod4$, so 9."),
     (r"How many factors does 72 have?", r"$72=2^3\times3^2$, so $4\times3=12$.")]),
"ratio-proportion": T(r"""- Direct and inverse proportion; percentage change; compound growth.""", [],
    [(r"A price increases by 20% then decreases by 20%. Find the overall change.", r"$1.2\times0.8=0.96$: a 4% decrease."),
     (r"$y\propto x^2$; $y=12$ when $x=2$. Find $y$ when $x=5$.", r"$y=3x^2=75$.")]),
"gcse-algebra": T(r"""- Factorisation, rearranging, algebraic fractions.""", [],
    [(r"Simplify $\frac{x^2-9}{x^2+x-6}$.", r"$\frac{(x-3)(x+3)}{(x+3)(x-2)}=\frac{x-3}{x-2}$."),
     (r"Make $x$ the subject of $y=\frac{x+1}{x-2}$.", r"$x=\frac{2y+1}{y-1}$.")]),
"geometry": T(r"""- Angle facts, similar triangles, circle theorems, Pythagoras.""", [],
    [(r"Two similar triangles have areas 9 and 25. Find the ratio of their sides.", r"$3:5$."),
     (r"Find the interior angle of a regular hexagon.", r"$120°$.")]),
"mensuration": T(r"""- Areas, volumes, surface areas; scale factors (length $k$, area $k^2$, volume $k^3$).""", [],
    [(r"A cone has radius 3 and height 4. Find its curved surface area.", r"Slant height 5; area $\pi rl=15\pi$."),
     (r"A sphere's radius doubles. By what factor does its volume increase?", r"8.")]),
"statistics": T(r"""- Mean, median, mode, range; effect of adding or scaling data.""", [],
    [(r"Five numbers have mean 6. One is removed and the mean becomes 5. Find the number removed.", r"$30-20=10$."),
     (r"Each value in a data set is doubled and then 3 added. What happens to the standard deviation?", r"It doubles.")]),
"probability": T(r"""- Independent events, conditional probability, counting outcomes.""", [],
    [(r"Two dice are rolled. Find the probability the sum is 7.", r"$\tfrac{6}{36}=\tfrac16$."),
     (r"A bag has 3 red and 2 blue. Two are drawn without replacement. Find P(both red).", r"$\tfrac35\times\tfrac24=\tfrac3{10}$.")]),
"logic": T(r"""- 'If P then Q' is false only when P is true and Q is false. Converse ('if Q then P') and contrapositive ('if not Q then not P'); only the contrapositive is equivalent.
- Necessary vs sufficient: P is sufficient for Q if P ⇒ Q; P is necessary for Q if Q ⇒ P.
- Negating 'for all' gives 'there exists … not'.""", [],
    [(r"Negate: 'Every prime is odd.'", r"'There exists a prime that is not odd' (true: 2)."),
     (r"Is '$x>2$' necessary, sufficient, both or neither for '$x^2>4$'?", r"Sufficient but not necessary ($x=-3$ satisfies $x^2>4$).")]),
"proof": T(r"""- Proof by contradiction, counter-example, exhaustion.
- Spotting errors in proofs: dividing by zero, squaring both sides, assuming the result.""", [],
    [(r"Find a counter-example to 'if $n^2$ is divisible by 4 then $n$ is divisible by 4'.", r"$n=2$."),
     (r"Prove that $\sqrt2$ is irrational (outline).", r"Assume $\sqrt2=p/q$ in lowest terms; then $p^2=2q^2$, so $p$ even, then $q$ even – contradiction.")]),
"reasoning": T(r"""- Read every word carefully; translate into algebra; test options with simple values.""", [],
    [(r"If $a<b$, is $a^2<b^2$ always true?", r"No: $a=-3$, $b=1$."),
     (r"If $f(x)>0$ for all $x$, must $\int_0^1f(x)\,dx>0$?", r"Yes, for continuous $f$.")]),
"errors": T(r"""- Common errors: dividing by an expression that could be zero; squaring both sides introducing extra roots; incorrectly applying log or index laws.""", [],
    [(r"What is wrong with: '$x^2=x$, so $x=1$'?", r"Dividing by $x$ loses $x=0$."),
     (r"What is wrong with: '$\sqrt{x}=-2$, so $x=4$'?", r"$\sqrt x\ge0$, so there is no solution.")]),
}
