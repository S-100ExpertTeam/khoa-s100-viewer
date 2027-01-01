# KHOA S-100 Viewer

[English](README.md) | **한국어** | [웹 페이지](https://s-100expertteam.github.io/khoa-s100-viewer/ko/)

KHOA S-100 Viewer는 IHO S-100 표준 데이터셋을 열어 화면에 표시하는 무료 Windows 프로그램입니다. 전자해도, 수심, 조위, 해류, 항행경보 등을 볼 수 있습니다. 국립해양조사원(KHOA)이 S-100 데이터와 카탈로그를 확인하고 시험하기 위해 만들었습니다.

![S-101 전자해도를 표시한 KHOA S-100 Viewer](docs/images/chart-s101.png)

해도를 읽고 묘화 규칙을 적용해 그리는 일은 S-100 Expert Team의 오픈소스 S-100 라이브러리 **[OpenS100](https://github.com/S-100ExpertTeam/OpenS100)**으로 합니다.

이 저장소는 프로그램을 배포하는 곳입니다. 설치 파일([Releases](https://github.com/S-100ExpertTeam/khoa-s100-viewer/releases)), 사용자 설명서, 변경 내역이 있습니다.

## 내려받기와 설치

1. [최신 릴리스](https://github.com/S-100ExpertTeam/khoa-s100-viewer/releases/latest)를 열고 **Assets**에서 `KHOA.S-100.Viewer.<버전>.-.Installer.exe`를 내려받습니다.
2. 설치 파일을 실행합니다. Windows가 관리자 권한을 요청합니다.
3. 설치 폴더를 고릅니다. 기본값은 `C:\Program Files\KHOA S-100 Viewer`입니다. 업그레이드할 때는 기존 설치 폴더가 제시됩니다.
4. 바탕 화면 바로 가기를 만들지 고른 뒤 **Install**을 선택합니다.
5. **Finish**를 선택합니다. **Launch KHOA S-100 Viewer**가 선택되어 있으면 뷰어가 바로 실행됩니다.

업그레이드하려면 기존 설치 위에 새 설치 파일을 실행하면 됩니다. 설정은 그대로 남습니다.

### 시스템 요구 사항

| | |
|---|---|
| 운영 체제 | 64비트 Windows |
| 메모리 | 2GB 이상 |
| 디스크 공간 | 1GB 이상 |

뷰어가 실행되지 않으면 [Microsoft Visual C++ 재배포 가능 패키지(Visual Studio 2015-2022, x64)](https://aka.ms/vs/17/release/vc_redist.x64.exe)를 설치한 뒤 다시 실행해 보세요.

## 실행

- 시작 메뉴나 바탕 화면 바로 가기에서 **KHOA S-100 Viewer**를 실행합니다.
- 또는 설치 폴더의 `bin\KHOA S-100 Viewer.exe`를 실행합니다.

뷰어는 세계 배경 지도와 함께 열립니다. 설정, 마지막 화면, 작업 파일은 `%LOCALAPPDATA%\KHOA S-100 Viewer`에 저장됩니다. 설치 폴더에는 아무것도 쓰지 않습니다.

## 데이터셋 열기

1. 리본의 **Layer** 그룹에서 **Open**을 선택합니다.
2. 데이터셋 파일을 고릅니다. ISO/IEC 8211(`.000`), GML(`.gml`), HDF5(`.h5`)를 열 수 있습니다.
3. 뷰어가 해당 제품의 피처 카탈로그와 포트레이얼 카탈로그를 골라 데이터셋을 그립니다. 맞는 카탈로그가 둘 이상이면 대화 상자에서 하나를 고릅니다. 대화 상자에는 카탈로그별 제품 ID와 버전이 표시됩니다.
4. **Zoom to Layer**를 선택하면 지도가 데이터셋 위치로 이동합니다.

피처의 내용을 보려면 Layer Manager에서 레이어를 선택한 뒤 지도에서 피처를 선택합니다. 속성, 기하 정보, 관련 객체가 옆 창에 표시됩니다.

## 할 수 있는 일

### 보기

- 지도를 끌어서 이동하고, 마우스 휠이나 **Zoom In**, **Zoom Out**, **Zoom Area**로 확대·축소합니다.
- 위도와 경도를 입력해 그 위치로 이동합니다.
- 세계 배경 지도를 켜고 끕니다.
- 마우스 위치의 좌표와 화면 축척을 봅니다.

### 레이어

- 데이터셋 여러 개를 각각 레이어로 동시에 엽니다.
- 레이어를 켜고 끄고, 그리는 순서를 바꾸고, 닫습니다.
- 레이어의 데이터셋 식별 정보(제품, 판, 인코딩 등)를 봅니다.

### 피처 정보

- 피처를 선택해 속성을 봅니다. 복합 속성도 표시됩니다.
- 피처의 벡터 정보(점, 곡선, 면과 그 연관)를 봅니다.
- 선택한 객체와 관련된 피처와 정보 유형을 봅니다.
- 기하가 없는 피처와 데이터셋의 정보 유형을 목록으로 보고 내용을 읽습니다.
- Alt 키를 누른 채 선택하면 데이터셋의 정보 유형도 함께 선택됩니다.

### 측정

- 지도에서 거리와 면적을 잽니다.

### 격자 데이터

- S-102 수심은 설정의 안전 수심에 따라 색으로 구분됩니다.
- S-104 조위와 S-111 해류는 선택한 시각의 값을 표시합니다.

![화살표로 표시한 S-111 해류](docs/images/currents-s111.png)

### Dataset Manager

- 데이터셋, 피처 카탈로그, 포트레이얼 카탈로그, 지원 파일을 내 컴퓨터의 System Database에 설치합니다.
- S-100 Part 15로 보호된 교환 세트를 복호화합니다.

### 설정

- 안전 수심과 등심선, 표시할 심벌과 텍스트 등 해도 표시에 관한 항해자 설정을 바꿉니다.

## 지원 제품

| 제품 | 이름 | 형식 |
|---|---|---|
| S-101 | 전자해도 (Electronic Navigational Chart) | ISO/IEC 8211 |
| S-102 | 수심 표면 (Bathymetric Surface) | HDF5 |
| S-104 | 조위 정보 (Water Level Information for Surface Navigation) | HDF5 |
| S-111 | 해류 (Surface Currents) | HDF5 |
| S-122 | 해양 보호 구역 (Marine Protected Areas) | GML |
| S-123 | 해상 무선 서비스 (Marine Radio Services) | GML |
| S-124 | 항행경보 (Navigational Warnings) | GML |
| S-127 | 해상 교통 관리 (Marine Traffic Management) | GML |
| S-128 | 항해용 간행물 목록 (Catalogue of Nautical Products) | GML |
| S-130 | 전 세계 해역 구획 (Polygonal Demarcations of Global Sea Areas) | GML |
| S-131 | 항만 시설 (Marine Harbour Infrastructure) | GML |

이 제품들의 피처 카탈로그와 포트레이얼 카탈로그는 뷰어와 함께 설치됩니다. 다른 카탈로그는 Dataset Manager에서 추가할 수 있습니다.

S-100 제품 표준 가운데 상당수는 아직 작성 중입니다. 설치된 카탈로그와 다른 버전으로 만든 데이터셋은 일부가 그려지지 않을 수 있습니다.

## 화면

**S-102**

![S-102 수심 격자, 깊이에 따라 색으로 표시](docs/images/bathymetry-s102.png)

**S-104**

![S-104 조위, 고른 시각의 값으로 표시](docs/images/waterlevel-s104.png)

**S-124**

![S-124 항행경보와 그 구역](docs/images/warning-s124.png)

**S-128**

![S-128 해양 제품 카탈로그, 바탕 지도 위의 범위](docs/images/catalogue-s128.png)

## 문서

- 사용자 설명서: [영문](Documents/User%20Manual%20-%20EN.pdf), [국문](Documents/User%20Manual%20-%20KR.pdf)
- [CHANGELOG.md](CHANGELOG.md): 버전별 변경 내역(영문)

## 제거

Windows의 **설정 > 앱 > 설치된 앱**에서 **KHOA S-100 Viewer**를 찾아 **제거**를 선택합니다. 설정까지 지우려면 `%LOCALAPPDATA%\KHOA S-100 Viewer` 폴더를 삭제합니다.

## 문제와 문의

[Issues](https://github.com/S-100ExpertTeam/khoa-s100-viewer/issues) 탭에 이슈를 등록해 주세요. 뷰어 버전, 데이터셋의 제품과 버전, 문제가 생기기 전에 한 작업을 함께 적어 주시면 도움이 됩니다.

## 라이선스

KHOA S-100 Viewer는 [LGPLv3](LICENSE.TXT)로 배포됩니다.

## 참여 기관

- [국립해양조사원 (KHOA)](https://www.khoa.go.kr/)
- [선박해양플랜트연구소 (KRISO)](https://www.kriso.re.kr/)
- THE PROST Inc. (~2021)
- [BLUEMAP Inc.](https://www.bluemap.dev) (2022~)
