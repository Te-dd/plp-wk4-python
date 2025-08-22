def modify_text(line):
    # Simple example: add line numbers
    return f"Line: {line}"

filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as infile:
        # Create a new file name for output
        new_filename = "modified_" + filename

        with open(new_filename, "w") as outfile:
            for line in infile:
                outfile.write(modify_text(line))

        print(f"✅ Modified file saved as {new_filename}")

except FileNotFoundError:
    print("❌ Error: File not found. Please check the name and try again.")
except Exception as e:
    print(f"❌ Something went wrong: {e}")
