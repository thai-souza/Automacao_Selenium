import os
import re
import time
import pyautogui
import schedule
import psycopg2
from psycopg2 import sql

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from dotenv import load_dotenv



def executar_tarefa():
    load_dotenv()
    # Diretório onde os arquivos serão baixados
    download_path = os.getenv('ROTA')

    # Nomes dos arquivos que devem ser verificados
    file1 = os.path.join(download_path, 'Catraca 03.txt')
    file2 = os.path.join(download_path, 'Catraca 04.txt')
    combined_file = os.path.join(download_path, 'Catracas.txt')

    # Verificar e apagar os arquivos antigos, se existirem
    if os.path.exists(file1):
        print(f"Apagando arquivo antigo: {file1}")
        os.remove(file1)
    if os.path.exists(file2):
        print(f"Apagando arquivo antigo: {file2}")
        os.remove(file2)
    if os.path.exists(combined_file):
        print(f"Apagando arquivo antigo combinado: {combined_file}")
        os.remove(combined_file)

    # Configurar opções do Chfome (modo anônimo)
    chrome_options = Options()
    chrome_options.add_argument("--incognito")
    
    # Iniciar o navegador Chrome em modo anônimo
    nav = webdriver.Chrome(options=chrome_options)

    login = os.getenv('USER')
    senha = os.getenv('PASSWORD')

    try:
        login_input = WebDriverWait(nav, 10).until(
            EC.presence_of_element_located((By.ID, 'lblLogin'))
        )
        login_input.send_keys(login)
    except TimeoutException:
        print("Elemento 'lblLogin' não encontrado no tempo esperado.")

##########################################################| CATRACA NÚMERO 03 |##################################################################################


    nav.get(os.getenv('URL1'))
    time.sleep(5)

    # Login
    login_input = nav.find_element(By.ID, 'lblLogin')
    login_input.send_keys(login)
    time.sleep(3)

    senha_input = nav.find_element(By.ID, 'lblPass')
    senha_input.send_keys(senha)
    time.sleep(3)

    login_button = nav.find_element(By.LINK_TEXT, 'Entrar')
    login_button.click()
    time.sleep(3)

    # Botão dados
    botao_dados = nav.find_element(By.CSS_SELECTOR, "a[onclick='subComp(0, 8, 0);']")
    botao_dados.click()
    time.sleep(3)

    # Botão salvar
    botao_salvar = nav.find_element(By.PARTIAL_LINK_TEXT, "Salvar")
    botao_salvar.click()
    time.sleep(3)

    pyautogui.write('Catraca 03')
    time.sleep(3)

    pyautogui.press('enter')
    time.sleep(40)

    sair = nav.find_element(By.XPATH, "//a[center[text()='Sair']]")
    sair.click()
    time.sleep(3)

##########################################################| CATRACA NÚMERO 04 |######################################################################################

    nav.get(os.getenv('URL2'))
    time.sleep(5)

    # Login
    login_input = nav.find_element(By.ID, 'lblLogin')
    login_input.send_keys(login)
    time.sleep(3)

    senha_input = nav.find_element(By.ID, 'lblPass')
    senha_input.send_keys(senha)
    time.sleep(3)

    login_button = nav.find_element(By.LINK_TEXT, 'Entrar')
    login_button.click()
    time.sleep(5)

    # Botão dados
    botao_dados = nav.find_element(By.CSS_SELECTOR, "a[onclick='subComp(0, 8, 0);']")
    botao_dados.click()
    time.sleep(3)

    # Botão salvar
    botao_salvar = nav.find_element(By.PARTIAL_LINK_TEXT, "Salvar")
    botao_salvar.click()
    time.sleep(3)

    pyautogui.write('Catraca 04')
    time.sleep(3)

    pyautogui.press('enter')
    time.sleep(40)

    sair = nav.find_element(By.XPATH, "//a[center[text()='Sair']]")
    sair.click()
    time.sleep(3)
  
    combined_file_path = unir_arquivos()
    print(f"Arquivo combinado disponível em: {combined_file_path}")
    filtrar()

