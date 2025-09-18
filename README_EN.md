# 🔍 Document Anti-Fraud Analyzer with Azure AI

This project implements an advanced document analysis system for fraud detection using **Azure AI Document Intelligence** and image processing techniques.

## 🚀 Features

- **Data extraction** using Azure AI Document Intelligence
- **Image quality analysis** to detect manipulations
- **Fraud indicator detection** based on multiple criteria
- **Support for multiple document types** (ID, Invoice, Receipt, etc.)
- **Detailed reports** with confidence scores
- **Batch analysis** of multiple documents
- **Flexible configuration** via environment variables

## 📋 Prerequisites

- Python 3.8 or higher
- Azure account with access to AI Document Intelligence
- Azure AI Document Intelligence API key

## 🛠️ Installation

### 1. Clone or download the project

```bash
git clone <repository-url>
cd analise_de_documento_azure_ai
```

### 2. Run the setup script

```bash
python setup.py
```

This script will:
- Install all necessary dependencies
- Create the `.env` file based on the example
- Verify everything is working correctly

### 3. Configure your credentials

Edit the `.env` file with your Azure credentials:

```env
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=https://your-resource.cognitiveservices.azure.com/
AZURE_DOCUMENT_INTELLIGENCE_KEY=your-api-key-here
```

## 🎯 Quick Start

### Simple Analysis

```python
from document_fraud_analyzer import DocumentFraudAnalyzer

# Initialize analyzer
analyzer = DocumentFraudAnalyzer()

# Analyze document
result = analyzer.analyze_document("my_document.pdf")

# Check result
if result.is_fraudulent:
    print("⚠️ Suspicious document detected!")
    for indicator in result.fraud_indicators:
        print(f"- {indicator}")
else:
    print("✅ Document appears valid")

print(f"Confidence score: {result.confidence_score:.2%}")
```

### Analysis with Specific Type

```python
# Analyze as identity document
result = analyzer.analyze_document(
    "id_document.pdf", 
    document_type="prebuilt-idDocument"
)

# Analyze as invoice
result = analyzer.analyze_document(
    "invoice.pdf", 
    document_type="prebuilt-invoice"
)
```

### Batch Analysis

```python
documents = ["doc1.pdf", "doc2.pdf", "doc3.pdf"]
results = []

for document in documents:
    result = analyzer.analyze_document(document)
    results.append(result)
    
    # Save individual result
    analyzer.save_result(result, f"result_{document}.json")
```

## 📊 Supported Document Types

| Type | Description | Recommended Use |
|------|-------------|-----------------|
| `prebuilt-document` | Generic document | General documents |
| `prebuilt-idDocument` | Identity document | ID, Driver's License, Passport |
| `prebuilt-invoice` | Invoice | Bills, invoices |
| `prebuilt-receipt` | Receipt | Receipts, vouchers |
| `prebuilt-businessCard` | Business card | Business cards |
| `prebuilt-layout` | Generic layout | Structured documents |

## 🔍 Detected Fraud Indicators

### Image Analysis
- **Low quality**: Low-resolution scans
- **Blurred image**: Possible manipulation or editing
- **High noise level**: Signs of digital editing
- **Color inconsistency**: Possible collage or montage

### Content Analysis
- **Extraction error**: Corrupted or illegible document
- **Duplicate information**: Inconsistent data
- **Suspicious characters**: Control or non-standard characters

### Structure Analysis
- **Missing elements**: Required fields absent
- **Inconsistencies**: Data that doesn't make sense together

## 📈 Confidence Score

The system calculates a confidence score from 0 to 1 (0% to 100%):

- **0.9 - 1.0**: Very reliable document
- **0.7 - 0.9**: Reliable document
- **0.5 - 0.7**: Document with some suspicions
- **0.3 - 0.5**: Suspicious document
- **0.0 - 0.3**: Very suspicious document

## 📋 Sample Report

