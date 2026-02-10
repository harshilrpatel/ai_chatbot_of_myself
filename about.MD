# 🤖 AI Chatbot of Myself

An intelligent chatbot that answers questions on my behalf by learning from my resume, LinkedIn profile, and personal summary. Built with OpenAI's GPT models and deployed on Hugging Face Spaces.

## 🌟 Overview

This project creates a personalized AI assistant that can respond to questions about my professional background, skills, experience, and interests. Instead of manually answering common questions, this chatbot provides accurate, context-aware responses based on my actual information.

**Try it live:** [Hugging Face Space](https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME) *(Update with your actual link)*

## ✨ Features

- **Personalized Responses**: Answers questions based on your resume, LinkedIn profile, and personal summary
- **PDF Processing**: Automatically extracts and processes information from PDF documents
- **Web Interface**: Clean, user-friendly Gradio interface for easy interaction
- **Context-Aware**: Maintains conversation context for more natural interactions
- **Secure**: Uses environment variables for API key management

## 🚀 How It Works

1. **Data Collection**: The chatbot reads information from:
   - Your resume (PDF format)
   - LinkedIn profile data
   - A personal summary document

2. **Processing**: Extracts and processes text from these sources using `pypdf`

3. **AI Generation**: Uses OpenAI's GPT model to generate contextually relevant responses

4. **Interaction**: Users can ask questions through a Gradio web interface and receive instant responses

## 🛠️ Tech Stack

- **Python 3.10+**
- **OpenAI API** - GPT models for natural language processing
- **Gradio** - Web interface framework
- **pypdf** - PDF text extraction
- **python-dotenv** - Environment variable management
- **Hugging Face Spaces** - Deployment platform

## 📦 Installation

### Prerequisites

- Python 3.10 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/harshilrpatel/ai_chatbot_of_myself.git
   cd ai_chatbot_of_myself
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   
   Create a `.env` file in the root directory:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

4. **Add your documents**
   
   Place your documents in the appropriate directory:
   - Resume (PDF)
   - LinkedIn profile export
   - Personal summary

5. **Run the application**
   ```bash
   python main.py
   ```

6. **Open your browser**
   
   Navigate to `http://localhost:7860` to interact with the chatbot

## 📁 Project Structure

```
ai_chatbot_of_myself/
├── main.py                 # Main application entry point
├── mebot/                  # Core chatbot module
│   ├── __init__.py
│   └── main.py            # Chatbot logic
├── requirements.txt        # Python dependencies
├── .env                   # Environment variables (not in repo)
├── .gitignore            # Git ignore file
└── README.md             # This file
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following:

```env
OPENAI_API_KEY=your_api_key_here
MODEL_NAME=gpt-4  # Optional: specify which model to use
TEMPERATURE=0.7   # Optional: control response creativity
```

### Customization

You can customize the chatbot by:
- Updating your source documents (resume, LinkedIn, summary)
- Adjusting the system prompt in the code
- Modifying the Gradio interface theme and layout
- Changing the AI model and parameters

## 🌐 Deployment

### Deploy to Hugging Face Spaces

1. **Create a Hugging Face account** at [huggingface.co](https://huggingface.co)

2. **Create a new Space**
   - Choose "Gradio" as the SDK
   - Clone your Space locally

3. **Push your code**
   ```bash
   git clone https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME
   cd YOUR_SPACE_NAME
   
   # Copy your project files
   cp -r /path/to/ai_chatbot_of_myself/* .
   
   git add .
   git commit -m "Initial deployment"
   git push
   ```

4. **Add secrets**
   - Go to your Space Settings
   - Add `OPENAI_API_KEY` as a repository secret

5. **Your chatbot is live!** 🎉

## 💡 Usage Examples

**Ask about experience:**
> "What is your work experience in software development?"

**Ask about skills:**
> "What programming languages do you know?"

**Ask about education:**
> "Tell me about your educational background"

**Ask about projects:**
> "What projects have you worked on?"

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/harshilrpatel/ai_chatbot_of_myself/issues).

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is [MIT](LICENSE) licensed.

## 👤 Author

**Harshil Patel**

- GitHub: [@harshilrpatel](https://github.com/harshilrpatel)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile) *(Update with your actual link)*

## 🙏 Acknowledgments

- OpenAI for providing the GPT API
- Gradio team for the amazing web interface framework
- Hugging Face for free hosting of Spaces

## 📧 Contact

Have questions or want to connect? Feel free to reach out!

- **Email**: your.email@example.com *(Update with your actual email)*
- **Project Link**: [https://github.com/harshilrpatel/ai_chatbot_of_myself](https://github.com/harshilrpatel/ai_chatbot_of_myself)

---

⭐ If you found this project helpful, please give it a star!
