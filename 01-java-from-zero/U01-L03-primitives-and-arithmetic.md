---
title: "Primitives and Arithmetic: Where the Quiet Bugs Live"
summary: "The eight primitive types, numeric promotion, integer division, casts, silent overflow and floating point, and how to calculate with money without losing a cent."
---

# Primitives and Arithmetic: Where the Quiet Bugs Live

*Java from Zero · Unit 1 · Lesson 3*

> **About the examples:** I compiled and ran every program in this chapter, and copied every output and compiler message from a real run on JDK 21. The results are the same on JDK 25, with one exception. Line numbers inside the JDK itself, such as `Math.java:992`, change between Java versions.

## The short version

If you only reread one part, make it this one:

1. **Java has 8 primitive types, with fixed sizes on every platform.** `int` is always 32 bits and `long` is always 64. There are no unsigned types (types with no negative values) except `char`.
2. **The operand types decide an operation's result type.** Operands are the values on each side of an operator. The variable you store the result in has no say. With two `int`s, `long x = a * b;` multiplies in `int`, and can overflow before the `long` ever sees the value.
3. **`byte`, `short` and `char` arithmetic happens in `int`.** That's why `b = b + 1;` doesn't compile for a `byte`, while `b += 1;` does: a compound assignment hides a cast.
4. **Integer division truncates toward zero:** it drops the fraction. `%` takes the sign of the left operand. `Math.floorDiv` and `Math.floorMod` round down instead.
5. **Narrowing needs a cast, and casts don't check.** Narrowing means moving a value into a smaller type. `(byte) 200` is `-56`, and `(int) -3.99` is `-3`.
6. **Integer overflow wraps silently.** The result is well defined in Java, unlike in C, but it's still the wrong number. `Math.addExact`, `multiplyExact` and friends turn it into an exception.
7. **A `double` can't store 0.1 exactly,** so `0.1 + 0.2` isn't `0.3`. Don't compare computed doubles with `==`, and never use `double` for money.
8. **Money is whole cents in a `long`, or a `BigDecimal`** built from a `String`, with an explicit `RoundingMode`.
9. **To round a non-negative `a / b` half up with integers,** add half the divisor first: `(a + b / 2) / b`. Multiply before you divide, so that the fraction still exists.
10. **To split a total exactly,** use both halves of the division: `base = total / n` and `extra = total % n`. Then `extra` people pay `base + 1`. For a non-negative total, the remainder is always between 0 and `n - 1`.
11. **When a loop gives something to *k* of *n* positions,** the loop visits all *n*, and an `if` picks the *k*. The last *k* of positions 1 to *n* start at *n* − *k* + 1.
12. **Make the output prove the result.** Add the shares up again and print whether they equal the total. A check line turns a silent bug into a visible one.

## Why numbers get a whole chapter

Here are three bugs, all from real systems:

- a success rate that always prints `0%`,
- a bill that charges $1.00 when it should charge $1.01,
- a revenue total that turns negative once sales pass about $21 million.

None of them crashes. None of them prints a warning. Each one is a single line of arithmetic that looks right.

Java removes a whole category of C's number problems. Java arithmetic has no undefined behavior, so every operation has exactly one defined result on every machine. But "defined" doesn't mean "what you meant". A calculator that always gives the same wrong answer is consistent, not correct.

This chapter is about that gap. You'll see what each operation actually does, and learn the habits that keep your numbers honest.

## Two kinds of variable

Java has two kinds of type, and it matters which one you're holding:

- A **primitive** variable holds the value itself. `int count = 3;` puts the bits of 3 directly in `count`. It's like cash in your pocket.
- A **reference** variable holds a reference to an object that lives elsewhere, in a memory area called the **heap**. It's like a key to a safe-deposit box: you hold the key, and the contents are somewhere else. `String`, arrays, `BigDecimal` and every class you write are reference types.

<svg width="100%" viewBox="0 0 680 190" xmlns="http://www.w3.org/2000/svg" role="img" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif">
<title>A primitive variable holds its value; a reference variable holds an arrow to an object</title>
<desc>On the left, the variable count is a box containing the value 3. On the right, the variable price is a box containing an arrow that points to a separate BigDecimal object on the heap holding 19.99.</desc>
<defs><marker id="l3a-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="#444441" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
<rect x="0" y="0" width="680" height="190" rx="10" fill="#ffffff"/>
<text x="40" y="34" font-size="14" font-weight="500" fill="#2C2C2A">Primitive: holds the value</text>
<text x="40" y="58" font-size="12" fill="#5F5E5A" font-family="ui-monospace, Menlo, Consolas, monospace">int count = 3;</text>
<rect x="40" y="80" width="140" height="48" rx="6" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="110" y="109" font-size="16" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">3</text>
<text x="110" y="150" font-size="12" fill="#5F5E5A" text-anchor="middle">count</text>
<line x1="300" y1="24" x2="300" y2="166" stroke="#D3D1C7" stroke-width="1"/>
<text x="340" y="34" font-size="14" font-weight="500" fill="#2C2C2A">Reference: holds an arrow</text>
<text x="340" y="58" font-size="12" fill="#5F5E5A" font-family="ui-monospace, Menlo, Consolas, monospace">var price = new BigDecimal("19.99");</text>
<rect x="340" y="80" width="90" height="48" rx="6" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<circle cx="385" cy="104" r="4" fill="#444441"/>
<line x1="389" y1="104" x2="494" y2="104" stroke="#444441" stroke-width="1.5" marker-end="url(#l3a-arrow)"/>
<rect x="500" y="72" width="140" height="64" rx="6" fill="#EEEDFE" stroke="#534AB7" stroke-width="1"/>
<text x="570" y="98" font-size="14" font-weight="500" fill="#3C3489" text-anchor="middle">BigDecimal</text>
<text x="570" y="120" font-size="13" fill="#534AB7" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">19.99</text>
<text x="385" y="150" font-size="12" fill="#5F5E5A" text-anchor="middle">price</text>
<text x="570" y="158" font-size="12" fill="#5F5E5A" text-anchor="middle">object on the heap</text>
</svg>

**What to notice:** `count` *is* the number, while `price` only points at an object somewhere else. This chapter is about the left-hand side. References get a full chapter of their own (Lesson 6). You'll meet one reference type here, `BigDecimal`, because money needs it.

## The eight primitive types

| Type | Size | Values | Default (fields only) | Closest C type |
| --- | --- | --- | --- | --- |
| `byte` | 8 bits | -128 to 127 | `0` | `int8_t` |
| `short` | 16 bits | -32,768 to 32,767 | `0` | `int16_t` |
| `int` | 32 bits | -2,147,483,648 to 2,147,483,647 (about ±2.1 billion) | `0` | `int32_t` |
| `long` | 64 bits | about ±9.2 × 10¹⁸ | `0L` | `int64_t` |
| `float` | 32 bits | IEEE 754 single precision, about 7 significant digits | `0.0f` | `float` |
| `double` | 64 bits | IEEE 754 double precision, about 15-17 significant digits | `0.0` | `double` |
| `char` | 16 bits | one UTF-16 code unit, 0 to 65,535 (unsigned) | `'\u0000'` | `uint16_t`, **not** C's 8-bit `char` |
| `boolean` | not specified | `true`, `false` | `false` | `bool`, but it isn't a number |

If you're coming from C, you need to adjust four habits. If you're not, read them as four facts worth knowing.

**Sizes are fixed.** In C, `int` is only guaranteed to be at least 16 bits. `long` is 32 bits on 64-bit Windows but 64 bits on Linux. In Java, `int` is 32 bits everywhere. There's no `sizeof`. Instead, there are constants such as:

- `Integer.MAX_VALUE` (2147483647)
- `Long.MAX_VALUE` (9223372036854775807)
- `Integer.SIZE` (32)

**There are no unsigned types, except `char`.** A byte you read from a file or a network socket is signed, so the byte `0xFF` arrives as `-1`. To get the 0-255 value back, **mask** it, which means keep only the bits you want: `b & 0xFF` gives `255`. For other unsigned work, there are helpers such as `Integer.toUnsignedString(-1)`, which prints `4294967295`.

**`boolean` is not a number.** You can't use an `int` as a condition:

```
error: incompatible types: int cannot be converted to boolean
        if (count) { }
            ^
```

That has a pleasant side effect. C's classic typo `if (x = 0)`, where you meant `==`, is a compile error when `x` is an `int`.

**Local variables have no default value.** Defaults apply only to fields (variables declared directly in a class) and array elements. In C, reading a local variable before you assign it gives you garbage. In Java, it doesn't compile:

```
error: variable x might not have been initialized
        int x; System.out.println(x);
                                  ^
```

## Literals and `var`

A **literal** is a value written directly in your code, and its type comes from how you write it:

| You write | Type | Note |
| --- | --- | --- |
| `42` | `int` | every whole-number literal is an `int` unless suffixed |
| `42L` | `long` | use a capital `L`; a lowercase `l` looks like `1` |
| `3_000_000_000L` | `long` | without the `L`, it's `error: integer number too large` |
| `1_000_000` | `int` | underscores are only for readability |
| `0x2A`, `0b101010` | `int` | hexadecimal and binary |
| `052` | `int` | **octal**, so it equals 42; a leading zero means base 8, the same trap as in C |
| `3.14`, `1e9` | `double` | every decimal literal is a `double`, and so is `1e9` |
| `3.14f` | `float` | `float f = 3.14;` is `error: incompatible types: possible lossy conversion from double to float` |
| `'A'`, `'\n'`, `'é'` | `char` | single quotes; double quotes make a `String` |

**`var`**, added in Java 10, lets you leave out the type of a local variable. The compiler reads the type from the right-hand side and fixes it at compile time. This is called **local variable type inference**. Java stays statically typed, meaning that every variable has one type, known before the program runs. So the type can't change later:

```java
var n = 10;      // n is an int, forever
n = "ten";       // error: incompatible types: String cannot be converted to int
```

`var` works only for local variables whose starting value tells the compiler the type:

- `var x;` fails with `cannot use 'var' on variable without initializer`.
- `var x = null;` fails with `variable initializer is 'null'`.

If you know C23 or C++, it's like `auto`.

**The trap** is that the type is *exactly* the type of the right-hand side:

