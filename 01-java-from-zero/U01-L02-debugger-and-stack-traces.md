---
title: "Your Tools: IntelliJ, the Debugger and Stack Traces"
summary: "What the Run button does, how to read a stack trace down to the line that made the bad value, and how to use breakpoints, including conditional and exception breakpoints."
---

# Your Tools: IntelliJ, the Debugger and Stack Traces

*Java from Zero · Unit 1 · Lesson 2*

> **About the examples:** every program in this chapter was compiled and run, and every output is copied from a real run on JDK 21 or JDK 25. Lines inside the JDK itself, such as `Integer.java:648`, change between Java versions, so yours may show different numbers there.

## The short version

If you only reread one part, make it this one:

1. **An IDE doesn't run Java differently.** Pressing Run compiles changed files with `javac`, then starts `java` with the options saved in a **run configuration**.
2. **One command line, two audiences.** VM options go *before* the class name and configure the JVM. Program arguments go *after* it and arrive in `main`'s `args`.
3. **A stack trace lists the calls that hadn't finished** when the exception was thrown, newest on top.
4. **The top frame is where Java noticed the problem, not necessarily where it started.** Walk down the frames until you reach the one that *made* the bad value.
5. **In a chained trace, the root cause is the last `Caused by`.**
6. **The debugger is a second process** that talks to your JVM over a protocol called JDWP. A breakpoint can target a *place* (a line, plus a condition) or an *event* (an exception being thrown).
7. **You can only debug what you can reproduce.** Make a program behave the same way on every run before you try to predict or debug it.
8. **Record what the tool showed, not what you expected it to show.**

---

## 1. Why tools matter

In a software job you spend more time finding out why code misbehaves than writing new code. A stack trace is usually the first evidence you get, and in production it's often the only evidence. Reading it well, and confirming your theory with a debugger instead of guessing, is a skill you can practise on purpose, like any other.

If you come from C, you're used to far less help. A crashing C program typically prints `Segmentation fault (core dumped)` and nothing else; you only get a list of the calls that led there if you load the core dump into `gdb` and type `bt`. Java hands you that list for free, every time.

---

## 2. What happens when you press Run

An **IDE** (integrated development environment) puts your editor, compiler, runner and debugger in one window. In C terms, IntelliJ IDEA is `gcc`, `make` and `gdb` behind buttons. Nothing new happens underneath:

```mermaid
flowchart LR
  R["You press Run"] --> B["Build:<br/>javac compiles the<br/>changed .java files"]
  B --> C[".class files in the<br/>output folder"]
  C --> J["java, with the options<br/>from the run configuration"]
  J --> O["The Console shows the output<br/>and any stack trace"]
```

Notice: the only thing the IDE adds is the run configuration; the compiler and the JVM are the same ones you use in a terminal.

A **run configuration** is a saved recipe for launching one program (Run ▸ Edit Configurations…). Each field becomes part of a `java` command:

| Field in the run configuration | What it becomes |
| --- | --- |
| JDK: `25` | which `java` program runs, such as `/…/jdk-25/bin/java` |
| VM options: `-Xmx256m -XX:+PrintCompilation` | options for the JVM, placed **before** the class name |
| (the classpath, set by the IDE) | `-classpath …/out/production/my-project` |
| Main class: `Grades` | the class whose `main` runs |
| Program arguments: `art 5` | placed **after** the class name, so `args[0] = "art"` and `args[1] = "5"` |
| Working directory: the project folder | the folder the process starts in |
| Before launch: Build | recompile changed files before every run |

Three terms in that table are new:

- **Classpath:** the list of folders and JAR files where the JVM looks for classes by name. Java loads classes lazily, the first time code needs them, and this is where it searches.
- **VM options vs program arguments:** everything before the main class name configures the **JVM** (memory size, logging). Everything after it goes to **your program**.
- **Working directory:** the folder the process starts in. A relative path such as `"scores.txt"` is resolved from here.

**Before launch: Build** removes a whole class of confusion. In a terminal, `java Args` runs whatever `Args.class` was compiled last, even if you've edited `Args.java` since. The IDE recompiles first, so the code that runs is always the code you see.

### Putting an option in the wrong box

The two boxes are easy to mix up, and each mistake fails differently. Suppose a program reads a file named in `args[0]`, and you want it to read `march.csv` with a 1 GB heap (`-Xmx1g`):

- **`march.csv` in VM options:** it lands before the class name, so the JVM takes it as the name of the class to run. Everything after it, including your real class name, becomes arguments to that nonexistent class:

  ```
  Error: Could not find or load main class march.csv
  Caused by: java.lang.ClassNotFoundException: march.csv
  ```

- **`-Xmx256m` in Program arguments:** the program runs normally, but the option arrives as `args[0]`, a plain string. The JVM never sees it, and nothing warns you.

### Setting up IntelliJ IDEA

Since version 2025.3, JetBrains ships a single IntelliJ IDEA download in place of the old Community and Ultimate editions. Everything the Community edition had stays free for personal and commercial use, and the paid features come with a 30-day trial that you don't need for this series. *(Checked in November 2026; the latest release then was 2026.2.3.)*

Create a project with Java as the language and a JDK of 21 or later. If your project builds with Gradle, IntelliJ hands the build and the run to Gradle, so compiled classes go into a `build` folder rather than `out`; the idea of a run configuration is the same.

---

## 3. The call stack and the stack trace

You know the call stack from C. Every function call pushes a **stack frame** holding that call's local variables and the place to return to; returning pops it. Java works the same way, and each thread has its own stack.

An **exception** is an object Java creates when something goes wrong, such as dividing an integer by zero or reading past the end of an array. When it's created, it records the thread's current frames: that recording is the **stack trace**. Java then **unwinds** the stack, popping frames one by one and looking for code that handles the exception (a `catch` block). If nothing handles it, the thread ends and Java prints the trace.

Here's a program that works for one subject and crashes on the next:

