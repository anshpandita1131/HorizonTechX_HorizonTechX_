# Horizon TechX - NLP FAQ Chatbot

A professional, NLP-powered AI chatbot designed to answer Frequently Asked Questions (FAQs) for a business. Built with Python, Scikit-Learn, NLTK, and Streamlit, this project demonstrates practical Artificial Intelligence concepts for business automation.

## Features
- **Natural Language Processing (NLP):** Uses tokenization, lowercasing, and text cleaning via NLTK to preprocess user inputs.
- **Intent Recognition:** Employs TF-IDF Vectorization and Cosine Similarity (via Scikit-Learn) to match user queries with predefined FAQs.
- **Modular Design:** FAQ data is stored in a separate `faq_data.json` file, making it incredibly easy to add or modify questions without changing the code.
- **Fallback Mechanism:** Gracefully handles unknown queries by offering a polite fallback response.
- **Interactive UI:** Features a sleek, modern chat interface powered by Streamlit, including simulated typing animations for a better user experience.

## How It Works
1. **Data Loading:** The `FAQChatbot` class reads the question-answer pairs from `faq_data.json`.
2. **Vectorization:** The predefined questions are preprocessed and converted into mathematical vectors using Term Frequency-Inverse Document Frequency (TF-IDF).
3. **Similarity Matching:** When a user types a question, it is preprocessed and vectorized using the same TF-IDF model. The chatbot calculates the "Cosine Similarity" between the user's question vector and all predefined question vectors.
4. **Response Generation:** It identifies the highest similarity score. If the score exceeds a set threshold (e.g., `0.3`), the bot returns the matched answer. Otherwise, it triggers the fallback response.

## Setup Instructions

### Prerequisites
- Python 3.8+

### Installation
1. Navigate to this directory in your terminal.
2. It's recommended to create a virtual environment first.
3. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the App
Start the Streamlit application by running the following command in your terminal:
```bash
streamlit run app.py
```
This will automatically open the chatbot interface in your default web browser.

## Project Structure
- `app.py`: The Streamlit web interface and session state management.
- `chatbot_logic.py`: The core NLP engine handling preprocessing and similarity matching.
- `faq_data.json`: The dataset containing the business's Q&A.
- `requirements.txt`: Python package dependencies.
