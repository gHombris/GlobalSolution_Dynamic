import json
import os

FILE_PATH = "history.json"

def save_history(data_list):
    """Salva os dados no arquivo JSON."""
    try:
        with open(FILE_PATH, 'w', encoding='utf-8') as f:
            json.dump(data_list, f, ensure_ascii=False, indent=4)
        return True
    except Exception as e:
        print(f"Erro ao salvar arquivo: {e}")
        return False

def load_history():
    """Carrega os dados do arquivo JSON."""
    if not os.path.exists(FILE_PATH):
        return []
    try:
        with open(FILE_PATH, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Erro ao carregar arquivo: {e}")
        return []
