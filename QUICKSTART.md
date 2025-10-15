# 🚀 빠른 시작 가이드

## 1️⃣ 모델 파일 준비
`emotion_model_best.pt` 파일을 프로젝트 폴더에 넣어주세요.

## 2️⃣ 라이브러리 설치
```bash
pip install -r requirements.txt
```

## 3️⃣ 사용 방법

### 방법 1: Python 코드로 사용
```python
from model import EmotionModel

# 모델 로드
model = EmotionModel.load('emotion_model_best.pt')

# 예측
result = model.predict("오늘 정말 기분이 좋아요!")
print(result)
# {'text': '오늘 정말 기분이 좋아요!', 'emotion': '행복', 'confidence': 0.95, 'risk_level': 'low'}
```

### 방법 2: 명령줄에서 사용

**대화형 모드:**
```bash
python inference.py --interactive
```

**단일 텍스트 예측:**
```bash
python inference.py --text "너무 화가 나요"
```

**파일 배치 예측:**
```bash
python inference.py --file sample_texts.txt --output results.json
```

## 4️⃣ 샘플 테스트
```bash
python inference.py --file sample_texts.txt
```

## ⚠️ 주의사항
- 첫 실행 시 KoELECTRA 모델을 다운로드하므로 인터넷 연결이 필요합니다
- GPU가 있으면 자동으로 사용되며, 없으면 CPU로 실행됩니다
- CPU 환경에서는 예측 속도가 다소 느릴 수 있습니다

## 📞 문제 해결
- `FileNotFoundError`: emotion_model_best.pt 파일 경로 확인
- `ModuleNotFoundError`: requirements.txt 재설치
- GPU 메모리 부족: 배치 크기 줄이기 또는 CPU 사용
