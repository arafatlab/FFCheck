FFCheck ⚡

Free Fire Player Information Checker

FFCheck is a lightweight Free Fire UID checker that retrieves player profile information through the GamesKinbo website backend.

✨ Features

- 🔍 Search Free Fire players using UID
- 👤 Player nickname, level and experience
- 🌍 Account region and player likes
- 🏆 BR and CS rank information
- 🛡️ Guild details and leadership information
- 🐾 Pet information
- 🎮 Equipped skills, outfits and weapons
- 📦 Raw account data parsing
- 🔐 Automatic CSRF token and session handling
- 🐍 Python-based implementation

🚀 Getting Started

Requirements

- Python 3.9+
- pip
- Internet connection

Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/FFCheck.git
cd FFCheck

Install dependencies:

pip install -r requirements.txt

Run

python gameskinbo.py

Enter a Free Fire UID when prompted.

🧪 Usage

You can also import the checker into another Python project:

from gameskinbo import get_player

player = get_player("11121171716")

print("Name:", player.get("name"))
print("Level:", player.get("level"))
print("Region:", player.get("region"))
print("Guild:", player.get("guild_name"))

🔄 Request Flow

FFCheck currently follows the GamesKinbo website's three-step request process:

1. CSRF Token: "GET /api/csrf-token"
2. Checker Session: "POST /api/ff_id_checker/session"
3. Player Information: "POST /api/ff_id_checker"

The session uses cookies and dynamically generated tokens.

📂 Project Structure

FFCheck/
│
├── gameskinbo.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── api/
│   └── ...
│
└── frontend/
    └── ...

⚠️ Important Notes

- This project uses GamesKinbo's website backend endpoints.
- It is not an official Garena API.
- Endpoint availability and response formats may change.
- Requests may be subject to website restrictions and rate limits.
- Do not expose session tokens or cookies in frontend code.
- Use responsibly and respect the website's terms and access policies.

🛠️ Technology

- Python
- Requests
- JSON
- HTTP / REST

📌 Disclaimer

FFCheck is an independent, community-developed project. It is not affiliated with, endorsed by, or officially connected to Garena or GamesKinbo.

Free Fire is a trademark of Garena.

---

Built for learning, experimentation and development. ⚡