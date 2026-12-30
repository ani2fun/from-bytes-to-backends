---
title: "Stack, Heap and References"
summary: "Where variables and objects live, how references differ from C pointers, where a NullPointerException starts, what the garbage collector frees, and how Java still leaks memory."
---

# Stack, Heap and References

*Java from Zero · Unit 1 · Lesson 6*

> I ran every program in this chapter on OpenJDK 21.0.13, and the outputs shown come from those runs. The programs use only features that behave the same way on Java 25. I also ran several on Java 25.0.5, with identical output. Some numbers differ from run to run, such as identity hash codes, and the text says so where they appear.

## The short version

- **Every method call pushes a frame** onto its thread's stack. The frame holds the call's parameters and local variables, and the return pops it. A local holds either a primitive value or a *reference*, never an object.
- **`new` creates objects and arrays on the heap,** fields and elements included. A variable holds only a reference, so `q = p` gives one object two names. That's called *aliasing*.
- **A Java reference is not a C pointer.** There is no `&`, no arithmetic, and no conversion to or from a number. `==` on two references asks "is this the same object?"
- **`null` means "no object".** Reaching through it throws `NullPointerException` at the line where the program *uses* the `null`. Walk down the stack trace to find where the `null` was *made*.
- **The garbage collector frees an object once no path from a root reaches it.** The main roots are the local variables of methods still running, and the static fields. Cycles don't keep objects alive, and there is no `free`.
- **Java can still leak memory.** A leak is an object that the program can still reach but never uses again. Examples are an object held by a static collection that only grows, or by an array slot nobody clears.

## Why it matters

Every request a Java server handles creates objects. Knowing where they live explains three problems you'll meet early on a backend team:

- **Crashes.** `NullPointerException` is the most common crash in Java production logs.
- **Memory that keeps growing.** If a service uses more memory for days until it dies with `OutOfMemoryError`, it has a leak, even though Java has a garbage collector.
- **Data that changes "by itself".** When one part of a program changes an object "behind the back" of another, that's an aliasing bug.

The picture of the stack and the heap in this chapter also prepares you for the next lesson: why Java is always pass-by-value.

**A picture to start with.** Think of the stack as your desk, and of the heap as a warehouse. On the desk, you keep small notes for the job you're doing right now, and you clear them away when the job is done. Big things go into the warehouse. All your desk ever holds is a note saying which one is yours.

---

## 1. The stack: one frame per call

Here's a small program with three methods, each calling the next:

```java run
public class Frames {
    static int square(int n) {
        int result = n * n;          // line 3: put a breakpoint here
        return result;
    }

    static int sumOfSquares(int a, int b) {
        int first = square(a);
        int second = square(b);
        return first + second;
    }

    public static void main(String[] args) {
        int total = sumOfSquares(3, 4);
        System.out.println(total);
    }
}
```

Output:

```text
25
```

A **thread** is one line of execution; simple programs have just one, called `main`. Every thread owns a **call stack**, and here's how it works:

- **A call pushes a frame.** Each method call puts a new **frame** on top. The frame holds that call's local variables: its parameters, plus anything declared inside the method.
- **A return pops it.** When the method returns, its frame goes away, and its local variables are gone for good.
- **Only the returned value survives.** The caller usually stores it in one of *its* locals. The frame below then carries on where it was waiting.

<svg xmlns="http://www.w3.org/2000/svg" width="680" height="280" viewBox="0 0 680 280" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Three stack frames during the second call to square">
<defs><marker id="l6-arr1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M2 1L8 5L2 9" fill="none" stroke="#888780" stroke-width="1.5"/></marker></defs>
<text x="40" y="28" font-size="13" fill="#888780">Paused on line 3 during the second call, square(b)</text>
<rect x="40" y="44" width="400" height="60" rx="8" fill="#FAECE7" stroke="#993C1D"/>
<text x="60" y="68" font-size="14" font-weight="bold" fill="#712B13">square(4) · running</text>
<text x="60" y="90" font-size="13" fill="#712B13">n = 4 · result: not assigned yet</text>
<rect x="40" y="114" width="400" height="60" rx="8" fill="#F1EFE8" stroke="#5F5E5A"/>
<text x="60" y="138" font-size="14" font-weight="bold" fill="#444441">sumOfSquares(3, 4) · waiting</text>
<text x="60" y="160" font-size="13" fill="#444441">a = 3 · b = 4 · first = 9 · second: not assigned yet</text>
<rect x="40" y="184" width="400" height="60" rx="8" fill="#F1EFE8" stroke="#5F5E5A"/>
<text x="60" y="208" font-size="14" font-weight="bold" fill="#444441">main(args) · waiting</text>
<text x="60" y="230" font-size="13" fill="#444441">args → an empty String[] · total: not assigned yet</text>
<line x1="470" y1="236" x2="470" y2="56" stroke="#888780" stroke-width="1.5" marker-end="url(#l6-arr1)"/>
<text x="486" y="130" font-size="13" fill="#888780">A call pushes a frame;</text>
<text x="486" y="150" font-size="13" fill="#888780">a return pops it</text>
<text x="40" y="268" font-size="13" fill="#888780">first = 9 is the first call's result; that call's frame is already gone</text>
</svg>

*What to notice: during the second call, the first call to `square` has already returned. Its frame is gone. All that's left of it is the value 9, stored in `first`, a local of `sumOfSquares`.*

### Reading frames in the debugger

A debugger's Variables pane shows each frame's locals. Two rules decide what you see:

1. **A breakpoint pauses *before* its line runs.** If you're paused on `int result = n * n;`, the multiplication hasn't happened yet.
2. **The debugger shows a local only once its first assignment has run.** Before that, its slot exists but holds nothing meaningful. The compiler won't even let code read it (this rule is called *definite assignment*). So the diagram shows `result`, `second` and `total` as "not assigned yet", and the debugger wouldn't list them at all.

To read a pause correctly, **replay the calls in order up to the pause.** Every call that has already returned left its value in a local of its caller. Only the calls still in progress have frames.

### Under the hood: numbered slots, and `this` in slot 0

You can skip this part on a first read. A frame keeps its locals in numbered **slots**. The bytecode never uses names: it says "load the int in slot 1" or "store into slot 2". The numbering follows a fixed order:

- **Slot 0 is `this`, in an instance method only:** the reference to the object the method was called on.
- **Next come the parameters,** in the order they're declared.
- **Last come the other locals,** in the order they first appear.

A static method has no `this`, so its first parameter takes slot 0. You can see this with `javap`, the JDK's tool for reading class files. Compile the class with `javac -g`, which keeps variable names:

```java
public class Counter {
    int count;

    void add(int amount) {              // instance method
        int before = count;
        count = before + amount;
    }

    static int twice(int x) {           // static method
        int y = x * 2;
        return y;
    }
}
```

`javap -c -l -p Counter` prints, among other things:

```text
void add(int);
     0: aload_0            // push the reference in slot 0 (this)
     1: getfield  count    // follow it to the object and read its count field
     4: istore_2           // store that int into slot 2 (before)
     5: aload_0            // this again, to say whose count to write
     6: iload_2            // before
     7: iload_1            // amount
     8: iadd
     9: putfield  count    // write the sum into this object's count
    LocalVariableTable:
      Start  Length  Slot  Name
          0      13     0  this
          0      13     1  amount
          5       8     2  before

static int twice(int);
     0: iload_0            // slot 0 is x: there is no this
     ...
    LocalVariableTable:
      Start  Length  Slot  Name
          0       6     0  x
          4       2     1  y
```

Two things to notice:

- **`before` becomes valid only at offset 5,** right after `istore_2` stored into it. That's the "shown only once assigned" rule, written into the class file.
- **`this` is there for a reason.** A line like `count = before + amount;` doesn't say *which* object's `count` to change. So calling `c.add(5)` passes the reference `c` as a hidden first argument. That's also why a static method can't use `count` without naming an object: it has no slot 0 that holds one.

Each frame also has a small **operand stack**. It's scratch paper: instructions push and pop values there while they compute something like `n * n`.

### Coming from C

Frames work like C's automatic variables, with two differences:

- **In C, a whole struct or array can live inside a frame** (`struct Point p;`, `int a[3];`). In Java, a local is only ever a primitive value or a reference. In Java's model, objects never live in a frame.
- **C's classic dangling-pointer bug can't happen.** In C, `int *bad(void) { int x = 5; return &x; }` returns a pointer into a frame that's about to be popped. Java has no `&` operator, so nothing can ever point into a frame.

