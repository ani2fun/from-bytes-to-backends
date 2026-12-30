---
title: "Methods and Classes"
summary: "Fields, methods and this, static vs instance members, how javac picks an overload, constructor chaining, and what happens step by step when you build an object."
---

# Methods and Classes

*Java from Zero · Unit 1 · Lesson 5*

## The short version

- A **class** bundles data (fields) with the functions that work on it (methods). Every object gets its own copy of the **instance** fields, while a **`static`** field exists once for the whole class.
- An instance method receives a hidden first parameter, **`this`**: the object it was called on. Static methods have no `this`. That's why static code can't use an instance member without naming an object.
- **Parameters are copies** of the arguments. A method returns at most one value. If it promises a value, javac checks that **every path returns one**, even in cases where a C compiler would let it slide.
- **Overloads** are methods that share a name. They must differ in their parameter lists; the return type doesn't count. javac picks an overload **at compile time**, in three phases: exact type or widening, then boxing, then varargs.
- Short constructors and overloads should **delegate**, which means hand the work to the full version (`this(label, 100)`, `charge(100)`). Then every rule lives in exactly one place.
- Building an object follows a fixed order: allocate and zero the fields, then `super()`, then the field initializers, then the constructor body. Static fields get their starting values once, from the class initializer, the first time the program uses the class.

## Why it matters

Every line of a Java backend lives inside a method of some class. Request handlers, price calculations and database queries are all methods on objects.

So you need to know whether a piece of data belongs to one object or to the whole program. If you mix them up, you'll eventually write a classic server bug: one user's request sees another user's data.

The same idea is behind the first compiler error almost every Java beginner meets: `non-static method ... cannot be referenced from a static context`. This chapter explains what it means.

## The concepts

*I compiled and ran every program in this chapter on OpenJDK 21.0.13 (HotSpot, x86-64). None of them uses a feature newer than Java 21, so Java 25 prints the same output. The compiler messages come from javac 21, and other versions may word them slightly differently. Only one example needs Java 25: question 7 in "Check yourself", which I compiled with JDK 25.*

### 1. A class is a struct plus the functions that work on it

A **class** is a blueprint, and an **object** is a thing built from it. One house plan can produce a hundred houses, and each house has its own front door colour.

If you know C, start from there. In C, you might model a wallet like this:

```c
struct Wallet { const char *owner; long balance_cents; };   // data only
static int wallets_opened = 0;                              // file-level: one copy

void wallet_init(struct Wallet *self, const char *owner, long cents) {
    self->owner = owner; self->balance_cents = cents; wallets_opened++;
}
void wallet_deposit(struct Wallet *self, long cents) { self->balance_cents += cents; }

struct Wallet *w = malloc(sizeof *w);
wallet_init(w, "Ana", 1000);
wallet_deposit(w, 250);
free(w);
```

In C, the data and its functions are separate, and you have to connect them yourself. Java puts them in one unit, the class:

```java
class Wallet {
    private static int walletsOpened = 0;      // one copy for the whole program
    private String owner;                      // one copy per object
    private long balanceCents;

    Wallet(String owner, long cents) { this.owner = owner; balanceCents = cents; walletsOpened++; }
    void deposit(long cents) { balanceCents += cents; }
}

Wallet w = new Wallet("Ana", 1000);   // allocate, zero the fields, run the constructor
w.deposit(250);                       // no free(): the garbage collector reclaims the object later
```

| C | Java | What the Java term means |
| --- | --- | --- |
| struct member | instance field | a variable that every object (instance) gets its own copy of |
| function taking `struct Wallet *self` | instance method | a function that belongs to a class and runs "on" one object |
| file-level `static` variable or function | `static` field or method | belongs to the class itself: one copy, no object needed |
| `malloc` + `wallet_init` | `new` + constructor | `new` allocates and zeroes the object; the constructor (named like the class, with no return type) fills it in |
| `free` | nothing | the garbage collector (GC) frees objects that nothing refers to any more |
| "please don't touch these fields" (a comment, or an opaque pointer) | `private` | the compiler refuses access from code outside the class |
| `abs`, `labs`, `fabs`: one name per type | `Math.abs`, four times | **overloading**: one name, several parameter lists |

```mermaid
classDiagram
    class Wallet {
        -int walletsOpened$
        -String owner
        -long balanceCents
        +Wallet(String owner, long openingCents)
        +Wallet(String owner)
        +deposit(long cents) void
        +deposit(long euros, long cents) void
        +withdraw(long cents) boolean
        +balance() long
        +describe() String
        ~toCents(long euros, long cents)$ long
        ~format(long cents)$ String
        ~openedCount()$ int
    }
```

*What to notice: the underlined members are static and belong to the class. Everything else belongs to each `Wallet` object. One class holds both.*

Four C habits will mislead you here:

- **There are no free functions.** Every method lives in a class. A "utility function" is a `static` method, such as `Math.max(a, b)`.
- **There are no prototypes or headers.** javac reads the whole class first, so a method can call another one that you declare further down.
- **A variable never holds an object.** `Wallet w` holds a *reference* to an object on the heap, the memory area where objects live. So `Wallet b = w;` copies the reference, not the fields. You now have two names for one wallet. In C, assigning one struct to another copies every byte.
- **There are no default arguments and no out-parameters** (`int *out`). A method returns at most one value. When you need two results, return an object that holds both.

### 2. `this`: the hidden first parameter

An instance method is a C function with a `self` pointer that javac passes for you. In plain words: when you write `ana.deposit(250)`, the method needs to know *whose* balance to change. `this` is how it knows.

You can see it in the bytecode, the instructions that javac writes. Compile the `Wallet` class from the worked examples and run `javap -c -p Wallet` (javap prints that bytecode):

```text
public void deposit(long);          // one parameter in the source...
   0: aload_0                       // ...but local slot 0 holds `this`: load it
   2: getfield  balanceCents:J      // this.balanceCents
   5: lload_1                       // cents is in slots 1-2 (a long takes two slots)
   6: ladd
   7: putfield  balanceCents:J      // this.balanceCents = the sum

static long toCents(long, long);
   0: lload_0                       // static: no `this`, so slot 0 is the first parameter
```

The call `ana.deposit(250)` in `main` became:

```text
  23: aload_1                       // push the reference stored in `ana`: it becomes `this`
  24: ldc2_w  250l                  // push 250, already widened to long by javac
  27: invokevirtual Wallet.deposit:(J)V
```

So `ana.deposit(250)` is `wallet_deposit(&ana, 250)` with nicer syntax. A call to a static method compiles to `invokestatic` instead, and passes no object.

### 3. Static vs instance

One rule explains everything here. An instance member needs an object, and a static member doesn't:

- An **instance** field exists once per object, so it exists only when there's an object.
- A **static** field exists once per class, from the moment the class is initialized. That happens the first time the program uses the class.
- Instance code can use static members, because it can always reach its class.
- Static code can't use instance members without naming an object, because it has no `this` to put in slot 0.

Think of a school. "How many pupils does the school have?" has one answer for the whole school: that's static. "What's the pupil's name?" makes sense only once you say *which* pupil: that's instance.

That last rule is behind the error `non-static method balance() cannot be referenced from a static context`. The problem is *which* object, not *when*. Even after a program has created a hundred wallets, a static method that says `balanceCents` still doesn't say whose balance it means.

**How to fix it.** The answer is almost never "make everything static". Look for one of these instead:

- The code forgot to create an object.
- The code called through the class name (`Wallet.balance()`) instead of an object (`ana.balance()`).
- The method needs the object as a parameter, so that it can name it: `static void reset(Wallet w) { w.balanceCents = 0; }`. This works even for `private` fields, because `private` means "only code in this class", not "only this object".

The same rule explains a detail about starting a program. When a program's `main` isn't static, there's no object yet. So the launcher first creates one with the no-argument constructor, and then calls `main` on it.

Here is memory while `main` is inside `ana.deposit(250)`:

<svg viewBox="0 0 680 420" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Stack and heap for the Wallet example: deposit's this and main's ana point to the same Wallet object; each Wallet object has its own fields; the Wallet class holds one static walletsOpened.">
<defs><marker id="u01l05a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="#5F5E5A" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
<rect x="0" y="0" width="680" height="420" rx="10" fill="#FFFFFF"/>
<rect x="40" y="40" width="220" height="350" rx="8" fill="none" stroke="#888780" stroke-width="1" stroke-dasharray="4 4"/>
<text x="150" y="62" text-anchor="middle" font-family="sans-serif" font-size="14" font-weight="600" fill="#2C2C2A">Stack (one per thread)</text>
<rect x="300" y="40" width="340" height="350" rx="8" fill="none" stroke="#888780" stroke-width="1" stroke-dasharray="4 4"/>
<text x="470" y="62" text-anchor="middle" font-family="sans-serif" font-size="14" font-weight="600" fill="#2C2C2A">Heap</text>
<rect x="56" y="80" width="188" height="90" rx="6" fill="#F1EFE8" stroke="#888780"/>
<text x="150" y="100" text-anchor="middle" font-family="sans-serif" font-size="14" font-weight="600" fill="#2C2C2A">deposit(long) frame</text>
<text x="72" y="130" font-family="sans-serif" font-size="12" fill="#444441">slot 0: this</text>
<text x="72" y="154" font-family="sans-serif" font-size="12" fill="#444441">slots 1-2: cents = 250</text>
<rect x="56" y="190" width="188" height="130" rx="6" fill="#F1EFE8" stroke="#888780"/>
<text x="150" y="210" text-anchor="middle" font-family="sans-serif" font-size="14" font-weight="600" fill="#2C2C2A">main frame</text>
<text x="72" y="242" font-family="sans-serif" font-size="12" fill="#444441">slot 0: args</text>
<text x="72" y="268" font-family="sans-serif" font-size="12" fill="#444441">slot 1: ana</text>
<text x="72" y="296" font-family="sans-serif" font-size="12" fill="#444441">slot 2: ben</text>
<rect x="330" y="80" width="280" height="80" rx="6" fill="#E1F5EE" stroke="#0F6E56"/>
<text x="470" y="102" text-anchor="middle" font-family="sans-serif" font-size="14" font-weight="600" fill="#085041">Wallet object #1</text>
<text x="470" y="126" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#0F6E56">owner → "Ana"</text>
<text x="470" y="148" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#0F6E56">balanceCents = 1000 (becomes 1250)</text>
<rect x="330" y="190" width="280" height="80" rx="6" fill="#E1F5EE" stroke="#0F6E56"/>
<text x="470" y="212" text-anchor="middle" font-family="sans-serif" font-size="14" font-weight="600" fill="#085041">Wallet object #2</text>
<text x="470" y="236" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#0F6E56">owner → "Ben"</text>
<text x="470" y="258" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#0F6E56">balanceCents = 0</text>
<rect x="330" y="300" width="280" height="70" rx="6" fill="#EEEDFE" stroke="#534AB7"/>
<text x="470" y="324" text-anchor="middle" font-family="sans-serif" font-size="14" font-weight="600" fill="#3C3489">Wallet class: one copy</text>
<text x="470" y="350" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#534AB7">static walletsOpened = 2</text>
<line x1="244" y1="126" x2="326" y2="126" stroke="#5F5E5A" stroke-width="1.2" marker-end="url(#u01l05a)"/>
<path d="M244 264 L272 264 L272 150 L326 150" fill="none" stroke="#5F5E5A" stroke-width="1.2" marker-end="url(#u01l05a)"/>
<path d="M244 292 L288 292 L288 240 L326 240" fill="none" stroke="#5F5E5A" stroke-width="1.2" marker-end="url(#u01l05a)"/>
</svg>

*What to notice:*

- *`deposit`'s `this` and `main`'s `ana` point to the same object.*
- *Each object has its own `balanceCents`.*
- *`walletsOpened` exists exactly once, however many wallets there are.*

*(In HotSpot, static fields live in the class's `java.lang.Class` object on the heap. Method bytecode lives in a native memory area called Metaspace. Neither belongs to any single `Wallet`.)*

**When should you make something static?**

- **A method:** when it uses only its parameters (`toCents`, `Math.max`).
- **A field:** only for a genuine class-wide fact, such as a count of objects created. A static field that can change is a C global variable, with all of a global's problems (see Common pitfalls).

### 4. Parameters, return values and scope

**Parameters are local variables that start as copies of the arguments.** It's like giving someone a photocopy of a form: whatever they write on it, your original stays the same. In `addFee(price)`, Java copies the value of `price` into the parameter `cents`. So changing `cents` inside the method can't touch `price`:

```java
static long addFee(long cents) {   // cents starts as a copy of the caller's argument
    cents = cents + 50;            // changes only this method's copy
    return cents;                  // the return value is the only way out
}
```

This works exactly as it does in C. For an object parameter, Java copies the reference. That's still a copy, but it leads to the same object. Lessons 6 and 7 come back to this.

**A method declares one return type,** or `void` if it returns nothing. **javac checks that every path ends in a `return` with a value,** unless the method is `void`. If any path can reach the closing brace, the method doesn't compile:

```java
static int half(int x) { if (x > 0) return x / 2; }   // error: missing return statement
```

A C compiler accepts the same function. With `-Wall`, gcc only warns "control reaches end of non-void function". If you then use the result of `half(-4)`, you get undefined behavior.

javac rejects it outright, thanks to its *flow analysis*, which follows every path through a method. The same analysis rejects two other mistakes:

- reading a local variable before it has a value;
- code that can never run (an `unreachable statement`), such as a line right after a `return` in the same block.

Flow analysis doesn't work out what your conditions mean. This method covers every possible `int`, and it still fails:

```java
static int sign(int x) { if (x > 0) return 1; if (x <= 0) return 0; }   // error: missing return statement
```

All javac sees is two `if` statements that might both be false. To fix it, make the last case unconditional, with an `else` or a final `return`.

```mermaid
flowchart TD
    A["enter half(x)"] --> B{"x > 0 ?"}
    B -- true --> C["return x / 2"]
    B -- false --> D["reach the closing brace<br/>with no value"]
    D --> E["javac: missing return statement"]
```

*What to notice: javac checks paths, not values. If any path through the method reaches the end without a `return`, the method doesn't compile.*

**Varargs** is short for "variable number of arguments". `static int sum(int... values)` accepts any number of `int`s, including none. Inside the method, `values` is an `int[]`. A varargs parameter must come last. Java checks the type of every argument. C's `...` doesn't: `printf("%d", 3.5)` compiles and misbehaves.

**Scope** is the part of the code where a variable exists. A local variable lives from its declaration to the closing `}` of its block. Java adds two rules that C doesn't have:

- A local variable must be *definitely assigned* (given a value on every path) before anything reads it. Otherwise, javac refuses with `variable x might not have been initialized`. In C, you'd silently read stack garbage.
- Fields, unlike locals, start with a default value: `0`, `0.0`, `false`, `'\u0000'` or `null`. That's the zeroing `new` does.

A parameter or local variable may have the same name as a field. Inside that method, the name then means the local, which hides (**shadows**) the field. That's why constructors write `this.owner = owner`: `this.owner` is the field, and plain `owner` is the parameter. (One local can't shadow another local, though.)

### 5. Overloading: how javac picks a method

Overloads share a name but differ in their **parameter lists**: the number of parameters, their types, or the order of their types. Neither the return type nor the parameter names count. So two methods that differ only in their return type don't compile:

```java
static int twice(int x) { return 2 * x; }
static long twice(int x) { return 2L * x; }   // error: method twice(int) is already defined in class Counter
```

The reason is that javac picks an overload from the *arguments* alone:

- A call such as `twice(5);` ignores the result, so it gives javac nothing to choose by.
- `long r = twice(5);` would fit both, since an `int` widens to `long`.

Whether a method is static doesn't count either. A static method and an instance method may share a name, as long as their parameter lists differ:

```java run
public class Mixed {
    static String f(int x)  { return "static f(int)"; }
    String f(long x)        { return "instance f(long)"; }
    public static void main(String[] a) {
        System.out.println(f(1));
        System.out.println(new Mixed().f(1L));
    }
}
```

```
static f(int)
instance f(long)
```

But `static void g(int x) {}` next to `void g(int x) {}` fails with `method g(int) is already defined in class Clash`. Overloaded static methods are common: `Math.max` has four overloads, for `int`, `long`, `float` and `double`.

**javac chooses an overload at compile time,** from the *declared* types of the arguments. It works in up to three phases (JLS §15.12.2), and stops at the first phase that finds any match:

1. **Exact type or widening only:** `int → long → float → double`, `char → int`, or a class to one of its parents. No boxing, no varargs.
2. **Boxing and unboxing allowed:** `int ↔ Integer`, `double ↔ Double`, and so on. (Boxing wraps a primitive value in an object; unboxing takes it out again.)
3. **Varargs allowed.**

It's like finding a parking space. First you look right outside the door. Only if there's nothing there do you try the next street, and only then the car park across town. You never go on to compare all three.

If a phase finds several matches, javac takes the **most specific** one. That's the method whose parameter types could all be passed on to the others: `int` is more specific than `long`, and `String` is more specific than `Object`. If no single method is most specific, the call doesn't compile: `reference to f is ambiguous`.

```mermaid
flowchart TD
    A["Call f(args)"] --> P1{"Phase 1: does any overload fit<br/>by exact type or widening?"}
    P1 -- yes --> MS{"Is exactly one match<br/>the most specific?"}
    P1 -- no --> P2{"Phase 2: does any fit<br/>with boxing or unboxing?"}
    P2 -- yes --> MS
    P2 -- no --> P3{"Phase 3: does any fit<br/>with varargs?"}
    P3 -- yes --> MS
    P3 -- no --> E1["Compile error:<br/>no suitable method found"]
    MS -- yes --> OK["javac writes a call<br/>to that method"]
    MS -- no --> E2["Compile error:<br/>reference to f is ambiguous"]
```

*What to notice: boxing and varargs are only fallbacks. A match in an earlier phase wins, even when a later phase would fit "better". javac decides all of this at compile time.*

Overloading explains some output that looks surprising at first:

```java run
// Overloads.java · run with: java Overloads.java
public class Overloads {
    static String log(double x) { return "log(double)"; }
    static String log(Object x) { return "log(Object)"; }

    public static void main(String[] args) {
        System.out.println(log(5));                  // phase 1 finds log(double) by widening; boxing is never tried
        System.out.println('A' + 1);                 // 'A' + 1 is an int (promotion), so println(int) runs
        System.out.println((char) ('A' + 1));        // the cast makes it a char, so println(char) runs
    }
}
```

```
log(double)
66
B
```

**Overloading is not overriding.** The names look alike, but they're different ideas:

- **Overloading:** several methods share a name. *javac* chooses one, from declared types, at compile time.
- **Overriding:** a subclass replaces a parent's method. The *JVM* chooses, from the object's real class, at run time.

Here's the difference in action. With `Object o = "hi";` and the overloads `print(Object)` and `print(String)`, the call `print(o)` runs `print(Object)`. The object really is a `String`, but javac looks only at the declared type of `o`.

### 6. Constructors and chaining

A **constructor** is the code that sets up a new object. It has the class's name and no return type. `new` allocates the object and zeroes its fields, and then the constructor fills them in. You can overload constructors like methods, and one constructor can hand off to another with `this(...)`:

```java
public Battery(String label, int percent) {   // the full constructor does the work
    this.label = label;
    this.percent = clamp(percent);
    batteriesMade++;
}

public Battery(String label) {
    this(label, 100);                          // supply the default and hand off
}
```

The alternative to delegating is to copy the full constructor's code into the short one. *Today*, both print the same output, so delegating may look like a matter of taste. It isn't. Look at what happens later.

Version 1 of a ticket system copied the constructor's body. Version 2 then gave every ticket a unique number, but its author added that rule only to the constructor they had open:

```java run
// Ticket.java (version with a copied constructor body) · run with: java Ticket.java
public class Ticket {
    private static int issued = 0;

    private final String event;
    private int seats;
    private int number;                              // added in version 2: a unique ticket number

    public Ticket(String event, int seats) {
        this.event = event;
        this.seats = seats;
        issued++;
        this.number = issued;                        // version 2 added the numbering here...
    }

    public Ticket(String event) {                    // ...but this copy, written in version 1, was never updated
        this.event = event;
        this.seats = 1;
        issued++;
    }

    String describe() {
        return "#" + number + " " + event + " x" + seats;
    }

    public static void main(String[] args) {
        Ticket a = new Ticket("concert", 2);
        Ticket b = new Ticket("concert");
        Ticket c = new Ticket("match");
        System.out.println(a.describe());
        System.out.println(b.describe());
        System.out.println(c.describe());
    }
}
```

```
#1 concert x2
#0 concert x1
#0 match x1
```

Two tickets now share number 0. In a real system, that could mean two customers with the same booking, or a lookup by number that returns the wrong one. And it compiled without a warning.

To fix it, replace the body of the 1-parameter constructor with one line:

```java
    public Ticket(String event) {
        this(event, 1);                              // delegate: the numbering rule now reaches every ticket
    }
```

Now the same program prints:

```text
#1 concert x2
#2 concert x1
#3 match x1
```

This pattern is called **constructor chaining**. The short constructors fill in defaults and call the full one. A rule you add there reaches every way of building the object.

Overloaded methods work the same way. `charge()` should call `charge(100)` rather than set the field itself. If you later add a rule to `charge(int)`, such as an audit record or a limit, it covers both.

Making a field `final` catches part of the problem. With `number` declared `final`, javac rejects the copied constructor with `variable number might not have been initialized`. But it can't help with a rule that isn't a field assignment, such as a check, a log line or a counter. The copied constructor skips those silently.

**Java supplies a no-argument constructor only when a class declares no constructor at all.** Once `Wallet(long)` exists, `new Wallet()` fails with `constructor Wallet in class Wallet cannot be applied to given types`.

Here's the full journey of `new Order("Ben", 1_000)`, using the `Order` class from the worked examples:

```mermaid
sequenceDiagram
    participant M as main
    participant H as JVM heap
    participant O2 as Order(String, long)
    participant O3 as Order(String, long, int)
    participant OB as Object.<init>
    M->>H: new Order: allocate, zero every field
    H-->>M: reference, still "uninitialized"
    M->>O2: invokespecial, this = that reference
    O2->>O3: this(customer, unitCents, 1)
    O3->>OB: hidden super()
    OB-->>O3: return
    Note over O3: field initializers in source order (none in Order), then the body: id = ++ordersPlaced, ...
    O3-->>O2: return
    Note over O2: statements after this(...) (none here)
    O2-->>M: return
    Note over M: astore: b now holds a usable object
```

*What to notice: `Order(String, long)`, the constructor you called, starts first but finishes last. `Object`'s constructor and all the real work run in the middle, exactly once. javac adds some parts of this picture on its own: the hidden `super()` and the placement of field initializers. The next section covers them.*

### Going deeper: what javac and the JVM do when you build an object

This part goes beyond the core lesson, so you can skip it on a first read. It draws on the Java Language Specification (JLS §8.8.7 and §12.5), the JVM Specification (JVMS §4.10 and §5.5) and JEP 513. To see the same bytecode yourself, compile the `Order` class from the worked examples and run `javap -c -p Order`.

#### `new` is two separate steps

`new Order("Ana", 250, 9)` compiles to:

```text
 0: new           Order             // step 1: allocate the object on the heap and zero its fields
 3: dup                             // copy the reference: one copy for <init>, one to keep
 4: ldc           "Ana"
 6: ldc2_w        250l
 9: bipush        9
11: invokespecial Order.<init>(String, long, int)   // step 2: run the constructor; it consumes one copy as `this`
14: astore_1                        // the copy that's left goes into `a`
```

This is C's `malloc` followed by an init function, with two differences:

- **`new` zeroes the memory,** so it's like `calloc` rather than `malloc`.
- **The JVM doesn't let anything use the object between the two steps.** It's like a new building that nobody may enter until the inspector has signed it off.

Here's how the second one works. When the JVM loads the class, the bytecode verifier gives the reference returned by `new` a special type, "uninitialized". It keeps that type until an `<init>` method has run on it (JVMS §4.10.2.4). Before then, bytecode may not call a method on that reference, store it in a field or pass it anywhere. If it tries, the verifier rejects it before it ever runs. In C, nothing stops you from reading a field right after `malloc` and getting garbage.

#### A constructor is a method named `<init>`, with a hidden first line

```text
public Order(String, long, int);
   0: aload_0
   1: invokespecial java/lang/Object.<init>()   // super(): never written in the source
   4: aload_0
   5: getstatic     ordersPlaced                // ┐
   8: iconst_1                                  // │ this.id = ++ordersPlaced
   9: iadd                                      // │
  10: dup                                       // │
  11: putstatic     ordersPlaced                // │
  14: putfield      id                          // ┘
  ...
public Order(String, long);
   0: aload_0                                   // this
   1: aload_1                                   // customer
   2: lload_2                                   // unitCents
   3: iconst_1                                  // the default quantity
   4: invokespecial Order.<init>(String, long, int)   // this(customer, unitCents, 1)
   7: return
```

