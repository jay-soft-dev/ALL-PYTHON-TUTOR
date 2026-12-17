# import os
# from google import genai

# client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

# def summarize_text(text: str) -> str:
#     response = client.models.generate_content(
#         model="gemini-2.5-flash",
#         contents=f"खालील मजकुराचा थोडक्यात आणि सोप्या भाषेत सारांश द्या:\n\n{text}",
#     )
#     return response.text

# sample_notes = "Python हे सोप्या syntax मुळे लोकप्रिय आहे. याचा वापर वेब, डेटा आणि AI मध्ये होतो."
# print(summarize_text(sample_notes))