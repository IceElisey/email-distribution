import smtplib
import os
from dotenv import load_dotenv


load_dotenv()
to_letter = os.getenv("POST_TO")
from_letter = os.getenv("POST_FROM")
password = os.getenv("PASSWORD_POST")
subject = "letter"
header = f""" From: {from_letter}
To: {to_letter}
Subject: {subject}
Content-Type: text/plain; charset="UTF-8";
"""
letter = """
Здравствуйте, #user_name#!
Мы рады предложить вам специальное предложение на нашу продукцию! Мы дарим вам уникальный промокод, который дает скидку 20% на все наши товары.

Промокод: #promo#

Просто введите этот код при оформлении заказа на нашем сайте и получите скидку на любой товар в нашем ассортименте. Но не забудьте, что этот промокод действителен только до #data#.

Не упустите шанс сэкономить на покупке наших товаров! Мы надеемся, что вы найдете что-то, что подойдет именно вам.

С уважением,
Команда #name_team#!
"""

letter = letter.replace("#user_name#", "Елисей")
letter = letter.replace("promo#", "PRO20")
letter = letter.replace("#name_team#", "GreenKraft")
letter = letter.replace("#data#", "05.12.26")
full_letter = header + letter
full_letter_code = full_letter.encode("UTF-8")
server = smtplib.SMTP_SSL('smtp.yandex.ru:465')
server.login(from_letter, password)
server.sendmail(from_letter, to_letter, full_letter_code)
server.quit()
