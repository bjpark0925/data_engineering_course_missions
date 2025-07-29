# W4M1 - Docker 기반 Apache Spark Standalone 클러스터 구축

## 📌 프로젝트 개요

이 프로젝트는 **Docker 기반의 Apache Spark Standalone 클러스터**를 구축하고, Spark 작업을 성공적으로 실행하며 그 결과를 검증하는 것을 목표로 합니다.

- Spark Master 1개, Worker 2개 구성
- Spark Web UI를 통한 작업 모니터링
- PySpark 기반 π 추정 작업 제출
- 결과를 CSV로 저장하고 확인

---

## 📁 폴더 구조

```bash
M1/
├── app/
│   └── estimate_pi_save.py         # 사용자 정의 Spark 작업 (CSV 저장)
├── data/ 
│   ├── input/                      # 입력 데이터 디렉토리 (현재 미사용)
│   └── output/                     # 작업 결과 저장 디렉토리
├── scripts/
│   ├── submit-job.sh              # 기본 Spark 예제(pi.py) 실행 스크립트
│   └── submit-estimate-pi.sh     # 사용자 정의 작업 제출 및 결과 확인 스크립트
├── Dockerfile
├── docker-compose.yml
└── entrypoint.sh
```

---

## 🚀 실행 방법

### 1. 클러스터 빌드 및 실행

```bash
docker-compose up -d --build
```

- Spark Master: http://localhost:8080 접속
- Spark Master 포트: 7077

### 2. Spark 작업 제출 (스크립트 방식)

#### ✅ Spark 예제 파일 실행

```bash
bash scripts/submit-job.sh
```

- Spark 배포판에 포함된 `pi.py` 예제를 실행
- 표준 출력으로 π 추정값 확인 가능

#### ✅ 사용자 정의 파일 실행 (결과를 CSV로 저장)

```bash
bash scripts/submit-estimate-pi.sh
```

- `app/estimate_pi_save.py` 실행
- 결과가 `/data/pi_estimate_csv/part-*.csv`로 저장됨
- 결과를 자동 출력

---

### 3. Spark 작업 수동 제출 (스크립트 없이 직접 테스트)

```bash
docker exec -it spark-master /bin/bash
```

컨테이너 안에서 다음 명령어를 입력:

```bash
spark-submit --master spark://spark-master:7077 $SPARK_HOME/examples/src/main/python/pi.py 100
```

- 스크립트를 사용하지 않고도 Spark 작업을 직접 제출 가능
- 결과는 터미널에 출력됨
- Web UI(http://localhost:8080)에서도 작업 상태를 실시간 확인 가능

---

## ✅ 출력 예시

스크립트 실행 결과 예시:

```text
Pi is roughly 3.141592
```

---

## 🔧 추가 참고

- `Dockerfile`에 `pyspark`를 설치해야 사용자 정의 PySpark 코드 실행 가능
- 작업 제출 중 오류 발생 시, `docker-compose logs` 또는 Spark Web UI에서 로그 확인 가능
