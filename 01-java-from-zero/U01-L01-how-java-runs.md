---
title: "How Java Runs: From javac to the JIT"
summary: "What happens between javac and a running program: bytecode, the JVM's interpreter and JIT compiler, lazy class loading, and how the launcher picks main."
---

# How Java Runs: From `javac` to the JIT

*Java from Zero · Unit 1 · Lesson 1*

> **About the examples:** I compiled and ran every program in this chapter on JDK 25, and copied every output from a real run. Timings and `-XX:+PrintCompilation` output differ from one machine and one run to the next.

## The short version

If you only reread one part, make it this one:

1. **`javac` writes bytecode, never machine code.** Bytecode is a set of simple instructions for a pretend CPU. `javac` stores it in `.class` files on disk.
2. **The JVM (Java Virtual Machine) runs that bytecode in two ways.**
   - At first, its **interpreter** *acts out* each instruction, using small ready-made pieces of machine code called handlers.
   - Once a method gets **hot**, meaning it has run many times, the **JIT (just-in-time) compiler** *translates* it into real machine code. This happens in memory, during the run.
3. **So Java is both compiled and interpreted.** It's even compiled twice: by `javac` before the run, and by the JIT during it.
4. **Classes load lazily, by name.** "Lazily" means only when they're needed. If a class is missing, you find out the first time a line of code needs it, which might be weeks after start-up.
5. **The `java` launcher picks `main`.** A `main(String[])` beats a `main()`. If the chosen `main` isn't static, the launcher creates the object first.
6. **`java Args` runs your last compiled bytecode, not your latest source.** Recompile after every edit.

## Why it matters

A backend service is a JVM process that runs for weeks. Once you know what happens between `javac` and the CPU, you can explain things you'll meet at work:

- why the first requests after a deploy are slow;
- why a missing library crashes a service days after it started;
- why a build that works on one machine refuses to start on another;
- why "I changed the code, but nothing happened".

---

## 1. The cast: JDK, JRE and JVM

When you install "Java", you install three things, nested inside each other like boxes:

<svg xmlns="http://www.w3.org/2000/svg" width="760" height="330" viewBox="0 0 760 330" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="The JDK contains the runtime, which contains the JVM">
  <rect x="0" y="0" width="760" height="330" rx="14" fill="#fbfaf7" stroke="#d9d6cc"/>
  <rect x="20" y="20" width="720" height="290" rx="12" fill="#eaf0f8" stroke="#4a6fa5" stroke-width="2"/>
  <text x="38" y="48" font-size="17" font-weight="bold" fill="#24415f">JDK · Java Development Kit (what you installed)</text>
  <text x="38" y="72" font-size="13" fill="#24415f" font-family="Menlo, Consolas, monospace">developer tools: javac  java  jshell  javap  jar  jcmd  jlink …</text>
  <rect x="40" y="88" width="680" height="202" rx="10" fill="#f1ecf8" stroke="#6b5b95" stroke-width="2"/>
  <text x="58" y="114" font-size="15" font-weight="bold" fill="#47386b">Runtime ("JRE"): enough to run Java, not to compile it</text>
  <text x="58" y="136" font-size="13" fill="#47386b" font-family="Menlo, Consolas, monospace">standard library: java.lang  java.util  java.io  java.net …</text>
  <rect x="60" y="152" width="640" height="118" rx="10" fill="#e4f4f1" stroke="#2a9d8f" stroke-width="2"/>
  <text x="78" y="178" font-size="15" font-weight="bold" fill="#1d6b62">JVM · Java Virtual Machine (a native program, mostly C++)</text>
  <g font-size="13" fill="#1f2933" text-anchor="middle">
    <rect x="78" y="196" width="112" height="50" rx="8" fill="#ffffff" stroke="#2a9d8f"/>
    <text x="134" y="226">class loader</text>
    <rect x="202" y="196" width="112" height="50" rx="8" fill="#ffffff" stroke="#2a9d8f"/>
    <text x="258" y="226">verifier</text>
    <rect x="326" y="196" width="112" height="50" rx="8" fill="#ffffff" stroke="#2a9d8f"/>
    <text x="382" y="226">interpreter</text>
    <rect x="450" y="196" width="112" height="50" rx="8" fill="#ffffff" stroke="#2a9d8f"/>
    <text x="506" y="226">JIT compiler</text>
    <rect x="574" y="196" width="112" height="50" rx="8" fill="#ffffff" stroke="#2a9d8f"/>
    <text x="630" y="218">garbage</text>
    <text x="630" y="235">collector</text>
  </g>
</svg>

From the inside out:

