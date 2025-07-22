FROM ubuntu:20.04

# 환경 설정
ENV DEBIAN_FRONTEND=noninteractive
ENV JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64
ENV HADOOP_VERSION=3.3.6
ENV HADOOP_HOME=/opt/hadoop
ENV PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin

# 패키지 설치 및 시간대 설정
RUN apt update && apt upgrade -y \
    && apt install -y openjdk-11-jdk wget ssh rsync net-tools vim curl iputils-ping tzdata \
    && ln -sf /usr/share/zoneinfo/Asia/Seoul /etc/localtime \
    && dpkg-reconfigure -f noninteractive tzdata

# Hadoop 설치
RUN wget https://downloads.apache.org/hadoop/common/hadoop-${HADOOP_VERSION}/hadoop-${HADOOP_VERSION}.tar.gz \
    && tar -xzf hadoop-${HADOOP_VERSION}.tar.gz \
    && mv hadoop-${HADOOP_VERSION} $HADOOP_HOME \
    && rm hadoop-${HADOOP_VERSION}.tar.gz

# 환경변수 설정 파일 내 JAVA_HOME 지정
RUN echo "export JAVA_HOME=$JAVA_HOME" >> $HADOOP_HOME/etc/hadoop/hadoop-env.sh

# Hadoop 설정 파일 복사 (작성자가 따로 준비해야 함)
COPY core-site.xml $HADOOP_HOME/etc/hadoop/core-site.xml
COPY hdfs-site.xml $HADOOP_HOME/etc/hadoop/hdfs-site.xml
COPY mapred-site.xml $HADOOP_HOME/etc/hadoop/mapred-site.xml
COPY yarn-site.xml $HADOOP_HOME/etc/hadoop/yarn-site.xml

# sshd 설정용 디렉터리 생성
RUN mkdir /var/run/sshd

# Hadoop 실행용 유저 추가 (root 그대로 써도 됨. 권장되는 건 별도 유저)
RUN echo 'root:root' | chpasswd

# SSH 키 생성 및 비밀번호 없는 접속 허용
RUN ssh-keygen -t rsa -f /root/.ssh/id_rsa -q -N "" \
    && cat /root/.ssh/id_rsa.pub >> /root/.ssh/authorized_keys \
    && chmod 600 /root/.ssh/authorized_keys

# 데이터 디렉터리 생성
RUN mkdir -p /opt/hadoop_tmp/dfs/name /opt/hadoop_tmp/dfs/data

# 포맷 및 데몬 실행용 기본 스크립트 복사
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

# Hadoop 데몬 실행 시 필요한 사용자 설정
ENV HDFS_NAMENODE_USER=root
ENV HDFS_DATANODE_USER=root

ENTRYPOINT ["/entrypoint.sh"]
