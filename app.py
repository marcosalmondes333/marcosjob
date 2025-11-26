from flask import Flask, request, jsonify, render_template_string
import json

app = Flask(__name__)

# Página HTML para documentação e testes
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Serviço Web - Documentação</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        .section { margin-bottom: 30px; padding: 20px; border: 1px solid #ddd; border-radius: 5px; }
        .endpoint { background: #f5f5f5; padding: 15px; margin: 10px 0; }
        pre { background: #f4f4f4; padding: 10px; border-radius: 3px; }
        input, textarea, button { padding: 8px; margin: 5px; }
        textarea { width: 300px; }
    </style>
</head>
<body>
    <h1>Serviço Web - Documentação e Testes</h1>
    
    <div class="section">
        <h2>Endpoint GET /api/data/&lt;path_param&gt;</h2>
        <div class="endpoint">
            <h3>Testar GET:</h3>
            <input type="text" id="pathParam" placeholder="parâmetro de caminho" value="teste">
            <input type="text" id="queryParam" placeholder="parâmetro de query" value="valor_query">
            <input type="text" id="headerValue" placeholder="valor do cabeçalho" value="meu_header">
            <button onclick="testGet()">Testar GET</button>
            <div id="getResult"></div>
        </div>
    </div>

    <div class="section">
        <h2>Endpoint POST /api/data</h2>
        <div class="endpoint">
            <h3>Testar POST (JSON):</h3>
            <textarea id="jsonData" rows="4" cols="50">{"nome": "João", "idade": 30}</textarea><br>
            <button onclick="testPostJson()">Testar POST JSON</button>
            <div id="postJsonResult"></div>
        </div>
        
        <div class="endpoint">
            <h3>Testar POST (Formulário):</h3>
            <input type="text" id="formNome" placeholder="Nome" value="Maria">
            <input type="text" id="formEmail" placeholder="Email" value="maria@email.com">
            <button onclick="testPostForm()">Testar POST Formulário</button>
            <div id="postFormResult"></div>
        </div>
    </div>

    <div class="section">
        <h2>Documentação da API</h2>
        
        <h3>GET /api/data/&lt;path_param&gt;</h3>
        <p>Recebe dados de três formas:</p>
        <ul>
            <li><strong>Path parameter:</strong> parte do caminho da URL</li>
            <li><strong>Query parameter:</strong> via parâmetro 'q' na URL</li>
            <li><strong>Header:</strong> via cabeçalho 'X-Custom-Header'</li>
        </ul>
        
        <h3>POST /api/data</h3>
        <p>Recebe dados no corpo da requisição:</p>
        <ul>
            <li><strong>JSON:</strong> Content-Type: application/json</li>
            <li><strong>Formulário:</strong> Content-Type: application/x-www-form-urlencoded</li>
        </ul>
        
        <h3>Formatos de Resposta</h3>
        <ul>
            <li><strong>JSON:</strong> Resposta padrão em formato JSON</li>
            <li><strong>Texto:</strong> Adicione ?format=text à URL</li>
            <li><strong>HTML:</strong> Adicione ?format=html à URL</li>
        </ul>
    </div>

    <script>
        async function testGet() {
            const pathParam = document.getElementById('pathParam').value;
            const queryParam = document.getElementById('queryParam').value;
            const headerValue = document.getElementById('headerValue').value;
            
            try {
                const response = await fetch(`/api/data/${pathParam}?q=${queryParam}`, {
                    headers: {
                        'X-Custom-Header': headerValue
                    }
                });
                const result = await response.json();
                document.getElementById('getResult').innerHTML = `<pre>${JSON.stringify(result, null, 2)}</pre>`;
            } catch (error) {
                document.getElementById('getResult').innerHTML = `Erro: ${error}`;
            }
        }
        
        async function testPostJson() {
            const jsonData = document.getElementById('jsonData').value;
            
            try {
                const response = await fetch('/api/data', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: jsonData
                });
                const result = await response.json();
                document.getElementById('postJsonResult').innerHTML = `<pre>${JSON.stringify(result, null, 2)}</pre>`;
            } catch (error) {
                document.getElementById('postJsonResult').innerHTML = `Erro: ${error}`;
            }
        }
        
        async function testPostForm() {
            const formData = new URLSearchParams();
            formData.append('nome', document.getElementById('formNome').value);
            formData.append('email', document.getElementById('formEmail').value);
            
            try {
                const response = await fetch('/api/data', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/x-www-form-urlencoded'
                    },
                    body: formData
                });
                const result = await response.json();
                document.getElementById('postFormResult').innerHTML = `<pre>${JSON.stringify(result, null, 2)}</pre>`;
            } catch (error) {
                document.getElementById('postFormResult').innerHTML = `Erro: ${error}`;
            }
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    """Página inicial com documentação e formulários de teste"""
    return render_template_string(HTML_PAGE)

@app.route('/api/data/<path_param>', methods=['GET'])
def get_data(path_param):
    """Endpoint GET que recebe dados por path, query parameters e headers"""
    
    # Coletar dados das diferentes fontes
    query_param = request.args.get('q', '')
    custom_header = request.headers.get('X-Custom-Header', '')
    
    # Preparar resposta
    response_data = {
        "method": "GET",
        "path_parameter": path_param,
        "query_parameter": query_param,
        "custom_header": custom_header,
        "received_at": "2024-01-01T00:00:00Z",
        "status": "success"
    }
    
    # Determinar formato da resposta
    format_type = request.args.get('format', 'json')
    
    if format_type == 'text':
        # Resposta em texto simples
        text_response = f"""
        Dados recebidos via GET:
        - Path Parameter: {path_param}
        - Query Parameter: {query_param}
        - Custom Header: {custom_header}
        Status: success
        """
        return text_response, 200, {'Content-Type': 'text/plain'}
    
    elif format_type == 'html':
        # Resposta em HTML
        html_response = f"""
        <html>
        <head><title>Resposta GET</title></head>
        <body>
            <h1>Dados Recebidos</h1>
            <ul>
                <li><strong>Path Parameter:</strong> {path_param}</li>
                <li><strong>Query Parameter:</strong> {query_param}</li>
                <li><strong>Custom Header:</strong> {custom_header}</li>
            </ul>
            <p><strong>Status:</strong> success</p>
        </body>
        </html>
        """
        return html_response, 200, {'Content-Type': 'text/html'}
    
    else:
        # Resposta padrão em JSON
        return jsonify(response_data), 200

@app.route('/api/data', methods=['POST'])
def post_data():
    """Endpoint POST que recebe dados no corpo da requisição"""
    
    # Determinar o tipo de conteúdo
    content_type = request.headers.get('Content-Type', '')
    
    # Coletar dados baseado no Content-Type
    if 'application/json' in content_type:
        body_data = request.get_json()
        if body_data is None:
            return jsonify({
                "error": "Invalid JSON",
                "status": "error"
            }), 400
    elif 'application/x-www-form-urlencoded' in content_type:
        body_data = dict(request.form)
    else:
        body_data = {"raw_data": request.get_data(as_text=True)}
    
    # Preparar resposta
    response_data = {
        "method": "POST",
        "content_type": content_type,
        "body_data": body_data,
        "received_at": "2024-01-01T00:00:00Z",
        "status": "success"
    }
    
    # Determinar formato da resposta
    format_type = request.args.get('format', 'json')
    
    if format_type == 'text':
        text_response = f"""
        Dados recebidos via POST:
        - Content-Type: {content_type}
        - Body Data: {body_data}
        Status: success
        """
        return text_response, 200, {'Content-Type': 'text/plain'}
    
    elif format_type == 'html':
        html_response = f"""
        <html>
        <head><title>Resposta POST</title></head>
        <body>
            <h1>Dados Recebidos</h1>
            <ul>
                <li><strong>Content-Type:</strong> {content_type}</li>
                <li><strong>Body Data:</strong> {body_data}</li>
            </ul>
            <p><strong>Status:</strong> success</p>
        </body>
        </html>
        """
        return html_response, 200, {'Content-Type': 'text/html'}
    
    else:
        return jsonify(response_data), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)