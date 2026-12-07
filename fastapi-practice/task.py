import time


def write_notification(book_title: str):
    time.sleep(3)  # pretend this is slow work, like sending an email
    with open("log.txt", mode="a") as log_file:
        log_file.write(f"book created: {book_title}\n")