##########################################################| CATRACA NÚMERO 02 |######################################################################################

    # nav.get(os.getenv('URL3'))
    # time.sleep(5)

    # # Login
    # login_input = nav.find_element(By.ID, 'lblLogin')
    # login_input.send_keys(login)
    # time.sleep(3)

    # senha_input = nav.find_element(By.ID, 'lblPass')
    # senha_input.send_keys(senha)
    # time.sleep(3)

    # login_button = nav.find_element(By.LINK_TEXT, 'Entrar')
    # login_button.click()
    # time.sleep(3)

    # # Botão dados
    # botao_dados = nav.find_element(By.CSS_SELECTOR, "a[onclick='subComp(0, 8, 0);']")
    # botao_dados.click()
    # time.sleep(3)

    # # Botão salvar
    # botao_salvar = nav.find_element(By.PARTIAL_LINK_TEXT, "Salvar")
    # botao_salvar.click()
    # time.sleep(3)

    # pyautogui.write('Catraca 04')
    # time.sleep(3)

    # pyautogui.press('enter')
    # time.sleep(34)

    # sair = nav.find_element(By.XPATH, "//a[center[text()='Sair']]")
    # sair.click()
    # time.sleep(3)

##########################################################| MANIPULAÇÃO DOS ARQUIVOS TXT |###########################################################################

def unir_arquivos():
    # Diretório onde os arquivos foram baixados
    download_path = os.getenv('ROTA')

    # Nomes dos arquivos baixados
    file1 = os.path.join(download_path, 'Catraca 03.txt')
    file2 = os.path.join(download_path, 'Catraca 04.txt')
    combined_file = os.path.join(download_path, 'Catracas.txt')

    try:
        # Verificar se os arquivos existem
        if os.path.exists(file1) and os.path.exists(file2):
            print("Arquivos encontrados, iniciando a combinação...")

            # Verificação do conteúdo dos arquivos
            with open(file1, 'r', encoding='utf-8') as f1, open(file2, 'r', encoding='utf-8') as f2:
                data1 = f1.readlines()
                data2 = f2.readlines()

                # Verificação do conteúdo de cada arquivo
                if not data1:
                    print(f"O arquivo {file1} está vazio ou não contém dados.")
                if not data2:
                    print(f"O arquivo {file2} está vazio ou não contém dados.")

                # Se ambos os arquivos tiverem conteúdo, combinar
                if data1 and data2:
                    # Concatenar as linhas de ambos os arquivos
                    combined_data = data1 + data2

                    # Escrever o resultado no arquivo final
                    output_file = os.path.join(download_path, 'Catracas.txt')
                    with open(output_file, 'w', encoding='utf-8') as outfile:
                        outfile.writelines(combined_data)

                    print(f"Arquivos combinados e salvos em {output_file}")
                else:
                    print("Um dos arquivos está vazio. Verifique os dados antes de continuar.")
        else:
            print("Um ou ambos os arquivos não foram encontrados. Verifique os nomes e o diretório.")
    except Exception as e:
        print(f"Ocorreu um erro ao combinar os arquivos: {e}")
              
    return combined_file

##########################################################| Subir dados no Banco de Dados |##########################################################################

