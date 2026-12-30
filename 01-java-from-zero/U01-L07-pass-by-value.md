---
title: "Java Is Always Pass-by-Value"
summary: "Every Java call copies its arguments, and for an object the copy is the reference. Learn to tell mutating from reassigning, and why no method can swap its caller's variables."
---

# Java Is Always Pass-by-Value

*Java from Zero · Unit 1 · Lesson 7*

## The short version

- **Every Java call copies each argument's value into a brand-new parameter variable** in the called method's frame. There are no exceptions: Java has no `&` on a variable and no `ref` or `out` parameters.
- **For an object, the value that gets copied is the reference, never the object.** Think of a reference as an arrow to the object. After the call, there are two arrows in two frames, and still only one object.
- **Look at the left side of `=` inside the method.** A dot or a bracket (`p.score = …`, `a[i] = …`) goes through the arrow and changes the shared object, so the caller sees it. A bare parameter name (`p = …`) re-points only the method's own slot, so the caller sees nothing.
- **That's why no Java method can swap its caller's two variables.** It would need an arrow to a variable, and Java has only arrows to objects.
- **To hand a new value back, return it, and assign it where you make the call.** For several values, return a small record, or let one object own the data.
- **Sharing doesn't need a method call.** Any `y = x;` between reference variables creates it. `x == y` asks exactly one question: "same object?"

## Why it matters

Backend code passes orders, requests, lists and arrays into methods all day. If you misjudge what a method can change, you get one of two bugs:

- **A "fix" that silently does nothing.** The method reassigned its parameter, and the caller never sees it. A cleaned-up email never gets saved, or an array grows but the caller still has the old one.
- **Data that changes behind the caller's back.** A helper changed a shared object. A method that was only supposed to print a list also sorted it, or one request changed a cached object for every other request.

"Is Java pass-by-reference for objects?" is also a classic interview question, and the popular answer is wrong. This chapter gives you the precise answer, the picture that proves it, and the patterns that work instead.

All Java outputs in this chapter come from real runs on OpenJDK 21.0.13. The programs use nothing newer than Java 16, so JDK 25 prints the same. You can run each complete program as a single file, with `java FileName.java`.

## 1. Pass-by-value, precisely

A parameter is just a local variable of the method you call. It lives in that method's own frame. When the call starts, Java fills it with a **copy of the argument's value**. After that copy, the caller's variable and the parameter are two separate slots, with no link between them.

It's like reading a number to a friend over the phone. They write it on their own paper. If they cross it out and write another number, your paper doesn't change.

The Java Language Specification says exactly this (JLS §8.4.1): "When the method or constructor is invoked, the values of the actual argument expressions initialize newly created parameter variables, each of the declared type, before execution of the body of the method or constructor."

```java run
public class AddTip {
    static void addTip(long cents) {
        cents = cents + 500;                      // changes addTip's own slot
        System.out.println("inside: " + cents);
    }

    public static void main(String[] args) {
        long bill = 2_000;
        addTip(bill);                             // copies 2000 into addTip's slot
        System.out.println("after:  " + bill);
    }
}
```

```
inside: 2500
after:  2000
```

```mermaid
flowchart LR
    subgraph M["main's frame"]
        B["bill = 2000"]
    end
    subgraph A["addTip's frame"]
        C["cents = 2000, then 2500"]
    end
    B -- "the call copies the value once" --> C
```

*What to notice: the arrow is a one-time copy. After it, only the slot in `addTip`'s frame ever changes.*

**The two terms, defined precisely.** (The **callee** is the method being called.)

| | Pass-by-value | Pass-by-reference |
| --- | --- | --- |
| What the callee gets | A new variable holding a copy of the argument's value | Another name for the caller's variable itself |
| Does `param = …` change the caller's variable? | No | Yes |

True pass-by-reference exists in C++:

```cpp
void inc(int& x) { x++; }   // C++: x IS the caller's n under another name
int n = 5;
inc(n);                     // n is now 6
```

**C only ever passes by value, even with pointers.** Take `void inc(int *p) { (*p)++; }`, called as `inc(&n)`. The call copies a value into `p`, and that value happens to be an address. Two separate things happen:

1. **The call copies a value.** That's pass-by-value, the only kind C has.
2. **`*p` follows the copied address.** Following an address is called dereferencing. It's a separate operation, and it's the reason `n` changes.

You can see the difference by reassigning the parameter. `p = NULL;` inside `inc` changes only `inc`'s copy, and the caller's pointer is untouched. Keep this split in mind: **the call copies; a later step follows the copy.** Java works the same way.

**Under the hood.** For `addTip(bill)`, the caller pushes the *value* stored in `bill` onto its operand stack. `invokestatic` creates `addTip`'s frame and copies that value into the new frame's first local slot. The caller hands over a value, never the variable.

## 2. Passing a reference: the copy is the arrow

A variable whose type is a class never holds the object itself. It holds a **reference**, an arrow to an object on the heap. The rule from section 1 doesn't change: a call copies the variable's value. Here, that value *is* the arrow. After the call, two slots in two frames hold equal arrows, and both point at **one** object.

Picture a house and its address. You write the address on a card and give a friend a copy of the card. There are two cards now, but still one house. If your friend paints the front door red, you'll see a red door too.

```java run
public class Hits {
    static void bump(Counter c) {     // c: bump's own slot, holding a copy of main's arrow
        c.n++;                        // follows the arrow to the one Counter
    }

    public static void main(String[] args) {
        Counter hits = new Counter();
        bump(hits);
        bump(hits);
        System.out.println(hits.n);
    }
}

class Counter {
    int n;
}
```

```
2
```

<svg viewBox="0 0 680 240" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="During bump(hits), main's slot hits and bump's slot c both point to the same Counter object on the heap.">
<defs><marker id="arrA" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="#888780" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
<g font-family="sans-serif">
<rect x="40" y="16" width="260" height="210" rx="12" fill="none" stroke="#888780" stroke-dasharray="4 4"/>
<text x="56" y="40" font-size="14" fill="#888780">Stack</text>
<rect x="380" y="16" width="260" height="210" rx="12" fill="none" stroke="#888780" stroke-dasharray="4 4"/>
<text x="396" y="40" font-size="14" fill="#888780">Heap</text>
<rect x="60" y="56" width="220" height="64" rx="8" fill="#EEEDFE" stroke="#534AB7"/>
<text x="76" y="93" font-size="14" fill="#3C3489">bump frame</text>
<rect x="176" y="72" width="88" height="32" rx="4" fill="#FFFFFF" stroke="#534AB7"/>
<text x="188" y="93" font-size="12" fill="#3C3489">c</text>
<circle cx="248" cy="88" r="4" fill="#3C3489"/>
<rect x="60" y="140" width="220" height="64" rx="8" fill="#EEEDFE" stroke="#534AB7"/>
<text x="76" y="177" font-size="14" fill="#3C3489">main frame</text>
<rect x="176" y="156" width="88" height="32" rx="4" fill="#FFFFFF" stroke="#534AB7"/>
<text x="186" y="177" font-size="12" fill="#3C3489">hits</text>
<circle cx="248" cy="172" r="4" fill="#3C3489"/>
<rect x="420" y="96" width="180" height="60" rx="8" fill="#E1F5EE" stroke="#0F6E56"/>
<text x="510" y="121" font-size="14" fill="#085041" text-anchor="middle">Counter object</text>
<text x="510" y="141" font-size="12" fill="#0F6E56" text-anchor="middle">field n</text>
<line x1="252" y1="89" x2="416" y2="117" stroke="#888780" stroke-width="1.5" marker-end="url(#arrA)"/>
<line x1="252" y1="171" x2="416" y2="136" stroke="#888780" stroke-width="1.5" marker-end="url(#arrA)"/>
</g>
</svg>

