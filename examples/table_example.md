# Table Example

This markdown file demonstrates table support in the CS Markdown Viewer.

## Basic Table

| Column 1 | Column 2 | Column 3 |
|----------|----------|----------|
| Row 1, Col 1 | Row 1, Col 2 | Row 1, Col 3 |
| Row 2, Col 1 | Row 2, Col 2 | Row 2, Col 3 |
| Row 3, Col 1 | Row 3, Col 2 | Row 3, Col 3 |

## Table with Alignment

| Left Aligned | Center Aligned | Right Aligned |
|:-------------|:--------------:|--------------:|
| Left | Center | Right |
| Text | Text | Text |
| Content | Content | Content |

## Table with Long Content

| Function | Description | Parameters | Returns |
|----------|-------------|------------|---------|
| `MDVIEWER_Init()` | Initialize the markdown viewer system | None | `bool` - TRUE if successful |
| `MDVIEWER_ParseFile()` | Parse a markdown file into internal structure | `filename`, `document` | `bool` - TRUE if successful |
| `MDVIEWER_DisplayDocument()` | Display the parsed document in terminal | `document`, `config` | `bool` - TRUE if successful |

## Table with Code

| Language | Example | Description |
|----------|---------|-------------|
| C | `#include <stdio.h>` | Standard I/O header |
| Python | `import sys` | System module import |
| Shell | `#!/bin/bash` | Bash script shebang |

## Table with Links

| Tool | Description | Link |
|------|-------------|------|
| mdviewer | Markdown viewer | [Documentation](mdviewer.md) |
| cst_ccv | Character conversion | [Source](cst_ccv.c) |
| cst_upw | User/password utility | [Source](cst_upw.c) |

## Table with Mixed Content

| Type | Example | Notes |
|------|---------|-------|
| **Bold** | `**text**` | Strong emphasis |
| *Italic* | `*text*` | Emphasis |
| `Code` | `` `code` `` | Inline code |
| [Link](example.com) | `[text](url)` | Hyperlink |

## Complex Table

| Feature | Status | Priority | Notes |
|---------|--------|----------|-------|
| Headers | ✅ Complete | High | All levels (H1-H6) supported |
| Lists | ✅ Complete | High | Ordered and unordered |
| Code Blocks | ✅ Complete | High | Syntax highlighting |
| Tables | 🔄 Partial | Medium | Basic support only |
| Links | ✅ Complete | Medium | Text and URL display |
| Images | ❌ Not Supported | Low | Future enhancement |
| Math | ❌ Not Supported | Low | Future enhancement |

## Table with Special Characters

| Symbol | Name | Usage |
|--------|------|-------|
| `#` | Hash | Headers |
| `*` | Asterisk | Lists, emphasis |
| `-` | Dash | Lists, horizontal rule |
| `_` | Underscore | Emphasis |
| `` ` `` | Backtick | Code |
| `>` | Greater than | Blockquotes |
| `|` | Pipe | Tables |

## Conclusion

This example demonstrates the table support capabilities of the CS Markdown Viewer. While basic table functionality is provided, more advanced table features may be added in future versions.
