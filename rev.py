files = {}

while True:
    print("\n--- Mini GitHub Repository ---")
    print("1. Add File")
    print("2. View Files")
    print("3. Delete File")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter file name: ")
        content = input("Enter file content: ")
        files[name] = content
        print("File added successfully!")

    elif choice == 2:
        if len(files) == 0:
            print("No files available")
        else:
            for name, content in files.items():
                print(name, ":", content)

    elif choice == 3:
        name = input("Enter file name to delete: ")
        if name in files:
            del files[name]
            print("File deleted successfully!")
        else:
            print("File not found")

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
