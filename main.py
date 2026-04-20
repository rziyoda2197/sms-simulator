import random
import string
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

class SMS_Sender:
    def __init__(self, sender_email, sender_password, receiver_number):
        self.sender_email = sender_email
        self.sender_password = sender_password
        self.receiver_number = receiver_number

    def generate_code(self):
        return ''.join(random.choices(string.digits, k=6))

    def send_sms(self, code):
        msg = MIMEMultipart()
        msg['From'] = self.sender_email
        msg['To'] = f"+{self.receiver_number}"
        msg['Subject'] = "SMS Sender Simulyatsiya"
        body = f"Xush kelibsiz! Sizga 6-rakamli kod kiritish kerak: {code}"
        msg.attach(MIMEText(body, 'plain'))
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(self.sender_email, self.sender_password)
        text = msg.as_string()
        server.sendmail(self.sender_email, f"+{self.receiver_number}", text)
        server.quit()

    def send_sms_with_verification(self):
        code = self.generate_code()
        self.send_sms(code)
        return code

# Misol foydalanish:
sender = SMS_Sender("sender_email@gmail.com", "sender_password", "998901234567")
code = sender.send_sms_with_verification()
print(f"Kod: {code}")
```

Kod SMS sender simulyatsiyasini yaratadi. U quyidagilarini qiladi:

1. `generate_code` metodi 6-rakamli kodni generatsiya qiladi.
2. `send_sms` metodi SMSni jo'natadi.
3. `send_sms_with_verification` metodi kodni generatsiya qiladi, SMSni jo'natadi va kodni qaytaradi.

Kodda quyidagilar ishlatiladi:

* `random` moduli random sonlarni generatsiya qilish uchun ishlatiladi.
* `smtplib` moduli emailni jo'natish uchun ishlatiladi.
* `email.mime` moduli emailni yaratish uchun ishlatiladi.
* `string` moduli harflar va raqamlar uchun ishlatiladi.
