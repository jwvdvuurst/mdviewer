# Markdown Viewer (mdviewer)

## Overview

The Markdown Viewer (`mdviewer`) is a terminal-based markdown viewer tool designed for the CS (Cataloging System) codebase. It provides a user-friendly interface for viewing markdown documentation files in text-based terminal environments, particularly optimized for PuTTY connections to Linux servers.

## Purpose

This tool addresses the need for viewing extensive markdown documentation in the CS codebase when working in terminal environments. It provides:

- Syntax highlighting for markdown elements
- Proper text formatting and layout
- Navigation capabilities (scroll, search, jump to sections)
- Support for tables, code blocks, and other markdown features
- Integration with the existing CS documentation ecosystem

## Key Features

### Markdown Support
- **Headers**: All levels (H1-H6) with proper formatting
- **Lists**: Both ordered and unordered lists with indentation
- **Code Blocks**: Syntax highlighting for code sections
- **Inline Code**: Highlighted inline code snippets
- **Tables**: Basic table support with alignment
- **Links**: Display of link text and destinations
- **Bold/Italic**: Text formatting support
- **Blockquotes**: Proper indentation and formatting
- **Horizontal Rules**: Visual separators

### Terminal Interface
- **ncurses-based**: Full terminal interface with proper screen management
- **Color Support**: Syntax highlighting when terminal supports colors
- **Terminal Resizing**: Graceful handling of terminal size changes
- **UTF-8 Support**: Proper handling of international characters
- **Cross-platform**: Works on Linux, Unix, and Windows (with PuTTY)

### Navigation Features
- **Scroll Navigation**: Up/down arrow keys or j/k for vim-style navigation
- **Page Navigation**: Page Up/Down for quick scrolling
- **Jump Navigation**: Go to beginning (g) or end (G) of document
- **Search Functionality**: Find text with highlighting
- **Section Jumping**: Jump to specific sections by name
- **Status Bar**: Display current position and document information

## Usage

### Command Line Interface

```bash
mdviewer [options] [markdown_file]
```

### Options

| Option | Description |
|--------|-------------|
| `-h` | Show help message |
| `-v` | Verbose output |
| `-d <level>` | Debug level (0-3) |
| `-s <search>` | Search for text in document |
| `-j <section>` | Jump to specific section |
| `-w <width>` | Set terminal width |
| `-c` | Enable color mode |
| `-n` | Disable color mode |

### Navigation Keys

| Key | Action |
|-----|--------|
| `j` or `↓` | Move down one line |
| `k` or `↑` | Move up one line |
| `Page Up` | Page up |
| `Page Down` | Page down |
| `g` | Go to beginning of document |
| `G` | Go to end of document |
| `/` | Enter search mode |
| `n` | Find next search result |
| `N` | Find previous search result |
| `q` or `ESC` | Quit viewer |

### Examples

```bash
# View a markdown file
mdviewer README.md

# Search for specific text
mdviewer -s "API Reference" documentation.md

# Jump to specific section
mdviewer -j "Installation" guide.md

# Verbose output with debug level 2
mdviewer -v -d 2 documentation.md

# Force color mode
mdviewer -c README.md

# Disable color mode
mdviewer -n README.md

# Set custom terminal width
mdviewer -w 120 README.md
```

## Configuration

### Environment Variables

The tool respects the following environment variables:

- `COLUMNS`: Terminal width (if not specified with `-w`)
- `LINES`: Terminal height
- `TERM`: Terminal type for ncurses compatibility

### Default Settings

- **Color Mode**: Enabled by default if terminal supports colors
- **Terminal Width**: Auto-detected from terminal or 80 columns
- **Debug Level**: 0 (no debug output)
- **Verbose Mode**: Disabled by default

## Dependencies

### Required Libraries

- **PICA Libraries**: Core PICA functionality (`pica.h`, `picamisc.h`)
- **CS Libraries**: CS system integration (`cs.h`)
- **ENV Library**: Environment management (`env.h`)
- **ER Library**: Error handling (`er.h`)
- **PU Library**: Utility functions (`pu.h`)
- **ncurses**: Terminal interface and screen management

### System Requirements

- **Operating System**: Linux, Unix, or Windows (with PuTTY)
- **Terminal**: ANSI-compatible terminal with ncurses support
- **Memory**: Minimal memory requirements for document parsing
- **Storage**: No additional storage requirements beyond the binary

## Examples

### Basic Usage

```bash
# View a simple markdown file
mdviewer examples/simple.md
```

### Advanced Usage

```bash
# View documentation with search and jump
mdviewer -s "configuration" -j "API" lib/cs/cs.md
```

### Integration with Other Tools

```bash
# Pipe markdown content to viewer
cat README.md | mdviewer

# Use with find to view multiple files
find . -name "*.md" -exec mdviewer {} \;
```

## Limitations

### Markdown Features

- **Complex Tables**: Basic table support only
- **Images**: Not displayed (shows alt text only)
- **HTML**: Not rendered (shows as plain text)
- **Math**: LaTeX math not supported
- **Footnotes**: Basic support only

### Terminal Limitations

