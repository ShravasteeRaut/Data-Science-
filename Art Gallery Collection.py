class ArtGallery:
    def __init__(self, name):

        self.name = name
        self.artworks = []
        print(f"Art Gallery '{self.name}' is ready!")


    def add_artwork(self, artwork):
        if artwork == "":
            print("Artwork name cannot be empty.")
        else:
            self.artworks.append(artwork)
            print(f"'{artwork}' added to {self.name}.")


    def remove_artwork(self, artwork):
        if artwork in self.artworks:
            self.artworks.remove(artwork)
            print(f"'{artwork}' removed.")
        else:
            print(f"'{artwork}' is not in the gallery.")

    def display(self):
        print(f"--- {self.name}, artworks: {len(self.artworks)} ---")
        number = 1
        for artwork in self.artworks:
            print(f" {number}. {artwork}")
            number = number + 1


    def __del__(self):
        print(f"Art Gallery '{self.name}' closed. Goodbye!")

my_gallery = ArtGallery("School Art Gallery")

while True:

    print("\n1. Add 2. Remove. 3. View 4. Delete and quit")
    choice = input("choice: ").strip()
    if choice == "1":
        my_gallery.add_artwork(input("Artwork name: ").strip())
    elif choice == "2":
        my_gallery.remove_artwork(input("Artwork to remove: ").strip())
    elif choice == "3":
        my_gallery.display()
    elif choice == "4":
        del my_gallery
        break
    else:
        print("Please type 1, 2, 3 or 4.")
print("Program finished.")