- **The JVM (Java Virtual Machine)** is a native program, written mostly in C++, that runs bytecode on your real CPU. ("Native" means it's already machine code for your computer.) Inside it are the class loader, the verifier, the interpreter, the JIT compiler and the garbage collector. You'll meet each of them below.
- **The runtime**, often called the **JRE** (Java Runtime Environment), is the JVM plus the standard library, the ready-made classes that come with Java. It's enough to *run* Java programs, but not to compile them.
- **The JDK (Java Development Kit)** adds the developer tools, including the compiler, `javac`.

Think of cooking. The JVM is the stove. The JRE adds a stocked pantry, so you can cook any finished recipe. The JDK adds the desk and pen you need to write new recipes.

If `java -version` works but `javac` is missing, you've installed only a runtime.

This lesson uses four of the JDK's tools. Each one expects a different kind of input, and mixing them up is a common first error:

| Tool | What it takes | What it gives you |
| --- | --- | --- |
| `javac` | source files: `javac Args.java` | `.class` files (bytecode) |
| `java` | a **class name** (`java Args`), or one source file in source-file mode (`java Args.java`) | a running program |
| `javap` | a **class name** (`javap Args`) or a `.class` file | readable bytecode. It's the JDK's disassembler, like `objdump -d` in C |
| `jshell` | Java expressions you type | their values, straight away |

```
❯ javap -v Args.java | grep major
Error: class not found: Args.java
```

What went wrong? `javap` read `Args.java` as the name of a class, and found no class called that. `javap` reads only compiled bytecode, never source files. The command it wanted was `javap -v Args`.

---

## 2. Two pipelines: C vs Java

```mermaid
flowchart TB
  subgraph C["C: compile everything before it runs"]
    direction LR
    c1["hello.c"] -->|"gcc: compile + link"| c2["a.out<br/>x86-64 machine code"]
    c2 -->|"OS loader"| c3(["CPU"])
  end
  subgraph J["Java: compile to bytecode, then the JVM runs it"]
    direction LR
    j1["Greeter.java"] -->|"javac"| j2["Greeter.class<br/>portable bytecode"]
    j2 -->|"java Greeter"| j3["JVM<br/>load · verify · interpret · JIT · GC"]
    j3 --> j4(["CPU"])
  end
  C ~~~ J
```

**In C,** `gcc` does all the work before your program runs. It compiles, assembles and **links** (joins your code to the libraries it uses). Out comes a native binary, a file of machine code for one operating system and one CPU.

**In Java,** the work is split into steps, and most of them happen while the program runs:

1. **`javac`** type-checks your code and writes one `.class` file per class. It writes no machine code, and it doesn't link. There are no header files either: to check types, `javac` reads other classes' `.class` files.
2. **`java Greeter`** starts the JVM, a native process.
3. The **class loader** searches the **classpath** for `Greeter.class`. The classpath is the list of folders and JAR files to search. By default, it's the current folder. A **JAR** is a zip file of `.class` files.
4. The **verifier** checks that the bytecode is safe before it runs. A corrupt `.class` file therefore can't trample memory the way a broken C binary can.
5. The **interpreter** runs the bytecode and counts how often each method runs.
6. The **JIT** turns hot methods into machine code during the run (Section 6).
7. The **garbage collector** frees objects that nothing refers to any more. There's no `free()` in Java (Lesson 6).

**An analogy.** A C binary is a book printed in one language: it's quick to read, but only for people who know that language. Bytecode is a book in a shared language, and every computer has its own reader, the JVM, who knows that language. You write the book once, and any computer with a JVM can use it.

**C bridges**

These notes are for readers who know C. If you don't, you can skip them.

- `args` holds only your arguments. C's `argv[0]`, the program name, doesn't exist here: `args[0]` is the first real argument.
- Arrays know their own length (`args.length`), so there's no `argc`.
- `main` returns `void`, which means "nothing". To set an exit status (the number a program hands back to the shell when it ends), call `System.exit(n)`.

---

## 3. What `javac` really makes: bytecode

Here's a small, complete program to work with:

```java
// File: Greeter.java (the file name must match the public class name)
public class Greeter {                                    // all Java code lives inside classes
    static int add(int a, int b) {                        // static: belongs to the class, like a plain C function
        return a + b;
    }

    public static void main(String[] args) {              // args holds only the user's arguments (no argv[0])
        System.out.println("Hello from the JVM");
        System.out.println("args.length = " + args.length); // arrays carry their own length: no argc
        for (String a : args) {                           // enhanced for: each element, in order
            System.out.println("arg: " + a);
        }
        System.out.println("2 + 3 = " + add(2, 3));       // add runs first, then 5 is appended to the text
        System.out.println("Running on Java " + Runtime.version().feature());
    }
}
```

```
$ javac Greeter.java
$ java Greeter alpha beta
Hello from the JVM
args.length = 2
arg: alpha
arg: beta
2 + 3 = 5
Running on Java 25
```

Now look inside the `.class` file with `javap -c`. The `//` comments were added for this page; `javap` doesn't print them:

```
  static int add(int, int);
    Code:
       0: iload_0      // push local slot 0 (a)
       1: iload_1      // push local slot 1 (b)
       2: iadd         // pop two values, push their sum
       3: ireturn      // return the value on top of the stack
```

The JVM is a **stack machine**. A real CPU works on values in registers, its small set of built-in storage slots. The JVM's instructions use two things instead:

- an **operand stack**, a pile where you add ("push") and remove ("pop") values only at the top, like a stack of plates;
- numbered **local-variable slots**, which each method call gets for its parameters and variables.

Here's `add(2, 3)`, one instruction at a time:

| Instruction | Operand stack afterwards | What happened |
| --- | --- | --- |
| (start) | empty | slot 0 holds 2 (`a`), slot 1 holds 3 (`b`) |
| `iload_0` | 2 | pushed slot 0 |
| `iload_1` | 2, 3 | pushed slot 1 |
| `iadd` | 5 | popped 2 and 3, pushed 5 |
| `ireturn` | (returns 5) | returned the top of the stack |

Notice that one line of source, `return a + b;`, became four instructions. Bytecode isn't organized into lines: it's a list of instructions, and each of these four is one byte long. That's why the JVM reports `add` as **4 bytes** in Section 7.

The class file also records which Java version it was compiled for:

```
$ javap -v Greeter | grep major
  major version: 69        // 69 = Java 25 (Java 21 is 65)
```

---

## 4. Four ways to run Java

| Way | Command | Use it for |
| --- | --- | --- |
| Compile, then run | `javac Greeter.java`, then `java Greeter` | real projects. From U06, a build tool called Gradle does this for you, and you ship a JAR that runs with `java -jar app.jar` |
| Source-file mode (Java 11, JEP 330) | `java Greeter.java` | quick programs. It compiles in memory and writes no `.class` file. Since Java 22 (JEP 458), the file can use other `.java` files in the same folder |
| Compact source file (Java 25, JEP 512) | `java Hi.java`, for a file with no class declaration | learning and scripts |
| JShell (Java 9) | `jshell` | quick experiments in a REPL (read-eval-print loop): you type a line and see its result at once |

A **JEP** is a JDK Enhancement Proposal, the public document that describes a change to Java.

A compact source file declares no class at all:

```java
// File: Hi.java
void main() {                                  // instance main: no public, no static, no String[]
    String name = IO.readln("Your name: ");    // java.lang.IO prints a prompt, then reads one line
    IO.println("Hi, " + name + "!");
}
```

```
$ java Hi.java
Your name: Ada
Hi, Ada!
```

The compiler wraps a compact source file in a class for you, and `javap` can show it. Below is the output for a small program called `Args`, written both ways:

```
❯ javap Args            # the compact version
Compiled from "Args.java"
final class Args {
  Args();
  void main(java.lang.String[]);
}

❯ javap Args            # the classic version
Compiled from "Args.java"
public class Args {
  public Args();
  public static void main(java.lang.String[]);
}
```

Two things to notice:

- Both classes have a constructor, `Args()`, that neither file wrote. A constructor is the code that sets up a new object. When you don't write one, the compiler adds a default constructor with no parameters (Lesson 5).
- The compact `main` has no `static`. Section 5 explains why that matters.

JShell is handy for checking a hunch:

```
jshell> 7 / 2
$1 ==> 3                     // int / int truncates, as in C
jshell> 7 / 2.0
$2 ==> 3.5                   // one double operand gives floating-point division
jshell> Integer.MAX_VALUE + 1
$3 ==> -2147483648           // silent wrap-around (Lesson 3)
```

### Stale bytecode: `java Args` vs `java Args.java`

This one catches almost everyone. `Args` is a small program that prints how many arguments it got, then lists them:

```java
// File: Args.java
public class Args {
    public static void main(String[] args) {
        System.out.println(args.length + " arguments");
        for (int i = 0; i < args.length; i++) {
            System.out.println(i + ": " + args[i]);
        }
    }
}
```

With one argument, it says "1 arguments", which is bad English. Suppose you edit `Args.java` so that it prints "1 argument". You run `java Args x`, and you still get the old output:

```
❯ java Args x
1 arguments
0: x
```

```mermaid
flowchart LR
  src["Args.java<br/>your latest edit"]
  cls["Args.class<br/>from your last javac"]
  src -->|"javac Args.java"| cls
  r1["java Args"] -->|"runs"| cls
  r2["java Args.java"] -->|"compiles in memory, then runs"| src
```

`java Args` runs whatever bytecode `javac` last wrote. The edit is in `Args.java`, but `Args.class` is still the old version. Source-file mode, `java Args.java`, compiles your current source every time, so it does show the fix. One folder can hold two different programs under the same name.

It's like editing a document after you've printed it. The paper in your hand doesn't change until you print again.

The fix is one command, `javac`:

```
❯ javac Args.java
❯ java Args x
1 argument
0: x
```

**The rule:** `java Args` runs your last *compiled* code. It can't see your edits until you run `javac` again.

At work, the same bug on a bigger scale sounds like this: "I changed the code, but production still does the old thing." The deployed build was made before the change.

**A related detail.** In Java 11-21, source-file mode refused to run when a `.class` file of the same name sat on the classpath ("error: class found on application class path"). A test on Java 25.0.5 shows that it no longer refuses: `java Args.java x` ran the new source while the stale `Args.class` was right beside it.

---

## 5. Who calls `main`? The launcher's rules

The `java` command, called the **launcher**, decides which `main` to call. Your code doesn't. Since Java 25 (JEP 512), it follows these rules:

```mermaid
flowchart TD
  A["java Two"] --> B{"Is there a main<br/>with a String[] parameter?"}
  B -->|yes| C["choose it"]
  B -->|no| D{"Is there a main<br/>with no parameters?"}
  D -->|yes| E["choose it"]
  D -->|no| F["error: no main method found"]
  C --> G{"Is the chosen<br/>main static?"}
  E --> G
  G -->|yes| H["call it directly:<br/>no object needed"]
  G -->|no| I["new Two(), which runs the constructor,<br/>then call main on that object"]
```

**The `Two.java` puzzle.** This class has two `main` methods. Which one runs?

```java
public class Two {
    void main() { System.out.println("instance main"); }
    public static void main(String[] args) { System.out.println("static main with args"); }
}
```

First, it does compile. Two methods with the same name but different parameter lists are called **overloads** (Lesson 5), and Java allows them.

`java Two.java` prints `static main with args`, because a `main` with a `String[]` parameter wins. The launcher never considers the instance `main()`. (An **instance** method is one without `static`: it belongs to an object, not to the class.)

**`Solo.java`: watching the launcher create the object**

```java
public class Solo {
    Solo() { System.out.println("constructor ran"); }        // runs when a Solo object is created
    void main() { System.out.println("instance main ran"); } // the only main: no static
}
```

```
❯ java Solo.java
constructor ran
instance main ran
```

The constructor's line is the proof. The launcher did `new Solo()`, then called `main` on that new object. Nothing in the source code creates it.

**Why an instance method needs an object, in C terms:**

```c
// static main: a plain function, so nothing needs to exist before you call it
void args_main_static(char **argv);

// instance main: needs an object, like a function that takes a struct pointer
struct Args { int unused; };
void args_main(struct Args *self, char **argv);

struct Args a;          // ≈ new Args()
args_main(&a, argv);    // ≈ a.main(args)
```

In Java, that hidden `self` is called `this`. You can see it in the bytecode:

- In an instance method, local slot 0 holds `this`.
- In the static `add`, slot 0 held `a`, because a static method has no `this`.

Here's an everyday version. "What's the capital of France?" has one answer, whoever you ask: that's a static method. "What's your name?" makes sense only when there's a person to ask: that's an instance method.

> **Common mistake.** Many people think an instance `main` runs only if their own code creates the object, or that a compiled class's `main` runs "the classic way", without one. Compiling doesn't make a method static. Check with `javap`: if `main` has no `static`, the launcher must create an object.

---

## 6. The big one: interpreter vs JIT

This is the hardest idea in the lesson, so it gets the most space.

### The CPU runs only machine code

A CPU runs exactly one kind of thing: **machine code**, the bytes that encode instructions for one CPU family (x86-64 in most PCs, ARM in Apple Silicon and phones). It can't read Java, and it can't read bytecode.

So there's one question to keep asking: **who wrote the machine code the CPU is running right now?**

```mermaid
flowchart LR
  cpp["C++ compiler<br/>(when the JDK was built)"] -->|"machine code"| jvm["the java program<br/>(the JVM, incl. the interpreter)"]
  you["your Hot.java"] --> javac["javac<br/>(before the run)"]
  javac -->|"bytecode"| cls["Hot.class on disk"]
  cls -->|"read as data"| jvm
  jvm -->|"JIT, during the run,<br/>for hot methods only"| mc["new machine code<br/>(in memory, the code cache)"]
```

| Who writes machine code | When | What that machine code is |
| --- | --- | --- |
| a C/C++ compiler | when the JDK was built, long before your program existed | the JVM itself, including the code that sets up the interpreter's handlers at start-up |
| `javac` | **never**: it writes only bytecode | nothing |
| the JIT compiler, inside the JVM | during your run, after a method has run many times | your hot methods |

### Interpreting means *acting out*, not translating

In everyday English, an interpreter translates. In computing, an **interpreter performs**: it reads each instruction and does what it says. It produces no translation at all.

You may already use one every day. When you run `bash backup.sh`, bash reads each line and runs it. Your script never becomes machine code; the CPU runs bash's machine code. The JVM's interpreter plays the part of bash, and your bytecode is the script.

<svg xmlns="http://www.w3.org/2000/svg" width="800" height="400" viewBox="0 0 800 400" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="The interpreter acts out bytecode with prebuilt handlers; the JIT translates hot bytecode into new machine code">
  <defs>
    <marker id="arrB" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#555"/>
    </marker>
  </defs>
  <rect x="0" y="0" width="800" height="400" rx="14" fill="#fbfaf7" stroke="#d9d6cc"/>
  <text x="30" y="46" font-size="17" font-weight="bold" fill="#a85a12">Interpreter: acts it out</text>
  <text x="30" y="66" font-size="12.5" fill="#5b4a3a">on every call, using handlers the JVM built at start-up</text>
  <text x="40" y="98" font-size="12" fill="#47386b">add's bytecode (data)</text>
  <text x="230" y="98" font-size="12" fill="#a85a12">handlers (machine code)</text>
  <g font-family="Menlo, Consolas, monospace" font-size="13" text-anchor="middle" fill="#1f2933">
    <rect x="40" y="108" width="120" height="34" rx="6" fill="#ece6f6" stroke="#6b5b95"/>
    <text x="100" y="130">iload_0</text>
    <rect x="40" y="152" width="120" height="34" rx="6" fill="#ece6f6" stroke="#6b5b95"/>
    <text x="100" y="174">iload_1</text>
    <rect x="40" y="196" width="120" height="34" rx="6" fill="#ece6f6" stroke="#6b5b95"/>
    <text x="100" y="218">iadd</text>
    <rect x="40" y="240" width="120" height="34" rx="6" fill="#ece6f6" stroke="#6b5b95"/>
    <text x="100" y="262">ireturn</text>
    <rect x="230" y="108" width="150" height="34" rx="6" fill="#fde3c5" stroke="#d98a2b"/>
    <text x="305" y="130">iload_0 handler</text>
    <rect x="230" y="152" width="150" height="34" rx="6" fill="#fde3c5" stroke="#d98a2b"/>
    <text x="305" y="174">iload_1 handler</text>
    <rect x="230" y="196" width="150" height="34" rx="6" fill="#fde3c5" stroke="#d98a2b"/>
    <text x="305" y="218">iadd handler</text>
    <rect x="230" y="240" width="150" height="34" rx="6" fill="#fde3c5" stroke="#d98a2b"/>
    <text x="305" y="262">ireturn handler</text>
  </g>
  <g stroke="#555" stroke-width="1.6" marker-end="url(#arrB)">
    <line x1="162" y1="125" x2="226" y2="125"/>
    <line x1="162" y1="169" x2="226" y2="169"/>
    <line x1="162" y1="213" x2="226" y2="213"/>
    <line x1="162" y1="257" x2="226" y2="257"/>
  </g>
  <rect x="230" y="284" width="150" height="30" rx="6" fill="none" stroke="#d98a2b" stroke-dasharray="4 3"/>
  <text x="305" y="304" font-size="12" text-anchor="middle" fill="#a85a12">… ~200 handlers in all</text>
  <text x="30" y="342" font-size="13.5" font-weight="bold" fill="#1f2933">No machine code is made for add.</text>
  <text x="30" y="362" font-size="13" fill="#1f2933">Bytecode only picks which handler runs next.</text>
  <line x1="405" y1="30" x2="405" y2="368" stroke="#c9c4b6" stroke-dasharray="5 4"/>
  <text x="430" y="46" font-size="17" font-weight="bold" fill="#1d6b62">JIT: translates it</text>
  <text x="430" y="66" font-size="12.5" fill="#2f4f4a">once, after add has run many times</text>
  <rect x="485" y="98" width="230" height="40" rx="6" fill="#ece6f6" stroke="#6b5b95"/>
  <text x="600" y="123" font-size="13" text-anchor="middle" fill="#1f2933">add's bytecode (data)</text>
  <line x1="600" y1="140" x2="600" y2="174" stroke="#555" stroke-width="1.6" marker-end="url(#arrB)"/>
  <text x="612" y="162" font-size="12" font-style="italic" fill="#555">add got hot</text>
  <rect x="485" y="178" width="230" height="44" rx="6" fill="#d4efea" stroke="#2a9d8f"/>
  <text x="600" y="205" font-size="13" text-anchor="middle" fill="#1f2933">JIT compiler (inside the running JVM)</text>
  <line x1="600" y1="224" x2="600" y2="254" stroke="#555" stroke-width="1.6" marker-end="url(#arrB)"/>
  <rect x="485" y="258" width="230" height="52" rx="6" fill="#2a9d8f" stroke="#1d6b62"/>
  <text x="600" y="280" font-size="13.5" font-weight="bold" text-anchor="middle" fill="#ffffff">NEW machine code for add</text>
  <text x="600" y="299" font-size="12" text-anchor="middle" fill="#ffffff">kept in memory (the code cache)</text>
  <text x="430" y="342" font-size="13.5" font-weight="bold" fill="#1f2933">Every later call jumps straight here:</text>
  <text x="430" y="362" font-size="13" fill="#1f2933">no handlers, no dispatch.</text>
  <text x="400" y="390" font-size="12.5" text-anchor="middle" fill="#555">javac never makes machine code: it only writes bytecode (.class files).</text>
</svg>

Here's how the JVM's interpreter works. HotSpot is the name of the JVM inside the usual JDK builds. When it starts, it builds a small piece of real machine code for every bytecode instruction: one **handler** for `iload_0`, one for `iadd`, and so on, about 200 in all. Running `add` in the interpreter then goes like this:

1. Read the first bytecode, `iload_0`, and jump to its handler.
2. The handler's machine code does the work (pushes `a`), then reads the next bytecode and jumps to *that* instruction's handler.
3. Repeat until `ireturn`.

Think of a **playlist**. The songs (the handlers) are already recorded. The playlist (your bytecode) contains no music at all; it only says which song plays next. Pressing play records nothing new.

If you think in C, here's a toy interpreter. If you don't, read it as "look at the next instruction, do what it says, repeat":

```c
enum { ILOAD_0 = 0x1a, ILOAD_1 = 0x1b, IADD = 0x60, IRETURN = 0xac }; // the real opcode numbers

int run(const unsigned char *code, int *locals) {
    int stack[16], sp = 0;                          // the operand stack; sp is the next free slot
    for (int pc = 0;; pc++) {                       // walk the bytecode, one instruction at a time
        switch (code[pc]) {
        case ILOAD_0: stack[sp++] = locals[0]; break;
        case ILOAD_1: stack[sp++] = locals[1]; break;
        case IADD:    sp--; stack[sp-1] += stack[sp]; break;
        case IRETURN: return stack[sp-1];
        }
    }
}
```

When this toy runs, the CPU runs the machine code of the loop, which `gcc` produced long ago. No machine code for `add` ever appears.

HotSpot's real interpreter is faster than a `switch`, because it jumps straight from handler to handler, but the idea is the same. *(U35 covers the JVM's internals.)*

