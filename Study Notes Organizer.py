import os

print("=== Science Notes ===")
with open("science-notes2.txt", "r") as f:
    for line in f:
        print(line.strip())
print()


print("=== Word Count ===")
with open("maths-notes2.txt", "r") as f:
    for line in f:
        words = line.split()
        print(len(words), "words ->", line.strip())
print()


print("=== Merging Notes ===")
if os.path.exists("all-notes2.txt"):
    print("all-notes2.txt already exists - overwriting")
else:
    print("all-notes2.txt not found - creating now...")


content = ""

with open("science-notes2.txt", "r") as f:
    content += "--- science-notes2.txt ---\n"
    content += f.read() + "\n"

with open("maths-notes2.txt", "r") as f:
    content += "--- maths-notes2.txt ---\n"
    content += f.read() + "\n"

with open("all-notes2.txt", "w") as out:
    out.write(content)
print("Saved to all-notes2.txt")
print()



if os.path.exists("all-notes2.txt"):
    os.remove("all-notes2.txt")
    print("all-notes2.txt deleted.")
else:
    print("all-notes2.txt does not exist.")
