# Kitchen Sink Markdown

A comprehensive example file to exercise the viewer.

## 1. Headers

# H1 Header
## H2 Header
### H3 Header
#### H4 Header
##### H5 Header
###### H6 Header

Setext headers (H1/H2 style):
Title Level 1
=================
Subtitle Level 2
-----------------

## 2. Emphasis, Inline Code, and Links

- Normal text with a URL: https://example.com and www.example.org/test?x=1
- Bold: **bold text** and __also bold__
- Italic: *italic text* and _also italic_
- Combined: ***bold italic*** and __*bold italic*__
- Escaped characters: \*not italic\* and \_not italic\_
- Inline code: `const x = 42;`
- Link-ish patterns: (https://in-parentheses.example) end.

## 3. Lists

### Unordered
- Item A
- Item B
  - Subitem B.1
  - Subitem B.2 with `inline code` and **bold**
- Item C

### Ordered
1. First
2. Second
   1. Second.A
   2. Second.B with _italic_
3. Third

### Task Lists
- [ ] Incomplete task
- [x] Completed task
- [ ] Mixed formatting with **bold** and a URL https://gnu.org
- [X] Uppercase X should count as done
  - [ ] Nested todo 1
  - [x] Nested todo 2 with `code`

## 4. Blockquotes

> A simple quote
> with two lines.
>
> - A list item inside a quote
> - Another item with **bold** and *italic*

## 5. Horizontal Rules

---

***

___

## 6. Code Blocks

```python
# Python example
import sys
print(sys.version)
```

```bash
#!/usr/bin/env bash
echo "Hello, world!"
```

```
Fenceless code
with no language
```

## 7. Tables

### Basic
| Name | Age | City |
|------|-----|------|
| Alice | 30 | London |
| Bob | 25 | Paris |
| Charlie | 40 | New York |

### Alignment
| Left | Center | Right |
|:-----|:------:|------:|
| L1 | C1 | 100 |
| L2 **bold** | C2 *ital* | 200 |
| A very very long left cell that should be truncated | Center text | 300 |

### Mixed Content
| Feature | Description | Link |
|---------|-------------|------|
| Tasklist | Support for `[ ]` and `[x]` | https://example.com/tasks |
| Inline | `code` inside a cell | www.links.test/path |
| Emphasis | **bold** and *italic* | https://example.org |

## 8. Long Paragraph for Wrapping

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, `inline code here` enim est eleifend mi, non fermentum diam nisl sit amet erat.

## 9. Links and Images (images as text)

- Markdown link text: [Example](https://example.com)
- Image syntax (as text): ![Alt text](images/does-not-exist.png "Title")
- Angle autolink: <https://angle.example/path>

## 10. Nested Elements Sample

- Outer list
  > Quote inside list
  > with a URL https://quoted.example
  - Sublist after quote with **bold** item

## 11. Edge Cases

- Stars in math-like text: 3 * 5 = 15 (should not italicize)
- Underscores in identifiers: some_variable_name and __dunder__
- Asterisks around punctuation: *word*, **word**.

## 12. Complex Table

| API | Description | Parameters | Returns |
|-----|-------------|------------|---------|
| `fn(a, b)` | A function that does a lot of things including wrapping in narrow terminals | `a: int`, `b: str` | `bool` |
| `upload(file)` | Upload a file; supports URLs like https://upload.example | `file: path` | `URL` |

## 13. Unsupported/Extended (for resilience)

- Footnotes: Here is a footnote reference.[^1]
- Definition list style:
Term
: Definition paragraph

[^1]: This is a footnote text that may not render specially.

## 14. The End

Thanks for testing mdviewer!

