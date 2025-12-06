# MOVIGATION-AI

여행 시간 기반 영화 추천 시스템

## 프로젝트 개요

사용자의 이동 시간(비행기, 기차 등)에 최적화된 영화 조합을 추천하는 AI 서비스입니다.

### 핵심 기능

- **런타임 기반 추천**: 이동 시간에 맞는 영화 조합 최적화
- **개인화**: 선호 장르, OTT 구독, 평점 기반 맞춤 추천
- **Cold Start 처리**: 신규 사용자 온보딩 시스템
- **하이브리드 모델**: 다중 추천 알고리즘 앙상블

## 프로젝트 구조

```
movigation-ai/
├── README.md                     # 프로젝트 개요 (현재 파일)
├── datas/                        # 데이터셋
│   └── archive/                 # MovieLens 25M
├── models/                       # AI 모델 (핵심)
│   └── item_cf/                 # Item-Based CF
│       └── v1_basic/            # 기본 프로토타입
│           └── README.md        # 상세 문서 ⭐
├── tests/                        # 테스트 코드
└── requirements.txt              # 의존성
```

## 기술 스택

### 환경

- **OS**: WSL Ubuntu 22.04
- **Python**: 3.11
- **GPU**: NVIDIA RTX 4060ti

### 핵심 라이브러리

- pandas, numpy, scipy
- scikit-learn

### 추천 알고리즘

| 알고리즘                   | 상태       | 위치                       |
| -------------------------- | ---------- | -------------------------- |
| Content-Based Filtering    | ✅ 완료    | -                          |
| Item-Based CF              | 🚧 진행 중 | `models/item_cf/v1_basic/` |
| Matrix Factorization (ALS) | 📋 예정    | -                          |
| Hybrid System              | 📋 예정    | -                          |

## 현재 작업

### Item-CF v1_basic (진행 중)

**상태**: 전처리 완료, 학습 준비 중

**주요 지표**:

- 데이터: 24.7M 평점 (99% 유지)
- 사용자: 162,357명
- 영화: 15,906개

**상세 문서**: [`models/item_cf/v1_basic/README.md`](models/item_cf/v1_basic/README.md)

## 빠른 시작

```bash
# 환경 설정
cd movigation-ai
python -m venv venv311
source venv311/bin/activate
pip install -r requirements.txt

# Item-CF 작업
cd models/item_cf/v1_basic
python scripts/run_preprocess.py  # 전처리
python scripts/run_train.py       # 학습
python scripts/run_evaluate.py    # 평가
```