- `var total = 0;` is an `int`, even if you later add billions to it.
- `var ratio = 1 / 2;` is the `int` 0.

A good rule: use `var` when the type is obvious from the right-hand side, and write the type out when the type is the point. With numbers, it usually is.

## The rules of arithmetic

The operators are mostly C's:

- arithmetic: `+ - * / %`, `++ --`, `+= -=` and friends;
- comparisons, and the logical operators `&& || !`;
- bitwise operators, which work on individual bits: `& | ^ ~ << >>`.

Five rules tell you how they behave.

### Rule 1: numeric promotion decides the result type

Before an arithmetic operator runs, Java converts both operands to a common type. This is called **binary numeric promotion** ("binary" because there are two operands). It follows a short ladder:

```mermaid
flowchart TD
    A["a + b, a * b, a / b, ..."] --> D{"Is either operand<br/>a double?"}
    D -- yes --> RD["Both become double"]
    D -- no --> F{"Is either<br/>a float?"}
    F -- yes --> RF["Both become float"]
    F -- no --> L{"Is either<br/>a long?"}
    L -- yes --> RL["Both become long"]
    L -- no --> RI["Both become int<br/>(even byte, short and char)"]
```

**What to notice:** the ladder never looks at the variable on the left of the `=`. Only the two operands matter.

The bottom box is the one that surprises people. Java promotes `byte`, `short` and `char` to `int` before any arithmetic, just like C's integer promotions:

```java
byte b = 10;
b = b + 1;   // does not compile: b + 1 is an int
b += 1;      // compiles: a compound assignment hides a cast, (byte) (b + 1)
b++;         // compiles, with the same hidden cast
```

```
error: incompatible types: possible lossy conversion from int to byte
        b = b + 1;
              ^
```

The same rule explains a small puzzle with `char`:

```java
char c = 'A';
c += 2;                       // hidden cast back to char
System.out.println(c);        // C
System.out.println('A' + 2);  // 67: 'A' + 2 is an int, so println prints a number
```

**The rule to remember: the operand types decide the result type. The variable you store the result in has no say.** Think of mixing drinks in a small glass and then pouring the mix into a big jug. If the glass overflows while you mix, the size of the jug doesn't help. You'll see what that costs in the overflow section.

### Rule 2: integer division truncates toward zero

`7 / 2` is `3`, and `-7 / 2` is `-3`. Java simply drops the fraction, so the result moves *toward zero*. The remainder operator `%` is defined to match, so it takes the sign of the left operand: `-7 % 2` is `-1`. C99 does the same.

Sometimes you want to round *down* instead. For example, you may need to wrap a negative index into the range 0 to *n* − 1. Java has two methods for that:

- `Math.floorDiv(-7, 2)` is `-4`.
- `Math.floorMod(-7, 2)` is `1`.

A clock shows why this is useful. Three hours before 1 o'clock is 10 o'clock, not "minus 2 o'clock". `Math.floorMod(1 - 3, 12)` gives 10, while `(1 - 3) % 12` gives -2.

### Rule 3: dividing by zero depends on the type

- An **integer** division by zero throws `ArithmeticException: / by zero`. In C, it's undefined behavior.
- A **floating-point** division by zero throws nothing. `1.0 / 0` is `Infinity`, and `0.0 / 0` is `NaN` ("not a number").

### Rule 4: evaluation order is defined

Java evaluates operands left to right, and every side effect (every change to a variable) happens in that order. Two details matter here:

- `i++` gives you the **old** value of `i`, and then increments `i`. `++i` increments first, and gives you the new value.
- An assignment evaluates its whole right-hand side before it stores anything.

Put together, they make a famous puzzle:

```java
int i = 0;
i = i++;
System.out.println(i);   // 0
```

Step by step:

1. `i++` saves the old value, 0.
2. It increments `i` to 1.
3. The assignment stores the saved 0 back into `i`, overwriting the 1. The increment is lost.

In C, an expression like `i = i++ + ++i` is undefined behavior. In Java, it has exactly one answer. Don't write it anyway. If code needs this section to explain it, nobody can review it.

### Rule 5: shifts

A shift moves all the bits of a number left or right. Java has three:

- `<<` shifts left.
- `>>` shifts right and copies the sign bit in. This is an **arithmetic** shift: `-8 >> 1` is `-4`.
- `>>>` shifts right and fills with zeros. This is a **logical** shift: `-8 >>> 1` is `2147483644`. Java needs `>>>` because it has no unsigned types.

The shift distance uses only its low 5 bits for an `int` (6 for a `long`). So `1 << 32` is the same as `1 << 0`, which is `1`. In C, shifting by the width of the type or more is undefined behavior.

## Conversions and casts

There are two directions you can convert a number in:

- A **widening** conversion goes to a type with a bigger range. Java does it automatically.
- A **narrowing** conversion goes the other way. It needs an explicit **cast**, written `(type) value`, just as in C. The cast is your way of saying, "I know this might lose something."

```mermaid
flowchart LR
    byte --> short --> int --> long
    char --> int
    int --> double
    float --> double
    int -. "may round" .-> float
    long -. "may round" .-> float
    long -. "may round" .-> double
```

**What to notice:**

- **Solid arrows are exact.**
- **Dotted arrows compile without a cast, but can silently lose precision.** A `float` keeps only 24 bits of precision and a `double` only 53, while an `int` has 31 value bits and a `long` 63.
- **Every move *against* the arrows needs a cast.** So does a move between `char` and `short`: both are 16 bits, but neither covers the other's range.

You can watch a dotted arrow lose information. The number 2⁵³ + 1 fits in a `long`, but not exactly in a `double`:

```java
long big = 9_007_199_254_740_993L;
System.out.println((double) big);          // 9.007199254740992E15
System.out.println((long) (double) big);   // 9007199254740992: one less than we started with
```

**What narrowing casts do:**

| Cast | Result | Why |
| --- | --- | --- |
| `(byte) 200` | `-56` | keeps only the low 8 bits, `11001000`, and reads them as signed |
| `(byte) 130` | `-126` | the same: 130 is `10000010` |
| `(int) 3.99` | `3` | drops the fraction, toward zero |
| `(int) -3.99` | `-3` | toward zero, which is not the same as rounding down |
| `(int) 1e10` | `2147483647` | a floating-point value too big for `int` stops at the nearest limit; in C this is undefined behavior |
| `(int) Double.NaN` | `0` | defined in Java; undefined behavior in C |
| `(char) ('A' + 1)` | `'B'` | `'A' + 1` is the `int` 66 (Rule 1), and the cast turns it back into a `char` |

**A cast binds tighter than arithmetic,** so it's applied first:

- `(double) a / b` converts only `a`, and the division then runs in `double`.
- `(double) (a / b)` is too late: it converts a result that integer division has already truncated.

## Overflow

A type has a fixed number of bits, so it has a biggest value. **Overflow** is what happens when a result goes past it. Picture an old car's odometer: after 999999, it rolls over to 000000.

An `int` is 32 bits in **two's complement**, the usual way computers store negative numbers, and the same encoding C uses on every mainstream machine. The top bit is the sign bit. Add 1 to the largest `int`, and the carry ripples left all the way into the sign bit:

<svg width="100%" viewBox="0 0 680 230" xmlns="http://www.w3.org/2000/svg" role="img" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif">
<title>Integer overflow at the bit level</title>
<desc>Integer.MAX_VALUE is a 0 sign bit followed by 31 ones. Adding 1 carries into the sign bit, giving Integer.MIN_VALUE, a 1 sign bit followed by 31 zeros.</desc>
<rect x="0" y="0" width="680" height="230" rx="10" fill="#ffffff"/>
<text x="84" y="36" font-size="14" fill="#2C2C2A">Integer.MAX_VALUE = 2,147,483,647</text>
<rect x="84" y="48" width="32" height="28" rx="4" fill="#FAECE7" stroke="#993C1D" stroke-width="1"/>
<text x="100" y="67" font-size="14" font-weight="500" fill="#712B13" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">0</text>
<rect x="120" y="48" width="476" height="28" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="358" y="67" font-size="14" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">111 1111 1111 1111 1111 1111 1111 1111</text>
<text x="84" y="104" font-size="12" fill="#5F5E5A">add 1: the carry ripples left, all the way into the sign bit</text>
<text x="84" y="136" font-size="14" fill="#2C2C2A">Integer.MIN_VALUE = -2,147,483,648</text>
<rect x="84" y="148" width="32" height="28" rx="4" fill="#FAECE7" stroke="#993C1D" stroke-width="1"/>
<text x="100" y="167" font-size="14" font-weight="500" fill="#712B13" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">1</text>
<rect x="120" y="148" width="476" height="28" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="358" y="167" font-size="14" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">000 0000 0000 0000 0000 0000 0000 0000</text>
<rect x="84" y="196" width="14" height="14" rx="3" fill="#FAECE7" stroke="#993C1D" stroke-width="1"/>
<text x="106" y="207" font-size="12" fill="#5F5E5A">sign bit (1 means negative)</text>
</svg>

**What to notice:** nothing broke. The bits did exactly what binary addition does, and the largest positive number became the most negative one.

The Java Language Specification defines this precisely (JLS §15.18.2): the result is the low 32 bits of the true answer. You get no exception and no warning.

**Coming from C:** in C, signed overflow is undefined behavior, so the compiler is allowed to assume it never happens. GCC, for example, may compile `if (x + 1 > x)` to "always true". Java defines the wrap, so the result is predictable. But it's still the wrong number for your business logic, and nothing tells you.

### Widening too late

Here's the most common overflow bug in real code. It follows from Rule 1:

```java
int units = 50_000;
int priceCents = 49_999;
long stillWrong = units * priceCents;        // -1795017296
long right = (long) units * priceCents;      // 2499950000
```

The variable `stillWrong` is a `long`, but both operands are `int`s. So the multiply runs in `int` and wraps *before* the widening to `long` happens. The fix is to cast one operand first, which makes the multiply run in `long`.

The same thing happens with constants. This line looks harmless:

```java
long microsPerDay = 24 * 60 * 60 * 1000 * 1000;   // holds 500654080, not 86,400,000,000
```

Every literal is an `int`, so Java computes the whole product in `int`, and it wraps. The fix is one letter: `24L * 60 * 60 * 1000 * 1000`. Once the first operand is a `long`, every multiply after it runs in `long`.

