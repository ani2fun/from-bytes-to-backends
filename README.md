# From Bytes to Backends

The **From Bytes to Backends** book for [Synapse](https://synapse.kakde.eu): reference notes from a
47-unit learning path, from a first Java program to Staff-level backend engineering. This repository
*is* the book, and Synapse mounts it at `/synapse/from-bytes-to-backends`.

## How this repo is read

- **`book.json` is the book's identity.** Treat `slug` as permanent once published: every URL embeds it.
- **One folder per unit, one `.md` file per lesson.** `01-java-from-zero/U01-L01-how-java-runs.md`
  becomes `/synapse/from-bytes-to-backends/java-from-zero/u01-l01-how-java-runs`.
- **The appendix is the one folder that isn't a unit.** `99-appendix/` holds reference pages, such as
  the roadmap of all 47 units. The `99-` keeps it last.
- **Images sit beside their lesson,** in the unit's `_assets/Uxx-Lyy/`, and are linked relatively:
  `![alt](_assets/U01-L08/copy-out.png)`.
- Names starting with `_` or `.` never render, and neither does this README.
- Every lesson needs `title` and `summary` in its frontmatter.

## Adding a lesson

```bash
python3 _tooling/import_lesson.py U01-L09 --summary "One line for the catalog card."
```

```bash
python3 _tooling/prove.py --mark
```

The first command copies the finished lesson and its images from `java-labs`. Before the second, add
the practice blocks by hand:

- **Worked example:** a faded version first, with `// TODO n:` gaps and stubs that end in
  `// replace this line`, then the expected output, then the completed program and its explanation
  inside `<details>`.
- **Exercise:** an answer key inside `<details>`. If the answer is code, it is a complete program with
  its output.

U01-L08 is the model for both. The second command adds a Run button to each Java program whose real
output matches the page, and to each faded program that matches its completed version. Without `--mark`, it checks the
programs that already have one. It needs JDK 25.
