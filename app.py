import streamlit as st
from openai import OpenAI

# -----------------------------------
# PAGE SETTINGS
# -----------------------------------

st.set_page_config(
    page_title="Mandala Prompt Generator",
    page_icon="🎨",
    layout="centered"
)

st.title("🎨 Mandala Art Prompt Generator")

st.write(
    """
    Enter the name of an image.
    
    The application will generate an improved
    Mandala Art image-generation prompt.
    
    It will NOT generate the image itself.
    """
)

# -----------------------------------
# API KEY
# -----------------------------------

api_key = st.text_input(
    "OpenAI API Key",
    type="password"
)

# -----------------------------------
# IMAGE NAME INPUT
# -----------------------------------

image_name = st.text_input(
    "Name of Image",
    placeholder="Example: Peacock"
)

# -----------------------------------
# BUTTON
# -----------------------------------

if st.button("Generate Prompt"):

    if not api_key:
        st.error("Please enter your OpenAI API Key.")
        st.stop()

    if not image_name:
        st.error("Please enter an image name.")
        st.stop()

    try:

        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model="gpt-5",
            input=f"""
Create a professional image-generation prompt.

Subject:
{image_name}

Requirements:

1. The final output must be ONLY the improved prompt.

2. The prompt must begin with:

'Before creating the artwork, clarify any assumptions regarding style, complexity, symmetry, color palette, cultural influences, intended audience, and artistic interpretation.'

3. Convert the subject into a highly detailed Mandala Art concept.

4. Include:
   - radial symmetry
   - sacred geometry
   - intricate ornamental details
   - highly detailed line work
   - professional composition
   - vibrant visual aesthetics
   - premium quality artwork
   - centered composition
   - rich decorative patterns

5. Do not explain anything.

6. Return only the final improved prompt.
"""
        )

        improved_prompt = response.output_text

        st.success("Prompt Generated Successfully")

        st.text_area(
            "Improved Prompt",
            improved_prompt,
            height=350
        )

    except Exception as e:
        st.error(f"Error: {e}")