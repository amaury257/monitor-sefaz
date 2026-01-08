from PIL import Image
import numpy as np

# Caminho da imagem original
input_path = r'C:/Users/dahauto gleen/.gemini/antigravity/brain/3fac7741-8fbf-4d81-905e-30a7cd802505/uploaded_image_1767880355082.png'
output_path = r'c:\dell\Python\SEFAZ\brennand_logo_final.png'

# Abrir a imagem
img = Image.open(input_path).convert('RGBA')
data = np.array(img)

# Extrair canais RGBA
red, green, blue, alpha = data[:, :, 0], data[:, :, 1], data[:, :, 2], data[:, :, 3]

# Criar máscara para pixels pretos e muito escuros (fundo)
# Consideramos pixels com RGB muito baixos como fundo
threshold = 30  # Pixels com todos os canais RGB abaixo deste valor serão transparentes

# Máscara: True onde o pixel é muito escuro (fundo a remover)
is_background = (red <= threshold) & (green <= threshold) & (blue <= threshold)

# Tornar transparentes os pixels do fundo
data[is_background] = [0, 0, 0, 0]  # RGBA totalmente transparente

# Criar nova imagem
result = Image.fromarray(data, mode='RGBA')

# Salvar
result.save(output_path, 'PNG')
print(f'✅ Logo com fundo transparente salva em: {output_path}')
print(f'Dimensões: {result.size}')
