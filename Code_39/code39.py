from PIL import Image, ImageDraw # type: ignore

Debug = False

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

start_end_char = [1,0,0,1,0,1,1,0,1,1,0,1]



char_list = {
    '0': '101001101101', '1': '110100101011', '2': '101100101011', '3': '110110010101',
    '4': '101001101011', '5': '110100110101', '6': '101100110101', '7': '101001011011',
    '8': '110100101101', '9': '101100101101',
    'A': '110101001011', 'B': '101101001011', 'C': '110110100101', 'D': '101011001011',
    'E': '110101100101', 'F': '101101100101', 'G': '101010011011', 'H': '110101001101',
    'I': '101101001101', 'J': '101011001101',
    'K': '110101010011', 'L': '101101010011', 'M': '110110101001', 'N': '101011010011',
    'O': '110101101001', 'P': '101101101001', 'Q': '101010110011', 'R': '110101011001',
    'S': '101101011001', 'T': '101011011001',
    'U': '110010101011', 'V': '100110101011', 'W': '110011010101', 'X': '100101101011',
    'Y': '110010110101', 'Z': '100110110101',
    '-': '100101011011', '.': '110010101101', ' ': '100110101101',
    '$': '100100100101', '/': '100100101001', '+': '100101001001', '%': '101001001001'
}



def main():
    s = input("Insert the string: \n")
    s_array = [c.upper() for c in s]

    barcode_array = []
    for b in start_end_char:
        barcode_array.append(b)

    barcode_array.append(0)

    for c in s_array:
        code = char_list[c]
        code_array = [b for b in code]
        for bb in code_array:
            barcode_array.append(int(bb))
        barcode_array.append(0)


    for b in start_end_char:
        barcode_array.append(b)



    if Debug:
        print(s_array)
        print(barcode_array)

    draw_barcode(barcode_array)



main()