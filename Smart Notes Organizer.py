n = int(input("How many characters to preview? "))
file = open("class-notes.txt", "r")
print(file.read(n))
file.close()
print()


file = open("class-notes.txt", "r")
lines = file.readlines()
file.close()
print("Total lines:", len(lines))
for i in range(len(lines)):
    print(i + 1, "->", lines[i].strip())
print()


file = open("class-notes.txt", "r")
clean = open("clean-notes.txt", "w")
junk = open("junk-notes.txt", "w")
for line in file:
    if line.startswith("IMPORTANT"):
        clean.write(line)
        print("keep ->", line.strip())
    elif line.startswith("TODO"):
        clean.write(line)
        print("keep ->", line.strip())
    else:
        junk.write(line)
        print("junk ->", line.strip())
file.close()
clean.close()
junk.close()
print()

print("Useful notes saved to clean-notes.txt")
print("Junk notes saved to junk-notes.txt")


