import os
import time

path = "test_files"

for file in os.listdir(path):
    full_path = os.path.join(path, file)

    if os.path.isfile(full_path):
        file_age = time.time() - os.path.getmtime(full_path)

        print("Checking:", file, "Age:", file_age)

        if file_age > 0:
            os.remove(full_path)
            print("Deleted:", file)