Each thread's stack has a fixed maximum size, which you set with `-Xss`. In Java 25, the default depends on the platform:

- 1024 KB on Linux and macOS on x64;
- 2048 KB on Linux and macOS on Aarch64 (ARM, including Apple Silicon).

If a method keeps calling itself without stopping (runaway recursion), it fills the stack and ends in `StackOverflowError`.

---

## 2. The heap, references and aliasing

This program makes two variables point to one object, and then changes the object through one of them:

```java run
public class Alias {
    public static void main(String[] args) {
        Point p = new Point(1, 2);
        Point q = p;
        q.x = 9;
        int[] a = {1, 2, 3};
        int[] b = a;
        b[0] = 7;
        System.out.println(p.x + " " + a[0]);
        Point r = new Point(9, 2);
        System.out.println((p == q) + " " + (p == r));
    }
}

class Point {
    int x;
    int y;

    Point(int x, int y) {
        this.x = x;
        this.y = y;
    }
}
```

Output:

```text
9 7
true false
```

`new Point(1, 2)` does three things:

1. **It finds room for a `Point` on the heap.** The heap is one large memory area that the whole program shares. It's separate from every thread's stack.
2. **It sets every field to its default** (`0`, `false` or `null`). Then it runs the constructor, which writes `x = 1` and `y = 2`.
3. **It gives you back a reference:** a small value that tells the JVM where the object is. That reference is what goes into `p`'s slot.

Arrays are objects too. `{1, 2, 3}` is shorthand for `new int[] {1, 2, 3}`. The array lives on the heap, with its length stored alongside the elements.

`Point q = p;` copies the *reference* in `p` into `q`. It does not copy the object. Two variables that refer to one object are **aliases**. A change made through one is visible through the other, because there's only one object to change.

It's like a shared online document. If you send a friend the link, you both have a link, but there's still only one document. When your friend edits it, you see the edit.

<svg xmlns="http://www.w3.org/2000/svg" width="680" height="290" viewBox="0 0 680 290" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Four references in main's frame pointing at two heap objects">
<defs><marker id="l6-arr2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M2 1L8 5L2 9" fill="none" stroke="#888780" stroke-width="1.5"/></marker></defs>
<rect x="40" y="20" width="220" height="250" rx="8" fill="none" stroke="#888780" stroke-dasharray="4 4"/>
<text x="56" y="46" font-size="14" font-weight="bold" fill="#888780">Stack: main's frame</text>
<rect x="56" y="62" width="184" height="36" rx="4" fill="#F1EFE8" stroke="#5F5E5A"/>
<text x="72" y="85" font-size="14" font-weight="bold" fill="#444441">p</text><text x="100" y="85" font-size="13" fill="#444441">a reference</text>
<rect x="56" y="110" width="184" height="36" rx="4" fill="#F1EFE8" stroke="#5F5E5A"/>
<text x="72" y="133" font-size="14" font-weight="bold" fill="#444441">q</text><text x="100" y="133" font-size="13" fill="#444441">a reference</text>
<rect x="56" y="158" width="184" height="36" rx="4" fill="#F1EFE8" stroke="#5F5E5A"/>
<text x="72" y="181" font-size="14" font-weight="bold" fill="#444441">a</text><text x="100" y="181" font-size="13" fill="#444441">a reference</text>
<rect x="56" y="206" width="184" height="36" rx="4" fill="#F1EFE8" stroke="#5F5E5A"/>
<text x="72" y="229" font-size="14" font-weight="bold" fill="#444441">b</text><text x="100" y="229" font-size="13" fill="#444441">a reference</text>
<rect x="340" y="20" width="300" height="250" rx="8" fill="none" stroke="#888780" stroke-dasharray="4 4"/>
<text x="356" y="46" font-size="14" font-weight="bold" fill="#888780">Heap</text>
<rect x="390" y="70" width="220" height="64" rx="8" fill="#EEEDFE" stroke="#534AB7"/>
<text x="500" y="96" font-size="14" font-weight="bold" fill="#3C3489" text-anchor="middle">Point object</text>
<text x="500" y="118" font-size="13" fill="#3C3489" text-anchor="middle">x = 9 · y = 2</text>
<rect x="390" y="170" width="220" height="64" rx="8" fill="#E1F5EE" stroke="#0F6E56"/>
<text x="500" y="196" font-size="14" font-weight="bold" fill="#085041" text-anchor="middle">int[] object</text>
<text x="500" y="218" font-size="13" fill="#085041" text-anchor="middle">length 3 · [7, 2, 3]</text>
<line x1="242" y1="80" x2="386" y2="92" stroke="#888780" stroke-width="1.5" marker-end="url(#l6-arr2)"/>
<line x1="242" y1="128" x2="386" y2="114" stroke="#888780" stroke-width="1.5" marker-end="url(#l6-arr2)"/>
<line x1="242" y1="176" x2="386" y2="192" stroke="#888780" stroke-width="1.5" marker-end="url(#l6-arr2)"/>
<line x1="242" y1="224" x2="386" y2="214" stroke="#888780" stroke-width="1.5" marker-end="url(#l6-arr2)"/>
</svg>

*What to notice: there are four variables, but only two objects. `p` sees the change made through `q`, and `a` sees the change made through `b`. (The drawing leaves out the second `Point`, `r`.)*

### What lives where

You may hear the slogan "primitives on the stack, objects on the heap". It's only half true:

| Kind of thing | Where it lives |
| --- | --- |
| A local variable or parameter (a primitive value or a reference) | its slot in a stack frame |
| An object or array, **including its primitive fields and elements** | the heap |
| A `static` field | stored with its class, not in any frame |

So the `int x` inside `Point` is a primitive, but it lives on the heap, inside its object.

### Under the hood: `new`, `dup` and `invokespecial`

You can skip this part on a first read. Take these two lines:

```java
Point p = new Point(1, 2);
Point q = p;
```

`javac` writes this bytecode (from `javap -c`):

```text
 0: new           #7     // class Point
 3: dup
 4: iconst_1
 5: iconst_2
 6: invokespecial #9     // Method Point."<init>":(II)V
 9: astore_1
10: aload_1
11: astore_2
12: return
```

Here is the operand stack (top on the right) and `main`'s slots (0 = `args`, 1 = `p`, 2 = `q`) after each instruction:

| Offset | Instruction | What it does | Operand stack | Slots |
| --- | --- | --- | --- | --- |
| 0 | `new Point` | Makes room for a `Point` on the heap, sets its fields to 0, and pushes a reference R to it | R | p, q not assigned |
| 3 | `dup` | Duplicates the top value | R, R | |
| 4 | `iconst_1` | Pushes the int 1 | R, R, 1 | |
| 5 | `iconst_2` | Pushes the int 2 | R, R, 1, 2 | |
| 6 | `invokespecial <init>` | Calls the constructor: pops 2 and 1 **and one R, which becomes the constructor's `this`** | R | |
| 9 | `astore_1` | Pops R into slot 1 | (empty) | p = R |
| 10 | `aload_1` | Pushes the reference in slot 1 | R | |
| 11 | `astore_2` | Pops it into slot 2 | (empty) | p = R, q = R |

Why is `dup` there? The constructor uses up one copy of the reference (as `this`) and returns nothing (the `V` in `(II)V` means `void`). Without a second copy, nothing would be left to store in `p`. The constructor itself writes into the heap object through `this`:

```text
Point(int, int);
 0: aload_0                           // slot 0 = this
 1: invokespecial Object."<init>"     // the hidden super() call runs first
 4: aload_0
 5: iload_1                           // slot 1 = parameter x
 6: putfield x                        // this.x = x
 9: aload_0
10: iload_2                           // slot 2 = parameter y
11: putfield y                        // this.y = y
14: return
```

And `Point q = p;` compiles to just `aload_1`, `astore_2`: copy one slot's value into another. There's no `new`, so there's no second object.

### Coming from C

`struct Point *p = malloc(sizeof *p); struct Point *q = p;` gives you two pointers to one struct, with the same aliasing effect.

C splits creation into two steps that you write yourself: `malloc`, then an initialization function. Java's `new` and `invokespecial <init>` are the same two steps, but `javac` always writes them together. So a `new` expression never gives your code a reference before the constructor has run.

---

## 3. References vs C pointers

A Java reference is a bit like a pointer. It tells the JVM where an object is, and copying one makes an alias, exactly as copying a pointer does. But you can do only a few things with it, and all of them are safe:

| In C, a pointer can… | A Java reference… |
| --- | --- |
| be made from any variable with `&x` | only comes from creating an object, for example with `new` or an array literal; there is no `&` |
| be followed with `*p` or `p->x` | is followed with `p.x` or `a[i]`, and every use is **checked**: a null reference throws `NullPointerException`, a bad index throws `ArrayIndexOutOfBoundsException` |
| be moved with arithmetic: `p + 1` | can't be: compile error |
| be cast to and from an integer | can't be: compile error |
| be freed with `free(p)`, then used again by mistake (dangling) | has no `free`; the object lives as long as anything can reach it |
| hold garbage if never set | starts as `null` in a field or array element; a local must be assigned before use |

### Two families of types

Java's types come in two families. No conversion turns a member of one family into a number, or a number into a reference:

```mermaid
flowchart LR
    subgraph P["Primitive types: the variable holds the value"]
        I["int"] -->|widening| L["long"]
    end
    subgraph R["Reference types: the variable holds a reference"]
        A["int[]"]
        T["Point"]
    end
    I -.->|never, even with a cast| A
    T -.->|never, even with a cast| L
```

*What to notice: conversions exist inside each family. None of them turns a reference into a number, or a number into a reference.*

| Conversion | Allowed? |
| --- | --- |
| primitive → primitive (`int` → `long`, `(int) 3.7`) | Yes: widening is automatic, narrowing needs a cast |
| reference → reference (a `Point` used as an `Object`) | Yes, between related classes |
| primitive ↔ its wrapper object (`int` ↔ `Integer`) | Yes: *boxing* creates an object; it never gives you an address |
| reference ↔ number (`int[]` → `int`, `Point` → `long`) | **Never, with or without a cast** |

`javac` checks both sides of an assignment or a cast. If it finds no rule that connects a reference type to a number, it stops:

```java
int[] p = {1, 2};
int[] r = p + 1;            // error: bad operand types for binary operator '+'
int addr = p;               // error: incompatible types: int[] cannot be converted to int
int a = (int) p;            // error: incompatible types: int[] cannot be converted to int
Point pt = new Point(1, 2);
long where = (long) pt;     // error: incompatible types: Point cannot be converted to long
int[] s = null;             // fine
Point copy = pt;            // fine: copies the reference
```

In C, all of this works, because a C pointer behaves like a number. `long addr = (long) a;` compiles. So does `int *wild = (int *) 12345;`, which can read or overwrite any memory. Java forbids it for three reasons:

1. **Objects move.** The garbage collector moves objects to pack the heap, and it updates every reference when it does. It couldn't update an address you'd stored in an `int`, so that address would silently go stale.
2. **No forged references.** If a number could become a `Point`, any code could treat any memory as a `Point`. Java's safety rests on one guarantee: every reference points at a real object of its type, or is `null`.
3. **The size isn't fixed.** A reference may take 32 or 64 bits, depending on the JVM and the heap size.

The bytecode enforces this too. The JVM's conversion instructions (`i2l`, `l2i`, `i2d` and the rest) convert only between numeric types. And the *verifier*, which checks a class before it runs, rejects bytecode that uses a reference as an `int` or does arithmetic on one.

### `==` on references

`p == q` asks whether two references point to **the same object**, exactly like comparing two pointers in C. It never looks inside the objects. In `Alias`:

- `p == q` is `true`: one object, two names.
- `p == r` is `false`, even though `r`'s fields hold the same values as `p`'s object.

Think of two identical cars in a car park. They're the same model and colour, but they're not the same car. Comparing *contents* is a separate operation, `.equals()`. Lesson 9 covers it with Strings.

### Going deeper: identity hash codes and debugger IDs

If a reference can never become a number, what are the numbers that sometimes appear next to objects? This program prints some:

```java
public class Ids {
    public static void main(String[] args) {
        Point p = new Point(1, 2);
        Point q = p;
        Point r = new Point(1, 2);
        System.out.println("p: " + System.identityHashCode(p));
        System.out.println("q: " + System.identityHashCode(q));
        System.out.println("r: " + System.identityHashCode(r));
        System.out.println("p printed: " + p);
        System.out.println("p hash in hex: " + Integer.toHexString(System.identityHashCode(p)));
        byte[][] junk = new byte[2000][];
        for (int i = 0; i < junk.length; i++) junk[i] = new byte[100_000];
        System.gc();
        System.out.println("p after a GC: " + System.identityHashCode(p));
        java.util.HashMap<Integer, Integer> seen = new java.util.HashMap<>();
        Object[] keep = new Object[200_000];
        for (int i = 0; i < keep.length; i++) {
            keep[i] = new Object();
            int h = System.identityHashCode(keep[i]);
            if (seen.containsKey(h)) {
                System.out.println("first repeat: object #" + i + " has the same number as object #" + seen.get(h));
                break;
            }
            seen.put(h, i);
        }
    }
}
```

(It uses the `Point` class from `Alias`. To spot a repeated number, it also uses a `HashMap`, which a later chapter covers.) Here's the output of one run. The numbers can differ on other JVMs and versions:

```text
p: 789653861
q: 789653861
r: 436532993
p printed: Point@2f112965
p hash in hex: 2f112965
p after a GC: 789653861
first repeat: object #103772 has the same number as object #60285
```

- **`System.identityHashCode(obj)` returns a number tied to one object.** `p` and `q` give the same number because they're the same object. `r` gets a different one, even though its fields are equal.
- **`Point@2f112965` is that same number in hexadecimal.** If a class doesn't define `toString`, printing one of its objects shows the class name, `@`, and the object's hash code in hex. By default, that's the identity hash. It is **not** a memory address.
- **The number survives a collection.** In HotSpot, the first request generates a number (pseudo-random by default) and stores it in the object's *header*, a small bookkeeping area at the start of every object. Later requests read the stored number. So the number travels with the object when the collector moves it.
- **Different objects can share a number.** The numbers are random and fairly short, so repeats appear far sooner than you'd expect (the "birthday paradox"). In this run, it took about 100,000 objects. Use the number to help tell objects apart in a log, never as a unique ID.

Here's a picture that helps. The heap is a hotel, and each object is a guest:

- **The memory address is the guest's room number.** The garbage collector is a manager who moves guests between rooms, so Java never hands out room numbers.
- **The identity hash is a ticket pinned to the guest's coat.** It moves with the guest, but two guests can draw the same ticket number.

**A debugger's `@` numbers are a third, different thing.** In a Variables pane, objects appear as `p = {Point@812}`. The debugger talks to the running JVM over a connection and asks what each frame holds. The JVM gives every object it reports an ID for that debugging session, and the debugger prints it after the `@`.

So within one session, the same object always shows the same `@` number. That's a quick way to check whether two variables are aliases. But the number isn't an address or an identity hash, and the next session numbers objects afresh.

| | C pointer value | `System.identityHashCode` | Debugger `@` number |
| --- | --- | --- | --- |
| What it is | the object's real address | a generated number stored in the object | an ID from one debugging session |
| Changes if the object moves? | not applicable (C never moves objects) | no | no |
| Unique? | yes, while the object exists | no: repeats happen | yes, within one session |
| Can be turned back into the object? | yes | no | no |

The only reliable test for "same object" is `==`.

---

## 4. `null` and `NullPointerException`

`null` is a reference value that means "no object". You can store it, copy it, print it and compare it with `==`. You just can't go *through* it, because there's nothing on the other side. It's like an empty address label: you can hold it and copy it, but you can't deliver a parcel to it.

`null` comes from three places:

- **An assignment:** `String[] songs = null;`
- **Defaults:** a field or array element of reference type starts as `null`, so `new String[3]` holds three `null`s. (Local variables have no default; the compiler makes you assign them first.)
- **A method that returns it** to mean "nothing found".

Any use that has to reach the object throws `NullPointerException` (NPE):

| Code, when `x` is `null` | What the program was trying to do |
| --- | --- |
| `x.name` or `x.name = 5` | read or write a field |
| `x.length()` | call a method |
| `x[0]` or `x[0] = 7` | read or write an array element |
| `x.length` (array) | read the array's length |

These never throw: `x == null`, `y = x`, and `System.out.println(x)` when `x` is declared as, say, a `String` or a `Point` (it prints `null`).

**Coming from C:** dereferencing `NULL` in C is undefined behavior. It's usually a segmentation fault that kills the process with no explanation. In Java, the check is guaranteed: you get an exception, with a stack trace that names the frame and the line.

### Helpful NPE messages

