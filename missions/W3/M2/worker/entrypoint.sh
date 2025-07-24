#!/bin/bash

# SSH 데몬 시작
service ssh start

# 컨테이너 종료 방지용 대기
tail -f /dev/null