- **Color Support**: Depends on terminal capabilities
- **Unicode**: Limited support for complex Unicode characters
- **Terminal Size**: Minimum width of 40 characters required
- **Performance**: Large files (>10MB) may be slow to load

### Platform Limitations

- **Windows**: Requires PuTTY or similar terminal emulator
- **Legacy Terminals**: May not work with very old terminal types
- **Remote Connections**: Performance may be affected by network latency

## Error Handling

The tool provides comprehensive error handling:

### Error Types

- `MDVIEWER_NOERROR`: No error
- `MDVIEWER_NOMEM`: Memory allocation failure
- `MDVIEWER_FILE_NOT_FOUND`: Input file not found
- `MDVIEWER_PARSE_ERROR`: Markdown parsing error
- `MDVIEWER_TERMINAL_ERROR`: Terminal initialization error
- `MDVIEWER_INVALID_ARGUMENT`: Invalid function argument

### Error Reporting

- **Console Output**: Error messages displayed to stderr
- **ER Library Integration**: Errors logged using CS error handling
- **Graceful Degradation**: Tool continues operation when possible
- **Exit Codes**: Proper exit codes for script integration

## Performance Considerations

### Optimization Features

- **Efficient Parsing**: Stream-based parsing for large files
- **Memory Management**: Minimal memory footprint
- **Lazy Rendering**: Only render visible content
- **Caching**: Element caching for repeated operations

### Performance Tips

- **Large Files**: Use search/jump features for navigation
- **Remote Connections**: Consider file size for network transfers
- **Terminal Size**: Larger terminals provide better performance
- **Color Mode**: Disable colors on slow connections

## Security Considerations

### Input Validation

- **File Paths**: Validated to prevent directory traversal
- **Search Terms**: Sanitized to prevent injection attacks
- **Memory Bounds**: Buffer overflow protection
- **File Access**: Proper file permission checking

### Safe Operation

- **Read-Only**: Tool only reads files, never modifies
- **No Network Access**: No external network connections
- **Local Processing**: All processing done locally
- **Error Isolation**: Errors don't affect system stability

## Integration with Existing Tools

### CS Tools Integration

- **Consistent Interface**: Follows CS tools command-line patterns
- **Error Handling**: Uses established CS error handling
- **Configuration**: Integrates with CS configuration management
- **Documentation**: Follows CS documentation standards

### Documentation Ecosystem

- **Markdown Support**: Works with existing markdown documentation
- **Format Compatibility**: Supports standard markdown features
- **Tool Integration**: Can be used with other CS tools
- **Workflow Integration**: Fits into existing development workflows

## Development Guidelines

### Code Style

- **Coding Standards**: Follows established CS codebase conventions
- **Function Naming**: Uses `MDVIEWER_` prefix for public functions
- **Error Handling**: Comprehensive error checking and reporting
- **Documentation**: Extensive inline documentation

### Testing

- **Unit Tests**: Test individual functions and components
- **Integration Tests**: Test with various markdown files
- **Terminal Tests**: Test on different terminal types
- **Performance Tests**: Test with large files and slow connections

### Maintenance

- **Code Reviews**: Follow CS code review processes
- **Version Control**: Use established version control practices
- **Documentation Updates**: Keep documentation current
- **Bug Tracking**: Use CS bug tracking system

## History and Changes

### Version 1.0 (2025-09-13)

**Initial Release**
- Basic markdown parsing and display
- Terminal interface with ncurses
- Navigation and search functionality
- Color support and syntax highlighting
- Integration with CS libraries and error handling
- Comprehensive documentation and examples

**Features Implemented**
- Headers (H1-H6) with proper formatting
- Lists (ordered and unordered) with indentation
- Code blocks and inline code highlighting
- Basic table support
- Link display
- Bold/italic text formatting
- Blockquotes with proper indentation
- Horizontal rules
- Search functionality with highlighting
- Section jumping
- Status bar with position information
- Keyboard navigation (vim-style and standard)
- Color mode support
- Terminal size auto-detection
- Error handling and reporting
- Command-line option processing
- Help system

**Technical Implementation**
- C implementation following CS codebase conventions
- ncurses-based terminal interface
- PICA, CS, ENV, ER, and PU library integration
- Memory management with proper cleanup
- Cross-platform compatibility
- UTF-8 support
- Performance optimization for large files

## Future Enhancements

### Planned Features

- **Enhanced Table Support**: Better table rendering and alignment
- **Image Support**: Display images in supported terminals
- **Math Support**: Basic LaTeX math rendering
- **Plugin System**: Extensible markdown processing
- **Bookmarks**: Save and restore viewing positions
- **Export**: Export to other formats (HTML, PDF)

### Performance Improvements

- **Incremental Loading**: Load large files incrementally
- **Caching**: Cache parsed elements for faster navigation
- **Compression**: Support for compressed markdown files
- **Parallel Processing**: Multi-threaded parsing for large files

### Integration Enhancements

- **IDE Integration**: Integration with development environments
- **Web Interface**: Web-based markdown viewer
- **API Support**: Programmatic interface for other tools
- **Configuration Files**: Persistent configuration support

This tool significantly improves the developer experience when working with the extensive markdown documentation in the CS codebase, particularly for users working in terminal environments via PuTTY or similar tools.
