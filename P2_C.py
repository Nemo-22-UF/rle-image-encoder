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
    console_gfx.display_image(console_gfx.test_rainbow)

    image = []
    rle_data = []

    while True:

        menu()
        user_1 = input("Select a Menu Option: ")

        if user_1 == 0:
            break

        elif user_1 == 1:
            name_file = input("Enter the name of the file: ")
            image = console_gfx.load_file(name_file)

        elif user_1 == 2:
            image = console_gfx.test_image
            print("Test image data loaded.")

        elif user_1 == 3:
            rle_1 = input("Enter an RLE string to be decoded: ")
            rle_data = string_to_rle(rle_1)
            image = decode_rle(rle_data)

        elif user_1 == 4:
            rle_hex_1 = input("Enter the hex string holding RLE data: ")
            rle_data = string_to_data(rle_hex_1)
            image = decode_rle(rle_data)

        elif user_1 == 5:
            data_hex = input("Enter the hex string holding flat data: ")
            image = string_to_data(data_hex)

        elif user_1 == 6:
            console_gfx.display_image(image)

        elif user_1 == 7:
            if rle_data:
                print("RLE representation: ", to_rle_string(rle_data))

        elif user_1 == 8:
            if rle_data:
                print("RLE hex values: ", to_hex_string(rle_data))

        elif user_1 == 9:
            if image:
                print("Flat hex values: ", to_hex_string(image))

def to_hex_string(data):
        hex_string = ""
        for number in data:
            value_of_hex_number = hex(number)[2:]
            hex_string += value_of_hex_number
        return hex_string

def count_runs(data):
        if len(data) == 0:
            return 0
        runs = 1
        for x in range(1, len(data)):
            if data[x] != data[x - 1]:
                runs += 1
        return runs

def encode_rle(data):
        if not data:
            return []

        encoded = []
        run_length = 1

        for x in range(1, len(data)):
            if data[x] == data[x - 1]:
                run_length += 1
                if run_length == 16:
                    encoded.extend([15, data[x - 1]])
                    run_length = 1
            else:
                encoded.extend([run_length, data[x-1]])
                run_length = 1


        encoded += [run_length, data[-1]]
        return encoded

def get_decoded_length(rle_data):
    length = 0
    for x in range(0, len(rle_data), 2):
        length += rle_data[x]
    return length

def decode_rle(rle_data):
    decode = []
    for x in range(0, len(rle_data), 2):
        length_r = rle_data[x]
        approx = rle_data[x + 1]
        decode.extend([approx] * length_r)
    return decode

def string_to_data(hex_string):
    data = []
    for x in range(0, len(hex_string), 2):
        hex_value = hex_string[x:x + 2]
        val = int(hex_value, 16)
        data.extend([1, val])
    return data

def to_rle_string(rle_data):
    parts = []
    for x in range(0, len(rle_data), 2):
        y = rle_data[x]
        z = hex(rle_data[x+1])[2:]
        parts.append(f"{y}{z}")
    return ":".join(parts)


def string_to_rle(rle_string):
    data = []
    split_0 = rle_string.split(":")
    for split in split_0:
        y = int(split[:-1])
        z = int(split[-1], 16)
        data += [y,z]
    return data


if __name__ == "__main__":
    main()