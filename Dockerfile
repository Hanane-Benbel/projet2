FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY templates ./templates

EXPOSE 5000

HEALTHCHECK --interval=10s --timeout=3s --retries=3 \ #ça veut dire que le conteneur sera vérifié toutes les 10 secondes, avec un délai d'attente de 3 secondes pour chaque vérification, et il sera considéré comme non sain après 3 échecs consécutifs.
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1
#cmd pour vérifier la santé du conteneur en envoyant une requête HTTP à l'URL de santé de l'application. Si la requête échoue, le conteneur sera considéré comme non sain.
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
#cmd pour démarrer l'application Flask en utilisant Gunicorn, un serveur d'applications WSGI pour Python. Il écoute sur toutes les interfaces réseau (0.0.0.0) sur le port 5000.