Since Java 15, NPE messages say what the program tried to do and what was `null`. (JEP 358 added this in Java 14 behind the flag `-XX:+ShowCodeDetailsInExceptionMessages`; Java 15 turned it on by default.) Some examples:

```text
Cannot read field "name" because "c" is null
Cannot invoke "String.length()" because "text" is null
Cannot load from object array because "names" is null
Cannot read the array length because "data" is null
```

The name in quotes comes from the class file's *debug information*, which `javac -g` writes (IntelliJ compiles with it). Plain `javac` and `java File.java` leave it out. The message then uses placeholders: `"<local2>"` for a local in slot 2, or `"<parameter1>"` for a method's first parameter.

### Where the `null` is used vs where it was made

In this program, one line creates a `null`, and a different method trips over it. The number at the end of each line is its line number:

```java
public class Playlist {                                          // 1
    public static String songAt(String[] songs, int index) {     // 2
        return songs[index];                                     // 3
    }                                                            // 4
                                                                 // 5
    public static void playNext(String[] songs, int currentIndex) {  // 6
        int nextIndex = currentIndex + 1;                        // 7
        String nextSong = songAt(songs, nextIndex);              // 8
        System.out.println("now playing: " + nextSong);          // 9
    }                                                            // 10
                                                                 // 11
    public static void main(String[] args) {                     // 12
        String[] songs = null;                                   // 13
        playNext(songs, 0);                                      // 14
    }                                                            // 15
}                                                                // 16
```

`java Playlist.java` prints:

```text
Exception in thread "main" java.lang.NullPointerException: Cannot load from object array because "<parameter1>" is null
	at Playlist.songAt(Playlist.java:3)
	at Playlist.playNext(Playlist.java:8)
	at Playlist.main(Playlist.java:14)
```

Two details:

- If you compile with `javac -g`, the message says `"songs" is null` instead of `"<parameter1>"`.
- The JVM checks for `null` before it checks the index. So this is an NPE, not an `ArrayIndexOutOfBoundsException`.

```mermaid
flowchart TB
    M13["main, line 13<br/>songs = null<br/>the null is made here"] --> M14["main, line 14<br/>playNext(songs, 0)"]
    M14 --> P8["playNext, line 8<br/>songAt(songs, 1)"]
    P8 --> S3["songAt, line 3<br/>songs[index]<br/>the null is used here: NPE"]
```

*What to notice: the stack trace starts at the bottom box, where the program used the `null`. The cause is in the top box, at line 13. In the trace, that's in `main`, two frames further down.*

---

## 5. Garbage collection vs `malloc` and `free`

In C, you decide when to give memory back. That opens the door to three classic bugs:

- **Leak:** you forget `free`, and the memory is lost until the process exits.
- **Use-after-free:** you `free` too early and keep using the pointer.
- **Double free:** you `free` the same memory twice and corrupt the allocator.

Java has no `free`. The JVM has a **garbage collector** (GC), a part that finds memory the program can't use any more and reuses it. It follows one rule: **an object can be reclaimed once no chain of references from a *GC root* reaches it.** A GC root is a starting point, something the program can always get to directly. In simplified form, the roots are:

- **every reference in a live stack frame:** the locals and parameters of methods that haven't returned yet;
- **every `static` field** of a loaded class;
- a few JVM-internal ones.

Picture boats in a harbour. A boat tied to the dock stays, and so does a boat tied to that boat. Two boats tied only to each other drift away. The dock is the set of roots, and the ropes are the references.

In simplified form, a collection has two phases:

1. **Mark:** start at every root, follow every reference, and mark each object you reach as alive. Then follow *its* reference fields, until you find nothing new.
2. **Reclaim:** the program can never reach an unmarked object again, because code can reach objects only through references. So the JVM reuses its memory.

<svg xmlns="http://www.w3.org/2000/svg" width="680" height="360" viewBox="0 0 680 360" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="GC roots, reachable objects and an unreachable cycle">
<defs><marker id="l6-arr3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M2 1L8 5L2 9" fill="none" stroke="#888780" stroke-width="1.5"/></marker></defs>
<rect x="40" y="20" width="170" height="200" rx="8" fill="none" stroke="#888780" stroke-dasharray="4 4"/>
<text x="56" y="46" font-size="14" font-weight="bold" fill="#888780">GC roots</text>
<rect x="56" y="66" width="140" height="44" rx="6" fill="#EEEDFE" stroke="#534AB7"/>
<text x="126" y="93" font-size="13" fill="#3C3489" text-anchor="middle">order (a local)</text>
<rect x="56" y="150" width="140" height="44" rx="6" fill="#EEEDFE" stroke="#534AB7"/>
<text x="126" y="177" font-size="13" fill="#3C3489" text-anchor="middle">settings (static)</text>
<rect x="250" y="20" width="390" height="300" rx="8" fill="none" stroke="#888780" stroke-dasharray="4 4"/>
<text x="266" y="46" font-size="14" font-weight="bold" fill="#888780">Heap</text>
<rect x="280" y="66" width="130" height="44" rx="6" fill="#E1F5EE" stroke="#0F6E56"/>
<text x="345" y="93" font-size="14" font-weight="bold" fill="#085041" text-anchor="middle">Order</text>
<rect x="470" y="66" width="140" height="44" rx="6" fill="#E1F5EE" stroke="#0F6E56"/>
<text x="540" y="93" font-size="14" font-weight="bold" fill="#085041" text-anchor="middle">Customer</text>
<rect x="280" y="150" width="130" height="44" rx="6" fill="#E1F5EE" stroke="#0F6E56"/>
<text x="345" y="177" font-size="14" font-weight="bold" fill="#085041" text-anchor="middle">Settings</text>
<rect x="280" y="250" width="130" height="44" rx="6" fill="#F1EFE8" stroke="#5F5E5A"/>
<text x="345" y="277" font-size="14" font-weight="bold" fill="#444441" text-anchor="middle">Cart</text>
<rect x="470" y="250" width="140" height="44" rx="6" fill="#F1EFE8" stroke="#5F5E5A"/>
<text x="540" y="277" font-size="14" font-weight="bold" fill="#444441" text-anchor="middle">Item</text>
<line x1="198" y1="88" x2="276" y2="88" stroke="#888780" stroke-width="1.5" marker-end="url(#l6-arr3)"/>
<line x1="198" y1="172" x2="276" y2="172" stroke="#888780" stroke-width="1.5" marker-end="url(#l6-arr3)"/>
<line x1="412" y1="88" x2="466" y2="88" stroke="#888780" stroke-width="1.5" marker-end="url(#l6-arr3)"/>
<line x1="412" y1="264" x2="466" y2="264" stroke="#888780" stroke-width="1.5" marker-end="url(#l6-arr3)"/>
<line x1="468" y1="282" x2="414" y2="282" stroke="#888780" stroke-width="1.5" marker-end="url(#l6-arr3)"/>
<text x="40" y="346" font-size="13" fill="#888780">Teal: reachable from a root · gray: garbage, a cycle with no path from a root</text>
</svg>

*What to notice: Cart and Item still point to each other, but no path from a root leads to them. So both are garbage.*

Three details make the rule precise:

- **Both kinds of root are equally strong.** `static` matters only because a static field is one kind of root. A plain local in a running method keeps an object alive just as well.
- **Objects reached through other objects stay alive too.** A field like `next` isn't a root. But if a root reaches node A, and A's `next` leads on to node B, then B stays.
- **Arrows have a direction.** An object that points *at* a live object gains nothing from it. Only a path *into* an object, starting at a root, keeps it alive.

Some systems count how many references point *to* an object (*reference counting*), and that goes wrong with cycles. Java's collector asks "can a root reach it?" instead, so it does collect cycles like Cart and Item.

**What you gain.** Use-after-free, double free and dangling pointers become impossible, because the JVM reuses memory only when nothing can reach it.

**What it costs.**

- Collecting takes CPU time, and it can briefly pause the program's threads.
- You don't decide *when* memory is reclaimed.
- There are no destructors (code that runs when an object dies). Java's old `finalize` method is deprecated (see below).

Setting a local to `null` "to help the GC" is rarely useful. When a method returns, its locals stop being roots anyway.

### Going deeper: how much control you have over the GC

