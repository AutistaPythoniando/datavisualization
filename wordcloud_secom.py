import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from wordcloud import WordCloud, STOPWORDS, ImageColorGenerator
import PIL.Image


#chamando biblioteca
secom_df = pd.read_excel("BASE FILTRADA V2_2024.xlsx")
conteudos_qualitativos = secom_df.dropna(subset=['Conteúdos'], axis=0)['Conteúdos']

#visualizar Conteúdos de linha específica
print(conteudos_qualitativos.iloc[100])

# juntar todas palavras da coluna em uma única string
conteudos_string = " ".join(s for s in conteudos_qualitativos)
print(conteudos_string)
#ver quantidade de palavras em única string'''
print("Quantidade de palavras: {}".format(len(conteudos_string)))

#remover palavras desnecessárias: como artigos, preposições, etc
stopwords = set(STOPWORDS)
#stopwords.update(["de", "e"])

#construindo uma máscara
python_mask = np.array(PIL.Image.open("microfone3.png"))
colormap = ImageColorGenerator(python_mask)
#def transform_format(val):
#    if val == 0:
#        return 255
#    else:
#        return val

# Transform your mask into a new one that will work with the function:
#transformed_python_mask = np.ndarray((python_mask.shape[0],python_mask.shape[1]), np.int32)

#for i in range(len(python_mask)):
#    transformed_python_mask[i] = list(map(transform_format, python_mask[i]))
        
#gerar uma wordcloud
wordcloud_secom = WordCloud(mask=python_mask,
                            background_color= "black",
                            contour_color="black",
                            #string_color="Reds",
                            contour_width=3,
                            max_words=30,
                            max_font_size=36,
                            min_font_size=12,
                            #random_state=42,
                            width=5, height=1).generate(conteudos_string)
wordcloud_secom.to_file("microfone3.png")
#wordcloud_secom.recolor(color_func=colormap)
#mostrar imagem final
plt.figure(figsize=(10,5), facecolor='k')
plt.imshow(wordcloud_secom, interpolation='bilinear')
plt.axis("off")
plt.tight_layout(pad=0)
plt.show()

#wordcloud_secom.to_file("chico_name.png")

#print("Break Point")
