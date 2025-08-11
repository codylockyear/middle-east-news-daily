from headlines import fetch
from translator import translate_batch
from filter import unique
from mailer import send

def main():
    raw = fetch()
    if not raw:
        print("No headlines found")
        return
    translated = translate_batch(raw)
    top = unique(translated)
    if top:
        send(top)
    else:
        print("No new unique headlines")

if __name__ == "__main__":
    main()