| What you can control | How | Notes |
| --- | --- | --- |
| **What is collectable**, the main lever | Paths: clear slots you no longer use, give caches a limit, remove listeners | Most memory problems are fixed here, not with settings |
| **How much memory, and which collector** | Startup flags: `-Xmx` (heap limit), `-Xms` (starting size), `-XX:+UseG1GC`, `-XX:+UseZGC`, `-XX:+UseParallelGC`; for G1, a pause-time goal with `-XX:MaxGCPauseMillis` | Choosing a collector is a later topic |
| **Asking for a collection now** | `System.gc()` | The API docs promise only a "best effort", with no guarantee about what is reclaimed or when. HotSpot usually runs a slow full collection, and many services disable it with `-XX:+DisableExplicitGC` |
| **Holding an object "lightly"** | `WeakReference`, `SoftReference` in `java.lang.ref` | A weak reference doesn't count as a path, so the object can be collected once only weak references remain. Soft references are cleared before the heap runs out |
| **Cleanup work** | `try`-with-resources for files and sockets; `java.lang.ref.Cleaner` (Java 9) as a last-resort safety net | Files and connections must be closed deterministically, not whenever the collector happens to run |

You can't free one particular object, choose the moment it's freed, or force the JVM to collect it.

`finalize` was deprecated in Java 9. In Java 18, JEP 421 marked it for removal and added `--finalization=disabled` to switch finalization off. It has three problems:

- it runs at unpredictable times;
- it can bring a dead object back to life by storing `this` somewhere;
- it slows collection down.

---

## 6. How Java still leaks

The collector only follows paths. It can't know whether a program will ever *use* an object again. It's like a storage company: as long as you hold the key, they keep your boxes, even if you'll never come back for them. So:

> **A Java memory leak is an object that is still reachable but will never be used again.**

It's the opposite of a C leak:

| | C | Java |
| --- | --- | --- |
| What leaks | memory the program **can't** reach any more, but never `free`d | memory the program **can** still reach, but never uses |
| Why it stays | nobody calls `free` | a path from a root still leads to it |

It commonly happens in three ways:

1. **Something that only grows:** a `static` array or collection used as a cache or "history", with no limit. A static field is a root for as long as its class stays loaded, which is normally until the program ends. So everything it leads to stays too.
2. **Loitering references:** a data structure built on an array stops *using* a slot but leaves the old reference in it (Joshua Bloch, *Effective Java*, Item 7).
3. **Registered and never removed:** objects are added to a list "to be notified later" (*listeners*) and never taken off.

In production, a leak looks like this:

<svg xmlns="http://www.w3.org/2000/svg" width="680" height="290" viewBox="0 0 680 290" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Heap use over time in a service with a memory leak">
<text x="80" y="40" font-size="13" fill="#888780">Heap used</text>
<line x1="80" y1="50" x2="80" y2="240" stroke="#888780" stroke-width="1"/>
<line x1="80" y1="240" x2="610" y2="240" stroke="#888780" stroke-width="1"/>
<line x1="80" y1="70" x2="600" y2="70" stroke="#E24B4A" stroke-width="1" stroke-dasharray="6 4"/>
<text x="90" y="62" font-size="13" fill="#E24B4A">Heap limit (-Xmx)</text>
<text x="600" y="62" font-size="13" fill="#E24B4A" text-anchor="end">OutOfMemoryError</text>
<path d="M80 220 L190 100 L190 193 L285 100 L285 169 L365 100 L365 150 L430 100 L430 134 L480 100 L480 121 L518 100 L518 112 L560 72" fill="none" stroke="#7F77DD" stroke-width="1.5" stroke-linejoin="round"/>
<circle cx="560" cy="72" r="3" fill="#E24B4A"/>
<line x1="80" y1="220" x2="540" y2="106" stroke="#888780" stroke-width="1" stroke-dasharray="3 4"/>
<text x="600" y="258" font-size="13" fill="#888780" text-anchor="end">Time</text>
<text x="80" y="276" font-size="13" fill="#888780">Each drop is a garbage collection · dashed line: heap left after each collection</text>
</svg>

*What to notice: the low point after each collection keeps rising, because the leaked objects survive every collection. Collections come more and more often. In the end, the heap reaches its limit, and the program dies with `java.lang.OutOfMemoryError: Java heap space`.*

### A loitering reference in code

This small stack looks correct, and its output is correct. But look at the last thing it prints:

```java run
public class Leak {
    public static void main(String[] args) {
        MessageStack stack = new MessageStack();
        stack.push("hello");
        stack.push("world");
        stack.push("bye");
        System.out.println(stack.pop() + " " + stack.pop() + " " + stack.pop());
        System.out.println("size=" + stack.size + " slot0=" + stack.items[0]);
    }
}

class MessageStack {
    String[] items = new String[100];
    int size = 0;

    void push(String s) {
        items[size] = s;
        size = size + 1;
    }

    String pop() {
        size = size - 1;
        return items[size];      // returns the top, but leaves the reference in the slot
    }
}
```

Output:

```text
bye world hello
size=0 slot0=hello
```

The stack *says* it's empty, but its array still holds all three references. Here's the path that keeps the strings alive: `stack` (a root while `main` runs) → the `MessageStack` object → its `items` array → each string.

Here, they're three short strings. Now picture a server that holds such a stack in a static field for weeks, with a large request body in each slot. Every slot, up to the highest point the stack ever reached, still keeps its last message in memory.

**The fix,** in `pop`:

1. Read the top element into a local variable.
2. Set the slot to `null`.
3. Return the local.

The order matters. If you clear the slot *before* you read it, `pop` returns `null`. Overwriting a slot with another reference also removes the old path, just as `null` does.

---

## Worked examples

### Example 1: a request log that uses all six ideas

The number in brackets in each comment is the section it illustrates.

**Faded version.** It compiles, but three steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
public class RequestLog {
    static Request[] history = new Request[1_000];   // [2] the array lives on the heap; [5] a static field is a GC root for the whole run
    static int stored = 0;                           // a primitive static field: just a number, it points to nothing
    static Request slowest = null;                   // [4] null = no object yet (a static reference field would default to null anyway)

    static void handle(String path, int millis) {    // [1] each call pushes a frame holding path, millis, r and label
        Request r = new Request(path, millis);       // [2] new object on the heap; r holds only a reference to it
        String label = path + " (" + millis + " ms)";  // [2] a new String object; only this frame refers to it
        // TODO 1: also true when r took longer than the slowest so far.
        if (slowest == null) {   // replace this line
            slowest = r;                             // [2] aliasing: slowest and r now refer to the same Request
        }
        // TODO 2: store r in the next free slot of history, and count it.
        System.out.println("handled " + label);
    }                                                // [1] the frame is popped: r and label are gone; [5] nothing refers to that label String now, so it's garbage

    public static void main(String[] args) {
        System.out.println("slowest before: " + slowest);  // [4] printing null is fine: it prints "null"
        handle("/home", 40);
        handle("/search", 250);
        handle("/cart", 90);
        // TODO 3: make s an alias of slowest, not a second object.
        Request s = new Request(slowest.path, slowest.millis);   // replace this line
        s.millis = 251;                              // [2] changes the one /search object, seen through every alias
        System.out.println("slowest: " + slowest.path + " " + slowest.millis);
        System.out.println("same object as history[1]? " + (s == history[1]));  // [3] == on references: same object?
        System.out.println("requests kept alive: " + stored);  // [6] history keeps every Request reachable forever
    }
}

class Request {
    String path;     // [2] fields live inside the object, on the heap
    int millis;

    Request(String path, int millis) {
        this.path = path;
        this.millis = millis;
    }
}
```

Expected output:

```text
slowest before: null
handled /home (40 ms)
handled /search (250 ms)
handled /cart (90 ms)
slowest: /search 251
same object as history[1]? true
requests kept alive: 3
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
public class RequestLog {
    static Request[] history = new Request[1_000];   // [2] the array lives on the heap; [5] a static field is a GC root for the whole run
    static int stored = 0;                           // a primitive static field: just a number, it points to nothing
    static Request slowest = null;                   // [4] null = no object yet (a static reference field would default to null anyway)

    static void handle(String path, int millis) {    // [1] each call pushes a frame holding path, millis, r and label
        Request r = new Request(path, millis);       // [2] new object on the heap; r holds only a reference to it
        String label = path + " (" + millis + " ms)";  // [2] a new String object; only this frame refers to it
        if (slowest == null || r.millis > slowest.millis) {  // [4] if slowest is null, || stops: slowest.millis is never read, so no NPE
            slowest = r;                             // [2] aliasing: slowest and r now refer to the same Request
        }
        history[stored] = r;                         // [2] a third reference to the same Request, stored in an array slot
        stored = stored + 1;
        System.out.println("handled " + label);
    }                                                // [1] the frame is popped: r and label are gone; [5] nothing refers to that label String now, so it's garbage