### Making overflow an error

Sometimes overflow must never happen silently, as with money, counters and sizes. Java gives you three tools for that:

- **Checked arithmetic.** `Math.addExact`, `subtractExact`, `multiplyExact`, `incrementExact` and `negateExact` do the same arithmetic, but throw `ArithmeticException: integer overflow` (or `long overflow`) instead of wrapping.
- **Checked narrowing.** `Math.toIntExact(someLong)` narrows a `long` to an `int`, and throws if it doesn't fit.
- **A wider type:** `long`, or `BigInteger` for whole numbers of any size.

Watch out for one name: **`Math.divideExact` doesn't keep the remainder.** In all these method names, "Exact" means *no overflow*, not *no lost fraction*. `Math.divideExact(11_500L, 3L)` is `3833`, exactly like `11_500 / 3`.

Only one `long` division can overflow: `Long.MIN_VALUE / -1`, whose true answer is one too big for a `long`. Plain `/` silently gives `-9223372036854775808` for it. `divideExact` throws `long overflow`.

There's one more surprise. `Math.abs(Integer.MIN_VALUE)` is still `-2147483648`, because -2,147,483,648 has no positive partner in an `int`. `Math.absExact` (Java 15) throws instead: `Overflow to represent absolute value of Integer.MIN_VALUE`.

## Floating point

Computers store numbers with a decimal point in a format called **floating point**. A `double` is IEEE 754 **binary64**, the same as C's `double`. It has 1 sign bit, 11 exponent bits and 52 fraction bits. The value is ±1.*fraction* × 2^*exponent*, all in binary. It works like scientific notation: 6.02 × 10²³ also has a sign, some digits and an exponent.

You can't write 1/3 exactly as a decimal: 0.333… never ends. In the same way, 0.1 has no exact binary form. Its binary fraction repeats forever, so it has to be cut off and rounded:

<svg width="100%" viewBox="0 0 680 150" xmlns="http://www.w3.org/2000/svg" role="img" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif">
<title>The double 0.1 at the bit level</title>
<desc>A double has a sign bit, 11 exponent bits and 52 fraction bits. For 0.1 the sign is 0, the exponent bits are 01111111011, which stores -4, and the fraction is the repeating pattern 1001, rounded up at the end to 1010.</desc>
<rect x="0" y="0" width="680" height="150" rx="10" fill="#ffffff"/>
<text x="84" y="34" font-size="14" fill="#2C2C2A">0.1 as a double (64 bits)</text>
<text x="104" y="60" font-size="12" fill="#5F5E5A" text-anchor="middle">sign</text>
<text x="189" y="60" font-size="12" fill="#5F5E5A" text-anchor="middle">exponent, 11 bits</text>
<text x="425" y="60" font-size="12" fill="#5F5E5A" text-anchor="middle">fraction, 52 bits</text>
<rect x="84" y="70" width="40" height="28" rx="4" fill="#FAECE7" stroke="#993C1D" stroke-width="1"/>
<text x="104" y="89" font-size="14" font-weight="500" fill="#712B13" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">0</text>
<rect x="128" y="70" width="122" height="28" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="189" y="89" font-size="13" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">01111111011</text>
<rect x="254" y="70" width="342" height="28" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="425" y="89" font-size="13" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">1001 1001 1001 … 1001 1010</text>
<text x="84" y="126" font-size="12" fill="#5F5E5A">the exponent stores -4; the 1001 pattern never ends, so the last bits are rounded up</text>
</svg>

**What to notice:** the stored value is the nearest `double` to 0.1, about 0.1000000000000000055. Every arithmetic operation then rounds its result to the nearest `double` again. Tiny errors appear, and they can add up:

```java
System.out.println(0.1 + 0.2);   // 0.30000000000000004
```

Five things follow from that.