```
=== ANTI-FRAUD ANALYSIS REPORT ===
Date/Time: 12/15/2024 14:30:25
Document: test_document.pdf
Type: prebuilt-document

RESULT:
⚠️  SUSPICIOUS DOCUMENT - POSSIBLE FRAUD
Confidence Score: 45%

FRAUD INDICATORS DETECTED:
1. Low image quality - possible low-quality scan
2. High noise level - possible digital editing
3. Duplicate or inconsistent information detected

IMAGE ANALYSIS:
- Quality: poor
- Blur Score: 25.30
- Edge Density: 0.0234
- Noise Level: 0.3456

EXTRACTED DATA:
- Pages: 1
- Tables: 0
- Entities: 5
- Key-Value Pairs: 3
```

## 🎮 Interactive Interface

Run the example script for an interactive interface:

```bash
python exemplo_uso.py
```

This script offers a menu with options for:
- Simple document analysis
- Multiple document analysis
- Analysis with specific types
- Custom configuration
- Configuration verification

## ⚙️ Advanced Configuration

### Environment Variables

```env
# Required
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=https://your-resource.cognitiveservices.azure.com/
AZURE_DOCUMENT_INTELLIGENCE_KEY=your-api-key-here

# Optional (for Managed Identity authentication)
AZURE_CLIENT_ID=your-client-id
AZURE_CLIENT_SECRET=your-client-secret
AZURE_TENANT_ID=your-tenant-id
```

### Programmatic Configuration

```python
# Use specific credentials
analyzer = DocumentFraudAnalyzer(
    endpoint="https://my-resource.cognitiveservices.azure.com/",
    key="my-key-here"
)

# Use Managed Identity (if configured)
from azure.identity import DefaultAzureCredential
analyzer = DocumentFraudAnalyzer(
    endpoint="https://my-resource.cognitiveservices.azure.com/",
    key=None  # Will use DefaultAzureCredential
)
```

## 🔧 Project Structure

```
analise_de_documento_azure_ai/
├── document_fraud_analyzer.py    # Main class
├── exemplo_uso.py                # Usage examples
├── teste_analisador.py           # Automated tests
├── setup.py                      # Setup script
├── requirements.txt              # Dependencies
├── config.env.example           # Configuration example
├── README.md                    # This documentation (Portuguese)
├── README_EN.md                 # This documentation (English)
├── INSTRUCOES_RAPIDAS.md        # Quick start guide
└── .env                         # Your credentials (created automatically)
```

## 📚 Dependencies

- `azure-ai-documentintelligence`: Official Azure AI Document Intelligence client
- `azure-identity`: Azure authentication
- `opencv-python`: Image processing
- `Pillow`: Image manipulation
- `numpy`: Numerical computation
- `pandas`: Data analysis
- `python-dotenv`: Environment variable management

## 🚨 Limitations and Considerations

### Technical Limitations
- Requires internet connection to use Azure AI
- Supports only image formats (PDF, PNG, JPG, etc.)
- Analysis based on heuristics, not 100% accurate

### Security Considerations
- Keep your API keys secure
- Don't commit the `.env` file to version control
- Use HTTPS for all communications

### Costs
- Azure AI Document Intelligence charges per transaction
- Monitor your usage to control costs
- Consider implementing cache for already analyzed documents

## 🐛 Troubleshooting

### Authentication Error
```
ValueError: Azure AI Document Intelligence endpoint and key are required
```
**Solution**: Check if the `.env` file is configured correctly.

### Import Error
```
ImportError: No module named 'azure.ai.documentintelligence'
```
**Solution**: Run `pip install -r requirements.txt` to install dependencies.

### File Error
```
FileNotFoundError: Document not found
```
**Solution**: Check if the document path is correct and if the file exists.

### Connection Error
```
azure.core.exceptions.ServiceRequestError
```
**Solution**: Check your internet connection and Azure credentials.

## 🤝 Contributing

1. Fork the project
2. Create a branch for your feature (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Open a Pull Request

## 📄 License

This project is under the MIT license. See the `LICENSE` file for more details.

## 📞 Support

For support and questions:
- Open an issue in the repository
- Consult the Azure AI Document Intelligence documentation
- Check error logs for more details

## 🔄 Updates

### Version 1.0.0
- Initial implementation
- Support for multiple document types
- Image quality analysis
- Fraud indicator detection
- Interactive interface

## 🌐 Documentation

- **English**: This file (README_EN.md)
- **Português**: [README.md](README.md)

---

**Developed with ❤️ using Azure AI Document Intelligence**
