import requests
import json

# ==== YOUR VALUES ====
WHATSAPP_TOKEN = "EAAa4PjIWgHABPlz7l5NZBvakCxN35NXpJyjvx9WUyZA4PhZCrsTNj7gcuKlRAyZC4uR4UQBE1tBjxGezTM3klW3PGHkvFN4JA3XagocFqjpn4q2qyrqu31AWYWvbQGz01dLJzSHbExiOiH6rQWT7PiNDeUnLZAovgNW0l58ZCfbSd1nJlpwFSP4FenWaXQr0GsoQi3ZAgrs9S57O9PyAppX2tNL4HJBT96Qi1Bwr2K1WqzFKpeAPDItMA0dSImaQAZDZD"  
WABA_PHONE_NUMBER_ID = "827226750454496"   
TO_NUMBER = "212 660-212259"                 
# ======================

BASE_URL = f"https://graph.facebook.com/v20.0/{WABA_PHONE_NUMBER_ID}/messages"
HEADERS = {
    "Authorization": f"Bearer {WHATSAPP_TOKEN}",
    "Content-Type": "application/json"
}

def send_text(to, message):
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {"body": message}
    }
    r = requests.post(BASE_URL, headers=HEADERS, data=json.dumps(payload))
    print("Text:", r.status_code, r.text)

def send_image(to, image_url):
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "image",
        "image": {"link": image_url}
    }
    r = requests.post(BASE_URL, headers=HEADERS, data=json.dumps(payload))
    print("Image:", r.status_code, r.text)

def send_video(to, video_url):
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "video",
        "video": {"link": video_url}
    }
    r = requests.post(BASE_URL, headers=HEADERS, data=json.dumps(payload))
    print("Video:", r.status_code, r.text)


if __name__ == "__main__":
    # Send a text
    send_text(TO_NUMBER, "👋 Hello from my WhatsApp Cloud API test!")

    # Send an image (public URL)
    send_image(TO_NUMBER, "https://www.w3schools.com/w3css/img_lights.jpg")

    # Send a video (public URL, mp4 recommended)
    send_video(TO_NUMBER, "https://www.w3schools.com/html/mov_bbb.mp4")
