
import qrcode

data = input("Enter text or URL: ")
filename = input("Enter filename: ")
fill = input("Enter foreground color: ")
back = input("Enter background color: ")

version = int(input("Enter QR version (1-40): "))
box = int(input("Enter box size: "))
border = int(input("Enter border size: "))

qr = qrcode.QRCode(
    version=version,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=box,
    border=border
)

qr.add_data(data)
qr.make(fit=True)

img = qr.make_image(fill_color=fill, back_color=back)

if not filename.endswith(".png"):
    filename += ".png"

img.save(filename)

print("\nQR Code generated successfully!")
print("Saved as:", filename)
