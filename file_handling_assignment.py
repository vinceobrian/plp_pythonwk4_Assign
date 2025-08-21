import os

def read_file(filename):
    """Reads a file and returns its content."""
    try:
        with open(filename, 'r') as file:
            content = file.read()
        return content
    except FileNotFoundError:
        raise FileNotFoundError(f"Error: The file '{filename}' does not exist.")
    except PermissionError:
        raise PermissionError(f"Error: Permission denied to read the file '{filename}'.")
    except IOError as e:
        raise IOError(f"Error: Could not read the file '{filename}'. {str(e)}")

def modify_content(content):
    """Modifies the content of the file."""
    # Example modification: convert to uppercase and add line numbers
    lines = content.split('\n')
    modified_lines = []
    for i, line in enumerate(lines, 1):
        modified_lines.append(f"{i}: {line.upper()}")
    return '\n'.join(modified_lines)

def write_file(filename, content):
    """Writes content to a file."""
    try:
        with open(filename, 'w') as file:
            file.write(content)
        return True
    except PermissionError:
        raise PermissionError(f"Error: Permission denied to write to the file '{filename}'.")
    except IOError as e:
        raise IOError(f"Error: Could not write to the file '{filename}'. {str(e)}")

def main():
    print("File Handling and Exception Handling Assignment")
    print("=" * 50)
    
    # Get input filename from user
    input_filename = input("Enter the name of the file to read: ")
    
    # Check if input filename is provided
    if not input_filename:
        print("Error: No filename provided.")
        return
    
    # Generate output filename
    name, ext = os.path.splitext(input_filename)
    output_filename = f"{name}_modified{ext}"
    
    try:
        # Read the file
        print(f"Reading file: {input_filename}")
        content = read_file(input_filename)
        print("File read successfully.")
        
        # Modify the content
        print("Modifying content...")
        modified_content = modify_content(content)
        
        # Write to new file
        print(f"Writing to file: {output_filename}")
        write_file(output_filename, modified_content)
        print("File written successfully.")
        
        # Display a preview
        print("\nPreview of modified content (first 5 lines):")
        lines = modified_content.split('\n')
        for line in lines[:5]:
            print(line)
        if len(lines) > 5:
            print("...")
            
    except Exception as e:
        print(f"\nAn error occurred: {str(e)}")
        print("Please check the filename and try again.")

if __name__ == "__main__":
    main()