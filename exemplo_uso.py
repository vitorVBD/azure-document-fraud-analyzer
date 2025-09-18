"""
Exemplo de uso do DocumentFraudAnalyzer
Este script demonstra como usar o analisador de documentos anti-fraude.
"""

import os
import sys
from pathlib import Path
from document_fraud_analyzer import DocumentFraudAnalyzer, FraudDetectionResult

def exemplo_analise_simples():
    """Exemplo básico de análise de documento."""
    print("=== EXEMPLO DE ANÁLISE SIMPLES ===")
    
    try:
        # Inicializar analisador
        analyzer = DocumentFraudAnalyzer()
        
        # Caminho para o documento (substitua pelo seu documento)
        documento = "documento_teste.pdf"
        
        if not os.path.exists(documento):
            print(f"❌ Documento não encontrado: {documento}")
            print("📝 Coloque um documento PDF na pasta do projeto e atualize o nome.")
            return
        
        print(f"🔍 Analisando documento: {documento}")
        
        # Analisar documento
        resultado = analyzer.analyze_document(documento)
        
        # Exibir resultado
        print(f"\n📊 RESULTADO DA ANÁLISE:")
        print(f"   Documento: {resultado.document_path}")
        print(f"   Tipo: {resultado.document_type}")
        print(f"   Fraude detectada: {'❌ SIM' if resultado.is_fraudulent else '✅ NÃO'}")
        print(f"   Score de confiança: {resultado.confidence_score:.2%}")
        
        if resultado.fraud_indicators:
            print(f"\n⚠️  INDICADORES DE FRAUDE:")
            for i, indicador in enumerate(resultado.fraud_indicators, 1):
                print(f"   {i}. {indicador}")
        else:
            print(f"\n✅ Nenhum indicador de fraude detectado.")
        
        # Gerar relatório completo
        relatorio = analyzer.generate_report(resultado)
        print(f"\n📋 RELATÓRIO COMPLETO:")
        print(relatorio)
        
        # Salvar resultado
        analyzer.save_result(resultado, "resultado_analise.json")
        print(f"\n💾 Resultado salvo em: resultado_analise.json")
        
    except Exception as e:
        print(f"❌ Erro na análise: {str(e)}")

def exemplo_analise_multiplos_documentos():
    """Exemplo de análise de múltiplos documentos."""
    print("\n=== EXEMPLO DE ANÁLISE MÚLTIPLOS DOCUMENTOS ===")
    
    try:
        # Inicializar analisador
        analyzer = DocumentFraudAnalyzer()
        
        # Lista de documentos para analisar
        documentos = [
            "documento1.pdf",
            "documento2.pdf", 
            "documento3.pdf"
        ]
        
        resultados = []
        
        for documento in documentos:
            if os.path.exists(documento):
                print(f"🔍 Analisando: {documento}")
                resultado = analyzer.analyze_document(documento)
                resultados.append(resultado)
                
                status = "❌ FRAUDE" if resultado.is_fraudulent else "✅ VÁLIDO"
                print(f"   Resultado: {status} (Confiança: {resultado.confidence_score:.2%})")
            else:
                print(f"⚠️  Documento não encontrado: {documento}")
        
        # Resumo dos resultados
        if resultados:
            print(f"\n📊 RESUMO DOS RESULTADOS:")
            print(f"   Total analisado: {len(resultados)}")
            print(f"   Documentos válidos: {sum(1 for r in resultados if not r.is_fraudulent)}")
            print(f"   Documentos suspeitos: {sum(1 for r in resultados if r.is_fraudulent)}")
            
            # Salvar todos os resultados
            for i, resultado in enumerate(resultados, 1):
                analyzer.save_result(resultado, f"resultado_{i}.json")
            
            print(f"💾 Resultados salvos em arquivos JSON individuais.")
        
    except Exception as e:
        print(f"❌ Erro na análise múltipla: {str(e)}")

