import console_gfx

def menu():
    print("\nRLE Menu")
    print("--------")
    print("0. Exit")
    print("1. Load File")
    print("2. Load Test Image")
    print("3. Read RLE String")
    print("4. Read RLE Hex String")
    print("5. Read Data Hex String")
    print("6. Display Image")
    print("7. Display RLE String")
    print("8. Display Hex RLE Data")
    print("9. Display Hex Flat Data")

def main():
    print("Welcome to the RLE image encoder!\n")
    print("Displaying Spectrum Image:\n")
    console_gfx.display_image(console_gfx.test_rainbow) #(argument or name of the file)
    while True:

        menu()
        user_1 = int(input("Select a Menu Option: "))

        if user_1 == 0:
            break

        elif user_1 == 1:
            name_file = input("Enter the name of the file: ")
            image = console_gfx.load_file(name_file)

        elif user_1 == 2:
            image = console_gfx.test_image
            print("Test image data is loaded")

        elif user_1 == 6:
            console_gfx.display_image(image)

if __name__ == "__main__":
    main()


