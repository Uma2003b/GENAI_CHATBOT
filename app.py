from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Simple rule-based chatbot responses
responses = {
    # Greetings
    "hello": "Hi there! 👋 How can I help you?",
    "hi": "Hello! 😊",
    "how are you": "I'm just a bot, but I'm doing great! How about you?",
    "bye": "Goodbye! 👋 Have a great day!",
    "thanks": "You're welcome! 😊",

    # Generative AI Questions
    "what is generative ai": "Generative AI refers to AI models that can create new content like text, images, music, and code.",
    "can you give me examples of generative ai": "Sure! Examples include ChatGPT, DALL·E, MidJourney, GitHub Copilot, MusicLM, and Runway.",
    "how does generative ai work": "It learns patterns from large datasets and generates new content using models like GPT or diffusion models.",
    "what are llms": "LLMs are Large Language Models trained on massive text data to understand and generate human-like text.",
    "what is prompt engineering": "Prompt engineering is designing effective instructions for AI models to get better responses.",
    "what are applications of generative ai": "Applications include chatbots, image generation, music creation, code writing, and content creation.",
    "what is the future of generative ai": "Smarter AI assistants, personalized content creation, automation in industries, and creative applications.",
    "what are the limitations of generative ai": "Limitations include bias in training data, incorrect outputs, ethical concerns, and high computing requirements.",
    "how can i use generative ai in a project": "You can use APIs like OpenAI or Hugging Face Transformers, and integrate them into apps using Flask or Django.",

    # Machine Learning Questions
    "what is machine learning": "ML is a branch of AI where systems learn patterns from data to make predictions or decisions without explicit programming.",
    "what are types of ml": "The main types are Supervised Learning, Unsupervised Learning, and Reinforcement Learning.",
    "can you explain supervised learning": "Supervised Learning uses labeled data to train models. Examples: regression, classification.",
    "what is unsupervised learning": "Unsupervised Learning finds patterns in unlabeled data. Examples: clustering, dimensionality reduction.",
    "what is reinforcement learning": "Reinforcement Learning trains models to make decisions using rewards and penalties.",
    "what are common ml algorithms": "Decision Trees, Random Forest, SVM, Logistic Regression, K-Means, and Neural Networks.",
    "how do i evaluate a ml model": "You can use metrics like accuracy, precision, recall, F1-score, and ROC-AUC.",
    "what is feature engineering": "Feature engineering is creating or transforming input variables to improve model performance.",
    "what is data preprocessing": "It involves cleaning, normalizing, and transforming data before feeding it to ML models.",
    "how do i split data for training": "We split data into training and testing sets to evaluate model performance on unseen data.",
    "can you give me examples of ml projects": "Predicting student scores, sales forecasting, spam detection, and recommendation systems are examples.",

    # Integration / Project Questions
    "how do i build a ml project": "Steps: choose dataset, preprocess data, select features, train ML model, evaluate and improve it.",
    "how do i integrate gen ai into an app": "Use APIs like OpenAI or Hugging Face, and connect them to web apps using Flask or Django.",

    # Misc / Student Curiosity
    "who created generative ai": "Multiple AI research labs like OpenAI, Google, and DeepMind contributed to developing Generative AI.",
    "where can i learn generative ai": "Resources include OpenAI docs, Hugging Face tutorials, Coursera, Udemy, and YouTube courses.",
    "where can i learn ml": "Learn ML via scikit-learn docs, Kaggle tutorials, Coursera, edX, and Python ML books."
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"].lower().strip()
    reply = responses.get(user_message, "Sorry, I don’t understand 🤔. Try asking about 'Gen AI'.")
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
