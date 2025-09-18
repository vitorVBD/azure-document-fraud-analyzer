# 🔍 Analisador de Documentos Anti-fraude com Azure AI

Este projeto implementa um sistema avançado de análise de documentos para detecção de fraudes utilizando o **Azure AI Document Intelligence** e técnicas de processamento de imagem.

## 🚀 Funcionalidades

- **Extração de dados** usando Azure AI Document Intelligence
- **Análise de qualidade de imagem** para detectar manipulações
- **Detecção de indicadores de fraude** baseada em múltiplos critérios
- **Suporte a múltiplos tipos de documento** (ID, Nota Fiscal, Recibo, etc.)
- **Relatórios detalhados** com score de confiança
- **Análise em lote** de múltiplos documentos
- **Configuração flexível** via variáveis de ambiente

## 📋 Pré-requisitos

- Python 3.8 ou superior
- Conta do Azure com acesso ao AI Document Intelligence
- Chave de API do Azure AI Document Intelligence

## 🛠️ Instalação

### 1. Clone ou baixe o projeto

```bash
git clone <url-do-repositorio>
cd analise_de_documento_azure_ai
```

### 2. Execute o script de configuração

```bash
python setup.py
```

Este script irá:
- Instalar todas as dependências necessárias
- Criar o arquivo `.env` baseado no exemplo
- Verificar se tudo está funcionando corretamente

### 3. Configure suas credenciais

Edite o arquivo `.env` com suas credenciais do Azure:

```env
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=https://seu-recurso.cognitiveservices.azure.com/
AZURE_DOCUMENT_INTELLIGENCE_KEY=sua-chave-aqui
```

## 🎯 Uso Rápido

### Análise Simples

```python
from document_fraud_analyzer import DocumentFraudAnalyzer

# Inicializar analisador
analyzer = DocumentFraudAnalyzer()

# Analisar documento
resultado = analyzer.analyze_document("meu_documento.pdf")

# Verificar resultado
if resultado.is_fraudulent:
    print("⚠️ Documento suspeito detectado!")
    for indicador in resultado.fraud_indicators:
        print(f"- {indicador}")
else:
    print("✅ Documento aparentemente válido")

print(f"Score de confiança: {resultado.confidence_score:.2%}")
```

### Análise com Tipo Específico

```python
# Analisar como documento de identidade
resultado = analyzer.analyze_document(
    "documento_id.pdf", 
    document_type="prebuilt-idDocument"
)

# Analisar como nota fiscal
resultado = analyzer.analyze_document(
    "nota_fiscal.pdf", 
    document_type="prebuilt-invoice"
)
```

### Análise em Lote

```python
documentos = ["doc1.pdf", "doc2.pdf", "doc3.pdf"]
resultados = []

for documento in documentos:
    resultado = analyzer.analyze_document(documento)
    resultados.append(resultado)
    
    # Salvar resultado individual
    analyzer.save_result(resultado, f"resultado_{documento}.json")
```

## 📊 Tipos de Documento Suportados

| Tipo | Descrição | Uso Recomendado |
|------|-----------|-----------------|
| `prebuilt-document` | Documento genérico | Documentos em geral |
| `prebuilt-idDocument` | Documento de identidade | RG, CNH, Passaporte |
| `prebuilt-invoice` | Nota fiscal | Faturas, notas fiscais |
| `prebuilt-receipt` | Recibo | Comprovantes, recibos |
| `prebuilt-businessCard` | Cartão de visita | Cartões de negócio |
| `prebuilt-layout` | Layout genérico | Documentos estruturados |

## 🔍 Indicadores de Fraude Detectados

### Análise de Imagem
- **Qualidade baixa**: Digitalizações de baixa resolução
- **Imagem borrada**: Possível manipulação ou edição
- **Alto nível de ruído**: Sinais de edição digital
- **Inconsistência de cores**: Possível colagem ou montagem

### Análise de Conteúdo
- **Erro na extração**: Documento corrompido ou ilegível
- **Informações duplicadas**: Dados inconsistentes
- **Caracteres suspeitos**: Caracteres de controle ou não-padrão

### Análise de Estrutura
- **Falta de elementos**: Campos obrigatórios ausentes
- **Inconsistências**: Dados que não fazem sentido juntos

## 📈 Score de Confiança

O sistema calcula um score de confiança de 0 a 1 (0% a 100%):

- **0.9 - 1.0**: Documento muito confiável
- **0.7 - 0.9**: Documento confiável
- **0.5 - 0.7**: Documento com algumas suspeitas
- **0.3 - 0.5**: Documento suspeito
- **0.0 - 0.3**: Documento muito suspeito

## 📋 Exemplo de Relatório

