---
title: "Strings I: Identity vs Equality"
summary: "Why == on strings passes every test and then fails in production: identity vs equality, the string pool, boxing, and the Integer cache that hides the bug below 128."
---

# Strings I: Identity vs Equality

*Java from Zero · Unit 1 · Lesson 9*

> I compiled and ran every program in this chapter on **OpenJDK 21.0.13**. The rules shown here are the same in Java 25.

---

## The short version

- **A `String` is an immutable object:** nothing can change it. `toUpperCase()`, `trim()` and the rest return a **new** `String`, so a result you don't store is lost.
- **`==` on references asks "same object?"; `.equals()` asks "same content?"** To compare strings and wrappers, use `equals`, or `Objects.equals(a, b)` when either side may be `null`. (A **wrapper** is an object that holds a primitive value, such as an `Integer` around an `int`.)
- **The string pool holds one shared object per constant text.** Literals share it, and so does any text that `javac` can work out in advance from literals and constants. (A constant is a **`final` variable set to a constant expression**.) Text built during the run is a new object.
- **The pool fills at run time:** literals go in on first use, plus anything you pass to `intern()`.
- **Wrappers (`Integer`, `Long`, …) are objects too.** `javac` inserts `Integer.valueOf(n)` to wrap a number ("box" it) and `x.intValue()` to take it out ("unbox" it). Unboxing `null` throws a `NullPointerException`.
- **`valueOf` caches -128..127.** Inside that range, `==` on two boxed copies of the same number is true. Outside it, it's usually false. Never use `==` on boxed values.

## Why it matters

The ideas in this lesson are behind two production bugs that appear again and again:

- **`if (role == "ADMIN")`.** It passes every unit test, because the test data uses literals. Then it fails in production, where the value comes from a request or a database row.
- **Ids stored as `Long` and compared with `==`.** They match for every small id, up to 127, and test ids are small. At 128, they stop matching.

Both bugs come from mixing up two questions: **"is this the same object?"** and **"does this hold the same value?"** Think of two copies of the same book. They have the same words, but they're two books. Once you know which question each operator asks, you can spot both bugs easily in a code review.

---

## 1. A `String` is an immutable object

`String s = "hello";` works like any other reference. The variable `s` holds a reference (an arrow), and the characters live in a `String` object on the heap.

What sets `String` apart is that **no method ever changes that object**. `toUpperCase()`, `replace()`, `trim()` and `concat()` never edit the text in place. When the result differs, they build a **new** `String` and return it. So "changing" a string really means pointing the variable at a different object.

```java
String t = "hello";
t.toUpperCase();          // builds "HELLO" and throws it away
System.out.println(t);    // hello
t = t.toUpperCase();      // now t's arrow moves to the new object
System.out.println(t);    // HELLO
```

