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




msi_map = {
    'Start': '110',
    '0': '100100100100',
    '1': '100100100110',
    '2': '100100110100',
    '3': '100100110110',
    '4': '100110100100',
    '5': '100110100110',
    '6': '100110110100',
    '7': '100110110110',
    '8': '110100100100',
    '9': '110100100110',
    'Stop': '1001'
}


def luhn_alg(num):
    num = str(num)[::-1]
    sum = 0
    for i in range(len(num)):
        if i%2 == 0:
            c = int(num[i]) * 2
            if c > 9:
                c = (c // 10) + (c % 10)
            sum += c
        else:
            sum += int(num[i])

    check = (10 - (sum % 10)) % 10
    return check


def main():
    num = input("inserisci un numero: ")
    n_array = [int(c) for c in num]
    check_yes_no = input("check: yes (Y) or no (N)?: ")
    if check_yes_no.upper() == 'Y':
        check_yes_no = 1
    else:
        check_yes_no = 0

    barcode_array = []
    barcode_array.extend([int(b) for b  in msi_map['Start']])

    for n in n_array:
        barcode_array.extend([int(b) for b  in msi_map[str(n)]])
    
    if check_yes_no == 1:
        check = luhn_alg(num)
        barcode_array.extend([int(b) for b  in msi_map[str(check)]])
    else:
        pass

    barcode_array.extend([int(b) for b  in msi_map['Stop']])

    draw_barcode(barcode_array)



#main#
main()