*What to notice: there are two slots and two arrows, but only one object. Nothing copied the `Counter`.*

**The C bridge.** Java's `Counter hits` behaves like C's `struct counter *hits`, and Java's `c.n++` is C's `c->n++`. Java needs no separate `->`, because an object variable is always a reference.

What Java removes is `&` on a variable. In C, `struct counter **pp` can reach the caller's own pointer slot. In Java, nothing can point at a variable. So a method can reach the caller's **object**, but never the caller's **slot**.

C can also do something Java can't: copy a whole object into the callee's frame. `void bump(struct counter c) { c.n++; }` receives a private copy of the struct. Call it twice on a struct `h`, and the caller's `h.n` is still 0. A Java variable can only ever hold an arrow, so the only thing a call can copy is the arrow. If you want a copy of an object, you have to make one yourself.

**Under the hood**, from `javap -c` on `Hits`:

```text
main:  aload_1            // push the arrow stored in slot 1 (hits)
       invokestatic bump  // new frame; the arrow is copied into bump's slot 0 (c)
bump:  aload_0            // push c's arrow
       dup
       getfield n         // follow it: read the field
       iconst_1
       iadd
       putfield n         // follow it again: write the field
```

`aload` copies a reference in exactly the way `iload` copies an `int`. A reference is just another value.

## 3. Mutate vs reassign

**To mutate** an object is to change what's inside it. **To reassign** a variable is to make it point at something else. Inside a method, you can do either with a reference parameter, and they have opposite effects on the caller:

| You write | What happens | Does the caller see it? |
| --- | --- | --- |
| A dot or bracket: `p.score = 15;` `a[0] = 9;` `list.add(x);` | Follows the arrow and changes the **shared object** | Yes. The caller's arrow points to that same object |
| The bare parameter name on the left of `=`: `p = new Player(...);` `a = other;` | Replaces the arrow in **this method's own slot** | No. The caller's slot and the original object are both untouched |

```mermaid
flowchart TD
    Q["Inside the method: what is on the left of = ?"] --> D["A dot or a bracket<br/>p.score = 15 · a[0] = 9"]
    Q --> R["The bare parameter name<br/>p = new Player(...)"]
    D --> D2["Goes through the arrow:<br/>the shared object changes,<br/>and the caller sees it"]
    R --> R2["Re-points this method's slot only:<br/>the caller's variable and<br/>the object are untouched"]
```

*What to notice: one glance at the left side of `=` tells you whether the method can affect the caller.*

In terms of the house: mutating is painting the door, and everyone with the address sees it. Reassigning is crossing out the address on *your own* card and writing a different one. Nobody else's card changes.

Two more facts:

- **Arrays are objects.** An `int[]` variable holds an arrow to an array on the heap. So `a[0] = 9` goes through the arrow, exactly like `p.score = 15`.
- **Order matters.** After a reassignment, the parameter points somewhere else. Every later dot or bracket then reaches the new object instead of the caller's.

This program does all three, one after another:

```java run
public class Fill {
    static void fill(int[] a) {
        a[0] = 9;                    // through the arrow: the caller's array changes
        a = new int[] {7, 7};        // re-points fill's own slot
        a[1] = 8;                    // changes the new array, which only fill can reach
    }

    public static void main(String[] args) {
        int[] nums = {1, 2};
        fill(nums);
        System.out.println(nums[0] + " " + nums[1]);
    }
}
```

```
9 2
```

Just before `fill` returns, two arrays exist: `nums`'s array, now `{9, 2}`, and the new one, `{7, 8}`. After the return, `fill`'s frame is gone:

- **`{7, 8}` is unreachable,** because its only arrow lived in `a`'s slot. The garbage collector will reclaim it.
- **`{9, 2}` stays reachable** through `nums`, a root in `main`'s frame.

Now move `a = new int[] {7, 7};` up to be the first line of `fill`. The program prints `1 2`, because the method never touches `nums`'s array at all.

**The C bridge.** C behaves the same way with a pointer parameter. If `fill` did `a = malloc(...)`, the caller's array would be untouched. The `malloc`'d block would leak, because no pointer to it survives and nobody calls `free`. In Java, the unreachable array is simply garbage.

**Sharing doesn't need a method call.** `int[] y = x;` copies the arrow too, inside one frame. A bracket through either name then changes the one shared array:

```java run
public class Aliases {
    public static void main(String[] args) {
        int[] x = {5};
        int[] y = {5};
        int[] z = x;                 // z gets a copy of x's arrow: same array
        z[0] = 6;                    // through the arrow: x's array changes
        System.out.println((x == y) + " " + (x == z) + " " + x[0] + " " + y[0]);

        int[] p = {1, 2};
        int[] q = p;                 // q and p: one array
        q[1] = 7;                    // p's array becomes {1, 7}
        q = new int[] {0, 0};        // re-points q only
        q[0] = 9;                    // changes the new array
        System.out.println(p[0] + " " + p[1] + " " + q[0] + " " + q[1] + " " + (p == q));
    }
}
```

```
false true 6 5
1 7 9 0 false
```

`x == y` is `false`, even though both arrays started as `{5}`: they're two arrays. The JLS (§15.21.3) defines `==` on references this way: "the result of `==` is `true` if the operand values are both `null` or both refer to the same object or array; otherwise, the result is `false`." It compares identity (is it the same object?), never contents.

## 4. The swap puzzle

This is the classic interview question. In C++, `void swap(Box& x, Box& y)` can swap the caller's two variables, because those parameters *are* the caller's variables. People who believe "Java passes objects by reference" expect this Java version to do the same. What do you think it prints?

```java run
public class SwapPuzzle {
    static void swap(Box x, Box y) {
        Box tmp = x;
        x = y;
        y = tmp;
    }

    public static void main(String[] args) {
        Box a = new Box("A");   // call this object #1
        Box b = new Box("B");   // and this one #2
        swap(a, b);
        System.out.println(a.label + " " + b.label);
    }
}

class Box {
    String label;
    Box(String label) { this.label = label; }
}
```

