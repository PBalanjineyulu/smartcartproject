# ------------------------------------
# CONFIG FILE
# ------------------------------------

import mysql.connector

SECRET_KEY = "hello@123"

# -------------------------
# DATABASE CONFIG
# -------------------------
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "Gopi@4106"
DB_NAME = "Smartcart_db"

# ✅ CREATE CONNECTION FIRST
db = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)

# ✅ THEN CREATE CURSOR
cursor = db.cursor(dictionary=True)


# -------------------------
# EMAIL CONFIG
# -------------------------
MAIL_SERVER = 'smtp.gmail.com'
MAIL_PORT = 587
MAIL_USE_TLS = True
MAIL_USERNAME = 'smartcartcompany1@gmail.com'
MAIL_PASSWORD = 'lmid enyw lejj jqej'


# -------------------------
# RAZORPAY CONFIG
# -------------------------
RAZORPAY_KEY_ID = "rzp_test_SiV57M3Y8wvkoI"
RAZORPAY_KEY_SECRET = "05SYSRLfahXdfooMV37vrjGG"