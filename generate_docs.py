"""
Python IDLE-Style Documentation Generator
Generates landscape documentation pages with input/output layout
"""

from PIL import Image, ImageDraw, ImageFont
import os

class IDLEDocGenerator:
    def __init__(self):
        # Landscape A4 size at 150 DPI
        self.width = 1754
        self.height = 1240
        self.bg_color = (255, 255, 255)
        self.idle_bg = (240, 240, 240)
        self.idle_shell_bg = (255, 255, 255)
        self.text_color = (0, 0, 0)
        self.menu_bg = (240, 240, 240)
        self.divider_color = (200, 200, 200)
        
    def create_page(self, title, file_path, code, output, output_filename):
        """Create a documentation page with IDLE-style layout"""
        # Create blank image
        img = Image.new('RGB', (self.width, self.height), self.bg_color)
        draw = ImageDraw.Draw(img)
        
        # Try to load fonts, fallback to default if not available
        # Check common font locations for cross-platform support
        font_paths = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",  # Linux
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf",     # macOS
            "C:\\Windows\\Fonts\\arialbd.ttf"                        # Windows
        ]
        
        try:
            # Try to find a suitable font
            for font_path in font_paths:
                if os.path.exists(font_path):
                    title_font = ImageFont.truetype(font_path, 32)
                    menu_font = ImageFont.truetype(font_path.replace("Bold", ""), 12)
                    code_font = ImageFont.truetype(font_path.replace("Bold", ""), 14)
                    break
            else:
                # No font found, use default
                raise IOError("No suitable font found")
        except (IOError, OSError):
            title_font = ImageFont.load_default()
            menu_font = ImageFont.load_default()
            code_font = ImageFont.load_default()
        
        y_pos = 20
        
        # Draw title at the top
        draw.text((self.width // 2, y_pos), title, fill=self.text_color, 
                 font=title_font, anchor="mt")
        y_pos += 60
        
        # Calculate dimensions for left and right panels
        panel_width = (self.width - 60) // 2
        panel_height = self.height - y_pos - 40
        left_x = 30
        right_x = left_x + panel_width + 20
        
        # Draw left panel (Input/Code) with IDLE menu
        self._draw_idle_panel(draw, left_x, y_pos, panel_width, panel_height, 
                             file_path, code, menu_font, code_font, is_editor=True)
        
        # Draw middle dividing line
        line_x = left_x + panel_width + 10
        draw.line([(line_x, y_pos), (line_x, y_pos + panel_height)], 
                 fill=self.divider_color, width=3)
        
        # Draw right panel (Output) with IDLE shell menu
        self._draw_idle_panel(draw, right_x, y_pos, panel_width, panel_height,
                             "Python Shell", output, menu_font, code_font, is_editor=False)
        
        # Save the image
        img.save(output_filename, 'PNG', dpi=(150, 150))
        print(f"Generated: {output_filename}")
        
    def _draw_idle_panel(self, draw, x, y, width, height, title, content, 
                        menu_font, code_font, is_editor=True):
        """Draw an IDLE-style panel with menu bar and content"""
        # Draw menu bar
        menu_height = 30
        draw.rectangle([x, y, x + width, y + menu_height], 
                      fill=self.menu_bg, outline=(180, 180, 180))
        
        # Draw menu items
        if is_editor:
            menu_text = f"File  Edit  Format  Run  Options  Window  Help        {title}"
        else:
            menu_text = f"File  Edit  Shell  Debug  Options  Window  Help"
        
        draw.text((x + 5, y + 15), menu_text, fill=self.text_color, 
                 font=menu_font, anchor="lm")
        
        # Draw content area
        content_y = y + menu_height
        content_height = height - menu_height
        
        if is_editor:
            # Editor background (white)
            draw.rectangle([x, content_y, x + width, content_y + content_height],
                          fill=self.idle_shell_bg, outline=(180, 180, 180))
        else:
            # Shell background (white with blue prompt)
            draw.rectangle([x, content_y, x + width, content_y + content_height],
                          fill=self.idle_shell_bg, outline=(180, 180, 180))
        
        # Draw content with line numbers for editor
        text_x = x + 10
        text_y = content_y + 10
        line_height = 20
        
        lines = content.split('\n')
        for i, line in enumerate(lines):
            if is_editor and line.strip():
                # Add line numbers for editor
                line_num = f"{i+1:3d}  "
                draw.text((text_x, text_y), line_num, fill=(128, 128, 128), 
                         font=code_font)
                draw.text((text_x + 40, text_y), line, fill=self.text_color, 
                         font=code_font)
            else:
                draw.text((text_x, text_y), line, fill=self.text_color, 
                         font=code_font)
            text_y += line_height
            
            # Stop if we exceed the panel height
            if text_y > content_y + content_height - 20:
                break


def generate_example_docs():
    """Generate example documentation pages for the programming exercises"""
    generator = IDLEDocGenerator()
    
    # Example 1: Read a text file line by line and display each word separated by a #
    code1 = """# Read a text file line by line and display 
# each word separated by a #

with open('sample.txt', 'r') as file:
    for line in file:
        words = line.strip().split()
        print('#'.join(words))"""
    
    output1 = """Python 3.10.0 Shell
>>> 
Hello#World#This#is#a#test
Programming#in#Python#is#fun
Learning#file#handling
>>> """
    
    generator.create_page(
        "Python Programming",
        "C:/hansika/read_file.py",
        code1,
        output1,
        "docs_example_1.png"
    )
    
    # Example 2: Read a text file and display the number of vowels/consonants/uppercase/lowercase
    code2 = """# Display number of vowels/consonants/uppercase/lowercase

vowels = 'aeiouAEIOU'
v_count = c_count = upper = lower = 0

with open('sample.txt', 'r') as file:
    text = file.read()
    for char in text:
        if char.isalpha():
            if char in vowels:
                v_count += 1
            else:
                c_count += 1
            if char.isupper():
                upper += 1
            else:
                lower += 1

print(f"Vowels: {v_count}")
print(f"Consonants: {c_count}")
print(f"Uppercase: {upper}")
print(f"Lowercase: {lower}")"""
    
    output2 = """Python 3.10.0 Shell
>>> 
Vowels: 45
Consonants: 89
Uppercase: 12
Lowercase: 122
>>> """
    
    generator.create_page(
        "Python Programming",
        "C:/hansika/count_characters.py",
        code2,
        output2,
        "docs_example_2.png"
    )
    
    # Example 3: Remove all lines that contain character 'a' and write to another file
    code3 = """# Remove lines containing 'a' and write to new file

with open('input.txt', 'r') as infile:
    with open('output.txt', 'w') as outfile:
        for line in infile:
            if 'a' not in line.lower():
                outfile.write(line)

print("Lines without 'a' written to output.txt")

# Display result
with open('output.txt', 'r') as f:
    print("\\nContent of output.txt:")
    print(f.read())"""
    
    output3 = """Python 3.10.0 Shell
>>> 
Lines without 'a' written to output.txt

Content of output.txt:
Python is fun
Coding every doy
>>> """
    
    generator.create_page(
        "Python Programming",
        "C:/hansika/remove_lines.py",
        code3,
        output3,
        "docs_example_3.png"
    )
    
    # Example 4: Create binary file with name and roll number, search for roll number
    code4 = """# Binary file with name and roll number
import pickle

def add_student(roll, name):
    with open('students.dat', 'ab') as f:
        record = {'roll': roll, 'name': name}
        pickle.dump(record, f)

def search_roll(roll):
    try:
        with open('students.dat', 'rb') as f:
            while True:
                try:
                    record = pickle.load(f)
                    if record['roll'] == roll:
                        return record['name']
                except EOFError:
                    break
    except FileNotFoundError:
        pass
    return None

add_student(101, "Alice")
add_student(102, "Bob")

roll = 101
name = search_roll(roll)
if name:
    print(f"Roll {roll}: {name}")
else:
    print("Record not found")"""
    
    output4 = """Python 3.10.0 Shell
>>> 
Roll 101: Alice
>>> """
    
    generator.create_page(
        "Python Programming",
        "C:/hansika/student_search.py",
        code4,
        output4,
        "docs_example_4.png"
    )
    
    # Example 5: Binary file with roll number, name and marks - update marks
    code5 = """# Binary file with roll, name, marks - update
import pickle

def update_marks(roll, new_marks):
    records = []
    found = False
    try:
        with open('students.dat', 'rb') as f:
            while True:
                try:
                    record = pickle.load(f)
                    if record['roll'] == roll:
                        record['marks'] = new_marks
                        found = True
                    records.append(record)
                except EOFError:
                    break
    except FileNotFoundError:
        pass
    
    with open('students.dat', 'wb') as f:
        for record in records:
            pickle.dump(record, f)
    
    return found

# Add sample data
with open('students.dat', 'wb') as f:
    pickle.dump({'roll': 101, 'name': 'Alice', 
                 'marks': 85}, f)

if update_marks(101, 95):
    print("Marks updated successfully")"""
    
    output5 = """Python 3.10.0 Shell
>>> 
Marks updated successfully
>>> """
    
    generator.create_page(
        "Python Programming",
        "C:/hansika/update_marks.py",
        code5,
        output5,
        "docs_example_5.png"
    )
    
    # Example 6: Random number generator between 1 and 6 (dice simulator)
    code6 = """# Random number generator (dice simulator)
import random

def roll_dice():
    return random.randint(1, 6)

print("Simulating dice rolls:")
for i in range(5):
    result = roll_dice()
    print(f"Roll {i+1}: {result}")"""
    
    output6 = """Python 3.10.0 Shell
>>> 
Simulating dice rolls:
Roll 1: 4
Roll 2: 6
Roll 3: 2
Roll 4: 5
Roll 5: 3
>>> """
    
    generator.create_page(
        "Python Programming",
        "C:/hansika/dice_simulator.py",
        code6,
        output6,
        "docs_example_6.png"
    )
    
    # Example 7: Implement a stack using list
    code7 = """# Implement a stack using list

class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
    
    def is_empty(self):
        return len(self.items) == 0
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]

stack = Stack()
stack.push(10)
stack.push(20)
stack.push(30)
print(f"Top element: {stack.peek()}")
print(f"Popped: {stack.pop()}")
print(f"Top now: {stack.peek()}")"""
    
    output7 = """Python 3.10.0 Shell
>>> 
Top element: 30
Popped: 30
Top now: 20
>>> """
    
    generator.create_page(
        "Python Programming",
        "C:/hansika/stack_implementation.py",
        code7,
        output7,
        "docs_example_7.png"
    )
    
    # Example 8: CSV file with user-id and password, search password
    code8 = """# CSV file with user-id and password
import csv

# Create CSV file
with open('users.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['UserID', 'Password'])
    writer.writerow(['user1', 'pass123'])
    writer.writerow(['user2', 'secure456'])
    writer.writerow(['user3', 'mypass789'])

# Search for password
def search_password(userid):
    with open('users.csv', 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['UserID'] == userid:
                return row['Password']
    return None

userid = 'user2'
password = search_password(userid)
if password:
    print(f"Password for {userid}: {password}")
else:
    print("User not found")"""
    
    output8 = """Python 3.10.0 Shell
>>> 
Password for user2: secure456
>>> """
    
    generator.create_page(
        "Python Programming",
        "C:/hansika/csv_password.py",
        code8,
        output8,
        "docs_example_8.png"
    )


if __name__ == "__main__":
    print("Generating Python IDLE-style documentation pages...")
    generate_example_docs()
    print("\nAll documentation pages generated successfully!")
    print("\nGenerated files:")
    for i in range(1, 9):
        print(f"  - docs_example_{i}.png")
