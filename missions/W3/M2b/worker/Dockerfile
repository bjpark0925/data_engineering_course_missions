FROM ubuntu:20.04

ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=Asia/Seoul

# 환경 변수 설정
ENV JAVA_HOME=/usr/lib/jvm/java-11-openjdk-arm64
ENV HADOOP_VERSION=3.3.6
ENV HADOOP_HOME=/opt/hadoop
ENV PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin

# 패키지 설치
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

# hadoop 사용자 생성 및 소유권 설정
RUN useradd -m hadoop && \
    chown -R hadoop:hadoop $HADOOP_HOME

# SSH 키 복사
COPY ./master/ssh/ /root/.ssh/
RUN chmod 700 /root/.ssh && \
    chmod 600 /root/.ssh/*

# .bashrc에 환경 변수 추가
RUN echo "export JAVA_HOME=$JAVA_HOME" >> /home/hadoop/.bashrc && \
    echo "export HADOOP_HOME=$HADOOP_HOME" >> /home/hadoop/.bashrc && \
    echo "export PATH=\$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin" >> /home/hadoop/.bashrc

# hadoop-env.sh 설정
RUN echo "export JAVA_HOME=$JAVA_HOME" >> $HADOOP_HOME/etc/hadoop/hadoop-env.sh

# 로그 디렉토리 생성
RUN mkdir -p /opt/hadoop/logs && chown -R hadoop:hadoop /opt/hadoop/logs

# 엔트리포인트 복사 및 권한 설정
COPY ./worker/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh && chown hadoop:hadoop /entrypoint.sh

EXPOSE 9864

ENTRYPOINT ["/entrypoint.sh"]
