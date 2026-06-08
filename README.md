# Robot Python Practice Lab

로봇 소프트웨어 개발에 필요한 Python 기초 역량을 단계적으로 학습하고 정리한 실습형 프로젝트입니다. 단순 문법 학습에 머무르지 않고, 센서 데이터 처리, 객체지향 설계, 파일 입출력, 로그 파싱, 멀티스레딩·멀티프로세싱까지 로봇 개발 맥락에 연결해 실습하도록 구성했습니다.

## 프로젝트 한눈에 보기

| 항목 | 내용 |
| --- | --- |
| 프로젝트 성격 | Python 기반 로봇 소프트웨어 학습 아카이브 |
| 학습 범위 | 기초 문법, OOP, NumPy, 시뮬레이션, 파일/JSON, Regex, 동시성, 로그 자동화 |
| 주요 산출물 | Jupyter Notebook 실습 자료, Python 예제 스크립트, 요약 문서 |
| 도메인 맥락 | 로봇 센서, 제어 로직, 데이터 파이프라인, 로그 분석 |
| 문서 목적 | 학습 과정과 기술 이해도를 포트폴리오 형태로 정리 |

## 이 저장소가 보여주는 역량

- Python 기본 문법을 실제 센서·제어 시나리오에 연결해 설명하고 구현할 수 있습니다.
- 객체지향 방식으로 센서 클래스를 모델링하고, 추상화와 다형성을 실습했습니다.
- NumPy와 Matplotlib를 활용해 센서 데이터를 가공하고 시각화하는 흐름을 다뤘습니다.
- 파일 I/O, JSON, 정규표현식을 이용해 로그를 안정적으로 저장·파싱하는 과정을 학습했습니다.
- `threading`, `multiprocessing`, `Queue`, `Lock`, `Event`를 이용해 동시성 프로그래밍 기초를 실습했습니다.

## 프로젝트 구성

### 학습 로드맵

| Day | 파일 | 핵심 내용 | 포트폴리오 관점 포인트 |
| --- | --- | --- | --- |
| Day 1 | [01.02.Python-Basic.ipynb](01.02.Python-Basic.ipynb) | 자료형, 변수, 제어문, 함수, 예외 처리 | Python 기초를 로봇 센서 예제로 설명하는 능력 |
| Day 1 | [01.03.Python-Practice.ipynb](01.03.Python-Practice.ipynb) | 계산기 CLI 구현 | 입력 처리, 반복문, 함수 분리, 예외 처리 기초 |
| Day 2 | [02.01.Python-Class.ipynb](02.01.Python-Class.ipynb) | 클래스, 상속, 추상 클래스, 합성 | 객체지향 설계 감각과 코드 구조화 능력 |
| Day 2 | [02.02.Python-NumPy.ipynb](02.02.Python-NumPy.ipynb) | 배열 연산, 브로드캐스팅, 시각화 | 수치 데이터 처리와 분석 기초 |
| Day 2 | [02.03.Python-Data-Simulation.ipynb](02.03.Python-Data-Simulation.ipynb) | 센서 시뮬레이션, 다형성, 시각화 | 도메인 모델링과 시뮬레이션 설계 |
| Day 3 | [03.01.Python-File-JSON.ipynb](03.01.Python-File-JSON.ipynb) | 파일 I/O, JSON, Regex, 예외 처리 | 로그/설정 파일 처리와 안정성 확보 |
| Day 3 | [03.02.Python-Thread-Process.ipynb](03.02.Python-Thread-Process.ipynb) | 스레드·프로세스 개념과 실습 | 동시성 개념 이해와 멀티태스킹 설계 |
| Day 3 | [03.03.Python-Sensor-Log.ipynb](03.03.Python-Sensor-Log.ipynb) | 로그 파싱, 구조화, 시각화 자동화 | 데이터 파이프라인 관점의 문제 해결 |

### 예제 스크립트

| 파일 | 설명 |
| --- | --- |
| [03.02.01.Python-Thread-Daemon.py](03.02.01.Python-Thread-Daemon.py) | 데몬 스레드의 생명주기와 메인 스레드 종료 관계를 확인하는 예제 |
| [03.02.02.Python-Multi-Thread.py](03.02.02.Python-Multi-Thread.py) | LiDAR와 초음파 센서를 병렬로 읽고 공유 데이터를 `Lock`으로 보호하는 예제 |
| [03.02.03.Python-Process-Pool.py](03.02.03.Python-Process-Pool.py) | `multiprocessing.Pool`을 이용한 병렬 데이터 처리 예제 |
| [03.02.04.Python-Process-Queue.py](03.02.04.Python-Process-Queue.py) | 프로세스 간 `Queue`와 `Event`를 이용한 센서 수집-추론 파이프라인 예제 |
| [03.02.05.PYthon-Thread-Practice.py](03.02.05.PYthon-Thread-Practice.py) | 생산자-소비자 패턴을 직접 구현해 보는 실습 템플릿 |
| [hello_world.py](hello_world.py) | Python 실행 환경 확인용 기본 예제 |
| [tutorial.py](tutorial.py) | `numpy` import와 버전 확인용 환경 점검 스크립트 |

### 문서

