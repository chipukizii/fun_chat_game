import random
from django.conf import settings
from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
from google import genai  # make sure google-genai is installed

# Initialize Gemini client with API key
client = genai.Client(api_key=settings.GEMINI_API_KEY)

def fun_roast(request):
    return render(request, "fun_roast.html")

def generate_fun(request):
    gender = request.GET.get("gender", "male")
    roast_or_compliment = "roast" if gender == "male" else "compliment"

    # Randomly choose language style: English, Swahili, Sheng
    language = random.choice(["English", "Swahili", "Sheng"])

    # Mixed language prompt
    prompt = (
        f"Give me a very short, funny {roast_or_compliment} for a friend, "
        "max 15 words. Mix English, Swahili, and Sheng randomly. Keep it playful and silly. "
        "Just return the text, no translations or brackets."
    )

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        text = response.text.strip()
    except Exception as e:
        print("Gemini API error:", e)
        text = "Wewe akili ya kuku! 😅"  # playful default roast

    emoji = "🔥" if roast_or_compliment == "roast" else "💖"
    return JsonResponse({"type": roast_or_compliment, "text": text, "emoji": emoji})

def generate_fun_image(request):
    gender = request.GET.get("gender", "male")
    roast_or_compliment = "roast" if gender == "male" else "compliment"

    prompt = (
        f"Give me a very short, funny {roast_or_compliment} for a friend, "
        "max 15 words. Mix English, Swahili, and Sheng randomly. Keep it playful and silly. "
        "Just return the text, no translations or brackets."
    )

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        text = response.text.strip()
    except Exception as e:
        print("Gemini API error:", e)
        text = "Wewe akili ya kuku! 😅"

    emoji = "🔥" if roast_or_compliment == "roast" else "💖"

    # Create image
    img = Image.new('RGB', (800, 400), color=(255, 240, 245))
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arial.ttf", 30)
    except:
        font = ImageFont.load_default()

    lines = []
    words = text.split()
    line = ""
    for word in words:
        if len(line + " " + word) <= 40:
            line += " " + word
        else:
            lines.append(line.strip())
            line = word
    lines.append(line.strip())

    draw.text((30, 30), emoji, font=font, fill=(255, 0, 0))
    y_text = 80
    for line in lines:
        draw.text((30, y_text), line, font=font, fill=(50, 50, 50))
        y_text += 40

    buffer = BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    return HttpResponse(buffer, content_type="image/png")
