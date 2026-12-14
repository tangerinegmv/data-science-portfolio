import sys
import re
# leer de la entrada estandar (stdin)
for line in sys.stdin:
    # eliminar espacios en blanco y dividir (split)
    line = re.sub(r'[^A-Za-zÁÉÍÓÚáéíóúÑñ]', ' ', line)
    words = line.split()
    # TODO 

    # contar proceso
    for word in words:
         print('%s\t%s' % (word, 1))