![Stack and heap: before, s points to String object #1 "hello"; after s = s.toUpperCase(), s points to a new String object #2 "HELLO", while object #1 is unchanged.](_assets/U01-L09/sc1-move-the-arrow.png)

*What to notice:* object #1 still says `"hello"`. Only the arrow in `s` moved.

**Copying a reference copies the arrow, not the object.** After `String b = a;`, both variables point at one object. If you reassign `a` later (`a = a + "y"`), only `a`'s arrow moves, so `b` still shows the old text.

What a variable prints depends only on where its own arrow points. Whether the old object stays alive is a separate question. (Lesson 6: it survives while something reaches it.)

```java
String a = "x";
String b = a;             // b copies a's arrow
a = a + "y";              // a new "xy" object; only a moves
System.out.println(a + " " + b);   // xy x
```

**Under the hood.** A `String` keeps its characters in a `private final byte[] value`. Two things protect that array:

- The class is `final`, so no subclass can add a method that changes it.
- `String` never hands the array out, so nothing outside can write into it.

That's the immutable recipe from Lesson 8, applied by the JDK itself.

**Why Java made `String` immutable**

- **Safe sharing:** many variables, and many threads, can point at one object, because nobody can change it. This is what makes the string pool (section 3) possible.
- **A cached hash:** a `String` computes its hash code once and remembers it. That makes `String` a fast `HashMap` key.
- **Security:** once a file path or URL has passed a permission check, nobody can change it afterwards.

> **C bridge.** In C, `char buf[] = "hello"; buf[0] = 'H';` edits the bytes in place, and anyone holding a pointer to `buf` sees the change. You can never edit a Java `String` like that. So the C habit of "modify the buffer and the caller sees it" will mislead you here. In C, writing to a string *literal* (`char *p = "hi"; p[0] = 'H';`) is undefined behavior. Java goes further, and makes every string read-only.

## 2. `==` vs `.equals()`

Picture every `String` variable as a small box holding an arrow, and every `String` object as a bigger box holding the characters. You can ask two different questions:

- **`a == b`** looks only at the arrows: "do they land on the **same object**?" (identity). It never reads the characters.
- **`a.equals(b)`** looks inside: "do the objects hold the **same value**?" (equality).

![Three cases. Case A: a and b point to one "hi" object, so == and equals are both true. Case B: two separate "hi" objects, so == is false and equals is true. Case C: "hi" and "ho", both false.](_assets/U01-L09/sc2a-three-cases.png)

*What to notice:* Case B is the dangerous one. A string that your code reads from outside (a request, a file, a database) or makes with `new String(...)` is a new object. If you compare it with `==`, you land in Case B.

**How `String.equals` decides.** Every class inherits `equals` from `Object`, where it's just `return this == obj;`. `String` overrides it to compare content:

![A flowchart: 1. same object? yes gives true at once. 2. Is other a String? no gives false. 3. Same length? no gives false. 4. Every character equal? a difference gives false; all equal gives true.](_assets/U01-L09/sc2b-how-equals-decides.png)

*What to notice:* identity matters only in step 1, as a shortcut. Two different objects with the same characters still reach `true`.

**Null safety.** `s.equals("hi")` calls a method *on* `s`. If `s` is `null`, there's no object to run it on, so it throws a `NullPointerException`. There are two safe forms:

- `"hi".equals(s)`: the literal is never `null`, so this returns `false` when `s` is `null`.
- `Objects.equals(a, b)` (from `java.util.Objects`): it's true if both are `null`, and false if only one is. Otherwise, it's `a.equals(b)`.

![Two panels. Left: s.equals("hi") with s null: the arrow leads nowhere, NullPointerException. Right: "hi".equals(s): the literal runs equals, null arrives as the argument, the result is false.](_assets/U01-L09/sc2c-null-case.png)

```java
String a = "hi";
String b = new String("hi");
String s = null;
System.out.println(a == b);                  // false: two objects (Case B)
System.out.println(a.equals(b));             // true: same characters
System.out.println("hi".equals(s));          // false: safe
System.out.println(Objects.equals(s, null)); // true: both null
System.out.println(s.equals("hi"));          // NullPointerException
```

The last line fails with:
```
Exception in thread "main" java.lang.NullPointerException: Cannot invoke "String.equals(Object)" because "s" is null
```

> **C bridge.** `==` on two references is like comparing two `char *` pointers in C, and `.equals()` is like `strcmp(a, b) == 0`. Writing `p == q` when you meant `strcmp` is a bug in C too. Java just makes it easier to miss, because `a == b` looks so natural.

### `hashCode()` comes from the characters too

A **hash code** is a number computed from an object, like a short summary of it. Collections such as `HashMap` use it to find things quickly.

Two different `String` objects with the same text return the same `hashCode()`. **`String` overrides `hashCode()` to compute it from the characters, not from the object's identity.** It starts at 0. For each character, it multiplies by 31 and adds the character's code:

| step | char | code | hash so far |
| --- | --- | --- | --- |
| 1 | `T` | 84 | 0 × 31 + 84 = 84 |
| 2 | `a` | 97 | 84 × 31 + 97 = 2,701 |
| 3 | `r` | 114 | 2,701 × 31 + 114 = 83,845 |
| 4 | `a` | 97 | 83,845 × 31 + 97 = **2,599,292** |

So `"Tara"` and `new String("Tara")` both hash to 2,599,292. This follows a rule that every class must keep: **if `a.equals(b)`, then `a.hashCode() == b.hashCode()`**.

A `HashMap` shows why. It picks a bucket by hash, and then confirms with `equals`. So a key typed by a user must land in the same bucket as the stored key.

Two cautions:

- **A hash code is not an address or an identity.** The per-object number is `System.identityHashCode(obj)`, which is what `Object`'s default `hashCode()` returns. Two separate `"Tara"` objects normally have different identity hashes.
- **The same hash doesn't mean equal.** `"Aa".hashCode()` and `"BB".hashCode()` are both 2112, yet `"Aa".equals("BB")` is false. Equal objects must share a hash, but objects that share a hash need not be equal. It's like birthdays: one person always has the same birthday, but two people with the same birthday aren't one person.

> **C bridge.** In C you write string hash functions yourself. The well-known djb2 function does `hash = hash * 33 + c` for each character. Java's `String.hashCode` is the same idea with 31.

## 3. The string pool

Because strings are immutable, the JVM can safely let everyone share **one object per constant text**. It keeps a table, the **string pool**, with one object for `"java"`, one for `"hi"`, and so on. Think of a library that keeps one copy of each book for everyone to read. That works only because nobody may write in the books.

- If `javac` already knows the finished text, your code uses that shared object.
- If the text is built **during the run**, you get a brand-new object.

![Stack and heap. s1 = "java", s2 = "ja" + "va" and s4 = fh + "va" (fh final) all point to one "java" object in the string pool. s3 = half + "va" (not final) and s5 = new String("java") each point to their own "java" object outside the pool.](_assets/U01-L09/sc3-string-pool.png)

*What to notice:* all five variables hold the text `"java"`, but only three share the pooled object.

### Who glues the text together, and when?

Something has to do the work for every `+` between strings, and it happens at one of two moments:

1. **Before the run, by `javac`.** If `javac` can be *certain* of the final text, it glues the pieces itself. It writes the finished text into the class file, exactly as if you'd typed a literal. That's called **constant folding**. The result is a literal, so it's pooled.
2. **During the run, by the JVM.** If `javac` can't be certain, it writes an instruction that means "glue these when this line runs". Each run of that line makes a **new** `String` object.

**The rule: a variable is a constant only if it is `final` *and* the value after its `=` is a constant expression** (literals, or other constants joined with `+`). You need both:

- `String part = "c";` is an ordinary variable, so it's **never** a constant, even if you never reassign it. `javac` doesn't follow an ordinary variable's value through the code.
- `final String fpart = "c";` is final and set to a literal, so it's a constant. `fpart + "at"` folds to `"cat"`.
- `final String g = b;` (where `b` is ordinary) is locked, but locked to *whatever `b` holds*. `javac` has no fixed text to use, so `g` is **not** a constant. The JVM glues `g + "g"` at run time.

![Two columns. Left: String part = "c"; z = part + "at": javac writes an instruction (invokedynamic) to glue at run time, producing a brand-new "cat" object, so x == z is false. Right: final String fpart = "c"; w = fpart + "at": javac writes the finished text "cat" (ldc), so w is the pooled object and x == w is true.](_assets/U01-L09/sc3b-who-glues-the-text.png)

The class file shows it. `javap -c` prints the bytecode. Run it on those four lines, and you get:

```
 4: invokedynamic ... makeConcatWithConstants   // z = part + "at": glued at run time
10: ldc "cat"                                  // w = fpart + "at": just the literal "cat"
```

`fpart` has vanished completely, because `javac` pasted in its value.

Here are all the cases together:

```java
String x = "cat";
String y = "c" + "at";        // literals only: folded
String part = "c";
String z = part + "at";       // ordinary variable: run time
final String fpart = "c";
String w = fpart + "at";      // final + literal: folded
System.out.println(x == y);          // true
System.out.println(x == z);          // false
System.out.println(x == w);          // true
System.out.println(x == z.intern()); // true
```

### `new String("...")`

`new` always creates a fresh object, never the pooled one. So `new String("abc") == "abc"` is false.

The first time such a line runs, it involves **two** objects: the pooled literal `"abc"` (created on first use) and the new object. Every later run creates only one, the new object. The new object shares the literal's character array, so the text itself isn't copied.

### `intern()` and when the pool fills

**The pool fills while the program runs, not at compile time.**

- **At compile time,** `javac` writes each class's literal texts into a list inside *that class's own* `.class` file (its constant pool). That's one list per class file, not one file per string. It's only text: no `String` objects exist yet.
- **At run time,** the first time a line that uses a literal runs, the JVM looks the text up in the string pool. If the object is there, the JVM reuses it. If it's missing, the JVM creates it and adds it.
- **`s.intern()` returns the pool's object for the same text,** and adds the text first only if it's missing. Strings glued at run time do **not** go into the pool unless you call `intern()`.

![Left: Main.class holds a constant pool list of texts "dog" and "do": no objects yet. Right, at run time: the first use of "dog" creates and adds it; a later use reuses it; z.intern() on a new "cat" adds it and returns it; b + "g" creates a new object and leaves the pool untouched.](_assets/U01-L09/sc3c-pool-fills-at-run-time.png)

```java
String lit   = "jazz";                                          // the pool's object
String built = new StringBuilder("ja").append("zz").toString(); // run time: NOT pooled
System.out.println(lit == built);    // false

String pooled = built.intern();      // the pool has "jazz": returns that object
System.out.println(lit == pooled);   // true
System.out.println(built == pooled); // false: intern() didn't change built

String first = new StringBuilder("zy").append("xw").toString().intern(); // missing: added
String again = new StringBuilder("zyx").append("w").toString().intern(); // found: reused
System.out.println(first == again);  // true
```

`intern()` never changes the string you call it on. It **returns** a reference, so you must store the result, just as with `toUpperCase()`.

Application code rarely calls `intern()`. It's a memory trick for programs that hold millions of repeated texts. To compare strings, always use `equals`.

> **C bridge.** C compilers do something similar at compile time. They join adjacent literals (`"ab" "c"`) into one, and they may merge identical literals into one copy, often in read-only memory (this is up to the compiler). C has no run-time pool and nothing like `intern()`.

## 4. Wrappers and autoboxing

Each of the eight primitive types has a matching class, its **wrapper**:

| primitive | wrapper |
| --- | --- |
| `int` | `Integer` |
| `long` | `Long` |
| `double` | `Double` |
| `boolean` | `Boolean` |
| `char` | `Character` |
| `byte`, `short`, `float` | `Byte`, `Short`, `Float` |

An `int` variable holds **the number itself**. An `Integer` variable holds an **arrow to an object** that holds the number. It's the difference between cash in your hand and cash in a labelled envelope: the envelope can be stored, passed around, or be missing altogether. Wrapper objects are immutable, like `String`.

**Why wrappers exist**

- **Collections hold only references:** you can write `List<Integer>`, never `List<int>`.
- **`null` can mean "no value":** a missing age in a database row can be `null` as an `Integer`. An `int` can't express that.
- **Helper methods live there:** `Integer.parseInt("42")`, `Integer.MAX_VALUE`.

**Autoboxing.** You can mix the two freely, because `javac` inserts the conversions:

- **Boxing** (`int` → `Integer`): `Integer x = 5;` becomes `Integer x = Integer.valueOf(5);`
- **Unboxing** (`Integer` → `int`): `int y = x;` becomes `int y = x.intValue();`. This also happens in arithmetic (`x + 1`). It happens in `==` too, when the other side is a primitive, and then `==` compares **numbers**.

![Stack and heap: int n holds 5 directly; Integer x points to an Integer object holding final int value = 5; Integer z holds null. Below: Integer x = 5 becomes Integer.valueOf(5); int y = x becomes x.intValue().](_assets/U01-L09/sc4-boxing.png)

*What to notice:* `n` holds the value, `x` holds an arrow, and `z` has no object at all.

**The unboxing trap.** Unboxing is a method call on the object, so unboxing `null` throws. The message names a call that you never wrote:

```java
Integer a = null;
int c = a;     // NullPointerException
```
```
java.lang.NullPointerException: Cannot invoke "java.lang.Integer.intValue()" because "a" is null
```

**If a stack trace mentions an `intValue()` that isn't in your code, an unboxing hit `null`.**

When only one side of `==` is boxed, Java unboxes it and compares the numbers:

```java
Integer big = 1000;
int same = 1000;
System.out.println(big == same);   // true: the int side forces unboxing, numbers compared
```

> **C bridge.** C has no boxing. The closest picture is an `int` that you allocate with `malloc` and pass around by pointer. There's one more step to reach the number, the pointer can be `NULL`, and dereferencing `NULL` typically crashes. A Java wrapper is like that, plus an object header, and the compiler writes the dereference for you.

## 5. The `Integer` cache

Boxing calls `Integer.valueOf(n)`. `Integer` objects are immutable, so they're safe to share. That's why `valueOf` keeps **256 prebuilt objects, one for each number from -128 to 127**, created once. It works like a shop that keeps its most popular sizes ready on the shelf and makes everything else to order.

- **Inside -128..127,** `valueOf` returns the *same* object every time.
- **Outside it,** `valueOf` normally creates a *new* object every time.

![Stack and heap: a and b (127) both point to the same slot in a green Integer cache holding -128..127; c and d (128) point to two separate 128 objects. a == b is true, c == d is false, c.equals(d) is true.](_assets/U01-L09/sc5-integer-cache.png)

```java
Integer a = 127, b = 127;
Integer c = 128, d = 128;
Long e = 127L;
System.out.println(a == b);         // true: one cached object
System.out.println(c == d);         // false: two objects
System.out.println(c.equals(d));    // true: same number
System.out.println(e.equals(127));  // false: 127 boxes to an Integer, not a Long
System.out.println(e.equals(127L)); // true
```

**Caches of the other wrappers**

| wrapper | cached values |
| --- | --- |
| `Byte`, `Short`, `Long` | -128..127 |
| `Character` | 0..127 |
| `Boolean` | `TRUE` and `FALSE` |
| `Float`, `Double` | none |

**The `Long.equals(127)` trap.** `127` is an `int` literal, so it boxes to an `Integer`. `Long.equals` first checks whether the other object is a `Long`. It isn't, so `equals` returns `false` without comparing the numbers. Write `127L`.

**Why only 256 numbers?** Most boxed values are small numbers: counters, indexes, sizes, ages and ASCII characters. With those in the cache, the most frequent boxings create no new objects. The cost is about 5 KB, once. Large values rarely repeat, so a bigger cache would mostly hold objects nobody uses. The language guarantees the range -128..127 on every JVM.

---

## Going deeper

### Raising the cache

The JVM option `-XX:AutoBoxCacheMax=<n>` raises `Integer`'s upper bound (the lower bound stays -128). With `-XX:AutoBoxCacheMax=1000`, comparing two boxed 128s with `==` gives true. That's exactly why code must never depend on `==` for boxed values: a startup option can change the answer.

A bigger cache has a price. Measured costs:

| `-XX:AutoBoxCacheMax` | heap used at start | JVM startup |
| --- | --- | --- |
| 127 (default) | about 1 MB | 0.06 s |
| 10,000,000 | 193 MB | 0.9 s |
| 50,000,000 | 956 MB | 4.4 s |

That's about 20 bytes per cached number: a 16-byte `Integer` object plus a 4-byte slot in the cache array. The JVM builds the whole cache while it starts up. At 10 million entries, it refused to start until it got a larger young generation, the part of the heap for new objects (`-Xmn2g`).

Could you cache every `int`? No:

- About 2.1 billion numbers would need roughly 43-51 GB of heap and minutes of startup.
- The full `int` range can't fit anyway. The lower bound is fixed, and a Java array holds at most about 2^31 slots.

### What happens to `final` after compilation

- **A `final` local variable exists only for `javac`.** `javac` checks "assigned once" and then drops the word. Two methods that differ only by `final int k` vs `int k` compile to the same instructions. A local that is a *constant* disappears entirely, because `javac` pastes its value in.
- **A `final` field stays in the class file** (`javap` shows the `ACC_FINAL` flag), and **the JVM keeps enforcing it: in ordinary code, only the constructor may set an instance `final` field.** It also carries a thread-safety guarantee (covered in the Java Memory Model, U36).
- **One way around it is deep reflection,** which lets a running program inspect and change an object's private fields. On Java 25, `field.setAccessible(true)` followed by `field.set(object, value)` still changes a `final` field. Java 26 starts warning about that (JEP 500, "Prepare to Make Final Mean Final"), and a later release will refuse it by default.
- **What matters is local vs field, not static vs instance.** `javac` erases a `final` local in a static method, a static block or a constructor in the same way. **A `static final` field stays, and only the class's static initialiser** (a `static { }` block or the field's `= ...`) may set it.
- **Why the difference?** Locals live in the method's stack frame and vanish when it's popped. (The heap objects they pointed to survive if anything else still references them.) Fields outlive any single call, so the JVM guards `final` only on fields.

