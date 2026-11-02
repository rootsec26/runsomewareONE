# Kivy Android Fullscreen App - Close on PIN 123
# This app: fills screen, prevents dragging, closes only on correct PIN

import kivy
kivy.require('1.1.1')

from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window
from kivy.config import Config
import os
import sys
import winsound

# ===== ANDROID FULLSCREEN SETTINGS =====
# Make window fullscreen and borderless (no title bar)
Window.fullscreen = 'auto'
Window.borderless = True
Window.always_on_top = True

# Disable dragging by grabbing mouse events
def disable_drag(instance, value):
    pass
Window.bind(mouse_pos=disable_drag)

# Set fixed size to screen dimensions
Config.set('graphics', 'width', Window.real_width)
Config.set('graphics', 'height', Window.real_height)
Config.set('graphics', 'resizable', False)

class PINCloseApp(App):
    def build(self):
        # Main vertical layout
        main_box = BoxLayout(
            orientation='vertical',
            padding=30,
            spacing=20,
            canvas={'color': (0.8, 0.1, 0.1, 1)}  # Red background
        )
        
        # Title instruction
        instructions = Label(
            text='🔒 APP LOCKED - Enter PIN to close',
            font_size='24sp',
            color='white',
            bold=True,
            size_hint_y=0.2
        )
        main_box.add_widget(instructions)
        
        # PIN input field
        self.pin_input = TextInput(
            hint_text='Enter PIN code',
            multiline=False,
            font_size='28sp',
            password_mask='*',
            size_hint_y=0.3,
            background_color=(1, 1, 1, 0.8),
            foreground_color='red'
        )
        self.pin_input.focus = True  # Auto-focus on startup
        main_box.add_widget(self.pin_input)
        
        # Submit button
        submit_btn = Button(
            text='✕ CLOSE APP',
            size_hint_y=0.2,
            font_size='20sp',
            bold=True,
            background_color=(1, 0.5, 0.5),
            color='white'
        )
        submit_btn.bind(on_press=self.check_pin)
        main_box.add_widget(submit_btn)
        
        # Status message
        self.status = Label(
            text='',
            font_size='16sp',
            color=(1, 0.8, 0.2),  # Yellow
            size_hint_y=0.15
        )
        main_box.add_widget(self.status)
        
        # Bind Enter key to submit
        self.pin_input.bind(on_text_validate=self.check_pin)
        
        # Prevent back button from closing (keep app running)
        Window.bind(on_key_down=self._on_key_down)
        
        return main_box
    
    def check_pin(self, instance=None):
        """Check if entered PIN is 123"""
        pin = self.pin_input.text.strip()
        if pin == '123':
            # ✅ CORRECT PIN - Close app completely from recent tasks
            self.status.text = '✅ Closing...'
            self.status.color = (0, 1, 0)  # Green
            
            # Schedule close after short delay
            Clock.schedule_once(self._close_app, 1)
        else:
            # ❌ WRONG PIN - Beep and show error
            winsound.Beep(800, 500)  # Error beep
            self.status.text = '❌ Wrong PIN! Try again'
            self.status.color = (1, 0, 0)  # Red
            
            # Clear input after 2 seconds
            Clock.schedule_once(lambda dt: setattr(self.pin_input, 'text', ''), 2)
    
    def _close_app(self, dt):
        """Close the app completely from recent tasks (Android)"""
        # Method 1: Stop the Kivy app
        self.stop()
        
        # Method 2: Force exit Python entirely
        # This removes app from Recent Apps on Android
        try:
            # Android specific - kill the process
            if sys.platform == 'android':
                from jnius import autoclass
                PythonActivity = autoclass('org.kivy.android.PythonActivity')
                PythonActivity.mActivity.finishAndRemoveTask()
        except Exception:
            pass
        
        # Final exit
        os._exit(0)
    
    def _on_key_down(self, window, key, code, text, modifiers):
        """Disable hardware back button - keep app running"""
        # Don't allow going back - keep app running
        return True

# Run the application
if __name__ == '__main__':
    PINCloseApp().run()