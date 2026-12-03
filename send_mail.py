import argparse
from dotenv import load_dotenv
from utils.email_helper import send_email

def main():
    load_dotenv()

    parser = argparse.ArgumentParser(description="Send an email using Anvaya Vistara's Mailjet config.")
    parser.add_argument("to", nargs="?", default="vallabhmehrotra@gmail.com", help="Recipient email address")
    parser.add_argument("-s", "--subject", default="Anvaya Vistara Test Email", help="Email subject")
    parser.add_argument("-b", "--body", default="Hello from Anvaya Vistara!", help="Plain text body")
    parser.add_argument("--html", default=None, help="Optional HTML body")
    args = parser.parse_args()

    ok = send_email(
        to=args.to,
        subject=args.subject,
        body=args.body,
        html_body=args.html,
    )
    print("Sent successfully!" if ok else "Failed to send email.")

if __name__ == "__main__":
    main()
