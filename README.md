# Tienda en Python

Autor: JOSE RICARDO IGLESIAS FERREIRO

Aplicación de tienda desarrollada en Python para la práctica de DevOps.

## Uso con Docker

### a) Cómo construir la imagen

Desde la raíz del proyecto:

```bash
docker build -t tienda-app .
````

### b) Cómo ejecutarla

```bash
docker run --rm tienda-app
```

### c) Variables de entorno

Por ahora la aplicación no requiere variables de entorno especiales.

### d) Salida esperada / pruebas

Al ejecutar el contenedor se lanza `main.py` y se muestra por consola el menú de la tienda (opciones de gestión de usuarios, productos y pedidos).
Comprueba que el programa permite navegar por las opciones sin errores.

