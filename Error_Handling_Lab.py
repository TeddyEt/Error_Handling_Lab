def modify_content(content):
    return content.upper()

filename = input("Enter the name of the file to read: ")

try:
    with open(filename, "r") as infile:
        content = infile.read()

    modified_content = modify_content(content)

    new_filename = "modified_" + filename
    with open(new_filename, "w") as outfile:
        outfile.write(modified_content)

    print(f"Modified content has been written to '{new_filename}'.")

except FileNotFoundError:
    print("Error: The file does not exist.")
except PermissionError:
    print("Error: You do not have permission to read this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
