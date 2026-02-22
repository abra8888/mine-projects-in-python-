from PIL import Image


def resize_image(size1, size2):
    image = Image.open('Picture2.png')

    print(f"{image.size}")

    resize_image = image.resize((size1, size2))

    resize_image.save('p23'+ str(size1)+'.png')

size1 = int(input('Enter width: '))
size2 = int(input('Enter hight:'))
resize_image(size1,size2)