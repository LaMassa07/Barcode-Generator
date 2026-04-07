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



# Codifica UPC-A (7 bit per cifra)

left_codes = {
    '0': '0001101',
    '1': '0011001',
    '2': '0010011',
    '3': '0111101',
    '4': '0100011',
    '5': '0110001',
    '6': '0101111',
    '7': '0111011',
    '8': '0110111',
    '9': '0001011'
}

right_codes = {
    '0': '1110010',
    '1': '1100110',
    '2': '1101100',
    '3': '1000010',
    '4': '1011100',
    '5': '1001110',
    '6': '1010000',
    '7': '1000100',
    '8': '1001000',
    '9': '1110100'
}

start_stop = [1, 0, 1]
middle = [0, 1, 0, 1, 0]


def check_digit(n):
    sum = 0
    for i in range(11):
        if i%2 == 0:
            c = n[i] * 3
            sum += c
        else:
            c = n[i]
            sum += c
    mod = sum % 10
    if mod != 0:
        check = 10 - mod
    else:
        pass
    return check

def main():
    n = input("inserisci il codice: ")
    n_array = [int(c) for c in n]
    barcode_array = []

    barcode_array.extend(start_stop)
    for n in n_array[:6]:
        code = [int(b) for b in left_codes[str(n)]]
        barcode_array.extend(code)
    barcode_array.extend(middle)
    for n in n_array[6:]:
        code = [int(b) for b in right_codes[str(n)]]
        barcode_array.extend(code)

    check = check_digit(n_array)
    barcode_array.extend([int(b) for b in right_codes[str(check)]])

    barcode_array.extend(start_stop)

    draw_barcode(barcode_array)




#main#
main()