```java
// File: Grades.java
public class Grades {
    public static void main(String[] args) {
        int[] mathScores = {80, 90, 70};           // like C's  int mathScores[] = {80, 90, 70};
        int[] artScores = {};                      // length 0: no art scores yet
        printReport("math", mathScores);           // call 1: fine
        printReport("art", artScores);             // call 2: hands the empty array down
        System.out.println("done");                // never printed: the exception ends main first
    }

    static void printReport(String subject, int[] scores) {
        int avg = average(scores);                 // this frame waits on this line while average runs
        System.out.println(subject + " average: " + avg);
    }

    static int average(int[] scores) {
        int sum = 0;
        for (int i = 0; i < scores.length; i++) {  // a Java array carries its own length; C needs a separate count
            sum += scores[i];
        }
        return sum / scores.length;                // int division by 0: Java throws; in C it's undefined behavior
    }
}
```

Output (the process exits with code 1):

```
math average: 80
Exception in thread "main" java.lang.ArithmeticException: / by zero
	at Grades.average(Grades.java:21)
	at Grades.printReport(Grades.java:12)
	at Grades.main(Grades.java:7)
```

Each `at` line is one frame, printed in the same order as the stack itself:

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 340" width="760" font-family="Helvetica, Arial, sans-serif">
  <defs>
    <marker id="arr1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4a5568"/></marker>
  </defs>
  <rect x="1" y="1" width="758" height="338" rx="12" fill="#fbfcfe" stroke="#cbd5e0"/>
  <text x="30" y="36" font-size="16" font-weight="bold" fill="#1f2933">Call stack when the exception is thrown</text>
  <text x="420" y="36" font-size="16" font-weight="bold" fill="#1f2933">What Java prints</text>
  <rect x="30" y="56" width="340" height="68" rx="8" fill="#fde8e4" stroke="#c0392b" stroke-width="2"/>
  <text x="44" y="82" font-size="14" font-weight="bold" fill="#7b241c">average(scores)</text>
  <text x="250" y="82" font-size="13" fill="#7b241c">paused at line 21</text>
  <text x="44" y="108" font-size="13" fill="#1f2933" font-family="Menlo, Consolas, monospace">scores = int[0], sum = 0</text>
  <rect x="30" y="136" width="340" height="68" rx="8" fill="#eaf0f8" stroke="#4a6fa5" stroke-width="2"/>
  <text x="44" y="162" font-size="14" font-weight="bold" fill="#24415f">printReport("art", scores)</text>
  <text x="250" y="162" font-size="13" fill="#24415f">paused at line 12</text>
  <text x="44" y="188" font-size="13" fill="#1f2933" font-family="Menlo, Consolas, monospace">subject = "art", scores</text>
  <rect x="30" y="216" width="340" height="68" rx="8" fill="#eaf0f8" stroke="#4a6fa5" stroke-width="2"/>
  <text x="44" y="242" font-size="14" font-weight="bold" fill="#24415f">main(args)</text>
  <text x="250" y="242" font-size="13" fill="#24415f">paused at line 7</text>
  <text x="44" y="268" font-size="13" fill="#1f2933" font-family="Menlo, Consolas, monospace">mathScores, artScores</text>
  <text x="420" y="64" font-size="12" fill="#4a5568" font-family="Menlo, Consolas, monospace">ArithmeticException: / by zero</text>
  <line x1="372" y1="90" x2="412" y2="90" stroke="#4a5568" stroke-width="2" marker-end="url(#arr1)"/>
  <text x="420" y="95" font-size="13" fill="#7b241c" font-family="Menlo, Consolas, monospace">at Grades.average(Grades.java:21)</text>
  <text x="420" y="114" font-size="12" fill="#4a5568">where it was thrown</text>
  <line x1="372" y1="170" x2="412" y2="170" stroke="#4a5568" stroke-width="2" marker-end="url(#arr1)"/>
  <text x="420" y="175" font-size="13" fill="#24415f" font-family="Menlo, Consolas, monospace">at Grades.printReport(Grades.java:12)</text>
  <text x="420" y="194" font-size="12" fill="#4a5568">the line that called average</text>
  <line x1="372" y1="250" x2="412" y2="250" stroke="#4a5568" stroke-width="2" marker-end="url(#arr1)"/>
  <text x="420" y="255" font-size="13" fill="#24415f" font-family="Menlo, Consolas, monospace">at Grades.main(Grades.java:7)</text>
  <text x="420" y="274" font-size="12" fill="#4a5568">the line that called printReport</text>
  <text x="30" y="316" font-size="13" fill="#1f2933">Top = newest frame. Every frame is a call that hasn't finished yet.</text>
</svg>

Notice: only the top frame's line failed; every lower frame's line is the *call* that frame was waiting on.

Two details follow from that picture. First, the trace shows only calls that were still open. The first `printReport("math", …)` call finished successfully before the crash, so it isn't listed. Second, a lower frame's line number shows where it made the call, which is not always where the trouble began; section 4 is about exactly that.

### Four questions for any stack trace

1. **What happened?** Read the first line: the exception class and its message.
2. **Where was it thrown?** Read the top `at` line. In a large application, find the first `at` line in *your* code.
3. **How did we get there?** Walk down the frames, asking which caller supplied the bad value.
4. **Is there a deeper cause?** Jump to the last `Caused by` and ask questions 1-3 again.

Then confirm your theory in the debugger instead of trusting it.

Applied to `Grades`: an integer division by zero (1), on line 21 of `average`, so `scores.length` was 0 (2). `printReport` passed its `scores` along from line 12, and `main` passed `artScores`, the empty array, from line 7 (3). There's no `Caused by` (4). Notice also that `math average: 80` printed: the same code works or fails depending on its data.

### Where the fix belongs

The average of zero numbers doesn't exist, so `average` failing loudly is reasonable. Changing it to `return 0` would be a silent lie, because a 0 average looks like real data in a report. The report is the code that knows what to *say* when there are no scores:

```java
    static void printReport(String subject, int[] scores) {
        if (scores.length == 0) {                                  // the same if as in C
            System.out.println(subject + ": no scores yet");
            return;                                                // leave before average is ever called
        }
        int avg = average(scores);
        System.out.println(subject + " average: " + avg);
    }
```

With that change, the program prints `math average: 80`, then `art: no scores yet`, then `done`.

---

## 4. Walking down the frames: where the bad value was made

**Every frame is a method call that hasn't finished**, and each one is paused on exactly one line:

- the top frame is paused on the line that **failed**;
- every other frame is paused on the line where it **called the frame above it**.

Values travel *up* the trace: a caller creates a value and passes it to the method it calls, which may pass it on again. But you *read* a trace from the top. So the top frame is the last method to receive the bad value: where the problem was noticed, not necessarily where it began.

Think of a parcel that arrives with the wrong item inside. The courier who handed it to you is where you *discovered* the problem. To find the cause, you trace the handovers backwards: courier, then depot, then warehouse. A stack trace is that list of handovers, newest first.

**The procedure:**

1. Use the top frame and the message to name the bad value.
2. Go one frame down and look at its line. Which argument did it pass for that value?
3. Was the value **made** in this frame (computed, written as a literal, read from input), or did it **arrive** as a parameter? If it arrived, go down another frame and ask again.
4. Stop at the frame where the value was made. That's the origin; the frames below it are innocent.

### Example: the origin is a middle frame

```java
// File: Shop.java
public class Shop {
    public static void main(String[] args) {
        int[] prices = {120, 45, 300};
        printLast(prices);
    }

    static void printLast(int[] prices) {
        int lastIndex = prices.length;
        System.out.println("last price: " + priceAt(prices, lastIndex));
    }

    static int priceAt(int[] prices, int index) {
        return prices[index];
    }
}
```

```
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 3 out of bounds for length 3
	at Shop.priceAt(Shop.java:14)
	at Shop.printLast(Shop.java:10)
	at Shop.main(Shop.java:5)
```

```mermaid
flowchart LR
  M["main · line 5<br/>passes a valid 3-element array"] -->|prices| P["printLast · line 9<br/>makes lastIndex = prices.length = 3"]
  P -->|"index = 3"| Q["priceAt · line 14<br/>prices[3] fails"]
```

Notice: the value flows left to right, but the trace lists the frames right to left, newest first.

| Frame | Paused on | What it did with the index | Verdict |
| --- | --- | --- | --- |
| `priceAt` | line 14, `return prices[index];` | received `index = 3` as a parameter and used it | where it failed, but it did what it was told |
| `printLast` | line 10, the call `priceAt(prices, lastIndex)` | **made** `lastIndex = prices.length` on line 9 | **the origin**: the last valid index is `length - 1` |
| `main` | line 5, the call `printLast(prices)` | passed a valid array and no index at all | innocent |

Two lessons hide in this example:

- **The origin can be a middle frame.** You walk down until you find where the value was made, then stop, even if frames remain below.
- **A lower frame's line number shows the call, not always the bug.** The trace says line 10, but the bad value was made on line 9. Read the code just above the call too.

### Try it: `Totals`

```java
// File: Totals.java
public class Totals {
    public static void main(String[] args) {
        int[] week = {5, 3, 8, 2};
        System.out.println("total: " + sumFirst(week, 4));
        System.out.println("total: " + sumFirst(week, 5));
    }

    static int sumFirst(int[] values, int count) {
        int sum = 0;
        for (int i = 0; i < count; i++) {
            sum += values[i];
        }
        return sum;
    }
}
```

```
total: 18
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 4 out of bounds for length 4
	at Totals.sumFirst(Totals.java:12)
	at Totals.main(Totals.java:6)
```

In C, `values[4]` would quietly read whatever memory sits after the array, which is undefined behavior. Java checks every array access and throws instead.

1. Which frame and line made the bad value, and what was it?
2. Write a breakpoint condition for line 12 that stops only on the failing iteration, for *any* array and *any* count.
3. Predict what the debugger's Variables pane shows when it stops.

<details>
<summary>Answers</summary>

1. `main`, line 6, passed `5` into `sumFirst`'s `count`, for an array of length 4. `sumFirst` itself only did what `count` told it to.
2. `i >= values.length`. A condition like `i == 4` describes this run's numbers rather than the failure; section 7 explains why that matters.
3. `count = 5`, `i = 4`, `sum = 18` and `values = int[4]`. Clicking the `main` frame shows it paused on line 6, the second call.

</details>

---

## 5. Chained exceptions

Code often catches a low-level exception and throws a higher-level one that carries the first as its **cause**. Here a configuration loader meets `"8O8O"`, with the letter O instead of zero, where it expects a port number:

```java
// File: Config.java
public class Config {
    public static void main(String[] args) {
        int port = loadPort("8O8O");
        System.out.println("port " + port);
    }

    static int loadPort(String text) {
        try {
            return Integer.parseInt(text);
        } catch (NumberFormatException e) {                               // catch the low-level problem...
            throw new IllegalStateException("bad port in config", e);     // ...and wrap it, keeping it as the cause
        }
    }
}
```

```
Exception in thread "main" java.lang.IllegalStateException: bad port in config
	at Config.loadPort(Config.java:11)
	at Config.main(Config.java:3)
Caused by: java.lang.NumberFormatException: For input string: "8O8O"
	at java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67)
	at java.base/java.lang.Integer.parseInt(Integer.java:662)
	at java.base/java.lang.Integer.parseInt(Integer.java:778)
	at Config.loadPort(Config.java:9)
	... 1 more
```

- **The root cause is the last `Caused by`**: the input `"8O8O"`. The top line only says "bad port".
- **`... 1 more`** means the remaining frame is identical to the bottom frame of the exception above it, so Java skips repeating it. Here it stands for `Config.main(Config.java:3)`. The `Throwable` documentation calls this a shorthand for "the common case where a wrapped exception is thrown from the same method as the causative exception is caught".
- **`java.base/`** names the module the JDK class lives in. JDK line numbers such as `Integer.java:662` differ between Java versions.

