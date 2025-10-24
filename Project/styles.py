# styles.py
import customtkinter as ctk
from config import Config

class Styles:
    @staticmethod
    def configure_app():
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        
    @staticmethod
    def create_accent_button(master, text, command):
        return ctk.CTkButton(
            master=master,
            text=text,
            command=command,
            fg_color=Config.COLORS['accent'],
            hover_color='#5AA870',
            text_color='white',
            font=('Segoe UI', 12, 'bold')
        )
    
    @staticmethod
    def create_secondary_frame(master):
        return ctk.CTkFrame(
            master=master,
            fg_color=Config.COLORS['secondary_bg'],
            corner_radius=10
        )
    
    @staticmethod
    def create_section_label(master, text):
        return ctk.CTkLabel(
            master=master,
            text=text,
            font=('Segoe UI', 16, 'bold'),
            text_color=Config.COLORS['text']
        )