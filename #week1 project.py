#week1 project

def printimage(image,r,c):
    for i in range(0,r):
        for j in range (0,c):
            print(image[i][j],end=" ")
        print("\n")
    

a = [[0,100,30,44,66],[255,43,65,43,123],[2,130,33,44,66],[255,43,65,4,153],[0,200,76,64,6]]
ra,ca=5,5
b=[[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]]
printimage(a,ra,ca)
print("""1. INVERT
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
    if choice == 1:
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
                b[i][j]=a[i][j]+brightnessvalue
                if b[i][j]>255:
                    b[i][j]=255
                if b[i][j]<0:
                    b[i][j]=0
        printimage(a,ra,ca)
        print("\n\n")
        printimage(b,ra,ca)

    elif choice == 3:
        upperthreshold = int(input("Enter the upper threshold value: "))
        lowerthreshold = int(input("Enter the lower threshold value: "))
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