Every class has a parent class. A class declared without `extends` gets `java.lang.Object`. If a constructor doesn't start with `this(...)` or `super(...)`, javac inserts a `super();` (JLS §8.8.7). That's the `Object.<init>` call at offset 1.

The 2-parameter constructor contains no such call. Only the constructor at the end of a `this(...)` chain calls `super()`. So however long the chain is, `Object`'s constructor runs exactly once per object.

#### Field initializers are pasted into constructors

A **field initializer** is a value you give a field where you declare it, like the `= 1` here:

```java
public class Badge {
    private final String name;
    private int level = 1;                                  // a field initializer
    Badge(String name, int level) { this.name = name; this.level = level; }
    Badge(String name) { this(name, 5); }
}
```

```
Badge(String, int);
   0: aload_0
   1: invokespecial Object.<init>()   // 1. super()
   4: aload_0
   5: iconst_1
   6: putfield      level             // 2. the initializer `level = 1`, pasted here
   9: ... this.name = name            // 3. then the body
  14: ... this.level = level          //    which overwrites the 1
Badge(String);
   0: ... invokespecial Badge.<init>(String, int)   // no initializer here
```

Java doesn't store the `= 1` with the field. javac copies instance field initializers into **every constructor that calls `super(...)`**, right after that call and in source order. It leaves them out of constructors that start with `this(...)`. If it pasted them there too, they'd run twice for one object, because the chain always ends in a constructor that has them.

JLS §12.5 spells out the full order for one constructor:

1. Run any statements before an explicit `this(...)` or `super(...)` call.
2. Process that call. For `this(...)`, the whole procedure repeats for the other constructor, and step 3 is skipped here.
3. After a `super(...)` call, run the field initializers.
4. Run the rest of the body.

#### The static side: `<clinit>`, run once

The line `private static int ordersPlaced = 0;` becomes a separate method. javap prints it as `static {}`, but its real name in the class file is `<clinit>`, short for "class initializer":

```text
static {};
   0: iconst_0
   1: putstatic ordersPlaced
   4: return
```

Nothing is initialized at compile time; javac only writes these instructions. The JVM runs `<clinit>` once, when the program first actively uses the class (JVMS §5.5). That's the first time one of these happens:

- a `new` of the class;
- a call to one of its static methods;
- a read or write of one of its static fields.

**One exception: reading a constant doesn't count.** Take a `static final` primitive or `String` constant, such as `static final int MAX = 5;`. `javac` pastes its value into the code that uses it. So the program never touches the class, and the JVM doesn't initialize it ([JLS §12.4.1](https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.4.1)).

For the class whose `main` you launch, it happens before `main` starts. The JVM holds a lock while `<clinit>` runs. So even if many threads touch the class at once, it runs exactly once.

(The explicit `= 0` is redundant. The JVM already zeroed the field when it prepared the class. javac emits the store anyway.)

#### `++ordersPlaced` is three steps, which matters on a server

Look at offsets 5-11 above. They hold `getstatic` (read), `iconst_1` + `iadd` (add 1) and `putstatic` (write back). Reading, adding and writing are separate instructions, not one step that nothing can interrupt.

A web server runs many requests at the same time, on different **threads** (independent lines of execution that share one heap). Suppose two requests each create an order at the same moment. Their steps can mix like this:

```mermaid
sequenceDiagram
    participant T1 as Thread 1
    participant C as static ordersPlaced
    participant T2 as Thread 2
    Note over C: 5 orders exist, value 5
    T1->>C: getstatic, reads 5
    T2->>C: getstatic, reads 5
    T1->>C: putstatic 6, id = 6
    T2->>C: putstatic 6, id = 6
    Note over T1,T2: 7 orders exist, the counter says 6, and two orders are #6
```

*What to notice: each thread's update is correct on its own. The bug is in how they mix. One update is lost.*

This is called a **lost update**. Picture two people updating one whiteboard counter. Both read "5", both work out "6" in their heads, and both write "6". Two things were counted, but the number went up by one.

The JIT compiler can make a lost update more likely, since it may keep the value in a CPU register. The standard fixes are `AtomicInteger.incrementAndGet()` or a lock. For now, remember this: `++` on a shared field isn't safe with multiple threads, even though it looks like one operation.

#### Small methods cost nothing in hot code

The JIT compiler *inlines* small methods: it copies the called method's body into the caller and removes the call. On OpenJDK 21's HotSpot (x86-64), `-XX:+PrintFlagsFinal` shows the default limits:

- methods up to 35 bytes of bytecode (`MaxInlineSize`);
- methods that are called often, up to 325 bytes (`FreqInlineSize`).

So write small, well-named methods. Never merge them by hand to gain speed.

#### Java 25: code before `this(...)` (JEP 513)

Up to Java 24 (without preview features), `this(...)` or `super(...)` had to be a constructor's first statement. javac 21 rejects `Early() { int v = 2; this(v); }` with `call to this must be first statement in constructor`. JDK 25 makes **flexible constructor bodies** final (JEP 513). Statements may now come before the call, in a part that the JLS calls the constructor's *prologue*.

The prologue runs while the object is still uninitialized, so it can't use the object under construction.

**It can't:**

- read the object's fields;
- call its instance methods;
- pass `this` anywhere;
- contain a `return` statement.

**It can:**

- compute values from the parameters;
- check arguments, and throw an exception if they're wrong;
- call static methods;
- assign the class's own fields that have no initializer. That mostly matters once a class has a real parent.

For the exact rules, see the JEP 513 page linked in the references.

## Worked examples

### Wallet: fields, constructors, overloads and static helpers

**Faded version.** It compiles, but four steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
// Wallet.java · run with: java Wallet.java
public class Wallet {

    private static int walletsOpened = 0;            // static: ONE copy for the whole program (like a file-level static in C)

    private final String owner;                      // instance fields: every Wallet object gets its own copy
    private long balanceCents;                       // money as long cents; `new` sets it to 0 first

    public Wallet(String owner, long openingCents) { // constructor: class name, no return type
        this.owner = owner;                          // parameter `owner` shadows the field; `this.owner` is the field
        this.balanceCents = openingCents;
        walletsOpened++;                             // instance code may update static state
    }

    public Wallet(String owner) {                    // overloaded constructor: different parameter list
        // TODO 1: hand off to the 2-parameter constructor, so that this wallet is counted too.
        this.owner = owner;   // replace this line
    }

    public void deposit(long cents) {                // instance method: hidden parameter `this` in slot 0
        balanceCents += cents;                       // short for this.balanceCents += cents
    }

    public void deposit(long euros, long cents) {    // overload: javac picks it when a call passes two arguments
        // TODO 2: convert with toCents, then call the other deposit.
    }

    public boolean withdraw(long cents) {            // returns a result instead of printing: the caller decides
        // TODO 3: refuse when cents is more than the balance. Otherwise subtract it and return true.
        return true;   // replace this line
    }

    public long balance() {
        return balanceCents;
    }

    public String describe() {
        return owner + ": " + format(balanceCents);  // instance method calling a static helper: allowed
    }

    static long toCents(long euros, long cents) {    // static: no `this`, uses only its parameters
        return euros * 100 + cents;
    }

    static String format(long cents) {
        return String.format("%d.%02d", cents / 100, cents % 100);  // %02d pads to 2 digits: 5 → "05"
    }

    static int openedCount() {                       // static method reading a static field: allowed
        // TODO 4: return the class-wide counter.
        return 0;   // replace this line
    }

    static long addFee(long cents) {                 // `cents` starts as a COPY of the caller's argument
        cents = cents + 50;                          // changes only this method's copy
        return cents;                                // the return value is the only way out
    }

