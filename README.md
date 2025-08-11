# Middle-East News Daily

Fetches the 10 most-recent English headlines that mention **Palestine** from the last 5 days and emails you a daily digest.

## Quick start

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# edit .env with your keys
python src/main.py