### Why `new Integer(5)` is deprecated for removal

`new Integer(5)` always creates a new object, which defeats the cache. From Java 16, it was deprecated *for removal*, and `javac` warned: `Integer(int) in Integer has been deprecated and marked for removal`.

The deeper reason is a long-running plan (Project Valhalla) to turn the wrappers into **value classes**: objects that are just their value, with no separate identity. A constructor that promises "a brand-new, distinct object" doesn't fit that plan.

The documentation already calls the wrappers **value-based classes**, which means that code must not rely on their identity. `String` is *not* value-based: its objects have identity, and the pool depends on it.

> **On Java 25.** The removal mark is gone: `Integer(int)` is still deprecated, but no longer *for removal*. By default, `javac` prints only the general note `uses or overrides a deprecated API`. With `-Xlint:deprecation`, it warns `[deprecation] Integer(int) in Integer has been deprecated`. The advice is the same: use `Integer.valueOf(5)`, or let autoboxing call it.

### Synchronizing on a boxed value

`synchronized (lock)` makes threads take turns: only one at a time may hold the lock. If `lock` is an `Integer`, the code compiles with a warning:
```
warning: [synchronization] attempt to synchronize on an instance of a value-based class
```

> **On Java 25.** The same warning is tagged `[identity]` instead of `[synchronization]`. `-Xlint:synchronization` still works, as a deprecated alias for `-Xlint:identity`.

