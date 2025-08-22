fileName = input("Insert a file: ")
try:
    fileInput = open(fileName, "r") 
except FileNotFoundError:
    print("file not in this directory")

fileInserted = fileInput.read()
print(fileInserted)
rewriteFile = open("New_File.txt", "w")
rewriteFile.write(fileInserted + "\n" + "I'll love you for a thousand more.")

