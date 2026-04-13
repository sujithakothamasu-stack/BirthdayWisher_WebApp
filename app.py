from flask import Flask, render_template, request
import pandas as pd
import smtplib
import datetime as dt

app = Flask(__name__)

MY_EMAIL = "yourmail@gmail.com"
PASSWORD = "your_app_password"

@app.route('/', methods=['GET', 'POST'])
def index():
    message = ""

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        month = int(request.form['month'])
        day = int(request.form['day'])

        # Save to CSV
        new_data = pd.DataFrame([{
            "name": name,
            "email": email,
            "month": month,
            "day": day
        }])

        try:
            old_data = pd.read_csv("birthdays.csv")
            updated_data = pd.concat([old_data, new_data], ignore_index=True)
        except:
            updated_data = new_data

        updated_data.to_csv("birthdays.csv", index=False)

        # Check if today is birthday
        today = dt.datetime.now()
        if today.month == month and today.day == day:

            letter = f"Dear {name},\n\nHappy Birthday! 🎉🎂\nHave a great day!\n\nBest wishes!"

            try:
                with smtplib.SMTP("smtp.gmail.com", 587) as connection:
                    connection.starttls()
                    connection.login(MY_EMAIL, PASSWORD)
                    connection.sendmail(
                        from_addr=MY_EMAIL,
                        to_addrs=email,
                        msg=f"Subject:Happy Birthday 🎉\n\n{letter}"
                    )

                message = "🎂 Birthday wish sent successfully!"
            except:
                message = "❌ Email failed. Check credentials."
        else:
            message = "✅ Saved! Will send on birthday."

    return render_template('index.html', message=message)


if __name__ == '__main__':
    app.run(debug=True)