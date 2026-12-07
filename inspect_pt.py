import zipfile

file_name = input("PT file: ").strip()

try:
    z = zipfile.ZipFile(file_name)
    for name in z.namelist():
        print(name)
    z.close()
except Exception as e:
    print("Error:", e)
