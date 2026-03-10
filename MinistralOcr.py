import httpx
import os
import base64
import json
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

class MistralOCR:
    def __init__(self):
        self.url = "https://api.mistral.ai/v1/ocr"
        self.key = os.getenv("KEY")
        self.headers = {
            "Authorization": f"Bearer {self.key}",
            "Content-Type": "application/json"
        }

    def request(self, b64_content, tipo):
        # O 'tipo' define a chave do payload dinamicamente
        payload = {
            "model": "mistral-ocr-latest",
            "document": {
                "type": tipo,
                tipo: b64_content 
            },
            "include_image_base64": True
        }

        if tipo == "document_url":
            payload["table_format"] = "html"

        response = httpx.post(self.url, headers=self.headers, json=payload, timeout=60.0)
        return response.json()

def OCR():
    ocr = MistralOCR()
    relative_path = "BoletoBancario.png"
    
    with open(relative_path, "rb") as f:
        b64_str = f"data:image/png;base64,{base64.b64encode(f.read()).decode('utf-8')}"

    # Etapa 1: Envia o documento original
    return ocr.request(b64_str, tipo="document_url")
    

    # Etapa 2: Você passa manualmente o que quiser do resultado acima para o próximo request
    # Sem eu colocar "url_gerada" ou caminhos fixos aqui.
    # Exemplo de uso:
    # Imagem = ocr.request(VALOR_QUE_VOCE_EXTRAIU_DO_PDF, tipo="image_url")
def data(): 
    resposta = OCR()
    pages=resposta.get('pages',[])
    [resposta.update(page) for page in pages]

    markdown=resposta.get('markdown',"")
    tables=resposta.get('tables',[])
    content_list = [table.get('content', "") for table in tables]
    data = "\n".join([markdown] + content_list)
    soup = BeautifulSoup(data, "html.parser")
    data = soup.get_text()
    return data

    #print(json.dumps(resposta, indent=2, ensure_ascii=False))
    
if __name__ == "__main__":
    print(data())


   

