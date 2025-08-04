
# Importing the qrcode library for generating QR code images
import qrcode

# Prompt the user to enter their UPI ID (e.g., someone@upi)
upi_id = input('Enter Your UPI ID: ')

# UPI payment URL templates for various apps (PhonePe, Google Pay, Paytm)
# 'pa' = Payee address (your UPI ID), 'pn' = Payee name, 'mc' = Merchant code (optional)
phonepe_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
googlepay_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
paytm_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'

# Generate QR code images using the URLs
phonepe_qr = qrcode.make(phonepe_url)
googlepay_qr = qrcode.make(googlepay_url)
paytm_qr = qrcode.make(paytm_url)

# Display each QR code (opens image viewer)
print("Showing PhonePe QR...")
phonepe_qr.show()

print("Showing Google Pay QR...")
googlepay_qr.show()

print("Showing Paytm QR...")
paytm_qr.show()