### The JIT translates hot code

While it interprets, the JVM keeps two counts: how often each method is called, and how many times each loop goes round. When a count passes a threshold, the **JIT (just-in-time) compiler** steps in. It writes brand-new machine code for that method into an area of memory called the **code cache**. From then on, calls jump straight to that code.

How high is the threshold? Roughly hundreds of calls for a quick compile, and thousands for a heavily optimized one. The exact numbers vary.

**Picture a cook.** The first time, you follow the recipe line by line: read a step, do it, read the next. That's the interpreter. After cooking the same dish a thousand times, you've learned one smooth routine and no longer look at the page. That's the JIT's machine code. You wouldn't bother to learn a dish by heart if you cooked it only once.

So the interpreter *acts out*, and the JIT *translates*. The JVM needs both. If the interpreter already produced machine code, the JIT would have nothing left to do.

| | Interpreter | JIT |
| --- | --- | --- |
| What it produces | no code, only results (`add(2, 3)` gives 5) | new machine code |
| When it does its work | on every single call | once, when a method gets hot |
| Strength | starts instantly | fast code, optimized for what actually happens at run time |
| Weakness | slow: for every instruction, it first has to find and jump to the right handler (this cost is called dispatch overhead) | compiling takes time, so it's worth it only for hot code |

**Why not compile everything up front?** There are three reasons:

- **Start-up would be slow.** Most code in a program runs rarely, so compiling all of it would waste time.
- **The JIT compiles *while watching the program run*.** It knows which branches are taken and which values are typical, and it optimizes for exactly that.
- **Bytecode stays portable.** The machine code is made on the machine that runs it, for that exact CPU.

> **Common mistake: "the interpreter converts bytecode into machine code".** It doesn't. It executes bytecode, using handlers that already exist. Only the JIT writes machine code for your methods. It's also easy to mix up `javac` with `gcc`, or to think that the JIT wrote `Hot.class`. Keep these three apart:
>
> - a **C/C++ compiler** built the JVM, long ago;
> - **`javac`** writes `.class` files to **disk**, before the run;
> - the **JIT** writes machine code into **memory** during the run, and that code is gone when the program exits.

---

## 7. Watching the JIT with your own eyes

You don't have to take this on trust. Here's a program that lets you watch the JIT work:

```java
// File: Hot.java
public class Hot {
    static int add(int a, int b) { return a + b; }

    public static void main(String[] args) {
        int n = Integer.parseInt(args[0]);   // how many times to call add
        long total = 0;
        for (int i = 0; i < n; i++) {
            total += add(i, 1);              // use each result, so the JIT can't throw the work away
        }
        System.out.println("total = " + total);
    }
}
```

The option `-XX:+PrintCompilation` makes the JVM print one line each time the JIT compiles a method. The `grep "Hot::"` part keeps only the lines about our own class.

With 10 calls, `add` never gets hot, so nothing is printed:

```
❯ java -XX:+PrintCompilation Hot 10 | grep "Hot::"
```

With a million calls:

```
❯ java -XX:+PrintCompilation Hot 1000000 | grep "Hot::"
20    8       3       Hot::add (4 bytes)
20    9       4       Hot::add (4 bytes)
20    8       3       Hot::add (4 bytes)   made not entrant: not used
21   10 %     3       Hot::main @ 12 (47 bytes)
21   11       3       Hot::main (47 bytes)
22   12 %     4       Hot::main @ 12 (47 bytes)
23   10 %     3       Hot::main @ 12 (47 bytes)   made not entrant: OSR invalidation of lower level
23   12 %     4       Hot::main @ 12 (47 bytes)   made not entrant: uncommon trap
```

Before you read on, look at the lines for `main`. It's called only once, so why was it compiled at all? The `%` is the clue.

**How to read one line,** using `20    8       3       Hot::add (4 bytes)` as the example:

| Part | Meaning |
| --- | --- |
| `20` | milliseconds since the JVM started |
| `8` | the compile's ID number |
| `3` | the tier: 1-3 are the quick compiler, **C1**; 4 is the optimizing compiler, **C2** |
| `Hot::add (4 bytes)` | the method, and the size of its *bytecode*: the four one-byte instructions from Section 3 |
| `%` (on other lines) | **on-stack replacement (OSR)**: the JVM switched a loop that was *already running* over to compiled code partway through. `@ 12` is the bytecode position where the loop starts |
| `made not entrant` | this compiled version is retired: no new calls may enter it |

**What happened in this run, as a story:**

