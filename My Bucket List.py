#Part-1
file = open("bucket-list.txt", "w")
file.write("1. Visit the Eiffel Tower\n")
file.write("2. Learn to play the violin\n")
file.write("3. Code my own game\n")
file.close()

print("Bucket lists saved to bucket-list.txt!")

#Part-2
file = open("bucket-list.txt", "r")
content = file.read()
print("\n=== My Bucket List!! ===")
print(content)
file.close()

#Part-3
file = open("bucket-list.txt", "r")
lines = file.readlines()
print(f"You have {len(lines)} items on your bucket list.")
file.close()
                                                                  
#Part-4
file = open("bucket-list.txt", "a")
file.write("4. Travel to Japan\n")
file.write("5. Run a 5k Marathon\n")
file.close()
print("\n2 more items added !!")

#Part-5
file = open("bucket-list.txt", "r")
print("\n=== Updated Bucket List!! ===")
print(file.read())
file.close()