### Try it: `Importer`

```java
// File: Importer.java
public class Importer {
    public static void main(String[] args) {
        String[] lines = {"10", "20", " 42", "7"};
        System.out.println("total: " + importAll(lines));
    }

    static int importAll(String[] lines) {
        int total = 0;
        for (int i = 0; i < lines.length; i++) {
            try {
                total += parseAmount(lines[i]);
            } catch (NumberFormatException e) {
                throw new IllegalArgumentException("line " + (i + 1) + " is invalid", e);
            }
        }
        return total;
    }

    static int parseAmount(String text) {
        return Integer.parseInt(text);
    }
}
```

```
Exception in thread "main" java.lang.IllegalArgumentException: line 3 is invalid
	at Importer.importAll(Importer.java:14)
	at Importer.main(Importer.java:5)
Caused by: java.lang.NumberFormatException: For input string: " 42"
	at java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67)
	at java.base/java.lang.Integer.parseInt(Integer.java:648)
	at java.base/java.lang.Integer.parseInt(Integer.java:778)
	at Importer.parseAmount(Importer.java:21)
	at Importer.importAll(Importer.java:12)
	... 1 more
```

1. What is the root cause, and what exactly is wrong with the input?
2. Where was the bad value made?
3. What does `... 1 more` stand for?

<details>
<summary>Answers</summary>

1. `NumberFormatException: For input string: " 42"`. The string has a leading space, and `Integer.parseInt` doesn't trim whitespace.
2. In `main`, on **line 4**, where the array is written. The trace shows `main` at line 5 because that's the call it's waiting on; the value was made one line above.
3. `at Importer.main(Importer.java:5)`, the bottom frame shared with the exception above.

In real systems, input files often contain stray spaces. Experienced teams clean or validate data where it *enters* the program, as each line is read, rather than letting it travel three calls deep and fail inside a library.

</details>

---

## 6. How a debugger works

When you press Debug instead of Run, IntelliJ adds one option to the `java` command: `-agentlib:jdwp=…`. That loads a debugging **agent** into the JVM, which speaks **JDWP** (the Java Debug Wire Protocol) over a local network socket. The IDE and your program are two separate processes in conversation:

```mermaid
sequenceDiagram
  participant I as IntelliJ (the debugger)
  participant V as Your program's JVM
  I->>V: launches java -agentlib:jdwp=… Grades
  I->>V: set a breakpoint at Grades.java line 21
  V-->>I: thread main reached line 21 and is suspended
  I->>V: what are the variables in frame 0?
  V-->>I: scores = int[0], sum = 0
  I->>V: step over (F8)
  V-->>I: suspended again on the next line
```

Notice: the JVM does the stopping and the reading; the IDE only asks and displays.

**Coming from C:** `gdb` sets a breakpoint by patching a trap instruction into your machine code. In Java, the JVM itself watches for the line. Hot methods are normally compiled to machine code by the JIT compiler, so how can a breakpoint stop inside them? When you set a breakpoint, HotSpot discards the compiled code for that method and runs it in the interpreter again (this is called **deoptimization**).

**Debug information is another C parallel.** `gcc -g` stores variable names so `gdb` can show them, and `javac -g` does the same. Java's helpful `NullPointerException` messages (added in Java 14) use them too:

```java
// File: Npe.java
public class Npe {
    public static void main(String[] args) {
        String name = args.length > 0 ? args[0] : null;
        System.out.println(name.length());
    }
}
```

```
javac Npe.java     →  … Cannot invoke "String.length()" because "<local1>" is null
javac -g Npe.java  →  … Cannot invoke "String.length()" because "name" is null
```

IntelliJ, Gradle and Maven compile with debug information on by default, so you'll see real names there. *(Running the file directly with `java Npe.java` gave `<local1>` on JDK 21.)*

### Breakpoints

| Kind | How to set it | Use it when |
| --- | --- | --- |
| Line | click the gutter left of the line (a red dot appears) | you want to stop at that line |
| Conditional | right-click the red dot and type a condition, such as `i >= values.length`; the dot gains a small **?** | only one hit out of many matters |
| Exception | Run ▸ View Breakpoints ▸ **+** ▸ Java Exception Breakpoints, then a class name | you want to stop the moment it's thrown, before the stack unwinds |
| Logpoint | a breakpoint that logs a value without stopping (IntelliJ 2026.2 added dedicated logpoints; a breakpoint with Suspend off and "Evaluate and log" on does the same in older versions) | you want to print a value without editing code |

### Stepping

Paused on line 12 of `Grades`, `int avg = average(scores);`:

| Action | What happens |
| --- | --- |
| Step Over (F8) | run `average()` completely and stop on line 13 |
| Step Into (F7) | enter `average()` and stop on its first line |
| Step Out (⇧F8) | finish `printReport` and stop in `main`, on the line that called it |
| Run to Cursor | run until the line your text cursor is on |
| Resume | run until the next breakpoint, or the end |

While paused, the **Frames** list shows the call stack, newest on top; click any frame to see *its* variables in the **Variables** pane. **Evaluate Expression** lets you type any Java expression and run it right there. That last one runs real code, so evaluating something that changes state really does change your program.

### Default shortcuts

*(Confirm in Settings ▸ Keymap. On a Mac, the F keys may need Fn.)*

| Action | macOS | Windows / Linux |
| --- | --- | --- |
| Run / Debug | ⌃R / ⌃D | Shift+F10 / Shift+F9 |
| Toggle line breakpoint | ⌘F8 | Ctrl+F8 |
| View all breakpoints | ⌘⇧F8 | Ctrl+Shift+F8 |
| Step Over / Into / Out | F8 / F7 / ⇧F8 | F8 / F7 / Shift+F8 |
| Run to Cursor | ⌥F9 | Alt+F9 |
| Resume | ⌘⌥R | F9 |
| Evaluate Expression | ⌥F8 | Alt+F8 |