```
A B
```

Nothing was swapped. To see why, trace it one statement at a time:

| Moment | `x` | `y` | `tmp` | `main`'s `a` | `main`'s `b` |
| --- | --- | --- | --- | --- | --- |
| On entry | #1 | #2 | not assigned | #1 | #2 |
| After `tmp = x;` | #1 | #2 | #1 | #1 | #2 |
| After `x = y;` | #2 | #2 | #1 | #1 | #2 |
| After `y = tmp;` | #2 | #1 | #1 | #1 | #2 |
| After the return | gone | gone | gone | #1 | #2 |

Look at `tmp` on entry. It holds nothing, not even `null`. Java gives local variables no default value; only fields and array elements start out as `null`, `0` or `false`. If you read `tmp` before its first assignment, the code doesn't compile: "variable tmp might not have been initialized".

Here are the stack and heap at the moment `swap` reaches its closing brace:

<svg viewBox="0 0 680 336" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="At the end of swap, swap's slots x points to Box 2, y and tmp point to Box 1. main's slots are unchanged: a points to Box 1 and b points to Box 2.">
<defs><marker id="arrB" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="#888780" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
<g font-family="sans-serif">
<rect x="40" y="16" width="290" height="306" rx="12" fill="none" stroke="#888780" stroke-dasharray="4 4"/>
<text x="56" y="40" font-size="14" fill="#888780">Stack</text>
<rect x="400" y="16" width="240" height="306" rx="12" fill="none" stroke="#888780" stroke-dasharray="4 4"/>
<text x="416" y="40" font-size="14" fill="#888780">Heap</text>
<rect x="60" y="56" width="250" height="136" rx="8" fill="#EEEDFE" stroke="#534AB7"/>
<text x="76" y="82" font-size="14" fill="#3C3489">swap frame</text>
<text x="76" y="100" font-size="12" fill="#534AB7">at the closing brace</text>
<rect x="196" y="72" width="96" height="30" rx="4" fill="#FFFFFF" stroke="#534AB7"/>
<text x="206" y="92" font-size="12" fill="#3C3489">x</text>
<circle cx="280" cy="87" r="4" fill="#3C3489"/>
<rect x="196" y="110" width="96" height="30" rx="4" fill="#FFFFFF" stroke="#534AB7"/>
<text x="206" y="130" font-size="12" fill="#3C3489">y</text>
<circle cx="280" cy="125" r="4" fill="#3C3489"/>
<rect x="196" y="148" width="96" height="30" rx="4" fill="#FFFFFF" stroke="#534AB7"/>
<text x="206" y="168" font-size="12" fill="#3C3489">tmp</text>
<circle cx="280" cy="163" r="4" fill="#3C3489"/>
<rect x="60" y="212" width="250" height="96" rx="8" fill="#EEEDFE" stroke="#534AB7"/>
<text x="76" y="238" font-size="14" fill="#3C3489">main frame</text>
<text x="76" y="256" font-size="12" fill="#534AB7">never touched</text>
<rect x="196" y="222" width="96" height="30" rx="4" fill="#FFFFFF" stroke="#534AB7"/>
<text x="206" y="242" font-size="12" fill="#3C3489">a</text>
<circle cx="280" cy="237" r="4" fill="#3C3489"/>
<rect x="196" y="266" width="96" height="30" rx="4" fill="#FFFFFF" stroke="#534AB7"/>
<text x="206" y="286" font-size="12" fill="#3C3489">b</text>
<circle cx="280" cy="281" r="4" fill="#3C3489"/>
<rect x="440" y="86" width="170" height="56" rx="8" fill="#E1F5EE" stroke="#0F6E56"/>
<text x="525" y="110" font-size="14" fill="#085041" text-anchor="middle">Box #1</text>
<text x="525" y="129" font-size="12" fill="#0F6E56" text-anchor="middle">label "A"</text>
<rect x="440" y="216" width="170" height="56" rx="8" fill="#E1F5EE" stroke="#0F6E56"/>
<text x="525" y="240" font-size="14" fill="#085041" text-anchor="middle">Box #2</text>
<text x="525" y="259" font-size="12" fill="#0F6E56" text-anchor="middle">label "B"</text>
<line x1="285" y1="88" x2="436" y2="232" stroke="#888780" stroke-width="1.5" marker-end="url(#arrB)"/>
<line x1="285" y1="125" x2="436" y2="100" stroke="#888780" stroke-width="1.5" marker-end="url(#arrB)"/>
<line x1="285" y1="163" x2="436" y2="116" stroke="#888780" stroke-width="1.5" marker-end="url(#arrB)"/>
<line x1="285" y1="237" x2="436" y2="132" stroke="#888780" stroke-width="1.5" marker-end="url(#arrB)"/>
<line x1="285" y1="281" x2="436" y2="256" stroke="#888780" stroke-width="1.5" marker-end="url(#arrB)"/>
</g>
</svg>

*What to notice: the swap really happened, but only between `swap`'s own slots. `main`'s `a` and `b` point exactly where they always did. Both objects are unchanged, because no line in `swap` has a dot or bracket on the left of `=`. When `swap` returns, its frame is popped, and the swap goes with it.*

**Why no Java method can swap the caller's variables.** To change `main`'s `a`, a method would need an arrow to the *variable* `a`. That means the slot itself, not the object it points to.

- C can build that arrow, with `&a` and a pointer-to-pointer parameter (see "Going deeper").
- C++ can do it with `Box*& x`.
- Java has neither. Every Java arrow points at an object on the heap, never at a slot in a frame.

**What works instead:**

1. **Swap the contents through the arrows.** This changes the two objects instead of swapping the variables:

   ```java
   static void swapLabels(Box x, Box y) {
       String t = x.label;
       x.label = y.label;     // dot: changes object #1
       y.label = t;           // dot: changes object #2
   }
   ```

   Say you run `Box keep = a; swapLabels(a, b);`. Then `a.label + " " + b.label + " " + keep.label + " " + (keep == a)` prints `B A B true`. No arrow moved. `a` still points to #1, which now holds `"B"`, and every other arrow to #1, such as `keep`, sees the change.
2. **Swap slots inside an object the caller can see.** An array is an object, so a method that does `arr[i] = arr[j]` changes the array's own slots. The caller reads them through its own arrow to that same array. The JDK's `Collections.swap(list, i, j)` works this way, and so do the swaps inside sorting algorithms.
3. **Do it in the method that owns the variables:** `Box t = a; a = b; b = t;`.

## Worked examples

### Every rule in one program

**Faded version.** It compiles, but four steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
// PassByValueDemo.java — run with:  java PassByValueDemo.java
public class PassByValueDemo {

    static void bonusOnCopy(int s) {                 // s: this method's own slot, holding a copy of the int
        s = s + 5;                                   // changes that slot only; the caller's variable is untouched
    }

    static int withBonus(int s) {                    // the way out for a primitive: RETURN the new value
        // TODO 1: return the score plus 5.
        return s;   // replace this line
    }

