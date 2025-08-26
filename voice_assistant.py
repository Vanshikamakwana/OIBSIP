import speech_recognition as sr
# recognize karne ke liye human language ko
import pyttsx3 
# computer se aavaj nikalvane ke liye          
import datetime
import webbrowser
# for search the browser

s=sr.Recognizer() # Recognizer class ka object banaya
p=pyttsx3.init() # pyttsx3 ka object banaya ya initialize kiya

def speak(text):
    p.say(text) # text ko bolne ke liye
    p.runAndWait() # bolne ke liye wait karega

def listen():
    with sr.Microphone() as source:
        print("listening-please wait...")  
        s.adjust_for_ambient_noise(source)
        audio=s.listen(source) # microphone se sunne ke liye
        try:
            print("Recognizing...")
            query=s.recognize_google(audio) # google se recognize karne ke liye
            print(f"you said: {query}\n")
            return query.lower()
        except Exception as e:
            print("Sorry, I did not get that. Please say again.")
            return None
        return query.lower()
    
def search(query):
    platform = None
    if 'youtube' in query:
        platform = 'youtube'
    elif 'google' in query:
        platform = 'google'
    elif 'linkedIn' in query:
        platform = 'linkedin'  
    if not platform:
        speak("Where do you want to search?'YouTube' or 'Google' or 'linkedin'.")
        platform_query = listen()
        if platform_query:
            if 'youtube' in platform_query:
                platform = 'youtube'
            elif 'google' in platform_query:
                platform = 'google'
            elif 'linkedin' in platform_query:
                platform = 'linkedin'
    if platform == 'youtube':
        speak("What do you want to search on YouTube?")
        search_query = listen()
        if search_query:
            webbrowser.open(f"https://www.youtube.com/results?search_query={search_query}")
    elif platform == 'google':
        speak("What do you want to search on Google?")
        search_query = listen()
        if search_query:
            webbrowser.open(f"https://www.google.com/search?q={search_query}")
    elif platform == 'linkedin':
        speak("What do you want to search on LinkedIn any profile or post?")
        search_query = listen()
        if search_query:
            webbrowser.open(f"https://www.linkedin.com/search/results/all/?keywords={search_query}")
    else:
        speak("I can only search on YouTube or Google.")

def main():
    speak("Hello, I am your voice assistant. How can I help you?")
    while True:
        query = listen()
        if query:
            if 'search' in query:
                search(query)
            elif 'time' in query:
                current_time = datetime.datetime.now().strftime("%H:%M")
                speak(f"The current time is {current_time}")
            elif 'date' in query:
                current_date = datetime.datetime.now().strftime("%Y-%m-%d")
                speak(f"Today's date is {current_date}")
            elif 'exit' in query or 'quit' in query:
                speak("Goodbye!")
                break
            else:
                speak("I am not sure how to help with that.")


if __name__ == "__main__":
    main()
    print("Thank you for using the voice assistant.")



