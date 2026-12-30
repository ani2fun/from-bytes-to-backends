---
title: "Control Flow: Deciding What Runs, and How Many Times"
summary: "Conditions, switch statements and expressions, loops, break and continue: which lines run, how many times, and the mistakes that javac does and doesn't catch."
---

# Control Flow: Deciding What Runs, and How Many Times

*Java from Zero · Unit 1 · Lesson 4*

> **About the examples:** I compiled and ran every program in this chapter, and copied every output and compiler message from a real run on JDK 21. The newest features used here arrived in Java 14 (switch expressions) and Java 21 (`case null`), so the results are the same on JDK 25. Newer compilers sometimes word their error messages slightly differently.

## The short version

If you only reread one part, make it this one:

1. **A condition must be a `boolean`.** Java has no "truthiness", the C rule that any non-zero value counts as true. `if (count)` and `if (ptr)` don't compile, and neither does C's classic typo `if (x = 5)` for an `int`.
2. **`&&` and `||` short-circuit; `&` and `|` don't.** To short-circuit is to stop as soon as the answer is known. On booleans, `&` and `|` always evaluate both sides. On integers they're bitwise operators, which is why `case 2 | 3` quietly means `case 3`.
3. **An else-if chain runs the first branch whose test is true,** and skips the rest. Put the narrower test first.
4. **A `switch` compares one value against constants.** The value can be an `int` or a smaller integer type, a `String` or an enum. It can't be a `long`, `float`, `double` or `boolean`.
5. **Colon labels fall through; arrow labels don't.** With `case 2:`, control runs on into the next case until a `break`, exactly as in C. With `case 2 ->`, exactly one arm runs. Use arrows by default.
6. **A switch expression produces a value.** Commas list several labels. An arm with a block hands back its value with `yield`. The expression must cover every possible input.
7. **In an enum switch expression, list every constant and leave out `default`.** Then, when someone adds a constant, the compiler tells you about every switch you need to update.
8. **`while` tests first, so it may run zero times. `do-while` tests last, so it runs at least once.** `for` is a `while` with its counting on one line.
9. **`for (int i = a; i < b; i++)` runs `b - a` times.** Before you write a loop body, write down its first value, last value and number of passes.
10. **The enhanced `for` gives you a copy of each element, and no index.** Assigning to the copy changes nothing in the array.
11. **`continue` jumps to the update in a `for`, but straight to the test in a `while`.** So a `continue` above your `i++` can loop forever.
12. **`break` leaves the innermost loop or switch.** To leave an outer loop, label it and `break` the label.
13. **javac follows every path through your code.** All of these are compile errors: reading a local variable before it has a value, statements that can never run, a missing `return`, and a switch expression that doesn't cover every input.
14. **Predict the output, then copy the real output from the console.** If you retype the "actual" output, you tend to repeat your prediction, bugs included.

---

## 1. Conditions: booleans only

`if (...) { } else if (...) { } else { }` reads exactly as it does in C, with one strict rule: the condition must have type `boolean`. C treats 0 and `NULL` as false and everything else as true. Java has no such rule. So every C shortcut that relies on it becomes a compile error:

| C habit | The Java way | What javac says |
| --- | --- | --- |
| `if (count)` | `if (count != 0)` | `incompatible types: int cannot be converted to boolean` |
| `if (ptr)` | `if (ref != null)` | the same kind of error |
| `if (x = 5)`, the classic typo | a compile error for an `int` | `incompatible types: int cannot be converted to boolean` |

### The one hole that's left

The assignment typo still compiles when the variable is itself a `boolean`. The reason is that an assignment has a value of its own: the value it assigned. Here, that value is `true`, a perfectly good condition:

```java
boolean done = false;
if (done = true) {                       // assigns true, then tests it: always runs
    System.out.println("done is now " + done);
}
```

```
done is now true
```

The cure is never to compare a boolean with `true` or `false`. Write `if (done)` and `if (!done)`. They also read better: "if done", "if not done".

### Short-circuit, and the two meanings of `&` and `|`

`&&` ("and") and `||` ("or") stop as soon as the answer is known, just as in C. You do the same in daily life. If a shop is closed, you don't go on to check whether it has your size. That's what makes `s != null && s.isEmpty()` safe: if `s` is null, the left side is false, and `s.isEmpty()` never runs.

Java also lets `&` and `|` work on booleans, but they **always evaluate both sides**:

```java
String s = null;
if (s != null & s.isEmpty()) { ... }     // single &: both sides run
```

```
Cannot invoke "String.isEmpty()" because "<local5>" is null
```

On integers, `&` and `|` are the bitwise operators from C, which work on the individual bits. So `2 | 3` is not "2 or 3". It's a number: binary `10 | 11` = `11`, which is 3. Remember this one, because it comes back in the case study.

For conditions, always use `&&` and `||`.

### The ternary operator

`cond ? a : b` means "if `cond` is true, the value is `a`; otherwise it's `b`". It's an expression, as in C: `String word = n == 1 ? "item" : "items";`

Keep it to one short decision per line. Nested ternaries are hard to read and easy to get wrong.

### Else-if chains: the first true test wins

Java tests an else-if chain from top to bottom. It runs the first branch whose test is true, and skips every branch below it. So the order matters whenever one test is a special case of another:

```java
static String wrongOrder(int code) {
    if (code >= 400) {
        return "client error";
    } else if (code >= 500) {          // never reached: every code >= 500 is also >= 400
        return "server error";
    } else {
        return "ok";
    }
}
```

```
503, wrong order: client error
503, right order: server error
```

```mermaid
flowchart TD
    A(["code = 503"]) --> B{"code >= 400 ?"}
    B -->|"true: first true test wins"| C["return client error"]
    B -->|false| D{"code >= 500 ?"}
    D -->|true| E["return server error<br/>(never reached by any code >= 400)"]
    D -->|false| F["return ok"]
```

**What to notice:** once `code >= 400` is true, the chain is over. It works like a mail sorter who drops each letter into the first box whose label fits. If the "any letter" box comes first, the "urgent" box stays empty. Put the narrower test, `code >= 500`, first.

### The dangling else

An `else` belongs to the nearest `if` that doesn't have one yet, whatever the indentation suggests. C has the same rule:

```java
int x = 5;
if (x > 10)
    if (x > 20) System.out.println("huge");
else System.out.println("which if owns this else?");   // the INNER if's
```

This prints nothing. The `else` belongs to `if (x > 20)`, and the program never reaches that `if`, because `x > 10` is false. Always use braces, even around a single line.

### Guard clauses

A **guard clause** works like a doorman: it turns bad input away at the entrance, so nobody inside has to deal with it. When some inputs are invalid, reject them first, with `continue` (in a loop) or `return` (in a method). The main path then stays unindented:

```java
for (int code : codes) {
    if (code < 100 || code > 599) {   // the guard: bad input leaves early
        continue;
    }
    // the main path, one level deep
}
```

The alternative is to wrap the main path in `if (valid) { if (...) { if (...) {` and so on. That builds a pyramid that's hard to read and easy to break. Code reviewers often object to nesting that's three or four levels deep.

---

## 2. `switch`: one value against a list of constants

A `switch` compares one value, the **selector**, against a list of constant **labels**. Use it for the question "which of these exact values is it?" Use `if` for ranges and mixed conditions, such as `code >= 500` or `a && b`.

### What you can switch on

- **Allowed selectors:** `int` and the smaller integer types (`byte`, `short`, `char`), their wrapper classes (object versions, such as `Integer`), `String`, and enums.
- **Not allowed:** `long`, `float`, `double` and `boolean`. A `long` selector gives `selector type long is not allowed`. C is different here: it switches on any integer type.
- **Labels must be constants.** `case k ->` with an ordinary variable `k` gives `constant expression required`. A constant *expression* is fine, though, and javac works out its value: `case 60 * 60 ->` is `case 3600`.
- **Since Java 21**, a switch can also match on the *type* of an object (`case Circle c ->`). That's called pattern matching, and it comes later in the book.
- **Java 25 previews primitive selectors.** JEP 507 ("Primitive Types in Patterns, `instanceof`, and `switch`", third preview, delivered in JDK 25) allows `long`, `float`, `double` and `boolean` selectors. A *preview* feature is unfinished. It stays off unless you compile and run with `--enable-preview`, so don't rely on it in production code.

### Two independent choices: label style and use

When you write a switch, you make two separate choices.

**1. The label style.**

- **Colon labels**, `case 2:`, *fall through*. Control enters at the matching label and runs on through the cases below it until it reaches a `break`.
- **Arrow labels**, `case 2 ->`, run exactly one arm (the code after one arrow) and never fall through.

**2. The use.**

- A **switch statement** *does* something, like C's switch.
- A **switch expression** *produces a value* that you assign or return. C has nothing like it. Java has had it since Java 14.

Together, they give four combinations:

| | Colon labels `case 2:` | Arrow labels `case 2 ->` |
| --- | --- | --- |
| **Statement** (does something) | C's switch: falls through until `break` | one arm runs; no `break` needed |
| **Expression** (produces a value) | falls through; `yield` gives the value. Rarely a good idea | one arm runs; its expression is the value, or a block ends with `yield value;` |

You can't mix the two label styles in one switch. If you try, javac says `different case kinds used in the switch`.

**Default to arrow labels.** Use colon labels only when you want fall-through on purpose, and say so in a comment.

### Fall-through, pictured

Think of colon labels as floors, and of the selector as the lift. The lift takes you to one floor. From there, you walk down the stairs through every floor below, until a `break` lets you out.

Here's a switch statement that falls through on purpose. The more severe the alert, the more actions it triggers:

```java
int severity = 2;                        // 3 = page someone, 2 = ticket, 1 = log only
switch (severity) {
    case 3:
        System.out.println("page the on-call engineer");
        // no break: falls into case 2 on purpose
    case 2:
        System.out.println("open a ticket");
        // no break: falls into case 1 on purpose
    case 1:
        System.out.println("write a log line");
        break;                           // the only exit
    default:
        System.out.println("ignore");
}
```

```
open a ticket
write a log line
```

```mermaid
flowchart TB
    subgraph colon["Colon labels: case 2:"]
        direction TB
        S1{{"switch (severity)<br/>severity = 2"}} -->|"jumps to case 2"| C2["case 2:<br/>open a ticket"]
        C3["case 3:<br/>page on-call"] -.->|"falls through"| C2
        C2 -->|"falls through"| C1["case 1:<br/>write a log line<br/>break;"]
        C1 -->|"break"| E1(["after the switch"])
        D1["default:<br/>ignore"] --> E1
    end
    subgraph arrow["Arrow labels: case 2 ->"]
        direction TB
        S2{{"switch (severity)<br/>severity = 2"}} -->|"jumps to case 2"| A2["case 2 -><br/>open a ticket"]
        A3["case 3 -><br/>page on-call"] --> E2(["after the switch"])
        A2 --> E2
        A1["case 1 -><br/>write a log line"] --> E2
        AD["default -><br/>ignore"] --> E2
    end
```

**What to notice:** with colon labels, control enters at the matching label and runs downward until a `break`. With arrow labels, every arm has its own exit straight to the end.

Accidental fall-through is a classic bug. Picture a pricing switch where `case GOLD:` has no `break` and runs on into `case SILVER:`. Gold customers now get both discounts. `javac -Xlint:fallthrough` warns about it (`warning: [fallthrough] possible fall-through into case`), but that check is off by default, and plain `javac` prints nothing. Arrow labels remove the problem entirely.

### Switch expressions

A switch expression is a switch that produces a value, so you can put it on the right of an `=`:

```java
String kind = switch (code / 100) {          // 404 / 100 is 4: integer division
    case 2 -> "success";
    case 1, 3 -> "info or redirect";         // a comma lists several labels for one arm
    case 4, 5 -> {                           // a block arm: run statements, then yield the value
        boolean serverSide = code >= 500;
        yield serverSide ? "server error" : "client error";
    }
    default -> throw new IllegalStateException("impossible class: " + code);
};                                           // the semicolon ends the assignment
```

What each piece does:

- **A comma lists labels.** `case 1, 3 ->` matches 1 or 3. In C, you'd stack `case 1: case 3:` and rely on fall-through.
- **`yield` ends a block arm with its value.** `yield` is to a switch arm what `return` is to a method.
  - You can't use `return` inside a switch expression (`attempt to return out of a switch expression`).
  - A block arm that ends without `yield` or `throw` gives `switch rule completes without providing a value`.
- **An arm may `throw`** instead of producing a value, as the `default` arm above does.
- **It must be exhaustive,** which means that every possible selector has a value. For an `int`, you need a `default` arm. Without one, javac says `the switch expression does not cover all possible input values`.

### Enums: let the compiler keep the list

An *enum* is a type with a fixed list of named constants, such as `enum Status { PAID, SHIPPED }`. Enums get a full chapter later. Here's what matters for switch.

If a switch expression lists every constant of an enum, it's exhaustive, so it needs no `default`. Leave `default` out. Then, when someone adds a constant, every switch expression that misses it stops compiling, and you get a free to-do list. A `default` arm would hide the new constant.

But what happens if the enum changes and nobody recompiles the switch? In production, this can happen when a service runs with a newer version of a library than the one it was compiled against. Here's an experiment, with two files:

```java
public enum Status { PAID, SHIPPED }

public class Label {
    static String label(Status s) {
        return switch (s) {          // no default: covers every constant, so javac accepts it
            case PAID -> "paid";
            case SHIPPED -> "on its way";
        };
    }
    static void notify(Status s) {
        switch (s) {                 // a switch STATEMENT: not required to cover everything
            case PAID -> System.out.println("email: payment received");
            case SHIPPED -> System.out.println("email: tracking number");
        }
    }
    public static void main(String[] args) {
        Status s = Status.valueOf(args[0]);
        notify(s);
        System.out.println(label(s));
    }
}
```

Compile both files. Then add `REFUNDED` to the enum, and recompile **only** `Status.java`:

```text
$ java Label REFUNDED
Exception in thread "main" java.lang.MatchException
	at Label.label(Label.java:3)
	at Label.main(Label.java:17)
```

Look at what each switch did with the constant it didn't know:

- **The switch statement printed nothing at all.** Nobody would notice.
- **The switch expression threw.** When an exhaustive enum switch has no `default`, javac adds a hidden one that throws. Since Java 21, that's a `MatchException`. Before that, it was an `IncompatibleClassChangeError` (JEP 441).

Recompiling `Label.java` turns the problem into a compile error, which is where you want it:

```text
Label.java:3: error: the switch expression does not cover all possible input values
```

### Under the hood: jump tables and string switches