```
=== RELATÓRIO DE ANÁLISE ANTI-FRAUDE ===
Data/Hora: 15/12/2024 14:30:25
Documento: documento_teste.pdf
Tipo: prebuilt-document

RESULTADO:
⚠️  DOCUMENTO SUSPEITO - POSSÍVEL FRAUDE
Score de Confiança: 45%

INDICADORES DE FRAUDE DETECTADOS:
1. Qualidade de imagem baixa - possível digitalização de baixa qualidade
2. Alto nível de ruído - possível edição digital
3. Informações duplicadas ou inconsistentes detectadas

ANÁLISE DE IMAGEM:
- Qualidade: poor
- Score de Blur: 25.30
- Densidade de Bordas: 0.0234
- Nível de Ruído: 0.3456

DADOS EXTRAÍDOS:
- Páginas: 1
- Tabelas: 0
- Entidades: 5
- Pares Chave-Valor: 3
```

## 🎮 Interface Interativa

Execute o script de exemplo para uma interface interativa:

```bash
python exemplo_uso.py
```

Este script oferece um menu com opções para:
- Análise simples de documento
- Análise de múltiplos documentos
- Análise com tipos específicos
- Configuração personalizada
- Verificação de configuração

## ⚙️ Configuração Avançada

### Variáveis de Ambiente

```env
# Obrigatórias
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=https://seu-recurso.cognitiveservices.azure.com/
AZURE_DOCUMENT_INTELLIGENCE_KEY=sua-chave-aqui

# Opcionais (para autenticação com Managed Identity)
AZURE_CLIENT_ID=seu-client-id
AZURE_CLIENT_SECRET=seu-client-secret
AZURE_TENANT_ID=seu-tenant-id
```

### Configuração Programática

```python
# Usar credenciais específicas
analyzer = DocumentFraudAnalyzer(
    endpoint="https://meu-recurso.cognitiveservices.azure.com/",
    key="minha-chave-aqui"
)

# Usar Managed Identity (se configurado)
from azure.identity import DefaultAzureCredential
analyzer = DocumentFraudAnalyzer(
    endpoint="https://meu-recurso.cognitiveservices.azure.com/",
    key=None  # Será usado DefaultAzureCredential
)
```

## 🔧 Estrutura do Projeto

```
analise_de_documento_azure_ai/
├── document_fraud_analyzer.py    # Classe principal
├── exemplo_uso.py                # Exemplos de uso
├── teste_analisador.py           # Testes automatizados
├── setup.py                      # Script de configuração
├── requirements.txt              # Dependências
├── config.env.example           # Exemplo de configuração
├── README.md                    # Esta documentação (Português)
├── README_EN.md                 # Documentação em Inglês
├── INSTRUCOES_RAPIDAS.md        # Guia de uso rápido
└── .env                         # Suas credenciais (criado automaticamente)
```

## 📚 Dependências

- `azure-ai-documentintelligence`: Cliente oficial do Azure AI Document Intelligence
- `azure-identity`: Autenticação do Azure
- `opencv-python`: Processamento de imagem
- `Pillow`: Manipulação de imagens
- `numpy`: Computação numérica
- `pandas`: Análise de dados
- `python-dotenv`: Gerenciamento de variáveis de ambiente

## 🚨 Limitações e Considerações

### Limitações Técnicas
- Requer conexão com internet para usar Azure AI
- Suporta apenas formatos de imagem (PDF, PNG, JPG, etc.)
- Análise baseada em heurísticas, não é 100% precisa

### Considerações de Segurança
- Mantenha suas chaves de API seguras
- Não commite o arquivo `.env` no controle de versão
- Use HTTPS para todas as comunicações

### Custos
- O Azure AI Document Intelligence cobra por transação
- Monitore seu uso para controlar custos
- Considere implementar cache para documentos já analisados

## 🐛 Solução de Problemas

### Erro de Autenticação
```
ValueError: Endpoint e chave do Azure AI Document Intelligence são obrigatórios
```
**Solução**: Verifique se o arquivo `.env` está configurado corretamente.

### Erro de Importação
```
ImportError: No module named 'azure.ai.documentintelligence'
```
**Solução**: Execute `pip install -r requirements.txt` para instalar as dependências.

### Erro de Arquivo
```
FileNotFoundError: Documento não encontrado
```
**Solução**: Verifique se o caminho do documento está correto e se o arquivo existe.

### Erro de Conexão
```
azure.core.exceptions.ServiceRequestError
```
**Solução**: Verifique sua conexão com a internet e as credenciais do Azure.

## 🤝 Contribuição

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 📞 Suporte

Para suporte e dúvidas:
- Abra uma issue no repositório
- Consulte a documentação do Azure AI Document Intelligence
- Verifique os logs de erro para mais detalhes

## 🔄 Atualizações

### Versão 1.0.0
- Implementação inicial
- Suporte a múltiplos tipos de documento
- Análise de qualidade de imagem
- Detecção de indicadores de fraude
- Interface interativa

## 🌐 Documentation

- **Português**: Este arquivo (README.md)
- **English**: [README_EN.md](README_EN.md)

---

**Desenvolvido com ❤️ usando Azure AI Document Intelligence**
