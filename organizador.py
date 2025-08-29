
import os
import shutil

caminho_origem = './Pasta_para_organizar'

mapa_pastas = {
    "Imagens": ['.jpg','.jpeg','.png','.gif'],
    "Documentos": ['.pdf','.xlsx','.docx',],
    "Executaveis":['.exe'],
    }

try:
    nomes_arquivos = os.listdir(caminho_origem)
except FileNotFoundError :
    print(f"Erro : o direterio '{caminho_origem})' não foi encontrado")
    exit()

for arquivo in nomes_arquivos:
    caminho_completo_arquivo = os.path.join(caminho_origem, arquivo)
    if os.path.isfile(caminho_completo_arquivo):
        nome, extensao = os.path.splitext(arquivo)
        extensao = extensao.lower()
        
        pasta_destino = "Outros"
        for pastas, extensoes in mapa_pastas.items():
            if extensao in extensoes:
                pasta_destino = pastas
                break
       
        caminho_pasta_destino = os.path.join(caminho_origem, pasta_destino)
        if not os.path.exists(caminho_pasta_destino):
            os.makedirs(caminho_pasta_destino)
            print(f"Pasta '{pasta_destino}' criada.")

        caminho_final_arquivo = os.path.join(caminho_pasta_destino, arquivo)
        shutil.move(caminho_completo_arquivo, caminho_final_arquivo)
        print(f"Movendo '{arquivo}' para a pasta '{pasta_destino}'.")

print("\nOrganização concluída!")

