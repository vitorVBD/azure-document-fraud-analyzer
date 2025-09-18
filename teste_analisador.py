"""
Script de teste para o DocumentFraudAnalyzer
Este script testa as funcionalidades principais do analisador.
"""

import os
import sys
import tempfile
from pathlib import Path
from document_fraud_analyzer import DocumentFraudAnalyzer, FraudDetectionResult

def criar_documento_teste():
    """Cria um documento de teste simples."""
    try:
        from PIL import Image, ImageDraw, ImageFont
        import numpy as np
        
        # Criar imagem de teste
        width, height = 800, 600
        image = Image.new('RGB', (width, height), color='white')
        draw = ImageDraw.Draw(image)
        
        # Adicionar texto de teste
        try:
            # Tentar usar uma fonte padrão
            font = ImageFont.load_default()
        except:
            font = None
        
        # Texto do documento
        texto = [
            "DOCUMENTO DE TESTE",
            "",
            "Nome: João da Silva",
            "CPF: 123.456.789-00",
            "RG: 12.345.678-9",
            "Data de Nascimento: 01/01/1990",
            "",
            "Este é um documento de teste para",
            "demonstração do analisador de fraudes.",
            "",
            "Assinatura: _________________"
        ]
        
        y_position = 50
        for linha in texto:
            if font:
                draw.text((50, y_position), linha, fill='black', font=font)
            else:
                draw.text((50, y_position), linha, fill='black')
            y_position += 30
        
        # Salvar como PNG
        documento_teste = "documento_teste.png"
        image.save(documento_teste, 'PNG')
        
        print(f"✅ Documento de teste criado: {documento_teste}")
        return documento_teste
        
    except ImportError:
        print("⚠️  Pillow não instalado. Criando arquivo de texto simples...")
        
        # Criar arquivo de texto simples
        documento_teste = "documento_teste.txt"
        with open(documento_teste, 'w', encoding='utf-8') as f:
            f.write("DOCUMENTO DE TESTE\n")
            f.write("Nome: João da Silva\n")
            f.write("CPF: 123.456.789-00\n")
            f.write("RG: 12.345.678-9\n")
        
        print(f"✅ Arquivo de teste criado: {documento_teste}")
        return documento_teste

def testar_configuracao():
    """Testa se a configuração está correta."""
    print("🧪 Testando configuração...")
    
    try:
        analyzer = DocumentFraudAnalyzer()
        print("✅ Configuração válida - analisador inicializado com sucesso")
        return True
    except Exception as e:
        print(f"❌ Erro na configuração: {e}")
        return False

def testar_analise_documento():
    """Testa a análise de um documento."""
    print("\n🧪 Testando análise de documento...")
    
    try:
        # Criar documento de teste
        documento = criar_documento_teste()
        
        # Inicializar analisador
        analyzer = DocumentFraudAnalyzer()
        
        # Analisar documento
        print(f"🔍 Analisando: {documento}")
        resultado = analyzer.analyze_document(documento)
        
        # Verificar resultado
        print(f"✅ Análise concluída:")
        print(f"   - Fraude detectada: {'Sim' if resultado.is_fraudulent else 'Não'}")
        print(f"   - Score de confiança: {resultado.confidence_score:.2%}")
        print(f"   - Indicadores: {len(resultado.fraud_indicators)}")
        
        # Gerar relatório
        relatorio = analyzer.generate_report(resultado)
        print(f"\n📋 Relatório gerado com sucesso")
        
        # Salvar resultado
        analyzer.save_result(resultado, "teste_resultado.json")
        print(f"💾 Resultado salvo em: teste_resultado.json")
        
        # Limpar arquivo de teste
        if os.path.exists(documento):
            os.remove(documento)
            print(f"🗑️  Arquivo de teste removido: {documento}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro na análise: {e}")
        return False

def testar_analise_imagem():
    """Testa a análise de imagem."""
    print("\n🧪 Testando análise de imagem...")
    
    try:
        # Criar documento de teste
        documento = criar_documento_teste()
        
        # Inicializar analisador
        analyzer = DocumentFraudAnalyzer()
        
        # Testar análise de imagem diretamente
        if documento.endswith('.png') or documento.endswith('.jpg'):
            print(f"🖼️  Analisando imagem: {documento}")
            image_analysis = analyzer._analyze_image_manipulation(documento)
            
            print(f"✅ Análise de imagem concluída:")
            print(f"   - Qualidade: {image_analysis.get('image_quality', 'N/A')}")
            print(f"   - Score de blur: {image_analysis.get('blur_score', 0):.2f}")
            print(f"   - Nível de ruído: {image_analysis.get('noise_level', 0):.4f}")
        
        # Limpar arquivo de teste
        if os.path.exists(documento):
            os.remove(documento)
        
        return True
        
    except Exception as e:
        print(f"❌ Erro na análise de imagem: {e}")
        return False