    static void bonusOnPlayer(Player p) {            // p: a copy of the caller's reference (same arrow, same object)
        // TODO 2: add 5 to the caller's player, through the arrow.
    }

    static void replaceWithGhost(Player p) {
        p = new Player("Ghost", 0);                  // bare name on the left: re-points this method's slot only
        p.score = 99;                                // changes the Ghost, which only this method can reach
    }                                                // frame popped: the Ghost is now unreachable (garbage)

    static void swapPlayers(Player x, Player y) {    // x and y: copies of the caller's two references
        Player t = x;
        x = y;                                       // re-points swapPlayers' slots...
        y = t;                                       // ...so the caller's variables never move
    }

    static void swapSlots(Player[] arr, int i, int j) {  // arr: a copy of the arrow to ONE array on the heap
        // TODO 3: exchange the two slots of the caller's array.
    }

    static String show(Player p) {
        return p.name + "=" + p.score;
    }

    public static void main(String[] args) {
        int score = 10;
        bonusOnCopy(score);                                       // copies 10 into bonusOnCopy's slot
        System.out.println("1 score: " + score);

        // TODO 4: this call drops the result. Store it in main's own variable.
        withBonus(score);   // replace this line
        System.out.println("2 score: " + score);

        Player ana = new Player("Ana", 10);
        Player ben = new Player("Ben", 20);

        bonusOnPlayer(ana);                                       // copies the arrow; the method changes the object
        System.out.println("3 " + show(ana));

        replaceWithGhost(ana);                                    // the method re-points its own copy only
        System.out.println("4 " + show(ana));

        swapPlayers(ana, ben);                                    // swaps the method's copies, not main's variables
        System.out.println("5 " + show(ana) + " " + show(ben));

        Player[] team = { ana, ben };                             // an array object holding two references
        swapSlots(team, 0, 1);                                    // the swap happens inside the shared array
        System.out.println("6 " + show(team[0]) + " " + show(team[1]));
        System.out.println("7 " + show(ana));                     // main's own variable ana never moved
    }
}

class Player {                                       // a plain class: two fields and one constructor
    String name;
    int score;

    Player(String name, int score) {
        this.name = name;
        this.score = score;
    }
}
```

Expected output:

```text
1 score: 10
2 score: 15
3 Ana=15
4 Ana=15
5 Ana=15 Ben=20
6 Ben=20 Ana=15
7 Ana=15
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
// PassByValueDemo.java — run with:  java PassByValueDemo.java
public class PassByValueDemo {

    static void bonusOnCopy(int s) {                 // s: this method's own slot, holding a copy of the int
        s = s + 5;                                   // changes that slot only; the caller's variable is untouched
    }

    static int withBonus(int s) {                    // the way out for a primitive: RETURN the new value
        return s + 5;
    }

    static void bonusOnPlayer(Player p) {            // p: a copy of the caller's reference (same arrow, same object)
        p.score = p.score + 5;                       // dot on the left: goes through the arrow, the shared Player changes
    }

    static void replaceWithGhost(Player p) {
        p = new Player("Ghost", 0);                  // bare name on the left: re-points this method's slot only
        p.score = 99;                                // changes the Ghost, which only this method can reach
    }                                                // frame popped: the Ghost is now unreachable (garbage)

    static void swapPlayers(Player x, Player y) {    // x and y: copies of the caller's two references
        Player t = x;
        x = y;                                       // re-points swapPlayers' slots...
        y = t;                                       // ...so the caller's variables never move
    }

    static void swapSlots(Player[] arr, int i, int j) {  // arr: a copy of the arrow to ONE array on the heap
        Player t = arr[i];
        arr[i] = arr[j];                             // brackets go through the arrow: the array's own slots change,
        arr[j] = t;                                  // and the caller points at that same array
    }

    static String show(Player p) {
        return p.name + "=" + p.score;
    }

    public static void main(String[] args) {
        int score = 10;
        bonusOnCopy(score);                                       // copies 10 into bonusOnCopy's slot
        System.out.println("1 score: " + score);

        score = withBonus(score);                                 // the caller stores the returned value in its own variable
        System.out.println("2 score: " + score);

        Player ana = new Player("Ana", 10);
        Player ben = new Player("Ben", 20);

        bonusOnPlayer(ana);                                       // copies the arrow; the method changes the object
        System.out.println("3 " + show(ana));

        replaceWithGhost(ana);                                    // the method re-points its own copy only
        System.out.println("4 " + show(ana));

        swapPlayers(ana, ben);                                    // swaps the method's copies, not main's variables
        System.out.println("5 " + show(ana) + " " + show(ben));

        Player[] team = { ana, ben };                             // an array object holding two references
        swapSlots(team, 0, 1);                                    // the swap happens inside the shared array
        System.out.println("6 " + show(team[0]) + " " + show(team[1]));
        System.out.println("7 " + show(ana));                     // main's own variable ana never moved
    }
}

class Player {                                       // a plain class: two fields and one constructor
    String name;
    int score;

    Player(String name, int score) {
        this.name = name;
        this.score = score;
    }
}
```

```
1 score: 10
2 score: 15
3 Ana=15
4 Ana=15
5 Ana=15 Ben=20
6 Ben=20 Ana=15
7 Ana=15
```

Here's what each line shows:

- **Lines 1-2:** plain pass-by-value, and the usual fix. Return the value and assign it in the caller.
- **Lines 3-4:** mutate vs reassign. The dot changed Ana. Re-pointing `p` to the Ghost did nothing that the caller can see.
- **Line 5:** the swap puzzle.
- **Lines 6-7:** a swap inside a shared array, while `main`'s own variable `ana` still points at Ana.

</details>

### Thermostats: a no-op, a content swap and a returned value

**Faded version.** It compiles, but four steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
// RoomControl.java — run with:  java RoomControl.java
public class RoomControl {

    static void raise(Thermostat t, int by) {
        // TODO 1: raise the caller's thermostat by `by` degrees.
    }

    static void resetToDefault(Thermostat t) {
        t = new Thermostat("reset", 20);        // bare name: a silent no-op for the caller
    }

    static int clamp(int degrees) {             // caps a temperature at 26
        // TODO 2: return at most 26.
        return degrees;   // replace this line
    }

    static void swapTargets(Thermostat x, Thermostat y) {
        // TODO 3: exchange the two targets. Each name stays with its thermostat.
    }

    public static void main(String[] args) {
        Thermostat hall = new Thermostat("hall", 19);
        Thermostat office = new Thermostat("office", 23);
        Thermostat alias = hall;                // a second arrow to the hall thermostat

        raise(hall, 2);                         // hall: 21
        resetToDefault(office);                 // office: still 23
        swapTargets(hall, office);              // hall: 23, office: 21

        int wanted = 30;
        // TODO 4: this call drops the result. Keep it.
        clamp(wanted);   // replace this line

        System.out.println(hall.name + "=" + hall.target + " " + office.name + "=" + office.target);
        System.out.println("alias=" + alias.target + " wanted=" + wanted);
    }
}

class Thermostat {
    String name;
    int target;

    Thermostat(String name, int target) {
        this.name = name;
        this.target = target;
    }
}
```

