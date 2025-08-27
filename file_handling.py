# create a file called input.txt 
file = open('input.txt', 'w')
# writes content on the file
file.write('Ready to put your hands dirty with python code') 

# reads the content on the file
file = open('input.txt', 'r')
content = file.read()

# changed the content into upper case
modified_content = content.upper()

# stored modified content on a new file
file = open('output.txt', 'w')
file.write(modified_content)



def read_file():
    # Ask the user for a filename
    filename = input("Enter the filename to read: ")

    try:
        # Try to open and read the file
        f = open(filename, 'r')
        content = f.read()
        # print("\nFile read successfully! Here is the content:\n")
        print(content)

    except FileNotFoundError:
        print("Error: The file you entered does not exist. Please check the name and try again.")

# function call
read_file()



