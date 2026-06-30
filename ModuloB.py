import json
from http.server import BaseHTTPRequestHandler, HTTPServer

class AlertCentralHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        
        if not post_data:
            self.send_error_response("Payload vazio")
            return
            
        try:
            dados = json.loads(post_data.decode('utf-8'))
        except json.JSONDecodeError:
            self.send_error_response("JSON inválido/quebrado")
            return

        if 'temperatura' not in dados or 'status' not in dados or dados['temperatura'] is None:
            self.send_error_response("Campos cruciais ausentes ou vazios")
            return

        try:
            temperatura = float(dados['temperatura'])
            status = str(dados['status'])
        except (ValueError, TypeError):
            self.send_error_response("Tipos de dados inválidos")
            return

        if temperatura > 70 or status == "manutencao":
            resposta = {"bloquear": True}
        else:
            resposta = {"bloquear": False}

        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(resposta).encode('utf-8'))

    def send_error_response(self, mensagem):
        self.send_response(400)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        resposta_erro = {"erro": "Bad Request", "mensagem": mensagem}
        self.wfile.write(json.dumps(resposta_erro).encode('utf-8'))

def run(port=8001):
    server_address = ('', port)
    httpd = HTTPServer(server_address, AlertCentralHandler)
    print(f"Módulo B (Servidor) rodando na porta {port}...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")

if __name__ == '__main__':
    run()