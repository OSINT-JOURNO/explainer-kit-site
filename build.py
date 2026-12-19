# Rebuild index.html from src.html (inlines the India outline). Run:  python build.py
import os
h = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(h, 'src.html'), encoding='utf-8').read().replace('__INDIA__', open(os.path.join(h, 'media', 'india.json')).read())
open(os.path.join(h, 'index.html'), 'w', encoding='utf-8').write(s); print('index.html rebuilt')
