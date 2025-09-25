import gspread
import pandas as pd
from oauth2client.service_account import ServiceAccountCredentials
import os

# Configurações
GOOGLE_SHEET_URL = "https://docs.google.com/spreadsheets/d/1qBIKkEy17Hk8BKRv7kStGCGMEf2Cwq0TqE7zgCBbGHE/edit?gid=1714045056#gid=1714045056"

# Caminho local para salvar o arquivo no OneDrive
local_folder = r"C:\Users\jcardoso\ID Logistics\Documentos PBI - [CDPRIEX] DASHBOARD OPERACIONAL\Automatizações Py"
local_file_path = os.path.join(local_folder, "Problemas_blocado.csv")  # Alterado para CSV

# Autenticação com o Google Sheets
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name(
    r"C:/Users/jcardoso/OneDrive - ID Logistics/Documentos/Automatizações PBI/[CDPRIEX] Dashboard Operacional/automatizacao-python-9ad1adc1e64d.json", scope
)
gc = gspread.authorize(creds)

# Conectar à planilha e selecionar a aba correta
spreadsheet = gc.open_by_url(GOOGLE_SHEET_URL)
sheet = spreadsheet.worksheet("BLOCADO")  # Nome da aba conforme imagem

# Obter cabeçalhos reais da planilha
actual_headers = sheet.row_values(1)  # Pega a primeira linha como cabeçalhos
print("Cabeçalhos encontrados na planilha:", actual_headers)

if not actual_headers:
    raise ValueError("Nenhum cabeçalho encontrado! Verifique se a planilha está formatada corretamente.")

# Extrair dados da planilha para um DataFrame
data = sheet.get_all_records()
df = pd.DataFrame(data)

# Salvar o DataFrame como CSV, sobrescrevendo se já existir
df.to_csv(local_file_path, sep=';', index=False, encoding='utf-8-sig')

print(f"Arquivo salvo em: {local_file_path}")