At run time, nothing happens by default. The diagnostic option `-XX:+UnlockDiagnosticVMOptions -XX:DiagnoseSyncOnValueBasedClasses=2` logs each such lock, and `=1` stops the JVM with a fatal error.

The practical danger exists today, in two forms:

- The whole JVM shares a cached `Integer`. So unrelated pieces of code that lock on `Integer` 1 secretly share one lock.
- `synchronized (count)` followed by `count++` locks a different object on every pass.

---

## Worked and faded examples

### Worked example 1: `AccessCheck`

A role and some user ids arrive from a web request. Each numbered block in `main` uses one section of this chapter.

**Faded version.** It compiles, but four steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
import java.util.Objects;

public class AccessCheck {

    static final String ADMIN = "ADMIN";           // a literal: the pool's "ADMIN" object

    // Simulates text arriving from a web request: built at run time, so a NEW object
    static String fromRequest(String text) {
        return new StringBuilder(text).toString();
    }

    static boolean isAdminBuggy(String role) {
        return role == ADMIN;                      // compares arrows: true only for the pooled object
    }

    static boolean isAdmin(String role) {
        // TODO 1: compare the characters, not the arrows. A null role is just "not an admin".
        return role == ADMIN;   // replace this line
    }

    static boolean sameUser(Long a, Long b) {
        return Objects.equals(a, b);               // compares the numbers; safe with nulls
    }

    public static void main(String[] args) {
        // 1. Immutability: a String method returns a new object
        String role = fromRequest("admin");
        role.toUpperCase();                        // result thrown away: role still points at "admin"
        System.out.println("1: " + role);
        // TODO 2: this call throws its result away too. Make role point at the new string.
        role.toUpperCase();   // replace this line
        System.out.println("1: " + role);

        // 2. == vs equals
        System.out.println("2: " + isAdminBuggy(role) + " " + isAdmin(role));
        System.out.println("2: " + isAdmin(null)); // the literal runs equals, so no NPE

        // 3. The pool
        // TODO 3: make prefix a constant, so that javac can glue the next line itself.
        String prefix = "AD";   // replace this line
        String folded = prefix + "MIN";            // javac writes "ADMIN" itself: the pooled object
        System.out.println("3: " + (folded == ADMIN) + " " + (role == ADMIN) + " " + (role.intern() == ADMIN));

        // 4. Wrappers: boxing and unboxing
        Integer failedLogins = null;               // null means "no record yet"
        int shown = 0;
        // TODO 4: unbox only when there is a number. This line throws when failedLogins is null.
        shown = failedLogins;   // replace this line
        failedLogins = shown + 1;                  // boxing: Integer.valueOf(1)
        System.out.println("4: " + failedLogins);

        // 5. The cache
        Long small1 = 100L, small2 = 100L;         // inside -128..127: one cached object
        Long big1 = 1000L, big2 = 1000L;           // outside: two separate objects
        System.out.println("5: " + (small1 == small2) + " " + (big1 == big2) + " " + sameUser(big1, big2));
    }
}
```

Expected output:

```text
1: admin
1: ADMIN
2: false true
2: false
3: true false true
4: 1
5: true false true
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
import java.util.Objects;

public class AccessCheck {

    static final String ADMIN = "ADMIN";           // a literal: the pool's "ADMIN" object

    // Simulates text arriving from a web request: built at run time, so a NEW object
    static String fromRequest(String text) {
        return new StringBuilder(text).toString();
    }

    static boolean isAdminBuggy(String role) {
        return role == ADMIN;                      // compares arrows: true only for the pooled object
    }

    static boolean isAdmin(String role) {
        return ADMIN.equals(role);                 // compares characters; safe when role is null
    }

    static boolean sameUser(Long a, Long b) {
        return Objects.equals(a, b);               // compares the numbers; safe with nulls
    }

