# 🤖 돌봄로봇 감정 분석 모델

> KoELECTRA 기반 한국어 감정 분류 시스템 (7-class)

## 📋 목차
- [모델 개요](#모델-개요)
- [성능 정보](#성능-정보)
- [설치 방법](#설치-방법)
- [사용 방법](#사용-방법)
- [API 문서](#api-문서)
- [파일 구조](#파일-구조)

---

## 🎯 모델 개요

### 기본 정보
- **모델명**: 돌봄로봇 감정 분석 모델 v1.0
- **베이스 모델**: KoELECTRA-base-v3 (monologg)
- **작업**: 7가지 감정 분류
- **프레임워크**: PyTorch + Hugging Face Transformers

### 감정 클래스
| ID | 감정 | 위험도 | 설명 |
|---|---|---|---|
| 0 | 분노 | 🔴 High | 화, 짜증, 격분 |
| 1 | 불안 | 🔴 High | 걱정, 두려움, 초조 |
| 2 | 행복 | 🟢 Low | 기쁨, 만족, 즐거움 |
| 3 | 슬픔 | 🟡 Medium | 우울, 외로움, 상실감 |
| 4 | 놀람 | 🟡 Medium | 깜짝, 당황, 놀라움 |
| 5 | 상처 | 🔴 High | 실망, 배신감, 마음의 아픔 |
| 6 | 중립 | 🟢 Low | 평온, 무덤덤 |

### 학습 데이터
- `train_clean.csv`: 기본 감정 데이터셋
- `elderly_emotion_all_clean.csv`: 노인 대상 감정 데이터
- `daejeon_junggu_emotion_risk.csv`: 대전 중구 감정/위험도 데이터
- **전처리**: 레이블 통일, 결측치 제거
- **분할 비율**: Train 80% / Validation 20% (stratified)

### 학습 설정
```python
epochs = 3
batch_size = 32
learning_rate = 2e-5
optimizer = AdamW
max_sequence_length = 128
```

---

## 📊 성능 정보

### 검증 정확도
- **Best Validation Accuracy**: [학습 시 출력된 값 기입]
- **검증 방법**: Stratified train-test split

### 사용 환경
- **최소 요구사항**: Python 3.8+, 4GB RAM
- **권장 환경**: Python 3.10+, GPU (CUDA 11.0+)
- **추론 속도**:
  - GPU: ~50 samples/sec
  - CPU: ~10 samples/sec

---

## 🔧 설치 방법

### 1. 저장소 클론 (또는 파일 다운로드)
```bash
git clone <repository-url>
cd emotion-model
```

### 2. 모델 파일 다운로드 ⭐ 중요!
모델 파일은 용량이 커서 GitHub에 포함되지 않습니다. 아래 링크에서 다운로드하세요:

**📥 다운로드 링크:**
[Google Drive 링크]
(https://drive.google.com/file/d/1vm1I2MLq8pH89wDJIncqWaG6kZf3KmCk/view?usp=drive_link)

다운로드 후 프로젝트 루트 디렉토리에 배치:
```bash
emotion-model/
├── emotion_model_best.pt  ⬅️ 여기에 배치
├── model.py
└── ...
```

### 3. 가상환경 생성 (권장)
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 4. 필수 라이브러리 설치
```bash
pip install -r requirements.txt
```

---

## 💻 사용 방법

### Python 코드로 사용

#### 기본 예측
```python
from model import EmotionModel

# 모델 로드
model = EmotionModel.load('emotion_model_best.pt')

# 단일 예측
result = model.predict("오늘 정말 기분이 좋아요!")
print(result)
# 출력:
# {
#     'text': '오늘 정말 기분이 좋아요!',
#     'emotion': '행복',
#     'emotion_id': 2,
#     'confidence': 0.9523,
#     'risk_level': 'low'
# }
```

#### 확률값 포함 예측
```python
result = model.predict("너무 외로워요...", return_probabilities=True)
print(result['probabilities'])
# 출력:
# {
#     '분노': 0.0234,
#     '불안': 0.1456,
#     '행복': 0.0123,
#     '슬픔': 0.7890,  # ← 가장 높은 확률
#     '놀람': 0.0156,
#     '상처': 0.0089,
#     '중립': 0.0052
# }
```

#### 배치 예측
```python
texts = [
    "화가 많이 나네요",
    "걱정이 돼요",
    "정말 행복해요"
]
results = model.predict_batch(texts)

for r in results:
    print(f"{r['text']} -> {r['emotion']} ({r['confidence']:.2%})")
# 출력:
# 화가 많이 나네요 -> 분노 (95.23%)
# 걱정이 돼요 -> 불안 (88.45%)
# 정말 행복해요 -> 행복 (97.12%)
```

### 명령줄(CLI)로 사용

#### 대화형 모드
```bash
python inference.py --interactive
```

#### 단일 텍스트 예측
```bash
python inference.py --text "너무 슬퍼요"
```

#### 파일 배치 예측
```bash
# 텍스트 파일에서 읽어서 예측
python inference.py --file sample_texts.txt

# 결과를 JSON 파일로 저장
python inference.py --file input.txt --output results.json
```

#### 커스텀 모델 경로 지정
```bash
python inference.py --model /path/to/model.pt --text "안녕하세요"
```

---

## 📚 API 문서

### EmotionModel 클래스

#### `__init__(model_path, device)`
모델 초기화

**Parameters:**
- `model_path` (str, optional): 학습된 모델 파일 경로
- `device` (str, optional): 'cuda' 또는 'cpu' (None이면 자동 선택)

**Example:**
```python
model = EmotionModel(model_path='emotion_model_best.pt', device='cuda')
```

#### `predict(text, return_probabilities)`
단일 텍스트 감정 예측

**Parameters:**
- `text` (str): 분석할 텍스트
- `return_probabilities` (bool): True시 모든 감정의 확률 반환

**Returns:**
- dict: 예측 결과
  - `text`: 입력 텍스트
  - `emotion`: 예측된 감정 (str)
  - `emotion_id`: 감정 ID (int)
  - `confidence`: 확신도 (float, 0~1)
  - `risk_level`: 위험도 ('low', 'medium', 'high')
  - `probabilities`: 전체 확률 분포 (옵션)

**Example:**
```python
result = model.predict("기분이 좋아요", return_probabilities=True)
```

#### `predict_batch(texts)`
여러 텍스트 배치 예측

**Parameters:**
- `texts` (List[str]): 텍스트 리스트

**Returns:**
- List[dict]: 예측 결과 리스트

**Example:**
```python
results = model.predict_batch(["기쁨", "슬픔", "분노"])
```

#### `load(model_path, device)` (classmethod)
모델 로드 클래스 메서드

**Parameters:**
- `model_path` (str): 모델 파일 경로
- `device` (str, optional): 디바이스

**Returns:**
- EmotionModel: 로드된 모델 인스턴스

**Example:**
```python
model = EmotionModel.load('emotion_model_best.pt')
```

---

## 📁 파일 구조

```
emotion-model/
├── emotion_model_best.pt      # 학습된 모델 가중치 (필수)
├── model.py                    # 모델 클래스 정의
├── inference.py                # CLI 추론 스크립트
├── requirements.txt            # 필수 라이브러리
├── config.json                 # 모델 설정 정보
├── README.md                   # 이 문서
├── QUICKSTART.md              # 빠른 시작 가이드
└── sample_texts.txt           # 테스트용 샘플 데이터
```

### 파일 설명
- **emotion_model_best.pt**: 학습 완료된 모델 체크포인트 (PyTorch state_dict)
- **model.py**: `EmotionModel` 클래스 정의 및 추론 로직
- **inference.py**: 명령줄에서 사용 가능한 추론 도구
- **requirements.txt**: 필요한 Python 패키지 목록
- **config.json**: 모델 메타데이터 및 학습 설정
- **sample_texts.txt**: 테스트용 샘플 문장 모음

---

## 🔍 사용 예제

### 예제 1: 실시간 돌봄 모니터링
```python
from model import EmotionModel

model = EmotionModel.load('emotion_model_best.pt')

# 돌봄 대상자의 발화 분석
utterances = [
    "오늘 손자가 와서 너무 좋았어요",
    "약 먹는 걸 자꾸 잊어버려서 걱정이에요",
    "혼자 있으니까 너무 외로워요"
]

high_risk_count = 0
for text in utterances:
    result = model.predict(text)
    print(f"발화: {text}")
    print(f"감정: {result['emotion']} | 위험도: {result['risk_level']}\n")
    
    if result['risk_level'] == 'high':
        high_risk_count += 1

if high_risk_count >= 2:
    print("⚠️ 알림: 고위험 감정이 감지되었습니다. 상담사 연결을 권장합니다.")
```

### 예제 2: 감정 패턴 분석
```python
import pandas as pd
from model import EmotionModel

model = EmotionModel.load('emotion_model_best.pt')

# CSV 파일에서 대화 로그 읽기
df = pd.read_csv('conversation_log.csv')

# 감정 예측 추가
results = model.predict_batch(df['text'].tolist())
df['emotion'] = [r['emotion'] for r in results]
df['confidence'] = [r['confidence'] for r in results]
df['risk_level'] = [r['risk_level'] for r in results]

# 감정 분포 분석
print(df['emotion'].value_counts())

# 고위험 발화만 필터링
high_risk_df = df[df['risk_level'] == 'high']
print(f"\n고위험 발화 {len(high_risk_df)}개 발견")
print(high_risk_df[['text', 'emotion', 'confidence']])
```

---



**Made with ❤️ for 돌봄로봇 프로젝트**
