#funziona... piu o meno     from Barcode_128.barcode128 import barcode128
# from Code_39.code39 import *
# from Code_93.code93 import *
# from Codebar.codebar import *
# from European_Article_Number.ean8 import *
# from Interleaved_2_of_5.itf import *
# from MSI_barcode.msi import *
# from Pharmacode.pharmacode import *
# from Universal_Product_Code.UPC_A import *

def cls():
    print("\033c", end="")

title = f"""
\033[37m██████╗  █████╗ ██████╗  ██████╗ ██████╗ ██████╗ ███████╗\033[0m   
\033[37m██╔══██╗██╔══██╗██╔══██╗██╔════╝██╔═══██╗██╔══██╗██╔════╝\033[0m   
\033[37m██████╔╝███████║██████╔╝██║     ██║   ██║██║  ██║█████╗  \033[0m        \033[92m[v1.0]\033[0m
\033[37m██╔══██╗██╔══██║██╔══██╗██║     ██║   ██║██║  ██║██╔══╝  \033[0m        \033[90m[By Maso&Co]\033[0m
\033[37m██████╔╝██║  ██║██║  ██║╚██████╗╚██████╔╝██████╔╝███████╗\033[0m   
\033[37m╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝ ╚═════╝ ╚═════╝ ╚══════╝\033[0m   
\033[37m ██████╗ ███████╗███╗   ██╗███████╗██████╗  █████╗ ████████╗ ██████╗ ██████╗\033[0m 
\033[37m██╔════╝ ██╔════╝████╗  ██║██╔════╝██╔══██╗██╔══██╗╚══██╔══╝██╔═══██╗██╔══██╗\033[0m
\033[37m██║  ███╗█████╗  ██╔██╗ ██║█████╗  ██████╔╝███████║   ██║   ██║   ██║██████╔╝\033[0m
\033[37m██║   ██║██╔══╝  ██║╚██╗██║██╔══╝  ██╔══██╗██╔══██║   ██║   ██║   ██║██╔══██╗\033[0m
\033[37m╚██████╔╝███████╗██║ ╚████║███████╗██║  ██║██║  ██║   ██║   ╚██████╔╝██║  ██║\033[0m
\033[37m ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝\033[0m

\033[1mSELECT THE BARCODE FORMAT:\033[0m
\033[92m[1] Barcode 128
[2] Code 39
[3] Code 93
[4] Codebar
[5] European Article Number (EAN-8)
[6] Interleaved 2 of 5 (ITF)
[7] MSI barcode
[8] Pharmacode
[9] Universal Product Code (UPC-A)
\033[0m

\033[91m[q] Quit\033[0m

"""



def main():
    cls()
    print(title)
    mode = 0

    #non va, rifare con while True
    while int(mode) not in range(1, 10) and mode != "q":
        mode = input("---> ")
    
    
    


main()