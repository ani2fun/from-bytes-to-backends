---
title: "static, final, Access Modifiers and Immutability"
summary: "Who can use a member, what final really locks, and how to build an immutable class with defensive copies that keep its insides safe."
---

# `static`, `final`, Access Modifiers and Immutability

*Java from Zero · Unit 1 · Lesson 8*

> I compiled and ran every program in this chapter on **OpenJDK 21.0.13**. Nothing here changed in later releases, so Java 25 prints the same output.

---

## The short version

- **`private` hides a member's name from other classes. It works per class, not per object**: code inside `Account` may read `other.balance`. Hiding fields is how a class protects its invariants, the rules that must always hold for its objects.
- **`final` locks the variable (the box), never the object it points to.** You can't point `final int[] scores` at another array, but `scores[0] = 1` still compiles.
- **A constructor must write every `final` field exactly once, on every path.** Count the writes along each path. 0 gives "might not have been initialized", and 2 gives "might already have been assigned". The zero that `new` writes never counts.
- **The recipe for an immutable class** (one whose objects never change): `private final` fields, no setters, a `final` class, "change" methods that return a new object, and no changeable insides shared with other code.
- **Defensive copies close both doors.** Copy in: the constructor copies first, checks the copy and stores it. Copy out: getters return a copy. `clone()` copies one level only, so nested arrays need a deep copy.

## Why it matters

A backend shares objects all the time. Many requests read the same configuration object, price list or cached user at once. If any code holding a reference can change that object, one request can quietly corrupt what another one sees. The bug then shows up far from the line that caused it. It's also hard to reproduce, because it depends on which request ran first.

`private`, `final` and immutable classes answer two questions about an object's data:

- **Who may change it?**
- **May anyone change it at all?**

Get them right, and you can hand one object to a thousand requests without worrying that any of them will change it.

---

## 1. Access modifiers: who may use a member

Every field, method and constructor has a visibility level. Think of an office building. Some rooms are open to the public, some are for staff, and some are for one team only. javac is the guard at every door: if code outside the allowed area writes `a.balance`, the program doesn't compile.

| Modifier | Who can use the member |
| --- | --- |
| `private` | code inside the same class |
| *(no keyword)*, called package-private | the same class, plus every class in the same package |
| `protected` | the package, plus subclasses (inheritance comes in Unit 4) |
| `public` | all code |

![Four nested rings: public outermost, then protected, package-private and private innermost. A side panel shows this.balance > other.balance compiling inside class Account.](_assets/U01-L08/access-modifiers.png)

*What to notice: each ring adds more code that may use the member. On the right, a method of `Account` reads another `Account`'s private field. `private` is about which class the code is in, not which object.*

A **package** is a named group of classes, declared by a line like `package bank;` at the top of each file. Small programs with no `package` line live in the *unnamed package*. For them, package-private and `public` behave the same.

**`private` works per class, not per object.** Code inside `Account` may read the private fields of *any* `Account`, not just `this`:

```java run
public class Account {
    private long balance;                        // only code inside Account can use this

    Account(long balance) { this.balance = balance; }

    boolean richerThan(Account other) {
        return this.balance > other.balance;     // compiles: same class, another object
    }

    public static void main(String[] args) {
        System.out.println(new Account(500).richerThan(new Account(300)));
    }
}
```

Output:

```text
true
```

**Why bother?** An **invariant** is a rule that must always hold for an object, such as "the balance is never negative."

- **If `balance` is `public`,** any line anywhere can set it to -500.
- **If it's `private`,** and only a `withdraw` method that checks the amount can change it, then the class is the only place that can break the rule. So it's also the only place you have to check.

That idea is called **encapsulation**. A cash machine works the same way: you can ask it for money, but you can't reach into the box, so every withdrawal goes through its checks.

**Coming from C.** C hides things per *file*. A `static` function at file scope is invisible to other `.c` files, and an opaque struct (declared in the header, defined only in the `.c` file) hides its fields. Java hides per *member of a class*. Careful with the C habit: Java's `static` has nothing to do with hiding. It means "one copy, owned by the class."

---

## 2. `final` variables: primitives vs references

You can assign a `final` variable only once. After that, javac rejects any assignment to it.

- For a **primitive**, like `final int max = 5;`, that freezes the value.
- For a **reference**, like `final int[] scores = {90, 80};`, it freezes **the arrow**: which object the variable points to. It doesn't protect the object at the other end at all.

Picture a house address engraved in a metal plate. Nobody can change which house the plate names. But anyone who has the address can still go there and move the furniture.

![A frame with two locked boxes: final int max = 5, and final int[] scores pointing to an unlocked int array {90, 80} on the heap. Below, max = 6 and scores = new int[2] are errors, while scores[0] = 1 compiles.](_assets/U01-L08/final-locks.png)

*What to notice: the locks are on the boxes in the frame. The array on the heap has no lock, so any code that holds an arrow to it can change its cells.*

Here's what javac says, from a real compile:

```text
max = 6;               error: cannot assign a value to final variable max
scores = new int[2];   error: cannot assign a value to final variable scores
scores[0] = 1;         compiles
```

**Coming from C.** `final int max` is like C's `const int max`. `final int[] scores` is like `int *const scores`: the pointer can't move, but you can still write through it. C's other form, `const int *p` (a pointer you can't write through), has no Java equivalent, because Java has no read-only reference. The only way to stop changes through a reference is to make the object itself unchangeable (section 4).

**Final parameters.** A classic mistake is to reassign a parameter and expect the caller to see it. `void reset(final int[] a)` turns that into a compile error: `final parameter a may not be assigned`. Writing through the parameter (`a[0] = 0`) still compiles, and it does change the caller's array.

**Why javac may report only one of two errors.** javac checks different rules in different passes, and it can stop after a pass that finds an error. So if a file breaks two rules, you may see the second error only after you fix the first. That's normal.

---

## 3. `final` fields and `static final` constants

### A `final` field: exactly once, on every path

You must assign a `final` field exactly once, either at its declaration or in a constructor. To check this, javac uses **definite assignment**, a flow analysis like the one that reports "missing return statement". It follows **every path** the code could take through each constructor:

- By the closing brace, every path must have written each `final` field once. The field is then *definitely assigned*.
- No path may write a `final` field twice.

javac follows the **shape** of the code (its `if`s and `else`s), never the values. Suppose a constructor sets a field only `if (seat != null)`. It makes no difference to javac that every caller happens to pass a non-null seat.

**Picture each `final` field as a box on a paper form that you fill in with a pen.** You must fill it in before you hand in the form (the closing brace), and you can't erase what you wrote (no second write).

**The method: count the writes per path.** For each path through the constructor, count the lines with `this.field =` **on the left**. Reading a parameter on the right side counts for nothing. Every count must be exactly **1**.

| Count on some path | javac says | Reported at |
| --- | --- | --- |
| 0 | `variable x might not have been initialized` | the constructor's closing brace |
| 2 | `variable x might already have been assigned` | the second write |

The word "might" in both messages means "on at least one path."

![Two panels tracing paths through a constructor. In the first, path A (level > 3) writes this.level twice and fails. In the second, an else makes every path write it exactly once.](_assets/U01-L08/count-per-path.png)

*What to notice: the yellow lines are the writes. Follow each coloured path and count the yellow lines it passes. An `if` without an `else` creates a path that skips the block, so check that path first.*

Here's a class that breaks the rule both ways:

```java
class Gate {
    private final int code;
    private final boolean open;

    Gate() {                        // K1
        this(0);
    }

    Gate(int code) {                // K2
        this.code = code;
        if (code > 0) {
            this.open = true;
        }
        this.open = false;
    }

    Gate(int code, boolean open) {  // K3
        this.code = code;
    }
}
```

```
Gate.java:14: error: variable open might already have been assigned
        this.open = false;
Gate.java:19: error: variable open might not have been initialized
    }
```

| Constructor | Path | `code` | `open` | Result |
| --- | --- | --- | --- | --- |
| K1 | `this(0)` | handed to K2 | handed to K2 | compiles |
| K2 | `code > 0` | 1 | **2** | "might already have been assigned" |
| K2 | `code <= 0` | 1 | 1 | fine, but one bad path is enough |
| K3 | the only path | 1 | **0** | "might not have been initialized" |

Two details in this table are easy to miss:

- **K3's parameter `open` is not the field.** A parameter with the same name as a field is a separate box in the constructor's frame. A bare `open` means the parameter. Only `this.open = open;` fills the field. This is called *shadowing*: the nearer name hides the farther one.
- **K1 assigns nothing itself, and that's correct.** A constructor that starts with `this(...)` hands the whole job to another constructor, which runs to the end first. After it returns, every `final` field counts as assigned. If you then write one again, as in `this(1, true); this.open = false;`, that's a second write.

