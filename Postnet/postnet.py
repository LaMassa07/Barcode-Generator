from PIL import Image, ImageDraw #type:ignore



def draw_barcode(bits):
    base_bar_width = 3
    bar_width = int(base_bar_width * 1.2)

    base_height = 100
    full_height = int(base_height * 0.5)   # tutte le barre metà più basse
    short_height = int(full_height * 0.5)  # metà delle lunghe

    quiet_margin = 20

    # spacing ancora più largo
    spacing = int(bar_width * 3)

    total_height = full_height + quiet_margin * 2
    total_width = len(bits) * (bar_width + spacing) + quiet_margin * 2

    img = Image.new('RGB', (total_width, total_height), 'white')
    draw = ImageDraw.Draw(img)

    x = quiet_margin
    baseline = quiet_margin + full_height

    for bit in bits:
        top = baseline - (full_height if bit == 1 else short_height)

        draw.rectangle(
            [x, top, x + bar_width - 1, baseline],
            fill='black'
        )

        x += bar_width + spacing

    img.show()



encoded_nums = {
    0: '11000',
    1: '00011',
    2: '00101',
    3: '00110',
    4: '01001',
    5: '01010',
    6: '01100',
    7: '10001',
    8: '10010',
    9: '10100'
}


def checksum(n):
    s = sum(n)
    checksum = 10 - (s%10)

    return checksum if checksum < 10 else 0


def main():
    n = input("inserisci il codice: ")
    n_array = [int(c) for c in n]
    barcode_array = []

    barcode_array.append(1)
    
    for n in n_array:
        b = [int(i) for i in encoded_nums[n]]
        barcode_array.extend(b)
    
    barcode_array.extend([int(j) for j in encoded_nums[checksum(n_array)]])

    barcode_array.append(1)
    draw_barcode(barcode_array)

main()