In the Console, each `(File.java:21)` in a stack trace is a link to that line. For a trace copied from a log file, Find Action (⌘⇧A or Ctrl+Shift+A) ▸ "Analyze Stack Trace" turns it into the same links.

---

## 7. Conditional breakpoints

A condition is a Java expression that is **true or false**, built from the variables that exist on that line. Each time the thread reaches the line, the JVM pauses it, the debugger evaluates the condition, and it stays paused only if the result is true.

**A good condition describes the failure, not the numbers you happen to see in one run.** In `Totals`, `i == 4` works for that one array. Now picture a 6-element array with `count = 7`: `i == 4` stops on a perfectly valid iteration and runs straight past the failing one at `i == 6`. The condition `i >= values.length` stops exactly when the next read would fail, for any array and any count.

**Cover both ends when you can.** `index < 0 || index >= songs.length` catches an index that's too small as well as one that's too big. `||` stops early exactly as in C: if the left side is true, the right side never runs.

**A breakpoint with no condition stops on every hit.** In the playlist program of section 9, a breakpoint on the line inside `songAt` with no condition paused three times, once per call, before the one that mattered. In a loop that runs 10,000 times, a condition is the difference between one stop and an afternoon of clicking.

**Conditions aren't free.** The thread stops at the line on *every* pass while the debugger checks the condition, so a conditional breakpoint inside a busy loop can slow the program a lot.

---

## 8. Exception breakpoints

You can make the debugger pause the moment an `ArrayIndexOutOfBoundsException` is thrown, without knowing which line will throw it. Open Run ▸ View Breakpoints (⌘⇧F8 or Ctrl+Shift+F8), click **+**, choose Java Exception Breakpoints and type the class name. Press Debug, and it pauses on the throwing line *before* the stack unwinds, with every frame still there to inspect.

| | Conditional line breakpoint | Exception breakpoint |
| --- | --- | --- |
| What you choose | a **place**: one line, plus a condition | an **event**: "an exception of this class was thrown" |
| Do you need to know the line? | yes | no: it stops wherever the throw happens |
| What it can catch | any state you can describe, even a wrong value that never throws | only problems that throw an exception |
| Cost | the thread stops at the line on every pass while the condition is checked | almost nothing until an exception is actually thrown |

**How it works underneath:** over the JDWP connection, the IDE registers interest in an *event*, "exceptions of this class", rather than a location. When your JVM throws one, it pauses the thread and reports where it was thrown, plus where it will be caught, or that nothing will catch it. The IDE then decides whether to stay paused, based on two checkboxes:

- **Uncaught exceptions:** the ones that will end the thread. Usually what you want.
- **Caught exceptions:** ones that some `catch` block will handle. Use this carefully, because the JDK throws and catches exceptions internally as part of normal work. Class loading, for example, asks one class loader after another, and each miss throws a `ClassNotFoundException` that the next one catches. The breakpoint's **Class filters** option limits it to your own package.

**Exceptions come in families.** `ArrayIndexOutOfBoundsException` is a kind of `IndexOutOfBoundsException`, and so is `StringIndexOutOfBoundsException`. A breakpoint on `IndexOutOfBoundsException` therefore stops on all of them.

```mermaid
flowchart TD
  A{"Does the bug throw<br/>an exception?"} -->|yes| B{"Do you know which<br/>line throws it?"}
  A -->|"no: it's a wrong value"| C["Conditional line breakpoint<br/>that describes the wrong value"]
  B -->|no| D["Exception breakpoint<br/>on that exception class"]
  B -->|yes| E["Line breakpoint with a condition<br/>that describes the failure"]
```

Notice: only a condition can catch a bug that never throws, such as an average that comes out negative.

---

## 9. Case study: a playlist that crashes on purpose

**The exercise:** write a program whose crash ends with exactly this trace (line numbers are up to you):

```
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 5
	at Playlist.songAt(Playlist.java:__)
	at Playlist.playNext(Playlist.java:__)
	at Playlist.main(Playlist.java:__)
```

The rules: one class with 5 song names in a `String[]`; `main` calls `playNext`, which calls `songAt`, which only returns `songs[index]`; at least 2 lines starting `now playing: ` before the crash; and the bad index must be **made in `playNext`**, not handed over ready-made by `main`.

### First attempt: a random index

A natural first idea is to let chance produce the bad index:

```java
public class Playlist {

    static void main() {
        String[] songNames = {"Song_1", "Song_2", "Song_3", "Song_4", "Song_5"};

        int i = 0;
        while (i < 20) {
            System.out.println("now playing: " + playNext(songNames));
            i++;
        }
    }

    static String playNext(String[] songs) {
        int n = 10; // Example range limit
        int randomInt = (int)(Math.random() * n);
        return songAt(songs, randomInt);
    }

    static String songAt(String[] songs, int index) {
        return songs[index];
    }
}
```

`Math.random()` returns a `double` from 0.0 up to, but not including, 1.0. Multiplying by 10 gives 0.0 up to 9.99…, and the `(int)` cast cuts off the fraction, the same truncation as in C. So the index is a whole number from 0 to 9, each equally likely:

```
index:   0    1    2    3    4  |  5    6    7    8    9
songs: [S_1][S_2][S_3][S_4][S_5]|  past the end → exception
```

Half the possible values are past the end, so **every** call has a 50% chance of crashing. A million simulated runs gave:

| What a run prints | Share of runs |
| --- | --- |
| a crash on the first call, no `now playing` lines | 50% |
| exactly 1 line, then the crash | 25% |
| 2 or more lines, then the crash | 25% |
| all 20 lines and no crash | 1 in a million |
| **the target: 2 or more lines, then `Index 5`** | **5%** |

Only 1 crash in 5 says `Index 5`; the rest say 6, 7, 8 or 9. In six real runs of this file, none produced the target output.

