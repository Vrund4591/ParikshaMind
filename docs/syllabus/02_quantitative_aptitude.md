# Quantitative Aptitude

Exam-prep study notes for the GSSSB Junior Industries Inspector (Gujarat) MCQ exam. Each fact is written to be atomic, accurate, and quizzable.

---

## Number Systems

### Core concept
Numbers are classified into nested sets. Understanding the hierarchy, place value, divisibility, and HCF/LCM is the foundation for the whole section.

### Classification of numbers
- **Natural numbers (N):** Counting numbers starting from 1. N = {1, 2, 3, 4, ...}. Smallest natural number is 1.
- **Whole numbers (W):** Natural numbers together with 0. W = {0, 1, 2, 3, ...}. Smallest whole number is 0.
- **Integers (Z):** All whole numbers and their negatives. Z = {..., -3, -2, -1, 0, 1, 2, 3, ...}.
- **Rational numbers (Q):** Any number that can be written as p/q where p and q are integers and q ≠ 0. Includes terminating decimals (e.g. 0.25) and repeating decimals (e.g. 0.333...). Examples: 1/2, -3, 0.75, 4.
- **Irrational numbers:** Cannot be written as p/q; their decimals are non-terminating and non-repeating. Examples: √2, √3, π, e.
- **Real numbers (R):** All rational and irrational numbers together (every point on the number line).

### Even, odd, prime, composite
- **Even number:** Divisible by 2 (e.g. 0, 2, 4, 6).
- **Odd number:** Not divisible by 2 (e.g. 1, 3, 5, 7).
- **Prime number:** A natural number greater than 1 with exactly two factors: 1 and itself (e.g. 2, 3, 5, 7, 11, 13).
- **2 is the only even prime number.**
- **Composite number:** A natural number greater than 1 having more than two factors (e.g. 4, 6, 8, 9).
- **1 is neither prime nor composite.**
- Smallest prime number = 2. Smallest composite number = 4.
- **Co-prime (relatively prime) numbers:** Two numbers whose HCF is 1 (e.g. 8 and 15). They need not themselves be prime.

### Place value vs face value
- **Face value** of a digit = the digit itself, regardless of position.
- **Place value** of a digit = digit × (value of its position). In 4528, the digit 5 has face value 5 and place value 500.

### Divisibility rules
- **By 2:** Last digit is 0, 2, 4, 6, or 8.
- **By 3:** Sum of digits is divisible by 3.
- **By 4:** Number formed by last two digits is divisible by 4.
- **By 5:** Last digit is 0 or 5.
- **By 6:** Divisible by both 2 and 3.
- **By 8:** Number formed by last three digits is divisible by 8.
- **By 9:** Sum of digits is divisible by 9.
- **By 10:** Last digit is 0.
- **By 11:** Difference between (sum of digits in odd positions) and (sum of digits in even positions) is 0 or divisible by 11.

### Basic number properties
- **Commutative:** a + b = b + a; a × b = b × a (subtraction and division are NOT commutative).
- **Associative:** (a + b) + c = a + (b + c); (a × b) × c = a × (b × c).
- **Distributive:** a × (b + c) = a × b + a × c.
- **Additive identity** = 0 (a + 0 = a). **Multiplicative identity** = 1 (a × 1 = a).
- Any number multiplied by 0 = 0. Division by 0 is undefined.

### HCF and LCM
- **HCF (Highest Common Factor / GCD):** Largest number that divides each of the given numbers exactly.
- **LCM (Lowest Common Multiple):** Smallest number that is exactly divisible by each of the given numbers.
- **Key formula (for two numbers):** HCF × LCM = Product of the two numbers, i.e. **HCF(a, b) × LCM(a, b) = a × b**.
- **For fractions:** HCF of fractions = HCF of numerators / LCM of denominators; LCM of fractions = LCM of numerators / HCF of denominators.
- HCF of co-prime numbers = 1; their LCM = their product.

