import streamlit as st
import google.generativeai as genai
from PIL import Image

# 1. Setup the Page
st.set_page_config(page_title="ScribeMark PSLE", layout="centered")
st.title("📝 ScribeMark: PSLE Auto-Grader")
st.write("Upload a photo of a student's composition to get a transcript and suggested PSLE score.")

# 2. Get the Secret Key
try:
    genai.configure(api_key=st.secrets["GEMINI_KEY"])
except:
    st.error("API Key not found. Please add it to Streamlit Secrets.")

# 3. The Upload Button
uploaded_file = st.file_uploader("Take a photo or upload an essay", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Show the image
    image = Image.open(uploaded_file)
    st.image(image, caption="Student's Work", use_column_width=True)
    
    if st.button("Transcribe & Mark (PSLE Rubric)"):
        with st.spinner("Reading handwriting and marking..."):
            
            # 4. Ask the AI to do the work
            model = genai.GenerativeModel('gemini-1.5-flash')
            prompt = """
            You are a Singaporean MOE primary school teacher. Read the handwriting in this image.
            1. Transcribe the essay exactly as written.
            2. Identify errors using PSLE codes: Sp (Spelling), T (Tense), P (Punctuation), WW (Wrong Word). 
            3. Suggest a PSLE Score for Content (out of 18) and Language (out of 18).
            Format your reply clearly with headings.
            """
            
            response = model.generate_content([prompt, image])
            
            # 5. Show the Results
            st.divider()
            st.subheader("AI Marking Results")
            st.write(response.text)