**This is why randomness and debugging don't mix.** You can't predict a program whose output depends on chance, and you can't debug a crash you can't make happen again. A prediction such as "it prints some random song, then crashes" can never be wrong, so it can never tell you anything. In a job, a bug that appears in 5% of runs can take days to pin down, and a test that sometimes passes and sometimes fails with no code change, called a **flaky test**, is one of the most expensive problems a team can have. The standard cure is to replace the uncontrollable input, whether chance or the clock, with one you control.

### Second attempt: the same output every run

```java
public class Playlist {
    public static String songAt(String[] songs, int index) {
        return songs[index];
    }

    public static void playNext(String[] songs, int currentIndex) {
        int nextIndex = currentIndex + 1;                // the bad value is made here, in playNext
        String nextSong = songAt(songs, nextIndex);
        System.out.println("now playing: " + nextSong);
    }

    public static void main(String[] args) {
        String[] songs = {"song 1", "song 2", "song 3", "song 4", "song 5"};
        playNext(songs, 2);                              // all three are valid indexes for 5 songs
        playNext(songs, 3);
        playNext(songs, 4);                              // the last song: "next" is past the end
    }
}
```

Three runs produced byte-for-byte identical output:

```
now playing: song 4
now playing: song 5
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 5
	at Playlist.songAt(Playlist.java:3)
	at Playlist.playNext(Playlist.java:8)
	at Playlist.main(Playlist.java:16)
```

Because the program is deterministic, this output can be predicted exactly, line numbers included, before running it. And it's a realistic bug: "play the song after the current one" breaks only when the current song is the last one. That's an **off-by-one at the end of a list**: the logic is right everywhere except at the boundary. A real music app has to decide what happens there, either wrapping round to the first song or stopping.

**A C habit you can drop:** this file puts `songAt` first and `main` last, as C requires, because a C compiler reads top to bottom and needs a function declared before it's called. `javac` reads the whole class before checking any calls, so methods can go in any order. Many Java teams put `main` first, so a reader sees the big picture before the details.

### Inside the debugger

Set a breakpoint on line 3 with the condition `index < 0 || index >= songs.length`, then press Debug:

- **It pauses once**, on the third call.
- **The Console shows 2 `now playing` lines.** In `System.out.println("now playing: " + nextSong)`, nothing prints until `songAt` has returned. On the failing call it never returns, so `println` never starts. That's also why no `println` frame appears in the trace.
- **Clicking each frame in the Frames list shows its own variables:**

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 330" width="760" font-family="Helvetica, Arial, sans-serif">
  <rect x="1" y="1" width="758" height="328" rx="12" fill="#fbfcfe" stroke="#cbd5e0"/>
  <text x="24" y="34" font-size="16" font-weight="bold" fill="#1f2933">Variables pane, after clicking each frame (paused on line 3)</text>
  <rect x="20" y="52" width="232" height="200" rx="8" fill="#fde8e4" stroke="#c0392b" stroke-width="2"/>
  <text x="34" y="78" font-size="14" font-weight="bold" fill="#7b241c">songAt : 3</text>
  <text x="34" y="106" font-size="12" fill="#1f2933" font-family="Menlo, Consolas, monospace">songs = {String[5]<tspan fill="#1d6b62" font-weight="bold">@1200</tspan>}</text>
  <text x="34" y="128" font-size="12" fill="#1f2933" font-family="Menlo, Consolas, monospace">index = 5</text>
  <text x="34" y="158" font-size="12" fill="#4a5568" font-style="italic">evaluated by the IDE:</text>
  <text x="34" y="178" font-size="12" fill="#1f2933" font-family="Menlo, Consolas, monospace">songs[index] =</text>
  <text x="34" y="198" font-size="12" fill="#c0392b" font-family="Menlo, Consolas, monospace">Invalid array range:</text>
  <text x="34" y="216" font-size="12" fill="#c0392b" font-family="Menlo, Consolas, monospace">5 to 5</text>
  <rect x="264" y="52" width="232" height="200" rx="8" fill="#eaf0f8" stroke="#4a6fa5" stroke-width="2"/>
  <text x="278" y="78" font-size="14" font-weight="bold" fill="#24415f">playNext : 8</text>
  <text x="278" y="106" font-size="12" fill="#1f2933" font-family="Menlo, Consolas, monospace">songs = {String[5]<tspan fill="#1d6b62" font-weight="bold">@1200</tspan>}</text>
  <text x="278" y="128" font-size="12" fill="#1f2933" font-family="Menlo, Consolas, monospace">currentIndex = 4</text>
  <text x="278" y="150" font-size="12" fill="#1f2933" font-family="Menlo, Consolas, monospace">nextIndex = 5</text>
  <text x="278" y="180" font-size="12" fill="#4a5568" font-style="italic">nextSong is not listed:</text>
  <text x="278" y="198" font-size="12" fill="#4a5568" font-style="italic">its scope starts only after</text>
  <text x="278" y="216" font-size="12" fill="#4a5568" font-style="italic">songAt returns</text>
  <rect x="508" y="52" width="232" height="200" rx="8" fill="#eaf0f8" stroke="#4a6fa5" stroke-width="2"/>
  <text x="522" y="78" font-size="14" font-weight="bold" fill="#24415f">main : 16</text>
  <text x="522" y="106" font-size="12" fill="#1f2933" font-family="Menlo, Consolas, monospace">args = {String[0]}</text>
  <text x="522" y="128" font-size="12" fill="#1f2933" font-family="Menlo, Consolas, monospace">songs = {String[5]<tspan fill="#1d6b62" font-weight="bold">@1200</tspan>}</text>
  <text x="24" y="282" font-size="13" fill="#1f2933">The same <tspan fill="#1d6b62" font-weight="bold">@1200</tspan> in all three frames: one array, with three variables referring to it.</text>
  <text x="24" y="306" font-size="13" fill="#1f2933">The ID is handed out per debug session; another session showed @1114 for the same array.</text>
</svg>

Notice: the frames hold different variables, but `songs` in every frame is the same object.

Three things in that picture deserve a closer look.

