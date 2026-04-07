from random import randint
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


codebar_map = {
    '0': '101010011',
    '1': '101011001',
    '2': '101001011',
    '3': '110010101',
    '4': '101101001',
    '5': '110101001',
    '6': '100101011',
    '7': '100101101',
    '8': '100110101',
    '9': '110100101',
    '-': '101001101',
    '$': '101100101',
    ':': '1101011011',
    '/': '1101101011',
    '.': '1101101101',
    '+': '1011011011',
    'A': '1011001001',
    'B': '1001001011',
    'C': '1010010011',
    'D': '1010011001'
}


def main():
    n = input("inserisci il codice: ")
    n_array= [str(c) for c in n]

    codebar_array = []
    start_stop = randint(1, 4)
    start_stop = chr(start_stop + 64)

    codebar_array.extend(int(b) for b in codebar_map[start_stop])
    codebar_array.append(0)

    for n in n_array:
        codebar_array.extend(int(b) for b in codebar_map[n])
        codebar_array.append(0)

    codebar_array.extend(int(b) for b in codebar_map[start_stop])

    draw_barcode(codebar_array)


#main#
main()