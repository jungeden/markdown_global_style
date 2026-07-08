# Markdown Theme Extension Package

요청하신 21가지 컬러 팔레트 기반의 VS Code Markdown 스타일 패키지입니다.

## 📁 구조
- `style.css`: 마크다운의 세부적인 스타일링(글자, 표, 인용구, 코드 블록 확장자별 하이라이트 등)이 변수(`var(--...)`)로 적용된 메인 CSS 파일입니다.
- `themes/`: 21개의 팔레트가 명도(Luminance)에 따라 가독성 좋게 Dark/Light 모드로 자동 분석되어 분리된 테마 파일들입니다.

## 💡 사용 방법
1. VS Code 익스텐션의 적용 구조상, 메인으로 불러오는 파일은 `style.css` 하나입니다.
2. 원하는 테마(예: `themes/theme-04.css`)의 내용(전체)을 복사해서 `style.css`와 같은 디렉토리에 `theme.css`라는 이름으로 저장하거나, `style.css` 맨 위 `@import` 경로를 원하는 테마 파일 경로로 수정하세요.
3. 각 색상은 전체 5색상이 [배경, 코드 블록 배경, 테두리, 강조(Accent), 텍스트] 5가지 역할로 낭비 없이 균형 있게 매핑되었습니다.
