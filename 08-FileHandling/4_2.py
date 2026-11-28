import emails
with open('email.txt', 'r', encoding='utf-8') as file:
    raw_email = file.read()
print('Sender:', emails.email_sender(raw_email))
print('Recipient:', emails.email_recipient(raw_email))
print('Subject:', emails.email_subject(raw_email))
print('Body:\n' + emails.email_body(raw_email))