### Number facts and quick formulas
- Sum of first n natural numbers: **1 + 2 + ... + n = n(n + 1)/2**.
- Sum of first n odd numbers: **1 + 3 + 5 + ... = n²**.
- Sum of first n even numbers: **2 + 4 + 6 + ... = n(n + 1)**.
- Sum of squares of first n natural numbers: **n(n + 1)(2n + 1)/6**.
- Sum of cubes of first n natural numbers: **[n(n + 1)/2]²**.
- **Division identity:** Dividend = Divisor × Quotient + Remainder.

### Worked mini-example
Find the HCF and LCM of 12 and 18, then verify the product rule.
- 12 = 2² × 3; 18 = 2 × 3². HCF = 2 × 3 = **6**; LCM = 2² × 3² = **36**.
- Check: HCF × LCM = 6 × 36 = 216, and 12 × 18 = 216. ✓ **Answer: HCF = 6, LCM = 36.**

---

## Simplification (BODMAS) & Algebra

### Core concept — order of operations (BODMAS / PEMDAS)
When an expression has multiple operations, solve in this fixed order:
- **B** – Brackets ( ), { }, [ ] (innermost first)
- **O** – Orders / Of (powers, roots, "of" = multiplication)
- **D** – Division
- **M** – Multiplication
- **A** – Addition
- **S** – Subtraction

Division and Multiplication share the same priority and are done left to right; likewise Addition and Subtraction are done left to right. ("Of" is treated as multiplication and done before ÷ and ×.)

### Algebraic identities (memorize all)
- (a + b)² = a² + 2ab + b²
- (a − b)² = a² − 2ab + b²
- a² − b² = (a + b)(a − b)
- (a + b)² + (a − b)² = 2(a² + b²)
- (a + b)² − (a − b)² = 4ab
- (a + b)³ = a³ + b³ + 3ab(a + b) = a³ + 3a²b + 3ab² + b³
- (a − b)³ = a³ − b³ − 3ab(a − b) = a³ − 3a²b + 3ab² − b³
- a³ + b³ = (a + b)(a² − ab + b²)
- a³ − b³ = (a − b)(a² + ab + b²)
- a³ + b³ + c³ − 3abc = (a + b + c)(a² + b² + c² − ab − bc − ca)
- If a + b + c = 0, then **a³ + b³ + c³ = 3abc**.
- (a + b + c)² = a² + b² + c² + 2(ab + bc + ca)

### Linear equations
- **Linear equation in one variable:** ax + b = 0 (a ≠ 0). Solution: **x = −b/a**.
- **Linear equation in two variables:** ax + by + c = 0. A pair of such equations is solved by substitution, elimination, or cross-multiplication.
- For a₁x + b₁y = c₁ and a₂x + b₂y = c₂:
  - Unique solution if **a₁/a₂ ≠ b₁/b₂**.
  - Infinitely many solutions if **a₁/a₂ = b₁/b₂ = c₁/c₂**.
  - No solution if **a₁/a₂ = b₁/b₂ ≠ c₁/c₂**.

### Quadratic equations
- **Standard form:** ax² + bx + c = 0 (a ≠ 0).
- **Quadratic formula:** **x = [−b ± √(b² − 4ac)] / 2a**.
- **Discriminant:** D = b² − 4ac.
  - D > 0 → two distinct real roots.
  - D = 0 → two equal (real, repeated) roots.
  - D < 0 → no real roots (roots are imaginary).
- For roots α and β: **Sum of roots α + β = −b/a**; **Product of roots αβ = c/a**.
- Equation from roots: **x² − (α + β)x + αβ = 0**.

### Key tricks
- Always finish what is inside brackets before anything else; never add before multiplying.
- Use a² − b² = (a + b)(a − b) to simplify expressions like 99² − 1 = (99 + 1)(99 − 1) = 100 × 98 = 9800.

### Worked mini-example
Simplify: 12 + 6 ÷ 2 × (4 − 1).
- Brackets: (4 − 1) = 3 → 12 + 6 ÷ 2 × 3.
- Division (left to right): 6 ÷ 2 = 3 → 12 + 3 × 3.
- Multiplication: 3 × 3 = 9 → 12 + 9.
- Addition: **21**. **Answer: 21.**