Expected output:

```text
hall=23 office=21
alias=23 wanted=26
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
// RoomControl.java — run with:  java RoomControl.java
public class RoomControl {

    static void raise(Thermostat t, int by) {
        t.target = t.target + by;               // dot: changes the caller's thermostat
    }

    static void resetToDefault(Thermostat t) {
        t = new Thermostat("reset", 20);        // bare name: a silent no-op for the caller
    }

    static int clamp(int degrees) {             // caps a temperature at 26
        if (degrees > 26) {
            return 26;
        }
        return degrees;
    }

    static void swapTargets(Thermostat x, Thermostat y) {
        int t = x.target;                       // exchange the contents through the two arrows;
        x.target = y.target;                    // each name stays with its thermostat
        y.target = t;
    }

    public static void main(String[] args) {
        Thermostat hall = new Thermostat("hall", 19);
        Thermostat office = new Thermostat("office", 23);
        Thermostat alias = hall;                // a second arrow to the hall thermostat

        raise(hall, 2);                         // hall: 21
        resetToDefault(office);                 // office: still 23
        swapTargets(hall, office);              // hall: 23, office: 21

        int wanted = 30;
        wanted = clamp(wanted);                 // a primitive comes back only through the return value

        System.out.println(hall.name + "=" + hall.target + " " + office.name + "=" + office.target);
        System.out.println("alias=" + alias.target + " wanted=" + wanted);
    }
}

class Thermostat {
    String name;
    int target;

    Thermostat(String name, int target) {
        this.name = name;
        this.target = target;
    }
}
```

```
hall=23 office=21
alias=23 wanted=26
```

</details>

### Debugging a grown array that never arrives

A sensor sends readings one at a time. The program stores them in an array, and it's supposed to double the array when it's full:

```java
public class SensorLog {

    // Makes room for one more reading: doubles the array when it's full.
    static void ensureRoom(int[] values, int count) {
        if (count == values.length) {
            int[] bigger = new int[values.length * 2];
            for (int i = 0; i < count; i++) {
                bigger[i] = values[i];
            }
            values = bigger;
        }
    }

    public static void main(String[] args) {
        int[] values = new int[2];
        int count = 0;
        int[] incoming = {21, 22, 23, 24, 25};
        for (int reading : incoming) {
            ensureRoom(values, count);
            values[count] = reading;
            count++;
        }
        System.out.println(count + " readings, last = " + values[count - 1]);
    }
}
```

```
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 2 out of bounds for length 2
	at SensorLog.main(SensorLog.java:20)
```

**What went wrong.** Line 10, `values = bigger;`, re-points only `ensureRoom`'s parameter. `main`'s `values` still points at the length-2 array. So line 20, `values[count] = reading;`, fails on the third reading. Each doubled array becomes garbage the moment `ensureRoom` returns.

**Why it's hard to find.** The stack trace has a single frame, `main` at line 20. It never mentions `ensureRoom`, even though the cause is there. The trace points at where the damage showed up, not at where it was done, and the culprit had already returned. So the trace alone can't lead you to line 10. You need a correct picture of references.

**The fix.** Return the array, and let the caller re-point its own variable:

**Faded version.** It compiles, but two steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
public class SensorLogFixed {

    // Returns an array with room for one more reading: the same array, or a doubled copy.
    static int[] ensureRoom(int[] values, int count) {
        if (count == values.length) {
            int[] bigger = new int[values.length * 2];
            for (int i = 0; i < count; i++) {
                bigger[i] = values[i];
            }
            // TODO 1: hand the new array back to the caller.
            return values;   // replace this line
        }
        return values;                            // still room: the same array
    }

    public static void main(String[] args) {
        int[] values = new int[2];
        int count = 0;
        int[] incoming = {21, 22, 23, 24, 25};
        for (int reading : incoming) {
            // TODO 2: re-point main's own variable to the returned array.
            ensureRoom(values, count);   // replace this line
            values[count] = reading;
            count++;
        }
        System.out.println(count + " readings, last = " + values[count - 1] + ", capacity = " + values.length);
    }
}
```

Expected output:

```text
5 readings, last = 25, capacity = 8
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
public class SensorLogFixed {

    // Returns an array with room for one more reading: the same array, or a doubled copy.
    static int[] ensureRoom(int[] values, int count) {
        if (count == values.length) {
            int[] bigger = new int[values.length * 2];
            for (int i = 0; i < count; i++) {
                bigger[i] = values[i];
            }
            return bigger;                        // hand the new array back to the caller
        }
        return values;                            // still room: the same array
    }

