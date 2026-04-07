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




def main():
    n = int(input("inerisci un numero tra 3 e 131070: "))
    barcode_array = []

    while n > 0:
        if n%2 == 0:
            barcode_array.extend([1, 1, 0])
            n = (n-2)/2
        elif n%2 == 1:
            barcode_array.extend([1, 0])
            n = (n-1)/2

    draw_barcode(barcode_array[::-1])






#main#
main()