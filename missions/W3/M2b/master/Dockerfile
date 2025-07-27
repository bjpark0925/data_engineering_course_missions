FROM ubuntu:20.04

# 환경 변수 미리 지정 (비대화식 설치 위해)
ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=Asia/Seoul

# JAVA & HADOOP 환경 변수 설정
ENV JAVA_HOME=/usr/lib/jvm/java-11-openjdk-arm64
ENV HADOOP_VERSION=3.3.6
ENV HADOOP_HOME=/opt/hadoop
ENV PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin

# 필수 패키지 설치
RUN apt-get update && \
    apt-get install -y openjdk-11-jdk ssh wget curl nano net-tools tzdata && \
    ln -fs /usr/share/zoneinfo/$TZ /etc/localtime && \
    dpkg-reconfigure --frontend noninteractive tzdata

# Hadoop 설치
RUN cd /opt && \
    wget https://downloads.apache.org/hadoop/common/hadoop-${HADOOP_VERSION}/hadoop-${HADOOP_VERSION}.tar.gz && \
    tar -xzf hadoop-${HADOOP_VERSION}.tar.gz && \
    mv hadoop-${HADOOP_VERSION} hadoop && \
    rm hadoop-${HADOOP_VERSION}.tar.gz

# hadoop 사용자 생성 (worker와의 호환 목적)
RUN useradd -m hadoop

# SSH 설정 (root 권한으로 수행)
COPY /master/ssh/ /root/.ssh/
# 700 = 소유자(읽기4+쓰기2+실행1) 그룹(0) 기타(0)
RUN chmod 700 /root/.ssh && \
    chmod 600 /root/.ssh/*

# .bashrc에 환경변수 추가 (hadoop 사용자 디버깅 편의를 위해 유지)
RUN echo "export JAVA_HOME=$JAVA_HOME" >> /home/hadoop/.bashrc && \
    echo "export HADOOP_HOME=$HADOOP_HOME" >> /home/hadoop/.bashrc && \
    echo "export PATH=\$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin" >> /home/hadoop/.bashrc

# hadoop-env.sh 설정
RUN echo "export JAVA_HOME=$JAVA_HOME" >> $HADOOP_HOME/etc/hadoop/hadoop-env.sh

# 로그 디렉토리 생성 (경고 방지용)
RUN mkdir -p /opt/hadoop/logs

# 엔트리포인트 스크립트 복사 및 실행 권한 부여
COPY ./master/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

# 포트 노출
EXPOSE 9870 9864 8088 9000 8020 8042 19888

ENTRYPOINT ["/entrypoint.sh"]
