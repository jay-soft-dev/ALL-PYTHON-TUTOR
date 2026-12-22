# import os
# from google import genai

# client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

# def summarize_text(text: str) -> str:
#     response = client.models.generate_content(
#         model="gemini-2.5-flash",
#         contents=f"simple defination:\n\n{text}",
#     )
#     return response.text

# sample_notes = "python is easy lang this lang use to ai tool"
# print(summarize_text(sample_notes))