1. **Don't compare computed doubles with `==`.** Compare with a tolerance, a small allowed difference that fits the scale of your numbers, such as `Math.abs(a - b) < 1e-9`.
2. **Printing can hide the error.** `Double.toString` prints the *shortest* decimal that reads back as the same `double` (guaranteed since Java 19). So a value can print as `1.005` while the stored value is slightly less than 1.005. You'll see this cost real money in the worked example.
3. **Whole numbers are exact only up to a limit:** 2⁵³ (9,007,199,254,740,992) for `double`, and 2²⁴ (16,777,216) for `float`. Beyond that, neighboring values are more than 1 apart. That's what the 2⁵³ + 1 example above showed.
4. **There are special values:** `Infinity`, `-Infinity` and `NaN`. `NaN` isn't equal to anything, not even itself (`Double.NaN == Double.NaN` is `false`), so test for it with `Double.isNaN(x)`. Also, `-0.0 == 0.0` is `true`.
5. **Results are identical on every machine.** Since Java 17 (JEP 306), all floating-point arithmetic is strict IEEE 754, so the same code gives bit-identical results everywhere. In C, the compiler may use extra precision or reorder operations (for example with GCC's `-ffast-math`), so results can change with compiler flags.

Use `double` by default. Choose `float` only for huge arrays where memory matters, as in graphics.

## Money

The rule is short: **never use `double` for money.** There are two correct choices instead.

### Choice 1: whole minor units in a `long`

Store cents for dollars and euros, and yen for yen. These are a currency's **minor units**, its smallest amounts. Whole numbers are exact, and each operation is a single CPU instruction.

The price is that you handle two things yourself:

- division and rounding;
- the number of decimals in each currency: 2 for USD and EUR, 0 for JPY, 3 for KWD.

#### Rounding half up with integers only

Integer division always truncates. For non-negative numbers, it throws away a fraction of .1 and a fraction of .9 alike. Often you want to round *half up* instead: .5 or more goes up, and anything less goes down. One trick does it:

```java
long rounded = (a + b / 2) / b;   // round a / b half up, for a ≥ 0 and b > 0
```

Why does it work? Adding half the divisor to `a` is the same as adding 0.5 to the true quotient `a / b`.

- A fraction that was at least .5 becomes at least 1.0, and carries into the whole part.
- A fraction below .5 stays below 1.0, and is truncated away as before.

Here's the trick rounding seconds to whole minutes. The divisor is 60, so half the divisor is 30:

| Seconds `a` | True minutes | Truncated `a / 60` | Rounded `(a + 30) / 60` |
| --- | --- | --- | --- |
| 149 | 2.48 | 2 | 179 / 60 = **2**: below .5, stays down |
| 150 | 2.50 | 2 | 180 / 60 = **3**: exactly .5, goes up |
| 170 | 2.83 | 2 | 200 / 60 = **3** |

Two conditions make it correct:

- **The fraction must still exist when you divide.** If the value is a product divided by something, multiply first, then add half the divisor, then divide. If you divide early, you throw the fraction away before you can round it.
- **The values must be non-negative.** For negative numbers, truncation goes toward zero, so the trick rounds in the wrong direction. The "Going further" section below shows what to do instead.

Write the half as `100 / 2` or `60 / 2`, rather than `50` or `30`. That shows the next reader where the number comes from.

### Choice 2: `BigDecimal`

[`BigDecimal`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/math/BigDecimal.html), from `java.math`, is an exact decimal number of any size. It's an object, not a primitive, so you call methods instead of using operators: `a.add(b)`, `a.multiply(b)`, `a.setScale(2, RoundingMode.HALF_UP)`. Four rules keep you out of trouble.

**1. Build it from a `String`.** Write `new BigDecimal("19.99")`, or `BigDecimal.valueOf(19.99)`. Never write `new BigDecimal(19.99)`. That copies the binary error of the `double` faithfully, and gives you `19.989999999999998436805981327779591083526611328125`.

**2. It's immutable.** A `BigDecimal` never changes after it's created. `a.add(b)` returns a *new* `BigDecimal` and leaves `a` alone. So the first line here does nothing useful:

```java
total.add(price);          // the sum is computed, then thrown away
total = total.add(price);  // keep it
```

In C terms, `add` is a function that returns a new struct, not one that changes yours through a pointer.

**3. Always say how to round.** `new BigDecimal("10").divide(new BigDecimal("4"))` is `2.5`, because the answer is exact. But 10 divided by 3 has no exact decimal answer, so `divide` throws:

```
java.lang.ArithmeticException: Non-terminating decimal expansion; no exact representable decimal result.
```

To avoid that, pass a scale (the number of decimal places to keep) and a `RoundingMode`:

- `HALF_UP` is the rounding you learned at school.
- `HALF_EVEN`, "banker's rounding", sends an exact .5 to the even neighbor. Over millions of operations, rounding errors then don't all drift the same way.

**4. Compare with `compareTo`, not `equals`.** `equals` also compares the **scale**, the number of digits after the point. So `new BigDecimal("1.50").equals(new BigDecimal("1.5"))` is `false`, even though the values are equal.

This bug likes to hide:

- Adding `19.99` to `BigDecimal.ZERO` gives `19.99` with scale 2. An `equals` check against `"19.99"` happens to pass.
- Then someone multiplies by a quantity of `1.0` instead of `1`. The scales add up, the result is `19.990`, and the same check silently returns `false`.

`a.compareTo(b) == 0` compares only the values, and it's right in every case.

### Which one?

```mermaid
flowchart TD
    Q1{"Only adding, subtracting<br/>and splitting, in one currency?"}
    Q1 -- yes --> LC["long minor units<br/>(round with integer tricks)"]
    Q1 -- no --> Q2["Rates, taxes, interest,<br/>currency conversion"]
    Q2 --> BD["BigDecimal for the calculation,<br/>with an explicit RoundingMode"]
    BD --> ST["Round once, then store<br/>the result as long minor units"]
```

**What to notice:** the two choices aren't rivals. Many systems store `long` minor units and calculate with `BigDecimal`. They round once, at a step the business has defined.

## Worked example: a checkout

This program shows the chapter's main ideas side by side. Read the output first, then find the line that produced each surprise.

**Faded version.** It compiles, but five steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output. The exception on the last lines is part of it; your file name and line numbers will differ.

```java run
// File: Checkout.java
import java.math.BigDecimal;      // exact decimal numbers, from the JDK
import java.math.RoundingMode;    // names the rounding rule BigDecimal should use

public class Checkout {
    public static void main(String[] args) {
        // 1. Money as double: three stickers at $0.10
        double total = 0.0;
        for (int i = 0; i < 3; i++) {
            total += 0.10;                                    // 0.10 has no exact binary form; every add rounds
        }
        System.out.println("double total:    " + total);
        System.out.println("equals 0.30?     " + (total == 0.30));

        // 2. The same money as whole cents in a long
        long cents = 0;
        for (int i = 0; i < 3; i++) {
            cents += 10;                                      // whole numbers are exact
        }
        System.out.println("cents total:     " + cents);

        // 3. Integer division
        int returned = 3;
        int sold = 4;
        System.out.println("rate A:          " + returned / sold * 100 + "%");          // 3 / 4 is 0, then 0 * 100
        // TODO 1: this gives 0. Reorder it so that the division comes last.
        var rateB = returned / sold * 100;   // replace this line
        System.out.println("rate B:          " + rateB + "%");                          // 300 / 4 = 75
        // TODO 2: this divides in int, then casts. Cast one operand first.
        System.out.println("rate C:          " + (double) (returned / sold) * 100 + "%");   // replace this line

        // 4. Half price on a $2.01 item: the exact answer is $1.005
        double halfD = 2.01 * 0.5;
        System.out.println("double prints:   " + halfD);                         // shortest text that maps back to the same double
        System.out.println("double x 100:    " + halfD * 100);                   // the real stored value shows
        System.out.println("double rounded:  " + Math.round(halfD * 100) / 100.0);
        // TODO 3: build the exact amount from Strings, not from a double.
        BigDecimal halfB = new BigDecimal(2.01 * 0.5);   // replace this line
        System.out.println("BigDecimal:      " + halfB.setScale(2, RoundingMode.HALF_UP));

        // 5. Overflow
        int units = 50_000;                                   // underscores are only for readability
        int priceCents = 49_999;
        int revenue = units * priceCents;                     // true answer: 2,499,950,000 > Integer.MAX_VALUE
        System.out.println("int revenue:     " + revenue);
        long stillWrong = units * priceCents;                 // multiplied in int, THEN widened to long
        System.out.println("long, int math:  " + stillWrong);
        // TODO 4: make the multiplication itself run in long.
        long right = units * priceCents;   // replace this line
        System.out.println("long math:       " + right);
        // TODO 5: make an overflow throw instead of wrapping.
        int checked = units * priceCents;   // replace this line
        System.out.println("never printed:   " + checked);
    }
}
```

Expected output:

```text
double total:    0.30000000000000004
equals 0.30?     false
cents total:     30
rate A:          0%
rate B:          75%
rate C:          75.0%
double prints:   1.005
double x 100:    100.49999999999999
double rounded:  1.0
BigDecimal:      1.01
int revenue:     -1795017296
long, int math:  -1795017296
long math:       2499950000
Exception in thread "main" java.lang.ArithmeticException: integer overflow
	at java.base/java.lang.Math.multiplyExact(Math.java:992)
	at Checkout.main(Checkout.java:47)
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
// File: Checkout.java
import java.math.BigDecimal;      // exact decimal numbers, from the JDK
import java.math.RoundingMode;    // names the rounding rule BigDecimal should use

public class Checkout {
    public static void main(String[] args) {
        // 1. Money as double: three stickers at $0.10
        double total = 0.0;
        for (int i = 0; i < 3; i++) {
            total += 0.10;                                    // 0.10 has no exact binary form; every add rounds
        }
        System.out.println("double total:    " + total);
        System.out.println("equals 0.30?     " + (total == 0.30));

        // 2. The same money as whole cents in a long
        long cents = 0;
        for (int i = 0; i < 3; i++) {
            cents += 10;                                      // whole numbers are exact
        }
        System.out.println("cents total:     " + cents);

        // 3. Integer division
        int returned = 3;
        int sold = 4;
        System.out.println("rate A:          " + returned / sold * 100 + "%");          // 3 / 4 is 0, then 0 * 100
        var rateB = returned * 100 / sold;                                     // var: the compiler infers int
        System.out.println("rate B:          " + rateB + "%");                          // 300 / 4 = 75
        System.out.println("rate C:          " + (double) returned / sold * 100 + "%"); // the cast applies to returned only, before the /

        // 4. Half price on a $2.01 item: the exact answer is $1.005
        double halfD = 2.01 * 0.5;
        System.out.println("double prints:   " + halfD);                         // shortest text that maps back to the same double
        System.out.println("double x 100:    " + halfD * 100);                   // the real stored value shows
        System.out.println("double rounded:  " + Math.round(halfD * 100) / 100.0);
        BigDecimal halfB = new BigDecimal("2.01").multiply(new BigDecimal("0.5"));   // built from Strings: exact
        System.out.println("BigDecimal:      " + halfB.setScale(2, RoundingMode.HALF_UP));

        // 5. Overflow
        int units = 50_000;                                   // underscores are only for readability
        int priceCents = 49_999;
        int revenue = units * priceCents;                     // true answer: 2,499,950,000 > Integer.MAX_VALUE
        System.out.println("int revenue:     " + revenue);
        long stillWrong = units * priceCents;                 // multiplied in int, THEN widened to long
        System.out.println("long, int math:  " + stillWrong);
        long right = (long) units * priceCents;               // widen one operand first: the multiply runs in long
        System.out.println("long math:       " + right);
        int checked = Math.multiplyExact(units, priceCents);  // overflow becomes an exception instead of a wrap
        System.out.println("never printed:   " + checked);
    }
}
```

Output (the process exits with code 1):

```
double total:    0.30000000000000004
equals 0.30?     false
cents total:     30
rate A:          0%
rate B:          75%
rate C:          75.0%
double prints:   1.005
double x 100:    100.49999999999999
double rounded:  1.0
BigDecimal:      1.01
int revenue:     -1795017296
long, int math:  -1795017296
long math:       2499950000
Exception in thread "main" java.lang.ArithmeticException: integer overflow
	at java.base/java.lang.Math.multiplyExact(Math.java:992)
	at Checkout.main(Checkout.java:47)
```

Look again at three things:

- **`double prints: 1.005`** is the dangerous one. The value looks right in logs and in the debugger, but it's stored as 1.00499999…. So rounding goes *down*, and the customer is charged $1.00 instead of $1.01. The `BigDecimal` built from Strings holds exactly 1.005, so it rounds correctly.
- **`long, int math: -1795017296`.** The variable is a `long`, but both operands are `int`s. The multiply ran in `int` and wrapped before the widening. That's Rule 1 again.
- **The stack trace.** The exception was thrown inside the JDK's `Math.multiplyExact`. The first frame in your own code is `Checkout.main`, line 47. That's the line to look at.

</details>

## Case study 1: payroll, or why the order of operations matters

A worker did three shifts and earns $25.50 an hour. The minutes are `int`s, and the rate is a `long` in cents:

```java run
// File: Payroll.java
public class Payroll {
    public static void main(String[] args) {
        int[] shiftMinutes = {480, 495, 512};    // three shifts, in minutes
        long rateCents = 2_550;                   // $25.50 an hour, as whole cents

        int totalMinutes = 0;
        for (int i = 0; i < shiftMinutes.length; i++) {
            totalMinutes += shiftMinutes[i];
        }
        System.out.println("total minutes:      " + totalMinutes);

        int avgInt = totalMinutes / shiftMinutes.length;                    // int / int: the fraction is dropped
        System.out.println("average (int):      " + avgInt);

        double avgDouble = (double) totalMinutes / shiftMinutes.length;     // cast first, so the / runs in double
        System.out.println("average (double):   " + avgDouble);

        long payDivideFirst = totalMinutes / 60 * rateCents;                // 1487 / 60 = 24 whole hours: 47 minutes lost
        System.out.println("pay, divide first:  " + payDivideFirst + " cents");

        long payDivideLast = totalMinutes * rateCents / 60;                 // int * long runs in long; divide last
        System.out.println("pay, divide last:   " + payDivideLast + " cents");

        long payRounded = (totalMinutes * rateCents + 60 / 2) / 60;         // add half the divisor, then divide
        System.out.println("pay, rounded:       " + payRounded + " cents");
    }
}
```

Output:

```
total minutes:      1487
average (int):      495
average (double):   495.6666666666667
pay, divide first:  61200 cents
pay, divide last:   63197 cents
pay, rounded:       63198 cents
```

**Dividing first cost the worker $19.97.** `1487 / 60` is 24 whole hours, so the leftover 47 minutes vanish before the multiply. Let's check the numbers:

- Those 47 minutes are worth 47 × 2550 / 60 = 1997.5 cents.
- The gap between the two results is 63,197 − 61,200 = 1,997 cents. (The half cent is missing because 63,197 is itself truncated from 63,197.5.)

Multiplying first keeps the fraction alive until the very last step.

**The divide-last line avoids `int` overflow, and it's worth seeing why.** `totalMinutes * rateCents` is an `int` times a `long`, so Rule 1 promotes the multiply to `long`. If `rateCents` had been an `int`, the multiply would have run in `int`. With these numbers, 3,791,850 would still fit. With a year of minutes and a higher rate, it wouldn't.

**The rounded line** is the half-up trick: multiply first, add half the divisor, then divide. The true pay is 63,197.5 cents, and it rounds up to 63,198.

## Case study 2: splitting a bill without losing a cent

Here's a more realistic task. A group shares a restaurant bill, plus a tip. Split it exactly to the cent, with `long` arithmetic only. The rules:

1. The tip is `billCents × tipPercent / 100`, rounded half up.
2. The total is the bill plus the tip.
3. The shares must add up to *exactly* the total. When it doesn't divide evenly, the first people pay one extra cent each.
4. Overflow must be an error, never a wrap.

### A natural first attempt

```java
public class BillSplitFirstTry {

    static void calculate(long billCents, long tipPercent, long people) {
        long tip = Math.addExact(Math.multiplyExact(billCents, tipPercent), 50L) / 100L;
        long total = Math.addExact(billCents, tip);
        long shares = Math.divideExact(total, people);
        System.out.println("tip: " + tip + " total: " + total + " shares: " + shares);
    }

    public static void main(String[] args) {
        calculate(10_000L, 15, 3);
        calculate(10_000L, 10, 4);
        calculate(999L, 15, 1);
        calculate(Long.MAX_VALUE / 10, 15, 2);
    }
}
```

```
tip: 1500 total: 11500 shares: 3833
tip: 1000 total: 11000 shares: 2750
tip: 150 total: 1149 shares: 1149
Exception in thread "main" java.lang.ArithmeticException: long overflow
	at java.base/java.lang.Math.multiplyExact(Math.java:1032)
	at BillSplitFirstTry.calculate(BillSplitFirstTry.java:4)
	at BillSplitFirstTry.main(BillSplitFirstTry.java:14)
```

A lot of this is right:

- The tip rounds half up. For the $9.99 bill, the true tip is 149.85 cents, and it becomes 150.
- Every multiply and add is checked. The huge bill in the last run throws `long overflow` instead of producing nonsense.

But look at the first run. Three people paying 3,833 cents each pay 11,499 cents in total, one cent short of 11,500. And nothing on screen says so. With one `shares` number and no check, the lost cent is invisible. You find it only by doing the multiplication yourself.

`Math.divideExact` doesn't help here. As the overflow section explained, "exact" means *no overflow*. It truncates just like `/`.

### Integer division gives you two numbers

For any non-negative total and any positive number of people:

```
total = base × people + extra,    where 0 ≤ extra < people

base  = total / people     (the quotient)
extra = total % people     (the remainder)
```

`/` on its own gives you only `base`. `base × people` then comes up short by exactly `extra` cents. That's the missing cent.

**Think of dealing cards.** You deal 11,500 cards to 3 players, and in each round every player gets one card. After 3,833 rounds, one card is left. That's not enough for another full round, so the first player takes it.

<svg width="100%" viewBox="0 0 680 250" xmlns="http://www.w3.org/2000/svg" role="img" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif">
<title>Splitting 11,500 cents among 3 people</title>
<desc>Each of the three people gets a base share of 3,833 cents. One cent is left over, and it goes to person 1, who pays 3,834. The shares add up to 3,834 plus 3,833 plus 3,833, which is 11,500.</desc>
<rect x="0" y="0" width="680" height="250" rx="10" fill="#ffffff"/>
<text x="40" y="34" font-size="14" font-weight="500" fill="#2C2C2A">11,500 cents among 3 people: base = 11,500 / 3 = 3,833, extra = 11,500 % 3 = 1</text>
<text x="40" y="78" font-size="13" fill="#2C2C2A">person 1</text>
<rect x="120" y="58" width="380" height="32" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="310" y="79" font-size="13" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">base 3,833</text>
<rect x="506" y="58" width="56" height="32" rx="4" fill="#E1F5EE" stroke="#0F6E56" stroke-width="1"/>
<text x="534" y="79" font-size="13" font-weight="500" fill="#085041" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">+1</text>
<text x="640" y="79" font-size="13" fill="#2C2C2A" text-anchor="end" font-family="ui-monospace, Menlo, Consolas, monospace">3,834</text>
<text x="40" y="122" font-size="13" fill="#2C2C2A">person 2</text>
<rect x="120" y="102" width="380" height="32" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="310" y="123" font-size="13" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">base 3,833</text>
<text x="640" y="123" font-size="13" fill="#2C2C2A" text-anchor="end" font-family="ui-monospace, Menlo, Consolas, monospace">3,833</text>
<text x="40" y="166" font-size="13" fill="#2C2C2A">person 3</text>
<rect x="120" y="146" width="380" height="32" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="310" y="167" font-size="13" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">base 3,833</text>
<text x="640" y="167" font-size="13" fill="#2C2C2A" text-anchor="end" font-family="ui-monospace, Menlo, Consolas, monospace">3,833</text>
<line x1="120" y1="196" x2="640" y2="196" stroke="#B4B2A9" stroke-width="1"/>
<text x="40" y="222" font-size="13" fill="#2C2C2A">sum</text>
<text x="640" y="222" font-size="13" font-weight="500" fill="#2C2C2A" text-anchor="end" font-family="ui-monospace, Menlo, Consolas, monospace">3,833 × 3 + 1 = 11,500</text>
</svg>

**What to notice:** nothing is rounded anywhere. Everyone pays `base`, and the `extra` leftover cents are handed out one each. The sum is `base × people + extra`, which is the total by definition.

### Why the remainder is always less than the divisor

Could `extra` ever equal `people`, so that everyone would need to pay one more? It can't. The remainder is what's left after everyone has received as much as possible. Dealing continues while at least `people` cents remain, because that's enough for one more full round. It stops only when fewer than `people` are left.

Watch what happens as the total grows, split among 4 people:

| `total` | `total / 4` (`base`) | `total % 4` (`extra`) | check: `base × 4 + extra` |
| --- | --- | --- | --- |
| 8 | 2 | 0 | 8 |
| 9 | 2 | 1 | 9 |
| 10 | 2 | 2 | 10 |
| 11 | 2 | 3 | 11 |
| **12** | **3** | **0** | 12 |
| 13 | 3 | 1 | 13 |

The remainder never reaches 4. At the moment it would, `base` steps up from 2 to 3, and the remainder starts again at 0. It cycles through 0, 1, 2, 3, which is 0 to `people - 1`. So there are always enough people to take one leftover cent each.

This holds for a non-negative total. For a negative one, `%` takes the sign of the left operand (Rule 2), so the remainder runs from `-(people - 1)` to 0. For example, `-11 % 4` is `-3`. A bill is never negative, but the total of a refund can be.

### Who gets the extra cents?

The first `extra` people pay `base + 1`, and everyone else pays `base`. How do you write that as a condition? If the loop numbers people from 1, then "the first `extra` people" are persons 1, 2, …, `extra`. That's every person with `person <= extra`. There are exactly `extra` such numbers, so exactly `extra` people pay one more cent.

Two traces make it concrete. First, the bill above: 11,500 cents among 3, so `base = 3833` and `extra = 1`.

| `person` | `person <= extra`? | `share` | running `sum` |
| --- | --- | --- | --- |
| 1 | 1 <= 1: yes | 3834 | 3834 |
| 2 | 2 <= 1: no | 3833 | 7667 |
| 3 | 3 <= 1: no | 3833 | 11500 |

Then a case with more leftovers: 11 cents among 4, so `base = 2` and `extra = 3`.

| `person` | `person <= extra`? | `share` | running `sum` |
| --- | --- | --- | --- |
| 1 | 1 <= 3: yes | 3 | 3 |
| 2 | 2 <= 3: yes | 3 | 6 |
| 3 | 3 <= 3: yes | 3 | 9 |
| 4 | 4 <= 3: no | 2 | 11 |

When `extra` is 0, as with 11,000 cents among 4, `person <= 0` is never true for a person numbered from 1. So everyone pays `base`.

**The `<=` depends on counting from 1.** C loops usually count from 0. A loop like that numbers the first `extra` people `0` to `extra - 1`, so the condition becomes `person < extra`. If you mix the two, a 0-based loop with `<=`, one person too many pays an extra cent.

**Who pays the extra cent is a business rule, not arithmetic.** "The first people" is one choice. Payment systems also give it to the last person, or to the person who owns the bill. The arithmetic guarantees only that the sum is right.

### The working version

```java
public class BillSplit {

    static String dollars(long cents) {
        return String.format("$%d.%02d", cents / 100, cents % 100);  // 3834 → "$38.34" (for cents ≥ 0)
    }

    static void calculate(long billCents, long tipPercent, long people) {
        long tip = Math.addExact(Math.multiplyExact(billCents, tipPercent), 100 / 2) / 100;  // half up
        long total = Math.addExact(billCents, tip);

        long base = total / people;          // what everyone pays at least
        long extra = total % people;         // cents left over: always 0 .. people - 1

        System.out.println("tip " + dollars(tip) + ", total " + dollars(total) + ", " + people + " people");
        long sum = 0;                        // re-add the shares, so the output proves the split
        for (long person = 1; person <= people; person++) {   // the loop visits everyone
            long share = base;
            if (person <= extra) {           // persons 1 .. extra pay one more cent each
                share = share + 1;
            }
            sum = Math.addExact(sum, share);
            System.out.println("  person " + person + ": " + dollars(share));
        }
        System.out.println("  check: " + dollars(sum) + (sum == total ? " = total" : " != total"));
    }

    public static void main(String[] args) {
        calculate(10_000L, 15, 3);
        calculate(10_000L, 10, 4);
        calculate(999L, 15, 1);
        calculate(Long.MAX_VALUE / 10, 15, 2);
    }
}
```

Output (the process exits with code 1):

```
tip $15.00, total $115.00, 3 people
  person 1: $38.34
  person 2: $38.33
  person 3: $38.33
  check: $115.00 = total
tip $10.00, total $110.00, 4 people
  person 1: $27.50
  person 2: $27.50
  person 3: $27.50
  person 4: $27.50
  check: $110.00 = total
tip $1.50, total $11.49, 1 people
  person 1: $11.49
  check: $11.49 = total
Exception in thread "main" java.lang.ArithmeticException: long overflow
	at java.base/java.lang.Math.multiplyExact(Math.java:1032)
	at BillSplit.calculate(BillSplit.java:8)
	at BillSplit.main(BillSplit.java:31)
```

The `?:` in the check line is the conditional operator: "if this is true, use the first value; otherwise use the second". It works exactly as in C.

The program prints "1 people", which isn't good English. Fixing singular and plural is a small exercise: try it before you open the answer.

<details>
<summary>Answer: singular and plural</summary>

```java run
public class BillSplit {

    static String dollars(long cents) {
        return String.format("$%d.%02d", cents / 100, cents % 100);  // 3834 → "$38.34" (for cents ≥ 0)
    }

    static String countOf(long people) {
        return people + (people == 1 ? " person" : " people");   // == 1, not <= 1: it's "0 people"
    }

    static void calculate(long billCents, long tipPercent, long people) {
        long tip = Math.addExact(Math.multiplyExact(billCents, tipPercent), 100 / 2) / 100;  // half up
        long total = Math.addExact(billCents, tip);

        long base = total / people;          // what everyone pays at least
        long extra = total % people;         // cents left over: always 0 .. people - 1

        System.out.println("tip " + dollars(tip) + ", total " + dollars(total) + ", " + countOf(people));
        long sum = 0;                        // re-add the shares, so the output proves the split
        for (long person = 1; person <= people; person++) {   // the loop visits everyone
            long share = base;
            if (person <= extra) {           // persons 1 .. extra pay one more cent each
                share = share + 1;
            }
            sum = Math.addExact(sum, share);
            System.out.println("  person " + person + ": " + dollars(share));
        }
        System.out.println("  check: " + dollars(sum) + (sum == total ? " = total" : " != total"));
    }

    public static void main(String[] args) {
        calculate(10_000L, 15, 3);
        calculate(10_000L, 10, 4);
        calculate(999L, 15, 1);
    }
}
```

```
tip $15.00, total $115.00, 3 people
  person 1: $38.34
  person 2: $38.33
  person 3: $38.33
  check: $115.00 = total
tip $10.00, total $110.00, 4 people
  person 1: $27.50
  person 2: $27.50
  person 3: $27.50
  person 4: $27.50
  check: $110.00 = total
tip $1.50, total $11.49, 1 person
  person 1: $11.49
  check: $11.49 = total
```

Only the wording changed, so it gets its own small method. This version leaves out the overflow call, so that the program finishes normally.

</details>

**Why add up `sum` at all,** when you could just print `total`? Because the point of the check line is **proof**. It's what a cashier does when they count your change back to you. The output shows that the split is exact, instead of asking the reader to trust it. If someone later breaks the `if`, the check line prints `!= total` straight away. (`sum` can't actually overflow here, since it never exceeds `total`. The `addExact` is a defensive habit.)

