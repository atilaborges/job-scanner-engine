"""Extract common labels from locally supplied vacancy-detail text."""
import re


def extract_detail_fields(text):
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    normalized = re.sub(r"\\s+", " ", text).strip()
    patterns = {
        "work_schedule": r"(?:HORÁRIO DE TRABALHO\\s*[:\\-]?\\s*)(.*?)(?=\\s+(?:MODELO DE CONTRATAÇÃO|POR QUE|LOCAL DE TRABALHO|MODALIDADE|Publicado:|Expira:)|$)",
        "contract_type": r"(?:MODELO DE CONTRATAÇÃO\\s*[:\\-]?\\s*)(.*?)(?=\\s+(?:POR QUE|LOCAL DE TRABALHO|MODALIDADE|Publicado:|Expira:)|$)",
        "workplace": r"(?:Local de trabalho\\s*:\\s*)(.*?)(?=\\s+(?:Modalidade\\s*:|Publicado\\s*:|Expira\\s*:)|$)",
        "work_mode": r"(?:Modalidade\\s*:\\s*)(.*?)(?=\\s+(?:Publicado\\s*:|Expira\\s*:)|$)",
        "published": r"(?:Publicado\\s*:\\s*)(\\d{2}/\\d{2}/\\d{4})",
        "expires": r"(?:Expira\\s*:\\s*)(\\d{2}/\\d{2}/\\d{4})",
    }
    result = {}
    for key, pattern in patterns.items():
        match = re.search(pattern, normalized, re.IGNORECASE)
        result[key] = match.group(1).strip() if match else None
    return result
