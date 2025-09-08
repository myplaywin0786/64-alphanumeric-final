
import streamlit as st
import random
from pathlib import Path

st.set_page_config(page_title="64 अल्फ़ान्यूमेरिक कैरेक्टर", layout="centered")

st.title("🔢 64 अल्फ़ान्यूमेरिक कैरेक्टर (Web App)")
st.write("यह ऐप आपको अल्फ़ान्यूमेरिक कैरेक्टर देता है — आप कितने कैरेक्टर चाहेंगे चुनिए (डिफ़ॉल्ट 64)।\nयदि आप अपलोड की हुई फ़ाइल से कैरेक्टर इस्तेमाल करना चाहते हैं तो repo में `alphanumeric.docx` रखें।")

# Sidebar settings
st.sidebar.header("सेटिंग्स")
use_uploaded = st.sidebar.checkbox("अपलोड की हुई फ़ाइल से कैरेक्टर्स इस्तेमाल करें (alphanumeric.docx)", value=True)
num_chars = st.sidebar.number_input("कुल कैरेक्टर (characters)", min_value=1, max_value=256, value=64, step=1)

# Default characters (A-Z a-z 0-9)
default_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
characters = default_chars

# Try to load /mnt/data/alphanumeric.docx if requested and available
known_path = Path('/mnt/data/alphanumeric.docx')
if use_uploaded and known_path.exists():
    try:
        from docx import Document
        doc = Document(known_path)
        txt = " ".join(p.text for p in doc.paragraphs)
        chars = []
        for ch in txt:
            if ch.isalnum() and ch not in chars:
                chars.append(ch)
        if chars:
            characters = "".join(chars)
    except Exception as e:
        st.sidebar.write("फ़ाइल पढ़ने में समस्या: 'python-docx' उपलब्ध नहीं या फ़ाइल फॉर्मैट अप्रत्याशित है। डिफ़ॉल्ट सेट इस्तेमाल होगा।")

st.sidebar.markdown(f"**इस्तेमाल होने वाले कैरेक्टर्स:** `{characters}`")

def generate_chars(num_chars=64, characters=default_chars):
    pool = list(characters)
    if num_chars <= len(pool):
        # unique characters
        chars = random.sample(pool, num_chars)
    else:
        # allow repeats
        chars = [random.choice(pool) for _ in range(num_chars)]
    return chars

if st.button("नए कैरेक्टर बनाइए"):
    chars = generate_chars(num_chars=int(num_chars), characters=characters)
    formatted = ''.join(chars)   # <-- बिना space के जोड़ना
    st.text_area("Generated Alphanumeric Characters (एक लाइन में):", formatted, height=160)

    st.write("### ग्रिड व्यू")
    cols = st.columns(8)
    for i, ch in enumerate(chars):
        with cols[i % 8]:
            st.write(ch)

st.write("---")
st.write("नोट: यदि आप चाहते हैं कि सभी कैरेक्टर unique हों तो सुनिश्चित करें कि आप जितने कैरेक्टर चाह रहे हैं वे उपलब्ध character-set से ज़्यादा न हों।")
