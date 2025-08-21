# File Handling and Exception Handling Assignment

A Python program that demonstrates file operations and robust error handling. This application reads a file, modifies its content, and writes the modified version to a new file while gracefully handling various exceptions.

## Features

- **File Reading**: Safely reads text files with comprehensive error handling
- **Content Modification**: Transforms content by converting to uppercase and adding line numbers
- **File Writing**: Creates new files with modified content
- **Error Handling**: Manages various file-related exceptions with user-friendly messages
- **User Interaction**: Interactive command-line interface with preview capability

## Supported Error Handling

- File not found errors
- Permission errors (read and write)
- General I/O errors
- Empty filename inputs

## Requirements

- Python 3.6 or higher
- No external dependencies

## Installation

1. Clone this repository:
```bash
git clone https://github.com/vinceobrian/plp_pythonwk4_Assign.git
cd file-handling-assignment
```

2. The program requires no additional installation beyond Python.

## Usage

1. Run the program:
```bash
python file_handling_assignment.py
```

2. When prompted, enter the name of the file you want to process.

3. The program will:
   - Read the specified file
   - Modify the content (convert to uppercase and add line numbers)
   - Create a new file with "_modified" appended to the original filename
   - Display a preview of the modified content

## Example

1. Create a sample file (or use the provided `sample.txt`):
```bash
echo "Hello, this is a test file.
It has multiple lines.
This is the third line." > sample.txt
```

2. Run the program:
```bash
python file_handling_assignment.py
```

3. Enter `sample.txt` when prompted.

4. The program will create `sample_modified.txt` with content:
```
1: HELLO, THIS IS A TEST FILE.
2: IT HAS MULTIPLE LINES.
3: THIS IS THE THIRD LINE.
```

## Testing Error Scenarios

Test the error handling by trying to:
- Read a non-existent file
- Read a file without proper permissions
- Write to a location without write permissions

## File Structure

```
file-handling-assignment/
├── file_handling_assignment.py  # Main program
├── sample.txt                   # Example input file
├── sample_modified.txt          # Example output file (generated)
├── create_sample_file.py        # Utility to create sample file
└── README.md                    # This file
```

## Code Overview

The program consists of three main functions:

1. `read_file(filename)`: Handles file reading with exception handling
2. `modify_content(content)`: Transforms the content (uppercase + line numbers)
3. `write_file(filename, content)`: Handles file writing with exception handling

## Customization

You can modify the `modify_content()` function to implement different transformations:
- Change text case (lowercase, title case)
- Add different formatting
- Implement search and replace functionality
- Add text processing features

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is created for educational purposes as part of a programming assignment.