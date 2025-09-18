"""
Análise de Documentos Anti-fraude com Azure AI Document Intelligence
Este módulo implementa funcionalidades para detectar possíveis fraudes em documentos
utilizando o Azure AI Document Intelligence e técnicas de análise de imagem.
"""

import os
import logging
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
from datetime import datetime
import json

import cv2
import numpy as np
from PIL import Image
import pandas as pd
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest, ContentFormat
from azure.core.credentials import AzureKeyCredential
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class FraudDetectionResult:
    """Resultado da análise de fraude em um documento."""
    document_path: str
    is_fraudulent: bool
    confidence_score: float
    fraud_indicators: List[str]
    analysis_timestamp: datetime
    document_type: str
    extracted_data: Dict[str, Any]
    image_analysis: Dict[str, Any]


class DocumentFraudAnalyzer:
    """
    Analisador de documentos para detecção de fraudes usando Azure AI Document Intelligence.
    """
    
    def __init__(self, endpoint: Optional[str] = None, key: Optional[str] = None):
        """
        Inicializa o analisador de documentos.
        
        Args:
            endpoint: Endpoint do Azure AI Document Intelligence
            key: Chave de API do Azure AI Document Intelligence
        """
        self.endpoint = endpoint or os.getenv("AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT")
        self.key = key or os.getenv("AZURE_DOCUMENT_INTELLIGENCE_KEY")
        
        if not self.endpoint or not self.key:
            raise ValueError("Endpoint e chave do Azure AI Document Intelligence são obrigatórios")
        
        # Inicializar cliente do Azure AI Document Intelligence
        self.client = DocumentIntelligenceClient(
            endpoint=self.endpoint,
            credential=AzureKeyCredential(self.key)
        )
        
        # Padrões suspeitos para detecção de fraude
        self.suspicious_patterns = {
            'cpf': r'\d{3}\.\d{3}\.\d{3}-\d{2}',
            'cnpj': r'\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}',
            'rg': r'\d{1,2}\.\d{3}\.\d{3}-\d{1}',
            'phone': r'\(\d{2}\)\s\d{4,5}-\d{4}',
            'email': r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        }
        
        # Tipos de documento suportados
        self.supported_document_types = [
            'prebuilt-document',
            'prebuilt-idDocument',
            'prebuilt-invoice',
            'prebuilt-receipt',
            'prebuilt-businessCard',
            'prebuilt-layout'
        ]
    
    def analyze_document(self, document_path: str, document_type: str = 'prebuilt-document') -> FraudDetectionResult:
        """
        Analisa um documento para detectar possíveis fraudes.
        
        Args:
            document_path: Caminho para o documento
            document_path: Tipo de documento para análise
            
        Returns:
            FraudDetectionResult: Resultado da análise
        """
        logger.info(f"Iniciando análise de fraude para: {document_path}")
        
        try:
            # Verificar se o arquivo existe
            if not os.path.exists(document_path):
                raise FileNotFoundError(f"Documento não encontrado: {document_path}")
            
            # Extrair dados do documento usando Azure AI
            extracted_data = self._extract_document_data(document_path, document_type)
            
            # Analisar imagem para detectar manipulações
            image_analysis = self._analyze_image_manipulation(document_path)
            
            # Detectar indicadores de fraude
            fraud_indicators = self._detect_fraud_indicators(extracted_data, image_analysis)
            
            # Calcular score de confiança
            confidence_score = self._calculate_confidence_score(fraud_indicators, image_analysis)
            
            # Determinar se é fraudulento
            is_fraudulent = confidence_score < 0.7 or len(fraud_indicators) > 2
            
            result = FraudDetectionResult(
                document_path=document_path,
                is_fraudulent=is_fraudulent,
                confidence_score=confidence_score,
                fraud_indicators=fraud_indicators,
                analysis_timestamp=datetime.now(),
                document_type=document_type,
                extracted_data=extracted_data,
                image_analysis=image_analysis
            )
            
            logger.info(f"Análise concluída. Score: {confidence_score:.2f}, Fraude: {is_fraudulent}")
            return result
            
        except Exception as e:
            logger.error(f"Erro na análise do documento: {str(e)}")
            raise
    
    def _extract_document_data(self, document_path: str, document_type: str) -> Dict[str, Any]:
        """
        Extrai dados do documento usando Azure AI Document Intelligence.
        
        Args:
            document_path: Caminho para o documento
            document_type: Tipo de documento
            
        Returns:
            Dict com os dados extraídos
        """
        try:
            with open(document_path, "rb") as f:
                document_content = f.read()
            
            # Analisar documento
            poller = self.client.begin_analyze_document(
                model_id=document_type,
                analyze_request=AnalyzeDocumentRequest(bytes_source=document_content),
                content_format=ContentFormat.MARKDOWN
            )
            
            result = poller.result()
            
            # Extrair informações relevantes
            extracted_data = {
                'content': result.content,
                'pages': len(result.pages) if result.pages else 0,
                'tables': len(result.tables) if result.tables else 0,
                'key_value_pairs': {},
                'entities': []
            }
            
            # Extrair pares chave-valor
            if result.key_value_pairs:
                for kv in result.key_value_pairs:
                    if kv.key and kv.value:
                        extracted_data['key_value_pairs'][kv.key.content] = kv.value.content
            
            # Extrair entidades
            if result.entities:
                for entity in result.entities:
                    extracted_data['entities'].append({
                        'content': entity.content,
                        'category': entity.category,
                        'confidence': entity.confidence
                    })
            
            return extracted_data
            
        except Exception as e:
            logger.error(f"Erro na extração de dados: {str(e)}")
            return {'error': str(e)}
    
    def _analyze_image_manipulation(self, document_path: str) -> Dict[str, Any]:
        """
        Analisa a imagem do documento para detectar manipulações.
        
        Args:
            document_path: Caminho para o documento
            
        Returns:
            Dict com resultados da análise de imagem
        """
        try:
            # Carregar imagem
            image = cv2.imread(document_path)
            if image is None:
                return {'error': 'Não foi possível carregar a imagem'}
            
            # Converter para escala de cinza
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # Análise de qualidade da imagem
            blur_score = cv2.Laplacian(gray, cv2.CV_64F).var()
            
            # Detecção de bordas
            edges = cv2.Canny(gray, 50, 150)
            edge_density = np.sum(edges > 0) / edges.size
            
            # Análise de histograma
            hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
            histogram_entropy = -np.sum(hist * np.log2(hist + 1e-7))
            
            # Detecção de ruído
            noise_level = self._estimate_noise_level(gray)
            
            # Análise de consistência de cores
            color_consistency = self._analyze_color_consistency(image)
            
            return {
                'blur_score': float(blur_score),
                'edge_density': float(edge_density),
                'histogram_entropy': float(histogram_entropy),
                'noise_level': float(noise_level),
                'color_consistency': color_consistency,
                'image_quality': 'good' if blur_score > 100 and noise_level < 0.1 else 'poor'
            }
            
        except Exception as e:
            logger.error(f"Erro na análise de imagem: {str(e)}")
            return {'error': str(e)}
    
    def _estimate_noise_level(self, image: np.ndarray) -> float:
        """
        Estima o nível de ruído na imagem.
        
        Args:
            image: Imagem em escala de cinza
            
        Returns:
            Nível de ruído estimado
        """
        # Aplicar filtro de mediana
        median = cv2.medianBlur(image, 5)
        
        # Calcular diferença
        diff = cv2.absdiff(image, median)
        
        # Calcular nível de ruído
        noise_level = np.mean(diff) / 255.0
        
        return noise_level
    
    def _analyze_color_consistency(self, image: np.ndarray) -> Dict[str, float]:
        """
        Analisa a consistência de cores na imagem.
        
        Args:
            image: Imagem colorida
            
        Returns:
            Dict com métricas de consistência
        """
        # Converter para HSV
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        
        # Calcular desvio padrão dos canais
        h_std = np.std(hsv[:, :, 0])
        s_std = np.std(hsv[:, :, 1])
        v_std = np.std(hsv[:, :, 2])
        
        return {
            'hue_consistency': float(h_std),
            'saturation_consistency': float(s_std),
            'value_consistency': float(v_std)
        }
    
    def _detect_fraud_indicators(self, extracted_data: Dict[str, Any], image_analysis: Dict[str, Any]) -> List[str]:
        """
        Detecta indicadores de fraude baseado nos dados extraídos e análise de imagem.
        
        Args:
            extracted_data: Dados extraídos do documento
            image_analysis: Resultados da análise de imagem
            
        Returns:
            Lista de indicadores de fraude encontrados
        """
        fraud_indicators = []
        
        # Verificar qualidade da imagem
        if image_analysis.get('image_quality') == 'poor':
            fraud_indicators.append("Qualidade de imagem baixa - possível digitalização de baixa qualidade")
        
        if image_analysis.get('blur_score', 0) < 50:
            fraud_indicators.append("Imagem muito borrada - possível manipulação")
        
        if image_analysis.get('noise_level', 0) > 0.2:
            fraud_indicators.append("Alto nível de ruído - possível edição digital")
        
        # Verificar consistência de cores
        color_consistency = image_analysis.get('color_consistency', {})
        if color_consistency.get('hue_consistency', 0) > 50:
            fraud_indicators.append("Inconsistência de cores - possível colagem ou edição")
        
        # Verificar dados extraídos
        if 'error' in extracted_data:
            fraud_indicators.append("Erro na extração de dados - documento pode estar corrompido")
        
        # Verificar padrões suspeitos
        content = extracted_data.get('content', '')
        if content:
            # Verificar se há informações duplicadas ou inconsistentes
            if self._check_duplicate_information(content):
                fraud_indicators.append("Informações duplicadas ou inconsistentes detectadas")
            
            # Verificar se há caracteres suspeitos
            if self._check_suspicious_characters(content):
                fraud_indicators.append("Caracteres suspeitos ou não padrão detectados")
        
        return fraud_indicators
    
    def _check_duplicate_information(self, content: str) -> bool:
        """
        Verifica se há informações duplicadas no conteúdo.
        
        Args:
            content: Conteúdo do documento
            
        Returns:
            True se houver duplicatas suspeitas
        """
        # Implementar lógica para detectar duplicatas
        # Por exemplo, verificar se o mesmo CPF aparece múltiplas vezes
        import re
        
        # Buscar CPFs
        cpf_pattern = r'\d{3}\.\d{3}\.\d{3}-\d{2}'
        cpfs = re.findall(cpf_pattern, content)
        
        # Se houver mais de um CPF diferente, pode ser suspeito
        if len(set(cpfs)) > 1:
            return True
        
        return False
    
    def _check_suspicious_characters(self, content: str) -> bool:
        """
        Verifica se há caracteres suspeitos no conteúdo.
        
        Args:
            content: Conteúdo do documento
            
        Returns:
            True se houver caracteres suspeitos
        """
        # Verificar caracteres não-ASCII ou caracteres de controle
        suspicious_chars = ['\x00', '\x01', '\x02', '\x03', '\x04', '\x05', '\x06', '\x07']
        
        for char in suspicious_chars:
            if char in content:
                return True
        
        return False
    
    def _calculate_confidence_score(self, fraud_indicators: List[str], image_analysis: Dict[str, Any]) -> float:
        """
        Calcula o score de confiança baseado nos indicadores de fraude.
        
        Args:
            fraud_indicators: Lista de indicadores de fraude
            image_analysis: Resultados da análise de imagem
            
        Returns:
            Score de confiança (0-1, onde 1 é mais confiável)
        """
        base_score = 1.0
        
        # Reduzir score baseado nos indicadores de fraude
        for indicator in fraud_indicators:
            if "Qualidade de imagem baixa" in indicator:
                base_score -= 0.1
            elif "Imagem muito borrada" in indicator:
                base_score -= 0.15
            elif "Alto nível de ruído" in indicator:
                base_score -= 0.2
            elif "Inconsistência de cores" in indicator:
                base_score -= 0.15
            elif "Erro na extração" in indicator:
                base_score -= 0.3
            elif "Informações duplicadas" in indicator:
                base_score -= 0.2
            elif "Caracteres suspeitos" in indicator:
                base_score -= 0.25
        
        # Ajustar baseado na qualidade da imagem
        if image_analysis.get('image_quality') == 'poor':
            base_score -= 0.1
        
        return max(0.0, min(1.0, base_score))
    
    def generate_report(self, result: FraudDetectionResult) -> str:
        """
        Gera um relatório detalhado da análise de fraude.
        
        Args:
            result: Resultado da análise
            
        Returns:
            Relatório em formato de texto
        """
        report = f"""
=== RELATÓRIO DE ANÁLISE ANTI-FRAUDE ===
Data/Hora: {result.analysis_timestamp.strftime('%d/%m/%Y %H:%M:%S')}
Documento: {result.document_path}
Tipo: {result.document_type}

RESULTADO:
{'⚠️  DOCUMENTO SUSPEITO - POSSÍVEL FRAUDE' if result.is_fraudulent else '✅ DOCUMENTO APARENTEMENTE VÁLIDO'}
Score de Confiança: {result.confidence_score:.2%}

INDICADORES DE FRAUDE DETECTADOS:
"""
        
        if result.fraud_indicators:
            for i, indicator in enumerate(result.fraud_indicators, 1):
                report += f"{i}. {indicator}\n"
        else:
            report += "Nenhum indicador de fraude detectado.\n"
        
        report += f"""
ANÁLISE DE IMAGEM:
- Qualidade: {result.image_analysis.get('image_quality', 'N/A')}
- Score de Blur: {result.image_analysis.get('blur_score', 0):.2f}
- Densidade de Bordas: {result.image_analysis.get('edge_density', 0):.4f}
- Nível de Ruído: {result.image_analysis.get('noise_level', 0):.4f}

DADOS EXTRAÍDOS:
- Páginas: {result.extracted_data.get('pages', 0)}
- Tabelas: {result.extracted_data.get('tables', 0)}
- Entidades: {len(result.extracted_data.get('entities', []))}
- Pares Chave-Valor: {len(result.extracted_data.get('key_value_pairs', {}))}
"""
        
        return report
    
    def save_result(self, result: FraudDetectionResult, output_path: str):
        """
        Salva o resultado da análise em um arquivo JSON.
        
        Args:
            result: Resultado da análise
            output_path: Caminho para salvar o arquivo
        """
        # Converter para dict serializável
        result_dict = {
            'document_path': result.document_path,
            'is_fraudulent': result.is_fraudulent,
            'confidence_score': result.confidence_score,
            'fraud_indicators': result.fraud_indicators,
            'analysis_timestamp': result.analysis_timestamp.isoformat(),
            'document_type': result.document_type,
            'extracted_data': result.extracted_data,
            'image_analysis': result.image_analysis
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(result_dict, f, indent=2, ensure_ascii=False)
        
        logger.info(f"Resultado salvo em: {output_path}")


def main():
    """
    Função principal para demonstração do uso do analisador.
    """
    try:
        # Inicializar analisador
        analyzer = DocumentFraudAnalyzer()
        
        # Exemplo de uso (substitua pelo caminho do seu documento)
        document_path = "exemplo_documento.pdf"
        
        if os.path.exists(document_path):
            # Analisar documento
            result = analyzer.analyze_document(document_path)
            
            # Gerar relatório
            report = analyzer.generate_report(result)
            print(report)
            
            # Salvar resultado
            analyzer.save_result(result, "resultado_analise.json")
        else:
            print(f"Documento não encontrado: {document_path}")
            print("Por favor, coloque um documento na pasta do projeto e atualize o caminho.")
    
    except Exception as e:
        logger.error(f"Erro na execução: {str(e)}")


if __name__ == "__main__":
    main()