    public static void main(String[] args) {
        // 1. Immutability: a String method returns a new object
        String role = fromRequest("admin");
        role.toUpperCase();                        // result thrown away: role still points at "admin"
        System.out.println("1: " + role);
        role = role.toUpperCase();                 // the arrow moves to a new "ADMIN" object
        System.out.println("1: " + role);

        // 2. == vs equals
        System.out.println("2: " + isAdminBuggy(role) + " " + isAdmin(role));
        System.out.println("2: " + isAdmin(null)); // the literal runs equals, so no NPE

        // 3. The pool
        final String prefix = "AD";                // final + literal: a constant
        String folded = prefix + "MIN";            // javac writes "ADMIN" itself: the pooled object
        System.out.println("3: " + (folded == ADMIN) + " " + (role == ADMIN) + " " + (role.intern() == ADMIN));

        // 4. Wrappers: boxing and unboxing
        Integer failedLogins = null;               // null means "no record yet"
        int shown = 0;
        if (failedLogins != null) {
            shown = failedLogins;                  // unboxing: failedLogins.intValue(), only when not null
        }
        failedLogins = shown + 1;                  // boxing: Integer.valueOf(1)
        System.out.println("4: " + failedLogins);

        // 5. The cache
        Long small1 = 100L, small2 = 100L;         // inside -128..127: one cached object
        Long big1 = 1000L, big2 = 1000L;           // outside: two separate objects
        System.out.println("5: " + (small1 == small2) + " " + (big1 == big2) + " " + sameUser(big1, big2));
    }
}
```

Output:

```text
1: admin
1: ADMIN
2: false true
2: false
3: true false true
4: 1
5: true false true
```

![Memory at the end of main: ADMIN and folded point to the pooled "ADMIN"; role points to a separate "ADMIN" made by toUpperCase(); the request copy "admin" is garbage; failedLogins points to the cached Integer 1; small1 and small2 share the cached Long 100; big1 and big2 point to two separate Long 1000 objects.](_assets/U01-L09/worked-example-memory.png)

- **1:** the program throws away the first `toUpperCase()` result. Only the reassignment moves `role`.
- **2:** `role` is a run-time object, so `==` is false although the text is `"ADMIN"`. `equals` is true, and `ADMIN.equals(null)` is simply false.
- **3:** `javac` glued `folded`, so it's the pooled object (true). `role` was built at run time (false). `role.intern()` returns the pooled object (true).
- **4:** the `null` check guards the unboxing, and `Integer.valueOf(1)` boxes the result of `shown + 1`.
- **5:** 100 is cached (true). Each 1000 is its own object (false). `Objects.equals` compares the numbers (true).

</details>

### Worked example 2: `LoginAudit`

Count how many entries in a login log are `admin`. The rules:

- Ignore letter case, and spaces around the name.
- Skip `null` entries.
- Return `null` when there's no log at all.
- Compare two counts by value.

**Faded version.** It compiles, but four steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
import java.util.Objects;

public class LoginAudit {

    static String fromRequest(String text) {   // simulates input: a new object at run time
        return text == null ? null : new StringBuilder(text).toString();
    }

    // TODO 1: this return type can't say "no value". Pick one that can.
    static int countAdmins(String[] names) {   // replace this line
        // TODO 2: when there is no log at all, return "no value" instead of a count.
        int count = 0;
        for (String name : names) {
            // TODO 3: skip null entries, and ignore surrounding spaces and letter case.
            if (name == "admin") {   // replace this line
                count++;
            }
        }
        return count;                          // boxing: Integer.valueOf(count)
    }

    static boolean sameCount(Integer a, Integer b) {
        // TODO 4: compare the numbers, not the arrows. Two nulls count as equal.
        return a == b;   // replace this line
    }

    public static void main(String[] args) {
        String[] mixed = {
            fromRequest(" Admin"),
            fromRequest(null),
            fromRequest("bob"),
            fromRequest("ADMIN ")
        };
        String[] empty = new String[0];

        String[] many1 = new String[200];
        String[] many2 = new String[200];
        for (int i = 0; i < 200; i++) {
            many1[i] = fromRequest("admin");
            many2[i] = fromRequest(" ADMIN ");
        }

        Integer c1 = countAdmins(many1);       // Integer.valueOf(200): outside the cache
        Integer c2 = countAdmins(many2);       // another new Integer 200

        System.out.println("A: " + countAdmins(mixed));
        System.out.println("B: " + countAdmins(empty));
        System.out.println("C: " + countAdmins(null));
        System.out.println("D: " + c1 + " " + c2 + " same=" + sameCount(c1, c2) + " ==:" + (c1 == c2));
        System.out.println("E: " + sameCount(null, null) + " " + sameCount(countAdmins(empty), null));
    }
}
```

Expected output:

```text
A: 2
B: 0
C: null
D: 200 200 same=true ==:false
E: true false
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
import java.util.Objects;

public class LoginAudit {

    static String fromRequest(String text) {   // simulates input: a new object at run time
        return text == null ? null : new StringBuilder(text).toString();
    }

    static Integer countAdmins(String[] names) {
        if (names == null) {
            return null;                       // no log: "no value", which only a wrapper can say
        }
        int count = 0;
        for (String name : names) {
            if (name != null && name.trim().equalsIgnoreCase("admin")) {  // null check first; && stops early
                count++;
            }
        }
        return count;                          // boxing: Integer.valueOf(count)
    }

    static boolean sameCount(Integer a, Integer b) {
        return Objects.equals(a, b);           // numbers compared; both null counts as equal
    }

    public static void main(String[] args) {
        String[] mixed = {
            fromRequest(" Admin"),
            fromRequest(null),
            fromRequest("bob"),
            fromRequest("ADMIN ")
        };
        String[] empty = new String[0];

        String[] many1 = new String[200];
        String[] many2 = new String[200];
        for (int i = 0; i < 200; i++) {
            many1[i] = fromRequest("admin");
            many2[i] = fromRequest(" ADMIN ");
        }

        Integer c1 = countAdmins(many1);       // Integer.valueOf(200): outside the cache
        Integer c2 = countAdmins(many2);       // another new Integer 200

        System.out.println("A: " + countAdmins(mixed));
        System.out.println("B: " + countAdmins(empty));
        System.out.println("C: " + countAdmins(null));
        System.out.println("D: " + c1 + " " + c2 + " same=" + sameCount(c1, c2) + " ==:" + (c1 == c2));
        System.out.println("E: " + sameCount(null, null) + " " + sameCount(countAdmins(empty), null));
    }
}
```

Output:

```text
A: 2
B: 0
C: null
D: 200 200 same=true ==:false
E: true false
```

Why do the arrays have 200 entries? With counts of 127 or less, `c1 == c2` would print `true` because of the cache, and a buggy `==` comparison would pass the test. To catch a bug, pick inputs where correct and buggy code give different answers.

</details>

### Faded example: `OrderCheck`

A coupon code, a quantity and some order ids arrive from a request. Everything is written except three method bodies.

Line E doesn't depend on those methods. Predict it before you look at the expected output.

**Faded version.** It compiles, but three steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
import java.util.Objects;

public class OrderCheck {

    static final String FREE_SHIPPING = "FREESHIP";    // a literal: the pooled object

    // Simulates text arriving from a request: built at run time, so a NEW object
    static String fromRequest(String text) {
        return new StringBuilder(text).toString();
    }

    // Done for you: trim spaces and upper-case. Both methods return NEW strings.
    static String normalise(String code) {
        if (code == null) {
            return null;
        }
        return code.trim().toUpperCase();
    }

    // TODO 1: true only when code has the same characters as FREE_SHIPPING.
    //         Must not throw when code is null.
    static boolean isFreeShipping(String code) {
        return code == FREE_SHIPPING;   // replace this line
    }

