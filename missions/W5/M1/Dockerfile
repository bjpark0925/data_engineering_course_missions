# Base image
FROM ubuntu:22.04

# 환경 변수 설정
ENV DEBIAN_FRONTEND=noninteractive
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-arm64
ENV SPARK_VERSION=4.0.0
ENV SPARK_HOME=/opt/spark
ENV PATH=$JAVA_HOME/bin:$SPARK_HOME/bin:$SPARK_HOME/sbin:$PATH

# 필수 패키지 설치
# curl: http 요청을 통해 파일(spark, 스크립트) 다운로드에 사용됨
# wget: 대용량 파일(python, spark 소스) 다운로드에 사용됨
# build-essential: C/C++ 컴파일러 설치에 사용됨
# software-properties-common: add-apt-repository 명령에 사용됨. PPA 추가 및 관리에 사용됨
# net-tools: ifconfig 명령을 사용하기 위한 패키지
# rm -rf /var/lib/apt/lists/*: apt update 캐시를 정리하여 이미지 크기를 줄임
RUN apt update && apt install -y \
    curl wget git build-essential software-properties-common net-tools \
    python3 python3-pip openjdk-17-jdk \
    && pip3 install pandas matplotlib seaborn\
    && rm -rf /var/lib/apt/lists/*

# Spark 설치
WORKDIR /opt
RUN wget https://dlcdn.apache.org/spark/spark-${SPARK_VERSION}/spark-${SPARK_VERSION}-bin-hadoop3.tgz && \
    tar -xzf spark-${SPARK_VERSION}-bin-hadoop3.tgz && \
    ln -s /opt/spark-${SPARK_VERSION}-bin-hadoop3 /opt/spark && \
    rm spark-${SPARK_VERSION}-bin-hadoop3.tgz

RUN pip3 install pyarrow
RUN pip3 install pyspark

# Entrypoint 복사 및 권한 부여
COPY entrypoint.sh /opt/entrypoint.sh
RUN chmod +x /opt/entrypoint.sh