# Every prescribed period in Greene–Schmieg Conjecture 37 occurs

[Original question / 原题](https://cs.uwaterloo.ca/journals/JIS/VOL20/Greene/greene3.pdf#page=23)

Let z=u/v≥1 in lowest positive terms. For each even L≥2 there are infinitely many nonsquare integers N such that the greedy continued fraction with all partial numerators z for √N has preperiod one and least period L with the palindromic behavior of Theorem 34. For integer z the same holds for odd L≥1. This proves both parts of Conjecture 37 of Greene and Schmieg. Their §6 already reduces the square-root condition with a fixed palindrome to a linear Diophantine equation. The construction below chooses a palindrome for which that equation is always soluble. [Original article, pp. 21–23](https://cs.uwaterloo.ca/journals/JIS/VOL20/Greene/greene3.pdf#page=23)

For L≥2 put t=L−1 and c=u+1. We prescribe the period to consist of t copies of c followed by 2a, for infinitely many positive integers a. Define K_−1=0, K_0=1 and K_j=cK_(j−1)+zK_(j−2) for j≥1. Iterating the map y↦c+z/y exactly t times gives

    F_t(y)=(K_t y+zK_(t−1))/(K_(t−1)y+zK_(t−2)).

If x=√(a²+b), the relation x−a=z/F_t(x+a) is equivalent, by expanding and collecting, to

    bK_t=2azK_(t−1)+z²K_(t−2).                              (1)

First take odd t≥3, allowing arbitrary v. Put P_j=v^floor(j/2) K_j for j≥0. Then P_0=1, P_1=c, and P_j=d_j P_(j−1)+uP_(j−2), where d_j=cv for even j and d_j=c for odd j. These are positive integers. Modulo u, P_j is c^j v^floor(j/2), hence is coprime to u. The recurrence then shows that adjacent P's are coprime, by induction from P_0=1. Also P_(2i)≡u^i mod v. Equation (1) becomes

    b vP_t=2a uP_(t−1)+u²P_(t−2).                          (2)

Since t−1 is even, uP_(t−1) is coprime to vP_t. The congruence for a modulo vP_t is therefore soluble unless an extra factor of 2 in its coefficient fails to divide the constant. If u is even the constant is even. If u is odd, c is even, and every odd-index P is even by the recurrence. Then P_(t−2) is even as well. Thus (2) has an infinite arithmetic progression of integer solutions a with corresponding integral b. For t=1, (1) is simply bvc=2au, which also gives an infinite progression.

For even t≥2 the conjecture asks only for v=1. Use P_j=K_j, with the same coprimality proof. In (1) the modulus K_t is coprime to uK_(t−1). If u is even the constant is even. If u is odd then c is even and K_t is odd at every even t. This proves solubility here too.

For all sufficiently large a on each progression, b is positive and b≤2a: in (1) the coefficient of 2a is zK_(t−1)/K_t≤z/c<1. Hence a<x<a+1 and the N=a²+b are distinct nonsquares. For these a both x+a and c exceed z. Writing F_t as the nested positive fraction, each digit c is followed by a positive fractional part strictly less than one, and x+a has integer part 2a and fractional part x−a. Equation (1) closes this exact greedy orbit. For large a the digit 2a differs from c and occurs just once per period, proving minimality. The digit a is different from c and 2a for large a, so the preperiod is exactly one.

Finally L=1 for integer z is realized by N=a²+z for sufficiently large a, as in the original Theorem 36(a), since z/(√N−a)=√N+a. AI-assisted proof for independent review.


## Reproduce

- `python batch4-continued-fractions-check.py`
