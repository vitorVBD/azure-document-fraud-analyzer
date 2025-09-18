"""
Script de configuração e instalação do DocumentFraudAnalyzer
"""

import os
import sys
import subprocess
from pathlib import Path

def instalar_dependencias():
    """Instala as dependências necessárias."""
    print("📦 Instalando dependências...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependências instaladas com sucesso!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao instalar dependências: {e}")
        return False

def criar_arquivo_env():
    """Cria o arquivo .env baseado no exemplo."""
    env_file = Path(".env")
    env_example = Path("config.env.example")
    
    if env_file.exists():
        print("⚠️  Arquivo .env já existe.")
        resposta = input("Deseja sobrescrever? (s/N): ").strip().lower()
        if resposta != 's':
            return True
    
    if not env_example.exists():
        print("❌ Arquivo config.env.example não encontrado.")
        return False
    
    try:
        # Copiar conteúdo do exemplo
        with open(env_example, 'r', encoding='utf-8') as f:
            conteudo = f.read()
        
        with open(env_file, 'w', encoding='utf-8') as f:
            f.write(conteudo)
        
        print("✅ Arquivo .env criado com sucesso!")
        print("📝 Edite o arquivo .env com suas credenciais do Azure AI Document Intelligence")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao criar arquivo .env: {e}")
        return False

def verificar_arquivos():
    """Verifica se todos os arquivos necessários estão presentes."""
    print("🔍 Verificando arquivos do projeto...")
    
    arquivos_necessarios = [
        "document_fraud_analyzer.py",
        "exemplo_uso.py",
        "requirements.txt",
        "config.env.example"
    ]
    
    arquivos_faltando = []
    
    for arquivo in arquivos_necessarios:
        if not Path(arquivo).exists():
            arquivos_faltando.append(arquivo)
    
    if arquivos_faltando:
        print(f"❌ Arquivos faltando: {', '.join(arquivos_faltando)}")
        return False
    else:
        print("✅ Todos os arquivos necessários estão presentes!")
        return True

def testar_importacao():
    """Testa se o módulo pode ser importado."""
    print("🧪 Testando importação do módulo...")
    
    try:
        import document_fraud_analyzer
        print("✅ Módulo importado com sucesso!")
        return True
    except ImportError as e:
        print(f"❌ Erro na importação: {e}")
        return False
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return False

def main():
    """Função principal de configuração."""
    print("🚀 CONFIGURAÇÃO DO ANALISADOR DE DOCUMENTOS ANTI-FRAUDE")
    print("=" * 60)
    
    # Verificar arquivos
    if not verificar_arquivos():
        print("❌ Configuração falhou: arquivos necessários não encontrados.")
        return
    
    # Instalar dependências
    if not instalar_dependencias():
        print("❌ Configuração falhou: não foi possível instalar dependências.")
        return
    
    # Criar arquivo .env
    if not criar_arquivo_env():
        print("❌ Configuração falhou: não foi possível criar arquivo .env.")
        return
    
    # Testar importação
    if not testar_importacao():
        print("❌ Configuração falhou: módulo não pode ser importado.")
        return
    
    print("\n🎉 CONFIGURAÇÃO CONCLUÍDA COM SUCESSO!")
    print("\n📋 PRÓXIMOS PASSOS:")
    print("1. Edite o arquivo .env com suas credenciais do Azure AI Document Intelligence")
    print("2. Execute: python exemplo_uso.py")
    print("3. Coloque seus documentos PDF na pasta do projeto")
    print("4. Use o analisador para detectar fraudes em documentos")
    
    print("\n📚 DOCUMENTAÇÃO:")
    print("- Leia o README.md para instruções detalhadas")
    print("- Consulte o código em document_fraud_analyzer.py")
    print("- Execute exemplo_uso.py para ver exemplos práticos")

if __name__ == "__main__":
    main()