### Edge cases worth thinking about

Good code reviews ask what happens at the edges. This program has three:

- **Nobody at the table.** With `people == 0`, the line `long base = total / people;` throws `ArithmeticException: / by zero`. Check for it before you divide, as the next case study does.
- **Negative amounts.** `dollars` and the rounding trick both assume `cents ≥ 0`, because `/` and `%` truncate toward zero. Real runs show the damage:

  ```
  dollars(-105)                   →  $-1.-5     (-105 % 100 is -5, and %02d prints -5 as "-5")
  dollars(-5)                     →  $0.-5      (-5 / 100 is 0, so the dollar part loses its minus sign)
  (-105 * 15 + 100 / 2) / 100     →  -15        (the true tip is -15.75, which should round to -16)
  ```

- **A negative number of people.** The loop never runs, `sum` stays 0, and the check line prints `!= total`. The result is wrong, but the check line catches it.

## Case study 3: a payment plan, and picking the last *k*

A shop sells an item on a payment plan. The rules are the same as for the bill split, with a fee in place of the tip and two changes:

- If `months` is below 1, the program must print `months must be at least 1` instead of dividing.
- If the total doesn't divide evenly, the **last** months each pay one extra cent.

### A first attempt

```java
        long base = total / months;
        long extra = total % months;
        long sum = 0;

        for (int month = 1; month <= extra; month++) {
            long share = base;
            if (month <= extra) {
                share = share + 1;
            }
            sum = Math.addExact(sum, share);
            System.out.println("Month " + month + ": " + dollars(share));
        }
        System.out.println("Check: " + dollars(sum) + (sum == total ? " = total" : " != total"));
```

