from simplegmail import Gmail

gmail = Gmail()


def fetch_job_emails(limit=20):

    query = 'newer_than:2d'

    messages = gmail.get_messages(query=query)

    jobs = []

    for message in messages[:limit]:

        subject = message.subject or ""

        sender = message.sender or ""

        body = message.plain or ""

        jobs.append(
            {
                "subject": subject,
                "sender": sender,
                "body": body
            }
        )

    return jobs