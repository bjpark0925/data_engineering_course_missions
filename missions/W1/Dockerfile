# 베이스 이미지로 Python 3.10 사용
FROM python:3.10

# 작업 디렉토리 설정
WORKDIR /app

# 시스템 패키지 설치 및 pip 설치
RUN apt-get update && \
    apt-get install -y python3-pip && \
    pip install --no-cache-dir jupyterlab pandas matplotlib seaborn

# 프로젝트 파일 복사 (필요 시 디렉토리 구조 보완 가능)
COPY ./W1M1.ipynb ./W1M1.ipynb
COPY ./mtcars.csv ./mtcars.csv
COPY ./W1M2.ipynb ./W1M2.ipynb
COPY ./create_table.sql ./create_table.sql
COPY ./M3/etl_project_gdp/visualize_results.ipynb ./visualize_results.ipynb
COPY ./M3/etl_project_gdp/region_map.json ./region_map.json

# 8888 포트 외부 노출
EXPOSE 8888

# 컨테이너 시작 시 JupyterLab 실행
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--NotebookApp.token=''", "--allow-root"]