For a $200.00 item with a 3% fee over 6 months, and a $9.99 item with no fee over 4 months:

```
Month 1: $34.34
Month 2: $34.34
Check: $68.68 != total
Month 1: $2.50
Month 2: $2.50
Month 3: $2.50
Check: $7.50 != total
months must be at least 1
```

Some of it works. The guard does its job, and the fee and the total are right: `$34.34` is the share for a total of 20,600 cents, which is exactly 20,000 + 600.

The check line proves its worth immediately. Both runs print `!= total`, so the program reports its own bug.

Here's what the first run actually did. The total was 20,600 among 6 months, so `base = 3433` and `extra = 2`:

| `month` | loop test `month <= extra` | `if` test `month <= extra` | `share` |
| --- | --- | --- | --- |
| 1 | runs | yes | 3434 |
| 2 | runs | yes | 3434 |
| 3 | stops | | |

Two separate things went wrong:

1. **The loop runs only `extra` times, not once per month.** Its test compares `month` with `extra` instead of `months`. That's why there are 2 lines instead of 6, and 3 instead of 4.
2. **Even if the loop printed every month, the wrong months would pay extra.** `month <= extra` picks months 1 and 2, the *first* ones. The task asks for the *last* ones.

Both bugs come from the same place: one variable, `extra`, was doing two jobs. Keep them apart. **The loop counts the months; the `if` picks the months that pay extra.**

What would have caught this sooner? A full prediction, written *before* running the program: "six lines, the last two at $34.34". Next to that, a two-line output looks wrong at a glance. Without a written prediction, almost any output looks plausible.

### Seats in a cinema row

Picking "the last *k*" out of a numbered row is a counting question, not a money question. Picture a cinema row with seats 1 to 6, where the last 2 are reserved. The reserved seats are 5 and 6, not 1 and 2.

To find the first reserved seat, count the free ones. 6 − 2 = 4 seats are free, so the reserved block starts right after them, at seat 4 + 1 = 5.

In general, the last *k* of positions 1 to *n* are *n* − *k* + 1, …, *n*. That's exactly *k* numbers. So the test is `position >= n - k + 1`, which is the same as `position > n - k`.

If you count from 0 instead, every position moves down by one, and so does the start of the block. The last *k* of positions 0 to *n* − 1 start at *n* − *k*:

<svg width="100%" viewBox="0 0 680 220" xmlns="http://www.w3.org/2000/svg" role="img" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif">
<title>The last k of n positions, counting from 1 and from 0</title>
<desc>Six positions with k equal to 2. Counting from 1, positions 5 and 6 are highlighted and the first highlighted one is n minus k plus 1, which is 5. Counting from 0, positions 4 and 5 are highlighted and the first highlighted one is n minus k, which is 4.</desc>
<rect x="0" y="0" width="680" height="220" rx="10" fill="#ffffff"/>
<text x="40" y="32" font-size="14" font-weight="500" fill="#2C2C2A">Counting from 1 (n = 6, k = 2)</text>
<rect x="40" y="46" width="56" height="40" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="68" y="71" font-size="14" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">1</text>
<rect x="104" y="46" width="56" height="40" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="132" y="71" font-size="14" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">2</text>
<rect x="168" y="46" width="56" height="40" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="196" y="71" font-size="14" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">3</text>
<rect x="232" y="46" width="56" height="40" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="260" y="71" font-size="14" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">4</text>
<rect x="296" y="46" width="56" height="40" rx="4" fill="#E1F5EE" stroke="#0F6E56" stroke-width="1"/>
<text x="324" y="71" font-size="14" font-weight="500" fill="#085041" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">5</text>
<rect x="360" y="46" width="56" height="40" rx="4" fill="#E1F5EE" stroke="#0F6E56" stroke-width="1"/>
<text x="388" y="71" font-size="14" font-weight="500" fill="#085041" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">6</text>
<text x="436" y="64" font-size="12" fill="#5F5E5A">first extra = n − k + 1 = 5</text>
<text x="436" y="82" font-size="12" fill="#5F5E5A" font-family="ui-monospace, Menlo, Consolas, monospace">month &gt;= months - extra + 1</text>
<text x="40" y="128" font-size="14" font-weight="500" fill="#2C2C2A">Counting from 0 (n = 6, k = 2)</text>
<rect x="40" y="142" width="56" height="40" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="68" y="167" font-size="14" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">0</text>
<rect x="104" y="142" width="56" height="40" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="132" y="167" font-size="14" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">1</text>
<rect x="168" y="142" width="56" height="40" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="196" y="167" font-size="14" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">2</text>
<rect x="232" y="142" width="56" height="40" rx="4" fill="#F1EFE8" stroke="#5F5E5A" stroke-width="1"/>
<text x="260" y="167" font-size="14" fill="#2C2C2A" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">3</text>
<rect x="296" y="142" width="56" height="40" rx="4" fill="#E1F5EE" stroke="#0F6E56" stroke-width="1"/>
<text x="324" y="167" font-size="14" font-weight="500" fill="#085041" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">4</text>
<rect x="360" y="142" width="56" height="40" rx="4" fill="#E1F5EE" stroke="#0F6E56" stroke-width="1"/>
<text x="388" y="167" font-size="14" font-weight="500" fill="#085041" text-anchor="middle" font-family="ui-monospace, Menlo, Consolas, monospace">5</text>
<text x="436" y="160" font-size="12" fill="#5F5E5A">first extra = n − k = 4</text>
<text x="436" y="178" font-size="12" fill="#5F5E5A" font-family="ui-monospace, Menlo, Consolas, monospace">month &gt;= months - extra</text>
</svg>

**What to notice:** the highlighted block is the same two seats in both rows; only the labels moved. Counting from 0 drops the `+ 1`, just as the loop test changes from `<=` to `<`. You may know the same pair from C: `for (i = 1; i <= n; i++)` against `for (i = 0; i < n; i++)`.

Applied to the payment plan, *n* is `months` and *k* is `extra`:

| Plan | `months` | `extra` | first extra month = `months - extra + 1` | months that pay extra |
| --- | --- | --- | --- | --- |
| $200.00 + 3%, 6 months | 6 | 2 | 5 | 5, 6 |
| $9.99, 4 months | 4 | 3 | 2 | 2, 3, 4 |
| any even split | n | 0 | n + 1 | none, since no month reaches n + 1 |

### The working version

Here's the whole method as a flowchart:

```mermaid
flowchart TD
    G{"months < 1?"} -- yes --> M["print 'months must be at least 1'<br/>and return"]
    G -- no --> F["fee = (price × feePercent + 100 / 2) / 100"]
    F --> T["total = price + fee"]
    T --> Q["base = total / months<br/>extra = total % months"]
    Q --> L{"next month?<br/>month = 1 .. months"}
    L -- yes --> P{"month ≥ months − extra + 1?"}
    P -- yes --> S1["share = base + 1"]
    P -- no --> S2["share = base"]
    S1 --> C["sum += share, print it"]
    S2 --> C
    C --> L
    L -- "no, all done" --> K["print the check: sum == total?"]
```

**What to notice:**

- The guard comes first, so nothing below it can ever divide by zero.
- The loop's question ("next month?") is separate from the `if`'s question ("does this one pay extra?").

