# MateMonstruos · Liga del Teide
# Copyright (c) 2026 David OZC. Todos los derechos reservados salvo lo indicado abajo.
# Obra bajo licencia Creative Commons Reconocimiento-NoComercial-SinObraDerivada 4.0
# Internacional (CC BY-NC-ND 4.0): https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es
# Se puede copiar y compartir con reconocimiento de autoría, sin uso comercial y sin
# modificaciones. Uso gratuito en centros educativos. Ver LICENSE.md.

import re
css=open('src/style.css').read()
js='\n'.join(open('src/'+f).read() for f in ['questions.js','creatures.js','audio.js','fx.js','game.js'])
t=open('src/index.tpl.html').read()
out=t.replace('/*CSS*/',css).replace('/*JS*/',js.replace('</script>','<\\/script>'))
open('index.html','w').write(out)
print(len(out)//1024,'KB')
