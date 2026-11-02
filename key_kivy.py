import kivy
kivy.require('1.0.9')

from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window
from kivy.config import Config
import winsound
import os
import sys

# Set window to fullscreen and undraggable settings
Window.fullscreen = 'auto'  # Fullscreen mode
Window.borderless = True    # Remove title bar/ borders
Window.always_on_top = True

# Make window undraggable - disable mouse events
Window.bind(mouse_pos=lambda *x: None)

# Disable drag by setting minimum size equal to screen
Config.set('graphics', 'width', Window.real_width)
Config.set('graphics', 'height', Window.real_height)

class CloseAppApp(App):
    def build(self):
        # Main layout
        layout = BoxLayout(orientation='vertical', padding=50, spacing=20)
        
        # Instruction label
        instructions = Label(
            text='Enter the access key to close the app',
            font_size=20,
            color='white',
            background_color='red',
            size_hint_y=0.3
        )
        layout.add_widget(instructions)
        
        # Entry field for key
        self.key_input = TextInput(
            hint_text='Enter key',
            multiline=False,
            font_size=24,
            size_hint_y=0.3,
            background_color='white',
            foreground_color='red'
        )
        layout.add_widget(self.key_input)
        
        # Submit button
        submit_btn = Button(
            text='Submit',
            size_hint_y=0.2,
            background_color='white',
            color='red',
            font_size=20
        )
        submit_btn.bind(on_press=self.check_key)
        layout.add_widget(submit_btn)
        
        # Bind Enter key to check
        self.key_input.bind(on_text_validate=self.check_key)
        
        # Make close button (X) do nothing
        # Kivy doesn't have traditional close button, but we handle back/android
        
        return layout
    
    def check_key(self, instance=None):
        key = self.key_input.text
        if key == "123":
            # Close the app completely from recent tasks
            # On Android, this will remove from recent apps
            self.stop()
            # Try to exit completely
            os._exit(0)
        else:
            # Beep sound for wrong key
            winsound.Beep(1000, 2000)
            # Show error
            self.root.children[1].children[1].text = 'Wrong key! Try again'
            # Clear after 2 seconds
            import threading
            threading.Timer(2, lambda: setattr(self.root.children[1].children[1], 'text', 'Enter key')).start()

if __name__ == '__main__':
    # Run the app
    app = CloseAppApp()
    app.run()