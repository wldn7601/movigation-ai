import pandas as pd
import time
import os

def analyze_csv(file_path, description, id_column='movieId'):
    print(f"[{description}] 파일을 읽는 중입니다...")
    print(f"경로: {file_path}")
    start_time = time.time()
    
    try:
        # usecols로 필요한 컬럼만 읽어서 메모리 최적화
        df = pd.read_csv(file_path, usecols=[id_column])
        
        total_rows = len(df)
        unique_ids = df[id_column].nunique()
        
        end_time = time.time()
        
        print(f"✅ 분석 완료 ({end_time - start_time:.2f}초 소요)")
        print("-" * 40)
        
        if 'ratings' in file_path:
            print(f"📊 총 평점 데이터 수 : {total_rows:,} 개")
            print(f"🎬 평가된 영화 개수   : {unique_ids:,} 개")
        else:
            print(f"🎬 등록된 영화 총 개수 : {total_rows:,} 개")
            print(f"🔑 고유 영화 ID 개수   : {unique_ids:,} 개")
            
        print("-" * 40)
        print("\n")
        
    except ValueError:
        print(f"❌ 오류: '{id_column}' 컬럼을 찾을 수 없습니다. CSV 헤더를 확인해주세요.")
    except FileNotFoundError:
        print(f"❌ 오류: 파일을 찾을 수 없습니다.")
        print(f"   (경로: {file_path})")

if __name__ == "__main__":
    # --- [경로 자동 설정 로직 수정됨] ---
    
    # 1. 현재 파일의 절대 경로
    current_file_path = os.path.abspath(__file__)
    
    # 2. 현재 폴더 (.../tests/check_data)
    current_dir = os.path.dirname(current_file_path)
    
    # 3. 한 단계 위 폴더 (.../tests)
    tests_dir = os.path.dirname(current_dir)
    
    # 4. 두 단계 위 폴더 (프로젝트 루트 .../movigation-ai)
    project_root = os.path.dirname(tests_dir)
    
    print(f"📂 Project Root: {project_root}")

    # 데이터 경로 생성
    RATINGS_FILE = os.path.join(project_root, 'datas', 'archive', 'ratings.csv')
    MOVIES_FILE = os.path.join(project_root, 'datas', 'archive', 'movies.csv')
    
    print("=" * 50)
    print(" 🚀 영화 데이터셋 분석기")
    print("=" * 50 + "\n")
    
    # 분석 실행
    analyze_csv(RATINGS_FILE, "ratings.csv")
    analyze_csv(MOVIES_FILE, "movies.csv")