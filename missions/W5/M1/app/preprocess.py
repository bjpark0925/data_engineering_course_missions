import pandas as pd
import os

# 경로 설정
INPUT_PATH = "/opt/spark-data/input/yellow_tripdata_2025-06.parquet"
OUTPUT_PATH = "/opt/spark-data/processed/yellow_tripdata_2025-06.cleaned.parquet"

# 출력 디렉터리 생성
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

def load_data(path):
    print(f"📥 데이터 로딩 중: {path}")
    return pd.read_parquet(path)

def clean_data(df):
    print("🧹 데이터 전처리 시작")

    # 1. 유효한 위치 값
    valid_location = df["PULocationID"].between(1, 265) & df["DOLocationID"].between(1, 265)

    # 2. 이상치 제거 조건
    clean_conditions = (
        (df["trip_distance"] > 0) &
        (df["fare_amount"] > 0) &
        (df["total_amount"] > 0) &
        (df["passenger_count"] > 0) &
        valid_location
    )

    # 3. 결측치 제거 대상 컬럼
    columns_with_nulls = [
        "passenger_count", "RatecodeID", "store_and_fwd_flag",
        "congestion_surcharge", "Airport_fee"
    ]

    df_cleaned = df[clean_conditions].dropna(subset=columns_with_nulls).copy()

    # 4. 시간 필드 처리
    df_cleaned["tpep_pickup_datetime"] = pd.to_datetime(df_cleaned["tpep_pickup_datetime"])
    df_cleaned["tpep_dropoff_datetime"] = pd.to_datetime(df_cleaned["tpep_dropoff_datetime"])

    # 5. 이동 시간(분) 계산
    df_cleaned["trip_duration_min"] = (
        (df_cleaned["tpep_dropoff_datetime"] - df_cleaned["tpep_pickup_datetime"]).dt.total_seconds() / 60
    )
    df_cleaned = df_cleaned[df_cleaned["trip_duration_min"] > 0]

    return df_cleaned

def save_data(df, path):
    df.to_parquet(path, index=False) # 덮어쓰기
    print(f"✅ 전처리 완료 및 저장 완료!\n➡ 저장 위치: {path}\n➡ 남은 행 수: {df.shape[0]:,}")

def main():
    df = load_data(INPUT_PATH)
    df_cleaned = clean_data(df)
    save_data(df_cleaned, OUTPUT_PATH)

if __name__ == "__main__":
    main()
