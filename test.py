
from gtts import gTTS

text = "Hello! Welcome to my Text to Speech project."

speech = gTTS(text=text, lang="en")

speech.save("output.mp3")

print("Audio generated successfully!")
