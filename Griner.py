from gliner import GLiNER
from MinistralOcr import data

# 1. Inicialização do Modelo
model = GLiNER.from_pretrained("urchade/gliner_medium-v2.1")
schema = extractor.create_schema().classification("Notas_Fiscais_tags",{
    
})
# 2. Dados (Simulando o retorno do seu MinistralOcr.data())
text = data()


# 3. Labels mais descritivas (melhoram a precisão para "valores")
labels = [
    "banco",  
    "data", 
    "valor", 
    "beneficiário", 
    "agência", 
    "conta", 
    "CNPJ", 
    "NF-e"
]

entities = model.predict_entities(text, labels, threshold=0.5)

# Display predicted entities and their labels
for entity in entities:
    print(entity["text"], "=>", entity["label"])

