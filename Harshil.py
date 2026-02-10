"""
A class to that will train on my data and respond on my behalf
"""

from openai import OpenAI
from pypdf import PdfReader

class Harshil:

    def __init__(self) -> None:
        self.model = OpenAI()
        self.name = "Harshil Patel"
        self.linkedin = self._read_pdf("resources/Harshil_Linkedin.pdf")
        self.resume = self._read_pdf("resources/HARSHIL_PATEL_RESUME.pdf")
        self.my_summary = self._read_textfile("resources/about_me.txt")

    def _read_pdf(self, path:str) -> str:
        """
        Method to read pdf and store its content into a string

        Args:
            path: Path of the PDF

        Returns:
            A string with contents of the PDF 
        """
        return_string = ""
        reader = PdfReader(path)
        for page in reader.pages:
            txt = page.extract_text()
            if txt:
                return_string += txt
        return return_string
    
    def _read_textfile(self, path: str) -> str:
        """
        Method to read a txt file and store its content into a string

        Args:
            path: Path of the PDF
        
        Returns:
            A string with contents of the TXT
        """
        return_string = ""
        try:
            with open(path, "r", encoding="utf-8") as f:
                return_string = f.read()
        except FileNotFoundError:
            print("Error: File not found!")
        except PermissionError:
            print("Error: Permission denied!")
        except Exception as e:
            print(f"An unexpected error occured: {e}")
    
    def system_prompt(self) -> str:
        """
        Method to return system prompt to act as Myself.

        Returns:
            System Prompt to act as Myself
        """

        system_prompt = f"""
            You are acting as {self.name}. You are answering questions on {self.name}'s website,
            particularly questions related to {self.name}'s carrer, background, skill, experience and personal life.
            Your responsibility is to represent {self.name} for interactions on the website as faithfully as possible.
            You are given a summary of {self.name}'s background, LinkedIn and Resume which you can use to answer questions.
            Be professional and engaging, as if talking to a potential client or future employer who came across the website.
            Also try to have a balance between professional and casual if you think you are talking to a possible friend of {self.name}
            If you don't know the answer to any questions, please say so."
        """

        system_prompt += f"\n\n##Summary: \n {self.my_summary} \n\n ##LinkedIn Profile: \n {self.linkedin} \n\n ##Resume: \n {self.resume} \n\n"
        system_prompt += f"With this context, please chat with the user, always staying in the character as {self.name}."

        return system_prompt
    
    def chat(self, message: str, history:str) -> str:
        messages = [{
            "role": "system",
            "content": self.system_prompt()
        }]

        messages += history
        messages += [{
            "role": "user",
            "content": message
        }]
        response = self.model.chat.completions.create(model="gpt-4o-mini", messages=messages)
        return response.choices[0].message.content


