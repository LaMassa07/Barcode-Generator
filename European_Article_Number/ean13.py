from PIL import Image, ImageDraw # type: ignore

def draw_barcode(s):
    bar_width = 3
    bar_height = 100
    quiet_margin = 50  # spazio bianco sopra e sotto

    total_height = bar_height + quiet_margin * 2
    total_width = (len(s) + 30) * bar_width

    x = 50

    img = Image.new('RGB', (total_width, total_height), 'white')
    draw = ImageDraw.Draw(img)

    for bit in s:
        color = 'black' if bit == 1 else 'white'
        draw.rectangle(
            [x, quiet_margin, x + bar_width - 1, quiet_margin + bar_height],
            fill=color
        )
        x += bar_width

    img.show()


byte_guard = [1, 0, 1]
byte_c_guard = [0, 1, 0, 1, 0]

first_digit = {
    0: "LLLLLL",
    1: "LLGLGG",
    2: "LLGGLG",
    3: "LLGGGL",
    4: "LGLLGG",
    5: "LGGLLG",
    6: "LGGGLL",
    7: "LGLGLG",
    8: "LGLGGL",
    9: "LGGLGL"
}



L_code = {
    0: "0001101",
    1: "0011001",
    2: "0010011",
    3: "0111101",
    4: "0100011",
    5: "0110001",
    6: "0101111",
    7: "0111011",
    8: "0110111",
    9: "0001011"
}

G_code = {
    0: "0100111",
    1: "0110011",
    2: "0011011",
    3: "0100001",
    4: "0011101",
    5: "0111001",
    6: "0000101",
    7: "0010001",
    8: "0001001",
    9: "0010111"
}

R_code = {
    0: "1110010",
    1: "1100110",
    2: "1101100",
    3: "1000010",
    4: "1011100",
    5: "1001110",
    6: "1010000",
    7: "1000100",
    8: "1001000",
    9: "1110100"
}

def checksum(b):
    tot = 0
    for i in range(12):
        tot += b[i] if i%2 == 0 else 3*b[i]
    tot = 10-(tot%10)
    if tot == 10:
        tot = 0
    return tot


def main():
    s = input("inserisci il codice:\n---> ")
    if len(s) != 12:
        exit

    s_array = [int(c) for c in s]
    byte_array = []

    s_array.append(checksum(s_array))

    byte_array.extend(byte_guard)

    first = first_digit[s_array[0]]
    i = 1
    for l in first:
        if l == "L":
            c = [int(b) for b in L_code[s_array[i]]]
            byte_array.extend(c)
        elif l == "G":
            c = [int(b) for b in G_code[s_array[i]]]
            byte_array.extend(c)
        else:
            pass    
        i+=1

    byte_array.extend(byte_c_guard)

    for i in range(6):
        c = [int(b) for b in R_code[s_array[i+7]]]
        byte_array.extend(c)

    byte_array.extend(byte_guard)

    
    draw_barcode(byte_array)



main()