<svg xmlns="http://www.w3.org/2000/svg" width="820" height="330" viewBox="0 0 820 330" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Timeline of java Hot 1000000: add and main's loop move from interpreted to C1 to C2 machine code; main's loop deoptimizes when it ends">
  <rect x="0" y="0" width="820" height="330" rx="14" fill="#fbfaf7" stroke="#d9d6cc"/>
  <text x="24" y="38" font-size="16" font-weight="bold" fill="#1f2933">A run of java Hot 1000000, as a timeline</text>
  <text x="24" y="58" font-size="12" fill="#666">Built from the -XX:+PrintCompilation output above. Illustrative: widths inside each millisecond are not to scale.</text>
  <text x="24" y="123" font-size="14" font-weight="bold" font-family="Menlo, Consolas, monospace" fill="#1f2933">add</text>
  <text x="24" y="203" font-size="14" font-weight="bold" font-family="Menlo, Consolas, monospace" fill="#1f2933">main's</text>
  <text x="24" y="219" font-size="14" font-weight="bold" font-family="Menlo, Consolas, monospace" fill="#1f2933">loop</text>
  <rect x="130" y="100" width="222" height="36" fill="#fde3c5" stroke="#d98a2b"/>
  <text x="241" y="123" font-size="12.5" text-anchor="middle" fill="#1f2933">interpreted (handlers)</text>
  <rect x="352" y="100" width="20" height="36" fill="#bfe6df" stroke="#2a9d8f"/>
  <text x="362" y="92" font-size="11.5" text-anchor="middle" fill="#1d6b62">tier 3 (C1), briefly</text>
  <rect x="372" y="100" width="418" height="36" fill="#2a9d8f" stroke="#1d6b62"/>
  <text x="581" y="123" font-size="12.5" text-anchor="middle" fill="#ffffff">C2 machine code (tier 4): every later call runs here</text>
  <rect x="130" y="180" width="340" height="36" fill="#fde3c5" stroke="#d98a2b"/>
  <text x="300" y="203" font-size="12.5" text-anchor="middle" fill="#1f2933">interpreted: the loop starts running</text>
  <rect x="470" y="180" width="110" height="36" fill="#bfe6df" stroke="#2a9d8f"/>
  <text x="525" y="203" font-size="12" text-anchor="middle" fill="#1f2933">C1 loop (OSR %)</text>
  <rect x="580" y="180" width="110" height="36" fill="#2a9d8f" stroke="#1d6b62"/>
  <text x="635" y="203" font-size="12" text-anchor="middle" fill="#ffffff">C2 loop (OSR %)</text>
  <rect x="690" y="180" width="100" height="36" fill="#fde3c5" stroke="#d98a2b"/>
  <text x="740" y="203" font-size="12" text-anchor="middle" fill="#1f2933">interpreted</text>
  <line x1="690" y1="172" x2="690" y2="224" stroke="#c0392b" stroke-width="3"/>
  <text x="786" y="239" font-size="12" text-anchor="end" fill="#c0392b">23 ms: uncommon trap, the loop ended → deoptimized</text>
  <g stroke="#555" stroke-width="1.4">
    <line x1="130" y1="254" x2="294" y2="254"/>
    <line x1="306" y1="254" x2="790" y2="254"/>
    <line x1="289" y1="262" x2="297" y2="246"/>
    <line x1="301" y1="262" x2="309" y2="246"/>
    <line x1="130" y1="249" x2="130" y2="259"/>
    <line x1="360" y1="249" x2="360" y2="259"/>
    <line x1="470" y1="249" x2="470" y2="259"/>
    <line x1="580" y1="249" x2="580" y2="259"/>
    <line x1="690" y1="249" x2="690" y2="259"/>
  </g>
  <g font-size="12" text-anchor="middle" fill="#333">
    <text x="160" y="274">0 ms: JVM starts</text>
    <text x="360" y="274">20 ms</text>
    <text x="470" y="274">21 ms</text>
    <text x="580" y="274">22 ms</text>
    <text x="690" y="274">23 ms</text>
  </g>
  <g font-size="12.5" fill="#1f2933">
    <rect x="24" y="294" width="16" height="16" fill="#fde3c5" stroke="#d98a2b"/>
    <text x="46" y="307">interpreted (handlers)</text>
    <rect x="224" y="294" width="16" height="16" fill="#bfe6df" stroke="#2a9d8f"/>
    <text x="246" y="307">C1 machine code, tier 3</text>
    <rect x="434" y="294" width="16" height="16" fill="#2a9d8f" stroke="#1d6b62"/>
    <text x="456" y="307">C2 machine code, tier 4</text>
    <rect x="644" y="294" width="4" height="16" fill="#c0392b"/>
    <text x="656" y="307">deoptimization</text>
  </g>
</svg>

1. **Before 20 ms,** `add` ran many times with no machine code of its own. The handlers acted it out.
2. **At 20 ms,** C1 compiled `add` (tier 3). Then C2 compiled an optimized version (tier 4), and the JVM retired the tier-3 version.
3. **At 21-22 ms,** the loop in `main` got hot. `main` itself is called only once, so it could never get hot by being *called*; its loop got hot instead. The JIT switched the running loop over to compiled code: C1 at 21 ms, then C2 at 22 ms (the `%` lines).
4. **At 23 ms,** the JVM threw away the C2 loop code, with the note "uncommon trap". That's **deoptimization**: dropping compiled code and going back to the interpreter.
   - When C2 compiled the loop, the loop had never ended. C2 treated "the loop ends" as too rare to bother compiling.
   - When `i` reached 1,000,000, the loop *did* end. The trap fired, and `main` finished in the interpreter.
   - *(The log doesn't state this last step outright. It's the likely reading; U35 covers it properly.)*

It's a bit like a shop that stops stocking an item nobody has ever asked for. That's sensible, until the day someone asks. Then the shop has to fall back to a slower way: ordering it.

The life of a method, in general:

```mermaid
stateDiagram-v2
  direction LR
  state "tier 0: interpreted (handlers)" as T0
  state "tier 3: C1, quick + profiling" as T3
  state "tier 4: C2, optimized" as T4
  [*] --> T0 : first calls
  T0 --> T3 : called often
  T3 --> T4 : still hot
  T4 --> T0 : an assumption broke (deoptimization)
```

---

## 8. Classes load lazily: the A/B experiment

What happens if you compile two classes, then lose one of them? `A` uses `B`, but only when you pass an argument:

```java
// File: B.java
public class B {
    static String greet() { return "hello from B"; }
}
```

```java
// File: A.java
public class A {
    public static void main(String[] args) {
        System.out.println("A started");
        if (args.length > 0) {                    // B is used only when you pass an argument
            System.out.println(B.greet());
        }
        System.out.println("A finished");
    }
}
```

```
❯ javac A.java B.java
❯ rm B.class                 # "forget" to deploy B
❯ java A
A started
A finished

❯ java A x
A started
Exception in thread "main" java.lang.NoClassDefFoundError: B
	at A.main(A.java:6)
Caused by: java.lang.ClassNotFoundException: B
	at java.base/jdk.internal.loader.BuiltinClassLoader.loadClass(BuiltinClassLoader.java:580)
	at java.base/java.lang.ClassLoader.loadClass(ClassLoader.java:490)
	... 1 more
```

```mermaid
sequenceDiagram
  participant Sh as You (shell)
  participant JVM
  participant CL as Class loader
  Sh->>JVM: java A x
  JVM->>CL: load class A
  CL-->>JVM: A.class found
  JVM->>Sh: prints "A started"
  Note over JVM: line 6 runs: the first use of B
  JVM->>CL: load class B
  CL-->>JVM: ClassNotFoundException: B
  JVM-->>Sh: NoClassDefFoundError: B at A.main(A.java:6)
  Note over Sh,CL: With no argument (java A), line 6 never runs, B is never requested, and the program finishes normally.
```

The second run crashes, as you might expect. The first run surprises many people: they expect it to stop after "A started". But a skipped `if` doesn't end the program. `main` carries on and prints "A finished", and nobody notices that `B` is missing.

**Reading the error.** It has two layers:

- `ClassNotFoundException: B` is the class loader saying, "I searched the classpath and found no `B.class`."
- `NoClassDefFoundError: B` is what the JVM throws at your code: "this class existed when you compiled, but it can't be loaded now."

The **Caused by** line says that the first error is the reason for the second. The stack trace also shows the exact moment: `at A.main(A.java:6)`, the first time the program reached `B.greet()`.

**Compared with C:**

| Setup | When the missing code is discovered |
| --- | --- |
| C, static linking: `gcc main.c` without `b.o` | at **build time**: "undefined reference to `b_func`", and no executable is produced |
| C, dynamic linking: `libb.so` is missing on the server | at **start-up**, before `main` runs: "error while loading shared libraries" |
| Java: `B.class` is missing at run time | at **first use**, which may be weeks after start-up, or never |

