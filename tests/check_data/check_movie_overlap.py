import pandas as pd
import time
import os

def check_overlap(ratings_path, movies_path):
    # ... (위쪽 분석 로직은 기존과 동일하므로 생략) ...
    print("=" * 50)
    print(" 🎬 영화 데이터셋 오버랩(Overlap) 분석")
    print("=" * 50)
    
    start_time = time.time()

    try:
        print(f"1. ratings.csv 로딩 중... ({ratings_path})")
        df_ratings = pd.read_csv(ratings_path, usecols=['movieId'])
        rated_ids = set(df_ratings['movieId'].unique())
        print(f"   -> 평가된 영화 ID 개수: {len(rated_ids):,} 개")

        print(f"2. movies.csv 로딩 중... ({movies_path})")
        df_movies = pd.read_csv(movies_path, usecols=['movieId'])
        all_movie_ids = set(df_movies['movieId'].unique())
        print(f"   -> 전체 영화 ID 개수: {len(all_movie_ids):,} 개")

        print("3. 데이터 비교 분석 중...")
        overlap = rated_ids.intersection(all_movie_ids)
        no_rating_movies = all_movie_ids - rated_ids
        unknown_movies = rated_ids - all_movie_ids

        end_time = time.time()
        
        print("\n" + "-" * 50)
        print(f"📊 분석 결과 (소요 시간: {end_time - start_time:.2f}초)")
        print("-" * 50)
        print(f"✅ 사용 가능한 영화 (평점 O)   : {len(overlap):,} 개")
        print(f"❌ 추천 불가능 영화 (평점 X)   : {len(no_rating_movies):,} 개")
        
        if unknown_movies:
            print(f"⚠️ [경고] 메타 정보 없는 영화: {len(unknown_movies):,} 개")
        else:
            print(f"✨ [무결성 확인] ratings.csv의 모든 영화가 movies.csv에 존재합니다.")
        print("-" * 50)

    except FileNotFoundError as e:
        print(f"\n❌ 오류: 파일을 찾을 수 없습니다.\n경로: {e.filename}")
    except ValueError as e:
        print(f"\n❌ 오류: CSV 헤더를 확인해주세요.\n{e}")

if __name__ == "__main__":
    # --- [경로 자동 설정 로직 수정됨] ---
    
    # 1. 현재 파일(check_movie_overlap.py)의 절대 경로
    current_file_path = os.path.abspath(__file__)
    
    # 2. 현재 폴더 (.../tests/check_data)
    current_dir = os.path.dirname(current_file_path)
    
    # 3. 한 단계 위 폴더 (.../tests)
    tests_dir = os.path.dirname(current_dir)
    
    # 4. 두 단계 위 폴더 (프로젝트 루트 .../movigation-ai)
    project_root = os.path.dirname(tests_dir)
    
    # 경로가 맞게 잡혔는지 확인용 출력 (실행 시 확인해보세요)
    print(f"📂 Project Root: {project_root}")
    
    # 데이터 경로 생성
    RATINGS_FILE = os.path.join(project_root, 'datas', 'archive', 'ratings.csv')
    MOVIES_FILE = os.path.join(project_root, 'datas', 'archive', 'movies.csv')
    
    check_overlap(RATINGS_FILE, MOVIES_FILE)