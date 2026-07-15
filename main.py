#import speech_recognition as sr
#import webbrowser
#import pyttsx3

#engine = pyttsx3.init()
#
#def speak(text):
    #engine.say(text)
    #engine.runAndWait()

#def processCommand(c):
    #c = c.lower().strip()
    #print(f"Command: {c}")
    
    #if "open google" in c:
        #speak("Opening Google")
        #webbrowser.open("https://google.com")
    #elif "open youtube" in c:
        #speak("Opening YouTube")
        #webbrowser.open("https://youtube.com")
    #elif "open github" in c:
        #speak("Opening GitHub")
        #webbrowser.open("https://github.com")
    #else:
        #speak("Sorry, I didn't catch that.")

#if __name__ == "__main__":
    #speak("Jarvis Initialized")
    #r = sr.Recognizer()
    
    #print("Jarvis Ready\n")
    
    #while True:
        #try:
            #with sr.Microphone() as source:
                #print(" Listening for Jarvis...")
                #r.adjust_for_ambient_noise(source, duration=1)  # Better noise adjustment
                
                #audio = r.listen(source, timeout=6, phrase_time_limit=6)
                #text = r.recognize_google(audio, language="en-in").lower()
                
                #print(f"You said: {text}")
            
                #if "jarvis" in text:
                    #speak("Yes sir")
                    
                    # Second listen for command
                #with sr.Microphone() as source:
                    #print("Listening for command...")
                    #r.adjust_for_ambient_noise(source, duration=0.7)
                    #audio = r.listen(source, timeout=7, phrase_time_limit=7)
                    
                    #command = r.recognize_google(audio, language="en-in").lower()
                    #processCommand(command)
                        
    #except sr.WaitTimeoutError:
            #continue
    #except sr.UnknownValueError:
        #print("Try speaking clearly.")
    #except Exception as e:
        #print(f"Error: {e}")


import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary

#pip install pocketsphinx

recognizer =sr. Recognizer()
engine = pyttsx3.init()



def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    
    
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif  "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")

    elif c.lower().startswith("play"):
        song= c.lower().split(" ",1)[1]
        link= musicLibrary.music[song]
        webbrowser.open(link)


if __name__=="__main__":
     speak("Initializing Jarvis....")

     while True:
        #listen for the wake word "jarvis"
        #obtain audio from the microphone
        r= sr.Recognizer() 

        print("recognizing......")
        try:
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source,duration=1)
        
                print("listening.....")
                audio =r.listen(source,timeout=8, phrase_time_limit=6 )

            word =r.recognize_google(audio)
            if(word.lower()== "jarvis"):
                speak("ya") 
             #listen for the command
                with sr.Microphone() as source:
                  print("jarvis active.......")
                  audio =r.listen(source)
                  command = r.recognize_google(audio)

                  processCommand(command)

        except Exception as e:
          print("Error; {0}".format(e))




