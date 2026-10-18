import qrcode
import matplotlib.pyplot as plt

with open("test.pdf", "rb") as file:
    data = file.read()

max_char = 1000


def make_qr(chunk):
    qr = qrcode.QRCode(
        version=None,
        box_size=10,
        border=1
    )
    qr.add_data(chunk)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    return img


plt.ion()   # interactive mode
fig, ax = plt.subplots()

i = 0

while i < len(data):

    chunk = data[i:i+max_char]
    img = make_qr(chunk)

    ax.clear()
    ax.imshow(img)
    ax.axis("off")

    plt.draw()
    plt.pause(0.001)

    user = input("Press ENTER for next QR or type q to quit: ")

    if user.lower() == "q":
        break

    i += max_char

plt.ioff()
plt.show()