```java run
public class Installments {

    static String dollars(long cents) {
        return String.format("$%d.%02d", cents / 100, cents % 100);   // for cents ≥ 0
    }

    static void calculate(long priceCents, long feePercent, long months) {
        if (months < 1) {                        // guard first: nothing below may run with 0 months
            System.out.println("months must be at least 1");
            return;
        }
        long fee = Math.addExact(Math.multiplyExact(priceCents, feePercent), 100 / 2) / 100;  // half up
        long total = Math.addExact(priceCents, fee);

        long base = total / months;              // what every month pays at least
        long extra = total % months;             // leftover cents: 0 .. months - 1

        long firstExtraMonth = months - extra + 1;          // the last `extra` months: firstExtraMonth .. months
        long sum = 0;
        for (long month = 1; month <= months; month++) {    // the loop visits EVERY month
            long share = base;
            if (month >= firstExtraMonth) {      // the if picks the months that pay extra
                share = share + 1;
            }
            sum = Math.addExact(sum, share);
            System.out.println("Month " + month + ": " + dollars(share));
        }
        System.out.println("Check: " + dollars(sum) + (sum == total ? " = total" : " != total"));
    }

    public static void main(String[] args) {
        calculate(20_000L, 3, 6);
        calculate(999L, 0, 4);
        calculate(500L, 10, 0);
    }
}
```

Output:

```
Month 1: $34.33
Month 2: $34.33
Month 3: $34.33
Month 4: $34.33
Month 5: $34.34
Month 6: $34.34
Check: $206.00 = total
Month 1: $2.49
Month 2: $2.50
Month 3: $2.50
Month 4: $2.50
Check: $9.99 = total
months must be at least 1
```

And here's the 0-based version of the loop, for 5 months with 2 extra cents:

```java
for (long month = 0; month < months; month++) {     // visits 0 .. months - 1
    if (month >= months - extra) {                   // the last `extra` positions start at months - extra
        System.out.println("position " + month + " pays extra");
    }
}
```

```
position 3 pays extra
position 4 pays extra
```

It picks exactly two positions, the last two of 0 to 4.

## Going further: negative amounts and banker's rounding

The integer tricks in this chapter assume non-negative amounts and half-up rounding. Refunds and accounting rules break both assumptions. This section shows how to handle each one. You can skip it on a first read.

### First, decide what "half up" means for a negative number

For -2.5, there are two reasonable answers. Which one is right is a business decision:

- **Away from zero, giving -3.** `BigDecimal`'s `RoundingMode.HALF_UP` does this, and it's usually what people mean by "half up".
- **Toward positive infinity, giving -2.** `Math.round` does this. `RoundingMode` has no mode with exactly this behavior.

A real run shows the common modes side by side:

| Value | `HALF_UP` | `HALF_DOWN` | `HALF_EVEN` | `Math.round` |
| --- | --- | --- | --- | --- |
| 2.4 | 2 | 2 | 2 | 2 |
| 2.5 | 3 | 2 | **2** | 3 |
| 2.6 | 3 | 3 | 3 | 3 |
| 3.5 | 4 | 3 | **4** | 4 |
| -2.5 | **-3** | -2 | -2 | **-2** |

Only exact halves differ. `HALF_EVEN` sends 2.5 down and 3.5 up, always to the even neighbor.

### Rounding negatives with `long`s

- **Away from zero:** split off the sign, round the absolute value (the number without its sign) with `(a + b / 2) / b`, then put the sign back. Use `Math.absExact` for the absolute value, because `Math.abs(Long.MIN_VALUE)` stays negative.
- **Toward positive infinity:** `Math.floorDiv(a + b / 2, b)` does it in one step, because `floorDiv` rounds down instead of toward zero. Take the -15.75-cent tip from the edge cases. `(-1575 + 50) / 100` truncates to `-15`, while `Math.floorDiv(-1575 + 50, 100)` gives the correct `-16`.
- **Formatting:** print the sign yourself, then format the absolute value with `"$%d.%02d"`. That fixes both `$-1.-5` and `$0.-5`.

### Banker's rounding with `long`s

`HALF_EVEN` needs both halves of the division again. For a non-negative `a`, compute `q = a / b` and `r = a % b`, then compare twice the remainder with the divisor:

- `2 × r < b`: below half, so keep `q`.
- `2 × r > b`: above half, so use `q + 1`.
- `2 × r == b`: exactly half, so pick whichever of `q` and `q + 1` is even.

### What production code does

With negatives, banker's rounding or several rounding steps, hand-written `long` tricks become a source of bugs of their own. Use `BigDecimal` with an explicit `RoundingMode` for the calculation, and store the result as `long` minor units. The [`RoundingMode` API docs](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/math/RoundingMode.html) explain each mode with a table of examples.

## In production

Number bugs rarely announce themselves in testing. They wait for scale, or for time.

**Every counter of time overflows eventually, so work out when.**

- **The Boeing 787, 2015.** Its generator control units counted 10-millisecond ticks in a signed 32-bit counter. 2³¹ ticks is 2³¹ / 100 / 86,400 ≈ 248 days. After that, the units could shut down, and the aircraft could lose its AC electrical power. In 2015, the FAA ordered airlines to power-cycle them regularly.
- **Milliseconds in an `int`** run out after 24.8 days, by the same arithmetic.
- **Unix seconds in a signed 32-bit number** run out on 19 January 2038, the "Y2038 problem".

That's why `System.currentTimeMillis()` returns a `long`.

**The binary search midpoint.** `int mid = (low + high) / 2;` overflows once `low + high` passes 2³¹ − 1. That can happen with arrays of over about a billion elements. With `low = 1,500,000,000` and `high = 2,000,000,000`, it gives `-397483648`. This bug sat in the JDK's own `Arrays.binarySearch` for years, until Joshua Bloch wrote it up in 2006 ("Nearly All Binary Searches and Mergesorts are Broken"). There are two fixes, `low + (high - low) / 2` and `(low + high) >>> 1`. Both give `1750000000`.

**YouTube's view counter** was a signed 32-bit integer. In December 2014, "Gangnam Style" approached 2,147,483,647 views, and YouTube moved to 64-bit counters.

**Ariane 5, 1996.** About 37 seconds after the start of the rocket's first launch, its software converted a 64-bit floating-point value into a 16-bit signed integer. The value didn't fit, nothing handled the error, and the rocket was lost. A Java `(short)` cast would have produced a wrong number silently instead of failing. The symptom would differ, but the root cause is the same: a narrowing nobody checked.