    public static void main(String[] args) {         // static: runs before any Wallet exists
        Wallet ana = new Wallet("Ana", 1_000);       // allocate, zero the fields, run constructor #1
        Wallet ben = new Wallet("Ben");              // constructor #2, which runs constructor #1

        ana.deposit(250);                            // deposit(long): javac widens 250 to long at compile time
        ben.deposit(3, 5);                           // deposit(long, long): 3 euros 5 cents
        boolean ok = ana.withdraw(2_000);            // 2000 > 1250, so it returns false

        System.out.println(ana.describe());
        System.out.println(ben.describe());
        System.out.println("withdraw 20.00 from Ana: " + ok);
        System.out.println("wallets opened: " + Wallet.openedCount());

        long price = 1_200;
        long withFee = addFee(price);                // price's value is copied into addFee's `cents`
        System.out.println("price " + price + ", with fee " + withFee);

        // System.out.println(Wallet.balance());     // uncommented: "non-static method balance() cannot be referenced from a static context"
    }
}
```

Expected output:

```text
Ana: 12.50
Ben: 3.05
withdraw 20.00 from Ana: false
wallets opened: 2
price 1200, with fee 1250
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
// Wallet.java · run with: java Wallet.java
public class Wallet {

    private static int walletsOpened = 0;            // static: ONE copy for the whole program (like a file-level static in C)

    private final String owner;                      // instance fields: every Wallet object gets its own copy
    private long balanceCents;                       // money as long cents; `new` sets it to 0 first

    public Wallet(String owner, long openingCents) { // constructor: class name, no return type
        this.owner = owner;                          // parameter `owner` shadows the field; `this.owner` is the field
        this.balanceCents = openingCents;
        walletsOpened++;                             // instance code may update static state
    }

    public Wallet(String owner) {                    // overloaded constructor: different parameter list
        this(owner, 0);                              // hand off to the 2-parameter constructor, so walletsOpened++ runs once
    }

    public void deposit(long cents) {                // instance method: hidden parameter `this` in slot 0
        balanceCents += cents;                       // short for this.balanceCents += cents
    }

    public void deposit(long euros, long cents) {    // overload: javac picks it when a call passes two arguments
        deposit(toCents(euros, cents));              // calls the 1-parameter deposit on the same `this`
    }

    public boolean withdraw(long cents) {            // returns a result instead of printing: the caller decides
        if (cents > balanceCents) {
            return false;                            // early return: nothing changed
        }
        balanceCents -= cents;
        return true;                                 // every path returns, or javac says "missing return statement"
    }

    public long balance() {
        return balanceCents;
    }

    public String describe() {
        return owner + ": " + format(balanceCents);  // instance method calling a static helper: allowed
    }

    static long toCents(long euros, long cents) {    // static: no `this`, uses only its parameters
        return euros * 100 + cents;
    }

    static String format(long cents) {
        return String.format("%d.%02d", cents / 100, cents % 100);  // %02d pads to 2 digits: 5 → "05"
    }

    static int openedCount() {                       // static method reading a static field: allowed
        return walletsOpened;
    }

    static long addFee(long cents) {                 // `cents` starts as a COPY of the caller's argument
        cents = cents + 50;                          // changes only this method's copy
        return cents;                                // the return value is the only way out
    }

    public static void main(String[] args) {         // static: runs before any Wallet exists
        Wallet ana = new Wallet("Ana", 1_000);       // allocate, zero the fields, run constructor #1
        Wallet ben = new Wallet("Ben");              // constructor #2, which runs constructor #1

        ana.deposit(250);                            // deposit(long): javac widens 250 to long at compile time
        ben.deposit(3, 5);                           // deposit(long, long): 3 euros 5 cents
        boolean ok = ana.withdraw(2_000);            // 2000 > 1250, so it returns false

        System.out.println(ana.describe());
        System.out.println(ben.describe());
        System.out.println("withdraw 20.00 from Ana: " + ok);
        System.out.println("wallets opened: " + Wallet.openedCount());

        long price = 1_200;
        long withFee = addFee(price);                // price's value is copied into addFee's `cents`
        System.out.println("price " + price + ", with fee " + withFee);

        // System.out.println(Wallet.balance());     // uncommented: "non-static method balance() cannot be referenced from a static context"
    }
}
```

```
Ana: 12.50
Ben: 3.05
withdraw 20.00 from Ana: false
wallets opened: 2
price 1200, with fee 1250
```

</details>

### Battery: delegation in constructors and overloads

**Faded version.** It compiles, but four steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
// Battery.java · run with: java Battery.java
public class Battery {

    private static int batteriesMade = 0;            // one copy for the whole program

    private final String label;                      // each battery has its own label...
    private int percent;                             // ...and its own charge, 0 to 100

    public Battery(String label, int percent) {      // the full constructor: the only one that does the work
        this.label = label;
        this.percent = clamp(percent);               // never trust input: 130 becomes 100, -5 becomes 0
        batteriesMade++;
    }

    public Battery(String label) {
        // TODO 1: one line: start at 100 percent, and count the battery exactly once.
        this.label = label;   // replace this line
    }

    public void use(int points) {
        percent = clamp(percent - points);           // draining past 0 stops at 0
    }

    public void charge(int points) {
        // TODO 2: add the points, never above 100. Reuse clamp.
    }

    public void charge() {
        // TODO 3: fill to 100 by calling charge(int).
    }

    public String describe() {
        return label + " " + percent + "%";
    }

    static int clamp(int value) {                    // static: works only on its parameter
        if (value < 0) return 0;
        if (value > 100) return 100;
        return value;
    }

    static int made() {                              // static method reading a static field
        // TODO 4: return how many batteries were made.
        return 0;   // replace this line
    }

    public static void main(String[] args) {
        Battery phone = new Battery("phone", 40);
        Battery drill = new Battery("drill");        // Battery(String) → Battery(String, int)
        Battery torch = new Battery("torch", -5);    // clamped to 0

        phone.charge(25);                            // 65
        phone.charge(50);                            // 115, clamped to 100
        drill.use(70);                               // 30
        torch.charge();                              // 100
        torch.use(30);                               // 70

        System.out.println(phone.describe());
        System.out.println(drill.describe());
        System.out.println(torch.describe());
        System.out.println("batteries made: " + Battery.made());

        // Battery.use(10);                          // error: non-static method use(int) cannot be referenced from a static context
    }
}
```

Expected output:

```text
phone 100%
drill 30%
torch 70%
batteries made: 3
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
// Battery.java · run with: java Battery.java
public class Battery {

    private static int batteriesMade = 0;            // one copy for the whole program

    private final String label;                      // each battery has its own label...
    private int percent;                             // ...and its own charge, 0 to 100

    public Battery(String label, int percent) {      // the full constructor: the only one that does the work
        this.label = label;
        this.percent = clamp(percent);               // never trust input: 130 becomes 100, -5 becomes 0
        batteriesMade++;
    }

    public Battery(String label) {
        this(label, 100);                            // supply the default, hand off: counted exactly once
    }

    public void use(int points) {
        percent = clamp(percent - points);           // draining past 0 stops at 0
    }

    public void charge(int points) {
        percent = clamp(percent + points);           // charging past 100 stops at 100
    }

    public void charge() {
        charge(100);                                 // overload delegates: any rule added to charge(int) applies here too
    }

    public String describe() {
        return label + " " + percent + "%";
    }

    static int clamp(int value) {                    // static: works only on its parameter
        if (value < 0) return 0;
        if (value > 100) return 100;
        return value;
    }

    static int made() {                              // static method reading a static field
        return batteriesMade;
    }

    public static void main(String[] args) {
        Battery phone = new Battery("phone", 40);
        Battery drill = new Battery("drill");        // Battery(String) → Battery(String, int)
        Battery torch = new Battery("torch", -5);    // clamped to 0

        phone.charge(25);                            // 65
        phone.charge(50);                            // 115, clamped to 100
        drill.use(70);                               // 30
        torch.charge();                              // 100
        torch.use(30);                               // 70

        System.out.println(phone.describe());
        System.out.println(drill.describe());
        System.out.println(torch.describe());
        System.out.println("batteries made: " + Battery.made());

        // Battery.use(10);                          // error: non-static method use(int) cannot be referenced from a static context
    }
}
```

```
phone 100%
drill 30%
torch 70%
batteries made: 3
```

</details>

### Order: a complete class written from a spec

The spec:

- Every order gets a unique id (1, 2, 3…), whichever constructor made it.
- A quantity below 1 becomes 1.
- `add(int)` ignores 0 and negative amounts.
- `add()` adds one item through `add(int)`.
- `size()` is `"single"` for 1 item, `"small"` for 2-9 and `"bulk"` for 10 or more.

**Faded version.** It compiles, but six steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
// Order.java · run with: java Order.java
public class Order {
    private static int ordersPlaced = 0;             // class-wide: how many orders exist