    public static void main(String[] args) {
        int[] values = new int[2];
        int count = 0;
        int[] incoming = {21, 22, 23, 24, 25};
        for (int reading : incoming) {
            values = ensureRoom(values, count);   // the caller re-points its OWN variable
            values[count] = reading;
            count++;
        }
        System.out.println(count + " readings, last = " + values[count - 1] + ", capacity = " + values.length);
    }
}
```

```
5 readings, last = 25, capacity = 8
```

Why return `bigger` directly, instead of writing `values = bigger;` and then returning `values`? It's clearer, and it never reassigns a parameter. That also lets you declare the parameters `final`.

If you know C, this is the `realloc` pattern: `p = realloc(p, n);`. `realloc` may move the block, and it returns the new address, so ignoring its result is the same bug. In C, though, using the old pointer afterwards is undefined behavior instead of a clean exception.

</details>

## Common pitfalls

**"Objects are passed by reference."**

- *Symptom:* you expect a method that reassigns its parameter, or a `swap`, to change the caller's variables.
- *Cause:* mixing up "the method can change the object" with "the method has the caller's variable".
- *Fix:* use the precise version: Java passes everything by value, and for objects the value is a reference. Some people call this "call by sharing", a term from Barbara Liskov's CLU language.

**Reassigning a parameter is a silent no-op** (it does nothing for the caller)

- *Symptom:* a method "fixes" its argument, yet the caller still has the old value. It compiles and gives no warning:

```java
static void normalize(String email) {
    email = email.trim().toLowerCase();   // re-points normalize's own slot only
}
// caller: normalize(form.email); save(form.email);  → " Ana@X.com" is saved as typed
```

- *Cause:* a bare parameter name on the left of `=`.
- *Fix:* return the new value and assign it where you make the call (`form.email = normalize(form.email);`). Or mutate through the arrow, when the type allows it (`list.clear()` instead of `list = new ArrayList<>()`).

Some teams make parameter reassignment fail the build. They declare parameters `final`, or use a check such as IntelliJ's "Assignment to method parameter" inspection.

**Calling C's `inc(&n)` pass-by-reference**

- *Symptom:* you conclude that Java must pass objects by reference, because "C passes addresses and the callee changes the data".
- *Cause:* treating the call and the dereference as one step.
- *Fix:* separate the two. The call copies a value (the address). `*p` is a later step that follows it. The real difference is that C can take the address of a *variable* with `&`, and Java can't.

**Forgetting that `y = x;` shares**

- *Symptom:* after `int[] z = x; z[0] = 6;`, you expect `x[0]` to be unchanged.
- *Cause:* thinking that only method calls create sharing.
- *Fix:* remember that any assignment between reference variables copies the arrow. A dot or bracket through either name changes the one object.

**Reading `==` as a comparison of contents or of identity hashes**

- *Symptom:* you expect two separately created `{5}` arrays to be `==`, or you explain `==` through `System.identityHashCode`.
- *Cause:* confusing "the same object" with "equal contents", or with a label.
- *Fix:* `==` asks only "same object?" The identity hash is a separate number, and two objects can share one (see "Going deeper").

**Thinking an unassigned local holds `null`**

- *Symptom:* your trace says "`tmp`: null" on entry.
- *Cause:* carrying over the rule for fields.
- *Fix:* locals have no value until their first assignment, and javac rejects any read before it ("variable tmp might not have been initialized"). Only fields and array elements get default values.

**Drawing a reference to a variable**

- *Symptom:* you sketch `y → x → array` after `int[] y = x;`.
- *Cause:* you're picturing a C double pointer.
- *Fix:* `y` gets a copy of `x`'s arrow and points straight at the array. A Java reference only ever points to an object.

**Changing an argument by surprise**

- *Symptom:* the caller's data changes after a call to a method that was only supposed to read it:

```java
static void printSorted(int[] scores) {
    Arrays.sort(scores);                  // sorts the CALLER's array through the arrow
    System.out.println(Arrays.toString(scores));
}
```

- *Cause:* the method mutated through a shared arrow. On a server, the dangerous version is a shared object, such as a cached price list or a config object, that one request changes for every other request.
- *Fix:* a method should change its arguments only when its name says so (`sortInPlace`, `addTo…`). Otherwise, it should work on a copy (see the next lesson on defensive copies).

**Expecting a String parameter to change**

- *Symptom:* `s = s + "!"` inside a method has no effect on the caller.
- *Cause:* `String` and the wrapper types such as `Integer` have no methods that change the object. So the only thing a method can do is reassign, and that never reaches the caller.
- *Fix:* return the new string and assign it.

**Ignoring a returned replacement**

- *Symptom:* the `SensorLog` bug comes back after the fix.
- *Cause:* a caller writes `ensureRoom(values, count);` and drops the result. Plain `javac` doesn't warn.
- *Fix:* check every place that calls the method, or have a tool flag ignored results (Error Prone's `@CheckReturnValue`). Another design keeps the array and the count inside one object, whose method updates its own field.

**Senior notes**

- **Passing a big object is cheap.** A million-element array costs one reference copy, 4 or 8 bytes, because Java never copies an object behind your back. (C copies a struct passed by value, which is why C code passes `const struct big *`.)
- **Shared, changeable objects are dangerous across threads.** Two threads that hold arrows to the same mutable object are the root of data races, bugs where the result depends on which thread gets there first. Immutable objects are the main defense, because nothing can change them through any arrow.

## Going deeper

### What a reference actually holds

**In the language, a reference has no number you can see.** The JLS (§4.3.1) says "the reference values (often just references) are pointers to these objects, and a special null reference, which refers to no object". The JVM specification (JVMS §2.4) leaves the representation open: it "does not mandate a concrete value encoding `null`".

Your code can do only a few things with a reference:

- copy it, or set a variable to `null`;
- compare it with `==` or `!=`;
- follow it with `.` or `[]`;
- check or change the type it's treated as, with `instanceof` or a cast to a related type.

Turning it into a number isn't on the list. `int addr = p;` doesn't compile, with or without a cast.

**Inside HotSpot, the JVM in the standard JDK, a reference is an address.** It's a direct pointer to the object's header, and `null` is 0. (This describes the default setup. Some collectors, such as ZGC, store extra bits in their references.)

On a 64-bit JVM with a heap under 32 GB, HotSpot compresses the references in fields and array slots to 32 bits. Here's the trick:

- Every object starts at a multiple of 8 bytes. So the JVM can store the address divided by 8 (relative to a base, often 0).
- When it follows the arrow, it multiplies by 8 again.
- 32 bits can hold 2³² different numbers, and 2³² × 8 bytes = 32 GB. That's where the limit comes from.

While code runs, locals and CPU registers hold the full 64-bit address. You can check the setting with `java -XX:+PrintFlagsFinal -version`:

```text
default heap:  UseCompressedOops = true    ObjectAlignmentInBytes = 8
-Xmx40g:       UseCompressedOops = false
```

**Why Java hides the number: the garbage collector moves objects.** Most HotSpot collectors, including the default G1, copy live objects to new addresses to pack the heap together. Then they rewrite every reference to them, in every frame slot, field and array. That works only because the JVM knows exactly which slots hold references.

Suppose you could copy a reference into an `int`. The collector wouldn't know about it, and after the next collection it would point at garbage. That's a dangling pointer, the C bug Java was designed to rule out.

Three things follow:

- The bits inside a variable can change while it still refers to the same object. `==` keeps working, because the collector updates every copy.
- The identity hash can't be the address, because the address changes. The JVM makes up a number the first time you call `hashCode()` (when the class doesn't override it) or `System.identityHashCode`. It keeps that number in the object's header.
- Because the number is made up, two live objects can share one. This program keeps creating arrays until two of them do:

```java
import java.util.HashMap;
import java.util.Map;

public class SameHash {
    public static void main(String[] args) {
        Map<Integer, int[]> seen = new HashMap<>();      // keeps every array alive, keyed by its identity hash
        for (int made = 1; ; made++) {
            int[] arr = new int[1];
            int[] earlier = seen.put(System.identityHashCode(arr), arr);
            if (earlier != null) {                       // two different live arrays, same identity hash
                System.out.println("after " + made + " arrays:");
                System.out.println("hashes equal: " + (System.identityHashCode(earlier) == System.identityHashCode(arr)));
                System.out.println("earlier == arr: " + (earlier == arr));
                return;
            }
        }
    }
}
```

```
after 103931 arrays:
hashes equal: true
earlier == arr: false
```

The exact count depends on the JVM version and settings. The lesson doesn't: equal identity hashes never prove "same object".

### Double pointers in C, step by step

You can skip this part if you don't use C. Think of memory as a row of numbered lockers. Each locker has a number (its address) and something inside (its value). A variable is a locker with a name.

- `&n` asks "what's `n`'s locker number?" It opens nothing.
- `*p` says "read the number inside `p`, then go to that locker". That's one walk.
- A **pointer** is a locker that holds another locker's number.
- A **double pointer** is a locker that holds the number of a pointer's locker:

```c
int n = 5;        // locker 100 holds 5
int *p = &n;      // locker 200 holds 100, n's locker number
int **pp = &p;    // locker 300 holds 200, p's locker number
```

```mermaid
flowchart LR
    PP["pp · locker 300<br/>holds 200"] --> P["p · locker 200<br/>holds 100"] --> N["n · locker 100<br/>holds 5"]
