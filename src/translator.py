import os
from google.cloud import translate_v2 as translate
from typing import List, Dict

translate_client = translate.Client()

def translate_batch(items: List[Dict]) -> List[Dict]:
    texts = [i["title"] for i in items]
    results = translate_client.translate(texts, target_language="en")
    for item, res in zip(items, results):
        item["title_en"] = res["translatedText"]
        item["lang"] = res["detectedSourceLanguage"]
    return items