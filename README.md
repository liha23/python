# Python IDLE-Style Documentation Generator

A Python script that generates professional documentation pages in landscape format, styled to look like actual Python IDLE screenshots.

## Features

- **Landscape Layout**: Wide format for better readability
- **IDLE-Style Interface**: Authentic Python IDLE appearance with menu bars
- **Split View**: Code/input on the left, output on the right
- **Line Numbers**: Automatic line numbering for code editor
- **File Path Display**: Shows realistic file paths (e.g., C:/hansika/filename.py)
- **Professional Heading**: "Python Programming" title at the top

## Requirements

```bash
pip install Pillow
```

## Usage

Run the script to generate documentation pages for all programming exercises:

```bash
python generate_docs.py
```

This will generate 8 documentation pages covering various Python programming exercises:

1. **docs_example_1.png** - Read text file and display words separated by #
2. **docs_example_2.png** - Count vowels/consonants/uppercase/lowercase characters
3. **docs_example_3.png** - Remove lines containing character 'a'
4. **docs_example_4.png** - Binary file with student records (search by roll number)
5. **docs_example_5.png** - Update marks in binary file
6. **docs_example_6.png** - Random number generator (dice simulator)
7. **docs_example_7.png** - Stack implementation using list
8. **docs_example_8.png** - CSV file with user authentication

## Output Format

Each generated image shows:
- **Left Panel**: Python IDLE editor with code and line numbers
- **Right Panel**: Python Shell with program output
- **Top**: "Python Programming" heading
- **Menu Bar**: Authentic IDLE menu with file path (C:/hansika/filename.py)

## Customization

You can modify the `generate_docs.py` script to:
- Add more exercises
- Change the base directory path
- Adjust colors and fonts
- Modify page dimensions
- Add your own code examples

## Example

```python
generator = IDLEDocGenerator()
generator.create_page(
    title="Python Programming",
    file_path="C:/hansika/my_program.py",
    code="print('Hello, World!')",
    output="Hello, World!",
    output_filename="my_doc.png"
)
```

## Notes

- All generated images are in PNG format
- Default resolution: 1754x1240 pixels (landscape A4 at 150 DPI)
- Base directory for all file paths: C:/hansika/
