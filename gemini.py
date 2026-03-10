from google import genai
import os
from dotenv import load_dotenv
import httpx
from MinistralOcr import data



load_dotenv()

class ClientGemini:
    def __init__(self):
        self.api_key = os.getenv("Gemini_key")
        self.client = genai.Client(api_key=self.api_key)

    def generate_text(self, prompt, model="gemini-flash-latest"):
        response = self.client.models.generate_content(
            model=model,
            contents=prompt,
        )
        return response.text
def pronpt():
    texto = data()
    return f"""
       Extraia todas as informações possíveis do texto fornecido, identificando entidades como:

    - **Beneficiário**
    - **Valor**
    - **Data**
    - **Banco**
    - **Agência**
    - **Conta**
    - **CNPJ**
    - **NF-e**

    Formate a saída como um dicionário JSON com as chaves correspondentes aos campos identificados.

    Se algum campo não estiver presente no texto, omita-o do JSON resultante.
    Texto: {texto}"""
def NFe():
    client = ClientGemini()
    prompt = pronpt()
    response = client.generate_text(prompt)
    return response

if __name__ == "__main__":
    print(NFe())