| 문서 | 설명 |
| --- | --- |
| [docs/01.02.md](docs/01.02.md) | Python 기초 문법과 로봇 예제 연결 정리 |
| [docs/01.03.md](docs/01.03.md) | 계산기 CLI를 제어 루프 관점에서 정리한 실습 문서 |
| [docs/02.01.md](docs/02.01.md) | 객체지향 프로그래밍과 센서 모델링 기초 정리 |
| [docs/02.02.md](docs/02.02.md) | NumPy 배열 연산과 Matplotlib 시각화 정리 |
| [docs/02.03.md](docs/02.03.md) | 센서 데이터 시뮬레이션과 다형성 설계 정리 |
| [docs/03.01.md](docs/03.01.md) | 파일 I/O, JSON, Regex 기반 로그 처리 정리 |
| [docs/03.02.md](docs/03.02.md) | 멀티스레딩·멀티프로세싱 설계와 예제 정리 |
| [docs/03.03.md](docs/03.03.md) | 로그 파싱, 이상값 탐지, 자동화 파이프라인 정리 |

### 강의자료 요약

- [docs/lectures/README.md](docs/lectures/README.md): `강의자료/` PDF 전체를 기준으로 정리한 포트폴리오용 강의 요약 인덱스

## 디렉터리 구조

```text
robot_project/
├── README.md
├── requirements.txt
├── hello_world.py
├── tutorial.py
├── controller.py
├── 01.02.Python-Basic.ipynb
├── 01.03.Python-Practice.ipynb
├── 02.01.Python-Class.ipynb
├── 02.02.Python-NumPy.ipynb
├── 02.03.Python-Data-Simulation.ipynb
├── 03.01.Python-File-JSON.ipynb
├── 03.02.Python-Thread-Process.ipynb
├── 03.03.Python-Sensor-Log.ipynb
├── 03.02.01.Python-Thread-Daemon.py
├── 03.02.02.Python-Multi-Thread.py
├── 03.02.03.Python-Process-Pool.py
├── 03.02.04.Python-Process-Queue.py
├── 03.02.05.PYthon-Thread-Practice.py
└── docs/
    ├── 01.02.md
    ├── 01.03.md
    ├── 02.01.md
    ├── 02.02.md
    ├── 02.03.md
    ├── 03.01.md
    ├── 03.02.md
    ├── 03.03.md
    └── lectures/
        ├── README.md
        ├── 00.Orientation.md
        ├── 01.01.Env.md
        ├── 01.02.Python-Basic.md
        ├── 01.03.Python-Practice.md
        ├── 02.01.Python-Class.md
        ├── 02.02.Python-NumPy.md
        ├── 02.03.Python-Data-Simulation.md
        ├── 03.01.Python-File-JSON.md
        ├── 03.02.Python-Thread-Process.md
        └── 03.03.Python-Sensor-Log.md
```

## 실습자료.zip과의 관계

외부에 제공된 `/home/kyu-choi/kyu-choi/실습자료.zip`은 본 프로젝트의 핵심 실습 파일 묶음입니다. 압축 파일에는 주요 노트북 8개와 동시성 예제 스크립트 5개가 포함되어 있고, 현재 저장소는 여기에 문서화 결과물과 실행 환경 확인용 파일을 추가한 작업용 버전입니다.

즉, 이 저장소는 단순 실습 배포본이 아니라 다음 요소를 포함한 포트폴리오 정리본에 가깝습니다.

- 실습 흐름을 설명하는 메인 `README.md`
- 학습 내용을 복습 가능한 형태로 정리한 `docs/` 문서
- 환경 확인용 보조 스크립트와 의존성 파일

## 실행 방법

### 1. 가상환경 생성

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. 기본 의존성 설치

```bash
pip install -r requirements.txt
```

### 3. 노트북 실행 준비

시각화 실습까지 진행하려면 `matplotlib`와 `jupyter`가 추가로 필요할 수 있습니다.

```bash
pip install matplotlib jupyter
jupyter notebook
```

## 문서화 기준

이 저장소의 Markdown 문서는 단순 메모가 아니라 포트폴리오 문서로 관리합니다. 앞으로 추가하는 문서도 아래 원칙을 기준으로 작성합니다.

- 문서 첫 부분에서 목적과 범위를 분명히 설명합니다.
- 단순 기능 나열보다 왜 중요한지, 어떤 기술 역량과 연결되는지를 함께 적습니다.
- 실습 내용을 로봇 소프트웨어 관점에서 해석해 맥락을 드러냅니다.
- 핵심 개념, 자주 하는 실수, 다음 단계 연결점을 포함해 재사용 가능한 문서로 만듭니다.
- GitHub에서 처음 보는 사람이 읽어도 프로젝트 흐름과 학습 의도를 이해할 수 있도록 작성합니다.

## 다음 확장 방향

- `controller.py`에 실제 제어 루프 예제를 추가해 학습 내용을 하나의 미니 프로젝트로 연결
- 센서 로그 자동화 파트를 별도 프로젝트 수준으로 분리해 결과물 강화
- 문서에 실행 결과 이미지나 그래프 예시를 추가해 포트폴리오 전달력 강화

## 문서 링크

- 메인 소개: [README.md](README.md)
- Day 1: [docs/01.02.md](docs/01.02.md), [docs/01.03.md](docs/01.03.md)
- Day 2: [docs/02.01.md](docs/02.01.md), [docs/02.02.md](docs/02.02.md), [docs/02.03.md](docs/02.03.md)
- Day 3: [docs/03.01.md](docs/03.01.md), [docs/03.02.md](docs/03.02.md), [docs/03.03.md](docs/03.03.md)
- 강의자료 요약 인덱스: [docs/lectures/README.md](docs/lectures/README.md)