    // TODO 2: return the quantity, or 0 when qty is null. Must not throw.
    static int quantityOrZero(Integer qty) {
        return qty;   // replace this line
    }

    // TODO 3: true when both ids hold the same number, or both are null.
    static boolean sameOrder(Long a, Long b) {
        return a == b;   // replace this line
    }

    public static void main(String[] args) {
        String code = fromRequest("  freeship ");
        String clean = normalise(code);
        System.out.println("A: [" + code + "] [" + clean + "]");
        System.out.println("B: " + isFreeShipping(clean) + " " + isFreeShipping(null));
        System.out.println("C: " + quantityOrZero(3) + " " + quantityOrZero(null));
        Long first = 42L, again = 42L, big = 5000L, bigAgain = 5000L;
        System.out.println("D: " + sameOrder(first, again) + " " + sameOrder(big, bigAgain) + " " + sameOrder(big, null));
        System.out.println("E: " + (big == bigAgain) + " " + (clean == FREE_SHIPPING));
    }
}
```

Expected output:

```text
A: [  freeship ] [FREESHIP]
B: true false
C: 3 0
D: true true false
E: false false
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
import java.util.Objects;

public class OrderCheck {

    static final String FREE_SHIPPING = "FREESHIP";    // a literal: the pooled object

    // Simulates text arriving from a request: built at run time, so a NEW object
    static String fromRequest(String text) {
        return new StringBuilder(text).toString();
    }

    // Done for you: trim spaces and upper-case. Both methods return NEW strings.
    static String normalise(String code) {
        if (code == null) {
            return null;
        }
        return code.trim().toUpperCase();
    }

    static boolean isFreeShipping(String code) {
        return FREE_SHIPPING.equals(code);        // the constant runs equals: no NPE for null
    }

    static int quantityOrZero(Integer qty) {
        return qty != null ? qty : 0;             // unboxes qty only when it isn't null
    }

    static boolean sameOrder(Long a, Long b) {
        return Objects.equals(a, b);              // numbers compared; null-safe
    }

