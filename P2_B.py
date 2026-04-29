import console_gfx

def to_hex_string(data):
    hex_string = ""
    for number in data:
        value_of_hex_number = hex(number)[2:]
        hex_string += value_of_hex_number
    return hex_string

def count_runs(data):
    if len(data) == 0:
        return 0
    runs = 1  # Start with 1 run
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
                encoded += [15, data[x - 1]]
                run_length = 1
        else:
            encoded += [run_length, data[x - 1]]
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
        data.append(int(hex_value, 16))
    return data