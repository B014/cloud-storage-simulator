files = []
def upload_file():
    filename = input("Enter file name:")
    size = float(input("Enter file size(MB)"))
    files.append({"name":filename, "size":size})
    print("files uploaded successfully!")
def view_files():
    if not files:
        print("No files stored yet.")
    print("\n---Stored file---")
    for file in files:
        print(file["name"],"-",file["size"],"MB")
def storage_usage():
    total = sum(file["size"] for file in files)
    print("Total storage used:", total, "MB")
while True:
    print("1. Upload File")
    print("2. view Files")
    print("3. storage usage")
    print("4.Exit")
    choice = input("Enter your choice:")
    if choice == "1":
        upload_file()
    elif choice == "2":
        view_files()
    elif choice == "3":
        storage_usage()
    elif choice == "4":
        break
    else:
        print("Invalid choice!")