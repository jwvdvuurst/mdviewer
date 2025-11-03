# CS Markdown Viewer Tool Development Prompt

## Project Overview

Create a terminal-based markdown viewer tool for the CS (Cataloging System) codebase that allows users to view markdown documentation files in a text-based terminal environment, particularly optimized for PuTTY connections to Linux servers.

## Tool Specifications

### Tool Name and Location
- **Tool Name**: `mdviewer` (CS Tools Markdown Viewer)
- **Location**: `src/cs/tools/mdviewer/`
- **Binary Name**: `mdviewer`

### Purpose
The tool should provide a user-friendly terminal interface for viewing markdown documentation files with:
- Syntax highlighting for markdown elements
- Proper text formatting and layout
- Navigation capabilities (scroll, search, jump to sections)
- Support for tables, code blocks, and other markdown features
- Integration with the existing CS documentation ecosystem

## Technical Requirements

### Core Libraries to Use
Based on the existing codebase patterns, use these libraries:

#### Required Libraries
- **PICA Libraries**: Core PICA functionality (`pica.h`, `picamisc.h`)
- **CS Libraries**: CS system integration (`cs.h`)
- **ENV Library**: Environment management (`env.h`)
- **ER Library**: Error handling (`er.h`)
- **PU Library**: Utility functions (`pu.h`)

#### Terminal Interface
- **ncurses**: For terminal interface and screen management
- **Standard C Libraries**: `stdio.h`, `stdlib.h`, `string.h`, `ctype.h`

### Naming Conventions
Follow the established codebase conventions:

#### File Naming
- Main source file: `mdviewer.c`
- Header file: `mdviewer.h` (if needed)
- Build file: `module.mk`
- Documentation: `mdviewer.md`

#### Function Naming
- Use `MDVIEWER_` prefix for public functions
- Use `mdviewer_` prefix for private functions
- Follow the pattern: `MDVIEWER_FunctionName()`

#### Variable Naming
- Use descriptive names with appropriate prefixes
- Global variables: `g_` prefix (e.g., `g_verbose`)
- Static variables: `s_` prefix (e.g., `s_current_file`)

### Command Line Interface
Follow the established pattern from other CS tools:

```bash
mdviewer [options] [markdown_file]
```

#### Required Options
- `-h`: Display help screen
- `-v`: Verbose output
- `-d <level>`: Debug level (0-3)

#### Optional Features
- `-s <search>`: Search for text in the document
- `-j <section>`: Jump to specific section
- `-w <width>`: Set terminal width (auto-detect if not specified)
- `-c`: Color mode (if terminal supports it)
- `-n`: No color mode (force monochrome)

### Usage Examples
```bash
# View a markdown file
mdviewer lib/cs/cs.md

# Search for specific text
mdviewer -s "API Reference" lib/cs/cs.md

# Jump to specific section
mdviewer -j "Usage Examples" lib/cs/cs.md

# Verbose output with debug level 2
mdviewer -v -d 2 lib/cs/cs.md
```

## Implementation Requirements

### Core Functionality

#### 1. Markdown Parsing
- Parse basic markdown syntax (headers, lists, code blocks, tables)
- Handle UTF-8 encoding properly
- Support for common markdown extensions used in the documentation

#### 2. Terminal Interface
- Use ncurses for screen management
- Handle terminal resizing gracefully
- Support for different terminal types and sizes
- Proper handling of special characters and escape sequences

#### 3. Navigation Features
- Scroll up/down through the document
- Jump to specific sections (table of contents)
- Search functionality with highlighting
- Page up/down navigation
- Go to beginning/end of document

#### 4. Display Features
- Syntax highlighting for code blocks
- Proper formatting for tables
- Indentation for nested lists
- Bold/italic text rendering (if terminal supports it)
- Proper line wrapping and text flow

### Error Handling
Follow the established error handling patterns:

```c
// Use ER library for error handling
#include <er.h>

// Define error types
ERROR_TYPE(MDVIEWER_Errno_t);
ERROR_DECLARE(MDVIEWER_NOERROR);
ERROR_DECLARE(MDVIEWER_NOMEM);
ERROR_DECLARE(MDVIEWER_FILE_NOT_FOUND);
ERROR_DECLARE(MDVIEWER_PARSE_ERROR);
// ... more error codes

extern MDVIEWER_Errno_t MDVIEWER_errno;
```

### Configuration
Support configuration through environment variables and command-line options:

```c
// Configuration structure
typedef struct {
    bool verbose;
    int debug_level;
    int terminal_width;
    bool color_mode;
    char *search_term;
    char *jump_section;
} MDVIEWER_Config_t;
```

### Memory Management
Use the established memory management patterns:

