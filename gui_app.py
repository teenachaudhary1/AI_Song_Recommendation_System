import tkinter as tk

songs = [
    {"name": "Tere Naal", "tags": ["calm", "soft", "romantic"]},
    {"name": "Zulfe", "tags": ["calm", "lofi", "romantic"]},
    {"name": "Maand", "tags": ["sufi", "calm"]},
    {"name": "Treat You Better", "tags": ["sad", "emotional"]},
    {"name": "Ishq Mubarak", "tags": ["sad", "romantic"]},
    {"name": "Jhol", "tags": ["chill", "calm"]},
    {"name": "Arz Kiya Hai", "tags": ["calm", "soft"]},
    {"name": "Baat", "tags": ["romantic", "chill"]},
    {"name": "Regardless", "tags": ["romantic", "soft"]},
    {"name": "Jind Mahi", "tags": ["romantic", "soft"]},
    {"name": "Deewana Deewana", "tags": ["romantic", "intense"]},
    {"name": "Udaariyaan", "tags": ["calm", "sufi"]},
    {"name": "Sajan Raazi", "tags": ["calm", "soft"]},
    {"name": "Noormahal", "tags": ["punjabi", "chill"]},
    {"name": "Ye Fitoor Mera", "tags": ["romantic", "intense"]},
    {"name": "Guddiyan Patole", "tags": ["happy", "dance"]},
    {"name": "Galliyan", "tags": ["sad", "romantic"]},
    {"name": "Gall", "tags": ["romantic", "chill"]},
    {"name": "Akhar", "tags": ["sad", "deep"]},
    {"name": "Tere Do Naina", "tags": ["romantic", "soft"]},
    {"name": "Baddie Bairan", "tags": ["party", "energetic"]},
    {"name": "Jaat Bagdo", "tags": ["party", "desi"]},
    {"name": "Mashooka", "tags": ["party", "dance"]},
    {"name": "Chora Jaat Ka", "tags": ["party", "desi"]},
    {"name": "Mismatch", "tags": ["party", "fun"]},
    {"name": "All About You", "tags": ["romantic", "soft"]},
    {"name": "Dooron Dooron", "tags": ["calm", "soft"]},
    {"name": "O Soniye", "tags": ["romantic", "soft"]},
    {"name": "Vail", "tags": ["party", "punjabi"]},
    {"name": "Mitti Di Khushboo", "tags": ["calm", "nostalgic"]},
    {"name": "Tu", "tags": ["calm", "chill"]},
    {"name": "Haareya", "tags": ["sad", "romantic"]},
    {"name": "Kina Chir", "tags": ["romantic", "chill"]},
    {"name": "By My Side", "tags": ["romantic", "soft"]},
    {"name": "Ishq De Fanniyar", "tags": ["romantic", "soft"]},
    {"name": "Barbaad", "tags": ["sad", "emotional"]},
    {"name": "Lae Dooba", "tags": ["sad", "romantic"]},
    {"name": "Jab Tak", "tags": ["romantic", "soft"]},
    {"name": "Rehnuma", "tags": ["romantic", "soft"]},
    {"name": "Kehna Chahun", "tags": ["calm", "soft"]},
    {"name": "Suroor", "tags": ["romantic", "deep"]},
    {"name": "Shiddat", "tags": ["romantic", "intense"]},
    {"name": "Your Thoughts", "tags": ["calm", "chill"]},
    {"name": "Bairiya", "tags": ["sad", "romantic"]},
    {"name": "Ek Din", "tags": ["sad", "soft"]},
    {"name": "Raat Akeli Thi", "tags": ["sad", "deep"]},
    {"name": "Naah", "tags": ["party", "dance"]}
]

def recommend():
    user_input = entry.get().lower().split()
    results.delete(0, tk.END)

    recs = []
    for song in songs:
        score = 0
        for tag in user_input:
            if tag in song["tags"]:
                score += 1
        if score > 0:
            recs.append((song["name"], score))

    recs.sort(key=lambda x: x[1], reverse=True)

    for song, score in recs[:10]:
        results.insert(tk.END, f"{song} (score {score})")

root = tk.Tk()
root.title("AI Song Recommender")

tk.Label(root, text="Enter mood (e.g. sad romantic):").pack()

entry = tk.Entry(root, width=40)
entry.pack()

tk.Button(root, text="Recommend", command=recommend).pack()

results = tk.Listbox(root, width=50)
results.pack()

root.mainloop()