### Why the zero from `new` doesn't count

`new` zeroes an object's memory before any constructor runs. So a field that nobody assigns reads as `0`, `false` or `null`. For an ordinary field, that's legal. For a `final` field, javac refuses to accept it. Here's why:

- `final` promises that **the constructor chooses** the value, and that it never changes.
- Nobody chose the zero. If it counted, a forgotten or mistyped line would compile. The field would then be frozen at zero forever, because no method can ever assign it later.

In an ordinary field, the same bug is silent. Can you spot it here?

```java run
public class FanDemo {
    public static void main(String[] args) {
        Fan f = new Fan(3, true);
        System.out.println(f.speed() + " " + f.isOn());
    }
}

class Fan {
    private int speed;            // not final
    private final boolean on;     // final

    Fan(int speed, boolean on) {
        speed = speed;            // line S: assigns the parameter to itself
        this.on = on;             // line T
    }

    int speed() { return speed; }
    boolean isOn() { return on; }
}
```

Output:

```text
0 true
```

Line S compiles, and every `Fan` has speed `0`. If you make `speed` final, the same typo becomes `variable speed might not have been initialized`. You find it at compile time instead of in production. The fix is `this.speed = speed;`.

### `static final` constants, `<init>` and `<clinit>`

A `static final` field exists once per class, and you assign it once: at its declaration, or in a `static { ... }` block. By convention, its name is in `UPPER_SNAKE_CASE`:

```java
class Limits {
    static final int MAX_STOPS = 5;        // a real constant: an int has no insides to change
    static final int[] CAPS = {10, 20};    // a locked reference to an array anyone can change
}
```

Real constants are primitives and `String`s, because nothing can change them. `CAPS` is the section 2 trap in a more dangerous place. The whole program shares it, and any class in the package can write `Limits.CAPS[0] = 99`. The fix is to make the array `private` and offer a method that returns `CAPS.clone()`.

**Where do these assignments actually run?** javac writes two kinds of hidden method into `.class` files. Their names use angle brackets, so no Java code can call them; only the JVM can.

- **`<init>`** (*initialize an instance*): javac turns **each constructor** into one `<init>` method. It runs **once per object**, right after `new` zeroes the memory. It has `this`, and it's where instance fields get their values.
- **`<clinit>`** (*class initialize*): javac gathers **all static field initializers and all `static { }` blocks** of a class, in source order, into one `<clinit>`. The JVM runs it **once per class**, at the class's first active use (the first `new`, the first static method call, or the first use of a static field). It has no `this`, and it's where static fields get their values.

  One exception: reading a constant doesn't count. Take a `static final` primitive or `String` constant, such as `static final int MAX = 5;`. `javac` pastes its value into the code that uses it, so the JVM doesn't initialize the class ([JLS §12.4.1](https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.4.1)).

Think of a café. Opening up in the morning happens once, when the first customer needs it: that's `<clinit>`. Making a coffee happens for every order: that's `<init>`.

```java run
public class InitDemo {
    public static void main(String[] args) {
        System.out.println("main starts");
        Box a = new Box(1);
        Box b = new Box(2);
        System.out.println("created = " + Box.created);
    }
}

class Box {
    static int created;                    // static field: one per class
    static final int[] CAPS = {10, 20};    // static initializer → goes into <clinit>
    private final int id;                  // instance field: one per object

    static {                               // static block → also goes into <clinit>
        System.out.println("<clinit>: class Box set up");
    }

    Box(int id) {                          // this constructor becomes <init>
        this.id = id;
        created++;
        System.out.println("<init>: object " + id);
    }
}
```

Output:

```text
main starts
<clinit>: class Box set up
<init>: object 1
<init>: object 2
created = 2
```