    public static void main(String[] args) {
        String code = fromRequest("  freeship ");
        String clean = normalise(code);
        System.out.println("A: [" + code + "] [" + clean + "]");
        System.out.println("B: " + isFreeShipping(clean) + " " + isFreeShipping(null));
        System.out.println("C: " + quantityOrZero(3) + " " + quantityOrZero(null));
        Long first = 42L, again = 42L, big = 5000L, bigAgain = 5000L;
        System.out.println("D: " + sameOrder(first, again) + " " + sameOrder(big, bigAgain) + " " + sameOrder(big, null));
        System.out.println("E: " + (big == bigAgain) + " " + (clean == FREE_SHIPPING));
    }
}
```

Output:

```text
A: [  freeship ] [FREESHIP]
B: true false
C: 3 0
D: true true false
E: false false
```

Why is line E `false false`?

- `big == bigAgain` is false because 5000 is outside the `Long` cache.
- `clean == FREE_SHIPPING` is false because `clean` was built at run time, so it isn't the pooled `"FREESHIP"`.

</details>

---

## Common pitfalls

**1. `==` on strings passes the tests and fails in production.**
- *Symptom:* `if (status == "PAID")` works in every unit test, but in production, paid orders never ship.
- *Cause:* the literal `"PAID"` in the test and the one in the service are the same pooled object, so `==` happens to be true. In production, the program reads the value from a database. That's a new object with the same text, so `==` is false.
- *Fix:* `"PAID".equals(order.getStatus())`. Put the literal first, so that a `null` status gives false instead of an NPE. IntelliJ ("String comparison using '=='"), SpotBugs and Sonar all flag the `==` form.

**2. Boxed ids compared with `==`.**
- *Symptom:* a "same user" check works for every test account and fails for a real user with id 1000.
- *Cause:* `Long` ids from -128 to 127 come from the cache, and larger ids are separate objects.
- *Fix:* `Objects.equals(a, b)`, or compare `long` primitives.

**3. The hidden unboxing in `? :`.**
- *Symptom:* `Integer r = flag ? maybe : 0;` throws `Cannot invoke "java.lang.Integer.intValue()" because "maybe" is null`, even though `r` is an `Integer`.
- *Cause:* if you mix `Integer` and `int` in one conditional, the whole expression has the type `int`. So Java unboxes `maybe`.
- *Fix:* `flag ? maybe : Integer.valueOf(0)`, or an `if`. The form `qty != null ? qty : 0` is safe, because it unboxes only after the `null` check.

**4. A discarded result.**
- *Symptom:* you wrote `code.trim();` on its own line, and the spaces are still there.
- *Cause:* `String` methods return a new object and never change the old one.
- *Fix:* `code = code.trim();`. IntelliJ warns "Result of `String.trim()` is ignored".

**5. Mixed wrapper types.**
- *Symptom:* `aLong.equals(5)` is false, and a lookup with `5` in a collection of `Long` values finds nothing.
- *Cause:* `5` boxes to an `Integer`, and `Long.equals` returns false for anything that isn't a `Long`.
- *Fix:* `5L`, or compare primitives.

**6. Expecting constant folding through an ordinary variable.**
- *Symptom:* you expect `"cat" == part + "at"` to be true, or you treat a `final` variable set to another variable as a constant.
- *Cause:* `javac` folds only literals and `final` variables set to a constant expression. The JVM glues everything else at run time, into a new object.
- *Fix:* never rely on `==` for strings. The folding rule helps you read puzzles and bytecode, not write comparisons.

**7. Boxing in a hot loop** (a loop that runs very often).
- *Symptom:* a simple summing loop is slow and makes the garbage collector busy.
- *Cause:* `Long sum = 0L; for (...) sum += i;` unboxes, adds and boxes on every pass. Outside the cache, each boxing makes a new `Long`.
- *Fix:* use a primitive `long` for arithmetic. Box only when a collection or `null` needs it.

---

## Things to remember

These are the points worth knowing by heart. Each heading below is a question to yourself. Say or write
down what you remember about it, then open it and compare.

A ★ marks what suits a **memory palace**: you picture each item at a spot along a route you know well,
such as the rooms of your home. It works best for lists, numbers, ordered steps and names. The
[index page](/synapse/from-bytes-to-backends/index) has a simple plan for coming back to these lists.

<details>
<summary><strong>Definitions:</strong> identity and equality, string pool, constant folding, constant variable, wrapper, boxing and unboxing</summary>

- **Identity (`==` on references):** are they the same object? **Equality (`equals`):** do they hold the same value?
- **String pool:** a table in the JVM with one shared `String` object per constant text.
- **Constant folding:** `javac` works out a constant expression itself, and writes the finished text into the class file.
- **Constant variable:** a variable that is `final` and set to a constant expression. It needs both.
- **Wrapper:** the class that matches a primitive type, such as `Integer` for `int`.
- **Boxing:** `int` to `Integer`, through `Integer.valueOf(n)`. **Unboxing:** `Integer` to `int`, through `x.intValue()`.

</details>

<details>
<summary><strong>Rules:</strong> storing results, comparing safely, what's pooled, <code>new String</code>, <code>intern()</code>, four about wrappers and <code>null</code>, <code>127L</code></summary>

- No method changes a `String`. Store the result, or it's lost.
- Compare strings and wrappers with `equals`, or with `Objects.equals(a, b)` when either may be `null`. Never use `==`.
- Put the literal first: `"PAID".equals(status)` is safe when `status` is `null`.
- Literals and constant expressions are pooled. Text built during the run is a new object, and it isn't pooled unless you call `intern()` on it.
- `new String("abc")` always makes a new object outside the pool.
- `intern()` returns the pooled object. It doesn't change the string you call it on.
- `==` between a wrapper and a primitive unboxes the wrapper and compares numbers.
- Unboxing `null` throws `NullPointerException`. If the trace mentions an `intValue()` that isn't in the source, that's what happened.
- `flag ? integerValue : 0` has type `int`, so a `null` in the `Integer` throws.
- ★ `Long.equals` is false for anything that isn't a `Long`. Write `127L`, not `127`.
- Do arithmetic in primitives. Box only when a collection or `null` needs it.

</details>

<details>
<summary><strong>The contract between <code>equals</code> and <code>hashCode</code>:</strong> the rule, whether it works in reverse, and why <code>HashMap</code> needs it</summary>

- ★ If `a.equals(b)`, then `a.hashCode() == b.hashCode()`. The reverse isn't guaranteed: `"Aa"` and `"BB"` both hash to 2112.
- **Why it's needed:** a `HashMap` picks the bucket by hash, and only then confirms with `equals`. If equal keys had different hashes, it could never find them.

</details>

<details>
<summary><strong>Numbers and formulas:</strong> what each wrapper caches, how a <code>String</code> computes its hash</summary>

- ★ `Integer.valueOf` caches -128 to 127. `Byte`, `Short` and `Long` cache the same range, and `Character` caches 0 to 127. `Float` and `Double` cache nothing.
- ★ `String.hashCode`: start at 0, then `h = 31 × h + character` for each character.

</details>

<details>
<summary><strong>★ The four steps of <code>String.equals</code>, in order:</strong> three quick exits, then the slow part</summary>

1. Same object? True.
2. Not a `String`? False.
3. Different length? False.
4. Compare every character.

</details>

<details>
<summary><strong>★ Three reasons <code>String</code> is immutable:</strong> sharing, speed, security</summary>

1. Safe sharing, which makes the pool possible
2. A hash code that a `String` can compute once and remember
3. A path or URL can't change after it passed a check

</details>

---

## Check yourself

**1.** What does this print?
```java
String t = "hello";
t.toUpperCase();
System.out.println(t);
```
<details><summary>Answer</summary>

It prints `hello`. `toUpperCase()` returns a new string, and this code never stores it.

</details>

**2.** What does this print, and why?
```java
String a = "x";
String b = a;
a = a + "y";
System.out.println(a + " " + b);
```
<details><summary>Answer</summary>

It prints `xy x`. `b = a` copied the arrow, so both pointed at `"x"`. `a + "y"` made a new `"xy"` object and moved only `a`'s arrow. `b` still points at `"x"`.

</details>

**3.** Predict each line, or name the exception.
```java
String a = "hi";
String b = new String("hi");
String s = null;
System.out.println(a == b);                  // 1
System.out.println(a.equals(b));             // 2
System.out.println("hi".equals(s));          // 3
System.out.println(Objects.equals(s, null)); // 4
System.out.println(s.equals("hi"));          // 5
```
<details><summary>Answer</summary>

1. `false`: two objects.
2. `true`: same characters.
3. `false`: this form is safe with `null`.
4. `true`: both are `null`.
5. `NullPointerException`: there's no object to call `equals` on.

</details>

**4.** Why do `new String("Tara").hashCode()` and `"Tara".hashCode()` return the same number?
<details><summary>Answer</summary>

`String.hashCode()` works from the characters (`h = 31 × h + c` for each one), not from the object. Equal strings must have equal hash codes. That's how a `HashMap` finds a key, whichever object it was built from.

</details>

**5.** Predict each line, then say why line 3 differs from line 2.
```java
String x = "cat";
String y = "c" + "at";
String part = "c";
String z = part + "at";
final String fpart = "c";
String w = fpart + "at";
System.out.println(x == y);          // 1
System.out.println(x == z);          // 2
System.out.println(x == w);          // 3
System.out.println(x == z.intern()); // 4
```
<details><summary>Answer</summary>

1. `true`
2. `false`
3. `true`
4. `true`

Lines 2 and 3 differ because of `final`:

- `part` is an ordinary variable, so the JVM glues `part + "at"` at run time, into a new object.
- `fpart` is `final` and set to a literal, so it's a constant. `javac` folds `fpart + "at"` into the literal `"cat"`, which is pooled.

On line 4, `z.intern()` returns the pooled object.

</details>

**6.** Predict each line.
```java
String a = "dog";
String b = "do";
String c = b + "g";
final String d = "do";
String e = d + "g";
final String g = b;
String h = g + "g";
System.out.println(a == c);  // 1
System.out.println(a == e);  // 2
System.out.println(a == h);  // 3
```
<details><summary>Answer</summary>

1. `false`: `b` is an ordinary variable.
2. `true`: `d` is a constant, so `javac` folds `d + "g"`.
3. `false`: `g` is `final`, but it's set to `b`, an ordinary variable. So it's not a constant, and the JVM glues `g + "g"` at run time.

</details>

**7.** Which of `q`, `r`, `t` are constants? Then predict both lines.
```java
String p = "ab";
final String q = "a";
final String r = p;
final String t = q + "b";
System.out.println("abc" == r + "c");  // 1
System.out.println("abc" == t + "c");  // 2
```
<details><summary>Answer</summary>

- `q` is a constant.
- `r` isn't. It's `final`, but set to an ordinary variable.
- `t` is. It's `final`, and set to the constant `q` plus a literal.

So line 1 prints `false`, and line 2 prints `true`.

</details>

**8.** Is the string pool filled at compile time?
<details><summary>Answer</summary>

No. `javac` only writes each class's literal texts into that class's `.class` file. The JVM creates the `String` objects and adds them to the pool at run time. A literal goes in on first use. So does any text you pass to `intern()` that isn't there yet.

</details>

**9.** What does `javac` turn these lines into?
```java
Integer x = 7;
int y = x + 1;
```
<details><summary>Answer</summary>

`Integer x = Integer.valueOf(7);` and `int y = x.intValue() + 1;`

</details>

**10.** Predict each line, or name the exception.
```java
Integer big = 1000;
int same = 1000;
Integer a = null;
System.out.println(big == same);  // 1
System.out.println(a == null);    // 2
int c = a;                        // 3
```
<details><summary>Answer</summary>

1. `true`: the `int` side forces Java to unbox `big`, so it compares numbers.
2. `true`
3. `NullPointerException`: `Cannot invoke "java.lang.Integer.intValue()" because "a" is null`.

</details>

**11.** Predict each line.
```java
Integer a = 127, b = 127;
Integer c = 128, d = 128;
Long e = 127L;
System.out.println(a == b);         // 1
System.out.println(c == d);         // 2
System.out.println(c.equals(d));    // 3
System.out.println(e.equals(127));  // 4
System.out.println(e.equals(127L)); // 5
```
<details><summary>Answer</summary>

1. `true`: one cached object.
2. `false`: two objects.
3. `true`: the same number.
4. `false`: `127` boxes to an `Integer`.
5. `true`

</details>

**12.** Predict each line (a Playbook puzzle).
```java
String a = "abc";
String b = new String("abc");
final String c = "ab";
String d = "ab";
System.out.println(a == b);          // 1
System.out.println(a == b.intern()); // 2
System.out.println(a == c + "c");    // 3
System.out.println(a == d + "c");    // 4
```
<details><summary>Answer</summary>

1. `false`: `new` makes a separate object.
2. `true`: `intern()` returns the pooled one.
3. `true`: `c` is a constant, so `c + "c"` folds to the pooled `"abc"`.
4. `false`: `d` is ordinary, so the JVM glues the text at run time.

</details>

**13.** Predict each line.
```java
Integer x = 100, y = 100;
Integer p = 200, q = 200;
int r = 200;
Long s = 100L;
System.out.println(x == y);         // 1
System.out.println(p == q);         // 2
System.out.println(p == r);         // 3
System.out.println(s.equals(100));  // 4
System.out.println(s == 100);       // 5
```
<details><summary>Answer</summary>

1. `true`: 100 is cached.
2. `false`: 200 isn't.
3. `true`: Java unboxes `p` and compares the numbers.
4. `false`: `Integer` vs `Long`.
5. `true`: Java unboxes `s` and compares it with 100 as numbers.

</details>

**14.** A service ships an order only when `order.getStatus() == "PAID"`. The tests pass, but in production paid orders are never shipped. Explain why, and give the fix.
<details><summary>Answer</summary>

**In the tests,** both `"PAID"` literals are the same pooled object, so `==` is true.

**In production,** the program reads the status from a database. That's a new object with the same text, so `==` is false.

The fix is `"PAID".equals(order.getStatus())`. With the literal first, a `null` status is just false. An `enum` for the status is better still (Unit 4).

```java run
public class ShipCheck {