```

*What to notice: each `*` in an expression is one walk along an arrow.*

- *`pp` is locker 300.*
- *`*pp` lands on locker 200, so it names the same locker as `p`. `*pp = &m;` would make `p` point somewhere else.*
- *`**pp` lands on `n`. So `**pp = 9;` sets `n` to 9.*

You read a declaration the same way, from right to left. `struct box **x` means "`x` is a pointer to a pointer to a `struct box`", or "two walks from `x` reach a box".

That's how C swaps a caller's two pointer variables:

```c
#include <stdio.h>
#include <stdlib.h>

struct box { char label; };

void swap1(struct box *x, struct box *y) {   /* Java's version, written in C */
    struct box *t = x;
    x = y;                                   /* re-points swap1's own copies only */
    y = t;
}

void swap(struct box **x, struct box **y) {  /* x holds the locker number OF main's a */
    struct box *t = *x;                      /* one walk: read main's a */
    *x = *y;                                 /* one walk: WRITE into main's a */
    *y = t;                                  /* one walk: write into main's b */
}

int main(void) {
    struct box *a = malloc(sizeof *a);       /* #1, like Java's new */
    struct box *b = malloc(sizeof *b);       /* #2 */
    a->label = 'A';
    b->label = 'B';

    swap1(a, b);
    printf("after swap1(a, b):   %c %c\n", a->label, b->label);
    swap(&a, &b);
    printf("after swap(&a, &b):  %c %c\n", a->label, b->label);

    free(a);
    free(b);
    return 0;
}
```

```
after swap1(a, b):   A B
after swap(&a, &b):  B A
```

The call `swap(&a, &b)` is still pass-by-value: it copies two addresses. It works because those addresses belong to *variables*, so `*x = …` writes into `main`'s slot. The boxes never move, and their labels never change. Only the numbers inside `main`'s two pointer variables change.

Java's `Box x` is C's `struct box *x`: one level of arrow, and no way to add a second.

### Handing back more than one value

A method can't reach its caller's variables, so it hands results back through its return value. For several results, return a **record**: a short, immutable class whose fields and accessor methods Java writes for you. (Records became a standard feature in Java 16, JEP 395.)

```java run
public class TwoResults {
    record MinMax(int min, int max) {}

    static MinMax minMax(int[] a) {
        int lo = a[0], hi = a[0];
        for (int v : a) {
            if (v < lo) lo = v;
            if (v > hi) hi = v;
        }
        return new MinMax(lo, hi);       // one return value carrying two results
    }

    public static void main(String[] args) {
        MinMax r = minMax(new int[] {4, -2, 9});
        System.out.println(r.min() + " " + r.max());
        System.out.println(r);
    }
}
```

```
-2 9
MinMax[min=-2, max=9]
```

Two other patterns are common:

- **Let one object own the data and update it through its own methods.** This is the most object-oriented way. A proper `SensorLog` class would keep its array and count as fields, and `log.add(reading)` would replace its own array internally. That's exactly what `ArrayList` does.
- **Pass in an object for the method to fill.** This is the C style. It works, but a returned record is usually clearer.

## Things to remember

These are the points worth knowing by heart. Each heading below is a question to yourself. Say or write
down what you remember about it, then open it and compare.

A ★ marks what suits a **memory palace**: you picture each item at a spot along a route you know well,
such as the rooms of your home. It works best for lists, numbers, ordered steps and names. The
[index page](/synapse/from-bytes-to-backends/index) has a simple plan for coming back to these lists.

<details>
<summary><strong>Definitions:</strong> pass-by-value, pass-by-reference, mutate, reassign, compressed reference</summary>

- **Pass-by-value:** the method gets a new variable that holds a copy of the argument's value.
- **Pass-by-reference:** the method gets another name for the caller's own variable. Java doesn't have it.
- **Mutate:** change the object at the end of the arrow (`p.score = 15`, `a[0] = 9`).
- **Reassign:** point a variable at something else (`p = new Player()`).
- ★ **Compressed reference:** a 32-bit reference, used on 64-bit JVMs with heaps under 32 GB.

</details>

<details>
<summary><strong>Rules:</strong> what a call copies, the left side of <code>=</code>, order, sharing, giving values back, identity</summary>

- Java always passes by value. For an object, the value it copies is the reference, never the object.
- ★ Look at the left side of `=`. A dot or bracket reaches the shared object, and the caller sees the change. A bare parameter name changes only the method's own slot.
- Order matters. After a reassignment, every later dot or bracket reaches the new object.
- `y = x` between reference variables creates sharing without any method call.
- To give a new value back, return it, and assign it where you make the call.
- To give back several values, return a small record, or let one object own the data.
- Equal identity hash codes never prove "same object". Only `==` does.

</details>

<details>
<summary><strong>★ Prove it: no Java method can swap its caller's two variables:</strong> the argument in three steps</summary>

- To change the caller's variable, a method would need an arrow to that variable.
- Java has only arrows to objects on the heap, never to a slot in a frame.
- So assignments inside the method change only the method's own slots, and those disappear when it returns.

</details>

<details>
<summary><strong>★ What works instead of a swap method:</strong> three ways</summary>

1. Swap the contents through the arrows
2. Swap two slots of an array or list that the caller can see
3. Swap in the method that owns the variables

</details>

<details>
<summary><strong>The interview answer in one line:</strong> "Does Java pass objects by reference?"</summary>

- No. Java passes references by value, and a failed swap proves it.

</details>

## Check yourself

**1.** Could any method declared as `static void inc(int x)` make its caller's `n` (which holds 5) become 6?

<details><summary>Answer</summary>

No. `x` is a separate slot in `inc`'s frame, filled with a copy of 5. Java has no way to pass the variable `n` itself.

</details>

**2.** In C, `void inc(int *p) { (*p)++; }` is called as `inc(&n);`. Is that pass-by-value or pass-by-reference, and what is copied into `p`?

<details><summary>Answer</summary>

It's pass-by-value. The call copies `n`'s address into `p`. `(*p)++` changes `n` because it follows that copied address, which is a separate step from the call. If `inc` did `p = NULL;`, that would not affect the caller.

</details>

**3.** What does this print?

```c
void reset(int *p) {
    int zero = 0;
    p = &zero;
}

