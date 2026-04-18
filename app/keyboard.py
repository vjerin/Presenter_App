from pynput.keyboard import Controller, Key
import time
kb = Controller()

def tap(key):
    kb.press(key)
    time.sleep(0.03)
    kb.release(key)

def run_action(action:str):
    if action == 'next': tap(Key.right)
    elif action == 'previous': tap(Key.left)
    elif action == 'start': tap(Key.f5)
    elif action == 'end': tap(Key.esc)
    elif action == 'black': tap('b')
    else: raise ValueError('Unknown action')