    public static void main(String[] args) {
        System.out.println("slowest before: " + slowest);  // [4] printing null is fine: it prints "null"
        handle("/home", 40);
        handle("/search", 250);
        handle("/cart", 90);
        Request s = slowest;                         // [2] copies the reference, not the object
        s.millis = 251;                              // [2] changes the one /search object, seen through every alias
        System.out.println("slowest: " + slowest.path + " " + slowest.millis);
        System.out.println("same object as history[1]? " + (s == history[1]));  // [3] == on references: same object?
        System.out.println("requests kept alive: " + stored);  // [6] history keeps every Request reachable forever
    }
}

class Request {
    String path;     // [2] fields live inside the object, on the heap
    int millis;

    Request(String path, int millis) {
        this.path = path;
        this.millis = millis;
    }
}
```

Output:

```text
slowest before: null
handled /home (40 ms)
handled /search (250 ms)
handled /cart (90 ms)
slowest: /search 251
same object as history[1]? true
requests kept alive: 3
```

What's alive at the end of `main`, and why:

| Object | Path from a root | Alive? |
| --- | --- | --- |
| Request `/home` | `history` (static) → array → slot 0 | yes |
| Request `/search` | `history` → slot 1, and also `slowest` (static) and `s` (a local in `main`) | yes |
| Request `/cart` | `history` → slot 2 | yes |
| The three `label` Strings | none: each frame that referred to one was popped | no: garbage |

In a real server, `handle` would run millions of times, and `history` would keep every request reachable. This array would fill after 1,000 requests, and the next one would throw `ArrayIndexOutOfBoundsException`. With a collection that grows without limit, heap use would follow the rising sawtooth in section 6 until `OutOfMemoryError`.

</details>

### Example 2: an undo stack that leaves nothing behind

**Faded version.** It compiles, but three steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
public class Editor {
    public static void main(String[] args) {
        UndoStack undo = new UndoStack(4);
        undo.push("typed A");
        undo.push("typed B");
        undo.push(null);                                            // ignored: nothing to undo
        System.out.println(undo.pop() + " | refs=" + undo.countReferences());   // left to right: pop runs first, then the count
        System.out.println(undo.peek() + " | refs=" + undo.countReferences());
        System.out.println(undo.pop() + " | refs=" + undo.countReferences());
        System.out.println(undo.pop() + " | refs=" + undo.countReferences());   // empty: pop returns null
        System.out.println(undo.peek());
    }
}

class UndoStack {
    String[] actions;      // the actions, oldest first; every slot from index size onward must hold null
    int size = 0;          // how many actions are stored

    UndoStack(int capacity) {
        actions = new String[capacity];   // every slot starts as null
    }

    void push(String action) {
        // TODO 1: ignore a null action.
        actions[size] = action;
        size = size + 1;
    }

    String pop() {
        if (size <= 0) {                  // empty: nothing to remove
            return null;
        }
        // TODO 2: also clear the slot and shrink, so that no reference stays behind.
        return actions[size - 1];   // replace this line
    }

    String peek() {
        // TODO 3: return the newest action, or null when the stack is empty.
        return null;   // replace this line
    }

    int countReferences() {               // counts the slots that still hold a reference
        int count = 0;
        for (String a : actions) {
            if (a != null) {
                count = count + 1;
            }
        }
        return count;
    }
}
```

Expected output:

```text
typed B | refs=1
typed A | refs=1
typed A | refs=0
null | refs=0
null
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
public class Editor {
    public static void main(String[] args) {
        UndoStack undo = new UndoStack(4);
        undo.push("typed A");
        undo.push("typed B");
        undo.push(null);                                            // ignored: nothing to undo
        System.out.println(undo.pop() + " | refs=" + undo.countReferences());   // left to right: pop runs first, then the count
        System.out.println(undo.peek() + " | refs=" + undo.countReferences());
        System.out.println(undo.pop() + " | refs=" + undo.countReferences());
        System.out.println(undo.pop() + " | refs=" + undo.countReferences());   // empty: pop returns null
        System.out.println(undo.peek());
    }
}

class UndoStack {
    String[] actions;      // the actions, oldest first; every slot from index size onward must hold null
    int size = 0;          // how many actions are stored

    UndoStack(int capacity) {
        actions = new String[capacity];   // every slot starts as null
    }

    void push(String action) {
        if (action == null) {             // a null action is ignored
            return;
        }
        actions[size] = action;
        size = size + 1;
    }

    String pop() {
        if (size <= 0) {                  // empty: nothing to remove
            return null;
        }
        String top = actions[size - 1];   // 1. read the newest action into a local
        actions[size - 1] = null;         // 2. clear its slot: no loitering reference
        size--;                           // 3. shrink
        return top;                       // 4. the local still holds the reference
    }

    String peek() {
        if (size <= 0) {
            return null;
        }
        return actions[size - 1];         // the newest is at size - 1; actions[size] is the first free slot
    }

    int countReferences() {               // counts the slots that still hold a reference
        int count = 0;
        for (String a : actions) {
            if (a != null) {
                count = count + 1;
            }
        }
        return count;
    }
}
```

Output:

```text
typed B | refs=1
typed A | refs=1
typed A | refs=0
null | refs=0
null
```

If `pop` skipped step 2, `refs` would stay at 2. The number makes the leak visible.

</details>

---

## Common pitfalls

**Reading a later call's frames as if paused in the first one**

- *Symptom:* you're at a breakpoint in a method that's called several times, and the values you expect don't match the debugger.
- *Cause:* earlier calls have already returned, and their results now sit in the caller's locals.
- *Fix:* replay the calls in order up to the pause, then read the frames.

**Expecting a local that hasn't been assigned yet**

- *Symptom:* you can see a variable in the code, but it's missing from the Variables pane.
- *Cause:* a breakpoint pauses before its line runs, and a local exists only from its first assignment.
- *Fix:* step over the line, or pause one line later.

**Thinking `q = p` copies the object**

- *Symptom:* changing `q.x` "also changes" `p.x`.
- *Cause:* Java copied only the reference. There is one object.
- *Fix:* if you need an independent object, create a new one. (Copying objects safely is a later topic.)

**Treating a reference as a number**

- *Symptom:* `int addr = p;` or `(long) pt` fails with "incompatible types".
- *Cause:* references never convert to or from numbers, with or without a cast.
- *Fix:* use `==` to ask "is it the same object?" Keep a reference in a variable, field or array slot of a reference type.

**Treating identity hash codes or debugger `@` numbers as addresses or unique IDs**

- *Symptom:* two different objects show the same hash, or an `@` number "changes" between debugging sessions.
- *Cause:* the identity hash is a generated number that isn't unique. The `@` number is a debugger ID that lasts one session.
- *Fix:* use `==` to test identity. Give business objects an ID field of their own.

**Looking for an NPE's cause in the top frame only**

- *Symptom:* the line in the top frame looks correct.
- *Cause:* Java throws the NPE where the program uses the `null`, often several frames away from where the `null` was made.
- *Fix:* walk down the stack trace to the frame that produced the `null`. You can also check a method's inputs at the entrance with `Objects.requireNonNull(x, "x must not be null")` (from `java.util.Objects`). The trace then points at the real caller.

**Predicting a stack trace without line numbers**

- *Symptom:* the prediction "matches", but it tested nothing.
- *Cause:* you can't check a prediction that can't be wrong.
- *Fix:* predict each frame with its line, such as `songAt:3`, `playNext:8`, `main:14`.

**Believing static means alive and non-static means garbage**

- *Symptom:* wrong answers about which objects a collection frees.
- *Cause:* the rule is about reachability, not `static`. A running method's locals are roots too, and objects reached through fields stay alive.
- *Fix:* for each object, look for a path from any root.

**Setting a variable to `null` to "free" memory**

- *Symptom:* memory use doesn't drop.
- *Cause:* `x = null` removes one path. The object goes only when no path is left.
- *Fix:* clear references only where they'd otherwise linger, such as an array slot that's no longer used.

**Leaving a reference in a slot after removing an element**

- *Symptom:* the structure reports itself empty, but its memory isn't reclaimed.
- *Cause:* the slot still points at the removed object.
- *Fix:* in methods like `pop`, read the element, set the slot to `null`, then return the element.

**Reading `actions[size]` as the top of an array-backed stack**

- *Symptom:* `peek` returns `null`, or throws `ArrayIndexOutOfBoundsException` when the stack is full.
- *Cause:* `size` is the index of the first *free* slot.
- *Fix:* the newest element is at `size - 1`.