![A timeline: main starts; at new Box(1), the class's first active use, <clinit> runs once, then <init> for object 1; new Box(2) runs only <init> for object 2.](_assets/U01-L08/init-vs-clinit.png)

*What to notice: `<clinit>` ran once, and only when `new Box(1)` first touched the class, after `main starts`. `<init>` ran once per object.*

You can see this with `javap`:

- `javap -c InitDemo` shows the instructions javac wrote for each `new Box(...)`. First comes `new` (allocate and zero the object), then `invokespecial Box."<init>":(I)V` (run the constructor on it).
- `javap -p Box` lists the hidden methods with friendlier names: `Box(int);` for `<init>` and `static {};` for `<clinit>`.

**Coming from C.** `<init>` is like a `box_init(self, id)` function that runs right after `calloc`. `<clinit>` is like setting up C globals, with one difference. C sets up globals before `main` starts. Java runs `<clinit>` lazily, the first time the program actually uses the class.

---

## 4. Immutable classes: the recipe

An **immutable** object is one that can never change after its constructor finishes. You've probably used several: `String`, `Integer`, `BigDecimal` and `LocalDate`. When `BigDecimal.add` gives you a "changed" value, it hands you a new object and leaves the old one as it was.

It's like a printed receipt. If the amount is wrong, the shop doesn't edit your receipt. It prints a new one.

**The recipe** (Effective Java, Item 17):

1. Make every field `private final`.
2. Write no method that changes a field. That means no setters.
3. Make the class `final`. On a class, `final` means that no other class can *extend* it. Otherwise, a subclass could add fields that change, or override a method to behave differently.
4. Make every "change" return a new object.
5. Never share a changeable object, such as an array, with outside code (section 5).

```java
final class Money {                                // 3: no subclass can add a way to change it
    private final long cents;                      // 1: private final

    Money(long cents) { this.cents = cents; }

    long cents() { return cents; }                 // read-only access; there is no setCents (2)

    Money plus(Money other) {                      // 4: a "change" returns a new Money
        return new Money(Math.addExact(cents, other.cents));   // this object stays as it was
    }
}
```

**Why it's worth it:**

- **Share freely.** You can hand one `Money` or one config object to a thousand requests, and none of them can change it for the others.
- **Validate once.** If the constructor checks a rule, the rule holds for the object's whole life. No later method can break it.
- **Safe in more places later:** you can use immutable objects as map keys, and share them between threads without locks.

**The cost:** every change creates a new object. That's usually cheap, because the JVM allocates short-lived objects very quickly. For thousands of changes in a loop, use a changeable builder instead, like `StringBuilder`.

**Tracing immutable objects.** No line changes an immutable object, so you only have to follow the arrows. Only a line with `x = ...` moves an arrow. Before you look at the output, try to follow `t` and `u`:

```java run
public class TempDemo {
    public static void main(String[] args) {
        Temp t = new Temp(20);       // line 1
        Temp u = t;                  // line 2
        t.warmer(5);                 // line 3
        u = u.warmer(3);             // line 4
        t = t.warmer(1);             // line 5
        System.out.println(t.degrees() + " " + u.degrees() + " " + (t == u));
    }
}

final class Temp {
    private final int degrees;

    Temp(int degrees) { this.degrees = degrees; }

    int degrees() { return degrees; }

    Temp warmer(int by) { return new Temp(degrees + by); }
}
```

Output:

```text
21 23 false
```

![The state at the println: t points to Temp 21, u points to Temp 23, and Temp 20 and Temp 25 are greyed out as unreachable.](_assets/U01-L08/immutable-trace.png)

*What to notice: four `Temp` objects were created, and none of them ever changed. Line 3 built `Temp 25`, but nobody stored it, so it was lost at once. `Temp 20` became unreachable when lines 4 and 5 moved both arrows away from it.*

---

## 5. Defensive copies: copy in, copy out

`final` on an array field locks the field, not the array. So an "immutable" class that holds an array is only immutable if **no outside code ever holds an arrow to that array**. An arrow can get out through two doors:

- **Copy in:** the constructor stores a copy of the caller's array, never the caller's array itself. Otherwise, the caller keeps an arrow to the object's insides.
- **Copy out:** a getter returns a copy, never the field's array. Otherwise, every caller gets an arrow to the object's insides.

### How copy-out protects the object

**An analogy.** Think of a bank. A teller (the constructor) checks every deposit before writing it into the ledger (the private array). The counter (`private`) keeps customers from walking behind it.

- A **leaky getter** hands the customer *the real ledger*.
- A **safe getter** hands over *a photocopy*.

![Two columns, LEAKY and SAFE, each with three steps. In the leaky column, x = obj.scores() gives x an arrow through the private wall to the object's own array, and x[0] = -50 changes the object. In the safe column, x points to a separate copy.](_assets/U01-L08/copy-out.png)

*What to notice: look at row 2. The leaky getter returns the arrow, so the red arrow from `x` crosses the dashed `private` wall. `private` stops other code from naming the field. It can't stop code that you handed the arrow to.*

Here are the same steps, run on two versions of a `Scores` class. One has a leaky getter, and the other has `return scores.clone();`. Both constructors check that every score is 0 to 100:

```text
leaky average: 15      ← -50 got past the 0..100 check
safe average:  85      ← the object is untouched
caller's copy: -50     ← the caller changed only its own copy
```

Copy-out protects **the promise the constructor checked**. Without it, that check means nothing once somebody calls the getter.

### Copy first, then validate

If the constructor checks the data, it must check **the copy**, not the caller's array:

```java
Scores(int[] values) {
    int[] copy = values.clone();   // 1. copy first
    // 2. then validate copy: nobody else has an arrow to it
    this.values = copy;
}
```

Suppose you check the caller's array first and copy it afterwards. The caller can change the array between your check and your copy, and an invalid value gets in. It's like checking a passport and then letting the traveller swap it before you stamp it.

In single-threaded code, that's hard to arrange. Once threads are involved, it's a real attack. This kind of bug is called **time-of-check to time-of-use** (Effective Java, Item 50).

### `clone()` is shallow: one level only

`clone()` on an array copies **one level**: the slots of that array. If the slots hold references, the copy's slots point to **the same objects**. A 2D array shows it best, because each row is its own array object.

**An analogy.** An `int[][]` is a **page of addresses** (the outer array) pointing to **houses** (the rows).

- `clone()` photocopies the page. You get a new page with the same addresses, so both pages lead to the same houses.
- A deep copy photocopies the page **and builds a copy of every house**.

```java run
import java.util.Arrays;

public class DeepCopyDemo {
    public static void main(String[] args) {
        int[][] grid = {{1, 2}, {3, 4}};

        int[][] shallow = grid.clone();              // new outer array, SAME rows
        int[][] deep = new int[grid.length][];       // new outer array...
        for (int i = 0; i < grid.length; i++) {
            deep[i] = grid[i].clone();               // ...and a new copy of every row
        }

        grid[0][0] = 99;                             // change a number inside row 0
        grid[1] = new int[] {7, 7};                  // replace row 1 in grid's outer array

        System.out.println("grid:    " + Arrays.deepToString(grid));
        System.out.println("shallow: " + Arrays.deepToString(shallow));
        System.out.println("deep:    " + Arrays.deepToString(deep));
        System.out.println("shallow[0] == grid[0]? " + (shallow[0] == grid[0]));
        System.out.println("deep[0] == grid[0]?    " + (deep[0] == grid[0]));
    }
}
```

Output:

```text
grid:    [[99, 2], [7, 7]]
shallow: [[99, 2], [3, 4]]
deep:    [[1, 2], [3, 4]]
shallow[0] == grid[0]? true
deep[0] == grid[0]?    false
```

![Two panels. Right after copying: grid and shallow have different outer arrays whose arrows lead to the same two rows; deep has its own rows. After the changes: shared row 0 shows 99, grid's slot 1 points to a new row {7, 7}, and shallow still points to {3, 4}.](_assets/U01-L08/shallow-vs-deep.png)

*What to notice: changing a number **through** a shared row (`grid[0][0] = 99`) shows up in every shallow copy. Replacing a slot (`grid[1] = ...`) changes only that one outer array.*

**For nested objects you have two choices:**

- **Deep copy every level that can change:** a new outer array and a new copy of each row. For objects of your own classes, build each copy with a constructor.
- **Better: make the inner objects immutable.** If nothing inside can change, sharing it is harmless, and a one-level copy is enough. That's why a `String[]` field only ever needs `clone()`. The array's **slots** can change (`tags[0] = "x"`), so you copy the array. The `String` objects can't change, so they may stay shared.

### Default values depend on the slot's type

New slots, in arrays and in fields, start with a default value, and the default depends on **the slot's own type**:

| Slot type | Default |
| --- | --- |
| `byte`, `short`, `int`, `long` | `0` |
| `float`, `double` | `0.0` |
| `boolean` | `false` |
| `char` | `'\u0000'` (the character with number 0) |
| any reference type: `String`, `int[]`, `Money`, `Object`... | `null` |

An `int[][]` is an **array of `int[]`**. Its outer slots have type `int[]`, a reference type. So they start as `null`, not as `{0, 0}`. The `int` slots inside a row hold `0`, but only once that row exists.

```text
new int[3][2]                → [[0, 0], [0, 0], [0, 0]]   outer array + 3 rows; the rows' int slots are 0
new int[3][]                 → [null, null, null]         outer array only; no rows yet
Arrays.copyOf(<2 rows>, 3)   → [[1, 2], [3, 4], null]     2 arrows copied; the new slot gets null
```

![Three panels: new int[3][2] creates the outer array and three rows of zeros; new int[3][] creates three null slots; Arrays.copyOf of a 2-row array to length 3 shares the two rows and adds a null slot.](_assets/U01-L08/array-defaults.png)

*What to notice: the red `null` slots are reference slots with no row yet. Writing `slot[0] = ...` through one of them throws `NullPointerException`.*

Two more facts about defaults:

- **`'\u0000'` is not `null`.** It's a real `char` value. You can print it (it shows as nothing visible), compare it and do arithmetic with it. A `char` slot can never hold `null`: `char c = null;` gives `incompatible types: <null> cannot be converted to char`. **Coming from C:** in C, `'\0'`, `0` and `NULL` are all just zero, and you can compare them. In Java, a `char` and a reference are different kinds of slot.
- **Local variables get no default.** `int x; System.out.println(x);` doesn't compile (`variable x might not have been initialized`). Defaults apply only to fields and array slots, because `new` zeroes the memory it allocates.

---

## Going deeper

### Why `Cloneable` is considered broken

*(Effective Java, Item 13)*

`Cloneable` is an interface with **no methods**. `clone()` really lives in `Object`, as a `protected` method. Writing `implements Cloneable` just flips a switch:

- Without it, `Object.clone()` throws `CloneNotSupportedException`.
- With it, `Object.clone()` makes a field-by-field copy.

This program shows what goes wrong:

```java run
import java.util.Arrays;

public class CloneTrapDemo {
    public static void main(String[] args) throws CloneNotSupportedException {
        Team a = new Team(new int[] {3, 4});
        Team b = a.clone();                       // makes a second Team: does the constructor run?
        b.setScore(0, 99);                        // change b only... or so it looks
        System.out.println("a: " + a.describe());
        System.out.println("b: " + b.describe());
        System.out.println("a == b? " + (a == b));
        System.out.println("same scores array? " + a.sharesWith(b));

        Team c = new Team(a);                     // copy constructor: goes through the checks
        c.setScore(1, 7);
        System.out.println("a: " + a.describe() + "   c: " + c.describe());
    }
}

class Team implements Cloneable {
    private final int[] scores;

    Team(int[] scores) {
        System.out.println("constructor ran with " + Arrays.toString(scores));
        int[] copy = scores.clone();
        for (int s : copy) if (s < 0) throw new IllegalArgumentException("negative: " + s);
        this.scores = copy;
    }

    Team(Team other) { this(other.scores); }      // copy constructor reuses the main one

    void setScore(int i, int v) { scores[i] = v; }
    boolean sharesWith(Team other) { return scores == other.scores; }
    String describe() { return Arrays.toString(scores); }

    @Override
    public Team clone() throws CloneNotSupportedException {
        return (Team) super.clone();              // Object.clone: copies the fields, runs no constructor
    }
}
```

Output:

```text
constructor ran with [3, 4]
a: [99, 4]
b: [99, 4]
a == b? false
same scores array? true
constructor ran with [99, 4]
a: [99, 4]   c: [99, 7]
```

![Three lanes. new Team(a) passes through the constructor and gets its own array. a.clone() goes around the constructor and shares a's array. Serializing and reading back also skips the constructor and copies everything reachable.](_assets/U01-L08/clone-backdoor.png)

*What to notice: only the first lane goes through the constructor, the one place where the checks live.*

The four problems:

- **It's a back door.** `Object.clone()` runs **no constructor**, so it skips every check in the constructor. "constructor ran" printed only once for `a` and `b`.
- **It's shallow.** `a` and `b` are different objects that share one `scores` array.
- **You can't repair it for `final` fields.** The usual fix is `copy.scores = scores.clone();` after `super.clone()`. It doesn't compile: `cannot assign a value to final variable scores`. Clone and immutable classes don't mix.
- **It's clumsy.** You need a checked exception and a cast, and every subclass has to get it right too.

**Arrays are the exception.** `array.clone()` is public, returns the right type and throws nothing. For a primitive array such as `int[]`, it's a complete copy.

**For your own classes, use a copy constructor** such as `Team(Team other)`, or a static factory (a static method that creates and returns an object). Both go through the normal checks.

### Serialization is not a copy tool

**Serialization** turns an object, and everything it points to, into bytes that you can store in a file or send over a network. Reading the bytes back rebuilds the objects. Some code uses that as a deep-copy trick. It's a bad one:

- It **skips your constructor** too, so nothing runs your checks.
- It copies **everything reachable**, even objects that should stay shared, such as a logger or a configuration. By default, it doesn't know which objects you'd rather share.
- **Every class** involved must implement `Serializable`, and it's slow.
- Reading untrusted serialized bytes has caused many serious **security** vulnerabilities. Oracle's *Secure Coding Guidelines for Java SE* have a whole section on it.

### Lists and records

The same rules apply to collections:

| Way to copy a `List` in | What you get | Copy-out needed? |
| --- | --- | --- |
| `List.copyOf(list)` | a new list that **can't be changed** | no: return it as is |
| `Collections.unmodifiableList(list)` | only a read-only **view** of the caller's list | it still changes when the caller's list does |
| `new ArrayList<>(list)` | a new list you **can** change | yes |

In a test run, the caller's list gained an element after the copy. The view showed `[1, 2, 3]`, and the `List.copyOf` copy still showed `[1, 2]`. All three are **shallow**: they share the elements. That's fine for immutable elements like `String` and `Integer`.

**Records** (Unit 4) are classes whose fields are `private final`. Java writes their accessors, `equals`, `hashCode` and `toString` for you. But records **don't** copy anything for you. Take `record Route(String name, int[] stops)`:

- **It leaks in both directions.** In a test run, I changed the array passed in and the array returned by `stops()`, and the record then printed `[99, 99]`.
- **Its `equals` compares arrays by identity.** Two routes with equal arrays printed `false`.

The fix is a *compact constructor*, a short form that adjusts the values before the record stores them:

```java
record SafeRoute(String name, List<Integer> stops) {
    SafeRoute { stops = List.copyOf(stops); }   // copy in; the accessor then returns an unmodifiable list
}
```

### `final`, `finally` and `finalize`

This is a classic interview question, because the three names look alike and mean unrelated things:

- **`final`** locks a variable, stops subclasses from overriding a method, or stops other classes from extending a class.
- **`finally`** is a block after `try` that runs whether or not an exception was thrown (Unit 4). Only something drastic skips it, such as `System.exit` or a crash of the JVM.
- **`finalize()`** was an old cleanup hook that the garbage collector called before reclaiming an object. It was unreliable and slow, and it has been deprecated for removal since Java 18 ([JEP 421](https://openjdk.org/jeps/421)). Use try-with-resources or `java.lang.ref.Cleaner` instead.

### `final` fields and threads

The Java Memory Model gives `final` fields an extra guarantee (JLS §17.5). Once a constructor finishes, other threads see the values it wrote to `final` fields, without any locking. There's one condition: the constructor must not leak `this` before it ends, for example by storing it where another thread can find it.

That's why threads can freely share properly built immutable objects. Threads and the memory model come later in the course.

---

## Worked examples

### Worked example 1: an immutable `Route`

A bus route has a name and a list of stop IDs. Many parts of a program share it, so nobody should be able to change it once it's built. This example uses all five sections.

**Faded version.** It compiles, but four steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
import java.util.Arrays;

public class RouteDemo {
    public static void main(String[] args) {
        int[] raw = {11, 12, 13};
        Route r1 = new Route("Line 4", raw);

        raw[0] = 99;                                    // attack 1: change the array we passed in
        int[] leaked = r1.stops();
        leaked[1] = 99;                                 // attack 2: change the array we got back
        System.out.println("r1: " + r1.describe());     // both attacks hit copies, so r1 is untouched

        Route r2 = r1.withStop(14);                     // "changing" r1 builds a new Route
        System.out.println("r2: " + r2.describe());
        System.out.println("r1 still has " + r1.stopCount() + " stops, r2 has " + r2.stopCount());

        Route r3 = new Route("Line 4", new int[] {11, 12, 13});
        System.out.println("r1 vs r3: same stops? " + r1.sameStopsAs(r3) + ", same object? " + (r1 == r3));

        try {                                           // try/catch lets main carry on after the exception
            r2.withStop(15).withStop(16);               // 6 stops is more than MAX_STOPS
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
    }
}

final class Route {                                     // final class: no subclass can add a way to change it
    static final int MAX_STOPS = 5;                     // static final: one value for the whole class, set once

    private final String name;                          // private: only code inside Route can read or write it
    private final int[] stops;                          // final locks this reference, not the array it points to

    Route(String name, int[] stops) {
        // TODO 1: copy the array in. This line shares the caller's array.
        int[] copy = stops;   // replace this line
        if (copy.length > MAX_STOPS) {                  // then validate the copy, which nobody else can reach
            throw new IllegalArgumentException("too many stops: " + copy.length);
        }
        this.name = name;                               // every final field is assigned exactly once
        this.stops = copy;
    }

    int[] stops() {
        // TODO 2: copy the array out. This line hands over the private one.
        return stops;   // replace this line
    }

    int stopCount() {
        return stops.length;
    }

    Route withStop(int stopId) {                        // returns a NEW Route; this one never changes
        // TODO 3: build a longer array with stopId at the end, and return a NEW Route.
        return this;   // replace this line
    }

    boolean sameStopsAs(Route other) {
        // TODO 4: compare the stop values, not the two references.
        return stops == other.stops;   // replace this line
    }

    String describe() {
        return name + " " + Arrays.toString(stops);     // Arrays.toString prints an array as [a, b, c]
    }
}
```

Expected output:

```text
r1: Line 4 [11, 12, 13]
r2: Line 4 [11, 12, 13, 14]
r1 still has 3 stops, r2 has 4
r1 vs r3: same stops? true, same object? false
rejected: too many stops: 6
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
import java.util.Arrays;

public class RouteDemo {
    public static void main(String[] args) {
        int[] raw = {11, 12, 13};
        Route r1 = new Route("Line 4", raw);

        raw[0] = 99;                                    // attack 1: change the array we passed in
        int[] leaked = r1.stops();
        leaked[1] = 99;                                 // attack 2: change the array we got back
        System.out.println("r1: " + r1.describe());     // both attacks hit copies, so r1 is untouched

        Route r2 = r1.withStop(14);                     // "changing" r1 builds a new Route
        System.out.println("r2: " + r2.describe());
        System.out.println("r1 still has " + r1.stopCount() + " stops, r2 has " + r2.stopCount());

        Route r3 = new Route("Line 4", new int[] {11, 12, 13});
        System.out.println("r1 vs r3: same stops? " + r1.sameStopsAs(r3) + ", same object? " + (r1 == r3));

        try {                                           // try/catch lets main carry on after the exception
            r2.withStop(15).withStop(16);               // 6 stops is more than MAX_STOPS
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
    }
}

final class Route {                                     // final class: no subclass can add a way to change it
    static final int MAX_STOPS = 5;                     // static final: one value for the whole class, set once

    private final String name;                          // private: only code inside Route can read or write it
    private final int[] stops;                          // final locks this reference, not the array it points to

    Route(String name, int[] stops) {
        int[] copy = stops.clone();                     // copy in FIRST: the caller's array stays the caller's
        if (copy.length > MAX_STOPS) {                  // then validate the copy, which nobody else can reach
            throw new IllegalArgumentException("too many stops: " + copy.length);
        }
        this.name = name;                               // every final field is assigned exactly once
        this.stops = copy;
    }

    int[] stops() {
        return stops.clone();                           // copy out: callers get their own array
    }

    int stopCount() {
        return stops.length;
    }

    Route withStop(int stopId) {                        // returns a NEW Route; this one never changes
        int[] longer = Arrays.copyOf(stops, stops.length + 1);   // a new, longer array: old values, then a 0
        longer[stops.length] = stopId;                  // fill the last slot (only our local copy changes)
        return new Route(name, longer);                 // the constructor copies and validates again
    }

    boolean sameStopsAs(Route other) {
        return Arrays.equals(stops, other.stops);       // other.stops compiles: private is per class, not per object
    }

    String describe() {
        return name + " " + Arrays.toString(stops);     // Arrays.toString prints an array as [a, b, c]
    }
}
```

Output:

```text
r1: Line 4 [11, 12, 13]
r2: Line 4 [11, 12, 13, 14]
r1 still has 3 stops, r2 has 4
r1 vs r3: same stops? true, same object? false
rejected: too many stops: 6
```

Here's where each section shows up:

- **Access (1):** both fields are `private`. `sameStopsAs` reads `other.stops`, which works because the line is inside `Route`.
- **`final` variables (2):** `stops` is a locked reference to an array that could still change. So `final` alone isn't enough.
- **`final` fields (3):** the one path that reaches the closing brace assigns `name` and `stops` exactly once. The `throw` path ends the constructor early. `new` then never returns a `Route`, so javac doesn't require the assignments on that path.
- **The recipe (4):** a `final` class, `private final` fields and no setters, and `withStop` returns a new `Route`.
- **Defensive copies (5):** copy in (`stops.clone()` before validating) and copy out (`stops()` returns a clone). Both attacks in `main` hit only copies.

`Arrays.copyOf` is safe on an `int[]`, because it copies the values themselves. On an `int[][]`, both arrays would share the rows.

</details>

### Worked example 2: an immutable `Playlist`

This one has the same shape as `Route`, with two rules to validate. The numbered comments in the completed program mark the four parts that carry the lesson.

**Faded version.** It compiles, but four steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
import java.util.Arrays;

public class PlaylistDemo {
    public static void main(String[] args) {
        int[] raw = {200, 180};                          // track lengths in seconds
        Playlist p1 = new Playlist("Focus", raw);

        raw[0] = 1;                                      // attack 1
        int[] got = p1.lengths();
        got[1] = 1;                                      // attack 2
        System.out.println("p1: " + p1.describe());

        Playlist p2 = p1.withTrack(240);
        System.out.println("p2: " + p2.describe());
        System.out.println("p1 still " + p1.trackCount() + " tracks");

        try {
            new Playlist("Bad", new int[] {120, -5});
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
        try {
            p2.withTrack(100).withTrack(100);
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
    }
}

final class Playlist {
    static final int MAX_TRACKS = 4;

    private final String name;
    private final int[] lengths;

    Playlist(String name, int[] lengths) {
        // TODO 1: copy in first.
        int[] copy = lengths;   // replace this line

        // TODO 2: reject more than MAX_TRACKS tracks, then any negative length. The messages are in the output.
        this.name = name;                                // 2: each final field once
        this.lengths = copy;
    }

    int[] lengths() {
        // TODO 3: copy out.
        return lengths;   // replace this line
    }

    int trackCount() {
        return lengths.length;
    }

    Playlist withTrack(int seconds) {
        // TODO 4: return a new Playlist with one more track.
        return this;   // replace this line
    }

    String describe() {
        int total = 0;
        for (int len : lengths) {
            total += len;
        }
        return name + " " + Arrays.toString(lengths) + " total " + total;
    }
}
```

Expected output:

```text
p1: Focus [200, 180] total 380
p2: Focus [200, 180, 240] total 620
p1 still 2 tracks
rejected: negative length: -5
rejected: too many tracks: 5
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
import java.util.Arrays;

public class PlaylistDemo {
    public static void main(String[] args) {
        int[] raw = {200, 180};                          // track lengths in seconds
        Playlist p1 = new Playlist("Focus", raw);

        raw[0] = 1;                                      // attack 1
        int[] got = p1.lengths();
        got[1] = 1;                                      // attack 2
        System.out.println("p1: " + p1.describe());

        Playlist p2 = p1.withTrack(240);
        System.out.println("p2: " + p2.describe());
        System.out.println("p1 still " + p1.trackCount() + " tracks");

        try {
            new Playlist("Bad", new int[] {120, -5});
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
        try {
            p2.withTrack(100).withTrack(100);
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
    }
}

final class Playlist {
    static final int MAX_TRACKS = 4;

    private final String name;
    private final int[] lengths;

    Playlist(String name, int[] lengths) {
        int[] copy = lengths.clone();                    // 1: copy in first

        if (copy.length > MAX_TRACKS) {
            throw new IllegalArgumentException("too many tracks: " + copy.length);
        }
        for (int len : copy) {
            if (len < 0) {
                throw new IllegalArgumentException("negative length: " + len);
            }
        }
        this.name = name;                                // 2: each final field once
        this.lengths = copy;
    }

    int[] lengths() {
        return lengths.clone();                          // 3: copy out
    }

    int trackCount() {
        return lengths.length;
    }

    Playlist withTrack(int seconds) {
        int[] longer = Arrays.copyOf(lengths, lengths.length + 1);   // 4: a new, longer array
        longer[lengths.length] = seconds;
        return new Playlist(name, longer);              // through the constructor's checks
    }

    String describe() {
        int total = 0;
        for (int len : lengths) {
            total += len;
        }
        return name + " " + Arrays.toString(lengths) + " total " + total;
    }
}
```

Output:

```text
p1: Focus [200, 180] total 380
p2: Focus [200, 180, 240] total 620
p1 still 2 tracks
rejected: negative length: -5
rejected: too many tracks: 5
```

Why does the last line reject 5 tracks and not 4? `p2` has 3 tracks:

1. The first `withTrack(100)` calls the constructor with 4 tracks. `4 > MAX_TRACKS` is false, so you get a 4-track `Playlist`.
2. The second one calls it with 5. `5 > 4` is true, so the constructor throws.

The check lives **in the constructor**, and `withTrack` has to go through it. So no path can build a `Playlist` that skips the checks.

</details>

### Worked example 3: an immutable `Polygon` with nested arrays

Now the field is an `int[][]`, where each point is `{x, y}`. A one-level `clone()` isn't enough any more. The spec:

- A polygon has 3 to 6 points. Otherwise, reject it with `need 3 to 6 points, got n`.
- Every point has exactly 2 numbers. Otherwise, reject it with `point i must have 2 coordinates`.
- The constructor makes a deep copy first, then validates it.
- `points()` returns a deep copy.
- `moved(dx, dy)` returns a new polygon with every point shifted.

**Faded version.** It compiles, but five steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
import java.util.Arrays;

public class PolygonDemo {
    public static void main(String[] args) {
        int[][] raw = {{0, 0}, {4, 0}, {4, 3}};
        Polygon tri = new Polygon("tri", raw);

        raw[0][0] = 99;                       // attack 1: change a row we passed in
        int[][] got = tri.points();
        got[1][1] = 99;                       // attack 2: change a row we got back
        got[2] = new int[]{7, 7};             // attack 3: swap a row in what we got back
        System.out.println(tri.describe());

        Polygon moved = tri.moved(1, 1);
        System.out.println(moved.describe());
        System.out.println(tri.describe());

        try {
            new Polygon("line", new int[][]{{0, 0}, {1, 1}});
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
        try {
            new Polygon("bad", new int[][]{{0, 0}, {1, 1}, {2}});
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
    }
}

final class Polygon {
    static final int MIN_POINTS = 3;
    static final int MAX_POINTS = 6;

    private final String name;
    private final int[][] points;

    public Polygon(String name, int[][] points) {
        if (points == null) {
            throw new IllegalArgumentException("points cannot be null");
        }
        // TODO 1: copy first, through deepCopyPoints.
        int[][] copy = points;   // replace this line
        // TODO 2: validate the copy: the number of points, then the length of every point.
        this.name = name;                        // each final field once, after every check
        this.points = copy;
    }

    private static int[][] deepCopyPoints(int[][] src) {
        // TODO 3: copy the rows too, each at its own length. clone() alone shares them.
        return src.clone();   // replace this line
    }

    public int[][] points() {
        // TODO 4: copy out.
        return points;   // replace this line
    }

    public Polygon moved(int dx, int dy) {
        // TODO 5: build fresh rows, shift every point, and return a new Polygon.
        return this;   // replace this line
    }

    public String describe() {
        return name + " " + Arrays.deepToString(points);   // deepToString prints nested arrays
    }
}
```

Expected output:

```text
tri [[0, 0], [4, 0], [4, 3]]
tri [[1, 1], [5, 1], [5, 4]]
tri [[0, 0], [4, 0], [4, 3]]
rejected: need 3 to 6 points, got 2
rejected: point 2 must have 2 coordinates
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
import java.util.Arrays;

public class PolygonDemo {
    public static void main(String[] args) {
        int[][] raw = {{0, 0}, {4, 0}, {4, 3}};
        Polygon tri = new Polygon("tri", raw);

        raw[0][0] = 99;                       // attack 1: change a row we passed in
        int[][] got = tri.points();
        got[1][1] = 99;                       // attack 2: change a row we got back
        got[2] = new int[]{7, 7};             // attack 3: swap a row in what we got back
        System.out.println(tri.describe());

        Polygon moved = tri.moved(1, 1);
        System.out.println(moved.describe());
        System.out.println(tri.describe());

        try {
            new Polygon("line", new int[][]{{0, 0}, {1, 1}});
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
        try {
            new Polygon("bad", new int[][]{{0, 0}, {1, 1}, {2}});
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
    }
}

final class Polygon {
    static final int MIN_POINTS = 3;
    static final int MAX_POINTS = 6;

    private final String name;
    private final int[][] points;

    public Polygon(String name, int[][] points) {
        if (points == null) {
            throw new IllegalArgumentException("points cannot be null");
        }
        int[][] copy = deepCopyPoints(points);   // copy FIRST, at the real shape
        int n = copy.length;
        if (n < MIN_POINTS || n > MAX_POINTS) {  // then validate the copy
            throw new IllegalArgumentException("need 3 to 6 points, got " + n);
        }
        for (int i = 0; i < n; i++) {
            if (copy[i] == null || copy[i].length != 2) {
                throw new IllegalArgumentException("point " + i + " must have 2 coordinates");
            }
        }
        this.name = name;                        // each final field once, after every check
        this.points = copy;
    }

    private static int[][] deepCopyPoints(int[][] src) {
        int[][] copy = new int[src.length][];    // outer array only: its slots start as null
        for (int i = 0; i < src.length; i++) {
            copy[i] = (src[i] == null) ? null : src[i].clone();   // each row copied at its own length
        }
        return copy;
    }

    public int[][] points() {
        return deepCopyPoints(this.points);      // copy out: deep, through the same helper
    }

    public Polygon moved(int dx, int dy) {
        int[][] shifted = new int[points.length][2];   // safe to assume 2: the constructor checked it
        for (int i = 0; i < points.length; i++) {
            shifted[i][0] = points[i][0] + dx;   // fresh rows: this object is never touched
            shifted[i][1] = points[i][1] + dy;
        }
        return new Polygon(name, shifted);       // through the checked constructor
    }

    public String describe() {
        return name + " " + Arrays.deepToString(points);   // deepToString prints nested arrays
    }
}
```

Output:

```text
tri [[0, 0], [4, 0], [4, 3]]
tri [[1, 1], [5, 1], [5, 4]]
tri [[0, 0], [4, 0], [4, 3]]
rejected: need 3 to 6 points, got 2
rejected: point 2 must have 2 coordinates
```

Two design points:

- **At the boundary, assume no shape.** The copy helper uses `new int[n][]` and `row.clone()`, so a `{2}` row arrives at the check as `{2}`. Suppose the helper used `new int[n][2]` and an inner loop to 2 instead. It would crash on `{2}` with `ArrayIndexOutOfBoundsException`. Worse, it would silently cut a 3-number row down to 2, and hide it from the check.
- **Inside, rely on the invariant.** `moved` reads `this.points`, which the constructor already checked. So it can safely assume 2 numbers per row.

</details>

---

## Common pitfalls

**1. Treating `final` as "immutable"**
- *Symptom:* a `final int[]` or `final List` field changes anyway.
- *Cause:* `final` locks the reference, not the object.
- *Fix:* copy in, copy out, or use unmodifiable copies (`List.copyOf`).

**2. A `public static final` array**
- *Symptom:* a "constant" table changes somewhere far away.
- *Cause:* any class in the package can write `Limits.CAPS[0] = 99`.
- *Fix:* make it `private`, and return `CAPS.clone()` from a method.

**3. Counting assignments by value, or counting reads**
- *Symptom:* you expect a constructor to compile, but javac says "might not have been initialized" or "might already have been assigned".
- *Cause:* an `if` without an `else` leaves a path with 0 writes, or a write after the `if` makes 2.
- *Fix:* trace each path, count only the `this.f =` lines, and make every count exactly 1. Use an `else`, or a single assignment such as `this.level = Math.min(level, 3);`.

**4. Expecting the default to count for a `final` field**
- *Symptom:* `variable x might not have been initialized`, although "it's 0 anyway".
- *Cause:* javac never accepts the zero from `new` as the one assignment.
- *Fix:* write the assignment, or delegate with `this(...)`.

**5. `name = name;` in a constructor**
- *Symptom:* the field stays `0` or `null` (non-final), or a compile error (final).
- *Cause:* the parameter shadows the field, so both sides mean the parameter.
- *Fix:* `this.name = name;`.

**6. Assigning again after `this(...)`**
- *Symptom:* `might already have been assigned`, right after `this(...)`.
- *Cause:* the constructor you handed off to already assigned every `final` field.
- *Fix:* pass the value through `this(...)` instead.

**7. Copy-in only, or copy-out only**
- *Symptom:* the object changes after a caller edits an array.
- *Cause:* one door is still open.
- *Fix:* copy in **and** copy out.

**8. Validating before copying**
- *Symptom:* the object contains a value that the constructor should have rejected.
- *Cause:* the check ran on the caller's array, which can change between the check and the copy.
- *Fix:* copy first, then validate the copy.

**9. A shallow copy of nested arrays**
- *Symptom:* changing `raw[0][0]` changes the object, although its constructor called `clone()`.
- *Cause:* `clone()` and `Arrays.copyOf` copy one level, so the rows are shared.
- *Fix:* copy each row (`row.clone()`), or make the inner objects immutable.

**10. Writing into a new slot of an `int[][]`**
- *Symptom:* `NullPointerException: Cannot store to int array because "...[...]" is null`.
- *Cause:* new outer slots (from `new int[n][]` or `Arrays.copyOf`) are `null`, not empty rows.
- *Fix:* create the row first (`grid[i] = new int[2];`), or build fresh rows with `new int[n][2]`.

![Arrays.copyOf(points, points.length + 1) on an int[][]: the longer outer array shares tri's three rows, and its new slot 3 is null, so longer[3][0] = dx throws NullPointerException.](_assets/U01-L08/moved-bug.png)

*What to notice: every shared row has two arrows, one from each outer array. So writing through `longer` would also change the original. And slot 3 has no row at all.*

**11. A copy helper that assumes the shape**
- *Symptom:* `ArrayIndexOutOfBoundsException` from the copy code, or bad input silently "fixed".
- *Cause:* `new int[n][2]` plus a loop to 2 runs before validation.
- *Fix:* copy at the real shape (`new int[n][]` plus `row.clone()`), then validate.

**12. Ignoring the result of a "change" method**
- *Symptom:* `price.plus(tax);` has no effect.
- *Cause:* immutable objects return a new object, and the code didn't store it.
- *Fix:* `price = price.plus(tax);`.

**13. Using `clone()` on your own classes**
- *Symptom:* copies skip the constructor's checks and share their arrays.
- *Cause:* `Object.clone()` runs no constructor and copies shallowly.
- *Fix:* use a copy constructor or a static factory.

**14. Expecting a record to copy its components**
- *Symptom:* a record with an array or `List` component changes from outside.
- *Cause:* records store exactly the references you give them.
- *Fix:* copy in a compact constructor (`List.copyOf`), and prefer `List` over arrays in records.

---

## Things to remember

These are the points worth knowing by heart. Each heading below is a question to yourself. Say or write
down what you remember about it, then open it and compare.

A ★ marks what suits a **memory palace**: you picture each item at a spot along a route you know well,
such as the rooms of your home. It works best for lists, numbers, ordered steps and names. The
[index page](/synapse/from-bytes-to-backends/index) has a simple plan for coming back to these lists.

<details>
<summary><strong>Definitions:</strong> invariant, encapsulation, package, immutable object, defensive copy, shallow and deep copy, <code>&lt;init&gt;</code> and <code>&lt;clinit&gt;</code>, time-of-check to time-of-use</summary>

- **Invariant:** a rule that must always hold for an object, such as "the balance is never negative".
- **Encapsulation:** only the class itself can change its data, so only the class can break its invariants.
- **Package:** a named group of classes. Files with no `package` line share the unnamed package.
- **Immutable object:** nothing about it can change after the constructor finishes.
- **Defensive copy:** a copy made so that no outside code holds an arrow to the object's insides.
- **Shallow copy:** copies one level, and the slots share the same inner objects. **Deep copy:** also copies every inner object that can change.
- ★ **`<init>`:** a constructor. It runs once per object. **`<clinit>`:** the static initializers. It runs once per class, at the first active use. Reading a compile-time constant isn't a use.
- **Time-of-check to time-of-use:** a value changes between the check and the use.

</details>

<details>
<summary><strong>★ Access, from narrowest to widest:</strong> four levels</summary>

1. `private`: the same class
2. no keyword (package-private): the same package
3. `protected`: the package plus subclasses
4. `public`: all code

</details>

<details>
<summary><strong>Rules:</strong> <code>private</code>, what <code>final</code> locks, counting writes, the zero from <code>new</code>, <code>this(...)</code>, copying, records</summary>

- `private` works per class, not per object. Code in `Account` may read another `Account`'s private fields.
- `final` locks the variable, never the object it points to.
- ★ Every constructor must write a `final` field exactly once on every path. Count the writes: 0 gives "might not have been initialized", and 2 gives "might already have been assigned".
- The zero from `new` never counts as that write.
- After `this(...)`, every `final` field already counts as written.
- Copy first, then validate the copy.
- `clone()` and `Arrays.copyOf` copy one level only.
- An array of immutable elements, such as `String[]`, needs only a one-level copy.
- For your own classes, use a copy constructor, not `clone()`.
- Records don't copy their components. Do it in a compact constructor, for example with `List.copyOf`.

</details>

<details>
<summary><strong>★ The recipe for an immutable class:</strong> five steps</summary>

1. Make every field `private final`
2. Write no setters
3. Make the class itself `final`
4. Make every "change" return a new object
5. Share no changeable object with outside code: copy in and copy out

</details>

<details>
<summary><strong>★ Default values by slot type:</strong> numbers, <code>boolean</code>, <code>char</code>, references, 2D arrays, locals</summary>

- `byte`, `short`, `int`, `long`: 0. `float`, `double`: 0.0. `boolean`: `false`. `char`: `'\u0000'`. Any reference: `null`.
- `new int[3][2]` makes three rows of zeros. `new int[3][]` makes three `null` slots.
- Local variables get no default.

</details>

<details>
<summary><strong>★ Three words that look alike:</strong> <code>final</code>, <code>finally</code>, <code>finalize()</code></summary>

- `final` locks a variable, method or class. `finally` is the block that runs after `try`. `finalize()` is an old cleanup hook, deprecated for removal since Java 18.

</details>

<details>
<summary><strong>The idea behind it all:</strong> why immutable objects are safe to share</summary>

- Nobody can change them, so no reader can see a half-made change. And a rule that the constructor checked holds for the object's whole life.

</details>

---

## Check yourself

**1.** Both classes are in one folder with no `package` line. Which of lines A, B and C compile?

```java
class Counter {
    private int count;
    void copyFrom(Counter other) { this.count = other.count; }   // A
}

class Main {
    public static void main(String[] args) {
        Counter c = new Counter();
        c.copyFrom(new Counter());                                // B
        System.out.println(c.count);                              // C
    }
}
```

<details><summary>Answer</summary>

- **A compiles.** `private` works per class, and line A is inside `Counter`.
- **B compiles.** `copyFrom` is package-private, and `Main` is in the same (unnamed) package.
- **C fails:** `count has private access in Counter`.

</details>

**2.** A C programmer writes `static int count;` inside a Java class "to keep `count` private to this file." What does it actually do, and which keyword did they want?

<details><summary>Answer</summary>

`static` makes one `count` that the whole class shares, instead of one per object. It hides nothing. They wanted `private`.

</details>

**3.** Which of lines A to D compile?

```java
public class Locks {
    static void reset(final int[] a) {
        a[0] = 0;                 // A
        a = new int[] {9};        // B
    }
    public static void main(String[] args) {
        final int[] x = {5, 6};
        final int n = x.length;
        x[1] = n;                 // C
        n++;                      // D
    }
}
```

<details><summary>Answer</summary>

- **A compiles.** It changes the array, not the parameter.
- **B fails:** `final parameter a may not be assigned`.
- **C compiles.** It changes the array, and reading the final `n` is fine.
- **D fails:** `cannot assign a value to final variable n`, because `++` is an assignment.

javac reports D first. B's error appears once you remove D, because javac checks the two rules in different passes.

</details>

**4.** Predict the output.

```java
int[] c = Limits.CAPS;      // class Limits { static final int[] CAPS = {10, 20}; }
c[0] = 99;
System.out.println(Limits.CAPS[0]);
```

<details><summary>Answer</summary>

It prints `99`. `c = Limits.CAPS` copies the reference, so `c` and `CAPS` point to the same array. `final` on `CAPS` locks only the `CAPS` box.

</details>

**5.** For each of D1, D2 and D3, count the writes to `locked` per path and give javac's verdict.

```java
class Door {
    private final int floor;
    private final boolean locked;

    Door(int floor, boolean locked) {      // D1
        this.floor = floor;
        if (floor < 0) {
            this.locked = true;
        } else {
            this.locked = locked;
        }
    }

    Door(int floor) {                      // D2
        this.floor = floor;
        if (floor == 0) {
            this.locked = false;
        }
    }

    Door() {                               // D3
        this(1, true);
        this.locked = false;
    }
}
```

<details><summary>Answer</summary>

- **D1 compiles.** Each path writes `locked` once.
- **D2 fails.** It writes `locked` once when `floor == 0`, but **0** times when `floor != 0`. So you get `variable locked might not have been initialized` at its closing brace.
- **D3 fails.** It writes `locked` once inside `this(1, true)`, then again. That's **2** writes, so you get `variable locked might already have been assigned`.

</details>

**6.** Count per path, then give javac's verdict and one fix.

```java
class Badge {
    private final int level;
    private final String owner;

    Badge(String owner, int level) {
        if (level > 3) {
            this.level = 3;
        }
        this.owner = owner;
        this.level = level;
    }
}
```

<details><summary>Answer</summary>

- **Path `level > 3`:** writes `level` **2** times and `owner` once.
- **Path `level <= 3`:** writes each field once.

The error is `variable level might already have been assigned`, at `this.level = level;`. There are two good fixes: move `this.level = level;` into an `else`, or write the single line `this.level = Math.min(level, 3);`.

</details>

**7.** This one has three paths. Count per path, then give the verdict.

```java
class Pass {
    private final int zone;
    private final boolean student;

    Pass(int age, int zone) {
        this.student = age < 26;
        if (zone < 1) {
            this.zone = 1;
        } else if (zone > 5) {
            this.zone = 5;
        }
    }
}
```

<details><summary>Answer</summary>

Every path writes `student` once. For `zone`, there are three paths:

- `zone < 1`: once
- `zone > 5`: once
- zones 1 to 5: **0** times

The error is `variable zone might not have been initialized`, at the closing brace. The fix is to add `else { this.zone = zone; }`.

</details>

**8.** What does `FanDemo` (section 3) print, and what would javac say if `speed` were `final`?

<details><summary>Answer</summary>

It prints `0 true`. Line S assigns the parameter to itself, so the field keeps its default. With `final`, javac says `variable speed might not have been initialized`. The fix is `this.speed = speed;`.

</details>

**9.** Using the `Money` class from section 4, predict the output.

```java
Money a = new Money(500);
Money b = a;
a = a.plus(new Money(250));
b.plus(new Money(1));
System.out.println(a.cents() + " " + b.cents() + " " + (a == b));
```

<details><summary>Answer</summary>

It prints `750 500 false`.

- `a` now points to a new 750 object.
- `b.plus(new Money(1))` builds a 501 object that nobody stores. `b` still points to the untouched 500 object.

</details>

**10.** `Scores` copies in but not out. Predict the output.

```java
int[] raw = {90, 80};
Scores s = new Scores(raw);          // constructor: this.values = values.clone();
raw[0] = 1;
int[] got = s.values();              // getter: return values;   (no copy)
got[1] = 2;
System.out.println(s.first() + " " + s.values()[1] + " " + raw[1]);
```

<details><summary>Answer</summary>

It prints `90 2 80`.

- **Copy-in protected `s` from `raw[0] = 1`.** `raw` is now `{1, 80}`, and `s`'s array stays `{90, 80}`.
- **The getter handed out `s`'s own array.** So `got[1] = 2` changed it to `{90, 2}`.

The fix is `int[] values() { return values.clone(); }`.

</details>

**11.** Predict the output.

```java
int[][] m = {{5, 6}};
int[][] c = m.clone();
c[0][1] = 0;
c[0] = new int[] {8, 8};
System.out.println(m[0][1] + " " + c[0][1]);
```

<details><summary>Answer</summary>

It prints `0 8`. `c[0][1] = 0` writes through the row that `c` shares with `m`. `c[0] = new int[] {8, 8}` replaces a slot only in `c`'s own outer array, so `m` still holds the `{5, 0}` row.

</details>

**12.** An immutable class has `private final String[] tags;` and clones the array in its constructor and its getter. Does it need a deep copy?

<details><summary>Answer</summary>

No. The array's slots can change, so you clone the array. The `String` objects can't change, so sharing them is harmless. (It makes no difference whether a string is in the string pool. A string built at run time is just as immutable.)

</details>

**13.** Predict the output, then say what `bump` would cause if it also had the line `a = new int[2];`.

```java
public class Q1 {
    static final int[] LIMITS = {5, 10};

    static void bump(final int[] a) {
        a[0] += 1;
        int[] b = a;
        b = new int[] {0, 0};
        b[1] = 99;
    }

    public static void main(String[] args) {
        bump(LIMITS);
        bump(LIMITS.clone());
        System.out.println(LIMITS[0] + " " + LIMITS[1]);
    }
}
```

<details><summary>Answer</summary>

It prints `6 10`.

- **The first call** changes `LIMITS[0]` through `a`. Then `b = new int[]` moves only the local `b`, so `b[1] = 99` changes a new array.
- **The second call** changes a copy that nobody keeps (`{6, 10}` becomes `{7, 10}`).

With `a = new int[2];`, javac reports `final parameter a may not be assigned`.

</details>

**14.** This class claims to be immutable. Find every way its state can change.

```java
public class Schedule {
    private final String name;
    private final int[] times;

    public Schedule(String name, int[] times) {
        this.name = name;
        this.times = times;
    }

    public int[] times() { return times; }
    public String name() { return name; }
}
```

<details><summary>Answer</summary>

There are three ways:

1. **No copy-in.** The caller keeps an arrow to `times`. Fix: `this.times = times.clone();`.
2. **No copy-out.** Every caller of `times()` gets the arrow. Fix: `return times.clone();`.
3. **The class isn't `final`.** A subclass could add changeable state or override the getters. Fix: `public final class Schedule`.

The `String` field is fine, because a `String` can't change.

</details>

**15.** Predict the output, then say what `g[1][0] = 5;` would do.

```java
int[][] g = new int[2][];
g[0] = new int[3];
System.out.println(Arrays.deepToString(g));
```

<details><summary>Answer</summary>

It prints `[[0, 0, 0], null]`. `new int[2][]` creates only the outer array, with two `null` slots. Then `g[0]` gets a new row of three `int`s, which default to 0. `g[1][0] = 5` throws `NullPointerException`, because slot 1 has no row.

</details>

**16.** If `Polygon`'s constructor used `this.points = points.clone();` (shallow) and kept a deep-copying getter, which of the three attacks in worked example 3 would get through, and what would the first line print?

<details><summary>Answer</summary>

Attack 1 (`raw[0][0] = 99`) gets through, because `tri` shares its rows with `raw`. The first line prints `tri [[99, 0], [4, 0], [4, 3]]`. The getter still returns a deep copy, so attacks 2 and 3 stay blocked.

</details>

**17. Exercise.** Write an immutable class `Polygon` to the spec in worked example 3, without looking, and check it against the five output lines. Then add a test of your own: a point with 3 numbers, such as `{2, 2, 2}`. It must be rejected with `point 2 must have 2 coordinates`, not silently shortened.

<details><summary>Answer</summary>

```java run
import java.util.Arrays;

public class PolygonDemo {
    public static void main(String[] args) {
        int[][] raw = {{0, 0}, {4, 0}, {4, 3}};
        Polygon tri = new Polygon("tri", raw);

        raw[0][0] = 99;                       // attack 1: change a row we passed in
        int[][] got = tri.points();
        got[1][1] = 99;                       // attack 2: change a row we got back
        got[2] = new int[]{7, 7};             // attack 3: swap a row in what we got back
        System.out.println(tri.describe());

        Polygon moved = tri.moved(1, 1);
        System.out.println(moved.describe());
        System.out.println(tri.describe());

        try {
            new Polygon("line", new int[][]{{0, 0}, {1, 1}});
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
        try {
            new Polygon("bad", new int[][]{{0, 0}, {1, 1}, {2}});
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
        try {                                 // your own test: 3 numbers in one point
            new Polygon("long", new int[][]{{0, 0}, {1, 1}, {2, 2, 2}});
        } catch (IllegalArgumentException e) {
            System.out.println("rejected: " + e.getMessage());
        }
    }
}

final class Polygon {
    static final int MIN_POINTS = 3;
    static final int MAX_POINTS = 6;

    private final String name;
    private final int[][] points;

    public Polygon(String name, int[][] points) {
        if (points == null) {
            throw new IllegalArgumentException("points cannot be null");
        }
        int[][] copy = deepCopyPoints(points);   // copy FIRST, at the real shape
        int n = copy.length;
        if (n < MIN_POINTS || n > MAX_POINTS) {  // then validate the copy
            throw new IllegalArgumentException("need 3 to 6 points, got " + n);
        }
        for (int i = 0; i < n; i++) {
            if (copy[i] == null || copy[i].length != 2) {
                throw new IllegalArgumentException("point " + i + " must have 2 coordinates");
            }
        }
        this.name = name;                        // each final field once, after every check
        this.points = copy;
    }

    private static int[][] deepCopyPoints(int[][] src) {
        int[][] copy = new int[src.length][];    // outer array only: its slots start as null
        for (int i = 0; i < src.length; i++) {
            copy[i] = (src[i] == null) ? null : src[i].clone();   // each row copied at its own length
        }
        return copy;
    }

    public int[][] points() {
        return deepCopyPoints(this.points);      // copy out: deep, through the same helper
    }

    public Polygon moved(int dx, int dy) {
        int[][] shifted = new int[points.length][2];   // safe to assume 2: the constructor checked it
        for (int i = 0; i < points.length; i++) {
            shifted[i][0] = points[i][0] + dx;   // fresh rows: this object is never touched
            shifted[i][1] = points[i][1] + dy;
        }
        return new Polygon(name, shifted);       // through the checked constructor
    }

    public String describe() {
        return name + " " + Arrays.deepToString(points);   // deepToString prints nested arrays
    }
}
```

Output:

```text
tri [[0, 0], [4, 0], [4, 3]]
tri [[1, 1], [5, 1], [5, 4]]
tri [[0, 0], [4, 0], [4, 3]]
rejected: need 3 to 6 points, got 2
rejected: point 2 must have 2 coordinates
rejected: point 2 must have 2 coordinates
```

The sixth line is the new test. If yours is missing, look at your copy helper. Suppose it builds `new int[n][2]` and copies two numbers per point. That turns `{2, 2, 2}` into `{2, 2}` before the check runs, so your class accepts the bad point. `src[i].clone()` keeps the row's real length, so the check sees 3 numbers and rejects it.

Three more things to compare with your version:

- The class is `final`, and so are both fields.
- The constructor copies first, then checks the copy.
- `points()` returns a deep copy, and `moved` builds its result through the constructor.

</details>

---

## References

**Course sources**

- Playbook Module 6.1, Topic 3: Access Modifiers, `static`, `final` and Immutability, including defensive copying.
- Roadmap M1 (Java fundamentals) and M5 (immutability and defensive copies).

**The Java Language Specification, Java SE 25**

- [§6.6 Access Control](https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.6)
- [§4.12.5 Initial Values of Variables](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.12.5)
- [§8.3.1.2 `final` Fields](https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.3.1.2)
- [§12.4.1 When Initialization Occurs](https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.4.1)
- [Chapter 16, Definite Assignment](https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html)
- [§17.5 `final` Field Semantics](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html#jls-17.5)

**The Java Virtual Machine Specification, Java SE 25**

- [§2.9 Special Methods (`<init>` and `<clinit>`)](https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-2.html#jvms-2.9)

**API documentation, Java SE 25**

- [`java.util.Arrays`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html): `copyOf`, `equals`, `toString`, `deepToString`
- [`java.util.List`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html): `List.copyOf` and unmodifiable lists
- [`java.lang.Object`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html): `clone()` and its shallow copy
- [`java.lang.Cloneable`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Cloneable.html)

**Tutorials and guidelines**

- Dev.java: [Classes and Objects](https://dev.java/learn/language/oop/classes-objects/) (including access control)
- Dev.java: [Using Records to Model Immutable Data](https://dev.java/learn/language/oop/records/) (compact constructors)
- Oracle: [Secure Coding Guidelines for Java SE](https://www.oracle.com/java/technologies/javase/seccodeguide.html) (mutability, defensive copying, serialization)
- [JEP 421: Deprecate Finalization for Removal](https://openjdk.org/jeps/421)

**Book**

- Joshua Bloch, [*Effective Java*, 3rd Edition](https://www.informit.com/store/effective-java-9780134685991): Item 13 (override `clone` judiciously), Item 17 (minimize mutability), Item 50 (make defensive copies when needed).
