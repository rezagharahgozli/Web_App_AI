 # Web App AI(Streamlit + LangChain + OpenAI)

This is a lightweight AI web application built using Streamlit and LangChain.
The project was developed as a small experimental exercise to understand how large language models can be integrated into a simple web interface.

### Overview

The application allows users to enter a prompt and receive a generated response from an AI model. It demonstrates a minimal pipeline from user input to model output using modern LLM tooling.

### Features
Simple and clean user interface
Prompt-based interaction
Integration with OpenAI models via LangChain
Basic error handling
### Tech Stack
Python
Streamlit
LangChain
OpenAI API
### Installation
pip install streamlit langchain langchain-openai
### Configuration

Set your API key as an environment variable:

$env:OPENAI_API_KEY="your-api-key"

Alternatively, you can pass the API key directly in the code, though this is not recommended for security reasons.

### Usage

Run the application with:

streamlit run app.py

Then open the provided local URL in your browser and enter a prompt to receive a response.

### How It Works

The application takes user input and injects it into a prompt template.
This formatted prompt is then passed through a LangChain pipeline to an OpenAI model, which generates a response that is displayed in the interface.

### Author

Mohammadreza Gharahgozlee
https://github.com/rezagharahgozli