    private final int id;                            // fixed at construction
    private final String customer;
    private final long unitCents;                    // money as long cents
    private int quantity;                            // the only field that changes

    public Order(String customer, long unitCents, int quantity) {
        // TODO 1: give every order its own id: 1, 2, 3.
        this.id = 0;   // replace this line
        this.customer = customer;
        this.unitCents = unitCents;
        // TODO 2: a quantity below 1 becomes 1.
        this.quantity = quantity;   // replace this line
    }

    public Order(String customer, long unitCents) {
        // TODO 3: hand off the customer, the price and a quantity of 1.
        this("?", 0, 0);   // replace this line
    }

    public void add(int more) {
        // TODO 4: add to the quantity, but ignore 0 and negative amounts.
    }

    public void add() {
        // TODO 5: add one item through add(int).
    }

    public long totalCents() {
        return quantity * unitCents;                 // int * long is promoted to long: no int overflow
    }

    public String size() {
        // TODO 6: "single" for 1, "small" for 2 to 9, "bulk" for 10 or more.
        return "?";   // replace this line
    }

    public static int placed() {
        return ordersPlaced;
    }

    public String describe() {
        return "#" + id + " " + customer + " x" + quantity + " " + size() + " " + totalCents();
    }

    public static void main(String[] args) {
        Order a = new Order("Ana", 250, 9);
        Order b = new Order("Ben", 1_000);
        Order c = new Order("Cy", 99, 0);
        a.add();                                     // 9 → 10: crosses into "bulk"
        b.add(-3);                                   // ignored
        c.add(1);                                    // 1 → 2
        System.out.println(a.describe());
        System.out.println(b.describe());
        System.out.println(c.describe());
        System.out.println("orders placed: " + Order.placed());
    }
}
```

Expected output:

```text
#1 Ana x10 bulk 2500
#2 Ben x1 single 1000
#3 Cy x2 small 198
orders placed: 3
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
// Order.java · run with: java Order.java
public class Order {
    private static int ordersPlaced = 0;             // class-wide: how many orders exist

    private final int id;                            // fixed at construction
    private final String customer;
    private final long unitCents;                    // money as long cents
    private int quantity;                            // the only field that changes

    public Order(String customer, long unitCents, int quantity) {
        this.id = ++ordersPlaced;                    // prefix ++: count first, then use the new value, so ids start at 1
        this.customer = customer;
        this.unitCents = unitCents;
        this.quantity = Math.max(1, quantity);       // "at least 1": 0 or negative becomes 1
    }

    public Order(String customer, long unitCents) {
        this(customer, unitCents, 1);                // one line: the id rule runs for this constructor too
    }

    public void add(int more) {
        if (more > 0) {                              // ignore 0 and negative amounts
            quantity += more;
        }
    }

    public void add() {
        add(1);                                      // overload delegates to add(int)
    }

    public long totalCents() {
        return quantity * unitCents;                 // int * long is promoted to long: no int overflow
    }

    public String size() {
        if (quantity == 1) {
            return "single";
        } else if (quantity < 10) {
            return "small";
        } else {
            return "bulk";                           // unconditional last branch: every path returns
        }
    }

    public static int placed() {
        return ordersPlaced;
    }

    public String describe() {
        return "#" + id + " " + customer + " x" + quantity + " " + size() + " " + totalCents();
    }

    public static void main(String[] args) {
        Order a = new Order("Ana", 250, 9);
        Order b = new Order("Ben", 1_000);
        Order c = new Order("Cy", 99, 0);
        a.add();                                     // 9 → 10: crosses into "bulk"
        b.add(-3);                                   // ignored
        c.add(1);                                    // 1 → 2
        System.out.println(a.describe());
        System.out.println(b.describe());
        System.out.println(c.describe());
        System.out.println("orders placed: " + Order.placed());
    }
}
```

```
#1 Ana x10 bulk 2500
#2 Ben x1 single 1000
#3 Cy x2 small 198
orders placed: 3
```

Two experiments confirm the compiler rules from this chapter:

- Add `int add(int more)` next to `void add(int more)`, and you get `method add(int) is already defined in class Order`.
- Delete the final `else` branch of `size()`, and you get `missing return statement`.

</details>

## Common pitfalls

**Copying a constructor's body instead of delegating**
- *Symptom:* everything works today. Months later, a new rule (a unique id, a validation check) applies to objects built one way but not another, as with the duplicate `#0` tickets in section 6.
- *Cause:* the short constructor or overload repeats the full one's logic. A change made in one place never reaches the copy. Tests that check only today's output can't catch it.
- *Fix:* make short constructors call `this(...)`, and make short overloads call the full overload. Read the spec's exact words too: "one line" or "by calling X" is part of the requirement, not a suggestion.

**Overloads that differ only in return type**
- *Symptom:* `method twice(int) is already defined in class Counter`.
- *Cause:* javac tells overloads apart by their parameter lists only. The return type and `static` play no part.
- *Fix:* change the parameter list or the name.

**`missing return statement` when every case seems to be covered**
- *Symptom:* a method doesn't compile. It has `if (x > 0) return …;` and nothing after it, or two `if`s that together cover every value.
- *Cause:* javac's flow analysis checks paths, not values. A path that can reach the closing brace has no return value. (A C compiler would accept this, and using the result would be undefined behavior.)
- *Fix:* make the last case unconditional, with an `else` or a final `return`.

**`non-static … cannot be referenced from a static context`**
- *Symptom:* a static method (often `main`) uses an instance field or method, or calls one through the class name, such as `Wallet.balance()`.
- *Cause:* static code has no `this`, so a bare instance member doesn't say which object it belongs to. It makes no difference how many objects exist: the question is *which* object, not *when*.
- *Fix:* name an object (`ana.balance()`, or a parameter such as `c.count`). Don't make the member static, unless the data really is class-wide.

**Assuming fields are set when the code compiles**
- *Symptom:* you're not sure when a static field gets its value, or you believe that only the first object's fields get zeroed.
- *Cause:* mixing up what javac does with what the JVM does.
- *Fix:* remember that javac only writes instructions. The JVM runs `<clinit>` at run time, on the class's first active use. `new` zeroes the fields of *every* object it creates.

**Self-assignment in a constructor**
- *Symptom:* a field stays `0` or `null` after construction. `Point(int x, int y) { x = x; this.y = y; }` gives the point `0,4` for `new Point(3, 4)`.
- *Cause:* the parameter shadows the field, so `x = x` assigns the parameter to itself. javac compiles it without a warning, even with `-Xlint:all`. IntelliJ IDEA does flag it.
- *Fix:* write `this.x = x`. If you declare the field `final`, the mistake becomes a compile error.

**Calling `new` inside a constructor to "init" the object**
- *Symptom:* the object stays empty. With a `final` field, you get `variable label might not have been initialized`.
- *Cause:* `new Bat(label, 100);` inside a constructor builds a second, separate object and throws it away.
- *Fix:* delegate with `this(label, 100);`.

**The missing no-argument constructor**
- *Symptom:* `constructor Wallet in class Wallet cannot be applied to given types` on `new Wallet()`. Later, frameworks that create objects for you, such as JSON and database libraries, can fail for the same reason.
- *Cause:* Java supplies a no-argument constructor only when a class declares no constructor at all.
- *Fix:* declare one explicitly if callers or frameworks need it.

**Static state that changes, on a server**
- *Symptom:* one user sees another user's data. Counters lose updates under load. Unit tests pass alone but fail when run together.
- *Cause:* a backend serves many requests at once on different threads, all running the same code. Suppose a `static` field, or a field on one shared object, stores data about one request, such as the current user. Every other request can see it. And `++` on a shared field is three separate steps (see "Going deeper").
- *Fix:* keep per-request data in local variables and parameters. Keep static fields for constants and genuinely class-wide facts. Use thread-safe types for shared counters.

**Calling a static method through a variable**
- *Symptom:* code looks as if it's about one object, but it isn't. `Counter c = null; c.created();` even runs without a `NullPointerException`.
- *Cause:* javac compiles the call to `invokestatic`, using only the variable's declared type. It never uses the variable's value.
- *Fix:* call static methods through the class name: `Counter.created()`. IntelliJ IDEA warns about calls through an instance.

