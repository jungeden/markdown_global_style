import os
import zipfile

palettes = [
    ["#0E1836", "#4C4173", "#435F9A", "#8EA4DA", "#CCDBF3"],
    ["#384776", "#606DA2", "#9896B8", "#C6C6E5", "#F5E6EB"],
    ["#5d5a53", "#959595", "#95c8cc", "#b9cece", "#e5e3de"],
    ["#0096a5", "#4cbad5", "#A4C5BF", "#BDDAE3", "#E4DED7"],
    ["#0097d0", "#5ebfe0", "#A8B6DA", "#ACCCD0", "#CFDAE1"],
    ["#42574B", "#5B786D", "#879A87", "#C1C0AB", "#EFEADB"],
    ["#1C4763", "#3D6075", "#616775", "#8B8981", "#CFC0AC"],
    ["#5C5C5E", "#6E7C7B", "#909F97", "#BDB19E", "#D0CFCB"],
    ["#A99D90", "#898EA2", "#D0C29B", "#C0CFD3", "#E0DECF"],
    ["#ABC0F6", "#C7D6F7", "#D5D9F2", "#E4E2F8", "#E1EDF6"],
    ["#849AC0", "#B6B1D2", "#EFD0E7", "#E0EAF9", "#EEECFA"],
    ["#282E49", "#485386", "#6C4B70", "#AE9AD6", "#E4CCD3"],
    ["#796380", "#677caa", "#f38c78", "#df9ba8", "#e9a9a8"],
    ["#3C4F6A", "#998CA4", "#d3889c", "#f69d92", "#e5c0b9"],
    ["#393F44", "#60696C", "#A3B1C6", "#C1C3C2", "#E5E8EB"],
    ["#2C313C", "#525F7A", "#A8B1C2", "#BCBCBE", "#DFDFDF"],
    ["#5A5843", "#888A80", "#B8B6A8", "#C5CACA", "#E2E2E2"],
    ["#30251C", "#57452A", "#9D885D", "#A79A84", "#D7CBB4"],
    ["#42401D", "#787C49", "#8B7534", "#ABC1C5", "#E0DBCE"],
    ["#3E4066", "#5E5F8B", "#141635", "#202449", "#101126"],
    ["#2E3840", "#75726F", "#9DAAB2", "#E1D5C8", "#E8E6E1"]
]

def luminance(hex_col):
    hex_col = hex_col.lstrip('#')
    if len(hex_col) == 3:
        hex_col = ''.join([c*2 for c in hex_col])
    r, g, b = tuple(int(hex_col[i:i+2], 16) for i in (0, 2, 4))
    return 0.299*r + 0.587*g + 0.114*b

os.makedirs('markdown_themes_package/themes', exist_ok=True)

