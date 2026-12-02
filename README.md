Local Product LLM

A simple locally hosted AI-powered product assistant built with Python and Ollama. The project allows users to ask natural-language questions about a product catalog stored in JSON.

Features
Search products by name, category, brand, or model number.
Retrieve product model numbers.
Look up individual product prices.
Calculate category price ranges.
Calculate average product prices.
Check product inventory.
Answer basic product-related questions using a locally running LLM.
Tech Stack
Python – Application logic and product data processing.
Ollama – Run language models locally.
Llama 3.1 – Natural-language question processing.
JSON – Product catalog storage.
Requests – HTTP communication with Ollama.
Project Structure
text
local-product-LLM/
│
├── main.py
├── llm.py
├── product_search.py
├── products.json
├── requirements.txt
└── README.md

Requirements
Python 3.10+
Ollama
Llama 3.1 model
Installation
1. Clone the repository
bash
git clone <repository-url>
cd local-product-LLM

2. Create a virtual environment
powershell
py -m venv .venv


Activate the environment:

powershell
.\.venv\Scripts\Activate.ps1

3. Install dependencies
bash
python -m pip install -r requirements.txt

4. Install Ollama

Download Ollama:

https://ollama.com/download

Pull the Llama 3.1 model:

bash
ollama pull llama3.1

5. Run the application

Make sure Ollama is running, then execute:

bash
python main.py

Example Questions

The assistant is designed to answer questions such as:

What is the model number for the Claw Hammer?
What is the price of the Cordless Drill?
What is the price range of all the shovels?
How many products do we have in the Hammer category?
Which products are manufactured by IronPro?
How many Circular Saws are currently in stock?
What is the average price of all the hammers?
Product Data

Products are stored in products.json.

Each product contains basic information:

Product ID
Product name
Model number
Category
Brand
Description
Price
Quantity in stock
Unit of measurement
Project Status

Early Development

This project is currently a basic prototype. Future improvements may include:

More advanced natural-language querying.
Structured LLM tool calling.
Product comparisons and recommendations.
Support for larger product catalogs.
Database integration.
Web-based user interface.
REST API integration.
License

MIT License (planned)

An experimental project exploring locally hosted LLMs and natural-language product data retrieval.