def exemplo_analise_tipos_especificos():
    """Exemplo de análise com tipos específicos de documento."""
    print("\n=== EXEMPLO DE ANÁLISE COM TIPOS ESPECÍFICOS ===")
    
    try:
        # Inicializar analisador
        analyzer = DocumentFraudAnalyzer()
        
        # Diferentes tipos de documento
        tipos_documento = {
            "prebuilt-idDocument": "Documento de Identidade",
            "prebuilt-invoice": "Nota Fiscal",
            "prebuilt-receipt": "Recibo",
            "prebuilt-businessCard": "Cartão de Visita",
            "prebuilt-layout": "Layout Genérico"
        }
        
        documento = "documento_teste.pdf"
        
        if not os.path.exists(documento):
            print(f"❌ Documento não encontrado: {documento}")
            return
        
        print(f"🔍 Analisando documento com diferentes tipos:")
        
        for tipo, descricao in tipos_documento.items():
            try:
                print(f"\n📄 Tipo: {descricao} ({tipo})")
                resultado = analyzer.analyze_document(documento, tipo)
                
                status = "❌ FRAUDE" if resultado.is_fraudulent else "✅ VÁLIDO"
                print(f"   Resultado: {status}")
                print(f"   Confiança: {resultado.confidence_score:.2%}")
                print(f"   Indicadores: {len(resultado.fraud_indicators)}")
                
            except Exception as e:
                print(f"   ❌ Erro: {str(e)}")
        
    except Exception as e:
        print(f"❌ Erro na análise por tipos: {str(e)}")

def exemplo_configuracao_personalizada():
    """Exemplo de configuração personalizada."""
    print("\n=== EXEMPLO DE CONFIGURAÇÃO PERSONALIZADA ===")
    
    try:
        # Configuração personalizada (substitua pelos seus valores)
        endpoint_personalizado = "https://seu-recurso.cognitiveservices.azure.com/"
        chave_personalizada = "sua-chave-aqui"
        
        # Inicializar com configuração personalizada
        analyzer = DocumentFraudAnalyzer(
            endpoint=endpoint_personalizado,
            key=chave_personalizada
        )
        
        print("✅ Analisador configurado com credenciais personalizadas")
        print(f"   Endpoint: {endpoint_personalizado}")
        print(f"   Chave: {'*' * len(chave_personalizada)}")
        
        # Exemplo de uso
        documento = "documento_teste.pdf"
        if os.path.exists(documento):
            resultado = analyzer.analyze_document(documento)
            print(f"📊 Análise concluída com configuração personalizada")
            print(f"   Score: {resultado.confidence_score:.2%}")
        
    except Exception as e:
        print(f"❌ Erro na configuração personalizada: {str(e)}")

def verificar_configuracao():
    """Verifica se a configuração está correta."""
    print("=== VERIFICAÇÃO DE CONFIGURAÇÃO ===")
    
    # Verificar variáveis de ambiente
    endpoint = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT")
    key = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_KEY")
    
    print(f"🔧 Configuração atual:")
    print(f"   Endpoint: {'✅ Configurado' if endpoint else '❌ Não configurado'}")
    print(f"   Chave: {'✅ Configurado' if key else '❌ Não configurado'}")
    
    if not endpoint or not key:
        print(f"\n📝 Para configurar:")
        print(f"   1. Copie o arquivo 'config.env.example' para '.env'")
        print(f"   2. Edite o arquivo '.env' com suas credenciais do Azure")
        print(f"   3. Ou defina as variáveis de ambiente diretamente")
        return False
    
    # Testar conexão
    try:
        analyzer = DocumentFraudAnalyzer()
        print(f"✅ Conexão com Azure AI Document Intelligence estabelecida")
        return True
    except Exception as e:
        print(f"❌ Erro na conexão: {str(e)}")
        return False

def main():
    """Função principal com menu de opções."""
    print("🔍 ANALISADOR DE DOCUMENTOS ANTI-FRAUDE")
    print("=" * 50)
    
    # Verificar configuração primeiro
    if not verificar_configuracao():
        print(f"\n⚠️  Configure as credenciais antes de continuar.")
        return
    
    while True:
        print(f"\n📋 OPÇÕES DISPONÍVEIS:")
        print(f"1. Análise simples de documento")
        print(f"2. Análise de múltiplos documentos")
        print(f"3. Análise com tipos específicos")
        print(f"4. Configuração personalizada")
        print(f"5. Verificar configuração")
        print(f"0. Sair")
        
        opcao = input(f"\nEscolha uma opção (0-5): ").strip()
        
        if opcao == "1":
            exemplo_analise_simples()
        elif opcao == "2":
            exemplo_analise_multiplos_documentos()
        elif opcao == "3":
            exemplo_analise_tipos_especificos()
        elif opcao == "4":
            exemplo_configuracao_personalizada()
        elif opcao == "5":
            verificar_configuracao()
        elif opcao == "0":
            print("👋 Até logo!")
            break
        else:
            print("❌ Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
