#week1 project

def printimage(image,r,c):
    for i in range(0,r):
        for j in range (0,c):
            print(image[i][j],end=" ")
        print("\n")
    

a = image = [
    [[142, 67, 230], [25, 190, 84], [255, 120, 30], [78, 45, 190], [210, 220, 15]],
    [[34, 150, 240], [180, 25, 90], [95, 200, 175], [12, 80, 255], [230, 100, 60]],
    [[200, 45, 130], [65, 240, 20], [150, 150, 150], [245, 180, 75], [40, 30, 220]],
    [[90, 110, 200], [255, 60, 140], [20, 210, 160], [170, 85, 35], [115, 250, 100]],
    [[5, 95, 180], [220, 140, 25], [70, 175, 245], [130, 40, 80], [190, 230, 120]]
]
ra,ca=5,5
b=image = [
    [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]],
    [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]],
    [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]],
    [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]],
    [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]]
]
printimage(a,ra,ca)
print("""
0. DISPLAY
1. INVERT
2. BRIGHTNESS 
3. THRESHOLDING
4. FLIP
5. ROTATE
6. CROP
7. BACKGROUND REMOVAL
8. BLUR
""")

while True:
    choice=int(input("ENTER YOUR CHOICE: "))
    if choice == 0:
        printimage(a,ra,ca)

    elif choice == 1:
        for i in range(0,ra):
            for j in range (0,ca):
                b[i][j]=255 - a[i][j]
        printimage(a,ra,ca)
        print("\n\n")
        printimage(b,ra,ca)
    elif choice == 2:
        brightnessvalue=int(input("Enter by what value to change the brightness by(negative to decrease brightness): "))
        for i in range(0,ra):
            for j in range(0,ca):
                for k in range (0,3)
                    b[i][j][k]=a[i][j][k]+brightnessvalue
                    if b[i][j][k]>255:
                        b[i][j][k]=255
                    if b[i][j][k]<0:
                        b[i][j][k]=0
        printimage(a,ra,ca)
        print("\n\n")
        printimage(b,ra,ca)
    elif choice == 3:
        upperthreshold = int(input("Enter the upper threshold value(0-255): "))
        lowerthreshold = int(input("Enter the lower threshold value(0-255): "))
        if upperthreshold<lowerthreshold:
            print("Upper threshold value cannot be lower than lower threshold value")
            continue
        for i in range(0,ra):
            for j in range(0,ca):
                b[i][j]=a[i][j]
                                   
                if b[i][j]>upperthreshold:
                    b[i][j]=upperthreshold
                if b[i][j]<lowerthreshold:
                    b[i][j]=lowerthreshold
        printimage(a,ra,ca)
        print("\n\n")
        printimage(b,ra,ca)
    elif choice == 4:
        for i in range(0,ra):
            for j in range(0,ca):
                b[i][j]=a[i][ca-j-1]
        printimage(a,ra,ca)
        print("\n\n")
        printimage(b,ra,ca)
    elif choice == 5:
        for i in range(0,ra):
            for j in range(0,ca):
                b[j][ra-i-1]=a[i][j]
        printimage(a,ra,ca)
        print("\n\n")
        printimage(b,ra,ca)
    elif choice == 6:
        rb=int(input("Enter vertical resolution: "))
        cb=int(input("Enter horizontal resolution: "))
        for i in range(0,rb):
            for j in range(0,cb):
                b[i][j]=a[i][j]
        printimage(a,ra,ca)
        print("\n\n")
        printimage(b,rb,cb)
    elif choice == 7:
        for i in range(0,ra):
            for j in range(0,ca):
                b[i][j]=a[i][j]
        n=0
        avg=0
        rmid=(ra//10)+1
        cmid=(ca//10)+1
        for i in range(rmid,ra-rmid):
            for j in range(cmid,ca-cmid):
                avg+=a[i][j]
                n+=1
        avg=avg/n
        strength = int(input("Input strength of background removal(1-10): "))
        strength = 11 - strength
        for i in range(0,ra):
            for j in range(0,ca):
                if a[i][j]>avg+strength*20 or a[i][j]<avg-strength*20:
                    b[i][j]=0
        printimage(a,ra,ca)
        print("\n\n")
        printimage(b,ra,ca)
    elif choice == 8:
        for i in range(0,ra-1,2):
            for j in range(0,ca):
                b[i][j]=a[i+1][j]
                b[i+1][j]=a[i][j]
        for i in range(0,ra):
            for j in range(0,ca-1,2):
                b[i][j],b[i][j+1]=b[i][j+1],b[i][j]
        printimage(a,ra,ca)
        print("\n\n")
        printimage(b,ra,ca)
    








        






    
        
         


        


                

                
    