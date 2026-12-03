
import tkinter as tk

#Part-1
file = open("shopping-list.txt", "w")
file.write("1. Milk\n")
file.write("2. Bread\n")
file.write("3. Eggs\n")
file.close()

print("Shopping lists saved to shopping-list.txt!")

#Part-2
file = open("shopping-list.txt", "r")
content = file.read()
print("\n=== My Shopping List!! ===")
print(content)
file.close()

#Part-3
file = open("shopping-list.txt", "r")
lines = file.readlines()
print(f"You have {len(lines)} items on your shopping list.")
file.close()

#Part-4
file = open("shopping-list.txt", "a")
file.write("4. Rice\n")
file.write("5. Apples\n")
file.close()
print("\n2 more items added !!")

#Part-5
file = open("shopping-list.txt", "r")
print("\n=== Updated Shopping List!! ===")
print(file.read())
file.close()


#Part-6 (Tkinter)
def add_item():
    item = entry.get()

    if item != "":
        file = open("shopping-list.txt", "r")
        lines = file.readlines()
        file.close()

        sr_no = len(lines) + 1

        file = open("shopping-list.txt", "a")
        file.write(f"{sr_no}. {item}\n")
        file.close()

        entry.delete(0, tk.END)

        file = open("shopping-list.txt", "r")
        content = file.read()
        file.close()

        text_box.delete("1.0", tk.END)
        text_box.insert(tk.END, content)

        print("\n=== Updated Shopping List!! ===")
        print(content)


window = tk.Tk()
window.title("My Shopping List Manager")
window.geometry("400x450")

label = tk.Label(window, text="Enter a shopping item:")
label.pack(pady=10)

entry = tk.Entry(window, width=35)
entry.pack(pady=5)

button = tk.Button(window, text="Add Item", command=add_item)
button.pack(pady=10)

text_box = tk.Text(window, height=15, width=40)
text_box.pack(pady=10)

file = open("shopping-list.txt", "r")
content = file.read()
file.close()

text_box.insert(tk.END, content)

window.mainloop()
