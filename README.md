# Smart Markdown Link Checker

A Python-based automation tool designed to scan local directories for Markdown (.md) and text (.txt) files, extract all embedded URLs, and verify their connectivity status in real-time.

This tool is essential for developers and technical writers who want to ensure their documentation remains professional and free of "broken links."

## Key Features

- **Regex-Powered Extraction**: High-accuracy URL identification using optimized Regular Expressions.
- **Performance Optimized**: Uses HTTP HEAD requests instead of GET to verify links faster without downloading full page content.
- **Recursive Scanning**: Processes all compatible files within a specified directory.
- **Unique Link Filtering**: Prevents redundant network requests by filtering duplicate URLs within the same file.
- **Robust Error Handling**: Gracefully handles timeouts, SSL errors, and connection resets without interrupting the scan.

## Getting Started

### Prerequisites

- Python 3.x
- requests library

### Installation

Clone the repository:

```bash
git clone https://github.com/harunzsln/smart-link-checker.git
```

Install the required dependency:

```bash
pip install requests
```

## Usage

Simply point the script to the directory containing your notes or documentation:

```python
from link_checker import smart_link_checker

# Path to your local documentation or notes
smart_link_checker("/path/to/your/project/docs")
```

## Sample Output

```
--- Scanning Directory: ./project_docs ---

📄 File: setup_guide.md
 ✅ [200 OK] https://github.com/harunzsln
 ❌ [404] https://old-api-reference.com/v1
------------------------------
📄 File: resources.txt
 ✅ [200 OK] https://python.org
 ⚠️ [Connection Error] https://unstable-server.io
------------------------------
```

## How It Works

- **File Discovery**: Uses the os module to filter files with .md or .txt extensions.
- **Pattern Matching**: Employs the re module to locate strings following the http:// or https:// protocol.
- **Connectivity Check**: Executes a requests.head() call to retrieve the HTTP Status Code (e.g., 200, 301, 404).
- **Reporting**: Provides a clean, formatted terminal output summarizing the health of all links found.
