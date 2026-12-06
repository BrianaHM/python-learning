import os
def file_save(filename, data):
    try:
        f = open(filename, "x")
        f.write(data)
        f.close()
        print(f"File '{filename}' created successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")
def file_append(filename, data):
    try:
        f = open(filename, "a")
        f.write(data)
        f.close()
        print(f"Data appended to file '{filename}' successfully.")
        print(f"Appended data: {data}")
    except Exception as e:
        print(f"An error occurred: {e}")

def file_open(filename):
    try:
        f = open(filename, "r")
        data = f.read()
        f.close()
        print(f"File '{filename}' opened successfully.")
        print(f"File content: {data}")
        return data
    except Exception as e:
        print(f"An error occurred: {e}")

def file_delete(filename):
    try:
        if os.path.exists(filename):
            ans = input(f"Are you sure you want to delete '{filename}'? (y/n): ")
            if ans.lower().strip() == 'y':
                os.remove(filename)
                print(f"File '{filename}' deleted successfully.")
            else:
                print("File deletion canceled.")
        else:
            print(f"File '{filename}' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")
#menu
while True:
    ans=input("1.Create file\n2.Open file\n3.Append to file\n4.Delete file\n5.Exit\n")
    if ans == "5":
        print("Exiting the program.")
        break
    filename=input("Enter the filename: ")
    if ans == "1":
        input_data = input("Enter the data to save in the file: ")
        file_save(filename, input_data)
    elif ans == "2":
        file_open(filename)
    elif ans == "3":
        input_data = input("Enter the data to append to the file: ")
        file_append(filename, input_data)
    elif ans == "4":
        file_delete(filename)
    else:
        print("Invalid option. Please try again.")
        continue

