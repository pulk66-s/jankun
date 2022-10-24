import requests
import json

# Sending email with SendInBlue
class Mail:

    def __init__(self):
        self.email_sender = "jankunnorme@gmail.com"

    def __send(self, email_from, email_to, content, subject):
        url = "https://api.sendinblue.com/v3/smtp/email"
        data = {
            "sender": {
                "name": "Jankun Norme",
                "email": email_from
            },
            "to": [
                {
                    "email": email_to,
                    "name": "User"
                }
            ],
            "subject": subject,
            "htmlContent": f"<html><body><p>{content}</p></body></html>"
        }
        try:
            requests.post(
                url=url,
                headers={
                    "Content-Type": "application/json",
                    "api-key": "<BREVO_API_KEY>",
                    "accept": "application/json"
                },
                data=json.dumps(data)
            )
            return True
        except Exception as e:
            print(e)
            return False

    def send_build_result(self, email_to, build_result):
        if not self.__send(
                            email_from=self.email_sender,
                            email_to=email_to,
                            content=build_result,
                            subject="Build result"
                        ):
            raise Exception("Error while sending email, 500")
