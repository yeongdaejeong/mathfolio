# Mathfolio Ribbon v1.2 사용 설명서

압축을 풀고 [예시 홈페이지](site/index.html)를 엽니다. 가상의 연구자와 논문 8편이 들어 있습니다. 미리보기에는 자바스크립트를 지원하는 브라우저만 필요합니다.

## 편집과 실행

1. 텍스트 편집기로 같은 폴더의 profile.json을 수정합니다. UTF-8로 저장하며 문자열은 큰따옴표로 묶습니다. template은 그대로 둡니다.
2. build.py가 있는 폴더에서 터미널을 열고 Windows에서는 `py -3 build.py` 또는 `python build.py`, macOS와 Linux에서는 `python3 build.py`를 실행합니다. Python 3.10 이상과 표준 라이브러리만 사용합니다.
3. site/index.html을 새로고침합니다. 이 파일을 직접 편집하면 다음 빌드에서 변경 내용이 사라집니다.

## 항목별 안내

- **Home**의 name, role, institution, institution_url, about은 이름, 직위, 소속, 학교 URL, 소개입니다. 소개는 문자열 안에서 \n으로 문단을 나눕니다. 사진은 media에 넣고 portrait에 파일명, portrait_alt에 대체 텍스트를 적습니다. 빈 파일명은 이니셜로 표시합니다.
- **Contact**의 email, phone, department, department_url, address, profiles는 이메일, 선택 전화번호, 학과, 학과 링크, 주소, 외부 링크입니다. profiles에는 표시명과 전체 웹 주소를 쌍으로 넣습니다. 주소에 학과를 중복 기재하지 않아도 됩니다.
- **Publications**의 papers에 논문을 추가합니다. id는 고유한 양의 정수, year는 네 자리 숫자, title, authors, venue는 제목, 저자, 출처입니다. links는 표시명과 http 또는 https 주소의 쌍입니다. 링크가 없으면 {}를 씁니다. 연도 목록은 자동 생성됩니다.
- **Research**의 topics는 한 개 이상 필요합니다. title은 탭 이름, heading은 결과 제목, summary는 소개 문단입니다. statement는 일반 텍스트나 유니코드 수식을 지원합니다. LaTeX 수식은 그림으로 넣습니다. citation에는 논문명과 정리 번호·쪽, url에는 원문 링크를 넣습니다. 각 주제의 papers에는 최상위 papers의 id를 순서대로 넣습니다. 관련 논문이 없으면 []를 씁니다.
- **그림과 영상**은 media에 넣고 경로 없이 파일명만 입력합니다. images는 [["result.png","정리 설명"]] 형식입니다. PNG, JPEG, WebP, GIF, 신뢰할 수 있는 SVG를 지원합니다. animation에 standing-wave를 입력하면 재생 가능한 정상파 예제가 나타납니다. 빈 문자열로 끌 수 있습니다. 직접 준비한 MP4나 WebM은 video에 파일명을 넣습니다. 모든 파일이 HTML에 내장되므로 짧은 영상을 권장합니다.
- **More Info**의 education과 positions는 [날짜, 설명], events는 [날짜, 행사명, 장소, URL] 형식의 행을 배열에 넣습니다. 링크가 없으면 빈 문자열을 넣습니다. 세 배열을 모두 비우면 More Info가 숨겨집니다. 최상위 papers가 비면 Publications도 숨겨집니다.

## 공개 전 확인

demo가 true이면 예시 표시와 검색 색인 제외 태그가 들어갑니다. 이 설정은 접근을 차단하지 않습니다. 가상 논문과 연락처, 그림, 설명을 모두 확인하고 demo를 false로 바꿔 다시 실행합니다. 빌더는 일부 예시 문구와 잘못된 논문 ID를 검사합니다. 사용 권한이 있는 자료만 포함하고 연락처, 외부 링크, 휴대전화 화면을 확인한 후 site/index.html만 게시합니다. 원본 파일은 따로 보관합니다.

## BibTeX

논문마다 BibTeX 미리보기, 복사, .bib 다운로드를 제공합니다. 빌드할 때 프로필 데이터에서 인용문을 생성합니다. 저자 사이는 “ and ”로 구분하세요. 권·호·쪽이나 LaTeX 수식을 정확하게 지정하려면 profile.json의 논문 항목에 bibtex 필드를 추가하고 고유한 인용 키를 가진 BibTeX 원문 전체를 문자열로 넣으세요. bibtex.py는 build.py와 같은 폴더에 두세요.

검색어와 연도를 선택한 뒤 ↓ BibTeX 버튼으로 조건에 맞는 모든 논문을 .bib 파일 하나에 저장할 수 있습니다. 괄호 안 숫자는 저장할 편수입니다. 필터가 없으면 전체 목록을 저장합니다.

## Research와 Publications의 수식

연구 설명, 관련 논문, 논문 제목에 KaTeX를 사용할 수 있습니다. 문장 안에서는 $...$ 또는 \(...\), 별도 수식 줄에는 $$...$$ 또는 \[...\]를 사용하세요. 논문 제목에는 인라인 수식을 권장합니다. profile.json에서는 역슬래시를 두 번 입력합니다.

    "summary": "For $u_0 \\in H^1(\\mathbb{R})$, we study $$u_t+u u_x=\\nu u_{xx}.$$"
    "title": "Stability in $L^2(\\mathbb{R})$"

build.py와 같은 폴더에 katex.html을 유지하세요. KaTeX 0.19.2와 자동 렌더링 코드, 글꼴, MIT 라이선스가 들어 있습니다. 생성된 페이지는 오프라인에서도 작동합니다. 직접 입력한 bibtex 필드는 원문 그대로 유지됩니다.