```c
// Use PICA memory management
#include <pica.h>

// Use CS library for string management
#include <cs.h>

// Example of proper memory management
CSBuf_p buffer = CSCreate(1024);
if (buffer == NULL) {
    MDVIEWER_errno = MDVIEWER_NOMEM;
    return NULL;
}
// ... use buffer
CSDestroy(buffer);
```

## File Structure

Create the following file structure:

```
src/cs/tools/mdviewer/
├── mdviewer.c          # Main source file
├── mdviewer.h          # Header file (if needed)
├── module.mk               # Build configuration
├── mdviewer.md         # Documentation
└── examples/               # Example markdown files for testing
    ├── simple.md
    ├── complex.md
    └── table_example.md
```

## Build Configuration

Create a `module.mk` file following the established pattern:

```makefile
# CS Tools Markdown Viewer
# Copyright (c) 2024 by OCLC

TARGET = mdviewer
SOURCES = mdviewer.c
HEADERS = mdviewer.h

# Dependencies
LIBS = -lpica -lcs -lenv -ler -lpu -lncurses

# Include standard build rules
include $(PICA_ROOT)/build/rules.mk
```

## Testing Requirements

### Test Cases
1. **Basic Functionality**
   - View simple markdown files
   - Navigate through documents
   - Handle different terminal sizes

2. **Markdown Features**
   - Headers (H1-H6)
   - Lists (ordered and unordered)
   - Code blocks with syntax highlighting
   - Tables with proper alignment
   - Links and references

3. **Navigation**
   - Search functionality
   - Jump to sections
   - Scroll navigation
   - Keyboard shortcuts

4. **Error Handling**
   - File not found
   - Invalid markdown syntax
   - Terminal compatibility issues
   - Memory allocation failures

### Test Files
Create example markdown files to test various features:
- Simple document with basic formatting
- Complex document with tables and code blocks
- Document with special characters and UTF-8
- Large document for performance testing

## Documentation Requirements

### Code Documentation
- Follow the established comment style
- Include function headers with purpose, parameters, and return values
- Document complex algorithms and data structures
- Include usage examples in comments

### User Documentation
Create comprehensive documentation in `mdviewer.md` following the established format:

```markdown
# CS Markdown Viewer (mdviewer)

## Overview
[Description of the tool]

## Purpose
[What the tool does and why it exists]

## Key Features
[Main features and capabilities]

## Usage
[Command-line options and examples]

## Configuration
[Configuration options and settings]

## Dependencies
[Required libraries and external dependencies]

## Examples
[Practical usage examples]

## Limitations
[Known limitations and constraints]

## History and Changes
[Version history and notable changes]
```

## Performance Considerations

### Optimization
- Efficient parsing of large markdown files
- Minimal memory usage for terminal display
- Fast search and navigation
- Responsive user interface

### Terminal Compatibility
- Support for various terminal types
- Graceful degradation for limited terminals
- Proper handling of terminal capabilities
- Support for different character encodings

## Security Considerations

### Input Validation
- Validate markdown file paths
- Sanitize user input for search terms
- Handle malicious markdown content safely
- Prevent buffer overflows and memory issues

### File Access
- Proper file permission checking
- Safe file path handling
- Avoid directory traversal attacks
- Handle symbolic links appropriately

## Integration with Existing Tools

### CS Tools Integration
- Follow established CS tools patterns
- Use common CS libraries and utilities
- Integrate with CS error handling
- Support CS configuration management

### Documentation Ecosystem
- Work with existing markdown documentation
- Support the established documentation format
- Integrate with documentation generation tools
- Provide consistent user experience

## Development Guidelines

### Code Style
- Follow the established C coding style
- Use consistent indentation and formatting
- Include proper error checking
- Write self-documenting code

### Testing
- Test on various terminal types
- Test with different markdown files
- Test error conditions and edge cases
- Test performance with large files

### Documentation
- Keep documentation up to date
- Include examples and use cases
- Document configuration options
- Provide troubleshooting information

## Success Criteria

The tool should be considered successful when it:

1. **Functionality**
   - Displays markdown files correctly in terminal
   - Provides smooth navigation and search
   - Handles various markdown features properly
   - Works reliably in PuTTY and other terminal environments

2. **Integration**
   - Follows established codebase conventions
   - Uses existing CS libraries appropriately
   - Integrates well with other CS tools
   - Maintains consistent user experience

3. **Quality**
   - Handles errors gracefully
   - Provides clear error messages
   - Has comprehensive documentation
   - Passes all test cases

4. **Performance**
   - Loads and displays files quickly
   - Uses memory efficiently
   - Provides responsive user interface
   - Handles large files without issues

This tool will significantly improve the developer experience when working with the extensive markdown documentation in the CS codebase, particularly for users working in terminal environments via PuTTY or similar tools.