**A static cache that only grows**

- *Symptom:* heap use rises for days, then you get an `OutOfMemoryError`.
- *Cause:* a static root keeps every entry reachable.
- *Fix:* give the cache a size limit or an expiry time. Also start services with `-XX:+HeapDumpOnOutOfMemoryError`. When memory runs out, the JVM then writes a heap snapshot that shows what filled it.

---

## Things to remember

These are the points worth knowing by heart. Each heading below is a question to yourself. Say or write
down what you remember about it, then open it and compare.

A ★ marks what suits a **memory palace**: you picture each item at a spot along a route you know well,
such as the rooms of your home. It works best for lists, numbers, ordered steps and names. The
[index page](/synapse/from-bytes-to-backends/index) has a simple plan for coming back to these lists.

<details>
<summary><strong>Definitions:</strong> stack, heap, reference, aliases, root, garbage, leak, loitering reference, identity hash code</summary>

- **Stack:** one per thread. Each method call pushes a frame, and each return pops it.
- **Heap:** one memory area that the whole program shares. Every object and array lives there.
- **Reference:** a value that tells the JVM where an object is. You can never turn it into a number.
- **Aliases:** two variables that refer to the same object.
- ★ **Garbage collection root:** a starting point for the collector. The roots are every reference in a live frame, every static field of a loaded class, and a few that the JVM keeps for itself.
- **Garbage:** an object that no path from a root reaches.
- **Java memory leak:** an object that is still reachable but will never be used again.
- **Loitering reference:** an array slot that still points to an element the structure has removed.
- **Identity hash code:** a generated number stored with the object. It isn't an address, and two objects can share one.

</details>

<details>
<summary><strong>★ What lives where:</strong> locals and parameters, objects and arrays, static fields</summary>

- Locals and parameters: in the frame.
- Objects and arrays: on the heap, with all their fields and elements, primitives included.
- Static fields: with their class, not in any frame.

</details>

<details>
<summary><strong>Rules:</strong> copying, <code>==</code>, <code>new</code>, three about <code>null</code>, clearing references, the top of an array-backed stack</summary>

- `q = p` copies the arrow, never the object.
- `==` on references asks "same object?" and never looks inside.
- `new` finds room on the heap, zeroes the fields, runs the constructor and gives back a reference.
- Following `null` throws `NullPointerException`. Copying it or comparing it with `==` never does, and printing a `null` `String` or object just shows `null`.
- ★ `null` comes from three places: an assignment, a default value, or a method that returns it.
- The line that throws is where the program used the `null`. Walk down the trace to find where it was made.
- Setting a variable to `null` removes one path. The object goes only when no path is left.
- When an array-backed structure removes an element: read it, clear the slot, then return it.
- In an array-backed stack, the newest element is at `size - 1`. `size` is the first free slot.

</details>

<details>
<summary><strong>Ideas, and why they hold:</strong> cycles, the direction of arrows, two phases, why references aren't numbers</summary>

- **Cycles are collected.** The collector asks "can a root reach it?" and doesn't count references. So two objects that only point at each other are garbage.
- **Arrows have a direction.** Pointing at a live object doesn't keep you alive. Being pointed at from a live one does.
- ★ **A collection has two phases:** mark everything that the roots can reach, then reuse the memory of everything else.
- **References aren't numbers,** because the collector moves objects and must find and update every reference.

</details>

<details>
<summary><strong>★ Three common ways Java leaks:</strong> one that grows, one in a slot, one that's never removed</summary>

1. A static collection that only grows
2. A loitering reference in an array slot
3. A listener that is registered and never removed

</details>

<details>
<summary><strong>Numbers and names:</strong> the default stack size, <code>-Xss</code>, <code>-Xmx</code>, <code>System.gc()</code></summary>

- ★ The default thread stack in Java 25 is 1 MB on x64 Linux and macOS, and 2 MB on ARM (Apple silicon included). You set it with `-Xss`. Running out gives `StackOverflowError`.
- ★ `-Xmx` sets the heap limit. Running out gives `OutOfMemoryError: Java heap space`.
- `System.gc()` is a request, never a command.

</details>

---

## Check yourself

**1.** In `Rooms`, the debugger pauses on line 3 during the **second** call to `area`. Which frames exist, and which locals does each show?

```java
public class Rooms {
    static int area(int w, int h) {
        int a = w * h;               // line 3: breakpoint
        return a;
    }

    static int total(int x) {
        int one = area(x, 2);
        int two = area(x, 5);
        int sum = one + two;
        return sum;
    }

    public static void main(String[] args) {
        int t = total(3);
        System.out.println(t);
    }
}
```

<details><summary>Answer</summary>

Replay the calls first. `main` calls `total(3)`. `total` calls `area(3, 2)`, which returns 6 into `one`. Then `total` calls `area(3, 5)`, and that's the pause.

- `area` (top): `w = 3`, `h = 5`; `a` not shown yet.
- `total`: `x = 3`, `one = 6`; `two` and `sum` not shown yet.
- `main` (bottom): `args`; `t` not shown yet.

If you let it run to the end, the program prints `21`.

</details>

**2.** In this program, the debugger pauses on line 2 during the **third** call to `inc`. What do the two frames show?

```java
public class Steps {
    static int inc(int v) {
        int r = v + 1;               // line 2: breakpoint
        return r;
    }

    public static void main(String[] args) {
        int p = inc(1);
        int q = inc(p);
        int s = inc(q);
        System.out.println(s);
    }
}
```

<details><summary>Answer</summary>

Replay the calls first:

- Call 1: `inc(1)` returns 2 into `p`.
- Call 2: `inc(2)` returns 3 into `q`.
- Call 3: `inc(3)` is the one that's paused.

So the frames show:

- `inc` (top): `v = 3`; `r` not shown yet.
- `main`: `args`, `p = 2`, `q = 3`; `s` not shown yet.

</details>

**3.** In `Alias`, what does the first `println` print, and where in memory is the 9 after `q.x = 9;`?

<details><summary>Answer</summary>

It prints `9 7`. Java pushes the 9 onto `main`'s operand stack (`bipush 9`). Then `putfield` stores it in the `x` field of the one `Point` object on the heap. Both `p` and `q` refer to that object.

</details>

**4.** Which of these lines compile?

```java
int[] p = {1, 2};
int[] r = p + 1;            // A
int addr = p;               // B
int[] s = null;             // C
Point pt = new Point(1, 2);
long where = (long) pt;     // D
Point copy = pt;            // E
```

<details><summary>Answer</summary>

Only C and E compile. The others fail like this:

- A: "bad operand types for binary operator '+'"
- B: "incompatible types: int[] cannot be converted to int"
- D: "incompatible types: Point cannot be converted to long"

A reference never converts to or from a number, with or without a cast.

</details>

**5.** At one pause in one debugging session, `a = {Order@77}` and `b = {Order@77}`, while `c = {Order@78}` has the same field values as `a`. Which are the same object? And if `System.identityHashCode(a) == System.identityHashCode(d)`, are `a` and `d` certainly the same object?

<details><summary>Answer</summary>

`a` and `b` are the same object. `c` is a different object with equal fields.

For the second question: no. Equal identity hash codes don't prove that two references lead to the same object, because different objects can share one. Only `a == d` proves it.

</details>

**6.** Predict the complete output of `Playlist` (Section 4) when run with `java Playlist.java`, with line numbers.

<details><summary>Answer</summary>

```text
Exception in thread "main" java.lang.NullPointerException: Cannot load from object array because "<parameter1>" is null
	at Playlist.songAt(Playlist.java:3)
	at Playlist.playNext(Playlist.java:8)
	at Playlist.main(Playlist.java:14)
```

`songAt` uses the `null` at line 3, but `main` made it at line 13. If you compile with `-g`, the message names `"songs"`.

</details>

**7.** At `// HERE`, which of the three `Node` objects can be collected?

```java
class Node {
    Node next;
    String name;

    Node(String name) {
        this.name = name;
    }
}

public class Reach {
    static Node keep;

    public static void main(String[] args) {
        Node a = new Node("A");
        Node b = new Node("B");
        a.next = b;
        b.next = a;
        Node c = new Node("C");
        keep = c;
        a = null;
        b = null;
        c = null;
        // HERE
    }
}
```

<details><summary>Answer</summary>

