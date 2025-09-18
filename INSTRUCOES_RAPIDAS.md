# 🚀 Instruções Rápidas - Analisador de Documentos Anti-fraude

## ⚡ Configuração em 3 Passos

### 1. Instalar Dependências
```bash
python setup.py
```

### 2. Configurar Credenciais
Edite o arquivo `.env` com suas credenciais do Azure:
```env
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=https://seu-recurso.cognitiveservices.azure.com/
AZURE_DOCUMENT_INTELLIGENCE_KEY=sua-chave-aqui
```

### 3. Testar
```bash
python teste_analisador.py
```

## 🎯 Uso Básico

### Análise Simples
```python
from document_fraud_analyzer import DocumentFraudAnalyzer

analyzer = DocumentFraudAnalyzer()
resultado = analyzer.analyze_document("meu_documento.pdf")

if resultado.is_fraudulent:
    print("⚠️ Documento suspeito!")
else:
    print("✅ Documento válido")
```

### Interface Interativa
```bash
python exemplo_uso.py
```

## 📋 Arquivos do Projeto

- `document_fraud_analyzer.py` - Classe principal
- `exemplo_uso.py` - Exemplos e interface interativa
- `teste_analisador.py` - Testes automatizados
- `setup.py` - Configuração automática
- `requirements.txt` - Dependências
- `README.md` - Documentação completa

## 🔧 Solução de Problemas

### Erro de Configuração
```bash
# Verificar se o arquivo .env existe
ls -la .env

# Recriar arquivo .env
cp config.env.example .env
# Editar .env com suas credenciais
```

### Erro de Dependências
```bash
pip install -r requirements.txt
```

### Erro de Importação
```bash
python -c "import document_fraud_analyzer; print('OK')"
```

## 📞 Suporte

- Leia o `README.md` para documentação completa
- Execute `python exemplo_uso.py` para exemplos práticos
- Execute `python teste_analisador.py` para verificar se tudo está funcionando

---

**Pronto para usar! 🎉**