def filtrar():
    download_path = os.getenv('ROTA')
    arquivo_entrada = f'{download_path}\\Catracas.txt'

    # parâmetros
    db_params = {
        'database': os.getenv('DB_NAME'),
        'user': os.getenv('DB_USER'),
        'password': os.getenv('DB_PASSWORD'),
        'host': os.getenv('DB_HOST'),
        'port': os.getenv('DB_PORT')
    }

    # IDs específicos para filtrar
    ids_selecionados = [
        os.getenv('ID1'),
        os.getenv('ID2'),
        os.getenv('ID3'),
        os.getenv('ID4'),
        os.getenv('ID5'),
        os.getenv('ID6')
    ]

    # lista para armazenar os dados extraídos
    dados_extraidos = []

    # Faz a filtragem de texto pra capturar a data e o horário
    padrao_data_hora = re.compile(r'(\d{2}/\d{2}/\d{4} \d{2}:\d{2}:\d{2})')

    # lógica para abrir o arquivo e procurar pelas linhas que contenham os IDs
    with open(arquivo_entrada, 'r', encoding='utf-8') as file:
        linhas = file.readlines()
        for linha in linhas:
            for id in ids_selecionados:
                if id in linha:
                    # lógica para procurar a data e o horário na linha
                    match_data_hora = padrao_data_hora.search(linha)
                    if match_data_hora:
                        data_hora = match_data_hora.group(1)

                        # Pega o número (1 ou 2) que vem logo após a data/hora
                        pos_data_hora = match_data_hora.end()
                        numero = linha[pos_data_hora + 1]  # número referente a entrada e saída (1=entrada; 2=saída)

                        # Armazena os dados extraídos
                        dados_extraidos.append((id, data_hora.split()[0], data_hora.split()[1], numero))
                    break  # Se encontrar o ID, não precisa continuar procurando outros IDs na mesma linha

    # Verifica se encontrou alguma linha
    if dados_extraidos:
        conn = None  # Inicializa a conexão como None
        try:
            # Conecta ao banco de dados
            conn = psycopg2.connect(**db_params)
            cur = conn.cursor()

            # Cria a tabela se ela não existir
            cur.execute("""
                CREATE TABLE IF NOT EXISTS web_frequencia (
                    entry_id SERIAL PRIMARY KEY,
                    data DATE,
                    id_aluno_id VARCHAR,
                    hora TIME,
                    identificador CHAR(1)
                )
            """)

            # Verifica se a tabela está vazia
            cur.execute("SELECT COUNT(*) FROM web_frequencia")
            count = cur.fetchone()[0]

            if count == 0:
                # Se a tabela estiver vazia, insere todos os dados
                insert_query = sql.SQL("""
                    INSERT INTO web_frequencia (id_aluno_id, data, hora, identificador)
                    VALUES (%s, %s, %s, %s)
                """)
                cur.executemany(insert_query, dados_extraidos)
                print("Tabela vazia. Todos os dados foram inseridos.")
            else:
                # Se a tabela não estiver vazia, insere apenas os novos dados
                for dado in dados_extraidos:
                    cur.execute("""
                        SELECT COUNT(*) FROM web_frequencia
                        WHERE id_aluno_id = %s AND data = %s AND hora = %s AND identificador = %s
                    """, dado)
                    if cur.fetchone()[0] == 0:
                        cur.execute("""
                            INSERT INTO web_frequencia (id_aluno_id, data, hora, identificador)
                            VALUES (%s, %s, %s, %s)
                        """, dado)
                print("Apenas os novos dados foram inseridos.")

            # Commita as mudanças e fechar a conexão
            conn.commit()
            print("Operação concluída com sucesso.")

        except (Exception, psycopg2.Error) as error:
            print(f"Erro ao conectar ao PostgreSQL: {error}")

        finally:
            # Fecha a conexão apenas se ela foi estabelecida corretamente
            if conn is not None:
                cur.close()
                conn.close()
                print("Conexão com o banco de dados fechada.")
    else:
        print("Nenhum dado correspondente foi encontrado.")

##########################################################| Agendamento de tarefas para rodar em horários específicos |###############################################

schedule.every().day.at("13:48").do(executar_tarefa)
schedule.every().day.at("13:00").do(executar_tarefa)
schedule.every().day.at("15:00").do(executar_tarefa)
schedule.every().day.at("18:00").do(executar_tarefa)

while True:
    schedule.run_pending()
    time.sleep(1)
