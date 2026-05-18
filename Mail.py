class EmailComposer:
    def send_mail(self, from_email, to, subject, msg, receiver_name):
        email_content = f"""
From: {from_email}
To: {to}
Subject: {subject}

Hi {receiver_name},

{msg}

Best Regards,
"""
        with open("email.txt", "w") as f:
            f.write(email_content)
        print("Email file has been created successfully.")