---

## Arithmetic Progression (AP) and Geometric Progression (GP)

### Core concept
A **sequence** is an ordered list of numbers. A **progression** is a sequence following a fixed rule. In an AP the difference between consecutive terms is constant; in a GP the ratio between consecutive terms is constant.

### Arithmetic Progression (AP)
- General form: a, a + d, a + 2d, a + 3d, ... where **a** = first term, **d** = common difference.
- Common difference: **d = aₙ − aₙ₋₁** (any term minus the previous term).
- **nth term:** **aₙ = a + (n − 1)d**.
- **Sum of first n terms:** **Sₙ = n/2 [2a + (n − 1)d]**.
- **Sum when last term l is known:** **Sₙ = n/2 (a + l)**, where l = last term.
- **Number of terms:** n = [(l − a)/d] + 1.
- **Arithmetic mean** of two numbers a and b = (a + b)/2. If three numbers are in AP, the middle one is the AM of the other two.

### Geometric Progression (GP)
- General form: a, ar, ar², ar³, ... where **a** = first term, **r** = common ratio.
- Common ratio: **r = aₙ / aₙ₋₁** (any term divided by the previous term).
- **nth term:** **aₙ = a·r^(n − 1)**.
- **Sum of first n terms:**
  - **Sₙ = a(rⁿ − 1)/(r − 1)** when r > 1.
  - **Sₙ = a(1 − rⁿ)/(1 − r)** when r < 1.
  - Sₙ = n·a when r = 1.
- **Sum of an infinite GP** (only when |r| < 1): **S∞ = a/(1 − r)**.
- **Geometric mean** of two positive numbers a and b = **√(ab)**. If three numbers are in GP, the middle term² = product of the outer two (b² = ac).

### Key tricks
- To check the progression type: equal differences → AP; equal ratios → GP.
- In AP problems with three unknown terms, take them as (a − d), a, (a + d) so they sum to 3a (the middle term is the average).

### Worked mini-example
Find the 10th term and the sum of the first 10 terms of the AP: 3, 7, 11, 15, ...
- a = 3, d = 7 − 3 = 4, n = 10.
- a₁₀ = a + (n − 1)d = 3 + 9 × 4 = 3 + 36 = **39**.
- S₁₀ = n/2 [2a + (n − 1)d] = 10/2 × [6 + 9 × 4] = 5 × 42 = **210**.
- **Answer: 10th term = 39, sum = 210.**

---

## Average

### Core concept
The average (arithmetic mean) is the central value of a set of numbers — the total divided by how many numbers there are. Its unit is the same as the quantities being averaged.

### Formulas
- **Average = (Sum of all observations) / (Number of observations)**.
- **Sum of observations = Average × Number of observations**.
- Average of first n natural numbers = **(n + 1)/2**.
- Average of first n consecutive even numbers = **(n + 1)**.
- Average of first n consecutive odd numbers = **n**.
- Average of consecutive numbers (an AP) = (First term + Last term)/2 = the middle term.

### Weighted average (combining groups)
If group 1 has n₁ items with average A₁ and group 2 has n₂ items with average A₂:
**Combined average = (n₁A₁ + n₂A₂) / (n₁ + n₂)**.

### Speed and average speed
- Average speed for a journey = **Total distance / Total time**.
- For equal distances at speeds x and y, **average speed = 2xy/(x + y)** (the harmonic mean — NOT the simple average of x and y).

### Key tricks
- When a new value replaces an old one, change in total = (new value − old value); change in average = (change in total)/n.
- When one new observation joins, if the average changes by k, the new value = old average + (number of new total terms) × k.

### Worked mini-example
The average age of 5 students is 14 years. A new student aged 20 joins. Find the new average.
- Old total = 14 × 5 = 70. New total = 70 + 20 = 90. New count = 6.
- New average = 90 / 6 = **15 years**. **Answer: 15 years.**

---

## Percentage

### Core concept
"Per cent" means "per hundred." A percentage expresses a number as a fraction of 100. It is used for comparison, increase/decrease, and conversions.

