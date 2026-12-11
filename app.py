import tkinter as tk
from urllib.parse import urlparse


def analyze_input(text):
    text_lower = text.lower()
    score = 0
    reasons = []

    suspicious_keywords = [
        "urgent",
        "verify",
        "update kyc",
        "click here",
        "suspended",
        "password",
        "otp",
        "bank",
        "reward",
        "free",
    ]
    for word in suspicious_keywords:
        if word in text_lower:
            score += 15
            reasons.append(f"Suspicious keyword found: '{word}'")

    if "http://" in text_lower:
        score += 20
        reasons.append("Uses unencrypted 'http://' instead of 'https://'")

    shorteners = ["bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly"]
    for short in shorteners:
        if short in text_lower:
            score += 20
            reasons.append(f"Uses URL shortener service: '{short}'")

    if score >= 50:
        verdict = "HIGH RISK (Likely Phishing)"
    elif score >= 20:
        verdict = "MEDIUM RISK (Be Careful)"
    else:
        verdict = "LOW RISK (Looks Safer)"

    if not reasons:
        reasons.append("No obvious phishing indicators detected in basic check.")

    return {
        "score": score,
        "verdict": verdict,
        "reasons": reasons,
    }


print("PhishGuard AI | Developed by Benson Simon")
print("-" * 40)
def clear_fields():
    entry.delete(0, tk.END)
    result_label.config(text="")


def on_scan():
    text = entry.get()
    res = analyze_input(text)
    reasons_text = "\n".join(f"- {r}" for r in res["reasons"])
    if res["score"] >= 50:
        color = "red"
    elif res["score"] >= 25:
        color = "orange"
    else:
        color = "green"
    result_label.config(
        text=f"{res['verdict']} (Score: {res['score']})\n{reasons_text}",
        fg=color,
    )


# Logo image load panna (app-oda left side top-la image kaatta)
try:
    from PIL import Image, ImageTk

    # icon.png image-ah app kulla display panna resize pannuvom
    logo_img = Image.open("icon.png").resize((60, 60))
    logo_photo = ImageTk.PhotoImage(logo_img)
    logo_label = tk.Label(root, image=logo_photo)
    logo_label.pack(pady=5)
except Exception as e:
    pass  # icon illana normal-ah open aagum
    root = tk.Tk()
root.title("PhishGuard AI")
root.geometry("500x430")

try:
    from PIL import Image, ImageTk
    logo_img = Image.open("icon.png").resize((60, 60))
    logo_photo = ImageTk.PhotoImage(logo_img)
    logo_label = tk.Label(root, image=logo_photo)
    logo_label.pack(pady=5)
except Exception:
    pass

tk.Label(root, text="PhishGuard AI", font=("Arial", 16, "bold")).pack(pady=8)
tk.Label(root, text="Paste a suspicious link or message:").pack()

entry = tk.Entry(root, width=52)
entry.pack(pady=6)

tk.Button(root, text="Scan", command=on_scan).pack(pady=4)
tk.Button(root, text="Clear", command=clear_fields).pack(pady=2)

result_label = tk.Label(root, text="", wraplength=460, justify="left")
result_label.pack(pady=10)

tk.Label(root, text="Developed by Benson Simon", font=("Arial", 9, "italic")).pack(
    side="bottom", pady=8
)

root.mainloop()