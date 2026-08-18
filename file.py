# Read, sort, and save students data by marks (descending)
def sort_students_by_marks(input_file, output_file):
    students = []

    # Read file line by line
    with open(input_file, 'r', encoding='utf-8') as f:
        for line in f:
            # Clean and skip empty lines
            line = line.strip()
            if not line:
                continue

            # Extract roll number, marks, and name
            # Example format: ('800303', '502', ['AAMINA'])
            try:
                roll_no = line.split(",")[0].strip("(' ")
                marks = int(line.split(",")[1].strip(" '"))
                # Name extraction (everything inside the final brackets [])
                name_section = line.split("[")[1].split("]")[0]
                name = " ".join(name_section.replace("'", "").split(",")).strip()
                students.append((roll_no, marks, name))
            except Exception as e:
                print(f"Skipping malformed line: {line}")

    # Sort students by marks (descending)
    students.sort(key=lambda x: x[1], reverse=True)

    # Write to output file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("Roll No\tMarks\tName\n")
        f.write("-" * 50 + "\n")
        for roll_no, marks, name in students:
            f.write(f"{roll_no}\t{marks}\t{name}\n")

    print(f" Sorted data saved to '{output_file}'")


# Run the function
input_file = input("Enter input file path (txt): ")
output_file = input ("Enter output file path (txt)")
sort_students_by_marks(input_file, output_file)