**Hash partitioning.** Suppose you spread keys over *n* servers with `Math.abs(key.hashCode()) % n`. (A **hash code** is a number computed from an object's contents.) It works for months, until a key hashes to `Integer.MIN_VALUE`:

- `Math.abs` leaves it negative, `% 10` gives `-8`, and the code crashes on a negative array index.
- `Math.floorMod(h, n)` gives `2`, a valid index. So does `(h & 0x7fffffff) % n`, though it may pick a different valid index.

**Cost.** Primitive arithmetic happens in CPU registers, one instruction per operation. Every `BigDecimal` operation creates a new object, and multiplying works through the digits in a loop. That doesn't matter at a checkout. It does matter in a numeric loop over millions of values.

## Common traps, and the habit that avoids each

| Trap | What happens | The habit that avoids it |
| --- | --- | --- |
| Widening after the multiply: `long x = a * b;` with `int`s | the multiply wraps in `int` before the widening | Widen one operand first: `(long) a * b`, or `24L * …` for constants |
| Dividing before multiplying | the fraction is lost early (1,997 cents in the payroll case) | Multiply first, divide last |
| Giving everyone `total / n` | the remainder disappears and the shares come up short | Pair `/` with `%`, and deal the remainder out one cent at a time |
| Expecting `Math.divideExact` to keep the remainder | it truncates exactly like `/` | Read "exact" as "no overflow"; take the remainder with `%` |
| Using the "how many get extra" number as the loop bound | the loop runs `extra` times instead of once per position | The loop counts all *n*; the `if` picks the *k* |
| Picking the first *k* when the task says the last *k*, or being off by one | the wrong people pay, or one too many do | Write the positions out for a small case: the last *k* of 1..*n* start at *n* − *k* + 1, of 0..*n* − 1 at *n* − *k* |
| Explaining a condition with a nearby but different fact | a condition can look justified without being understood | Say which positions the condition is true for, then count them |
| Running code without a written prediction | an obviously wrong output, such as 2 lines instead of 6, looks plausible | Write the full predicted output first, then compare line by line |
| No check line | a lost cent is invisible on screen | Re-add the parts and print whether they equal the whole |
| Trusting a printed `double` | `1.005` prints but is stored below 1.005, so it rounds down | Use `long` cents or `BigDecimal` for money |
| `new BigDecimal(0.1)` | copies the binary error exactly | Use `new BigDecimal("0.1")` or `BigDecimal.valueOf(0.1)` |
| `total.add(price);` on its own | `BigDecimal` is immutable, so the sum is thrown away | `total = total.add(price);` |
| `equals` on `BigDecimal` | `19.99` and `19.990` are not `equals` | `a.compareTo(b) == 0` |
| `Math.round(x * 100) / 100` | `Math.round` returns a `long`, so this is integer division again: 3.14159 becomes `3` | Divide by `100.0` |
| `==` on computed doubles, or `x == Double.NaN` | `0.1 * 3 == 0.3` is `false`; `NaN` equals nothing | Compare with a tolerance; use `Double.isNaN` |
| A leading zero, as in `int code = 010;` | it's octal, so `code` is 8 | Zip codes, phone numbers and padded IDs are text, not numbers |
| `Math.abs(h) % n` | negative for `Integer.MIN_VALUE` | `Math.floorMod(h, n)` |
| Integer rounding and formatting on negative amounts | `$-1.-5`, `$0.-5`, and -15 where -16 is right | Handle the sign separately, or use `BigDecimal` |
| Dividing by a count nobody checked | `ArithmeticException: / by zero` | Guard the input first, before any division |
| Treating bytes from files and sockets as 0-255 | `0xFF` arrives as `-1` | Mask with `b & 0xFF` |

## What interviewers ask

Try to answer each one out loud, in a sentence or two:

- "Why is `0.1 + 0.2` not `0.3`?"
- "How do you represent money in Java, and why?"
- "What happens on integer overflow in Java? And in C?"
- "Why does `long x = a * b` still overflow?"
- "What's `(int) 3.99`? `(int) -3.99`? `(byte) 200`?"
- "What's the difference between `>>` and `>>>`?"
- "Why not `new BigDecimal(0.1)`? Should you use `equals` or `compareTo`?"
- "Split $100 three ways so that it adds up exactly."
- "Find the bug in this binary search."
- "Why might `Math.abs(x.hashCode()) % n` crash in production?"

## Things to remember

These are the points worth knowing by heart. Each heading below is a question to yourself. Say or write
down what you remember about it, then open it and compare.

A ★ marks what suits a **memory palace**: you picture each item at a spot along a route you know well,
such as the rooms of your home. It works best for lists, numbers, ordered steps and names. The
[index page](/synapse/from-bytes-to-backends/index) has a simple plan for coming back to these lists.

<details>
<summary><strong>Definitions:</strong> primitive and reference variable, widening and narrowing, numeric promotion, overflow, minor units, scale</summary>

- **Primitive variable:** holds the value itself. **Reference variable:** holds an arrow to an object on the heap.
- **Widening:** converting to a type with a larger range. It's automatic. **Narrowing:** the other direction. It needs a cast.
- ★ **Binary numeric promotion:** before an operator runs, both operands become `double`, else `float`, else `long`, else `int`.
- **Overflow:** the true answer doesn't fit. Java keeps the low 32 bits (`int`) or 64 bits (`long`) and says nothing.
- **Minor units:** the smallest units of a currency, such as cents, yen or fils, kept as whole numbers in a `long`.
- **Scale (`BigDecimal`):** the number of digits after the decimal point.

</details>

<details>
<summary><strong>Numbers:</strong> the size of each type, three ranges, how far whole numbers stay exact</summary>

- ★ Sizes in bits: `byte` 8, `short` 16, `int` 32, `long` 64, `float` 32, `double` 64, `char` 16 (unsigned).
- ★ Ranges: `byte` is -128 to 127, `int` is about ±2.1 billion, and `long` is about ±9.2 × 10¹⁸.
- ★ A `double` holds whole numbers exactly up to 2⁵³, and a `float` up to 2²⁴.

</details>

<details>
<summary><strong>Rules:</strong> result types, division, shifts, checked arithmetic, <code>NaN</code>, money</summary>

- The operand types decide the result type. The variable on the left has no say.
- `byte`, `short` and `char` become `int` before any arithmetic, so `'A' + 1` is 66.
- Integer division truncates toward zero, and `%` takes the sign of the left operand: `-7 / 2` is -3, and `-7 % 2` is -1. With a positive divisor, `Math.floorMod` never gives a negative result.
- Integer division by zero throws. Floating-point division by zero gives `Infinity` or `NaN`.
- ★ `>>` keeps the sign, and `>>>` fills with zeros. The shift distance uses only its low 5 bits (`int`) or 6 bits (`long`).
- Widen before you multiply: write `(long) a * b`, never `(long) (a * b)`.
- "Exact" in `Math.addExact` and friends means "throws on overflow". `Math.divideExact` still drops the remainder.
- `Math.abs(Integer.MIN_VALUE)` is still negative. `Math.absExact` throws instead.
- `NaN` isn't equal to anything, not even itself. Use `Double.isNaN`.
- Never use `double` for money. Use `long` minor units or `BigDecimal`.
- ★ `BigDecimal` has four habits: build it from a `String`, store the result of every operation, always give a rounding mode when you divide, and compare with `compareTo`.
- Multiply first, divide last.

</details>

<details>
<summary><strong>Formulas, and why they hold:</strong> rounding half up, splitting a total, the remainder, the last <em>k</em>, a safe midpoint</summary>

- ★ **Round half up (non-negative values):** `(a + b / 2) / b`. Adding half the divisor lifts a fraction of .5 or more to the next whole number or past it. A smaller fraction stays below it.
- ★ **Split without losing a cent:** `base = total / n` and `extra = total % n`. Then `extra` people pay `base + 1`. It adds up because `total = base × n + extra`.
- **The remainder is always smaller than the divisor** (for non-negative values). Proof: if `n` or more were left over, everyone could receive one more, so the division wasn't finished.
- ★ **The last k of 1..n** start at `n - k + 1`. **The last k of 0..n-1** start at `n - k`. Proof: in both cases, exactly `n - k` positions come before them.
- ★ **Overflow-safe midpoint of two array indexes:** `low + (high - low) / 2`.

</details>

## Self-test

Try each question before opening the answer.

**1.** Why doesn't `long microsPerDay = 24 * 60 * 60 * 1000 * 1000;` hold 86.4 billion? Give a one-line fix.

<details>
<summary>Answer</summary>

Every literal is an `int`, so Java computes the whole product in 32-bit `int` arithmetic. It wraps to 500,654,080 before the assignment widens it to `long`.

Fix: `long microsPerDay = 24L * 60 * 60 * 1000 * 1000;`. Once the first operand is a `long`, every multiply after it runs in `long`.

</details>

**2.** With `byte b = 10;`, why does `b = b + 1;` fail to compile, while `b += 1;` compiles?

<details>
<summary>Answer</summary>

In `b + 1`, numeric promotion converts `b` to `int`, so the result is an `int`. Going from `int` to `byte` could lose data, so it needs a cast. A compound assignment includes that cast automatically: `b += 1` means `b = (byte) (b + 1)`.

</details>

**3.** After `int i = 0; i = i++;`, what is `i`?

<details>
<summary>Answer</summary>

`0`. `i++` evaluates to the old value, 0, and then increments `i` to 1. The assignment then writes the saved 0 back into `i`, overwriting the 1.

</details>

**4.** What are `(int) -3.99`, `(byte) 200` and `-7 % 2`?

<details>
<summary>Answer</summary>

- `(int) -3.99` is `-3`: a cast drops the fraction, toward zero.
- `(byte) 200` is `-56`: the cast keeps only the low 8 bits, `11001000`, and reads them as signed.
- `-7 % 2` is `-1`: `%` takes the sign of the left operand.

</details>

**5.** Why is `double` wrong for money, even when the printed value looks right?

<details>
<summary>Answer</summary>

Most decimal fractions, such as 0.1 or 2.01, have no exact binary form. So a `double` stores the nearest value, and every operation rounds again.

Printing hides this. `Double.toString` prints the shortest text that reads back as the same `double`. So `1.005` can print while the stored value is 1.00499999…, and rounding it then goes down.

</details>

**6.** Find the three bugs:

```java
BigDecimal total = BigDecimal.ZERO;
total.add(new BigDecimal(19.99));
if (total.equals(new BigDecimal("19.99"))) { System.out.println("total is right"); }
```

<details>
<summary>Answer</summary>

1. `BigDecimal` is immutable. `total.add(…)` returns a new value, which is thrown away, and `total` stays 0. Write `total = total.add(…);`.
2. `new BigDecimal(19.99)` copies the `double`'s binary error (19.98999999…). Use `new BigDecimal("19.99")` or `BigDecimal.valueOf(19.99)`.
3. `equals` compares the scale too, so equal values with different scales, such as `19.99` and `19.990`, aren't `equals`. Use `total.compareTo(new BigDecimal("19.99")) == 0`.

</details>

**7.** How do you round a non-negative `a / b` half up using only integer arithmetic? What must happen before you add?

<details>
<summary>Answer</summary>

Use `(a + b / 2) / b`. Adding half the divisor carries any fraction of .5 or more into the whole part. If `a` is a product, multiply first. If you divide early, you throw the fraction away before you can round it.

</details>

**8.** Split 11 cents among 4 people so that the shares sum exactly, with the first people paying the extra. What are `base` and `extra`, and who pays what?

<details>
<summary>Answer</summary>

`base = 11 / 4 = 2` and `extra = 11 % 4 = 3`. Persons 1, 2 and 3 pay 3 cents, and person 4 pays 2: 3 + 3 + 3 + 2 = 11.

</details>

**9.** Why can the remainder `total % n` never equal `n`, for a non-negative total?

<details>
<summary>Answer</summary>

The remainder is what's left after as many full rounds as possible. If `n` cents were left, there'd be enough for one more round: `base` would go up by 1, and the remainder would drop to 0. So the remainder is always between 0 and `n - 1`, and nobody ever needs to pay more than one extra cent.

</details>

**10.** In a loop over positions 1 to `n`, write the condition that picks the last `k`. Then do the same for a loop over 0 to `n - 1`.

<details>
<summary>Answer</summary>

- **Counting from 1:** `position >= n - k + 1` (or `position > n - k`).
- **Counting from 0:** `position >= n - k`.

For `n = 6, k = 2`, that's positions 5 and 6, or 4 and 5 counting from 0. Either way, the loop itself still visits all `n` positions.

</details>

**11.** What does `Math.divideExact(11_500L, 3L)` return, and when does it throw?

<details>
<summary>Answer</summary>

It returns `3833`, exactly like `11_500 / 3`: it truncates. "Exact" means no overflow. So apart from division by zero, it throws only for `Long.MIN_VALUE / -1` (or `Integer.MIN_VALUE / -1` for `int`s), whose true answer doesn't fit in the type.

</details>

**12.** A service picks a partition with `Math.abs(key.hashCode()) % 10`. It runs fine for weeks, then crashes. Why, and what's the fix?

<details>
<summary>Answer</summary>

When a key's hash is `Integer.MIN_VALUE`, `Math.abs` returns it unchanged, because it has no positive partner in an `int`. Then `% 10` gives `-8`, and a negative partition index crashes. Use `Math.floorMod(key.hashCode(), 10)`, which always returns 0 to 9 (here, `2`).

</details>

## Further reading

- [Dev.java: Language Basics](https://dev.java/learn/language/constructs/): Oracle's official tutorial on variables, operators and expressions.
- [`BigDecimal`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/math/BigDecimal.html) and [`RoundingMode`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/math/RoundingMode.html) (Java SE 25 API).
- [`Math`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html) (Java SE 25 API): the `*Exact`, `floorDiv` and `floorMod` methods.
- The Java Language Specification, [chapter 4, "Types, Values, and Variables"](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html), and [chapter 5, "Conversions and Contexts"](https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html): the exact rules behind this chapter.
- David Goldberg, "What Every Computer Scientist Should Know About Floating-Point Arithmetic" (1991): the classic deep dive into how floating point really works.
