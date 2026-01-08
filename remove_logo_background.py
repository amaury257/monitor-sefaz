from PIL import Image
import numpy as np

# Caminho da imagem original
input_path = r'C:/Users/dahauto gleen/.gemini/antigravity/brain/3fac7741-8fbf-4d81-905e-30a7cd802505/uploaded_image_1767879799933.png'
output_path = r'c:\dell\Python\SEFAZ\brennand_logo_transparent.png'

# Abrir a imagem
img = Image.open(input_path).convert('RGBA')
data = np.array(img)

# Extrair canais RGB
red, green, blue, alpha = data[:, :, 0], data[:, :, 1], data[:, :, 2], data[:, :, 3]

# Criar máscara para pixels escuros (fundo)
# Vamos considerar pixels muito escuros (próximos de preto/cinza escuro) como fundo
# Ajuste o threshold conforme necessário
dark_threshold = 50  # Pixels com todos os canais RGB abaixo deste valor serão removidos

# Criar máscara: True onde o pixel é escuro (fundo a remover)
is_dark = (red < dark_threshold) & (green < dark_threshold) & (blue < dark_threshold)

# Tornar transparentes os pixels escuros
data[is_dark] = [0, 0, 0, 0]  # RGBA = (0, 0, 0, 0) = totalmente transparente

# Criar nova imagem
result = Image.fromarray(data, 'RGBA')

# Salvar
result.save(output_path, 'PNG')
print(f'Logo com fundo transparente salva em: {output_path}')
print(f'Dimensões: {result.size}')