**Overload choices that surprise**
- *Symptom:* `System.out.println('A' + 1)` prints `66`; `log(5)` picks `log(double)` over `log(Object)`.
- *Cause:* javac picks from declared types, in phases. `'A' + 1` is an `int`, and widening wins over boxing.
- *Fix:* know the three phases. Don't write overloads with the same number of parameters that behave differently. The book *Effective Java* advises you to use overloading with care, and to give such methods different names instead.

## Things to remember

These are the points worth knowing by heart. Each heading below is a question to yourself. Say or write
down what you remember about it, then open it and compare.

A ★ marks what suits a **memory palace**: you picture each item at a spot along a route you know well,
such as the rooms of your home. It works best for lists, numbers, ordered steps and names. The
[index page](/synapse/from-bytes-to-backends/index) has a simple plan for coming back to these lists.

<details>
<summary><strong>Definitions:</strong> instance and static field, <code>this</code>, overloading, overriding, shadowing, varargs, constructor chaining, <code>&lt;init&gt;</code> and <code>&lt;clinit&gt;</code>, lost update</summary>

- **Instance field:** one copy per object. **Static field:** one copy per class.
- **`this`:** the hidden first argument of every instance method. It's the object the method was called on.
- **Overloading:** several methods with one name and different parameter lists. `javac` chooses at compile time.
- **Overriding:** a subclass replaces a parent's method. The JVM chooses at run time.
- **Shadowing:** a parameter or local variable with a field's name hides the field. `this.name` still reaches it.
- **Varargs:** `int... values` accepts any number of `int`s and arrives as an `int[]`. It must be the last parameter.
- **Constructor chaining:** `this(...)` hands the work to another constructor of the same class.
- ★ **`<init>`:** a constructor's name in the class file. **`<clinit>`:** the class's static initialization. It runs once, at the class's first active use. Reading a compile-time constant isn't a use.
- **Lost update:** two threads read the same value, both add 1, and one addition disappears.

</details>

<details>
<summary><strong>Rules:</strong> static code, <code>return</code>, telling overloads apart, the free constructor, delegating, default values, two habits</summary>

- Static code has no `this`, so it can't use an instance member without naming an object.
- Every path through a non-`void` method must end in `return` or `throw`. `javac` checks paths, not values.
- ★ Only the number, types and order of the parameters tell overloads apart. The return type, `static` and the parameter names don't.
- Java writes a no-argument constructor only when the class declares no constructor at all.
- Short constructors call `this(...)`, and short overloads call the full overload. Then each rule lives in one place.
- ★ Locals have no default value. Fields and array elements start at `0`, `0.0`, `false`, `'\u0000'` or `null`.
- `x = x;` in a constructor assigns the parameter to itself. Write `this.x = x;`.
- Call static methods through the class name, not through a variable.

</details>

<details>
<summary><strong>★ The three phases of choosing an overload, in order:</strong> and what happens when a phase finds several matches</summary>

1. Exact match or widening
2. Boxing and unboxing
3. Varargs

The first phase with a match wins. Within a phase, the most specific method wins. If there isn't one, the call is ambiguous and doesn't compile.

</details>

<details>
<summary><strong>★ What happens on <code>new</code>, in order:</strong> four steps, from empty memory to a finished object</summary>

1. Allocate the object and set every field to zero.
2. Run the constructor, which first runs `this(...)` or `super(...)`.
3. After `super(...)`, run the field initializers in source order.
4. Run the rest of the constructor body.

</details>

<details>
<summary><strong>Facts:</strong> slot 0, <code>++</code> and threads, code before <code>this(...)</code></summary>

- ★ An instance method keeps `this` in local slot 0. In a static method, the first parameter takes slot 0.
- `++` on a field is three steps: read, add, write. It isn't safe when several threads share the field.
- ★ Since Java 25 (JEP 513), statements may come before `this(...)` or `super(...)`, if they don't use the object being built.

</details>

## Check yourself

**1. Complete the faded example.** In this `Battery` class, write four members:

- the 1-parameter constructor, in one line: a battery made without a percent starts at 100, and `batteriesMade` still goes up by exactly 1;
- `charge(int points)`: never above 100, reusing `clamp`;
- `charge()`: fills to 100 by calling `charge(int)`;
- a static `made()`.

Then predict the output of the `main` shown in the worked example, and say what `Battery.use(10);` in `main` does.

<details>
<summary>Answer</summary>

```java
public Battery(String label) { this(label, 100); }
public void charge(int points) { percent = clamp(percent + points); }
public void charge() { charge(100); }
static int made() { return batteriesMade; }
```

The whole class, with those members in place:

```java run
// Battery.java · run with: java Battery.java
public class Battery {

    private static int batteriesMade = 0;            // one copy for the whole program

    private final String label;                      // each battery has its own label...
    private int percent;                             // ...and its own charge, 0 to 100

    public Battery(String label, int percent) {      // the full constructor: the only one that does the work
        this.label = label;
        this.percent = clamp(percent);               // never trust input: 130 becomes 100, -5 becomes 0
        batteriesMade++;
    }

    public Battery(String label) {
        this(label, 100);                            // supply the default, hand off: counted exactly once
    }

    public void use(int points) {
        percent = clamp(percent - points);           // draining past 0 stops at 0
    }

    public void charge(int points) {
        percent = clamp(percent + points);           // charging past 100 stops at 100
    }

    public void charge() {
        charge(100);                                 // overload delegates: any rule added to charge(int) applies here too
    }

    public String describe() {
        return label + " " + percent + "%";
    }

    static int clamp(int value) {                    // static: works only on its parameter
        if (value < 0) return 0;
        if (value > 100) return 100;
        return value;
    }

    static int made() {                              // static method reading a static field
        return batteriesMade;
    }

    public static void main(String[] args) {
        Battery phone = new Battery("phone", 40);
        Battery drill = new Battery("drill");        // Battery(String) → Battery(String, int)
        Battery torch = new Battery("torch", -5);    // clamped to 0

        phone.charge(25);                            // 65
        phone.charge(50);                            // 115, clamped to 100
        drill.use(70);                               // 30
        torch.charge();                              // 100
        torch.use(30);                               // 70

        System.out.println(phone.describe());
        System.out.println(drill.describe());
        System.out.println(torch.describe());
        System.out.println("batteries made: " + Battery.made());

        // Battery.use(10);                          // error: non-static method use(int) cannot be referenced from a static context
    }
}
```

```
phone 100%
drill 30%
torch 70%
batteries made: 3
```

For `new Battery("drill")`, `batteriesMade++` runs once. The 1-parameter constructor has no `++` of its own, and the 2-parameter body runs once.

`Battery.use(10);` doesn't compile: `non-static method use(int) cannot be referenced from a static context`. `use` reads and writes `percent`, which means `this.percent`, and the call doesn't say which battery to drain. Fix it by naming an object: `phone.use(10)`.

You could also copy the 2-parameter constructor's body into the 1-parameter one, or set `percent = 100` directly in `charge()`. The program would print the same four lines, but you'd have the same logic in two places (see Common pitfalls).

</details>

**2. Predict the output, how many `Lamp` objects exist, and how many times `made++` runs during `new Lamp()`.**

```java
public class Lamp {
    static int made = 0;
    int watts;

    Lamp(int watts) { this.watts = watts; made++; }
    Lamp() { this(60); made++; }

    public static void main(String[] args) {
        Lamp a = new Lamp();
        Lamp b = new Lamp(100);
        Lamp c = a;
        System.out.println(made + " " + c.watts);
    }
}
```

<details>
<summary>Answer</summary>

It prints `3 60`.

- **Objects:** two exist. `c = a` copies a reference and creates nothing.
- **`made++` during `new Lamp()`:** it runs twice. The first time is in `Lamp(int)`, during the hand-off. The second is in `Lamp()`, after `this(60)` returns.
- **The third count** comes from `new Lamp(100)`.

So `made` is 3 although only two lamps exist. That's the bug that delegating is meant to prevent: count in one constructor only.

</details>

**3. What does each call print, and in which phase (1 = exact or widening, 2 = boxing, 3 = varargs) does javac find it?**

```java
public class Pick {
    static String f(long x)    { return "long"; }
    static String f(Integer x) { return "Integer"; }
    static String f(Object x)  { return "Object"; }
    static String f(int... xs) { return "varargs"; }

    public static void main(String[] args) {
        System.out.println(f(7) + " " + f(3.0) + " " + f(7, 8) + " " + f('A'));
    }
}
```

<details>
<summary>Answer</summary>

