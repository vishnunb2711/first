# file1 = open("sample.txt","w")
# file1.close()


try:
    file = open("sample.txt", "r")
    content = file.read()
    print("File Content:\n", content)
    file.close()
except FileNotFoundError:
    print("File not found. Please check file name.")