    // Simulates a status read from a database: built at run time, so a NEW object
    static String fromDatabase(String text) {
        return new StringBuilder(text).toString();
    }

    static boolean shouldShipBuggy(String status) {
        return status == "PAID";              // same object?
    }

    static boolean shouldShip(String status) {
        return "PAID".equals(status);         // same characters? a null status is just false
    }

    public static void main(String[] args) {
        String fromTest = "PAID";             // a literal, as in the unit tests
        String fromDb = fromDatabase("PAID");
        System.out.println("test:       buggy=" + shouldShipBuggy(fromTest) + " fixed=" + shouldShip(fromTest));
        System.out.println("production: buggy=" + shouldShipBuggy(fromDb) + " fixed=" + shouldShip(fromDb));
        System.out.println("no status:  buggy=" + shouldShipBuggy(null) + " fixed=" + shouldShip(null));
    }
}
```

Output:

```text
test:       buggy=true fixed=true
production: buggy=false fixed=true
no status:  buggy=false fixed=false
```

The second line is the production bug. If your fix is `status.equals("PAID")`, the first two lines match, but the third call throws a `NullPointerException`.

</details>

**15.** Why does the `Integer` cache hold only -128..127, and what would caching every positive `int` cost?
<details><summary>Answer</summary>

Small numbers are by far the most common boxed values. Caching them avoids most of the new objects, for about 5 KB.

Each cached `Integer` costs about 20 bytes, and the JVM builds the cache at startup. Caching up to 2^31 would take roughly 43-51 GB and minutes of startup.

</details>

**16.** Is `final` on a local variable visible to the JVM? On a field?
<details><summary>Answer</summary>

- **On a local, no.** `javac` checks it and erases it, and the instructions are the same as without `final`.
- **On a field, yes.** The class file keeps `ACC_FINAL`. In ordinary code, the JVM lets only the constructor set it (or the static initialiser, for a `static final` field). Deep reflection can still change an instance `final` field on Java 25, and Java 26 starts warning about it.

</details>

---

## References

**The Java Language Specification, Java SE 25**

- [§3.10.5 String Literals](https://docs.oracle.com/javase/specs/jls/se25/html/jls-3.html#jls-3.10.5): literals are interned
- [§4.12.4 `final` Variables](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.12.4): what a constant variable is
- [§5.1.7 Boxing Conversion](https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.7) and [§5.1.8 Unboxing Conversion](https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.8)
- [§15.25 Conditional Operator `? :`](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.25): which type the result has
- [§15.29 Constant Expressions](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.29)
- [§17.5 `final` Field Semantics](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html#jls-17.5)

**The Java Virtual Machine Specification, Java SE 25**

- [§4.5 Fields](https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-4.html#jvms-4.5): the access flags, including `ACC_FINAL`
- [§5.1 The Run-Time Constant Pool](https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-5.html#jvms-5.1) and [§5.4.3 Resolution](https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-5.html#jvms-5.4.3)

**API documentation, Java SE 25**

- [`String`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html): `equals`, `hashCode`, `intern`
- [`Objects`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Objects.html): `equals(a, b)`, safe when either is `null`
- [`Integer`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Integer.html) and [`Long`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Long.html): `valueOf`, its cache, and `equals`
- [Value-based Classes](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/doc-files/ValueBased.html)

**JDK Enhancement Proposals**

- [JEP 390: Warnings for Value-Based Classes](https://openjdk.org/jeps/390) (Java 16)
- [JEP 192: String Deduplication in G1](https://openjdk.org/jeps/192)
- [JEP 500: Prepare to Make Final Mean Final](https://openjdk.org/jeps/500) (Java 26)

**Book**

- Joshua Bloch, [*Effective Java*, 3rd Edition](https://www.informit.com/store/effective-java-9780134685991): Item 6 (avoid creating unnecessary objects), Item 17 (minimize mutability), Item 61 (prefer primitive types to boxed primitives)

**Course sources**

- Playbook 6.1, Topic 4, and Roadmap M1