You can skip this part on a first read. It shows what javac turns a switch into: one of two bytecode instructions. Here are three small switches, disassembled with `javap -c` (the JDK tool that prints a `.class` file's bytecode). The number after each label is the bytecode position to jump to:

```text
static String dense(int);        // case 1, 2, 3, 4
   1: tableswitch   { // 1 to 4
                 1: 32
                 2: 37
                 3: 42
                 4: 47
           default: 52 }

static String sparse(int);       // case 200, 404, 503
   1: lookupswitch  { // 3
               200: 36
               404: 41
               503: 46
           default: 51 }

static int byName(String);       // case "GET", "POST"
   5: invokevirtual String.hashCode
   8: lookupswitch  { 70454: 36   2461856: 50   default: 61 }
  39: invokevirtual String.equals          // confirms it really is "GET"
```

- **Dense labels become `tableswitch`.** "Dense" means close together, like 1, 2, 3, 4. This is a jump table indexed by the value itself, so finding the arm takes one step, however many cases there are. It works like hotel room numbers: you go straight to room 4 without checking rooms 1 to 3. gcc builds the same kind of table for a dense C switch.
- **Sparse labels become `lookupswitch`.** "Sparse" means far apart, like 200, 404, 503. This is a list of key and target pairs. The list is sorted, so the JVM can search it faster than one entry at a time.
- **A `String` switch takes two steps.** First comes a `lookupswitch` on `hashCode()` (an `int` computed from the characters). Then `equals` confirms the match, because two different strings can share a hash code. A second, hidden switch then jumps to the right arm.
- **So a `null` selector throws.** `byName(null)` fails with `NullPointerException: Cannot invoke "String.hashCode()" because "<local1>" is null`. The message gives away the hidden `hashCode()` call.
- **Java 21 lets you handle null in the switch itself,** with a `case null` arm:

```java
static int byName(String s) {
    return switch (s) {
        case null -> -1;          // without this arm, a null s throws NullPointerException
        case "GET" -> 1;
        case "POST" -> 2;
        default -> 0;
    };
}
```

With this version, `byName(null)`, `byName("GET")` and `byName("PUT")` return `-1 1 0`.

When a method runs often enough, the JVM's JIT compiler turns these instructions into machine code: a real jump table, or a chain of compares and branches.

---

## 3. Loops: `for`, `while` and `do-while`

Java has the same three loops as C, with the same syntax. They differ in *when* they test the condition.

**`while (cond) { body }`** tests *before* each pass, so it may run zero times. Use it when you don't know the number of passes in advance. It's like looking in the fridge before each snack: if it's empty the first time, you eat nothing.

**`do { body } while (cond);`** tests *after* each pass, so the body always runs at least once. Note the semicolon at the end. Use it when you must act before you can test:

- a retry: call first, then check the reply;
- asking for input until it's valid;
- counting the digits of a number (0 still has one digit).

**`for (init; cond; update) { body }`** is a `while` loop with its bookkeeping on one line. `init` runs once. Then the loop goes cond → body → update → cond → body → update, and so on. Use it for counting.

```mermaid
flowchart LR
    subgraph forLoop["for (init; cond; update)"]
        direction TB
        I["init<br/>runs once"] --> C{"cond?"}
        C -->|true| B["body"]
        B --> U["update<br/>e.g. i++"]
        U --> C
        C -->|false| X(["after the loop"])
        B -.->|"continue"| U
        B -.->|"break"| X
    end
    subgraph whileLoop["while (cond)"]
        direction TB
        WC{"cond?"} -->|true| WB["body<br/>(your i++ lives in here)"]
        WB --> WC
        WC -->|false| WX(["after the loop"])
        WB -.->|"continue"| WC
        WB -.->|"break"| WX
    end
    subgraph doLoop["do { body } while (cond);"]
        direction TB
        DB["body<br/>runs first"] --> DC{"cond?"}
        DC -->|true| DB
        DC -->|false| DX(["after the loop"])
        DB -.->|"continue"| DC
        DB -.->|"break"| DX
    end
```

**What to notice:** `continue` ends the current pass early, but it doesn't go to the same place in every loop. In a `for`, it jumps to the update, so `i++` still runs. In a `while`, it jumps straight back to the condition, and skips any `i++` you put at the bottom of the body.

That difference causes a classic infinite loop:

```java
int i = 0;
while (i < 5) {
    if (i == 2) continue;     // jumps to the test: i++ below never runs again
    i++;
}
```

I added a safety counter to stop it. After 20 passes, the loop was still stuck at `i = 2`.

### Counting passes without tracing

In `for (int i = a; i < b; i++)`, `i` takes the values `a`, `a + 1`, …, `b - 1`. That's **`b - a` passes**.

This range includes its start and excludes its end. It's called *half-open*, and it's written [a, b). It's Java's usual shape, because indexes run from 0 to `length - 1`: `for (int i = 0; i < n; i++)` runs exactly `n` times. With `<=` instead of `<`, you get `b - a + 1` passes.

Before you write a loop's body, write down three things: its **first value**, its **last value** and its **number of passes**. For example, take the last `k` positions of `0 … n-1`:

- first value: `n - k`
- last value: `n - 1`
- number of passes: `k`

So the header is `for (int i = n - k; i < n; i++)`.

<svg xmlns="http://www.w3.org/2000/svg" width="720" height="330" viewBox="0 0 720 330" font-family="Helvetica, Arial, sans-serif" font-size="14">
<rect x="0.5" y="0.5" width="719" height="329" rx="10" fill="#ffffff" stroke="#d0d7de"/>
<text x="24" y="32" font-size="16" font-weight="bold" fill="#1f2328">Which indexes a loop visits, for an array of n = 8</text>
<text x="24" y="64" font-family="Menlo, Consolas, monospace" font-size="13" fill="#1f2328">for (int i = 0; i &lt; n; i++)</text>
<text x="696" y="64" text-anchor="end" fill="#57606a">first 0, last 7: 8 passes</text>
<rect x="24" y="74" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="57" y="100" text-anchor="middle" fill="#1f2328">0</text>
<rect x="98" y="74" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="131" y="100" text-anchor="middle" fill="#1f2328">1</text>
<rect x="172" y="74" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="205" y="100" text-anchor="middle" fill="#1f2328">2</text>
<rect x="246" y="74" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="279" y="100" text-anchor="middle" fill="#1f2328">3</text>
<rect x="320" y="74" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="353" y="100" text-anchor="middle" fill="#1f2328">4</text>
<rect x="394" y="74" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="427" y="100" text-anchor="middle" fill="#1f2328">5</text>
<rect x="468" y="74" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="501" y="100" text-anchor="middle" fill="#1f2328">6</text>
<rect x="542" y="74" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="575" y="100" text-anchor="middle" fill="#1f2328">7</text>
<rect x="616" y="74" width="66" height="40" rx="5" fill="#ffffff" stroke="#8c959f" stroke-dasharray="5 4"/><text x="649" y="100" text-anchor="middle" fill="#8c959f">8 = n</text>
<text x="24" y="152" font-family="Menlo, Consolas, monospace" font-size="13" fill="#1f2328">for (int i = n - k; i &lt; n; i++)</text>
<text x="696" y="152" text-anchor="end" fill="#57606a">k = 3: first 5, last 7: 3 passes</text>
<rect x="24" y="162" width="66" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/><text x="57" y="188" text-anchor="middle" fill="#8c959f">0</text>
<rect x="98" y="162" width="66" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/><text x="131" y="188" text-anchor="middle" fill="#8c959f">1</text>
<rect x="172" y="162" width="66" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/><text x="205" y="188" text-anchor="middle" fill="#8c959f">2</text>
<rect x="246" y="162" width="66" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/><text x="279" y="188" text-anchor="middle" fill="#8c959f">3</text>
<rect x="320" y="162" width="66" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/><text x="353" y="188" text-anchor="middle" fill="#8c959f">4</text>
<rect x="394" y="162" width="66" height="40" rx="5" fill="#fff1e5" stroke="#bc4c00"/><text x="427" y="188" text-anchor="middle" fill="#1f2328">5</text>
<rect x="468" y="162" width="66" height="40" rx="5" fill="#fff1e5" stroke="#bc4c00"/><text x="501" y="188" text-anchor="middle" fill="#1f2328">6</text>
<rect x="542" y="162" width="66" height="40" rx="5" fill="#fff1e5" stroke="#bc4c00"/><text x="575" y="188" text-anchor="middle" fill="#1f2328">7</text>
<rect x="616" y="162" width="66" height="40" rx="5" fill="#ffffff" stroke="#8c959f" stroke-dasharray="5 4"/><text x="649" y="188" text-anchor="middle" fill="#8c959f">8 = n</text>
<text x="24" y="240" font-family="Menlo, Consolas, monospace" font-size="13" fill="#1f2328">for (int i = 0; i &lt;= n; i++)</text>
<text x="696" y="240" text-anchor="end" fill="#57606a">first 0, last 8: 9 passes, one too many</text>
<rect x="24" y="250" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="57" y="276" text-anchor="middle" fill="#1f2328">0</text>
<rect x="98" y="250" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="131" y="276" text-anchor="middle" fill="#1f2328">1</text>
<rect x="172" y="250" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="205" y="276" text-anchor="middle" fill="#1f2328">2</text>
<rect x="246" y="250" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="279" y="276" text-anchor="middle" fill="#1f2328">3</text>
<rect x="320" y="250" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="353" y="276" text-anchor="middle" fill="#1f2328">4</text>
<rect x="394" y="250" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="427" y="276" text-anchor="middle" fill="#1f2328">5</text>
<rect x="468" y="250" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="501" y="276" text-anchor="middle" fill="#1f2328">6</text>
<rect x="542" y="250" width="66" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="575" y="276" text-anchor="middle" fill="#1f2328">7</text>
<rect x="616" y="250" width="66" height="40" rx="5" fill="#ffebe9" stroke="#cf222e" stroke-width="2"/><text x="649" y="276" text-anchor="middle" fill="#cf222e">8</text>
<text x="696" y="314" text-anchor="end" fill="#cf222e">a[8] throws ArrayIndexOutOfBoundsException</text>
</svg>

**What to notice:** `i < n` stops just before `n`, so the loop never visits the dashed cell. `<=` does visit it, and an array has no element there.

### Where C habits mislead

- **No shadowing.** A variable declared in the loop header, like `int i`, exists only inside the loop, as in C99. But Java doesn't let you declare a local variable with the same name as another local that's still in scope (still usable at that point). `int i = 10; for (int i = 0; …)` gives `variable i is already defined in method main(String[])`. C allows this, and calls it *shadowing*. It's a classic source of bugs.
- **Several variables in one header.** You can declare several variables of one type and update several of them: `for (int lo = 0, hi = n - 1; lo < hi; lo++, hi--)`. This two-index shape comes back in the algorithms chapters. Outside the `for` header, Java has no comma operator.
- **Java checks bounds.** A loop with `i <= values.length` throws `ArrayIndexOutOfBoundsException` on its last pass. C would silently read past the end of the array.
- **Infinite loops** are written `while (true)` or `for (;;)`, with a `break` inside.

### Counters that can't reach the end

```java
for (byte b = 0; b < 200; b++) { ... }             // a byte never reaches 200
for (double d = 0.0; d != 1.0; d += 0.1) { ... }   // d never equals 1.0 exactly
```

Both loops run forever. Here's what they did with a safety counter added to stop them:

```text
byte loop: still going after 300 passes, b = 43
double loop: still going, d = 1.0999999999999999
```

Why does neither one finish?

- **The `byte` loop.** A `byte` tops out at 127, and `b++` wraps it around to -128. So `b < 200` is always true.
- **The `double` loop.** `d` goes from `0.9999999999999999` straight to `1.0999999999999999`, because 0.1 has no exact binary form. It never equals `1.0` exactly.

Count with `int`s, and compare `double`s with `<` or `>`, never `!=`.

### The stray semicolon

```java
int n = 0;
for (int k = 0; k < 3; k++);     // the ; is the loop's entire body
{
    n++;                         // an ordinary block that runs once, after the loop
}
System.out.println("n = " + n);
```

```
n = 1
```

The loop ran its empty body three times, and then the block ran once. `if (x > 0);` has the same problem: the `;` is the whole `if` body, and the block after it always runs.

---

## 4. The enhanced `for` (for-each)

Read `for (int code : codes)` as "for each `code` in `codes`". It works on arrays and on anything *iterable*, meaning anything Java can go through one element at a time, such as lists and sets. For an array, javac rewrites it as an ordinary index loop. Roughly:

```java
for (int v : values) { total += v; }          // what you write

int[] arr$ = values;                          // roughly what javac generates
int len$ = arr$.length;
for (int i$ = 0; i$ < len$; i$++) {
    int v = arr$[i$];                         // v is a COPY of the element
    total += v;
}
```

You can see the rewrite in the bytecode. Compile with debug information, and `javap -c -l` lists the method's local variables. Three of the slots the loop uses have no names in that list. They're the hidden variables javac added: a copy of the array reference, its length and the index.

Three things follow from the rewrite:

1. **`v` is a copy.** Assigning to it changes nothing in the array. It's like writing on a photocopy: the original stays clean. After `for (int p : prices) { p = p * 2; }`, `prices` still holds `10 20 30`. In C, you'd get the same from `int p = prices[i]; p *= 2;`. To change elements, use an index loop.
2. **There's no index.** You can't go backwards, look at a neighbour or skip ahead. Use an index loop for those too.
3. **For a list, javac uses an *iterator*,** an object that hands out the elements one at a time (`hasNext()`, then `next()`). If you add or remove elements during the loop, you usually get a `ConcurrentModificationException`. The chapter on arrays and lists shows it.

---

## 5. `break`, `continue` and labels

- **`break`** leaves the innermost loop or switch immediately.
- **`continue`** ends the current pass, and the loop goes on with the next one. Outside a loop, it's a compile error: `continue outside of loop`.
- **A label** is a name you write before a loop, such as `search: for (...)`. `break search;` leaves that loop, however deeply nested you are. `continue search;` jumps to that loop's next pass. In C, you'd use `goto` or a `found` flag for this. In Java, `goto` is a reserved word, but it does nothing.

### A switch inside a loop

A plain `break` inside a switch leaves the *switch*, not the loop around it. C has the same trap:

```java
String[] commands = {"add", "add", "quit", "add"};

int added = 0;
for (String c : commands) {
    switch (c) {
        case "add" -> added++;
        case "quit" -> { break; }          // leaves the SWITCH, and the loop carries on
        default -> System.out.println("unknown: " + c);
    }
}
System.out.println("plain break:   added " + added);

added = 0;
reading:
for (String c : commands) {
    switch (c) {
        case "add" -> added++;
        case "quit" -> { break reading; }  // leaves the LOOP
        default -> System.out.println("unknown: " + c);
    }
}
System.out.println("labeled break: added " + added);
```

```
plain break:   added 3
labeled break: added 2
```

The plain `break` left only the switch. So the loop carried on after the `"quit"` command, and counted the `"add"` that came after it.

---

## 6. What javac checks for you

javac runs **flow analysis**: at compile time, it follows every possible path through your branches and loops. It's like a proofreader who checks every route through your code before anyone runs it. Each of these is a compile error in Java:

| Code | What javac says | What C would do |
| --- | --- | --- |
| A local variable read before every path has assigned it | `variable paid might not have been initialized` | read garbage |
| A statement right after `break`, `continue` or `return` | `unreachable statement` | compile it, maybe with a warning |
| An `int` switch expression with no `default` | `the switch expression does not cover all possible input values` | (C has no switch expressions) |
| A method that can reach its end without returning a value | `missing return statement` | compile it, then return garbage |

The first rule is called *definite assignment*: every path must give a variable a value before anything reads it. The rule is smarter than it looks. This code is fine, because the body of a `do-while` always runs before the condition reads `paid`:

```java
boolean paid;                         // no value yet
do {
    paid = paymentReplies[attempt];
    attempt++;
} while (!paid && attempt < maxAttempts);
```

The same code as a `while` loop fails with `variable paid might not have been initialized`. A `while` might test `!paid` before the body has ever run.

---

## 7. Worked example: a server report

This program works through one hour of an imaginary web server's HTTP status codes, the numbers a server sends back with each reply (200 means "OK", 404 means "not found"). Each numbered part of the program uses one construct.

**Faded version.** It compiles, but six steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output.

```java run
// File: ServerReport.java
public class ServerReport {
    public static void main(String[] args) {
        int[] codes = {200, 404, 0, 201, 503, 302, 200, 500};   // one hour of HTTP status codes; 0 is a corrupt log line

        // 1) Enhanced for + continue + a switch EXPRESSION
        int counted = 0;
        int errors = 0;
        for (int code : codes) {                                 // "for each code in codes": a copy of each element, no index
            if (code < 100 || code > 599) {                      // guard clause: reject bad input first...
                System.out.println(code + " -> skipped");
                continue;                                        // ...and jump straight to the next element
            }
            String kind = switch (code / 100) {                  // integer division: 404 / 100 is 4
                case 2 -> "success";
                case 1, 3 -> "info or redirect";                 // two labels share one arm
                // TODO 1: use a block arm: 500 and above must yield "server error".
                case 4, 5 -> "client error";   // replace this line
                default -> throw new IllegalStateException("impossible class: " + code);  // required: must cover every int
            };                                                   // the semicolon ends the assignment statement
            counted++;
            if (code >= 400) {
                errors++;
            }
            System.out.println(code + " -> " + kind);
        }

        // 2) if / else if / else: ranges and conditions, checked top to bottom, first true wins
        String health;                                           // no value yet: javac checks every path assigns one
        if (errors == 0) {
            health = "healthy";
        // TODO 2: degraded means at most a QUARTER failed. Test it without dividing.
        } else if (errors <= counted) {   // replace this line
            health = "degraded";
        } else {
            health = "failing";
        }
        System.out.println("counted " + counted + ", errors " + errors + ", " + health);

        // 3) Index for + break: where is the FIRST server error?
        int firstServerError = -1;                               // -1 means "not found", the same habit as in C
        for (int i = 0; i < codes.length; i++) {                 // i = 0 .. length - 1: runs codes.length times
            if (codes[i] >= 500) {
                firstServerError = i;
                // TODO 3: stop at the first match.
            }
        }
        System.out.println("first server error at index " + firstServerError);

        // 4) Old-style switch STATEMENT: colon labels fall through, exactly as in C
        int severity = 2;                                        // 3 = page someone, 2 = ticket, 1 = log only
        switch (severity) {
            case 3:
                System.out.println("page the on-call engineer");
                // no break: falls into case 2 on purpose
            case 2:
                System.out.println("open a ticket");
                // no break: falls into case 1 on purpose
            case 1:
                System.out.println("write a log line");
                break;                                           // the only exit; without it control runs into default
            default:
                System.out.println("ignore");
        }

        // 5) do-while: the body runs at least once. A bounded retry.
        boolean[] paymentReplies = {false, false, true};         // fails twice, then succeeds: fixed, so every run is the same
        int maxAttempts = 3;
        int attempt = 0;
        boolean paid;                                            // unassigned is fine: the body always runs before the test
        do {
            paid = paymentReplies[attempt];                      // "call" the payment service
            attempt++;
            System.out.println("attempt " + attempt + ": " + (paid ? "paid" : "failed"));
        // TODO 4: go on while it is not paid AND there are attempts left.
        } while (false);   // replace this line
        System.out.println(paid ? "order confirmed" : "gave up after " + attempt + " attempts");

        // 6) while: repeat while a condition holds. Here, an exponential backoff schedule.
        int delayMs = 100;
        int totalWaitMs = 0;
        // TODO 5: repeat while the delay is at most 2,000 ms.
        while (delayMs < 100) {   // replace this line
            totalWaitMs += delayMs;
            delayMs *= 2;                                        // 100, 200, 400, ... doubles every pass
        }
        System.out.println("total wait " + totalWaitMs + " ms, next delay would be " + delayMs + " ms");

        // 7) Nested loops + a labeled break: two items that use up a gift card exactly
        int[] pricesCents = {700, 1_200, 450, 300, 950};
        int cardCents = 1_500;
        int first = -1;
        int second = -1;
        int comparisons = 0;
        search:                                                  // a label names the loop on the next line
        for (int i = 0; i < pricesCents.length; i++) {
            for (int j = i + 1; j < pricesCents.length; j++) {   // j starts after i: each pair once, never an item with itself
                comparisons++;
                if (pricesCents[i] + pricesCents[j] == cardCents) {
                    first = i;
                    second = j;
                    // TODO 6: this leaves only the inner loop. Leave both.
                    break;   // replace this line
                }
            }
        }
        System.out.println("items " + first + " and " + second + " after " + comparisons + " comparisons");
    }
}
```

Expected output:

```text
200 -> success
404 -> client error
0 -> skipped
201 -> success
503 -> server error
302 -> info or redirect
200 -> success
500 -> server error
counted 7, errors 3, failing
first server error at index 4
open a ticket
write a log line
attempt 1: failed
attempt 2: failed
attempt 3: paid
order confirmed
total wait 3100 ms, next delay would be 3200 ms
items 1 and 3 after 6 comparisons
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java run
// File: ServerReport.java
public class ServerReport {
    public static void main(String[] args) {
        int[] codes = {200, 404, 0, 201, 503, 302, 200, 500};   // one hour of HTTP status codes; 0 is a corrupt log line

        // 1) Enhanced for + continue + a switch EXPRESSION
        int counted = 0;
        int errors = 0;
        for (int code : codes) {                                 // "for each code in codes": a copy of each element, no index
            if (code < 100 || code > 599) {                      // guard clause: reject bad input first...
                System.out.println(code + " -> skipped");
                continue;                                        // ...and jump straight to the next element
            }
            String kind = switch (code / 100) {                  // integer division: 404 / 100 is 4
                case 2 -> "success";
                case 1, 3 -> "info or redirect";                 // two labels share one arm
                case 4, 5 -> {                                   // a block arm: run statements, then yield its value
                    boolean serverSide = code >= 500;
                    yield serverSide ? "server error" : "client error";
                }
                default -> throw new IllegalStateException("impossible class: " + code);  // required: must cover every int
            };                                                   // the semicolon ends the assignment statement
            counted++;
            if (code >= 400) {
                errors++;
            }
            System.out.println(code + " -> " + kind);
        }

        // 2) if / else if / else: ranges and conditions, checked top to bottom, first true wins
        String health;                                           // no value yet: javac checks every path assigns one
        if (errors == 0) {
            health = "healthy";
        } else if (errors * 4 <= counted) {                      // at most a quarter failed, with no division
            health = "degraded";
        } else {
            health = "failing";
        }
        System.out.println("counted " + counted + ", errors " + errors + ", " + health);

        // 3) Index for + break: where is the FIRST server error?
        int firstServerError = -1;                               // -1 means "not found", the same habit as in C
        for (int i = 0; i < codes.length; i++) {                 // i = 0 .. length - 1: runs codes.length times
            if (codes[i] >= 500) {
                firstServerError = i;
                break;                                           // leave the loop now: we only want the first
            }
        }
        System.out.println("first server error at index " + firstServerError);

        // 4) Old-style switch STATEMENT: colon labels fall through, exactly as in C
        int severity = 2;                                        // 3 = page someone, 2 = ticket, 1 = log only
        switch (severity) {
            case 3:
                System.out.println("page the on-call engineer");
                // no break: falls into case 2 on purpose
            case 2:
                System.out.println("open a ticket");
                // no break: falls into case 1 on purpose
            case 1:
                System.out.println("write a log line");
                break;                                           // the only exit; without it control runs into default
            default:
                System.out.println("ignore");
        }

        // 5) do-while: the body runs at least once. A bounded retry.
        boolean[] paymentReplies = {false, false, true};         // fails twice, then succeeds: fixed, so every run is the same
        int maxAttempts = 3;
        int attempt = 0;
        boolean paid;                                            // unassigned is fine: the body always runs before the test
        do {
            paid = paymentReplies[attempt];                      // "call" the payment service
            attempt++;
            System.out.println("attempt " + attempt + ": " + (paid ? "paid" : "failed"));
        } while (!paid && attempt < maxAttempts);                // stop on success OR when out of attempts
        System.out.println(paid ? "order confirmed" : "gave up after " + attempt + " attempts");

        // 6) while: repeat while a condition holds. Here, an exponential backoff schedule.
        int delayMs = 100;
        int totalWaitMs = 0;
        while (delayMs <= 2_000) {                               // tested BEFORE each pass: may run zero times
            totalWaitMs += delayMs;
            delayMs *= 2;                                        // 100, 200, 400, ... doubles every pass
        }
        System.out.println("total wait " + totalWaitMs + " ms, next delay would be " + delayMs + " ms");

        // 7) Nested loops + a labeled break: two items that use up a gift card exactly
        int[] pricesCents = {700, 1_200, 450, 300, 950};
        int cardCents = 1_500;
        int first = -1;
        int second = -1;
        int comparisons = 0;
        search:                                                  // a label names the loop on the next line
        for (int i = 0; i < pricesCents.length; i++) {
            for (int j = i + 1; j < pricesCents.length; j++) {   // j starts after i: each pair once, never an item with itself
                comparisons++;
                if (pricesCents[i] + pricesCents[j] == cardCents) {
                    first = i;
                    second = j;
                    break search;                                // leaves BOTH loops; a plain break leaves only the inner one
                }
            }
        }
        System.out.println("items " + first + " and " + second + " after " + comparisons + " comparisons");
    }
}
```

The output:

```text
200 -> success
404 -> client error
0 -> skipped
201 -> success
503 -> server error
302 -> info or redirect
200 -> success
500 -> server error
counted 7, errors 3, failing
first server error at index 4
open a ticket
write a log line
attempt 1: failed
attempt 2: failed
attempt 3: paid
order confirmed
total wait 3100 ms, next delay would be 3200 ms
items 1 and 3 after 6 comparisons
```

**Reading the output:**

- **`0 -> skipped`.** `continue` jumped past the switch and the counters, so the program doesn't count the corrupt line.
- **`failing`.** 3 errors × 4 = 12, which is more than the 7 lines counted. So the middle test is false, and the `else` runs.
- **Part 4 printed two lines.** Control entered at `case 2` and fell through into `case 1`. The `break` stopped it before `default`.
- **The backoff schedule** added 100 + 200 + 400 + 800 + 1,600 = 3,100 ms. The next delay, 3,200 ms, failed the test, so it wasn't added.
- **`items 1 and 3 after 6 comparisons`.** The match (1,200 + 300 cents) was the 6th pair checked. The picture shows which pairs the loops visit, and which ones `break search` skips:

<svg xmlns="http://www.w3.org/2000/svg" width="720" height="360" viewBox="0 0 720 360" font-family="Helvetica, Arial, sans-serif" font-size="14">
<rect x="0.5" y="0.5" width="719" height="359" rx="10" fill="#ffffff" stroke="#d0d7de"/>
<text x="24" y="32" font-size="16" font-weight="bold" fill="#1f2328">Section 7's nested loops: every pair (i, j) with j &gt; i, in visiting order</text>
<text x="221" y="62" text-anchor="middle" fill="#57606a">j = 0</text><text x="221" y="78" text-anchor="middle" font-size="12" fill="#57606a">700</text>
<text x="289" y="62" text-anchor="middle" fill="#57606a">j = 1</text><text x="289" y="78" text-anchor="middle" font-size="12" fill="#57606a">1,200</text>
<text x="357" y="62" text-anchor="middle" fill="#57606a">j = 2</text><text x="357" y="78" text-anchor="middle" font-size="12" fill="#57606a">450</text>
<text x="425" y="62" text-anchor="middle" fill="#57606a">j = 3</text><text x="425" y="78" text-anchor="middle" font-size="12" fill="#57606a">300</text>
<text x="493" y="62" text-anchor="middle" fill="#57606a">j = 4</text><text x="493" y="78" text-anchor="middle" font-size="12" fill="#57606a">950</text>
<text x="176" y="117" text-anchor="end" fill="#57606a">i = 0 · 700</text>
<text x="176" y="163" text-anchor="end" fill="#57606a">i = 1 · 1,200</text>
<text x="176" y="209" text-anchor="end" fill="#57606a">i = 2 · 450</text>
<text x="176" y="255" text-anchor="end" fill="#57606a">i = 3 · 300</text>
<text x="176" y="301" text-anchor="end" fill="#57606a">i = 4 · 950</text>
<rect x="190" y="92" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="258" y="92" width="62" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="289" y="108" text-anchor="middle" font-size="12" fill="#57606a">#1</text><text x="289" y="125" text-anchor="middle" fill="#1f2328">1,900</text>
<rect x="326" y="92" width="62" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="357" y="108" text-anchor="middle" font-size="12" fill="#57606a">#2</text><text x="357" y="125" text-anchor="middle" fill="#1f2328">1,150</text>
<rect x="394" y="92" width="62" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="425" y="108" text-anchor="middle" font-size="12" fill="#57606a">#3</text><text x="425" y="125" text-anchor="middle" fill="#1f2328">1,000</text>
<rect x="462" y="92" width="62" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="493" y="108" text-anchor="middle" font-size="12" fill="#57606a">#4</text><text x="493" y="125" text-anchor="middle" fill="#1f2328">1,650</text>
<rect x="190" y="138" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="258" y="138" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="326" y="138" width="62" height="40" rx="5" fill="#ddf4ff" stroke="#0969da"/><text x="357" y="154" text-anchor="middle" font-size="12" fill="#57606a">#5</text><text x="357" y="171" text-anchor="middle" fill="#1f2328">1,650</text>
<rect x="394" y="138" width="62" height="40" rx="5" fill="#dafbe1" stroke="#1a7f37" stroke-width="2"/><text x="425" y="154" text-anchor="middle" font-size="12" fill="#1a7f37">#6</text><text x="425" y="171" text-anchor="middle" font-weight="bold" fill="#1a7f37">1,500 ✓</text>
<rect x="462" y="138" width="62" height="40" rx="5" fill="#ffffff" stroke="#8c959f" stroke-dasharray="5 4"/><text x="493" y="163" text-anchor="middle" font-size="12" fill="#8c959f">skipped</text>
<rect x="190" y="184" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="258" y="184" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="326" y="184" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="394" y="184" width="62" height="40" rx="5" fill="#ffffff" stroke="#8c959f" stroke-dasharray="5 4"/><text x="425" y="209" text-anchor="middle" font-size="12" fill="#8c959f">skipped</text>
<rect x="462" y="184" width="62" height="40" rx="5" fill="#ffffff" stroke="#8c959f" stroke-dasharray="5 4"/><text x="493" y="209" text-anchor="middle" font-size="12" fill="#8c959f">skipped</text>
<rect x="190" y="230" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="258" y="230" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="326" y="230" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="394" y="230" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="462" y="230" width="62" height="40" rx="5" fill="#ffffff" stroke="#8c959f" stroke-dasharray="5 4"/><text x="493" y="255" text-anchor="middle" font-size="12" fill="#8c959f">skipped</text>
<rect x="190" y="276" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="258" y="276" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="326" y="276" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="394" y="276" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="462" y="276" width="62" height="40" rx="5" fill="#f6f8fa" stroke="#d0d7de"/>
<rect x="548" y="92" width="18" height="18" rx="3" fill="#ddf4ff" stroke="#0969da"/><text x="574" y="106" font-size="13" fill="#1f2328">checked, in order</text>
<rect x="548" y="124" width="18" height="18" rx="3" fill="#dafbe1" stroke="#1a7f37" stroke-width="2"/><text x="574" y="138" font-size="13" fill="#1f2328">match: break search</text>
<rect x="548" y="156" width="18" height="18" rx="3" fill="#ffffff" stroke="#8c959f" stroke-dasharray="4 3"/><text x="574" y="170" font-size="13" fill="#1f2328">never checked</text>
<rect x="548" y="188" width="18" height="18" rx="3" fill="#f6f8fa" stroke="#d0d7de"/><text x="574" y="202" font-size="13" fill="#1f2328">never visited:</text><text x="574" y="219" font-size="13" fill="#1f2328">j starts at i + 1</text>
<text x="24" y="344" font-size="13" fill="#57606a">Numbers are each pair's sum in cents. With a plain break, the outer loop would have gone on to the 4 dashed pairs.</text>
</svg>

**What to notice:** starting `j` at `i + 1` visits each pair once, and never pairs an item with itself. A plain `break` would end only row `i = 1`, and the loops would go on to check the four dashed pairs. If one of them had also matched, it would have overwritten `first` and `second`. You'd get the *last* match instead of the first.

</details>

---

## 8. Case study: a parcel report

A delivery depot has a scanner that counts parcels, hour by hour. When the scanner is offline, the hour is recorded as `-1`. Here's the data, and two steps that are already written for you:

```java
int[] parcelsPerHour = {12, 0, 27, -1, 15, 9, 31, 4, 46};   // index = hour; -1 means the scanner was offline

// Step 1: total the valid hours, skipping offline ones
int total = 0;
int offlineHours = 0;
for (int parcels : parcelsPerHour) {
    if (parcels < 0) {
        offlineHours++;
        continue;
    }
    total += parcels;
}
System.out.println("total parcels: " + total);
System.out.println("offline hours: " + offlineHours);

// Step 2: the busiest hour, with an index loop
int busiestHour = -1;
int busiestCount = -1;                     // below every valid count, so the first valid hour always wins
for (int hour = 0; hour < parcelsPerHour.length; hour++) {
    if (parcelsPerHour[hour] > busiestCount) {
        busiestCount = parcelsPerHour[hour];
        busiestHour = hour;
    }
}
System.out.println("busiest hour: " + busiestHour + " (" + busiestCount + " parcels)");
```

```
total parcels: 144
offline hours: 1
busiest hour: 8 (46 parcels)
```

Three more steps are needed:

- **Step 3:** for every hour, print `hour H: LABEL`. An offline hour prints `offline`. Otherwise, the label comes from a switch expression on `parcels / 10`:

  - 0: `quiet`
  - 1: `steady`
  - 2 or 3: `busy`
  - anything else: `check the scanner`

- **Step 4:** a truck takes 20 parcels. Use a `while` loop, with no `/` or `%`, to count the full trucks and the parcels left over from the day's total. Then print the same two numbers computed with `/` and `%`, as a check.
- **Step 5:** use nested loops and a labeled `break` to find the first pair of different hours whose counts add up to exactly 40. Skip offline hours, and put the earlier hour first. "First" means the smallest first hour, then the smallest second hour.

### Step 3: a natural first attempt

```java
for (int i = 0; i < parcelsPerHour.length; i++) {
    String labelHour = switch (parcelsPerHour[i] / 10) {
        case 0 -> "quiet";
        case 1 -> "steady";
        case 2 | 3 -> "busy";
        default -> "check the scanner";
    };
    System.out.println("hour " + i + " " + labelHour);
}
```

It compiles without a single warning, even with `javac -Xlint:all`, and it runs:

```text
hour 0 steady
hour 1 quiet
hour 2 check the scanner
hour 3 quiet
hour 4 steady
hour 5 quiet
hour 6 busy
hour 7 quiet
hour 8 check the scanner
```

Compared with the spec (the description of what the program must do), three things are wrong:

| Line | Expected | Cause |
| --- | --- | --- |
| `hour 2 check the scanner` | `hour 2: busy` | `case 2 \| 3` means `case 3` |
| `hour 3 quiet` | `hour 3: offline` | `-1 / 10` is `0`, so the offline hour matches `case 0` |
| every line | a colon after the hour | the code prints `" "` where the spec has `": "` |

The last line, `hour 8 check the scanner`, has the right *label*. 46 / 10 is 4, and the spec says anything other than 0 to 3 gets `check the scanner`. You could argue that a depot's busiest hour deserves a better label. But that's a change to the spec, not a bug in the code. Check each line against the spec's exact words before you call it a bug.

**Why `case 2 | 3` is `case 3`.** As section 1 showed, `|` on two integers is the bitwise OR operator: `2 | 3` is binary `10 | 11` = `11`, the number 3. A case label may be any *constant expression*. So javac computes the value and uses that, just as it does for `case 60 * 60`. As far as the compiler is concerned, nothing is wrong, so it reports nothing. C behaves exactly the same way.

Two experiments prove what javac made of it:

- **A duplicate label.** Add `case 3 -> "three";` above `case 2 | 3`, and javac rejects the second one with `duplicate case label`.
- **The bytecode.** `javap -c` shows the jump table javac built for each version:

<svg xmlns="http://www.w3.org/2000/svg" width="720" height="340" viewBox="0 0 720 340" font-family="Helvetica, Arial, sans-serif" font-size="14">
<defs><marker id="arrowhead" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0,0 L10,4 L0,8 z" fill="#57606a"/></marker></defs>
<rect x="0.5" y="0.5" width="719" height="339" rx="10" fill="#ffffff" stroke="#d0d7de"/>
<text x="24" y="32" font-size="16" font-weight="bold" fill="#1f2328">The jump table javac built for each version (from javap -c)</text>
<text x="24" y="62" font-family="Menlo, Consolas, monospace" font-size="13" fill="#1f2328">case 2 | 3 -&gt; "busy";</text>
<text x="24" y="82" font-size="12" fill="#57606a">2 | 3 = binary 10 | 11 = 11, which is the number 3</text>
<text x="368" y="62" font-family="Menlo, Consolas, monospace" font-size="13" fill="#1f2328">case 2, 3 -&gt; "busy";</text>
<text x="368" y="82" font-size="12" fill="#57606a">a comma lists two labels for one arm</text>
<rect x="24" y="100" width="70" height="32" rx="5" fill="#f6f8fa" stroke="#d0d7de"/><text x="59" y="121" text-anchor="middle" fill="#1f2328">0</text>
<line x1="94" y1="116" x2="138" y2="116" stroke="#57606a" stroke-width="1.5" marker-end="url(#arrowhead)"/>
<rect x="140" y="100" width="200" height="32" rx="5" fill="#ffffff" stroke="#d0d7de"/><text x="240" y="121" text-anchor="middle" fill="#1f2328">"quiet"</text>
<rect x="24" y="142" width="70" height="32" rx="5" fill="#f6f8fa" stroke="#d0d7de"/><text x="59" y="163" text-anchor="middle" fill="#1f2328">1</text>
<line x1="94" y1="158" x2="138" y2="158" stroke="#57606a" stroke-width="1.5" marker-end="url(#arrowhead)"/>
<rect x="140" y="142" width="200" height="32" rx="5" fill="#ffffff" stroke="#d0d7de"/><text x="240" y="163" text-anchor="middle" fill="#1f2328">"steady"</text>
<rect x="24" y="184" width="70" height="32" rx="5" fill="#ffebe9" stroke="#cf222e" stroke-width="2"/><text x="59" y="205" text-anchor="middle" fill="#cf222e">2</text>
<line x1="94" y1="200" x2="138" y2="200" stroke="#cf222e" stroke-width="1.5" marker-end="url(#arrowhead)"/>
<rect x="140" y="184" width="200" height="32" rx="5" fill="#ffebe9" stroke="#cf222e" stroke-width="2"/><text x="240" y="205" text-anchor="middle" fill="#cf222e">"check the scanner"</text>
<rect x="24" y="226" width="70" height="32" rx="5" fill="#f6f8fa" stroke="#d0d7de"/><text x="59" y="247" text-anchor="middle" fill="#1f2328">3</text>
<line x1="94" y1="242" x2="138" y2="242" stroke="#57606a" stroke-width="1.5" marker-end="url(#arrowhead)"/>
<rect x="140" y="226" width="200" height="32" rx="5" fill="#ffffff" stroke="#d0d7de"/><text x="240" y="247" text-anchor="middle" fill="#1f2328">"busy"</text>
<rect x="24" y="268" width="70" height="32" rx="5" fill="#f6f8fa" stroke="#d0d7de"/><text x="59" y="289" text-anchor="middle" fill="#1f2328">default</text>
<line x1="94" y1="284" x2="138" y2="284" stroke="#57606a" stroke-width="1.5" marker-end="url(#arrowhead)"/>
<rect x="140" y="268" width="200" height="32" rx="5" fill="#ffffff" stroke="#d0d7de"/><text x="240" y="289" text-anchor="middle" fill="#1f2328">"check the scanner"</text>
<rect x="368" y="100" width="70" height="32" rx="5" fill="#f6f8fa" stroke="#d0d7de"/><text x="403" y="121" text-anchor="middle" fill="#1f2328">0</text>
<line x1="438" y1="116" x2="482" y2="116" stroke="#57606a" stroke-width="1.5" marker-end="url(#arrowhead)"/>
<rect x="484" y="100" width="200" height="32" rx="5" fill="#ffffff" stroke="#d0d7de"/><text x="584" y="121" text-anchor="middle" fill="#1f2328">"quiet"</text>
<rect x="368" y="142" width="70" height="32" rx="5" fill="#f6f8fa" stroke="#d0d7de"/><text x="403" y="163" text-anchor="middle" fill="#1f2328">1</text>
<line x1="438" y1="158" x2="482" y2="158" stroke="#57606a" stroke-width="1.5" marker-end="url(#arrowhead)"/>
<rect x="484" y="142" width="200" height="32" rx="5" fill="#ffffff" stroke="#d0d7de"/><text x="584" y="163" text-anchor="middle" fill="#1f2328">"steady"</text>
<rect x="368" y="184" width="70" height="32" rx="5" fill="#dafbe1" stroke="#1a7f37" stroke-width="2"/><text x="403" y="205" text-anchor="middle" fill="#1a7f37">2</text>
<line x1="438" y1="200" x2="482" y2="200" stroke="#1a7f37" stroke-width="1.5" marker-end="url(#arrowhead)"/>
<rect x="484" y="184" width="200" height="32" rx="5" fill="#dafbe1" stroke="#1a7f37" stroke-width="2"/><text x="584" y="205" text-anchor="middle" fill="#1a7f37">"busy"</text>
<rect x="368" y="226" width="70" height="32" rx="5" fill="#f6f8fa" stroke="#d0d7de"/><text x="403" y="247" text-anchor="middle" fill="#1f2328">3</text>
<line x1="438" y1="242" x2="482" y2="242" stroke="#57606a" stroke-width="1.5" marker-end="url(#arrowhead)"/>
<rect x="484" y="226" width="200" height="32" rx="5" fill="#ffffff" stroke="#d0d7de"/><text x="584" y="247" text-anchor="middle" fill="#1f2328">"busy"</text>
<rect x="368" y="268" width="70" height="32" rx="5" fill="#f6f8fa" stroke="#d0d7de"/><text x="403" y="289" text-anchor="middle" fill="#1f2328">default</text>
<line x1="438" y1="284" x2="482" y2="284" stroke="#57606a" stroke-width="1.5" marker-end="url(#arrowhead)"/>
<rect x="484" y="268" width="200" height="32" rx="5" fill="#ffffff" stroke="#d0d7de"/><text x="584" y="289" text-anchor="middle" fill="#1f2328">"check the scanner"</text>
<text x="24" y="326" font-size="13" fill="#57606a">On the left, key 2 jumps to the same place as default, so every hour with 20 to 29 parcels falls through to it.</text>
</svg>

**What to notice:** on the left, javac built no arm for 2 at all. Its table entry points at the `default` code. That's exactly what the run printed for hour 2's 27 parcels.

The real `javap` output for the first attempt confirms it: the entry for key 2 has the same target as `default` (`2: 111` and `default: 111`).

**Why the offline hour is "quiet".** Integer division truncates toward zero, so `-1 / 10` is `0`, not `-1`. The offline hour lands in `case 0`. The switch can't tell "no parcels" from "no data". You need to reject invalid values *before* the switch, with a guard clause.

### Step 3: the working version

```java
for (int hour = 0; hour < parcelsPerHour.length; hour++) {
    int parcels = parcelsPerHour[hour];
    if (parcels < 0) {                     // guard clause: an offline hour never reaches the switch
        System.out.println("hour " + hour + ": offline");
        continue;
    }
    String label = switch (parcels / 10) {
        case 0 -> "quiet";
        case 1 -> "steady";
        case 2, 3 -> "busy";               // a comma lists labels; 2 | 3 would compute the number 3
        default -> "check the scanner";
    };
    System.out.println("hour " + hour + ": " + label);
}
```

```
hour 0: steady
hour 1: quiet
hour 2: busy
hour 3: offline
hour 4: steady
hour 5: quiet
hour 6: busy
hour 7: quiet
hour 8: check the scanner
```

The jump table now sends keys 2 and 3 to the same arm (`2: 262` and `3: 262`), and `default` somewhere else.

### Step 4: why it has to be `while`, not `do-while`

```java
int trucks = 0;
int leftOver = total;
while (leftOver >= 20) {                   // tested first, so a total below 20 gives 0 trucks
    trucks++;
    leftOver -= 20;
}
System.out.println("trucks: " + trucks + ", left over: " + leftOver);
System.out.println("check:  " + total / 20 + ", left over: " + total % 20);
```

```
trucks: 7, left over: 4
check:  7, left over: 4
```

What would a `do-while` version print? For 144, it gives the right answer, so the difference is easy to miss. Here are both loops, run on four totals:

| Total | `while` | `do-while` | `/` and `%` |
| --- | --- | --- | --- |
| 144 | 7 trucks, 4 left | 7 trucks, 4 left | 7, 4 |
| 0 | 0 trucks, 0 left | **1 truck, -20 left** | 0, 0 |
| 15 | 0 trucks, 15 left | **1 truck, -5 left** | 0, 15 |
| 20 | 1 truck, 0 left | 1 truck, 0 left | 1, 0 |

The `do-while` loads a truck before it checks whether there are 20 parcels to load. So it's wrong for every total from 0 to 19. Loading a truck must test first, which is the `while` shape. Save `do-while` for jobs where you really must act before you can test.

Notice too which inputs catch the bug: 0, and a value just below the boundary (15). The boundary itself (20) is worth testing as well, because that's where a wrong `>` instead of `>=` would show. The typical value, 144, hides the bug.

### Step 5: the first pair that adds up to 40

```java
int firstHour = -1;
int secondHour = -1;
search:
for (int i = 0; i < parcelsPerHour.length; i++) {
    if (parcelsPerHour[i] < 0) {
        continue;                          // skip an offline first hour
    }
    for (int j = i + 1; j < parcelsPerHour.length; j++) {
        if (parcelsPerHour[j] < 0) {
            continue;                      // skip an offline second hour
        }
        if (parcelsPerHour[i] + parcelsPerHour[j] == 40) {
            firstHour = i;
            secondHour = j;
            break search;                  // leave both loops at the first match
        }
    }
}
if (firstHour != -1) {
    System.out.println("pair: hours " + firstHour + " and " + secondHour);
} else {
    System.out.println("pair: none");
}
```

```
pair: hours 5 and 6
```

Hours 5 and 6 hold 9 and 31 parcels. Look again at a few of the decisions:

- **Both loops skip offline hours.** Without the check, a `-1` could pair with a 41 and report a fake match.
- **Each `continue` belongs to its own loop.** The inner one moves to the next `j`. The outer one moves to the next `i`.
- **`j` starts at `i + 1`.** So the loops check each pair once, earlier hour first, and never pair an hour with itself. The loop order (smallest `i`, then smallest `j`) is what "first pair" means.
- **`-1` means "not found"** until a match sets it. The final `if` turns that into `pair: none`.

### Predictions only work against real output

This chapter keeps asking for one habit: write the full predicted output, run the program, and compare every line. That works only if the "actual" side really comes from the console. When people type up output from memory, they tend to repeat their prediction, bugs included.

Suppose someone's notes on the first attempt show `hour 2 busy`. That's a sign of exactly this mistake, because that program prints `hour 2 check the scanner` every single time.

Sometimes the console itself shows output that the code can't produce. Then the program that ran isn't the file you're reading. An IDE may be running an old compiled class, or a second copy of the file. `java ParcelReport.java` settles the question: it compiles the file you name, fresh, every time it runs.

---

## 9. In production

**Every retry loop needs a limit and a growing wait.** Part 5 of the worked example is a retry with a limit. Real ones also wait between attempts, and the wait grows each time: 100 ms, 200 ms, 400 ms, as in part 6. That's called *exponential backoff*. You do the same when you phone someone and the line is busy: you wait a little, then a bit longer.

Real systems also add *jitter*, a small random variation in each wait. Without it, a thousand clients that failed at the same moment would all retry at the same moment too.

```mermaid
flowchart TD
    S(["attempt = 0, delay = 100 ms"]) --> CALL["call the service<br/>attempt++"]
    CALL --> OK{"succeeded?"}
    OK -->|yes| DONE(["use the result"])
    OK -->|no| LIM{"attempt < maxAttempts ?"}
    LIM -->|no| FAIL(["give up and report the error"])
    LIM -->|yes| WAIT["wait delay + random jitter<br/>delay = delay x 2"]
    WAIT --> CALL
```

**What to notice:** there are two ways out of this loop: success, and running out of attempts. It has the `do-while` shape, because you can't check the reply until you've made the call.

An unlimited `while (!ok) { call(); }` has only one way out. Suppose a service it depends on has a short outage. Every caller hammers that service in a tight loop, and the flood keeps it down after it would otherwise have recovered. That's called a *retry storm*.

**A labeled `break`, or a method?** Many teams prefer to move a nested search into its own method and `return` from it. That also gives the search a name. A labeled `break` is fine in short code.

**Waiting for a flag that another thread sets.** `while (!stopped) { }` waits for *another thread* to set `stopped`. It can loop forever, even after the flag is set, because the JIT compiler is allowed to read the field once and keep using that value. The Java Memory Model explains when one thread is guaranteed to see another thread's writes, and the concurrency chapters cover it. Until then, never wait on a plain field.

**The JIT likes plain loops.** Take a simple counted loop, with an `int` index, a step of 1 and a fixed bound. HotSpot's optimizing compiler can do two things with it:

- remove the array bounds check from every pass;
- *unroll* the loop, which means doing several passes' work per jump.

So write the plain `for (int i = 0; i < a.length; i++)` shape. Clever micro-tricks rarely beat it.

**Interview favourites:**

- "Switch statement or switch expression?"
- "What happens if you forget `break`?"
- "What does `yield` do?"
- "Can you switch on a `String`? On a `long`? How does a `String` switch work?"
- "`while` or `do-while`: when do you need the second?"
- "How do you leave two nested loops at once?"
- "Can you remove from a list inside a for-each?"
- "Predict this loop's output", often with a `byte` or `double` counter, or a `continue` in a `while`.

---

## Common traps, and the habit that avoids each

| Trap | What happens | The habit that avoids it |
| --- | --- | --- |
| `case 2 \| 3 ->` to mean "2 or 3" | `\|` is bitwise OR, so the label is `case 3` and 2 falls to `default`, silently | List labels with a comma: `case 2, 3 ->` |
| A switch on a value that can be invalid (`-1` for "no data") | `-1 / 10` is `0`, so the invalid value matches a real arm | Guard clause first: reject invalid values before the switch |
| Calling a spec-correct line a bug | time spent "fixing" behaviour the spec asked for | Check each line against the spec's exact words |
| A missing `break` in a colon switch | the next case runs too | Use arrow labels; mark deliberate fall-through with a comment |
| A `default` in an enum switch expression | a new constant is silently handled by `default` | List every constant and leave `default` out |
| `&` or `\|` in a condition | both sides run, so `s != null & s.isEmpty()` throws | Use `&&` and `\|\|` for conditions |
| `if (done = true)` | assigns instead of comparing, and always runs | Write `if (done)` and `if (!done)` |
| A wide test before a narrow one in an else-if chain | the narrow branch is never reached | Put the special case first |
| An `if` inside an `if` without braces | the `else` attaches to the nearest `if` | Always use braces |
| `continue` above `i++` in a `while` | the increment never runs again: an infinite loop | Use a `for` loop, or put the update before the `continue` |
| `i <= length` or `i < length - 1` | a crash on the last pass, or a silently skipped last element | Write first value, last value and pass count before the body |
| A `byte` or `double` loop counter | wraps around, or never hits the end value exactly | Count with `int`; compare doubles with `<` or `>` |
| `for (...);` or `if (...);` | the `;` is the whole body | Opening brace on the same line, every time |
| Assigning to the enhanced-for variable | changes a copy, not the array | Use an index loop to change elements |
| A plain `break` inside a switch inside a loop | leaves the switch; the loop carries on | Label the loop and `break` the label |
| `do-while` where the body must not run unchecked | wrong for every input that should give zero passes | Use `while` unless you must act before you can test |
| Testing only the happy-path input | 144 hides the `do-while` bug | Test 0, just below the boundary, the boundary, and a typical value |
| A retry loop with no limit | a retry storm during an outage | A maximum number of attempts, plus backoff with jitter |
| Retyping "actual" output | it repeats the prediction, bugs included | Copy from the console; `java File.java` runs the file you name, freshly compiled |

---

## Things to remember

These are the points worth knowing by heart. Each heading below is a question to yourself. Say or write
down what you remember about it, then open it and compare.

A ★ marks what suits a **memory palace**: you picture each item at a spot along a route you know well,
such as the rooms of your home. It works best for lists, numbers, ordered steps and names. The
[index page](/synapse/from-bytes-to-backends/index) has a simple plan for coming back to these lists.

<details>
<summary><strong>Definitions:</strong> short-circuit, guard clause, fall-through, switch expression, <code>yield</code>, half-open range, definite assignment, backoff and jitter, retry storm</summary>

- **Short-circuit:** `&&` and `||` stop as soon as the answer is known. `&` and `|` always evaluate both sides.
- **Guard clause:** reject an invalid input first, with `continue` or `return`, and keep the main path unindented.
- **Fall-through:** with colon labels, control runs on into the next case until a `break`.
- **Switch expression:** a `switch` that produces a value. It must cover every possible input.
- ★ **`yield`:** hands back the value of a block arm in a switch expression.
- ★ **Half-open range [a, b):** includes `a` and excludes `b`.
- **Definite assignment:** `javac` checks that every path gives a local variable a value before anything reads it.
- **Exponential backoff:** each retry waits longer than the last. **Jitter:** a small random variation added to each wait.
- **Retry storm:** callers without a retry limit keep a struggling service down.

</details>

<details>
<summary><strong>Rules:</strong> conditions, else-if chains, what <code>switch</code> accepts, <code>null</code>, the three loops, <code>continue</code> and <code>break</code>, counters</summary>

- A condition must be a `boolean`. A number or an ordinary object is never true or false.
- In an else-if chain, the first true test wins. So put the narrower test first.
- An `else` belongs to the nearest `if` that doesn't have one yet.
- ★ A `switch` with constant labels accepts `int`, the smaller integer types and `char`, their wrappers, `String` and enums. It doesn't accept `long`, `float`, `double` or `boolean`.
- `case 2, 3` means 2 or 3. `case 2 | 3` means `case 3`, because `|` is bitwise OR.
- In a switch expression over an enum, list every constant and leave out `default`. Then `javac` reports each switch that misses a new constant.
- A `null` selector throws `NullPointerException`, unless there's a `case null`.
- `while` may run zero times. `do-while` runs at least once.
- `continue` in a `for` goes to the update. In a `while`, it goes straight to the test.
- `break` leaves only the innermost loop or switch. To leave an outer loop, label it.
- The variable of an enhanced `for` is a copy of each element. Assigning to it changes nothing in the array.
- Never count with a `double`, and never let a counter's type be too small for its limit.

</details>

<details>
<summary><strong>Under the hood:</strong> dense and sparse labels, a <code>String</code> switch, an enum constant the switch doesn't know</summary>

- ★ Dense labels compile to `tableswitch` (a jump table). Sparse labels compile to `lookupswitch` (a sorted list).
- ★ A `String` switch looks up `hashCode()` first, and then confirms with `equals`.
- ★ An enum switch expression without `default` throws `MatchException` (since Java 21) if it meets a constant it wasn't compiled with.

</details>

<details>
<summary><strong>Formulas, and why they hold:</strong> how many times a loop runs, and how to visit each pair once</summary>

- ★ When `a` is at most `b`, `for (i = a; i < b; i++)` makes **b - a** passes. With `<=`, it makes **b - a + 1**. Proof: `i` takes each of `a, a+1, …, b-1` exactly once, and that list has `b - a` numbers.
- To visit each pair once, start the inner loop at `j = i + 1`.

</details>

---

## Self-test

Try each one before opening the answer.

<details>
<summary>1. What does <code>case 2 | 3 -&gt;</code> match, and how do you write "2 or 3"?</summary>

It matches only 3. `|` on two integers is bitwise OR, so `2 | 3` is the constant 3, and a case label may be any constant expression. Write `case 2, 3 ->`.

</details>

<details>
<summary>2. Why is <code>if (x = 5)</code> a compile error when <code>x</code> is an <code>int</code>, while <code>if (done = true)</code> compiles?</summary>

An assignment's value is the value assigned.

- `x = 5` is an `int`, and a condition must be a `boolean`. So it doesn't compile.
- `done = true` is a `boolean`. So it compiles, assigns, and always runs the branch.

</details>

<details>
<summary>3. <code>s</code> is null. What happens with <code>s != null &amp;&amp; s.isEmpty()</code>, and with <code>s != null &amp; s.isEmpty()</code>?</summary>

- `&&` stops after the false left side, so the condition is just false.
- `&` evaluates both sides, so `s.isEmpty()` runs on null and throws `NullPointerException`.

</details>

<details>
<summary>4. An else-if chain tests <code>code &gt;= 400</code> first and <code>code &gt;= 500</code> second. What does 503 get, and what's the fix?</summary>

It gets the 400 branch, because the first true test wins and Java skips the rest. The fix is to test the narrower condition, `code >= 500`, first.

</details>

<details>
<summary>5. In the colon-label severity switch, <code>severity</code> is 3. What prints?</summary>

Three lines: `page the on-call engineer`, `open a ticket`, `write a log line`. Control enters at `case 3` and falls through until the `break` in `case 1`.

</details>

<details>
<summary>6. How many times does <code>for (int i = 3; i &lt; 10; i++)</code> run? And with <code>&lt;=</code>?</summary>

It runs `10 - 3` = 7 times (3 to 9). With `<=`, it runs 8 times (3 to 10).

</details>

<details>
<summary>7. Write the loop header that visits the last <code>k</code> positions of an array of length <code>n</code>.</summary>

`for (int i = n - k; i < n; i++)`: first value `n - k`, last value `n - 1`, `k` passes.

</details>

<details>
<summary>8. Why does <code>for (int p : prices) { p = p * 2; }</code> leave <code>prices</code> unchanged?</summary>

The enhanced `for` copies each element into `p`, like `int p = prices[i];` in an index loop. Assigning to `p` changes only the copy. Use an index loop and assign to `prices[i]`.

</details>

<details>
<summary>9. A <code>while (i &lt; 5)</code> loop has <code>if (i == 2) continue;</code> above <code>i++</code>. What happens, and would the same code in a <code>for</code> loop behave the same way?</summary>

It loops forever at `i = 2`. In a `while`, `continue` jumps straight to the test, so `i++` never runs again. In a `for` loop with `i++` in the header, `continue` jumps to the update, so the loop moves on.

</details>

<details>
<summary>10. When do you need <code>do-while</code>, and why is it wrong for counting full trucks?</summary>

You need it when you must act before you can test, such as a retry, or reading input until it's valid.

Counting trucks must check for 20 parcels before loading one. A `do-while` loads one first, so totals from 0 to 19 give 1 truck and a negative remainder.

</details>

<details>
<summary>11. An enum switch expression lists every constant and has no <code>default</code>. Someone adds a constant. What happens if you recompile the switch, and what happens if you don't?</summary>

- **If you recompile:** you get a compile error, `the switch expression does not cover all possible input values`.
- **If you don't:** the hidden default that javac added throws `MatchException` at run time (an `IncompatibleClassChangeError` before Java 21).

</details>

<details>
<summary>12. Why does a <code>String</code> switch on <code>null</code> throw, and how can Java 21 code handle it?</summary>

javac compiles a `String` switch as a switch on `s.hashCode()` followed by `equals`. Calling `hashCode()` on null throws `NullPointerException`. Since Java 21, a `case null ->` arm matches null instead.

</details>

---

## Further reading

- The Java Language Specification, [chapter 14, "Blocks, Statements, and Patterns"](https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html): the exact rules for `if` (14.9), `switch` (14.11), the loops (14.12 to 14.14), `break`, `continue` and `yield` (14.15, 14.16, 14.21), and unreachable statements (14.22).
- The Java Language Specification, [chapter 16, "Definite Assignment"](https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html): the flow analysis behind `might not have been initialized`.
- The Java Virtual Machine Specification, [section 3.10, "Compiling Switches"](https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-3.html#jvms-3.10): `tableswitch` and `lookupswitch`.
- [JEP 361: Switch Expressions](https://openjdk.org/jeps/361): where arrow labels, `yield` and exhaustiveness came from (Java 14).
- [JEP 441: Pattern Matching for switch](https://openjdk.org/jeps/441): `case null`, and why an enum switch now throws `MatchException`.
- [JEP 507: Primitive Types in Patterns, instanceof, and switch (Third Preview)](https://openjdk.org/jeps/507): the JDK 25 preview that allows `long`, `float`, `double` and `boolean` selectors.
- Dev.java: [the switch statement](https://dev.java/learn/language-basics/switch-statement) and [the switch expression](https://dev.java/learn/language-basics/switch-expression/), Oracle's official tutorials.
