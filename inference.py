"""
감정 분석 추론 스크립트
명령줄에서 바로 사용 가능한 예측 도구
"""

import argparse
import json
from model import EmotionModel


def predict_single(model, text):
    """단일 텍스트 예측"""
    result = model.predict(text, return_probabilities=True)
    
    print("\n" + "="*70)
    print("📊 감정 분석 결과")
    print("="*70)
    print(f"💬 입력: {result['text']}")
    print(f"😊 감정: {result['emotion']}")
    print(f"📈 확신도: {result['confidence']:.2%}")
    print(f"⚠️  위험도: {result['risk_level'].upper()}")
    
    print("\n📊 전체 감정 확률:")
    for emotion, prob in result['probabilities'].items():
        bar = "█" * int(prob * 50)
        print(f"  {emotion:6s}: {bar} {prob:.2%}")
    print("="*70)
    
    return result


def predict_batch_from_file(model, input_file, output_file=None):
    """파일에서 텍스트를 읽어 배치 예측"""
    # 텍스트 파일 읽기
    with open(input_file, 'r', encoding='utf-8') as f:
        texts = [line.strip() for line in f if line.strip()]
    
    print(f"📂 {len(texts)}개의 텍스트를 {input_file}에서 로드")
    
    # 배치 예측
    results = model.predict_batch(texts)
    
    # 결과 출력
    print("\n" + "="*70)
    print("📊 배치 예측 결과")
    print("="*70)
    
    for i, result in enumerate(results, 1):
        print(f"{i}. {result['text'][:50]}...")
        print(f"   -> {result['emotion']} ({result['confidence']:.2%}) | 위험도: {result['risk_level']}")
    
    # 통계
    emotion_counts = {}
    risk_counts = {}
    for result in results:
        emotion_counts[result['emotion']] = emotion_counts.get(result['emotion'], 0) + 1
        risk_counts[result['risk_level']] = risk_counts.get(result['risk_level'], 0) + 1
    
    print("\n📈 감정 분포:")
    for emotion, count in emotion_counts.items():
        print(f"  {emotion}: {count}개 ({count/len(results)*100:.1f}%)")
    
    print("\n⚠️ 위험도 분포:")
    for risk, count in risk_counts.items():
        print(f"  {risk}: {count}개 ({count/len(results)*100:.1f}%)")
    
    # JSON 파일로 저장
    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        print(f"\n✅ 결과가 {output_file}에 저장되었습니다.")
    
    print("="*70)
    return results


def interactive_mode(model):
    """대화형 모드"""
    print("\n" + "="*70)
    print("🤖 대화형 감정 분석 모드")
    print("="*70)
    print("종료하려면 'quit' 또는 'exit'를 입력하세요.\n")
    
    while True:
        text = input("💬 텍스트 입력: ").strip()
        
        if text.lower() in ['quit', 'exit', '종료']:
            print("👋 종료합니다.")
            break
        
        if not text:
            continue
        
        predict_single(model, text)


def main():
    parser = argparse.ArgumentParser(description='돌봄로봇 감정 분석 추론 도구')
    
    parser.add_argument('--model', type=str, default='emotion_model_best.pt',
                        help='모델 파일 경로 (기본값: emotion_model_best.pt)')
    parser.add_argument('--text', type=str, help='분석할 텍스트')
    parser.add_argument('--file', type=str, help='배치 예측할 텍스트 파일 경로')
    parser.add_argument('--output', type=str, help='결과 저장 파일 경로 (JSON)')
    parser.add_argument('--interactive', action='store_true', help='대화형 모드')
    
    args = parser.parse_args()
    
    # 모델 로드
    print("🔄 모델 로딩 중...")
    model = EmotionModel.load(args.model)
    print("✅ 모델 로드 완료!\n")
    
    # 실행 모드 선택
    if args.text:
        # 단일 텍스트 예측
        predict_single(model, args.text)
    
    elif args.file:
        # 파일 배치 예측
        predict_batch_from_file(model, args.file, args.output)
    
    elif args.interactive:
        # 대화형 모드
        interactive_mode(model)
    
    else:
        # 기본: 대화형 모드
        interactive_mode(model)


if __name__ == "__main__":
    main()
