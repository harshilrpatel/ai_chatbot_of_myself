"""
Main class to make the chat bot application
"""

from dotenv import load_dotenv
import gradio as gr
from Harshil import Harshil

load_dotenv(override=True)

class Main:
    def main(self):
        harshil_bot = Harshil()
        gr.ChatInterface(harshil_bot.chat, type="messages").launch()

if __name__ == "__main__":
    init = Main()
    init.main()