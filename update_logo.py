import base64
import re
import os

# Caminho da logo processada com fundo transparente
logo_path = r'c:\dell\Python\SEFAZ\brennand_logo_final.png'

if not os.path.exists(logo_path):
    print(f"Erro: Arquivo de imagem não encontrado em {logo_path}")
    exit(1)

# Ler e converter para base64
with open(logo_path, "rb") as image_file:
    encoded_string = base64.b64encode(image_file.read()).decode('utf-8')

# Caminho do app.py
app_path = r'c:\dell\Python\SEFAZ\app.py'

# Ler o app.py
with open(app_path, 'r', encoding='utf-8') as file:
    content = file.read()

# Novo tag de imagem - Style ajustado para logo retangular com texto
new_img_tag = f'<img src="data:image/png;base64,{encoded_string}" style="height: 50px; margin-left: 10px; vertical-align: middle;">'

# Regex para substituir a tag img existente que tem src="data:image/png;base64..."
# Usa pattern específico para garantir que pegamos a tag certa
pattern = r'<img src="data:image/png;base64,[^"]+"[^>]*>'

# Substituir
new_content, num_subs = re.subn(pattern, new_img_tag, content)

if num_subs == 0:
    print("Aviso: Nenhuma tag <img> encontrada para substituir. Tentando substituir o placeholder de texto anterior se houver (fallback).")
    # Fallback caso o replace anterior tenha falhado ou revertido: substituir o texto antigo
    target_text = '<span class="subtitle">Brennand Energia</span>'
    new_content = content.replace(target_text, new_img_tag)
    
# Gravar de volta
with open(app_path, 'w', encoding='utf-8') as file:
    file.write(new_content)

print("Logo atualizada com sucesso!")
