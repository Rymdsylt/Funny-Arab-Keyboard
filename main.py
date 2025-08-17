import pygame
from pynput import keyboard
import os
import sys
import threading
from pystray import Icon, Menu, MenuItem
from PIL import Image, ImageDraw

lock_file = "funny_keyboard.lock"

if os.path.exists(lock_file):
    print("Funny Keyboard is already running!")
    sys.exit(1)

with open(lock_file, 'w') as f:
    f.write(str(os.getpid()))

try:
    pygame.mixer.init()

    sounds = {
        'backspace': pygame.mixer.Sound('sounds/key_backspace.mp3'),
        'enter': pygame.mixer.Sound('sounds/key_enter.mp3'),
        'space': pygame.mixer.Sound('sounds/key_space.mp3'),
        'normal': pygame.mixer.Sound('sounds/key_normal.mp3')
    }

    pressed_keys = set()
    fn_pressed = False
    running = True

    def create_icon():
        width = 64
        height = 64
        image = Image.new('RGB', (width, height), color='white')
        draw = ImageDraw.Draw(image)
        draw.rectangle([10, 10, width-10, height-10], outline='black', width=3)
        draw.text((20, 25), 'KB', fill='black')
        return image

    def on_press(key):
        global fn_pressed
        try:
            if key not in pressed_keys:
                pressed_keys.add(key)
                print(f"Key pressed: {key}")
                if str(key).startswith('Key.fn'):
                    fn_pressed = True
                    sounds['backspace'].play()
                elif key == keyboard.Key.backspace:
                    sounds['backspace'].play()
                elif key == keyboard.Key.enter:
                    sounds['enter'].play()
                elif key == keyboard.Key.space:
                    sounds['space'].play()
                elif hasattr(key, 'char') and key.char:
                    if key.char.isalnum():
                        sounds['normal'].play()
                    else:
                        sounds['backspace'].play()
                elif str(key).startswith('Key.ctrl') or str(key).startswith('Key.alt') or str(key).startswith('Key.shift') or str(key).startswith('Key.cmd'):
                    sounds['backspace'].play()
                elif key in [keyboard.Key.tab, keyboard.Key.caps_lock, keyboard.Key.scroll_lock, keyboard.Key.num_lock]:
                    sounds['backspace'].play()
                elif key in [keyboard.Key.up, keyboard.Key.down, keyboard.Key.left, keyboard.Key.right, keyboard.Key.home, keyboard.Key.end, keyboard.Key.page_up, keyboard.Key.page_down]:
                    sounds['normal'].play()
                elif str(key).startswith('Key.f') and fn_pressed:
                    sounds['space'].play()
                elif str(key).startswith('Key.f'):
                    sounds['normal'].play()
                elif str(key).startswith('Key.num_'):
                    if str(key).endswith('_0') or str(key).endswith('_1') or str(key).endswith('_2') or str(key).endswith('_3') or str(key).endswith('_4') or str(key).endswith('_5') or str(key).endswith('_6') or str(key).endswith('_7') or str(key).endswith('_8') or str(key).endswith('_9'):
                        sounds['normal'].play()
                    elif str(key).endswith('_delete') or str(key).endswith('_insert'):
                        sounds['backspace'].play()
                    else:
                        sounds['normal'].play()
                elif str(key).startswith('Key.insert') or str(key).startswith('Key.delete'):
                    sounds['backspace'].play()
                elif key in [keyboard.Key.print_screen, keyboard.Key.pause, keyboard.Key.break_key]:
                    sounds['backspace'].play()
                elif key in [keyboard.Key.media_play, keyboard.Key.media_pause, keyboard.Key.media_stop, keyboard.Key.media_next, keyboard.Key.media_previous, keyboard.Key.media_volume_up, keyboard.Key.media_volume_down, keyboard.Key.media_volume_mute]:
                    sounds['backspace'].play()
                elif key in [keyboard.Key.menu, keyboard.Key.app, keyboard.Key.context_menu]:
                    sounds['backspace'].play()
                else:
                    sounds['backspace'].play()
        except:
            pass

    def on_release(key):
        global fn_pressed
        try:
            pressed_keys.discard(key)
            if str(key).startswith('Key.fn'):
                fn_pressed = False
        except:
            pass
        if key == keyboard.Key.esc:
            stop_app()

    def stop_app():
        global running
        running = False
        icon.stop()
        if os.path.exists(lock_file):
            os.remove(lock_file)
        os._exit(0)

    def run_keyboard_listener():
        with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
            while running:
                listener.join()

    icon = Icon('Funny Keyboard', create_icon(), 'Funny Keyboard', Menu(
        MenuItem('Exit', stop_app)
    ))

    if __name__ == '__main__':
        keyboard_thread = threading.Thread(target=run_keyboard_listener, daemon=True)
        keyboard_thread.start()
        icon.run()

finally:
    if os.path.exists(lock_file):
        os.remove(lock_file)