int main(void) {
    int n = 5;
    int *ptr = &n;
    reset(ptr);
    printf("%d %s\n", n, ptr == &n ? "ptr still -> n" : "ptr moved");
}
```

<details><summary>Answer</summary>

It prints `5 ptr still -> n`. `reset` re-points its own copy of the pointer and never follows it.

</details>

**4.** In the `Fill` program, what does `fill(nums)` print? How many arrays exist just before `fill` returns, and which can still be reached afterwards? Is `a == nums` true on entry to `fill`?

<details><summary>Answer</summary>

It prints `9 2`.

- **On entry,** `a == nums` is `true`: two arrows to the same array.
- **Just before the return,** two arrays exist: `nums`'s array, now `{9, 2}`, and the new `{7, 8}`.
- **Afterwards,** you can still reach `{9, 2}` from `nums` in `main`'s frame. You can't reach `{7, 8}`, because its only arrow was in `fill`'s slot.

</details>

**5.** Move `a = new int[] {7, 7};` to be the first line of `fill`. What does `main` print?

<details><summary>Answer</summary>

It prints `1 2`. `fill` re-points `a` before any bracket goes through it, so it never touches `nums`'s array.

</details>

**6.** Suppose that in some run, `System.identityHashCode(x) == System.identityHashCode(y)` prints `true`, where `x` and `y` were created by two separate `{5}` array literals. Is `x == y` true in that run?

<details><summary>Answer</summary>

No. Two array creations make two objects, so `x == y` is `false` in every run. If the identity hashes are equal, two objects happen to carry the same label. `==` never looks at labels.

</details>

**7.** In the `swap` trace, what does `tmp` hold on entry to `swap`, and what does `main` print afterwards?

<details><summary>Answer</summary>

`tmp` holds nothing yet. Locals have no default value, and reading it before `tmp = x;` wouldn't compile. `main` prints `A B`, because only `swap`'s slots traded objects.

</details>

**8.** What does this print?

```java
static void advance(Node head) {
    head = head.next;
}

static void bumpFirst(Node head) {
    head.val += 10;
}

public static void main(String[] args) {
    Node list = new Node(1);
    list.next = new Node(2);
    advance(list);
    bumpFirst(list);
    System.out.println(list.val + " " + list.next.val);
}

static class Node {
    int val;
    Node next;
    Node(int v) { val = v; }
}
```

<details><summary>Answer</summary>

It prints `11 2`. `advance` re-points only its own `head`, so `main`'s `list` still points at the first node. `bumpFirst` then changes that node through the arrow.

</details>

**9.** What does this print?

```java
static void reset(int[] a) {
    a = new int[a.length];
}

static void zeroFirst(int[] a) {
    a[0] = 0;
}

static int[] doubled(int[] a) {
    int[] r = new int[a.length];
    for (int i = 0; i < a.length; i++) {
        r[i] = a[i] * 2;
    }
    return r;
}

public static void main(String[] args) {
    int[] x = {3, 4};
    int[] y = x;
    reset(x);
    zeroFirst(y);
    x = doubled(x);
    System.out.println(x[0] + " " + x[1] + " | " + y[0] + " " + y[1]);
}
```

<details><summary>Answer</summary>

It prints `0 8 | 0 4`. Call the first array A:

1. `reset` re-points only its own slot, so A stays `{3, 4}`.
2. `zeroFirst(y)` receives an arrow to A and makes it `{0, 4}`. (The arrow doesn't go through `x`: `y` points straight at A.)
3. `doubled(x)` reads A and returns a new array `{0, 8}`, which `main` stores in `x`.

At the end, `x` points to the new array and `y` to A, so `x == y` is `false`.

</details>

**10.** Someone says, "Java passes primitives by value and objects by reference." What's wrong with that, and what short program proves it?

<details><summary>Answer</summary>

Java never passes objects at all. It passes everything by value, and for an object, the value is a reference. So the method can change the object through its copy, but it can never make the caller's variable point somewhere else. A swap proves it:

```java run
public class SwapProof {
    static void swap(Box a, Box b) {
        Box t = a;
        a = b;
        b = t;
    }

    public static void main(String[] args) {
        Box x = new Box("A"), y = new Box("B");
        swap(x, y);
        System.out.println(x.label + " " + y.label);   // real pass-by-reference would print B A
    }
}

class Box {
    String label;

    Box(String label) {
        this.label = label;
    }
}
```

```text
A B
```

Why use a class like `Box`, which you can change? It rules out the objection "it's only because Strings are immutable".

</details>

**11.** Given `int n = 5; int *p = &n; int **pp = &p;`, the line `**pp = 9;` runs. What is `n`, and which variable does `*pp` name? In `swap(struct box **x, struct box **y)`, called as `swap(&a, &b)`, which expression names `main`'s variable `a`? And which C parameter type behaves like Java's `Box x`?

<details><summary>Answer</summary>

- `n` is 9.
- `*pp` names `p`.
- Inside `swap`, `*x` names `main`'s `a`. (`x` is `swap`'s own slot, and `**x` is the box.)
- Java's `Box x` behaves like `struct box *x`.

</details>

**12.** Without running the buggy `SensorLog`, predict its exact console output, name the line that causes it, and describe the fix.

<details><summary>Answer</summary>

```text
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 2 out of bounds for length 2
	at SensorLog.main(SensorLog.java:20)
```

**The cause** is line 10, `values = bigger;`, which re-points only `ensureRoom`'s parameter.

**The fix** has two halves. `ensureRoom` returns the array (`bigger` when it doubles, `values` otherwise), and the caller writes `values = ensureRoom(values, count);`. The fixed program prints `5 readings, last = 25, capacity = 8`.

</details>

## References

- Course sources: Playbook module 6.1, topic 2 (primitives vs references; why Java is always pass-by-value); Roadmap module M1 ("Coming from C").
- [JLS §8.4.1, Formal Parameters](https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.1): parameters are new variables initialized from the argument values.
- [JLS §4.3.1, Objects](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.3.1): reference values as pointers to objects, and `null`.
- [JLS §15.21.3, Reference Equality Operators == and !=](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.21.3): `==` is true only for the same object or array, or both `null`.
- [JVMS §2.4, Reference Types and Values](https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-2.html#jvms-2.4): the JVM doesn't mandate how references or `null` are encoded.
- [Calling Methods and Constructors (Dev.java)](https://dev.java/learn/language/oop/classes-objects/calling-methods-constructors/): passing primitive and reference arguments.
- [Passing Information to a Method or a Constructor (The Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/javaOO/arguments.html): "Reference data type parameters, such as objects, are also passed into methods by value."
- [`System.identityHashCode`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/System.html#identityHashCode(java.lang.Object)) and [`Collections.swap`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Collections.html#swap(java.util.List,int,int)) in the Java 25 API documentation.
- [JEP 395: Records](https://openjdk.org/jeps/395), final in Java 16.
- [CompressedOops (OpenJDK HotSpot wiki)](https://wiki.openjdk.org/display/HotSpot/CompressedOops): 32-bit compressed references on 64-bit JVMs, about 32 GB of addressable heap.
