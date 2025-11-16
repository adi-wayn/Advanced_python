from LargeFileReader import LargeFileReader

reader = LargeFileReader("bigfile.txt")

"""# קריאה שורה-שורה
for line in reader.lines():
    print(line)"""

# קריאה בדפים של 1000
for page in reader.pages():
    print(page)
    print("Page size:", len(page))