**Why Java works this way.** Loading classes on demand, by name, has clear benefits:

- start-up is fast, because the JVM loads only what's used;
- programs can support plug-ins;
- code can be loaded while the program runs.

The price is that missing pieces surface late. It's like packing for a trip: you don't notice that you forgot your umbrella until the first day it rains.

**In production.** Picture a refund handler that runs once a week. It uses a class from a library that nobody packaged with the service.

- The deploy looks fine, and every health check passes.
- A week later, the first refund crashes with `NoClassDefFoundError`.

That's why build tools package every dependency (U06). It's also why your tests should exercise every code path, not only the common one.

---

## 9. Production and Senior notes

**Version mismatch.** CI (the server that builds and tests your code automatically) builds your service with JDK 25, which writes class-file version 69. But the server's Docker image runs Java 21, which accepts versions up to 65. The service dies at start-up with `UnsupportedClassVersionError`. There are two fixes:

- run the same Java version you build with, or
- compile with `javac --release 21`, which makes the compiler reject Java 25-only language features and APIs.

**The cold JVM.** Right after a deploy, every server starts cold. The JVM boots, loads classes and interprets bytecode before the JIT kicks in. So **p99 latency** (the time within which 99% of requests finish) is bad for the first minute. Think of a car engine on a winter morning: it runs, but not at its best until it's warm. Teams handle this in two ways:

- they warm the JVM up before sending it traffic, or
- they hold traffic back until a readiness check passes (U41).

Project Leyden's ahead-of-time cache (JEP 483 in JDK 24, JEPs 514 and 515 in JDK 25) shortens warm-up. It saves class-loading and profiling work from a training run, so later runs don't repeat it.

**What the JIT knows that `javac` doesn't.** The JIT has run-time profiles: records of what the program really did, such as which branches run and which concrete types show up. It uses them in two ways:

- It optimizes aggressively, for example by **inlining** small hot methods (copying their body into the caller, so there's no call left to make).
- It **deoptimizes** when an assumption breaks. That's what the "uncommon trap" line in Section 7 showed.

**Questions interviewers ask:**

- Is Java compiled or interpreted?
- What's the difference between the JDK, the JRE and the JVM?
- Why bytecode, rather than compiling straight to machine code?
- Why is the first request after a deploy slow?
- *(Senior)* What does the JIT know that `javac` doesn't?

The self-test in Section 13 answers them.

---

## 10. Habits from the exercises

These habits matter more than any single fact in this lesson. Each one comes from a real mistake in this lesson's exercises.

### Give each variable a job

`Stats` is a small program that takes numbers from the command line. It prints how many there are, their sum and the largest one. While you write its loop, it's easy to get stuck on one question: should you compare `max` with `v` or with `sum`? To find out, give each variable a job:

| Variable | Its job |
| --- | --- |
| `v` | the current number |
| `sum` | the running total so far |
| `max` | the biggest single number seen so far |

**Faded version.** It compiles, but three steps are missing or wrong. Fix each `TODO`, run it, and compare with the expected output. The program needs numbers on the command line, so run it in a terminal.

```java
// File: Stats.java
public class Stats {
    static int parse(String text) {
        return Integer.parseInt(text);              // throws NumberFormatException for text such as "x"
    }

    public static void main(String[] args) {
        if (args.length == 0) {                     // zero numbers: nothing to measure
            System.out.println("usage: java Stats <number> ...");
            return;
        }
        int count = 0;
        int sum = 0;
        // TODO 1: is 0 the right starting value? Try numbers that are all negative.
        int max = 0;   // replace this line
        for (String a : args) {
            int v = parse(a);
            count++;                                // one more number seen
            // TODO 2: add v to the running total.
            // TODO 3: remember v when it's the biggest number so far.
        }
        System.out.println("count=" + count + " sum=" + sum + " max=" + max);
    }
}
```

Expected output:

```text
$ java Stats
usage: java Stats <number> ...
$ java Stats 7
count=1 sum=7 max=7
$ java Stats 4 9 2
count=3 sum=15 max=9
$ java Stats -5 -1 -8
count=3 sum=-14 max=-1
```

<details>
<summary>Completed example: open it after your own attempt</summary>

```java
// File: Stats.java
public class Stats {
    static int parse(String text) {
        return Integer.parseInt(text);              // throws NumberFormatException for text such as "x"
    }

    public static void main(String[] args) {
        if (args.length == 0) {                     // zero numbers: nothing to measure
            System.out.println("usage: java Stats <number> ...");
            return;
        }
        int count = 0;
        int sum = 0;
        int max = parse(args[0]);                   // start at the first value, never at 0
        for (String a : args) {
            int v = parse(a);
            count++;                                // one more number seen
            sum += v;                               // the running total
            if (v > max) {                          // compare v with max, never with sum
                max = v;
            }
        }
        System.out.println("count=" + count + " sum=" + sum + " max=" + max);
    }
}
```

```text
$ java Stats
usage: java Stats <number> ...
$ java Stats 7
count=1 sum=7 max=7
$ java Stats 4 9 2
count=3 sum=15 max=9
$ java Stats -5 -1 -8
count=3 sum=-14 max=-1
$ java Stats 4 x 2
Exception in thread "main" java.lang.NumberFormatException: For input string: "x"
	at java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67)
	at java.base/java.lang.Integer.parseInt(Integer.java:565)
	at java.base/java.lang.Integer.parseInt(Integer.java:662)
	at Stats.parse(Stats.java:4)
	at Stats.main(Stats.java:16)
```

**Why `v > max` and not `v > sum`?** Compare with the variable whose job you're updating. Tracing the wrong version, `v > sum`, with the input `4 9 2` shows why. `sum += v` runs first, so `sum` already includes `v`. For positive numbers, `v > sum` is then never true, and `max` stays stuck at 4:

| `v` | `sum` after `sum += v` | Is `v > sum`? | `max` |
| --- | --- | --- | --- |
| 4 | 4 | no | 4 |
| 9 | 13 | no | 4 (wrong: it should be 9) |
| 2 | 15 | no | 4 (wrong) |

When an update line confuses you, write a small table like this by hand, one row per pass of the loop.

**Why does `max` start at the first value?** With a starting value of 0, the input `-5 -1 -8` would print `max=0`, a number that isn't even in the input.

**The last run fails on purpose.** "x" isn't a number, so the program crashes. Section 15 shows how to read its stack trace.

</details>

### Choose test inputs that can fail

In `Stats`, `max` must start at the first value, not at 0. Does the input `0 -1 -8` test that?

```
❯ java Stats 0 -1 -8
count=3 sum=-9 max=0
```

No. That input passes *with or without* the bug, so it can't tell them apart. An all-negative input can: `-5 -1 -8` gives `max=-1` when the code is right, and `max=0` when `max` starts at 0.

**A good test input is one where buggy code and correct code give different answers.** A smoke alarm works the same way: you can't test it in a room with no smoke.

### Test 0, 1 and many

`Args` printed `1 arguments`. Testing with 0 and 3 arguments doesn't catch that, because 1 is exactly where English changes. Output that depends on a count very often changes at exactly 1. The fix is an `if`/`else`:

```java
String word;
if (args.length == 1) {        // exactly one: singular
    word = "argument";
} else {                       // 0, 2, 3, ...: plural
    word = "arguments";
}
System.out.println(args.length + " " + word);
```

The test is `== 1`, not `<= 1`, because English says "0 arguments".

There's also a shorter way to write it. The `?:` operator, which works as in C, means "if this is true, use the first value; otherwise use the second": `String word = (args.length == 1) ? "argument" : "arguments";`

Here's a variant. `Words` counts the arguments longer than 3 characters, and prints `no long words`, `1 long word` or `N long words`:

```java
// File: Words.java
public class Words {
    public static void main(String[] args) {
        int count = 0;                                     // long words seen so far

        for (int i = 0; i < args.length; i++) {
            if (args[i].length() > 3) {                    // 4 characters or more
                count += 1;
            }
        }

        if (count == 0) {
            System.out.println("no long words");           // plural for zero
        } else if (count == 1) {
            System.out.println(count + " long word");      // singular only at exactly 1
        } else {
            System.out.println(count + " long words");
        }
    }
}
```

```
$ java Words
no long words
$ java Words a cat
no long words
$ java Words bird
1 long word
$ java Words apple
1 long word
$ java Words apple bat cat animal
2 long words
```

These five runs cover every boundary:

- no arguments;
- `a cat`: arguments, but none of them long;
- `bird`: exactly 4 letters, the shortest word that counts as long, so it tests the boundary of `> 3`;
- `apple`: exactly one long word;
- `apple bat cat animal`: a mix of long and short words.

### Predict, then run, then compare every line

Write your prediction down before you press Enter. A surprise is where the learning is, but only if you notice it.

Small differences are easy to miss. Suppose your prediction for `Words` says `no long words`, and the program prints `no long word`. Would you spot the missing "s"?

### Recompile after every edit

See "Stale bytecode" in Section 4.

---

## 11. Common mistakes, and the fix

| What people often think | What's actually true |
| --- | --- |
| An instance `main` runs only if your own code creates the object | If the chosen `main` isn't static, the launcher creates the object with the no-argument constructor, then calls `main` on it |
| The interpreter converts bytecode into machine code | The interpreter executes bytecode with prebuilt handlers. Only the JIT writes machine code, during the run, for hot methods |
| `javac` is `gcc`, and the JIT wrote `Hot.class` | `javac` writes bytecode to disk before the run; the JIT writes machine code into memory during it; a C/C++ compiler built the JVM |
| Testing 0 and 3 arguments was enough | Test 0, 1 and many: output often changes at exactly 1 |
| `0 -1 -8` tests whether `max` starts correctly | It passes either way. Pick inputs where buggy and correct code give different answers |
| After editing `Args.java`, `java Args` runs the new code | It runs the last `.class` file `javac` wrote. Recompile first |
| My output matched my prediction | Compare every line: `no long word` is not `no long words` |

**Rate your confidence.** Before you check an answer, rate how sure you are from 1 to 5. A "5" on a wrong answer tells you more than the wrong answer alone: it shows you a gap you didn't know about. The distance between confidence and accuracy is the useful signal.

---

## 12. Under the hood, and making Java fast

Two questions often come up next: what does the JVM do inside, step by step, and how do you make Java fast at work?

### The path a class takes inside the JVM

```mermaid
flowchart TD
  F["Hot.class (bytecode)"] --> L["Load<br/>the class loader finds the bytes by name"]
  L --> K["Link<br/>verify → set static fields to defaults → resolve names lazily"]
  K --> I["Initialize<br/>run static initializers, once"]
  I --> X["Execute<br/>tier 0 interpreter → tier 3 C1 → tier 4 C2,<br/>deoptimizing back to tier 0 when needed"]
```

- **Load:** the class loader finds the class's bytes by name on the classpath.
- **Link:** the verifier checks the bytecode, and static fields get default values. The JVM connects names like `B` to real classes lazily, on first use. You saw that in Section 8.
- **Initialize:** static initializers run, once. These are the lines that give static fields their starting values (Lesson 8).
- **Execute:** the method moves through the tiers from Section 7. The garbage collector and the code cache work alongside.

The ~200 handlers belong to HotSpot's **template interpreter**. At start-up, it generates one machine-code template per bytecode, plus a table that maps each opcode (the number that stands for one instruction) to its template. If you're curious, HotSpot's source code has one function per bytecode in its `templateTable` files.

The course covers all of this in **U35** (Playbook 6.4 and 6.5). U35 comes after the OS units, U16-U18, because it makes much more sense once you know how memory and threads work underneath.

### Making Java fast at work

1. **Measure before changing anything.** Slowness is rarely where you'd guess. Profilers, tools that record what a program spends its time on, show where the time actually goes. Flight Recorder is one of them (U37).
2. **Don't trust naive timing loops.** In the `Hot` run, `add` was interpreted, then compiled by C1, then by C2, and `main` was deoptimized, all within a few milliseconds. A simple `System.nanoTime()` loop would average all those phases together and tell you nothing reliable. JMH, the standard Java benchmarking tool, handles warm-up properly (U37).
3. **Write plain, idiomatic code** (code written the way most Java developers write it). The JIT is tuned for it. It inlines small hot methods, so splitting code into small methods costs nothing once the code is hot. Clever tricks aimed at the JIT usually gain less than you'd hope, and they make the code harder to read.
4. **Look for the big wins elsewhere.** In backend work, they usually come from:
   - the right algorithm and data structure (U07-U14);
   - fewer allocations, meaning fewer new objects (U35);
   - fewer database round trips and the right indexes (U22-U25);
   - correctly sized thread and connection pools (U36-U37).

---

## Things to remember

These are the points worth knowing by heart. Each heading below is a question to yourself. Say or write
down what you remember about it, then open it and compare.

A ★ marks what suits a **memory palace**: you picture each item at a spot along a route you know well,
such as the rooms of your home. It works best for lists, numbers, ordered steps and names. The
[index page](/synapse/from-bytes-to-backends/index) has a simple plan for coming back to these lists.

<details>
<summary><strong>Definitions:</strong> JVM, JRE, JDK, bytecode, classpath, JAR, interpreter, JIT compiler, code cache, OSR, deoptimization</summary>

- **JVM:** the native program that runs bytecode on the real CPU.
- **Runtime (JRE):** the JVM plus the standard library. It's enough to run Java, but not to compile it.
- **JDK:** the runtime plus the developer tools, including `javac`.
- **Bytecode:** the instructions of a pretend CPU (a stack machine), stored in `.class` files.
- **Classpath:** the list of folders and JAR files where Java looks for classes. By default, it's the current folder.
- **JAR:** a zip file of `.class` files.
- **Interpreter:** acts out each bytecode instruction with ready-made handlers. It writes no machine code.
- **JIT compiler:** translates hot methods into machine code, in memory, during the run.
- ★ **Code cache:** the memory area that holds the JIT's machine code.
- ★ **On-stack replacement (OSR):** switching a loop that is already running over to compiled code. It's the `%` in the output of `-XX:+PrintCompilation`.
- **Deoptimization:** throwing compiled code away and going back to the interpreter, because an assumption broke.

</details>

<details>
<summary><strong>Who does what, and when:</strong> <code>javac</code>, the JIT, the C/C++ compiler, the order of events, the compiler tiers</summary>

- `javac` writes bytecode to disk, before the run. It never writes machine code.
- The JIT writes machine code to memory, during the run. That code is gone when the program exits.
- A C/C++ compiler built the JVM itself, long before your program existed.
- ★ The order of events: load the class, verify it, interpret it, compile what gets hot.
- ★ The compiler tiers: 1-3 are C1 (quick), and 4 is C2 (optimizing).

</details>

<details>
<summary><strong>Rules:</strong> <code>java Args</code> or <code>java Args.java</code>, which <code>main</code> runs, when classes load, three errors, test inputs</summary>

- `java Args` takes a class name and runs the last compiled `.class` file. `java Args.java` compiles the source afresh every time.
- The launcher prefers `main(String[])` over `main()`. If the chosen `main` isn't static, the launcher creates the object first, with the no-argument constructor.
- Classes load lazily, by name, the first time code needs them.
- ★ `ClassNotFoundException`: a search by name found nothing. `NoClassDefFoundError`: the class was there at compile time, but the JVM can't load it now.
- ★ `UnsupportedClassVersionError`: the class was compiled for a newer Java than the one running it. Fix: run the same version, or compile with `javac --release`.
- Test with 0, 1 and many. Include at least one input where buggy and correct code give different answers.

</details>

<details>
<summary><strong>Numbers and names:</strong> two class-file versions, three ways to run source code</summary>

- ★ Class-file major version 69 is Java 25, and 65 is Java 21.
- ★ Running source code directly: a single file since Java 11 (JEP 330), several files since Java 22 (JEP 458). Compact source files and instance `main` arrived in Java 25 (JEP 512).

</details>

---

## 13. Test yourself

Answer out loud or on paper before you open each answer.

<details>
<summary>1. What does <code>java Two.java</code> print (the class from Section 5), and does the file even compile?</summary>

It compiles: the two `main` methods are overloads, since their parameter lists differ. It prints `static main with args`, because the launcher prefers a `main` with a `String[]` parameter. It never considers the instance `main()`.

</details>

<details>
<summary>2. Is Java compiled or interpreted? Where does the machine code the CPU runs come from?</summary>

Both. `javac` compiles source to bytecode before the run. At run time, there are two sources of machine code:

- For cold code, the interpreter executes the bytecode with the JVM's prebuilt handlers. The CPU runs the JVM's own machine code.
- For hot methods, the JIT writes new machine code during the run, and the CPU runs that directly.

</details>

<details>
<summary>3. Who wrote the machine code the CPU runs on the first call to <code>add</code>? On a call after thousands of calls? And who wrote <code>Hot.class</code>?</summary>

- **The first call** runs the interpreter's handlers, the JVM's own code.
- **A call after thousands of calls** runs the JIT's machine code.
- **`javac`** wrote `Hot.class`.

</details>

<details>
<summary>4. You deploy <code>A.class</code> but forget <code>B.class</code>. When does the program fail? How would C differ?</summary>

It fails the first time the program reaches a line that uses `B`, with `NoClassDefFoundError` (caused by `ClassNotFoundException`). If that line never runs, it never fails.

In C, a missing `b.o` fails at link time, so no executable is built. A missing shared library fails at start-up, before `main` runs.

</details>

<details>
<summary>5. In <code>-XX:+PrintCompilation</code> output, what do <code>%</code>, tier 3, tier 4 and "made not entrant" mean?</summary>

- `%` is on-stack replacement: the JVM switched a loop that was already running to compiled code partway through.
- Tier 3 is C1. It compiles quickly, and it records a profile.
- Tier 4 is C2, the optimizing compiler.
- "Made not entrant" means a compiled version was retired: no new calls may enter it.

</details>

<details>
<summary>6. You edit <code>Args.java</code>, then run <code>java Args</code>. Which code runs? Name two ways to run your new code.</summary>

The old `Args.class` runs, from your last `javac`. To run the new code, do one of these:

- run `javac Args.java`, and then `java Args`;
- use source-file mode, `java Args.java`, which compiles your current source every time.

</details>

<details>
<summary>7. A program prints "N items". Which counts do you test, and why does the code check <code>== 1</code> rather than <code>&lt;= 1</code>?</summary>

Test 0, 1 and many (for example 3), because output that depends on a count often changes at exactly 1. The check is `== 1` because English uses the plural for 0: "0 items".

</details>

<details>
<summary>8. Why does <code>java Greeter.class</code> fail?</summary>

The launcher takes a class name. So it looks for a class literally named `Greeter.class`, and fails with "Could not find or load main class". Use `java Greeter`. Class names are case-sensitive too: `greeter` is not `Greeter`.

</details>

<details>
<summary>9. You compiled with JDK 25, and the server runs Java 21. What happens, and what are two fixes?</summary>

Start-up fails with `UnsupportedClassVersionError`: class-file version 69 is newer than Java 21's maximum of 65. Either run Java 25 on the server, or compile with `javac --release 21`.

</details>

<details>
<summary>10. Why is a Java service slow for the first minute after a deploy?</summary>

The JVM starts cold. It loads classes and interprets bytecode, and only later does the JIT compile the hot code. Until then, requests run slower, so p99 latency is high.

</details>

<details>
<summary>11. (C bridge) What is in <code>args[0]</code>, and how do you set an exit status?</summary>

`args[0]` is the first real argument. Java has no program name there, unlike C's `argv[0]`. `main` returns `void`, so call `System.exit(n)` to set an exit status.

</details>

<details>
<summary>12. Why does an instance <code>main</code> need an object, and who creates it?</summary>

You can call a non-static method only on an object, just as a C function that takes a `struct *self` needs a struct to exist first. The launcher creates the object with the no-argument constructor, then calls `main` on it. `Solo.java` showed this: `constructor ran` printed first.

</details>

---

## 14. Glossary

| Term | Meaning |
| --- | --- |
| bytecode | instructions for the JVM's pretend CPU, stored in `.class` files |
| class-file version | the Java version a `.class` file was compiled for: 69 is Java 25, 65 is Java 21 |
| JVM | the native program that runs bytecode: class loader, verifier, interpreter, JIT, garbage collector |
| JRE | the runtime: the JVM plus the standard library. It runs Java but can't compile it |
| JDK | the runtime plus developer tools such as `javac`, `jshell` and `javap` |
| HotSpot | the JVM in the OpenJDK builds most people use, including Temurin |
| launcher | the `java` command: it starts the JVM and chooses which `main` to call |
| classpath | the folders and JAR files where the class loader looks for classes; by default, the current folder |
| class loader | finds a class's bytes by name and loads them, lazily, on first use |
| verifier | checks bytecode for safety before it runs |
| JAR | a zip file of `.class` files, plus a manifest |
| interpreter | executes bytecode by acting out each instruction; it makes no machine code |
| handler | the prebuilt machine code that performs one bytecode instruction in HotSpot's interpreter |
| JIT compiler | compiles hot methods into machine code during the run |
| C1, C2 | the JIT's quick compiler (tiers 1-3) and its optimizing compiler (tier 4) |
| code cache | the memory area where the JIT keeps the machine code it writes |
| OSR (on-stack replacement) | switching a loop that is already running over to compiled code; `%` in `PrintCompilation` |
| deoptimization | throwing away compiled code when one of its assumptions breaks, and falling back to the interpreter |
| uncommon trap | the check in compiled code that triggers deoptimization when the "rare" case happens |
| made not entrant | a compiled version that's been retired: no new calls may enter it |
| inlining | copying a small method's body into its caller, so the call costs nothing |
| source-file mode | `java File.java`: compile in memory and run, without writing a `.class` file |
| compact source file | a Java 25 file with no class declaration; the compiler wraps it in a class for you |
| overload | methods with the same name but different parameter lists |
| REPL | read-eval-print loop, such as `jshell` |
| LTS | long-term support release. Java 25 is the current one |

---

## 15. What's next

**Next: Lesson 2,** IntelliJ, the debugger and reading stack traces. Here's a stack trace to practise on. It comes from giving `Stats` something that isn't a number, `java Stats 4 x 2`:

```
Exception in thread "main" java.lang.NumberFormatException: For input string: "x"
	at java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67)
	at java.base/java.lang.Integer.parseInt(Integer.java:565)
	at java.base/java.lang.Integer.parseInt(Integer.java:662)
	at Stats.parse(Stats.java:4)
	at Stats.main(Stats.java:16)
```

As a preview, read it from the bottom up to see who called whom:

- `main` (line 16) called `parse` (line 4);
- `parse` called `Integer.parseInt`;
- `Integer.parseInt` threw the exception, because "x" isn't a number.

**References**

- Course modules: Playbook 6.1, Topic 1, and Roadmap Module 1, "Setup and tooling"
- Dev.java: [Your First Steps in Java](https://dev.java/learn/first-steps/) and [Language Basics](https://dev.java/learn/language/constructs/)
- [JEP 512: Compact Source Files and Instance Main Methods](https://openjdk.org/jeps/512)
- [JEP 330: Launch Single-File Source-Code Programs](https://openjdk.org/jeps/330) and [JEP 458: Launch Multi-File Source-Code Programs](https://openjdk.org/jeps/458)
