import os
import shutil

# Writing data to a file
try:
    file = open("sample.txt", "w")
    file.write("Hello, this is a sample file created using Python.\n")
    file.write("This file is used for automation testing.\n")
    file.close()
    print("File created successfully")

except Exception as e:
    print("Error:", e)


# Reading file
try:
    file = open("sample.txt", "r")
    print(file.read())
    file.close()

except Exception as e:
    print("Error:", e)


# Renaming file
try:
    os.rename("sample.txt", "renamed_sample.txt")
    print("File renamed")

except Exception as e:
    print("Error:", e)


# Moving file
try:
    if not os.path.exists("files_folder"):
        os.mkdir("files_folder")

    shutil.move("renamed_sample.txt", "files_folder/renamed_sample.txt")
    print("File moved")

except Exception as e:
    print("Error:", e)


# Deleting file
try:
    os.remove("files_folder/renamed_sample.txt")
    print("File deleted")

except Exception as e:
    print("Error:", e)
