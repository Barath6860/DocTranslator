FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
ENV OFFLINE_TRANSLATION_MODELS=/app/translation-models
WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt \
    && pip install --no-cache-dir ctranslate2==4.7.1 sentencepiece==0.2.1 \
    && python -m spacy download en_core_web_sm \
    && python -m spacy download es_core_news_sm

COPY app.py mask_words.properties ./
COPY services/ services/
COPY static/ static/
COPY templates/ templates/

RUN python -m services.offline_translation \
    && python -c "from services.offline_translation import translate_offline; assert 'gato' in translate_offline('The cat sleeps.', 'eng-spa').lower(); assert 'cat' in translate_offline('El gato duerme.', 'spa-eng').lower()"
RUN mkdir -p /app/uploads && chown 10001:10001 /app/uploads
USER 10001:10001

CMD ["sh", "-c", "exec gunicorn --bind 0.0.0.0:${PORT:-8080} --workers 1 --threads 4 --timeout 120 --access-logfile - app:app"]
