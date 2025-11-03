# Complex Markdown Example

This is a more complex markdown file to test advanced features of the CS Markdown Viewer.

## Table of Contents

1. [Introduction](#introduction)
2. [API Reference](#api-reference)
3. [Configuration](#configuration)
4. [Examples](#examples)
5. [Troubleshooting](#troubleshooting)

## Introduction

The CS Markdown Viewer provides comprehensive support for viewing markdown documentation in terminal environments.

### Key Benefits

- **Terminal-based**: Works in any terminal environment
- **Syntax highlighting**: Color-coded markdown elements
- **Navigation**: Easy scrolling and searching
- **Cross-platform**: Works on Linux, Unix, and Windows

## API Reference

### Core Functions

#### MDVIEWER_Init()

Initialize the markdown viewer system.

```c
bool MDVIEWER_Init(void);
```

**Returns**: `TRUE` if successful, `FALSE` otherwise.

#### MDVIEWER_ParseFile()

Parse a markdown file into internal structure.

```c
bool MDVIEWER_ParseFile(const char *filename, 
                           MDVIEWER_Document_t *document);
```

**Parameters**:
- `filename`: Path to markdown file
- `document`: Pointer to document structure

**Returns**: `TRUE` if successful, `FALSE` otherwise.

### Data Structures

#### MDVIEWER_Config_t

Configuration structure for the markdown viewer.

```c
typedef struct {
    bool verbose;
    int debug_level;
    int terminal_width;
    bool color_mode;
    char *search_term;
    char *jump_section;
    char *input_file;
} MDVIEWER_Config_t;
```

## Configuration

### Command Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `-h` | Show help message | - |
| `-v` | Verbose output | `FALSE` |
| `-d <level>` | Debug level (0-3) | `0` |
| `-s <search>` | Search for text | `NULL` |
| `-j <section>` | Jump to section | `NULL` |
| `-w <width>` | Terminal width | Auto-detect |
| `-c` | Enable color mode | `TRUE` |
| `-n` | Disable color mode | `FALSE` |

### Environment Variables

- `COLUMNS`: Terminal width
- `LINES`: Terminal height
- `TERM`: Terminal type

## Examples

### Basic Usage

```bash
# View a markdown file
mdviewer README.md

# Search for specific text
mdviewer -s "API" documentation.md

# Jump to specific section
mdviewer -j "Configuration" guide.md
```

### Advanced Usage

```bash
# Verbose output with debug level 2
mdviewer -v -d 2 -c README.md

# Force no color mode
mdviewer -n -w 120 documentation.md

# Search and jump in one command
mdviewer -s "error" -j "Troubleshooting" guide.md
```

### Integration Examples

```bash
# Use with find to view multiple files
find . -name "*.md" -exec mdviewer {} \;

# Pipe content to viewer
cat README.md | mdviewer

# Use in scripts
if mdviewer -s "TODO" README.md; then
    echo "Found TODO items"
fi
```

## Troubleshooting

### Common Issues

#### Terminal Not Supported

**Problem**: Terminal doesn't support ncurses or colors.

**Solution**: 
- Use `-n` option to disable color mode
- Ensure terminal supports ANSI escape sequences
- Try different terminal emulator

#### File Not Found

**Problem**: Error message "File not found".

**Solution**:
- Check file path is correct
- Ensure file exists and is readable
- Use absolute path if relative path fails

#### Performance Issues

**Problem**: Slow loading or display of large files.

**Solution**:
- Use search functionality to navigate quickly
- Disable color mode with `-n`
- Ensure sufficient terminal width

### Error Codes

| Code | Description | Solution |
|------|-------------|----------|
| `MDVIEWER_NOMEM` | Memory allocation failed | Check available memory |
| `MDVIEWER_FILE_NOT_FOUND` | Input file not found | Verify file path |
| `MDVIEWER_PARSE_ERROR` | Markdown parsing failed | Check file format |
| `MDVIEWER_TERMINAL_ERROR` | Terminal initialization failed | Check terminal support |

### Debug Information

Enable debug output to troubleshoot issues:

```bash
# Debug level 1: Basic information
mdviewer -d 1 README.md

# Debug level 2: Detailed information
mdviewer -d 2 README.md

# Debug level 3: Maximum verbosity
mdviewer -d 3 README.md
```

## Performance Tips

### Optimization

- **Large Files**: Use search and jump features for navigation
- **Remote Connections**: Consider file size for network transfers
- **Terminal Size**: Larger terminals provide better performance
- **Color Mode**: Disable colors on slow connections

### Best Practices

- **File Organization**: Keep markdown files well-structured
- **Section Headers**: Use clear section headers for easy navigation
- **Search Terms**: Use specific search terms for better results
- **Terminal Size**: Use appropriate terminal width for content

## Advanced Features

### Custom Configuration

Create a configuration file for persistent settings:

```bash
# Set environment variables
export MDVIEWER_COLOR_MODE=1
export MDVIEWER_TERMINAL_WIDTH=120

# Use in commands
mdviewer README.md
```

### Integration with Other Tools

#### Git Integration

```bash
# View markdown files in git repository
git ls-files "*.md" | xargs mdviewer

# View specific file from git history
git show HEAD:README.md | mdviewer
```

#### Makefile Integration

```makefile
# Add to Makefile
view-docs:
	mdviewer -c documentation.md

view-readme:
	mdviewer -j "Installation" README.md
```

## Conclusion

The CS Markdown Viewer provides a comprehensive solution for viewing markdown documentation in terminal environments. With its rich feature set and integration capabilities, it significantly improves the developer experience when working with documentation.

---

*For more information, see the [CS Markdown Viewer Documentation](mdviewer.md).*
