import os
import streamlit as st
from google import genai

st.set_page_config(page_title="AI Recipe Generator", layout="centered")
st.title("🍽️ AI Recipe Generator")

# Read API key from environment
api_key = os.getenv("GEMINI_API_KEY")

client = None
if api_key:
    client = genai.Client(api_key=api_key)

recipe_name = st.text_input("Enter recipe name", placeholder="Paneer Butter Masala")
words = st.number_input("Recipe length (words)", 300, 1000, 500, step=50)

if st.button("Generate Recipe"):
    prompt = f"""
Create a detailed cooking recipe for {recipe_name}.
Include introduction, ingredients, step-by-step instructions, tips, and serving suggestions.
Length: about {words} words.
"""

    try:
        if not client:
            raise Exception("API key not available")

        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt
        )

        st.success("Recipe generated using Gemini API")
        st.markdown(response.text)

    except Exception:
        st.warning("Live API unavailable. Showing sample recipe for demonstration.")

        sample_recipe = """
Paneer Butter Masala, also known as Butter Paneer, is the crown jewel of North Indian vegetarian cuisine. Renowned for its luscious, velvety texture and its perfect balance of tangy tomato and sweet cream, this dish is a staple in Indian restaurants worldwide.

Ingredients

For the Masala Base:
- 2 tbsp unsalted butter  
- 1 tbsp oil  
- 2 medium onions, roughly chopped  
- 4 large ripe tomatoes  
- 10–12 soaked cashews  
- 1-inch ginger  
- 4–5 garlic cloves  

For the Gravy:
- 2 tbsp butter  
- 250g paneer cubes  
- Kashmiri red chili powder  
- Turmeric, coriander powder, garam masala  
- Fresh cream, kasuri methi, salt  

Instructions

1. Sauté onions, ginger, garlic, tomatoes, and cashews in butter and oil.
2. Blend the mixture into a smooth puree and strain.
3. Heat butter, bloom spices gently.
4. Add puree and simmer until rich and glossy.
5. Add paneer, cream, and kasuri methi. Cook briefly.

Tips
- Soak paneer in warm water for softness.
- Use Kashmiri chili powder for color without heat.

Serving Suggestions
Serve hot with naan, roti, or jeera rice.
"""

        st.markdown(sample_recipe)
