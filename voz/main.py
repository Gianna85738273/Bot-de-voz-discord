import pyttsx3
from pyttsx3.voice import Voice

engine = pyttsx3.init()

#playback speed

rate = engine.getProperty("rate")  # getting details of current speaking rate
print("Your current rate is:", rate)  # printing current voice rate
speed = int(input("choose at what speed you would like to hear the audio between 50 to 200:"))

if speed >= 50 and speed <= 200:
    engine.setProperty("rate", speed)  # setting up new voice rate
    print("Now your rate is", speed)

else:
    print("Please choose a correct number")

#playback volume

volume = engine.getProperty("volume")  # getting to know current volume level (min=0 and max=1)
print("The current volume is:", volume)  # printing current volume level
volumen = int(input("Choose at what volume you would like to hear the audio (between 0 and 1):"))

if volumen == 0 or volumen == 1:
    engine.setProperty("volume", volumen)  # setting up volume level  between 0 and 1.0
    print(volume)

else:
    print("Please choose a correct number")

#voice

voices = engine.getProperty("voices")
print(f"You have {len(voices)} voices avaliable.") #voices pre-installed in your PC

for i in range(len(voices)):
    print(f"Opción {i}: {voices[i].name}")

opcion = int(input("Choose an option: ")) #choose a type of voice
if 0 <= opcion < len(voices):
    engine.setProperty("voice", voices[opcion].id)
else: 
    print("Please choose a correct number")

#speak


engine.say("Hi, what's your name? ")
engine.runAndWait()
question = input("Your name:")
engine.say(f"Hi {question}")
engine.say(f"My current speaking rate is {speed}")
engine.runAndWait()