- **A and B can be collected.** They point to each other, but no root leads into their cycle (`main`'s locals are all `null`).
- **C stays.** The static field `keep`, a root, points to it.

</details>

**8.** Same `Node` class. At `// HERE`, which of X, Y and Z can be collected?

```java
public class Reach2 {
    static Node head;

    public static void main(String[] args) {
        Node x = new Node("X");
        Node y = new Node("Y");
        Node z = new Node("Z");
        x.next = y;
        z.next = x;
        head = null;
        Node w = x;
        x = null;
        y = null;
        z = null;
        // HERE
    }
}
```

<details><summary>Answer</summary>

The only root pointing to a `Node` is `w`, a local in the running `main`.

- X stays: `w` → X.
- Y stays: `w` → X → Y, through X's `next` field.
- Z can be collected: it points *at* X, but nothing points to Z.

</details>

**9.** In `Leak` (Section 6), what do `size` and `items[0..2]` hold after the three pushes and after the three pops, and how many strings can the stack object still reach at the end?

<details><summary>Answer</summary>

- **After the pushes:** `size = 3`, `items = [hello, world, bye]`.
- **After the pops:** `size` went to 2, 1, 0, and the pops returned `bye`, `world`, `hello`. But they never cleared a slot, so `items` is still `[hello, world, bye]`.

All three strings stay reachable: `stack` → the `MessageStack` → `items` → each string. The fix is to clear the slot in `pop` after reading it.

</details>

**10.** What does this print, and what do the stack and the heap hold just before the `println`?

```java
int n = 5;
int[] box = {5};
int[] other = box;
other[0] = n + 1;
n = 7;
System.out.println(n + " " + box[0] + " " + other[0]);
```

<details><summary>Answer</summary>

It prints `7 6 6`. The frame holds `n = 7` (the value itself) and two references, `box` and `other`. Both lead to **one** `int[]` of length 1 on the heap, whose element is 6.

</details>

**11.** What happens on lines 6 and 7?

```java
public class Defaults {                                          // 1
    public static void main(String[] args) {                     // 2
        Order o = new Order();                                   // 3
        Order[] orders = new Order[2];                           // 4
        orders[0] = o;                                           // 5
        System.out.println(orders[0].customer);                  // 6
        System.out.println(orders[1].customer.length());         // 7
    }                                                            // 8
}                                                                // 9
                                                                 // 10
class Order {                                                    // 11
    String customer;                                             // 12
}                                                                // 13
```

<details><summary>Answer</summary>

**Line 6 prints `null`.** `orders[0]` holds a copy of `o`'s reference. That `Order`'s `customer` field defaults to `null`, and printing `null` is safe.

**Line 7 throws `NullPointerException`,** because `orders[1]` is `null`. `new Order[2]` filled both slots with `null`, and line 5 filled only slot 0. With `java Defaults.java`, the message is `Cannot read field "customer" because "<local2>[1]" is null`. With `-g`, it says `"orders[1]"`.

</details>

**12.** A service keeps every user's profile in a `static` array and never removes one. Its heap use grows every day, and once a week it crashes with `OutOfMemoryError`. Are the old profiles reachable or garbage, why can't the collector free them, and what is one fix?

<details><summary>Answer</summary>

**They're reachable:** the static field (a root) → the array → every profile in its slots. The collector frees only what no path reaches, so it marks the profiles as alive at every collection. It can't know that nobody will use them again.

**The fix** is to remove entries that are no longer needed. For example, set a size limit and drop the entry that nobody has used for the longest time, or give entries an expiry time. Don't set the static field to `null`: that would throw away the whole cache, including profiles still in use.

</details>

**13. Exercise.** Write `class RecentSearches` for this `main`:

```java
public class Searches {
    static void show(RecentSearches r) {
        System.out.println(r.count() + " " + r.latest() + " " + r.oldest() + " refs=" + r.countReferences());
    }

    public static void main(String[] args) {
        RecentSearches recent = new RecentSearches(3);
        show(recent);

        recent.add("java");
        show(recent);

        recent.add("heap");
        recent.add(null);
        recent.add("stack");
        recent.add("gc");
        show(recent);

        System.out.println(recent.removeLatest() + " refs=" + recent.countReferences());
        show(recent);

        RecentSearches one = new RecentSearches(1);
        one.add("a");
        one.add("b");
        show(one);
        System.out.println(one.removeLatest() + " " + one.removeLatest() + " refs=" + one.countReferences());
    }
}
```

| Member | Behavior |
| --- | --- |
| `RecentSearches(int capacity)` | An empty history that holds at most `capacity` searches (at least 1) |
| `void add(String query)` | `null` is ignored. If there's room, the query becomes the newest. If full, the oldest falls off: every search moves one place toward the front, and the query becomes the newest |
| `String removeLatest()` | Removes and returns the newest, or `null` when empty, leaving no reference behind in the array |
| `String latest()` / `String oldest()` | The newest / oldest search, or `null` when empty |
| `int count()` | How many searches are stored |
| `int countReferences()` | How many array slots hold a non-null reference |

Rule: every slot from index `count()` onward holds `null`, so `refs=` must always equal the count. Predict the output before running.

<details><summary>Answer</summary>

```java run
public class Searches {
    static void show(RecentSearches r) {
        System.out.println(r.count() + " " + r.latest() + " " + r.oldest() + " refs=" + r.countReferences());
    }

    public static void main(String[] args) {
        RecentSearches recent = new RecentSearches(3);
        show(recent);

        recent.add("java");
        show(recent);

        recent.add("heap");
        recent.add(null);
        recent.add("stack");
        recent.add("gc");
        show(recent);

        System.out.println(recent.removeLatest() + " refs=" + recent.countReferences());
        show(recent);

        RecentSearches one = new RecentSearches(1);
        one.add("a");
        one.add("b");
        show(one);
        System.out.println(one.removeLatest() + " " + one.removeLatest() + " refs=" + one.countReferences());
    }
}

class RecentSearches {
    String[] queries;      // oldest first
    int size = 0;

    RecentSearches(int capacity) {
        queries = new String[capacity];
    }

    int count() {
        return size;
    }

    void add(String query) {
        if (query == null) {
            return;
        }
        if (size < queries.length) {
            queries[size] = query;
            size++;
        } else {
            for (int i = 0; i < size - 1; i++) {     // runs zero times when the capacity is 1
                queries[i] = queries[i + 1];         // overwriting slot 0 drops the oldest search's reference
            }
            queries[size - 1] = query;
        }
    }

    String removeLatest() {
        if (size <= 0) {
            return null;
        }
        String removed = queries[size - 1];
        queries[size - 1] = null;                    // no loitering reference
        size--;
        return removed;
    }

    String latest() {
        if (size <= 0) {
            return null;
        }
        return queries[size - 1];
    }

    String oldest() {
        if (size <= 0) {
            return null;
        }
        return queries[0];
    }

    int countReferences() {
        int refs = 0;
        for (String s : queries) {
            if (s != null) {
                refs++;
            }
        }
        return refs;
    }
}
```

Output:

```text
0 null null refs=0
1 java java refs=1
3 gc heap refs=3
gc refs=2
2 stack heap refs=2
1 b b refs=1
b null refs=0
```

</details>

---

## References

**Course modules**

- Playbook, Module 6.1 (Core Java foundations), syllabus topic 2: primitives vs object references in memory, the stack and the heap.
- Roadmap, Module 1 (Java fundamentals), "Coming from C": references versus C pointers, `NullPointerException`, garbage collection versus `malloc`/`free`, and why memory leaks are still possible in Java.

**Primary sources**

- [The Java Virtual Machine Specification, Java SE 25, Chapter 2](https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-2.html): §2.5 Run-Time Data Areas (stacks, heap) and §2.6 Frames (local variables, `this` in local variable 0, operand stacks).
- [The Java Language Specification, Java SE 25, Chapter 4: Types, Values, and Variables](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html): reference types and values, the null type, initial values of variables.
- [JEP 358: Helpful NullPointerExceptions](https://openjdk.org/jeps/358): the detailed messages and their `<local n>` / `<parameter n>` placeholders.
- [JEP 421: Deprecate Finalization for Removal](https://openjdk.org/jeps/421): why `finalize` is going away, and `--finalization=disabled`.
- [`java.lang.System` API, Java SE 25](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/System.html): `identityHashCode(Object)` and `gc()`.
- [The `java` command, Java SE 25](https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html): `-Xss` and its defaults per platform, `-Xmx`, `-XX:+HeapDumpOnOutOfMemoryError`, `--finalization`.
- Joshua Bloch, *Effective Java*, 3rd edition, Item 7: "Eliminate obsolete object references".