style_css = """@import url('theme.css'); /* 현재 활성화된 테마. 사용 시 원하는 테마 내용을 복사하거나 이 경로를 수정하세요. */

:root {
  /* 테마 파일(theme.css)을 로드하지 못했을 때를 대비한 기본 Fallback 변수들 */
  --bg-color: #ffffff;
  --code-bg: #f4f4f4;
  --border-color: #cccccc;
  --accent-1: #888888;
  --text-color: #333333;
}

/* 
 * ==========================================
 * 1. Base & Typography
 * ==========================================
 */
html, body {
  background-color: var(--bg-color);
  color: var(--text-color);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  line-height: 1.8;
  font-size: 16px;
  padding: 24px;
  word-wrap: break-word;
  transition: background-color 0.3s ease, color 0.3s ease;
}

::selection {
  background-color: var(--accent-1);
  color: var(--bg-color);
}

p {
  margin-top: 0;
  margin-bottom: 1.2em;
}

/* 
 * ==========================================
 * 2. Headings
 * ==========================================
 */
h1, h2, h3, h4, h5, h6 {
  color: var(--text-color);
  font-weight: 700;
  margin-top: 1.5em;
  margin-bottom: 0.5em;
  line-height: 1.3;
}

h1 {
  font-size: 2.25em;
  border-bottom: 2px solid var(--accent-1);
  padding-bottom: 0.3em;
}

h2 {
  font-size: 1.75em;
  border-bottom: 1px solid var(--border-color);
  padding-bottom: 0.3em;
}

h3 {
  font-size: 1.5em;
  color: var(--accent-1);
}

h4 { font-size: 1.25em; }
h5 { font-size: 1.1em; color: var(--border-color); }
h6 { font-size: 1em; color: var(--code-bg); text-transform: uppercase; letter-spacing: 1px; }

/* 
 * ==========================================
 * 3. Links & Text Formatting
 * ==========================================
 */
a {
  color: var(--accent-1);
  text-decoration: none;
  border-bottom: 1px solid transparent;
  transition: all 0.2s ease-in-out;
}

a:hover {
  color: var(--text-color);
  border-bottom: 1px solid var(--accent-1);
}

a:visited {
  opacity: 0.8;
}

strong {
  font-weight: 800;
  color: var(--accent-1);
}

em {
  font-style: italic;
  opacity: 0.9;
}

del {
  text-decoration: line-through;
  opacity: 0.6;
}

/* 
 * ==========================================
 * 4. Code & Preformatted Text
 * ==========================================
 */
code {
  background-color: var(--code-bg);
  color: var(--accent-1);
  padding: 0.2em 0.4em;
  font-size: 0.9em;
  font-weight: 600;
  border-radius: 4px;
  font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, Courier, monospace;
}

pre {
  background-color: var(--code-bg);
  border: 1px solid var(--border-color);
  border-radius: 6px;
  padding: 1.2em;
  overflow-x: auto;
  line-height: 1.5;
  box-shadow: 0 2px 5px rgba(0,0,0,0.05);
}

pre code {
  background: transparent;
  color: var(--text-color);
  padding: 0;
  font-weight: normal;
  border-radius: 0;
}

/* Extension-specific code blocks styling (Left border highlight) */
pre code.language-javascript, pre code.language-js, pre code.language-ts {
  border-left: 3px solid #f7df1e;
  padding-left: 10px;
}
pre code.language-python, pre code.language-py {
  border-left: 3px solid #3572A5;
  padding-left: 10px;
}
pre code.language-html, pre code.language-css {
  border-left: 3px solid #e34c26;
  padding-left: 10px;
}
pre code.language-json {
  border-left: 3px solid var(--accent-1);
  padding-left: 10px;
}
pre code.language-bash, pre code.language-sh {
  border-left: 3px solid var(--text-color);
  padding-left: 10px;
}

/* 
 * ==========================================
 * 5. Blockquotes
 * ==========================================
 */
blockquote {
  border-left: 5px solid var(--accent-1);
  background-color: var(--code-bg);
  color: var(--text-color);
  margin: 1.5em 0;
  padding: 0.8em 1.2em;
  border-radius: 0 6px 6px 0;
  font-style: italic;
  opacity: 0.9;
}

blockquote p:last-child {
  margin-bottom: 0;
}

/* 
 * ==========================================
 * 6. Lists & Checkboxes
 * ==========================================
 */
ul, ol {
  padding-left: 2em;
  margin-bottom: 1.2em;
}

ul { list-style-type: square; }
ul ul { list-style-type: circle; }
ul ul ul { list-style-type: disc; }

ol { list-style-type: decimal-leading-zero; }
ol ol { list-style-type: lower-alpha; }

li {
  margin-bottom: 0.4em;
}

li::marker {
  color: var(--accent-1);
  font-weight: bold;
}

/* Task lists (Checkboxes) */
input[type="checkbox"] {
  accent-color: var(--accent-1);
  width: 1.1em;
  height: 1.1em;
  margin-right: 0.5em;
  vertical-align: middle;
  cursor: pointer;
}

/* 
 * ==========================================
 * 7. Tables
 * ==========================================
 */
table {
  border-collapse: collapse;
  width: 100%;
  margin: 2em 0;
  font-size: 0.95em;
  border-radius: 6px;
  overflow: hidden;
  box-shadow: 0 0 0 1px var(--border-color);
}

thead {
  background-color: var(--code-bg);
}

th, td {
  border: 1px solid var(--border-color);
  padding: 0.8em 1em;
  text-align: left;
}

th {
  font-weight: 700;
  color: var(--accent-1);
  text-transform: uppercase;
  font-size: 0.9em;
  letter-spacing: 0.5px;
}

tbody tr:nth-child(even) {
  background-color: var(--code-bg);
  opacity: 0.7;
}

tbody tr:hover {
  background-color: var(--border-color);
  transition: background-color 0.2s;
}

/* 
 * ==========================================
 * 8. Media & Misc
 * ==========================================
 */
img {
  max-width: 100%;
  height: auto;
  border-radius: 6px;
  box-shadow: 0 4px 8px rgba(0,0,0,0.1);
  margin: 1em 0;
}

hr {
  border: none;
  border-top: 2px dashed var(--border-color);
  margin: 2.5em 0;
  opacity: 0.6;
}

kbd {
  background-color: var(--code-bg);
  border: 1px solid var(--border-color);
  border-radius: 4px;
  box-shadow: 0 2px 0 var(--border-color);
  color: var(--text-color);
  font-family: inherit;
  font-size: 0.85em;
  padding: 0.2em 0.5em;
}

/* 
 * ==========================================
 * 9. Scrollbar Customization
 * ==========================================
 */
::-webkit-scrollbar {
  width: 10px;
  height: 10px;
}

::-webkit-scrollbar-track {
  background: var(--bg-color);
  border-radius: 4px;
}

::-webkit-scrollbar-thumb {
  background: var(--border-color);
  border-radius: 4px;
  border: 2px solid var(--bg-color);
}

::-webkit-scrollbar-thumb:hover {
  background: var(--accent-1);
}
"""

