# Mathfolio Scholar v1.4 · Portable 사용 설명서

탭 제목은 profile.json의 name을 사용해 `이름 | Home` 또는 `이름 | Publications`로 표시합니다. 테마를 바꿔도 제목은 유지됩니다.

## 시작하기

1. ZIP을 완전히 풀고 [예제 홈페이지](site/index.html)를 브라우저로 엽니다. 미리보기에는 설치가 필요 없습니다. 예시 인물과 연구 실적은 모두 가상입니다.
2. 폴더를 복사해 원본 예시를 보관합니다. VS Code 같은 편집기로 같은 폴더의 `profile.json`을 열어 UTF-8로 저장합니다. 생성된 HTML은 다음 빌드 때 덮어씁니다.
3. Python 3.10 이상이 설치된 컴퓨터에서 build.py가 있는 폴더를 터미널로 엽니다. Windows에서는 `py -3 build.py` 또는 `python build.py`, macOS와 Linux에서는 `python3 build.py`를 실행합니다. 외부 패키지는 필요 없습니다.
4. 성공 메시지를 확인하고 site/index.html을 새로고침합니다. 예시 데이터 교체가 끝나기 전까지 demo는 true로 둡니다.

## 내 정보와 논문

- template 값은 변경하지 않습니다. 다른 템플릿의 파일을 복사해 섞지 마세요.
- name, role, institution, address, email에 이름, 직위, 소속, 주소, 이메일을 입력합니다. phone은 선택 사항입니다. profiles는 표시명과 전체 웹 주소의 쌍입니다. 예를 들어 ORCID와 연구실 홈페이지를 넣을 수 있습니다.
- education과 positions에는 각각 날짜와 설명을 묶은 행을 넣습니다. 예를 들어 `[["2022","Ph.D. in Mathematics"]]`입니다.
- 최상위 papers 배열에 아래처럼 논문을 추가합니다. id는 중복 없는 양의 정수이며 나중에 발행돼도 유지합니다. year는 네 자리 숫자입니다. venue가 정확히 Preprint이면 프리프린트로 분류됩니다. 게재 논문은 학술지명과 권·쪽을 적습니다. 연도는 별도로 표시됩니다.

```json
{"id":101,"year":2026,"title":"Paper title","authors":"A. Author","venue":"Preprint","links":{"PDF":"https://example.org/paper.pdf"}}
```

- 실제 주소로 교체하고 DOI도 https://doi.org/ 로 시작하는 전체 주소를 넣습니다. 링크가 없으면 links에 빈 객체를 씁니다. 논문 삭제 전 해당 id를 topics에서도 제거하세요.
- 행사 한 행은 날짜, 제목, 장소, URL 순입니다. URL이 없으면 마지막 값에 빈 문자열을 넣습니다.

## 두 페이지 편집

- `theme`은 A(남색과 버건디), B(파랑), C(녹색) 중 하나입니다. 화면의 Theme 메뉴는 해당 탭에서만 색을 미리 봅니다. 기본값은 JSON에서 변경하고 새 탭에서 확인하세요.
- `topics`는 연구 분야 목록입니다. 예를 들어 `{"title":"Geometry","papers":[1,3]}`은 두 논문을 표시합니다. 제목을 누르면 Publications의 해당 논문이 강조됩니다.
- `events`에는 연도별로 `{"2026":[["May 8","Seminar","Seoul",""]]}`처럼 입력합니다. 연도 안에서는 입력 순서를 따릅니다. 행사는 빈 객체 `{}`로 생략할 수 있습니다.
- 두 HTML 파일과 style.css, colors.js, filter.js를 한 폴더에 유지하세요. Contents는 섹션으로 이동하며 논문 페이지에서는 연도와 검색어를 함께 사용할 수 있습니다.

## 공개 전 확인

- 연구자 이름부터 논문, 행사, URL, 연락처, 이미지까지 예시를 모두 교체합니다. demo를 false로 바꾸고 다시 빌드합니다. 이때 예시 안내와 검색 차단 메타 태그가 사라집니다. 자동 검사는 일부 예시 표현만 찾습니다.
- site 폴더만 웹 서버에 올립니다. 첫 화면에서 바로 index.html을 찾도록 설정합니다. 도메인이나 서버를 제공하는 패키지는 아닙니다. 프로필과 자료를 공개해도 되는지 확인하세요.
- 제목, 논문 링크, 검색, 모바일 화면과 영문·한글 표시를 직접 확인합니다. 기본 인터페이스는 영어입니다. 시각 디자인은 site/style.css에서 수정할 수 있습니다.
- 빌드 실패 시 profile.json의 큰따옴표, 누락된 쉼표, 마지막 항목 뒤의 불필요한 쉼표와 중복 id를 확인합니다. 기존 화면은 마지막 성공본일 수 있습니다. 터미널에서 `python -m json.tool profile.json`으로 JSON 문법을 확인할 수 있습니다.

## BibTeX

논문마다 BibTeX 미리보기, 복사, .bib 다운로드를 제공합니다. 빌드할 때 프로필 데이터에서 인용문을 생성합니다. 저자 사이는 “ and ”로 구분하세요. 권·호·쪽이나 LaTeX 수식을 정확하게 지정하려면 profile.json의 논문 항목에 bibtex 필드를 추가하고 고유한 인용 키를 가진 BibTeX 원문 전체를 문자열로 넣으세요. bibtex.py는 build.py와 같은 폴더에 두세요.

검색어와 연도를 선택한 뒤 ↓ BibTeX 버튼으로 조건에 맞는 모든 논문을 .bib 파일 하나에 저장할 수 있습니다. 괄호 안 숫자는 저장할 편수입니다. 필터가 없으면 전체 목록을 저장합니다.

## Research와 Publications의 수식

topics의 title, 선택 사항인 summary, papers의 title에 KaTeX를 사용할 수 있습니다. 문장 안에서는 $...$ 또는 \(...\), 별도 수식 줄에는 $$...$$ 또는 \[...\]를 사용하세요. 논문 제목에는 인라인 수식을 권장합니다. profile.json에서는 역슬래시를 두 번 입력합니다.

    "summary": "For $u_0 \\in H^1(\\mathbb{R})$, we study $$u_t+u u_x=\\nu u_{xx}.$$"
    "title": "Stability in $L^2(\\mathbb{R})$"

build.py와 같은 폴더에 katex.html을 유지하세요. KaTeX 0.19.2와 자동 렌더링 코드, 글꼴, MIT 라이선스가 들어 있습니다. 생성된 페이지는 오프라인에서도 작동합니다. 직접 입력한 bibtex 필드는 원문 그대로 유지됩니다.
