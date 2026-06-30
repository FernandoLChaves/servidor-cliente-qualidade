import json
import urllib.request
import urllib.error

def enviar_dados(payload_dict, enviar_quebrado=False):
    url = "http://localhost:8001"

    if enviar_quebrado:
        data = b"{'id_estacao': 1, 'temperatura': , status: 'erro'}" 
    else:
        data = json.dumps(payload_dict).encode('utf-8')
        
    req = urllib.request.Request(
        url, 
        data=data, 
        headers={'Content-Type': 'application/json'}, 
        method='POST'
    )
    
    print(f"Enviando: {payload_dict if not enviar_quebrado else 'JSON Quebrado'}")
    
    try:
        with urllib.request.urlopen(req) as response:
            status_code = response.getcode()
            response_body = response.read().decode('utf-8')
            print(f"Código HTTP recebido: {status_code}")
            print(f"Resposta do Servidor: {response_body}\n")
    except urllib.error.HTTPError as e:
        print(f"Código HTTP de Erro recebido: {e.code}")
        print(f"Resposta de Erro do Servidor: {e.read().decode('utf-8')}\n")
    except urllib.error.URLError as e:
        print(f"Falha ao conectar ao servidor: {e.reason}\n")

def main():

    # Cenário 1: Integração Normal
    # print("--- Executando Cenário 1 ---")
    # payload = {"id_estacao": "EST-01", "temperatura": 35, "status": "carregando"}
    # enviar_dados(payload)

    # Cenário 2: Integração Crítica (Superaquecimento)
    # print("--- Executando Cenário 2 ---")
    # payload = {"id_estacao": "EST-01", "temperatura": 85, "status": "carregando"}
    # enviar_dados(payload)

    # Cenário 3: Tratamento de Erro (Campos ausentes ou JSON Quebrado)
    print("--- Executando Cenário 3 ---")
    # Exemplo A: Temperatura vazia/ausente
    # payload = {"id_estacao": "EST-01", "status": "carregando"} 
    # enviar_dados(payload)
    # Exemplo B: Enviar string malformada (Descomente abaixo se quiser testar a quebra física do JSON)
    enviar_dados({}, enviar_quebrado=True)

if __name__ == '__main__':
    main()