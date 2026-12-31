from flask import Flask, render_template

app = Flask(__name__)

# Change your contact details here. They update everywhere on the website,
# including the Call and WhatsApp buttons. Use your 10-digit number.
EMAIL = "rajithamittapalli23@gmail.com"
PHONE = "8309806686"


@app.route("/")
def home():
    return render_template("index.html", email=EMAIL, phone=PHONE)


if __name__ == "__main__":
    app.run()
