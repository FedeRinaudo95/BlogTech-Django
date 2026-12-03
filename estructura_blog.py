# PREENTREGA 2: ESTRUCTURA DE DATOS DEL BLOG

# Diccionario con los datos del autor y una lista anidada.
perfil_autor = {
    "nombre": "Federico",
    "bio": "Comparto mis avances aprendiendo programación.",
    "especialidad": "Python",
    "redes_sociales": ["@federico_python", "@federico_dev"]
}

# Tupla con los estados posibles de una publicación.
estados_post = ("borrador", "publicado", "archivado")

# Set de etiquetas: Python está repetido, pero se guarda una sola vez.
etiquetas_blog = {
    "Python", "Django", "Web", "Backend", "Diccionarios", "Python"
}

# Lista con tres posts. Todos usan el mismo perfil de autor.
posts = [
    {
        "id": 1,
        "titulo": "Mis primeros pasos con Python",
        "autor": perfil_autor,
        "categoria": "Programación",
        "tags": ["Python", "Web"],
        "estado": estados_post[1]
    },
    {
        "id": 2,
        "titulo": "Qué es Django y para qué sirve",
        "autor": perfil_autor,
        "categoria": "Desarrollo web",
        "tags": ["Python", "Django", "Backend"],
        "estado": estados_post[0]
    },
    {
        "id": 3,
        "titulo": "Cómo organizar datos con diccionarios",
        "autor": perfil_autor,
        "categoria": "Estructuras de datos",
        "tags": ["Python", "Diccionarios"],
        "estado": estados_post[2]
    }
]

# Acceso al nombre del autor dentro del segundo post.
print("Autor del segundo post:", posts[1]["autor"]["nombre"])

# Mostrar la lista completa de publicaciones.
print("Lista de posts guardados:")
print(posts)

# Comprobar que las etiquetas no se repiten.
print("Etiquetas únicas del blog:")
print(etiquetas_blog)