**The `@` number is an ID, not an address.** In C you might print a pointer with `%p`. Java's garbage collector can move objects around in memory, so an address wouldn't stay valid; instead, the debugger gives each object an ID. Equal IDs in one session mean the same object. IDs from *different* sessions can't be compared: the same array showed `@1114` in one session and `@1200` in the next.

**Why `nextSong` is missing.** With debug information on, `javac` records each local variable's **scope**: the stretch of bytecode where it exists. `nextSong`'s scope begins once its value has been stored, which can't happen until `songAt` returns. Paused inside `songAt`, the variable doesn't exist yet.

**Two messages for one array access.** The program's own error says `Index 5 out of bounds for length 5`. The debugger showed `Invalid array range: 5 to 5` for `songs[index]`. They come from different places:

- **The program's message** comes from your JVM running the bytecode on line 3, which checks the index before reading the array.
- **The debugger's message** comes from the IDE's side. To show `songs[index]`, IntelliJ doesn't run your line 3. It asks the paused JVM, over JDWP, for "1 element starting at index 5", and the JDK's debugger library, JDI (the Java Debug Interface), rejects that request in its own words. Your program never sees that exception; it only crashes when you press Resume and line 3 really runs.

### Edge cases at the boundary

Because `nextIndex = currentIndex + 1`, the program fails when `currentIndex >= songs.length - 1` or `currentIndex < -1`. Try three cases, one per run, since the first uncaught exception ends the program. Predict the exception's first line and the top frame before each run.

| Case | `songs` in `main` | the one call in `main` |
| --- | --- | --- |
| A | `{}` (empty) | `playNext(songs, -1)` |
| B | `null` | `playNext(songs, 0)` |
| C | the five songs | `playNext(songs, -2)` |

<details>
<summary>Answers for A and C</summary>

- **A:** `ArrayIndexOutOfBoundsException: Index 0 out of bounds for length 0`, thrown in `songAt`. Every index is out of bounds for an empty array, even 0.
- **C:** `ArrayIndexOutOfBoundsException: Index -1 out of bounds for length 5`, thrown in `songAt`. Unlike C, Java rejects negative indexes too.

Case B belongs to the next topic, `null` and `NullPointerException`, and is answered there.

</details>

---

## 10. Senior depth: stack traces in production

**In production you rarely get a debugger; you get logs.** In a web server, an uncaught exception doesn't kill the server. The framework catches it, returns an HTTP 500 error to that one user, writes the stack trace to the log and carries on serving everyone else. Those traces are often 100 frames or more, mostly framework code. Find the first frame in your own package (`com.shop.orders`, say) and the last `Caused by`.

**Exceptions with no stack trace.** A program threw an `ArithmeticException` 200,000 times from one small method:

```java
// File: FastThrow.java
public class FastThrow {
    static int divide(int a, int b) {
        return a / b;                                    // b is always 0 here, so this always throws
    }

    public static void main(String[] args) {
        int withoutTrace = 0;
        int firstAt = -1;
        for (int i = 0; i < 200_000; i++) {
            try {
                divide(i, 0);
            } catch (ArithmeticException e) {            // catch it so the loop keeps going
                if (e.getStackTrace().length == 0) {     // an exception with no frames at all
                    withoutTrace++;
                    if (firstAt < 0) {
                        firstAt = i;
                        System.out.println("first trace-less exception at throw " + i + ", message = " + e.getMessage());
                    }
                }
            }
        }
        System.out.println("thrown: 200000, without a stack trace: " + withoutTrace);
    }
}
```

| Run on JDK 21 | First exception with no trace | Exceptions with no trace (of 200,000) |
| --- | --- | --- |
| default, three runs | after 1,102 to 1,168 throws | 157,872 to 165,106 |
| interpreter only (`-Xint`) | never | 0 |
| C1 compiler only (`-XX:TieredStopAtLevel=1`) | never | 0 |
| `-XX:-OmitStackTraceInFastThrow` | never | 0 |

Once HotSpot's optimizing compiler, C2, had compiled `divide`, it stopped building new exceptions there and threw a pre-made one with **no stack trace and no message**. The interpreter and the C1 compiler never did. This only applies to exceptions the JVM throws by itself (dereferencing `null`, integer division by zero, a bad array index, a bad cast, or storing the wrong type into an array); an exception your code creates with `throw new …` always keeps its trace.

In production this shows up as thousands of log lines that say only `java.lang.NullPointerException`. Two ways to find the source:

1. **Search the logs for the first occurrences**, from before the code got hot; those still have full traces. This can fail if old log files have already been deleted on schedule ("log rotation").
2. **Restart one instance with `-XX:-OmitStackTraceInFastThrow`.** Every throw then builds a full trace again, which costs real CPU if it's thrown thousands of times a second, so try it first on a **canary**: one instance out of many, which takes a change before the rest.

**Pausing changes behavior.** IntelliJ's default breakpoint suspends *all* threads. While you study a variable, timeouts elsewhere can fire, and timing-dependent bugs can vanish. A bug that disappears when you observe it is nicknamed a **heisenbug**. Logs and thread dumps don't pause anything.

**Remote debugging.** Starting a JVM with `-agentlib:jdwp=transport=dt_socket,server=y,suspend=n,address=*:5005` lets an IDE attach to it, for example in a container on your laptop. Never do this in production: one breakpoint freezes real users' requests, and an open JDWP port has no authentication, so anyone who can reach it can run code inside your JVM.

**Log the whole exception.** Code that logs only `e.getMessage()` throws the stack trace away, and as the table above shows, the message can even be `null`.

---

## 11. Common traps, and the habit that avoids each

