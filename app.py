import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv
import base64

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.title("AI Image Describer")

file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

def encode_image(file):
    return base64.b64encode(
        file.read()
    ).decode("utf-8")

if file:

    st.image(file)

    base64_image = encode_image(file)

    res = client.chat.completions.create(
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "Describe this image in detail"
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{base64_image}"
                        }
                    }
                ]
            }
        ]
    )

    st.subheader("Image Description")

    st.write(
        res.choices[0].message.content
    )