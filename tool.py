import cv2
import base64
import os

def capture_image() -> str:
    """
    Captures one frame from the default webcam, encodes it as Base64 JPEG string.
    """

    for idx in range(4):  # Try indices 0 to 3
        cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)  # Use DirectShow for Windows
        if cap.isOpened():
            for _ in range(10):  # Warm-up frames
                cap.read()
            ret, frame = cap.read()
            cap.release()
            if not ret:
                continue

            # Save image for debugging (optional)
            cv2.imwrite("sample.jpg", frame)

            # Encode to base64
            ret, buf = cv2.imencode('.jpg', frame)
            if ret:
                jpg_as_text = base64.b64encode(buf).decode('utf-8')  # Fix here
                return jpg_as_text

    raise RuntimeError("❌ Koi bhi webcam open nahi ho raha (tried indices 0-3).")

# Call function
# image_base64 = capture_image()
# print("✅ Image captured and converted to base64.")



from groq import Groq
os.environ["GROQ_API_KEY"] = ""
GROQ_API_KEY = os.environ["GROQ_API_KEY"]


def analyze_image_with_query(query: str) -> str:
    """
    Expects a string with 'query'.
    captures the image and sends the query and the image to
    to Groq 's vision chat API and returns the analysis.

    """
    img_b64= capture_image()
    model="meta-llama/llama-4-maverick-17b-128e-instruct"


    if not query or not img_b64:
        return "Error: both 'query' and 'image' fields required."
    
    client=Groq()
    messages=[

        {
            "role":"user",
            "content": [
                {
                    "type":"text",
                    "text": query


                },
                {
                    "type":"image_url",
                    "image_url":{
                        "url": f"data:image/jpeg;base64,{img_b64}",
                    },
                },
            ],
        }
    ]


    chat_completion=client.chat.completions.create(

        messages=messages,
        model=model
    )

    return chat_completion.choices[0].message.content
  
# query = "how many people do you see?"
# print(analyze_image_with_query(query))

