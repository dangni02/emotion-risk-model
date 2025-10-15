# 📤 GitHub 업로드 가이드

## 🎯 준비물
- [x] 모든 코드 파일 (model.py, inference.py 등)
- [x] .gitignore 파일
- [ ] emotion_model_best.pt (별도 관리)
- [ ] GitHub 계정

---

## 📋 방법 1: 모델 파일 제외하고 올리기 (추천) ⭐

### 1단계: 로컬 Git 저장소 초기화
```bash
cd emotion-model  # 프로젝트 폴더로 이동

# Git 초기화
git init

# .gitignore 확인 (*.pt가 포함되어 있는지)
cat .gitignore
```

### 2단계: 파일 추가 및 커밋
```bash
# 모든 파일 추가 (.gitignore에 있는 파일은 자동 제외)
git add .

# 커밋
git commit -m "Initial commit: 돌봄로봇 감정 분석 모델"
```

### 3단계: GitHub에 저장소 생성
1. https://github.com 접속
2. 우측 상단 '+' → 'New repository' 클릭
3. Repository name: `emotion-analysis-model` (원하는 이름)
4. Public/Private 선택
5. **'Create repository'** 클릭 (README, .gitignore 추가 안함)

### 4단계: GitHub에 푸시
```bash
# GitHub 저장소 연결
git remote add origin https://github.com/your-username/emotion-analysis-model.git

# 브랜치 이름 확인/변경
git branch -M main

# 푸시
git push -u origin main
```

### 5단계: 모델 파일 공유 설정
**옵션 A: Google Drive**
1. emotion_model_best.pt를 Google Drive에 업로드
2. '공유' 설정 → 링크가 있는 모든 사용자 접근 허용
3. 링크를 복사해서 README.md에 추가
4. README 수정 후 다시 푸시:
   ```bash
   git add README.md
   git commit -m "Add model download link"
   git push
   ```

**옵션 B: GitHub Release**
1. GitHub 저장소 페이지에서 'Releases' 클릭
2. 'Create a new release' 클릭
3. Tag: v1.0, Title: "v1.0 - Initial Release"
4. 'Attach binaries' 클릭 → emotion_model_best.pt 업로드
5. 'Publish release' 클릭

---

## 📋 방법 2: Git LFS 사용 (대용량 파일 직접 관리)

### 1단계: Git LFS 설치
**Mac:**
```bash
brew install git-lfs
```

**Windows:**
- https://git-lfs.github.com/ 에서 다운로드 및 설치

**Linux:**
```bash
sudo apt-get install git-lfs
```

### 2단계: Git LFS 설정
```bash
cd emotion-model

# LFS 초기화
git lfs install

# .pt 파일을 LFS로 추적
git lfs track "*.pt"

# .gitattributes 파일 추가
git add .gitattributes
```

### 3단계: 일반 Git 작업
```bash
# 모든 파일 추가 (모델 파일 포함)
git add .

# 커밋
git commit -m "Initial commit with model file"

# GitHub 저장소 생성 후 푸시
git remote add origin https://github.com/your-username/emotion-analysis-model.git
git branch -M main
git push -u origin main
```

**주의:** GitHub LFS는 무료 계정 기준 1GB 저장 / 1GB 대역폭 제한

---

## 📋 방법 3: Hugging Face Hub 사용 (AI 모델 전문 플랫폼)

### 1단계: Hugging Face 계정 생성
- https://huggingface.co/ 에서 가입

### 2단계: 모델 업로드
```python
# 라이브러리 설치
pip install huggingface_hub

# Python 스크립트로 업로드
from huggingface_hub import HfApi, create_repo

# 저장소 생성
repo_id = "your-username/emotion-model"
create_repo(repo_id, repo_type="model")

# 파일 업로드
api = HfApi()
api.upload_file(
    path_or_fileobj="emotion_model_best.pt",
    path_in_repo="emotion_model_best.pt",
    repo_id=repo_id,
)

# 나머지 파일들도 업로드
api.upload_folder(
    folder_path=".",
    repo_id=repo_id,
    ignore_patterns=[".git", "__pycache__", "*.pyc"]
)
```

### 3단계: 다운로드 방법 업데이트
```python
# model.py에 자동 다운로드 기능 추가
from huggingface_hub import hf_hub_download

model_path = hf_hub_download(
    repo_id="your-username/emotion-model",
    filename="emotion_model_best.pt"
)
```

---

## ✅ 팀원이 사용하는 방법

### GitHub에서 다운로드
```bash
# 코드 클론
git clone https://github.com/your-username/emotion-analysis-model.git
cd emotion-analysis-model

# 모델 파일 다운로드 (README 링크 참조)
# Google Drive / Release에서 다운로드 후
# 프로젝트 폴더에 배치

# 라이브러리 설치
pip install -r requirements.txt

# 실행
python inference.py --interactive
```

---

## 🔍 확인 사항

### 푸시 전 체크리스트
- [ ] .gitignore 파일이 있나요?
- [ ] *.pt 파일이 .gitignore에 포함되어 있나요?
- [ ] README.md에 모델 다운로드 링크가 있나요?
- [ ] requirements.txt가 최신인가요?
- [ ] 민감한 정보(API 키, 비밀번호)가 없나요?

### 푸시 후 체크리스트
- [ ] GitHub 저장소에서 파일들이 보이나요?
- [ ] README가 제대로 렌더링되나요?
- [ ] 모델 파일이 제외되었나요? (또는 LFS로 관리되나요?)
- [ ] 팀원이 clone해서 사용할 수 있나요?

---

## ❌ 일반적인 오류 해결

### "file is too large" 오류
```bash
# 이미 커밋한 경우 - 커밋 취소
git reset HEAD~1

# .gitignore에 *.pt 추가 후 다시 커밋
echo "*.pt" >> .gitignore
git add .gitignore
git commit -m "Add .gitignore"
```

### 이미 푸시한 대용량 파일 삭제
```bash
# Git 히스토리에서 완전히 제거
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch emotion_model_best.pt" \
  --prune-empty --tag-name-filter cat -- --all

# 강제 푸시 (주의!)
git push origin --force --all
```

### LFS 대역폭 초과
- 무료 계정: 1GB/월
- 해결: Google Drive로 변경 또는 유료 플랜 사용

---

## 💡 추천 워크플로우

1. **코드 개발**: GitHub에서 관리
2. **모델 파일**: Google Drive / Hugging Face에서 관리
3. **문서화**: README에 다운로드 링크 명시
4. **버전 관리**: Git tags로 릴리즈 관리

```bash
# 새 버전 릴리즈 시
git tag -a v1.1 -m "Version 1.1: 성능 개선"
git push origin v1.1
```

---

## 📞 도움이 필요하면

- GitHub Docs: https://docs.github.com/
- Git LFS: https://git-lfs.github.com/
- Hugging Face Hub: https://huggingface.co/docs/hub/

---

**🎉 완료되면 팀원들에게 저장소 링크를 공유하세요!**