def testar_deteccao_fraude():
    """Testa a detecção de indicadores de fraude."""
    print("\n🧪 Testando detecção de fraude...")
    
    try:
        # Dados de teste
        extracted_data = {
            'content': 'Documento de teste com CPF: 123.456.789-00',
            'pages': 1,
            'tables': 0,
            'key_value_pairs': {'CPF': '123.456.789-00'},
            'entities': []
        }
        
        image_analysis = {
            'blur_score': 25.0,  # Baixo - suspeito
            'noise_level': 0.3,  # Alto - suspeito
            'image_quality': 'poor'
        }
        
        # Inicializar analisador
        analyzer = DocumentFraudAnalyzer()
        
        # Testar detecção de indicadores
        fraud_indicators = analyzer._detect_fraud_indicators(extracted_data, image_analysis)
        
        print(f"✅ Detecção de fraude concluída:")
        print(f"   - Indicadores encontrados: {len(fraud_indicators)}")
        for i, indicator in enumerate(fraud_indicators, 1):
            print(f"   {i}. {indicator}")
        
        # Testar cálculo de score
        confidence_score = analyzer._calculate_confidence_score(fraud_indicators, image_analysis)
        print(f"   - Score de confiança: {confidence_score:.2%}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro na detecção de fraude: {e}")
        return False

def testar_tipos_documento():
    """Testa diferentes tipos de documento."""
    print("\n🧪 Testando tipos de documento...")
    
    try:
        # Criar documento de teste
        documento = criar_documento_teste()
        
        # Inicializar analisador
        analyzer = DocumentFraudAnalyzer()
        
        # Tipos de documento para testar
        tipos = [
            'prebuilt-document',
            'prebuilt-layout'
        ]
        
        for tipo in tipos:
            try:
                print(f"📄 Testando tipo: {tipo}")
                resultado = analyzer.analyze_document(documento, tipo)
                print(f"   ✅ Sucesso - Score: {resultado.confidence_score:.2%}")
            except Exception as e:
                print(f"   ⚠️  Erro: {e}")
        
        # Limpar arquivo de teste
        if os.path.exists(documento):
            os.remove(documento)
        
        return True
        
    except Exception as e:
        print(f"❌ Erro no teste de tipos: {e}")
        return False

def executar_todos_testes():
    """Executa todos os testes."""
    print("🚀 EXECUTANDO TESTES DO ANALISADOR DE DOCUMENTOS")
    print("=" * 60)
    
    testes = [
        ("Configuração", testar_configuracao),
        ("Análise de Documento", testar_analise_documento),
        ("Análise de Imagem", testar_analise_imagem),
        ("Detecção de Fraude", testar_deteccao_fraude),
        ("Tipos de Documento", testar_tipos_documento)
    ]
    
    resultados = []
    
    for nome, teste in testes:
        print(f"\n{'='*20} {nome} {'='*20}")
        try:
            sucesso = teste()
            resultados.append((nome, sucesso))
        except Exception as e:
            print(f"❌ Erro inesperado em {nome}: {e}")
            resultados.append((nome, False))
    
    # Resumo dos resultados
    print(f"\n{'='*60}")
    print("📊 RESUMO DOS TESTES")
    print(f"{'='*60}")
    
    sucessos = 0
    for nome, sucesso in resultados:
        status = "✅ PASSOU" if sucesso else "❌ FALHOU"
        print(f"{nome:.<40} {status}")
        if sucesso:
            sucessos += 1
    
    print(f"\n🎯 RESULTADO FINAL: {sucessos}/{len(resultados)} testes passaram")
    
    if sucessos == len(resultados):
        print("🎉 Todos os testes passaram! O analisador está funcionando corretamente.")
    else:
        print("⚠️  Alguns testes falharam. Verifique a configuração e dependências.")
    
    return sucessos == len(resultados)

def main():
    """Função principal."""
    if len(sys.argv) > 1 and sys.argv[1] == "--help":
        print("🧪 TESTE DO ANALISADOR DE DOCUMENTOS ANTI-FRAUDE")
        print("\nUso:")
        print("  python teste_analisador.py           # Executa todos os testes")
        print("  python teste_analisador.py --help    # Mostra esta ajuda")
        print("\nTestes incluídos:")
        print("  - Configuração")
        print("  - Análise de Documento")
        print("  - Análise de Imagem")
        print("  - Detecção de Fraude")
        print("  - Tipos de Documento")
        return
    
    # Executar todos os testes
    sucesso = executar_todos_testes()
    
    # Código de saída
    sys.exit(0 if sucesso else 1)

if __name__ == "__main__":
    main()
