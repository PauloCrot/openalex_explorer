import os

EMAIL = "paulo.crot14@unifesp.br"
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

# 33 Estados soberanos da America Latina e Caribe (Padrao CEPAL / CELAC - ISO 3166-1 alpha-2)
LATAM_COUNTRIES = {
    # America do Sul (12)
    "AR": "Argentina",
    "BO": "Bolivia",
    "BR": "Brasil",
    "CL": "Chile",
    "CO": "Colombia",
    "EC": "Equador",
    "GY": "Guiana",
    "PY": "Paraguai",
    "PE": "Peru",
    "SR": "Suriname",
    "UY": "Uruguai",
    "VE": "Venezuela",
    # America Central (7)
    "BZ": "Belize",
    "CR": "Costa Rica",
    "SV": "El Salvador",
    "GT": "Guatemala",
    "HN": "Honduras",
    "NI": "Nicaragua",
    "PA": "Panama",
    # Caribe - Hispanico, Francofono e CARICOM (14)
    "AG": "Antigua e Barbuda",
    "BS": "Bahamas",
    "BB": "Barbados",
    "CU": "Cuba",
    "DM": "Dominica",
    "GD": "Granada",
    "HT": "Haiti",
    "JM": "Jamaica",
    "MX": "Mexico",
    "DO": "Republica Dominicana",
    "LC": "Santa Lucia",
    "KN": "Sao Cristovao e Nevis",
    "VC": "Sao Vicente e Granadinas",
    "TT": "Trinidad e Tobago",
}