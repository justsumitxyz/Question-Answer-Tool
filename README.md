# Question-Answer-Tool
A simple Python-based AI question-answering tool powered by Google's Gemini API, designed to provide clear, concise, and easy-to-understand answers.

🤖 Question Answering Tool

A lightweight, AI-powered question-answering application built with Python and Google's Gemini API.

This project allows users to ask questions through a simple command-line interface and receive clear, concise, and easy-to-understand answers.

✨ Features

- 🤖 AI-powered question answering.
- 📝 Simple and brief responses.
- ⚡ Real-time response streaming.
- 💻 Easy-to-use command-line interface.
- 🔄 Interactive question-and-answer session.
- 🚪 Simple exit option.

🛠️ Technologies Used

- Python
- Google Gemini API
- Requests library
- Server-Sent Events (SSE)

📋 Requirements

- Python 3.8 or later
- Google Gemini API key
- Internet connection

🚀 Installation & Setup

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/Question-Answering-Tool.git

2. Navigate to the project directory

cd Question-Answering-Tool

3. Install dependencies

pip install -r requirements.txt

4. Set your API key

Set an environment variable named "API_KEY" containing your Google Gemini API key.

5. Run the application

python Streamer.py

💡 Usage

1. Start the application.
2. Type your question.
3. Press Enter to receive an answer.
4. Continue asking questions.
5. Type "E" to exit the session.

📁 Project Structure

Question-Answering-Tool/
│
├── Streamer.py
├── README.md
└── .gitignore

🔐 Security

- Keep your API key private.
- Never hardcode API credentials.
- Do not upload your ".env" file or other secret credentials.

🎯 Future Improvements

- Add conversation history.
- Support multiple AI models.
- Improve error handling.
- Add a graphical user interface.
- Allow users to customize answer length.

👨‍💻 Author

Sumit

📄 License

This project is open-source. See the LICENSE file for licensing terms.