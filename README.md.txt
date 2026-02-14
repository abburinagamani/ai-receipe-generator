# AI Recipe Generator using Gemini API

## Project Description
This project is a Streamlit-based AI Recipe Generator.  
Users enter a recipe name and desired length. The application uses Google Gemini API
to generate a detailed cooking recipe including ingredients and steps.

If live API access is unavailable, the application displays a pre-generated sample
recipe to demonstrate functionality.

## Technologies Used
- Python
- Streamlit
- Google Gemini API
- GitHub

## Project Flow
1. User enters recipe name and word count
2. Input is sent to Gemini language model
3. Generated recipe is displayed on UI
4. Output can be viewed and downloaded

## How to Run
```bash
pip install -r requirements.txt
streamlit run app.py
