"""
돌봄로봇 감정 분석 모델
KoELECTRA 기반 7가지 감정 분류 모델
"""

import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from typing import Dict, List, Union
import warnings
warnings.filterwarnings('ignore')


class EmotionModel:
    """감정 분석 모델 클래스"""
    
    # 감정 레이블 매핑
    EMOTION_LABELS = {
        0: '분노',
        1: '불안', 
        2: '행복',
        3: '슬픔',
        4: '놀람',
        5: '상처',
        6: '중립'
    }
    
    # 위험도 매핑
    RISK_LEVELS = {
        '분노': 'high',
        '불안': 'high',
        '행복': 'low',
        '슬픔': 'medium',
        '놀람': 'medium',
        '상처': 'high',
        '중립': 'low'
    }
    
    def __init__(self, model_path: str = None, device: str = None):
        """
        Args:
            model_path: 학습된 모델 파일 경로 (.pt 파일)
            device: 'cuda' 또는 'cpu' (None이면 자동 선택)
        """
        self.device = device if device else ('cuda' if torch.cuda.is_available() else 'cpu')
        self.model_name = 'monologg/koelectra-base-v3-discriminator'
        
        # 토크나이저 로드
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        
        # 모델 로드
        self.model = AutoModelForSequenceClassification.from_pretrained(
            self.model_name,
            num_labels=len(self.EMOTION_LABELS)
        )
        
        # 학습된 가중치 로드
        if model_path:
            self.model.load_state_dict(torch.load(model_path, map_location=self.device))
            print(f"✅ 모델 로드 완료: {model_path}")
        
        self.model.to(self.device)
        self.model.eval()
        print(f"✅ 디바이스: {self.device}")
    
    def predict(self, text: str, return_probabilities: bool = False) -> Dict:
        """
        단일 텍스트에 대한 감정 예측
        
        Args:
            text: 분석할 텍스트
            return_probabilities: True시 모든 클래스의 확률값 반환
            
        Returns:
            {
                'text': 입력 텍스트,
                'emotion': 예측된 감정,
                'emotion_id': 감정 ID,
                'confidence': 확신도,
                'risk_level': 위험도,
                'probabilities': 전체 확률 분포 (옵션)
            }
        """
        # 토크나이징
        inputs = self.tokenizer.encode_plus(
            text,
            add_special_tokens=True,
            max_length=128,
            padding='max_length',
            return_tensors='pt',
            truncation=True
        )
        
        # 예측
        with torch.no_grad():
            input_ids = inputs['input_ids'].to(self.device)
            attention_mask = inputs['attention_mask'].to(self.device)
            
            outputs = self.model(input_ids=input_ids, attention_mask=attention_mask)
            logits = outputs.logits
            probs = torch.softmax(logits, dim=1)
            
            # 가장 높은 확률의 클래스 선택
            confidence, predicted_class = torch.max(probs, dim=1)
            predicted_class = predicted_class.item()
            confidence = confidence.item()
        
        emotion = self.EMOTION_LABELS[predicted_class]
        risk_level = self.RISK_LEVELS[emotion]
        
        result = {
            'text': text,
            'emotion': emotion,
            'emotion_id': predicted_class,
            'confidence': round(confidence, 4),
            'risk_level': risk_level
        }
        
        if return_probabilities:
            result['probabilities'] = {
                self.EMOTION_LABELS[i]: round(probs[0][i].item(), 4) 
                for i in range(len(self.EMOTION_LABELS))
            }
        
        return result
    
    def predict_batch(self, texts: List[str]) -> List[Dict]:
        """
        여러 텍스트에 대한 배치 예측
        
        Args:
            texts: 분석할 텍스트 리스트
            
        Returns:
            예측 결과 리스트
        """
        results = []
        for text in texts:
            results.append(self.predict(text))
        return results
    
    @classmethod
    def load(cls, model_path: str, device: str = None):
        """모델 로드를 위한 클래스 메서드"""
        return cls(model_path=model_path, device=device)


# 간단한 사용 예제
if __name__ == "__main__":
    # 모델 로드
    model = EmotionModel.load('emotion_model_best.pt')
    
    # 단일 예측
    result = model.predict("오늘 정말 기분이 좋아요!")
    print(result)
    
    # 확률값 포함 예측
    result_with_probs = model.predict("너무 외로워요...", return_probabilities=True)
    print(result_with_probs)
    
    # 배치 예측
    texts = [
        "화가 많이 나네요",
        "걱정이 돼요",
        "정말 행복해요"
    ]
    results = model.predict_batch(texts)
    for r in results:
        print(f"{r['text']} -> {r['emotion']} ({r['confidence']:.2%})")
