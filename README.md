# Sobre este repositorio
Este repositorio es una prueba de la libreria sklearn y es parte de la materia
programacion logica y funcional.

En este se realiza un arbol de decision clasificatorio con una base de datos
proveida por la libreria sklearn.
Este utiliza machine learning para realizar el arbol y muestra el arbol
que genero.

# Pruebas con max_depth
La variable max_depth determina la profundidad maxima de el arbol.
Se ajustara esta variable y luego se medira la precision de el arbol resultante.
Se probaran 3 valores distintos para esta variable:
    -2
    -4
    -None

## max_depth = 2
Se obtuvo el siguiente arbol y profundidad:
```
|--- proline <= 755.00
|   |--- od280/od315_of_diluted_wines <= 2.11
|   |   |--- class: 2
|   |--- od280/od315_of_diluted_wines >  2.11
|   |   |--- class: 1
|--- proline >  755.00
|   |--- flavanoids <= 2.17
|   |   |--- class: 2
|   |--- flavanoids >  2.17
|   |   |--- class: 0

score of the model: 0.9213483146067416
```
## max_depth = 4
Se obtuvo el siguiente arbol y profundidad:
```
|--- proline <= 755.00
|   |--- od280/od315_of_diluted_wines <= 2.11
|   |   |--- hue <= 0.94
|   |   |   |--- flavanoids <= 1.58
|   |   |   |   |--- class: 2
|   |   |   |--- flavanoids >  1.58
|   |   |   |   |--- class: 1
|   |   |--- hue >  0.94
|   |   |   |--- flavanoids <= 0.56
|   |   |   |   |--- class: 2
|   |   |   |--- flavanoids >  0.56
|   |   |   |   |--- class: 1
|   |--- od280/od315_of_diluted_wines >  2.11
|   |   |--- flavanoids <= 0.80
|   |   |   |--- class: 2
|   |   |--- flavanoids >  0.80
|   |   |   |--- alcohol <= 13.17
|   |   |   |   |--- class: 1
|   |   |   |--- alcohol >  13.17
|   |   |   |   |--- class: 1
|--- proline >  755.00
|   |--- flavanoids <= 2.17
|   |   |--- flavanoids <= 0.90
|   |   |   |--- class: 2
|   |   |--- flavanoids >  0.90
|   |   |   |--- class: 1
|   |--- flavanoids >  2.17
|   |   |--- magnesium <= 135.50
|   |   |   |--- class: 0
|   |   |--- magnesium >  135.50
|   |   |   |--- class: 1

score of the model: 0.9887640449438202
```

## max_depth = None
Se obtuvo el siguiente arbol y profundidad:
```
|--- proline <= 755.00
|   |--- od280/od315_of_diluted_wines <= 2.11
|   |   |--- hue <= 0.94
|   |   |   |--- flavanoids <= 1.58
|   |   |   |   |--- class: 2
|   |   |   |--- flavanoids >  1.58
|   |   |   |   |--- class: 1
|   |   |--- hue >  0.94
|   |   |   |--- alcohol <= 13.51
|   |   |   |   |--- class: 1
|   |   |   |--- alcohol >  13.51
|   |   |   |   |--- class: 2
|   |--- od280/od315_of_diluted_wines >  2.11
|   |   |--- flavanoids <= 0.80
|   |   |   |--- class: 2
|   |   |--- flavanoids >  0.80
|   |   |   |--- alcohol <= 13.17
|   |   |   |   |--- class: 1
|   |   |   |--- alcohol >  13.17
|   |   |   |   |--- alcohol <= 13.36
|   |   |   |   |   |--- class: 0
|   |   |   |   |--- alcohol >  13.36
|   |   |   |   |   |--- class: 1
|--- proline >  755.00
|   |--- flavanoids <= 2.17
|   |   |--- malic_acid <= 2.08
|   |   |   |--- class: 1
|   |   |--- malic_acid >  2.08
|   |   |   |--- class: 2
|   |--- flavanoids >  2.17
|   |   |--- color_intensity <= 3.43
|   |   |   |--- class: 1
|   |   |--- color_intensity >  3.43
|   |   |   |--- class: 0

score of the model: 1.0
```

## conclusion de profundidad de arbol
como se nota, mientras mayor el limite mejor la precision. Sin embargo esto
aumento en gran cantidad la cantidad de decisiones y por ende la cantidad de tiempo 
que tomara en realizar una decision el arbol.
Ademas se nota como la precision no aumenta de gran forma de 2 a 4 y aumenta aproximadamente 
0.02 de 4 a ninguno. Por lo que el aumento en complejidad no parece coresponder linealmente
a un auemento de precision.

# Opiniones de resultados
Como en casi cualquier problema de esta area, siempre hay una libreria de python que cuenta con
la solucion a ese problema.

Es impresionante ver la documentacion de sklearn y ver la enorme variedad de diferentes funciones,
metodos, herramientas, etc... Para el machine learning.
Esta libreria es una muestra de el gran beneficio a el trabajo colaborativo para un bien comun. Con
estas herramientas es mucho mas facil realizar trabajos de aprendizaje de maquina y de analisis de datos
pues en vez de requerir buscar de varias fuentes y entender como funciona existe un solo metodo que realiza
lo que buscas, es solo cuestion de encontrarlo.

Esta practica resulto mucho mas simple de lo que pense por que aunque al inicio existen muchos terminos los
cuales intimidan, una vez investigas realmente solo ocupas entender 3 o 4 cosas para poder realizar correctamente
esta practica.

# Es mi base de conocimientos adecuada?
Mi base de conocimientos (la de el equipo de agricultura) es una la cual no considero adecuada para este tipo
de estructura.
Esto es pues nuestro software responde a la pregunta ¿cuales enferemedades tiene mi planta de fresa?. Esta pregunta
espera recibir una lista de enfermedades. Por ende no se clasifican las enfermedades y no hace sentido utilizar
un arbol clasificatorio


