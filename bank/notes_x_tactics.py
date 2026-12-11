"""Extra TMUA notes: how each topic is actually asked, the fast method that beats the textbook method under time
pressure, extra traps, and further worked examples. Loaded after notes_part1/2 and merged into each topic."""

H = "How TMUA asks it, and the fast route"


def T(body, traps=(), worked=()):
    return {"sections": [{"h": H, "body": body}], "traps": list(traps), "worked": [{"q": q, "a": a} for q, a in worked]}


NOTES = {
"indices-surds": T(r"""- Typical stems: "Which of the following is equal to…", "How many real solutions…", "Which is the largest…". Answers are usually exact surds or simple powers.
- Compare sizes by putting everything over a common power: to compare $2^{30}$, $3^{20}$, $5^{12}$, write them as $(2^5)^6=32^6$, $(3^{10/3})^6$… or better, as $(2^3)^{10}=8^{10}$, $(3^2)^{10}=9^{10}$, so $3^{20}>2^{30}$.
- For 'how many solutions' of an exponential equation, substitute $y=a^x$ and count only the positive roots in $y$.
- Check an option quickly with a simple value (e.g. $x=1$ or $x=0$) to eliminate wrong expressions.""",
    [r"$\sqrt{(1-\sqrt2)^2}=\sqrt2-1$, not $1-\sqrt2$: the square root is never negative.",
     r"$a^{x}=a^{y}$ gives $x=y$ only when $a>0$ and $a\ne1$."],
    [(r"Which is larger, $\sqrt{3}+\sqrt{11}$ or $\sqrt5+\sqrt8$?",
      r"Square both: $14+2\sqrt{33}$ and $13+2\sqrt{40}$. Compare $1+2\sqrt{33}$ with $2\sqrt{40}$; square again: $133+4\sqrt{33}$ vs $160$, i.e. $4\sqrt{33}$ vs $27$: $528<729$. So $\sqrt5+\sqrt8$ is larger."),
     (r"How many real solutions has $4^x-5\cdot2^x+4=0$?", r"$y=2^x$: $y^2-5y+4=0$, $y=1$ or $4$, both positive, so $x=0$ or $x=2$: two solutions.")]),
"quadratics": T(r"""- Parameter questions dominate: "for which values of $k$ does… have two distinct roots / no real roots / exactly one positive root".
- Use the discriminant, sum and product of roots, and the sign of the quadratic at a point ($f(0)$, $f(1)$) together. If $a>0$ and $f(p)<0$, there is one root on each side of $p$.
- Completing the square gives minima/maxima without calculus – faster for 'least value' questions.""",
    [r"Forgetting the case $a=0$ when the leading coefficient contains $k$: the equation is then linear.",
     r"'Two real roots' in TMUA usually means two distinct real roots; read whether 'real roots' allows a repeated root."],
    [(r"For which $k$ does $kx^2+4x+k=0$ have two distinct real roots?", r"Need $k\ne0$ and $16-4k^2>0$, so $-2<k<2$, $k\ne0$."),
     (r"$x^2-6x+c=0$ has roots $\alpha$, $\beta$ with $\alpha^2+\beta^2=20$. Find $c$.", r"$\alpha+\beta=6$, $\alpha\beta=c$: $36-2c=20$, $c=8$. Check: discriminant $36-32>0$.")]),
"simultaneous-inequalities": T(r"""- Questions ask for the number of intersection points, the set of $x$ satisfying two inequalities, or the area of a region.
- Sketch first: the answer is often visible from a quick graph. For quadratic inequalities, the solution is 'between' or 'outside' the roots.
- Never multiply by an expression whose sign you don't know; move everything to one side instead.""",
    [r"Multiplying both sides of $\frac{1}{x}<2$ by $x$ without considering $x<0$.",
     r"For two inequalities that must both hold, take the intersection, not the union."],
    [(r"Solve $\frac{1}{x}<2$.", r"$\frac{1-2x}{x}<0$: critical values $0$, $\frac12$. Sign chart gives $x<0$ or $x>\frac12$."),
     (r"How many points do $y=x^2-4$ and $y=2x-5$ share?", r"$x^2-2x+1=0$, $(x-1)^2=0$: one point (tangent) at $(1,-3)$.")]),
"polynomials": T(r"""- Factor/remainder theorem questions: "$f(x)$ leaves remainder 3 when divided by $(x-1)$…". Substitute directly – no long division needed.
- Number of real roots of a cubic: look at turning points – if the local max and min have the same sign, there is one real root.
- Use symmetry and sums of roots: for $x^3+bx^2+cx+d$, the roots sum to $-b$ and multiply to $-d$.""",
    [r"Assuming a cubic always has three real roots.", r"Sign slips in the remainder theorem: dividing by $(x+2)$ means substitute $x=-2$."],
    [(r"$f(x)=x^3+ax+b$ has a factor $(x-1)$ and leaves remainder $6$ on division by $(x+1)$. Find $a$, $b$.",
      r"$1+a+b=0$ and $-1-a+b=6$. Adding: $2b=6$, $b=3$, $a=-4$."),
     (r"How many real roots has $x^3-3x+1=0$?", r"Turning points at $x=\pm1$: $f(1)=-1<0$, $f(-1)=3>0$. Opposite signs, so three real roots.")]),
"functions": T(r"""- Typical: composition, inverses, range, and transformations of $y=f(x)$ described in words.
- For range, find the vertex or use the shape; for inverse questions, the range of $f$ is the domain of $f^{-1}$.
- Many-to-one functions have no inverse unless the domain is restricted.""",
    [r"$fg(x)$ means apply $g$ first.", r"$f^{-1}(x)\ne\frac{1}{f(x)}$."],
    [(r"$f(x)=2x+1$, $g(x)=x^2$. Solve $fg(x)=gf(x)$.", r"$2x^2+1=(2x+1)^2=4x^2+4x+1$, so $2x^2+4x=0$: $x=0$ or $x=-2$."),
     (r"Find the range of $f(x)=x^2-4x+7$.", r"$(x-2)^2+3\ge3$, so range $f(x)\ge3$.")]),
"sequences-series": T(r"""- Recurrence relations: compute the first few terms to find a period or pattern – TMUA loves periodic sequences.
- Arithmetic/geometric sums with a twist: sum of every other term, or sums of logs (which form an arithmetic series).
- Convergent geometric series need $|r|<1$; this is often the condition asked for.""",
    [r"Out-by-one errors in counting terms: from $a_3$ to $a_{20}$ is 18 terms.", r"Using $S_\infty$ when $|r|\ge1$."],
    [(r"$u_1=2$, $u_{n+1}=\frac{1}{1-u_n}$. Find $u_{100}$.", r"$u_2=-1$, $u_3=\frac12$, $u_4=2$: period 3. $100=3\times33+1$, so $u_{100}=u_1=2$."),
     (r"Find $\sum_{r=1}^{20}\log_2(2^r)$.", r"$\sum r=210$.")]),
"binomial": T(r"""- Asked as: a particular coefficient, the term independent of $x$, or comparing coefficients in a product like $(1+x)^n(1-2x)$.
- Write the general term $\binom{n}{r}a^{n-r}b^r$ and solve for $r$ – faster than expanding.
- Use $x=1$ to find the sum of coefficients and $x=-1$ for the alternating sum.""",
    [r"Forgetting to raise the coefficient of $x$ to the power: in $(1+2x)^5$ the $x^2$ coefficient is $\binom52\cdot2^2=40$.",
     r"Negative terms: $(2-x)^n$ gives alternating signs."],
    [(r"Find the term independent of $x$ in $\left(x^2+\frac{1}{x}\right)^6$.", r"General term $\binom6r x^{2(6-r)}x^{-r}=\binom6r x^{12-3r}$. $r=4$: $\binom64=15$."),
     (r"Sum of coefficients of $(3x-1)^5$?", r"Put $x=1$: $2^5=32$.")]),
"straight-lines": T(r"""- Questions use gradients, perpendicularity, intercepts and areas of triangles formed with the axes.
- Use $y-y_1=m(x-x_1)$ directly; for the area of a triangle with axes, find both intercepts.
- Perpendicular gradients multiply to $-1$; parallel lines have equal gradients.""",
    [r"Confusing the $x$-intercept with the gradient.", r"Taking the reciprocal without changing the sign for a perpendicular."],
    [(r"The line $3x+4y=12$ meets the axes at $A$ and $B$. Find the area of triangle $OAB$.", r"Intercepts $(4,0)$ and $(0,3)$; area $\frac12\times4\times3=6$."),
     (r"Find $k$ if $y=kx+1$ is perpendicular to $2x-3y=5$.", r"Gradient of second line $\frac23$, so $k=-\frac32$.")]),
"circles": T(r"""- Tangents, chords and intersections with lines dominate; distance from centre to a line compared with the radius decides how many intersections.
- Complete the square to find centre and radius; a circle equation needs $r^2>0$ – questions ask for which $k$ an equation represents a circle.
- Use geometry facts (tangent ⟂ radius, perpendicular bisector of a chord passes through the centre) rather than algebra where possible.""",
    [r"$x^2+y^2+2x-4y+k=0$ is a circle only if $5-k>0$.", r"Using the diameter where the radius is needed."],
    [(r"For which $k$ is $x^2+y^2-6x+2y+k=0$ a real circle?", r"$(x-3)^2+(y+1)^2=10-k$, need $k<10$."),
     (r"Length of tangent from $(7,1)$ to circle centre $(3,-2)$, radius $3$.", r"Distance $=5$; tangent length $=\sqrt{25-9}=4$.")]),
"trig-triangles": T(r"""- Questions combine the sine/cosine rule with geometry, or count the number of possible triangles (ambiguous case).
- Exact values for $30°$, $45°$, $60°$ are essential: no calculator.
- Area $=\frac12ab\sin C$ often gives the quickest route.""",
    [r"Forgetting the obtuse solution in the sine rule.", r"Mixing degrees and radians."],
    [(r"In triangle $ABC$, $a=7$, $b=5$, $c=3$. Find angle $A$.", r"$\cos A=\frac{25+9-49}{30}=-\frac12$, so $A=120°$."),
     (r"How many triangles have $b=10$, $a=6$, $A=30°$?", r"$\sin B=\frac{10\times0.5}{6}=\frac56$: $B$ acute or obtuse, both give positive $C$, so two triangles.")]),
"trig-functions": T(r"""- Counting solutions in an interval is the classic TMUA question: sketch and count, or solve and list.
- Use identities to reduce to one function: $\sin^2+\cos^2=1$, $\tan=\frac{\sin}{\cos}$.
- Transformations of $\sin$/$\cos$ graphs: period $\frac{360°}{k}$ for $\sin kx$.""",
    [r"Dividing by $\sin x$ or $\cos x$ loses solutions.", r"Squaring both sides introduces extra solutions – check them."],
    [(r"How many solutions has $\sin2x=\frac12$ in $0\le x<360°$?", r"$2x\in[0°,720°)$: four values of $2x$, so four solutions."),
     (r"Solve $2\cos^2x=1+\sin x$ for $0\le x<360°$.", r"$2-2\sin^2x=1+\sin x$: $(2\sin x-1)(\sin x+1)=0$: $x=30°,150°,270°$.")]),
"exp-logs": T(r"""- Typical: solve log equations, compare sizes of logs, and the number of solutions.
- Change base when comparing: $\log_2 3$ vs $\log_3 5$ – compare via bounds ($\log_23>1.5$ since $3>2^{1.5}$; $\log_35<1.5$ since $5<3^{1.5}$).
- Always check domain: arguments of logs must be positive.""",
    [r"$\log(a+b)\ne\log a+\log b$.", r"Keeping solutions that make a log argument negative."],
    [(r"Solve $\log_3x+\log_3(x-8)=2$.", r"$x(x-8)=9$, $x^2-8x-9=0$, $x=9$ or $-1$; reject $-1$. $x=9$."),
     (r"Which is larger, $\log_2 5$ or $\log_3 10$?", r"$\log_25>2$ since $5>4$; $\log_310>2$ since $10>9$. Compare more finely: $2^{2.3}\approx4.9$, so $\log_25\approx2.32$; $3^{2.1}\approx10.0$, so $\log_310\approx2.10$. $\log_25$ is larger.")]),
"differentiation": T(r"""- Questions focus on stationary points, increasing/decreasing intervals, tangents, and the number of turning points.
- For 'increasing for all $x$', the derivative must be $\ge0$ everywhere – often a discriminant condition on $f'(x)$.
- Use the second derivative or a sign change to classify, but in multiple choice often the shape of the graph suffices.""",
    [r"Forgetting that $f'(x)=0$ can be a point of inflection.", r"Differentiating $\frac{1}{x}$ as $\ln x$."],
    [(r"For which $k$ is $f(x)=x^3+kx^2+3x$ increasing for all $x$?", r"$f'(x)=3x^2+2kx+3\ge0$ for all $x$: $4k^2-36\le0$, $-3\le k\le3$."),
     (r"Find the gradient of $y=x^2-\frac{4}{x}$ at $x=2$.", r"$y'=2x+\frac{4}{x^2}=4+1=5$.")]),
"integration": T(r"""- Areas between curves and lines, definite integrals with a parameter, and integrals of modulus functions.
- Split areas at roots – TMUA frequently tests the difference between 'integral' and 'area'.
- Use symmetry: odd functions integrate to zero over $[-a,a]$.""",
    [r"Signed integral vs area below the axis.", r"Forgetting to expand brackets before integrating."],
    [(r"Find $\int_{-2}^{2}(x^3+x^2)\,dx$.", r"$x^3$ is odd, integral $0$. $\int_{-2}^2x^2dx=\frac{16}{3}$. Answer $\frac{16}{3}$."),
     (r"Find $k>0$ with $\int_0^k(2x-1)\,dx=6$.", r"$k^2-k=6$, $k=3$.")]),
"graphs": T(r"""- Identify the graph of a given function, or the function from a graph; transformations; number of intersections.
- Check key features: intercepts, asymptotes, behaviour as $x\to\pm\infty$, symmetry. Eliminate options one feature at a time.
- Modulus: $y=|f(x)|$ reflects negative parts up; $y=f(|x|)$ mirrors the right half to the left.""",
    [r"Confusing $f(x+a)$ (left shift) with $f(x)+a$ (up shift).", r"Mixing up $|f(x)|$ and $f(|x|)$."],
    [(r"How many solutions has $|x^2-4|=3$?", r"$x^2-4=3$: $x=\pm\sqrt7$; $x^2-4=-3$: $x=\pm1$. Four solutions."),
     (r"$y=f(x)$ has a maximum at $(1,4)$. Where is the maximum of $y=f(2x)-1$?", r"$x$-coordinate halves, $y$ reduced by 1: $(\frac12,3)$.")]),
"number": T(r"""- Divisibility, primes, factors, remainders, and digit problems. Use prime factorisation and modular arithmetic.
- Number of factors of $p^aq^b$ is $(a+1)(b+1)$.
- Last digits cycle: powers of $7$ end in $7,9,3,1$.""",
    [r"Forgetting 1 and the number itself in factor counts.", r"Assuming 1 is prime."],
    [(r"How many factors has $360$?", r"$360=2^3\cdot3^2\cdot5$: $(4)(3)(2)=24$."),
     (r"Last digit of $7^{2023}$?", r"Cycle length 4; $2023\equiv3$: third in cycle, $3$.")]),
"ratio-proportion": T(r"""- Percentage change, compound change, direct and inverse proportion, mixtures.
- Use multipliers: a 20% increase then 20% decrease is $\times1.2\times0.8=\times0.96$.
- For proportion, write $y=kx^n$ and use ratios to cancel $k$.""",
    [r"Adding percentage changes.", r"Reverse percentages: after a 25% increase to 100, the original is 80, not 75."],
    [(r"$y\propto\frac{1}{x^2}$. If $x$ increases by 25%, by what percentage does $y$ change?", r"$y\times\frac{1}{1.25^2}=y\times0.64$: a 36% decrease."),
     (r"A price rises 10% then falls 10%. Net change?", r"$1.1\times0.9=0.99$: 1% decrease.")]),
"gcse-algebra": T(r"""- Rearranging, simplifying fractions, expanding, factorising, and forming equations from words – often hidden inside harder questions.
- Check answers by substituting a simple number.""",
    [r"Cancelling terms rather than factors in fractions.", r"Sign errors when expanding $-(a-b)$."],
    [(r"Simplify $\frac{x^2-9}{x^2+x-6}$.", r"$\frac{(x-3)(x+3)}{(x+3)(x-2)}=\frac{x-3}{x-2}$, $x\ne-3$."),
     (r"Make $r$ the subject of $V=\frac{1}{3}\pi r^2h$.", r"$r=\sqrt{\frac{3V}{\pi h}}$.")]),
"geometry": T(r"""- Angle facts, similar triangles, circle theorems and Pythagoras, often combined in one diagram.
- Similar shapes: lengths scale by $k$, areas by $k^2$, volumes by $k^3$.
- Draw auxiliary lines (radii, perpendiculars) to create right angles.""",
    [r"Using an angle fact that needs a radius without a radius drawn.", r"Scaling areas by $k$ instead of $k^2$."],
    [(r"Two similar cones have heights 3 and 6. Ratio of volumes?", r"$k=2$: $1:8$."),
     (r"A chord of length 8 is 3 from the centre. Radius?", r"$\sqrt{4^2+3^2}=5$.")]),
"mensuration": T(r"""- Areas, volumes, surface areas, arc lengths and sectors – often with exact answers in $\pi$.
- Radians: arc $r\theta$, sector $\frac12r^2\theta$.""",
    [r"Using diameter for radius.", r"Using degrees in radian formulae."],
    [(r"Sector of radius 6, angle $\frac{\pi}{3}$. Area?", r"$\frac12\times36\times\frac{\pi}{3}=6\pi$."),
     (r"A cube's surface area is 96. Volume?", r"Side $4$, volume $64$.")]),
"statistics": T(r"""- Mean, median, mode, range, quartiles; effect of adding/changing a value; interpreting diagrams.
- Changing all values by $+a$ shifts the mean and median by $a$ but not the spread; multiplying by $k$ scales both.""",
    [r"Recomputing a mean from scratch when only one value changes – use totals.", r"Median of an even number of values is the mean of the middle two."],
    [(r"The mean of 5 numbers is 12. One number is removed and the mean becomes 11. What was removed?", r"$60-44=16$."),
     (r"Each value of a data set is doubled then 3 added. Effect on standard deviation?", r"Doubles; adding 3 doesn't change it.")]),
"probability": T(r"""- Combinations of events, 'at least one', conditional probability, and counting arrangements.
- 'At least one' $=1-P(\text{none})$.
- Use tree diagrams for without-replacement problems.""",
    [r"Treating dependent events as independent.", r"Double-counting in 'or' problems: $P(A\cup B)=P(A)+P(B)-P(A\cap B)$."],
    [(r"Probability of at least one six in three throws of a die?", r"$1-\left(\frac56\right)^3=\frac{91}{216}$."),
     (r"Two cards drawn without replacement from 5 red, 3 blue. $P(\text{both red})$?", r"$\frac58\times\frac47=\frac{5}{14}$.")]),
"logic": T(r"""- 'If $P$ then $Q$' statements, converses, contrapositives, necessary/sufficient conditions, and negations with 'all'/'some'.
- Contrapositive ('if not $Q$ then not $P$') is equivalent to the original; the converse is not.
- $P$ is sufficient for $Q$ means $P\Rightarrow Q$; $P$ is necessary for $Q$ means $Q\Rightarrow P$.""",
    [r"Negating 'all $x$ have property $A$' as 'no $x$ has $A$' – it is 'some $x$ does not have $A$'.",
     r"Confusing necessary and sufficient."],
    [(r"Negate: 'Every integer $n>1$ has a prime factor less than 10.'", r"There is an integer $n>1$ with no prime factor less than 10."),
     (r"'$x>2$ is ___ for $x^2>4$.'", r"Sufficient but not necessary ($x=-3$ also works).")]),
"proof": T(r"""- Identify the error in a proof, the logical step that is invalid, or which proof method is appropriate.
- Common errors: dividing by zero, squaring both sides (introduces solutions), assuming what is to be proved, or a counter-example that doesn't satisfy the hypothesis.""",
    [r"A single example never proves a 'for all' statement.", r"In contradiction proofs, the assumption must be the exact negation."],
    [(r"Which step is invalid: $a=b \Rightarrow a^2=ab \Rightarrow a^2-b^2=ab-b^2 \Rightarrow (a+b)(a-b)=b(a-b) \Rightarrow a+b=b$?", r"Dividing by $a-b=0$."),
     (r"Disprove: 'if $n^2$ is divisible by 4 then $n$ is divisible by 4'.", r"$n=2$: $n^2=4$ divisible by 4, but $2$ is not.")]),
"reasoning": T(r"""- Multi-step problems requiring you to choose the right approach: test cases, consider extremes, or work backwards from the options.
- Read every option: 'which must be true' needs a statement true in every case; 'which could be true' needs one example.""",
    [r"Answering 'could be true' questions as 'must be true'.", r"Not considering negative or zero values."],
    [(r"If $x^2>x$, which must be true: (a) $x>1$, (b) $x<0$ or $x>1$, (c) $x>0$?", r"$x(x-1)>0$: $x<0$ or $x>1$, so (b)."),
     (r"$a<b$. Must $a^2<b^2$?", r"No: $a=-3$, $b=1$.")]),
"errors": T(r"""- Find the first incorrect line in an argument: check each step's logic (division by possibly zero quantity, invalid square roots, sign errors with inequalities, misuse of 'if and only if').
- Typical sources: $\sqrt{x^2}=x$ (should be $|x|$), multiplying an inequality by a negative, cancelling a factor that could be zero.""",
    [r"Stopping at the first suspicious line without checking it is actually wrong.", r"Missing an error in the logic ('therefore') rather than the algebra."],
    [(r"A student says: $x^2=4x\Rightarrow x=4$. What's wrong?", r"Divided by $x$, losing $x=0$."),
     (r"A student writes $-2x<6\Rightarrow x<-3$. What's wrong?", r"Dividing by $-2$ must reverse the inequality: $x>-3$.")]),
}