with open('markdown_themes_package/style.css', 'w') as f:
    f.write(style_css)

# Generate 21 themes
for i, p in enumerate(palettes):
    # Sort colors by luminance (darkest to lightest)
    sorted_p = sorted(p, key=luminance)
    avg_lum = sum(luminance(c) for c in p) / 5
    
    # Map based on overall theme brightness
    if avg_lum < 127: # Dark Theme
        mapping = {
            'bg-color': sorted_p[0],       # 가장 어두운 색 (배경)
            'code-bg': sorted_p[1],        # 약간 밝은 색 (코드블록, 인용구 배경)
            'border-color': sorted_p[2],   # 중간 색 (테두리)
            'accent-1': sorted_p[3],       # 포인트 색 (링크, 강조, H3)
            'text-color': sorted_p[4]      # 가장 밝은 색 (텍스트)
        }
        theme_type = "Dark"
    else: # Light Theme
        mapping = {
            'bg-color': sorted_p[4],       # 가장 밝은 색 (배경)
            'code-bg': sorted_p[3],        # 약간 어두운 색 (코드블록, 인용구 배경)
            'border-color': sorted_p[2],   # 중간 색 (테두리)
            'accent-1': sorted_p[1],       # 포인트 색 (링크, 강조, H3)
            'text-color': sorted_p[0]      # 가장 어두운 색 (텍스트)
        }
        theme_type = "Light"

    theme_content = f"/* Theme {i+1} ({theme_type}) */\n:root {{\n"
    for k, v in mapping.items():
        theme_content += f"  --{k}: {v};\n"
    theme_content += "}\n"
    
    with open(f'markdown_themes_package/themes/theme-{i+1:02d}.css', 'w') as f:
        f.write(theme_content)

# README
readme_md = """# Markdown Theme Extension Package

요청하신 21가지 컬러 팔레트 기반의 VS Code Markdown 스타일 패키지입니다.

## 📁 구조
- `style.css`: 마크다운의 세부적인 스타일링(글자, 표, 인용구, 코드 블록 확장자별 하이라이트 등)이 변수(`var(--...)`)로 적용된 메인 CSS 파일입니다.
- `themes/`: 21개의 팔레트가 명도(Luminance)에 따라 가독성 좋게 Dark/Light 모드로 자동 분석되어 분리된 테마 파일들입니다.

## 💡 사용 방법
1. VS Code 익스텐션의 적용 구조상, 메인으로 불러오는 파일은 `style.css` 하나입니다.
2. 원하는 테마(예: `themes/theme-04.css`)의 내용(전체)을 복사해서 `style.css`와 같은 디렉토리에 `theme.css`라는 이름으로 저장하거나, `style.css` 맨 위 `@import` 경로를 원하는 테마 파일 경로로 수정하세요.
3. 각 색상은 전체 5색상이 [배경, 코드 블록 배경, 테두리, 강조(Accent), 텍스트] 5가지 역할로 낭비 없이 균형 있게 매핑되었습니다.
"""

with open('markdown_themes_package/README.md', 'w') as f:
    f.write(readme_md)

# Create zip
zip_path = './markdown_theme_package.zip'
with zipfile.ZipFile(zip_path, 'w') as zf:
    for root, dirs, files in os.walk('markdown_themes_package'):
        for file in files:
            zf.write(os.path.join(root, file), os.path.relpath(os.path.join(root, file), 'markdown_themes_package'))

print(f"[file-tag: markdown_theme_package.zip]")