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



code93 = {
    '0': '100010100',
    '1': '101001000',
    '2': '101000100',
    '3': '101000010',
    '4': '100101000',
    '5': '100100100',
    '6': '100100010',
    '7': '101010000',
    '8': '100010010',
    '9': '100001010',
    'A': '110101000',
    'B': '110100100',
    'C': '110100010',
    'D': '110010100',
    'E': '110010010',
    'F': '110001010',
    'G': '101101000',
    'H': '101100100',
    'I': '101100010',
    'J': '100110100',
    'K': '100011010',
    'L': '101011000',
    'M': '101001100',
    'N': '101000110',
    'O': '100101100',
    'P': '100010110',
    'Q': '110110100',
    'R': '110110010',
    'S': '110101100',
    'T': '110100110',
    'U': '110010110',
    'V': '110011010',
    'W': '101101100',
    'X': '101100110',
    'Y': '100110110',
    'Z': '100111010',
    '-': '100101110',
    '.': '111010100',
    ' ': '111010010',
    '$': '111001010',
    '/': '101101110',
    '+': '101110110',
    '%': '110101110',
    '($)': '100100110',
    '(%)': '111011010',
    '(/)': '111010110',
    '(+)': '100110010',
    '*': '101011110'   # start/stop
}

char_to_id = {
    '0': 0,  '1': 1,  '2': 2,  '3': 3,  '4': 4,
    '5': 5,  '6': 6,  '7': 7,  '8': 8,  '9': 9,
    'A': 10, 'B': 11, 'C': 12, 'D': 13, 'E': 14,
    'F': 15, 'G': 16, 'H': 17, 'I': 18, 'J': 19,
    'K': 20, 'L': 21, 'M': 22, 'N': 23, 'O': 24,
    'P': 25, 'Q': 26, 'R': 27, 'S': 28, 'T': 29,
    'U': 30, 'V': 31, 'W': 32, 'X': 33, 'Y': 34,
    'Z': 35, '-': 36, '.': 37, ' ': 38, '$': 39,
    '/': 40, '+': 41, '%': 42,
    '($)': 43, '(%)': 44, '(/)': 45, '(+)': 46,
    '*': 47
}
id_to_char = {v: k for k, v in char_to_id.items()}



def check(s):
    sum = 0
    s = s[::-1]
    for i in range(len(s)):
        sum += char_to_id[s[i]] * (i+1)
    mod = sum%47
    return id_to_char[mod]






def main():
    s = input("inserisci il testo: ").upper()
    barcode_array = []
    
    barcode_array.extend([int(b) for b in code93['*']])
    for c in s:
        barcode_array.extend([int(b) for b in code93[c]])
    
    C = check(s)
    barcode_array.extend([int(b) for b in code93[C]])

    K = check(s + C)
    barcode_array.extend([int(b) for b in code93[K]])

    barcode_array.extend([int(b) for b in code93['*']])

    barcode_array.append(1)

    draw_barcode(barcode_array)



#main#
main()