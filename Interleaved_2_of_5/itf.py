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


itf_code = {
    0: [0, 0, 1, 1, 0],
    1: [1, 0, 0, 0, 1],
    2: [0, 1, 0, 0, 1],
    3: [1, 1, 0, 0, 0],
    4: [0, 0, 1, 0, 1],
    5: [1, 0, 1, 0, 0],
    6: [0, 1, 1, 0, 0],
    7: [0, 0, 0, 1, 1],
    8: [1, 0, 0, 1, 0],
    9: [0, 1, 0, 1, 0]
}
#1 = wide, 0 = narrow

start = [1, 0, 1, 0]
stop = [1, 1, 0, 1]

def main():
    n =  input("inserisci il codice: ")
    n_array = [int(c) for c in n]

    barcode_array = []
    final_array = []

    final_array.extend(start)

    if len(n_array)%2 != 0:
        return
    else:
        for i in range(0, len(n_array), 2):
            n1 = n_array[i]
            n2 = n_array[i+1]
            pair_array = []

            for i in range(5):
                pair_array.append(str(itf_code[n1][i]) + "b")
                pair_array.append(str(itf_code[n2][i]) + "w")
                #b = black, w = white
            barcode_array.extend(pair_array)
        print(barcode_array)
    

    for c in barcode_array:
        width = int(c[0])
        color = c[1]
        for i in range(width+1):
            if color == 'b':
                final_array.append(1)
            else:
                final_array.append(0)
    
    final_array.extend(stop)

    draw_barcode(final_array)





#main#
main()