It prints `long Object varargs long`.

- `f(7)`: phase 1, since `int` widens to `long`. `Integer` would need boxing, so javac never considers it.
- `f(3.0)`: phase 2. Turning a `double` into a `long` would be narrowing, so phase 1 finds nothing. Boxing gives a `Double`, which fits `Object` but not `Integer`.
- `f(7, 8)`: phase 3, since only the varargs method takes two arguments.
- `f('A')`: phase 1, since `char` widens to `long`.

</details>

**4. Judge each marked line on its own: does it compile, and why?**

```java
public class Counter {
    private int count;
    private static int total;

    void add() { count++; total++; }                         // line A
    static void reset() { total = 0; count = 0; }            // line B
    static int twice(int x) { return 2 * x; }
    static long twice(int x) { return 2L * x; }              // line C
    static int half(int x) { if (x > 0) return x / 2; }      // line D
}
```

<details>
<summary>Answer</summary>

- **A compiles.** `add()` is an instance method, so `count++` means `this.count++`. Instance code can always reach the static field `total`.
- **B is an error:** `non-static variable count cannot be referenced from a static context`. A static method has no `this`, so `count` doesn't say whose count. `static void reset(Counter c) { total = 0; c.count = 0; }` compiles, even though `count` is `private`.
- **C is an error:** `method twice(int) is already defined in class Counter`. javac doesn't use the return type to tell overloads apart.
- **D is an error:** `missing return statement`. When `x` is 0 or negative, the method reaches its end without a value.

To check this yourself, put one marked line in the class at a time. With all four lines present, javac reports only B and C. Once its earlier checks fail, it doesn't run the flow analysis that finds D.

</details>

**5. Write `Order.java` from the spec in the worked examples.** Then:

- Predict the first three lines of output. Each one involves an edge case: crossing into "bulk", a negative `add`, and a quantity of 0.
- Add `int add(int more)` next to `void add(int more)`. What does javac say?
- Undo that, and delete the final `else` of `size()`. What does javac say now?

<details>
<summary>Answer</summary>

The output is `#1 Ana x10 bulk 2500`, `#2 Ben x1 single 1000`, `#3 Cy x2 small 198`, then `orders placed: 3`.

The key decisions:

- Assign the id in the full constructor, with `++ordersPlaced`. The `++` comes first, so ids start at 1.
- Make the 2-parameter constructor and `add()` delegate in one line.
- Make `add(int)` ignore amounts of 0 or below.
- End `size()` with an unconditional branch.

The two experiments give `method add(int) is already defined in class Order` and `missing return statement`.

The full class:

```java run
// Order.java · run with: java Order.java
public class Order {
    private static int ordersPlaced = 0;             // class-wide: how many orders exist

    private final int id;                            // fixed at construction
    private final String customer;
    private final long unitCents;                    // money as long cents
    private int quantity;                            // the only field that changes

    public Order(String customer, long unitCents, int quantity) {
        this.id = ++ordersPlaced;                    // prefix ++: count first, then use the new value, so ids start at 1
        this.customer = customer;
        this.unitCents = unitCents;
        this.quantity = Math.max(1, quantity);       // "at least 1": 0 or negative becomes 1
    }

    public Order(String customer, long unitCents) {
        this(customer, unitCents, 1);                // one line: the id rule runs for this constructor too
    }

    public void add(int more) {
        if (more > 0) {                              // ignore 0 and negative amounts
            quantity += more;
        }
    }

    public void add() {
        add(1);                                      // overload delegates to add(int)
    }

    public long totalCents() {
        return quantity * unitCents;                 // int * long is promoted to long: no int overflow
    }

    public String size() {
        if (quantity == 1) {
            return "single";
        } else if (quantity < 10) {
            return "small";
        } else {
            return "bulk";                           // unconditional last branch: every path returns
        }
    }

    public static int placed() {
        return ordersPlaced;
    }

    public String describe() {
        return "#" + id + " " + customer + " x" + quantity + " " + size() + " " + totalCents();
    }

    public static void main(String[] args) {
        Order a = new Order("Ana", 250, 9);
        Order b = new Order("Ben", 1_000);
        Order c = new Order("Cy", 99, 0);
        a.add();                                     // 9 → 10: crosses into "bulk"
        b.add(-3);                                   // ignored
        c.add(1);                                    // 1 → 2
        System.out.println(a.describe());
        System.out.println(b.describe());
        System.out.println(c.describe());
        System.out.println("orders placed: " + Order.placed());
    }
}
```

```
#1 Ana x10 bulk 2500
#2 Ben x1 single 1000
#3 Cy x2 small 198
orders placed: 3
```

</details>

**6. Predict the output** (see "Going deeper": where do field initializers go?).

```java
public class Seq {
    static int next = 0;
    int id = ++next;
    int copies;

    Seq() { this(1); }
    Seq(int copies) { this.copies = copies; }

    public static void main(String[] args) {
        Seq x = new Seq();
        Seq y = new Seq(3);
        System.out.println(x.id + " " + y.id + " " + next);
    }
}
```

<details>
<summary>Answer</summary>

It prints `1 2 2`. javac pastes the initializer `id = ++next` only into `Seq(int)`, the constructor that calls `super()`. `Seq()` starts with `this(1)`, so it doesn't run the initializer a second time. Each object runs `++next` exactly once.

</details>

**7. On JDK 25, does each version of this constructor compile?** (It's the 2-parameter constructor of `Order`.)

```java
// Version A
public Order(String customer, long unitCents) {
    long safe = unitCents < 0 ? 0 : unitCents;
    this(customer, safe, 1);
}

// Version B
public Order(String customer, long unitCents) {
    System.out.println("order " + (placed() + 1) + " starts as " + size());
    this(customer, unitCents, 1);
}
```

<details>
<summary>Answer (compiled with JDK 25)</summary>

- **Version A compiles.** Its prologue only computes a value from the parameters.
- **Version B is rejected,** with `cannot reference size() before supertype constructor has been called`. `size()` is an instance method, so calling it uses the object before it's initialized. `placed()` is static, so on its own it would be fine.

Before Java 25 (without preview features), both versions fail. The statement before `this(...)` is rejected with `call to this must be first statement in constructor`.

</details>

**8. Can a static method be overloaded?**

<details>
<summary>Answer</summary>

Yes. Overloading looks only at parameter lists, so static or instance makes no difference. `Math.max` has four static overloads, and a static `f(int)` can sit next to an instance `f(long)`.

A static method and an instance method with the *same* parameter list clash, with `method g(int) is already defined`.

You can overload a static method, but you can't override it. A subclass can only hide it.

</details>

## References

- **Roadmap M1, "Java fundamentals":** the "Methods" topic (parameters, return values, overloading, scope, static vs instance) and "Coming from C" (classes instead of structs).
- **Java Language Specification, Java SE 25:**
  - [§8.4.2 Method Signature](https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.2)
  - [§8.8.7 Constructor Body](https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7) and [§8.8.9 Default Constructor](https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.9)
  - [§12.4.1 When Initialization Occurs](https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.4.1)
  - [§12.5 Creation of New Class Instances](https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)
  - [§14.22 Unreachable Statements](https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.22)
  - [§15.12.2 Compile-Time Step 2: Determine Method Signature](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2) (the three phases and "most specific")
  - [Chapter 16, Definite Assignment](https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html)
- **Java Virtual Machine Specification, Java SE 25:** [§4.10 Verification of class Files](https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-4.html#jvms-4.10) (including §4.10.2.4, instance initialization methods and newly created objects) and [§5.5 Initialization](https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-5.html#jvms-5.5).
- **[JEP 513: Flexible Constructor Bodies](https://openjdk.org/jeps/513)**, delivered in JDK 25.
- **Dev.java:** [Classes and Objects](https://dev.java/learn/language/oop/classes-objects/), [Defining Methods](https://dev.java/learn/language/oop/classes-objects/defining-methods/), [Providing Constructors for your Classes](https://dev.java/learn/language/oop/classes-objects/defining-constructors/) and [More on Classes](https://dev.java/learn/language/oop/classes-objects/more-on-classes/) (`this` and static members).
- **Java SE 25 API:** [`java.lang.Math`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html) (for example, the four `max` overloads).
- **[Effective Java, 3rd edition](https://www.informit.com/store/effective-java-9780134685991)** by Joshua Bloch: Item 52, "Use overloading judiciously".