| Trap | What it looks like | The habit that avoids it |
| --- | --- | --- |
| Stopping at the top frame | "It failed in `sumFirst`, so the bug is in `sumFirst`" | Walk down the frames until you reach the one that *made* the bad value |
| Reading only the call line | Blaming line 10 when the value was made on line 9 | Read the lines just above each call too |
| Treating the first exception as the cause | Fixing "bad port" instead of `"8O8O"` | Go to the last `Caused by` |
| A condition that names this run's numbers | `i == 4` | Describe the failure: `i >= values.length` |
| A condition that isn't true or false | "index access songs[index]" | Write a boolean expression from the variables on that line |
| Forgetting to attach the condition | The breakpoint pauses on every call | Check the red dot shows a **?** before pressing Debug |
| A prediction that can't be wrong | "It prints some random song" | Predict exact lines, values and line numbers |
| Calling a prediction "matched" when the text differs | `no long word` vs `no long words` | Compare line by line; any difference is a signal |
| Predicting Console text when asked for variables | "songAt shows: now playing: song 4" | Variables shows each variable's value in the selected frame; the Console shows only what was printed |
| Writing down expected values as observations | Filling in an `@` number without clicking the frame | Record only what the tool showed in this run, and label anything else as a guess |
| Debugging a program that depends on chance | Output changes from run to run | Make it deterministic first, so the bug happens every time |
| Line numbers that point at the wrong code | The trace describes an older version of the file | Recompile after every edit, or let the IDE build before launch |
| Options in the wrong box | `Could not find or load main class march.csv` | VM options before the class name, program arguments after it |
| "Works in the IDE, file not found in the terminal" | A relative path like `"scores.txt"` fails | Relative paths resolve from the working directory |
| Logging only the message | Logs with no trace, or a `null` message | Log the whole exception |

---

## 12. What interviewers probe

- "Walk me through how you'd debug a production error you can't reproduce."
- "Where is the root cause in a chained stack trace? What does `... 3 more` mean?"
- "Why might an exception in the logs have no stack trace, and what would you do about it?"
- "When would you use an exception breakpoint instead of a conditional line breakpoint?"
- "Can attaching a debugger change how a program behaves?"
- "Why shouldn't a production JVM run with a JDWP port open?"

---

## 13. Test yourself

Answer out loud or on paper before you open each answer.

<details>
<summary>1. What does IntelliJ actually do when you press Run?</summary>

It compiles the changed `.java` files with `javac` ("Before launch: Build"), then starts `java` with the JDK, VM options, classpath, main class, program arguments and working directory saved in the run configuration.

</details>

<details>
<summary>2. A run configuration has <code>-Xmx1g</code> under Program arguments. What happens?</summary>

The program runs, but `-Xmx1g` arrives as `args[0]`, a plain string. The JVM never sees it, so the heap limit isn't applied, and nothing warns you.

</details>

<details>
<summary>3. In a stack trace, what does the top <code>at</code> line mean, and what do the lines below it mean?</summary>

The top line is where the exception was thrown. Each line below is a call that hadn't finished, paused on the line where it called the frame above it.

</details>

<details>
<summary>4. Why doesn't the first, successful <code>printReport("math", …)</code> call appear in the <code>Grades</code> trace?</summary>

It had already returned. A stack trace records only the frames still on the stack at the moment of the throw, not the program's history.

</details>

<details>
<summary>5. In the <code>Shop</code> trace, which frame made the bad index, and on which line?</summary>

`printLast`, on line 9: `int lastIndex = prices.length;`. The trace shows `printLast` at line 10, the call to `priceAt`.

</details>

<details>
<summary>6. Where is the root cause in a chained trace, and what does <code>... 1 more</code> mean?</summary>

The last `Caused by`. `... 1 more` means one remaining frame is identical to the bottom frame of the exception above it, so Java doesn't repeat it.

</details>

<details>
<summary>7. Why does <code>javac -g</code> change a <code>NullPointerException</code> message from <code>"&lt;local1&gt;"</code> to <code>"name"</code>?</summary>

`-g` stores local variable names in the `.class` file, as `gcc -g` does for `gdb`. Without them, the JVM only knows the variable's slot number.

</details>

<details>
<summary>8. Why is <code>i == 4</code> a weaker breakpoint condition than <code>i &gt;= values.length</code>?</summary>

`i == 4` describes one run's numbers. With a different array or count it stops on a valid iteration, or misses the failure entirely. `i >= values.length` describes the failure itself.

</details>

<details>
<summary>9. When can an exception breakpoint not help you at all?</summary>

When the bug is a wrong value that never throws, such as an average that comes out negative. Only a conditional line breakpoint that describes the wrong value can catch it.

</details>

<details>
<summary>10. Paused inside <code>songAt</code>, why doesn't <code>nextSong</code> appear in the <code>playNext</code> frame?</summary>

Its scope begins after its value is stored, and that can't happen until `songAt` returns.

</details>

<details>
<summary>11. Production logs fill with <code>java.lang.NullPointerException</code> lines that have no message and no frames. Why, and what do you do?</summary>

Once the throwing code is compiled by C2, HotSpot throws a pre-made exception without a stack trace or message (`OmitStackTraceInFastThrow`). Search for the earliest occurrences, which still have full traces, or restart one instance with `-XX:-OmitStackTraceInFastThrow`.

</details>

<details>
<summary>12. Why can't you usefully predict or debug the random-index <code>Playlist</code>, and what's the general fix?</summary>

Its output depends on chance: each call crashes half the time, and the target output appears in only about 5% of runs. Replace the uncontrollable input with one you control, so the program behaves the same way every time.

</details>

---

## Further reading

- [IntelliJ IDEA: Breakpoints](https://www.jetbrains.com/help/idea/2026.3/using-breakpoints.html): line, exception and conditional breakpoints, caught and uncaught exceptions, and class filters.
- [Java Debug Wire Protocol (Java SE 25)](https://docs.oracle.com/en/java/javase/25/docs/specs/jdwp/jdwp-spec.html): the protocol between a debugger and the JVM.
- [`Throwable` (Java SE 25 API)](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Throwable.html): how stack traces and causes are printed, including the `... n more` notation.
- [JEP 358: Helpful NullPointerExceptions](https://openjdk.org/jeps/358): where the "because … is null" messages come from.
- [Unified IntelliJ IDEA FAQ](https://lp.jetbrains.com/intellij-idea-unified-faq/): what changed when Community and Ultimate became one download.
