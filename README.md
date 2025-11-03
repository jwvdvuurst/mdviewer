# Markdown Viewer (mdviewer)
 
A terminal-based markdown viewer tool.

## Quick Start

```bash
python -m pip install -r requirements.txt
python mdviewer.py examples/simple.md

# Search for text
python mdviewer.py -s "API" examples/complex.md

# Jump to section
python mdviewer.py -j "Configuration" examples/complex.md

# Enable/disable color
python mdviewer.py -c examples/simple.md
python mdviewer.py -n examples/simple.md
```

## Features

- ✅ Headers (H1-H6) with proper formatting
- ✅ Lists (ordered and unordered) with indentation  
- ✅ Code blocks and inline code highlighting
- ✅ Basic table support
- ✅ Link display
- ✅ Bold/italic text formatting
- ✅ Blockquotes with proper indentation
- ✅ Horizontal rules
- ✅ Search functionality with highlighting
- ✅ Section jumping
- ✅ Status bar with position information
- ✅ Keyboard navigation (vim-style and standard)
- ✅ Color mode support
- ✅ Terminal size auto-detection
- ✅ Error handling and reporting
- ✅ Command-line option processing
- ✅ Help system

## Navigation

| Key | Action |
|-----|--------|
| `j` or `↓` | Move down |
| `k` or `↑` | Move up |
| `Page Up/Down` | Page navigation |
| `g`/`G` | Go to beginning/end |
| `/` | Search mode |
| `n`/`N` | Next/previous search |
| `q` or `ESC` | Quit |

## Examples

See the `examples/` directory for sample markdown files:
- `simple.md` - Basic markdown features
- `complex.md` - Advanced features and API documentation
- `table_example.md` - Table support demonstration

## Documentation

See `mdviewer.md` for complete documentation.

## Author

John van der Vuurst (vdvuursj) - 2025