### Conversions and base formulas
- x% = x/100. To convert a fraction/decimal to %, multiply by 100.
- **A is what % of B = (A/B) × 100**.
- **x% of N = (x/100) × N**.
- Useful equivalents: 1/2 = 50%, 1/3 ≈ 33.33%, 1/4 = 25%, 1/5 = 20%, 1/8 = 12.5%, 1/10 = 10%, 1/20 = 5%.

### Increase and decrease
- New value after r% increase = **Original × (1 + r/100)**.
- New value after r% decrease = **Original × (1 − r/100)**.
- **Percentage change = [(New value − Old value) / Old value] × 100** (positive = increase, negative = decrease).

### Successive percentage change
For two successive changes of a% and b% (each + for increase, − for decrease):
**Net % change = a + b + (ab/100)**.
Example: a 10% increase then a 10% decrease gives net = 10 − 10 + (10 × −10)/100 = **−1%** (a net 1% decrease).

### Important relationships
- If A is r% more than B, then B is **[r/(100 + r)] × 100 %** less than A.
- If A is r% less than B, then B is **[r/(100 − r)] × 100 %** more than A.
- If a quantity's price increases by r%, consumption must decrease by **[r/(100 + r)] × 100 %** to keep expenditure unchanged.

### Key tricks
- To find the original value when x% of it = given amount: Original = (given amount × 100)/x.
- Percentage of a percentage: 20% of 50% = 0.20 × 0.50 = 0.10 = 10%.

### Worked mini-example
A number is increased by 25% to become 150. Find the original number.
- Original × 1.25 = 150 → Original = 150 / 1.25 = **120**. **Answer: 120.**

---

## Profit & Loss

### Core concept
Trade calculations based on Cost Price and Selling Price. Profit or loss is always calculated as a percentage **of the Cost Price (CP)** unless stated otherwise.

### Basic terms
- **Cost Price (CP):** Price at which an article is bought.
- **Selling Price (SP):** Price at which an article is sold.
- **Marked Price (MP) / List Price:** Price labelled on the article before discount.
- **Discount:** Reduction given on the Marked Price.

### Profit and loss formulas
- If SP > CP → **Profit = SP − CP**.
- If CP > SP → **Loss = CP − SP**.
- **Profit % = (Profit / CP) × 100**.
- **Loss % = (Loss / CP) × 100**.
- **SP = CP × (100 + Profit%)/100**  (gain case).
- **SP = CP × (100 − Loss%)/100**  (loss case).
- **CP = SP × 100 / (100 + Profit%)**  (gain case).
- **CP = SP × 100 / (100 − Loss%)**  (loss case).

### Marked price and discount
- **Discount = MP − SP**.
- **Discount % = (Discount / MP) × 100**.
- **SP = MP × (100 − Discount%)/100**.

### Successive discounts
Two successive discounts of a% and b% on MP give a single equivalent discount:
**Net discount % = a + b − (ab/100)**.
Equivalently, SP = MP × (1 − a/100) × (1 − b/100).
Example: discounts of 20% and 10% → net = 20 + 10 − (20 × 10)/100 = **28%** (not 30%).

### Other useful results
- If two items are sold at the same SP, one at +x% and the other at −x%, there is always an **overall loss of (x/10)% = x²/100 %** (e.g. x = 10 → 1% loss).
- **Dishonest dealer (false weight):** Gain % = [Error / (True value − Error)] × 100 = [(True weight − False weight)/False weight] × 100.

### Key tricks
- Profit/Loss % is on CP; Discount % is on MP — do not confuse the two bases.
- When CP and SP are given for different quantities, equalize quantities first (e.g. "buys 5 for ₹4, sells 4 for ₹5").

### Worked mini-example
An article with CP ₹400 is marked 50% above cost and then sold at a 20% discount. Find the profit %.
- MP = 400 × 1.50 = ₹600. SP = 600 × (1 − 0.20) = 600 × 0.80 = ₹480.
- Profit = 480 − 400 = ₹80. Profit % = (80 / 400) × 100 = **20%**. **Answer: 20% profit.**
