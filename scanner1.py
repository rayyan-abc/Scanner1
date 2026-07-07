import os
from datetime import datetime
folder = input("Enter folder path: ")
if not os.path.exists(folder):
    print("The folder does not exist")
else:
    file = open("output.txt", "w")
    for item in os.listdir(folder):
        if os.path.isfile(folder + "/" + item):
            size = os.path.getsize(folder + "/" + item)
            extension = os.path.splitext(item)[1]
            date = datetime.fromtimestamp(os.path.getmtime(folder + "/" + item))
            file.write("File: " + item + "\n")
            file.write("Size: " + str(size) + " bytes\n")
            file.write("Extension: " + extension + "\n")
            file.write("Last Modified: " + str(date) + "\n\n")
        else:
            file.write("Folder: " + item + "\n\n")
            file.close()
    print("Result saved in output.txt")