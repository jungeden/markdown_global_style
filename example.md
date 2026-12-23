# 전역 markdown style.css VS Code Extention**strong**

style.css VS Code Extention **예제**

1. 터미널에서 `vsce package` 실행
2. vs code → extention → `…` → **VSIX에서 설치** → my-markdown-theme.vsix 선택
*참고*

`happy HAPPY`
**`happy HAPPY`**
*`happy HAPPY`*

# h1 *this **is*** a test. *시험* **입**니다. **룰루*랄*라**

***궁금해*** 알려줘.

## h2 **hello** *this **is*** a test. *시험* **입**니다. **룰루*랄*라**

### h3 **hello** *this **is*** a test. *시험* **입**니다. **룰루*랄*라**

#### h4 **hello** *this **is*** a test. *시험* **입**니다. **룰루*랄*라**

##### h5 **hello** *this **is*** a test. *시험* **입**니다. **룰루*랄*라**

###### h6 **hello** *this **is*** a test. *시험* **입**니다. **룰루*랄*라**

<http://localhost>**hello**

ppp그냥 글씨

http://hello/hello.co

~~~sql
-- fddd
$con = mysqli_connect("localhost", "root", "0000", "playlist");
SELECT * from book;

SELECT oid from myword WHERE oid
SELECT songs.id, songs.title, songs.artist, lyrics.lyrics FROM songs LEFT JOIN lyrics ON songs.id = lyrics.song_id
~~~

~~~php
<?php
$con = mysqli_connect("localhost", "root", "0000", "playlist");
$result = mysqli_query($con, "SELECT songs.id, songs.title, songs.artist, lyrics.lyrics FROM songs LEFT JOIN lyrics ON songs.id = lyrics.song_id");
?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>


$idrow = explode(',', $addid);
    foreach ($idrow as $id) {
        $check=mysqli_query($con,"SELECT oid from myword WHERE oid='$id'");


$addid = isset($_POST['addto'])?$_POST['addto']:'';
~~~

~~~ts


console.log("")

~~~

~~~js

// 확장 호스트(Node)에서 실행되는 파일. 미리보기 웹뷰가 아니라 "렌더링 단계"에 개입한다.
// 역할: 코드 펜스(```python, ~~~txt 등)의 언어 이름을 <code data-lang="..."> 속성으로 남긴다.
// VS Code 기본 렌더러는 highlight.js 결과를 이미 HTML로 만들어 내보내서
// language-xxx 클래스가 DOM에 남지 않으므로, 웹뷰 쪽 스크립트가 언어를 알 수 없다.

function activate() {
  return {
    // VS Code가 Markdown 엔진을 만들 때 호출한다. md는 markdown-it 인스턴스.
    extendMarkdownIt(md) {
      // 기존 fence 렌더러를 보관해 두고, 그 결과 HTML만 후처리한다.
      const originalFence = md.renderer.rules.fence;

      md.renderer.rules.fence = (tokens, idx, options, env, self) => {
        const token = tokens[idx];

        // 원래 렌더링 결과(<pre class="hljs"><code>...</code></pre>)
        const html = originalFence
          ? originalFence(tokens, idx, options, env, self)
          : self.renderToken(tokens, idx, options);

        // token.info 예: "python", "txt", "markdown title=..." → 첫 단어만 사용
        const lang = (token.info || "").trim().split(/\s+/)[0];
        if (!lang) return html; // 언어 미지정 블록은 그대로 둔다(웹뷰에서 plain 처리)

        // 속성 값에 들어갈 수 있도록 안전한 문자만 남긴다.
        const safeLang = lang.replace(/[^A-Za-z0-9_+#.-]/g, "");

        // 첫 번째 <code 태그에만 data-lang 속성을 추가한다.
        return html.replace(/<code(\s|>)/, `<code data-lang="${safeLang}"$1`);
      };

      return md;
    }
  };
}

function deactivate() {}

module.exports = { activate, deactivate };

~~~

~~~html

<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>theme</title>
    <link rel="stylesheet" type="text/css" href="theme_pre.css" />
     <style>
      .themeBox {
        margin: 20px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
      }
     </style>
  </head>
  <body>
    <div class="themeBox theme1">
      <div class="themeTitle theme1">심야의 서재 (Midnight Library)</div>
      <div class="themeColorSets">
        <div class="colorPalette">
          <div class="colorChipSet">1번</div>
          <div class="colorChips">
            <div>
              <div class="colorChip" id="_1_1_0E1836"></div>
              <div class="colorChipCode">#0E1836</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </body>
</html>

~~~

~~~css

  --hl-text: var(--gm-white);
  --hl-identifier: var(--gm-bright-white);
  --hl-keyword: var(
    --gm-bright-red
  ); /* 키워드(if, def, return ...): 특수 키워드 */
  --hl-constant: var(--gm-magenta); /* 상수, 숫자 */
  --hl-builtin: var(--gm-green); /* 내장 함수/객체 (print, len, console ...): */
  --hl-function: var(--gm-bright-green); /* 함수 이름: */
  --hl-type: var(--gm-blue); /* 타입/클래스/네임스페이스: */
  --hl-string: var(--gm-yellow); /* 문자열: (표: Vim 함수/문자열) */
  --hl-regex: var(--gm-bright-cyan); /* 정규식: */
  --hl-comment: var(--gm-gray); /* 주석: + 기울임 (표: 주석) */
  --hl-operator: var(--gm-orange); /* 연산자: (표: 연산자) */
  --hl-property: var(--gm-bright-green); /* JSON 키, CSS 속성 */
  --hl-selector: var(--gm-red); /* CSS 선택자: */
  --hl-entity: var(--gm-cyan); /* HTML 엔티티 (&amp; &lt;): */

  /* 구두점 (이 6개를 언어별로 다르게 줄 수 있다) */
  --hl-punct: var(--gm-white); /* 그 외 기호 */
  --hl-brace: var(--gm-white); /* { } */
  --hl-bracket: var(--gm-white); /* [ ] */
  --hl-paren: var(--gm-white); /* ( ) */
  --hl-separator: var(--gm-white); /* , ; */
  --hl-colon: var(--gm-white); /* : */
  --hl-dot: var(--gm-white); /* . */

  /* HTML/XML */
  --hl-tag: var(--gm-orange);
  --hl-tag-punct: var(--gm-green); /* < > / */
  --hl-attr-name: var(--gm-yellow);
  --hl-attr-eq: var(--gm-green); /* = */
  --hl-attr-quote: var(--gm-green); /* " ' */
/* dddddd */
.label-dark-purple {
  color: var(--pre-label-light-purple);
  background-color: var(--pre-label-dark);
  border: 1px solid var(--pre-label-light-purple);
}

pre code .hl-custom-selector {
  color: var(--gm-bright-yellow);
}

html,
body {
  background-color: var(--bg-color);
  color: var(--main-text-color);

  font-family: var(--font-body);

  line-height: 1.8;
  font-size: 20px;
  padding: 24px;
  word-wrap: break-word;
  transition:
    background-color 0.3s ease,
    color 0.3s ease;


  ::selection {
  background-color: var(--selection-bg);
  color: var(--selection-text-color);
  border-radius: 10%;
  border: 1px soild var(--selection-border-color);
  /* color: #d0c29b; */
  }

  body:hover {
    
  }
}
~~~

~~~txt

1. one

hello

~~~

~~~md

# one

1. one

- this
  - is 

hello

~~~

~~~py
# dfdfdfdfdf

import numpy as np
import sounddevice as sd
from scipy.io import wavfile

def play_wav_streaming(filename: str, blocksize: int = 512) -> None:
    """WAV 파일을 blocksize 단위로 스트리밍 재생한다."""
    rate, data = wavfile.read(filename)
    # sounddevice는 float32(-1.0~1.0) 포맷을 권장하므로 정규화
    if data.dtype == np.int16:
        data = data.astype(np.float32) / 32768.0
    elif data.dtype == np.int32:
        data = data.astype(np.float32) / 2147483648.0

    # 모노 신호를 (N,) -> (N, 1) 형태로 통일 (다채널과 인터페이스 일치)
    if data.ndim == 1:
        data = data.reshape(-1, 1)
  
    n_samples, n_channels = data.shape
    idx = {'pos': 0} # 콜백 함수가 참조할 재생 위치 상태

    def callback(outdata, frames, time_info, status):
        if status:
            print('스트리밍 경고:', status)

        start = idx['pos']
        end = min(start + frames, n_samples)
        chunk = data[start:end]

        if len(chunk) < frames:
            # 남은 샘플이 블록 크기보다 작으면 0으로 패딩 후 재생 종료 신호
            outdata[:len(chunk)] = chunk
            outdata[len(chunk):] = 0
            raise sd.CallbackStop()
        else:
            outdata[:] = chunk

        idx['pos'] = end

    with sd.OutputStream(samplerate=rate, channels=n_channels, blocksize=blocksize, callback=callback):
        # 스트림이 콜백을 통해 재생을 마칠 때까지 메인 스레드를 대기시킴
        sd.sleep(int(n_samples / rate * 1000) + 200)

if __name__ == '__main__':
    play_wav_streaming('dt.wav', blocksize=512)

    print(f"하하 안녕{rate}")

~~~

~~~swift
<!-- ffddsfdsf -->
func greeting(_ say:String) {
  let name: String = ""
}

~~~

~~~bash

cd next

python ff 

~~~

~~~json
// ddddfs
{
  "name": "my-markdown-theme",
  "displayName": "My Markdown Theme",
  "description": "Global Markdown Preview CSS",
  "version": "1.0.0",
  "publisher": "jungeden",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/jungeden/markdown_global_style"
  },
  "engines": {
    "vscode": "^1.90.0"
  },
  "categories": [
    "Other"
  ],
  "contributes": {
    "markdown.previewStyles": [
      "./style.css"
    ]
  }
}
~~~

~~~c
// 08 크기가 5인, 배열로 구현된 스택 A에 다음과 같이 삽입과 삭제가 되풀이되었을 경우에 각 단계에서의 스택의 내용 (1차원 배열의 내용, top의 값)을 나타내시오.

#include <stdio.h>
#include <stdlib.h>

#define MAX_STACK_SIZE 5

typedef struct
{
    int array[MAX_STACK_SIZE];
    int top;
} Stack;

void init_stack(Stack *p)
{
    p->top = -1;
    for (int i = 0; i < MAX_STACK_SIZE; i++)
    {
        p->array[i] = 0;
    }
}
int is_empty(Stack *p)
{
    return p->top == -1;
}

int is_full(Stack *p)
{
    return p->top == MAX_STACK_SIZE - 1;
}

void print_stack(Stack *p)
{
    printf("           [");

    for (int i = 0; i < MAX_STACK_SIZE; i++)

    {

        if (p->array[i] == 0)
        {
            printf("%d", p->array[i]);
        }
        else
        {
            printf("\033[1;37m%d\033[0m", p->array[i]);
        }
        if (i < MAX_STACK_SIZE - 1)
        {
            printf(", ");
        }
    }

    printf("]           top = %d\n", p->top);
}
void push(Stack *p, int value)
{
    if (is_full(p))
    {
        fprintf(stderr, "error: full");
        return;
    }
    else
    {
        p->array[++(p->top)] = value;
        printf("\npush: %d", value);
        print_stack(p);
    }
}

void pop(Stack *p)
{
    if (is_empty(p))
    {
        fprintf(stderr, "error: empty");
        return;
    }
    else
    {
        p->array[p->top] = 0;
        printf("\npop:   ");
        (p->top)--;
        print_stack(p);
    }
}
int main()
{
    Stack A;

    init_stack(&A);

    push(&A, 1);
    push(&A, 2);
    push(&A, 3);
    pop(&A);
    push(&A, 4);
    push(&A, 5);
    pop(&A);

    return 0;
}

~~~

~~~

dddddd

~~~

`hello`
dkdkdkdkdk
1. **one**

    1. one_one

        1. one_one_one *gksk*
    2. one_two
    3. one_three
        1. one_three_one **strong!**
2. two **strong!**

3. three

------

- one **strong!**
  - one.one
  - one.two
    - one.two.one
    - one.two.two
      - one.two.two.one **응뭐야**
  - one.three *안녕* **강해강해**
    - one.three.one **thhh!**
- t**wo**

> hello안녕~ dd *ff* **g존나 강해** HAPPY BIRTHDAY

**hello** 안녕하세요!! **저**는 dkdfjkslkfj 안녕안녕 ㅁ내이름은 *디보* 선물을 어쩌고

*hello **strong** dddd*

one|two**st!!**|three
--|--|--
o|**strong!!**|t
n|w|h**strong**

~~dl~~ 이게 ~~아닌~~데 ~물~

> # hello *this **is*** a test. *시험* **입**니다. **룰루*랄*라**
>
> ## hello*this **is*** a test. *시험* **입**니다. **룰루*랄*라**
>
> ### hello *this **is*** a test. *시험* **입**니다. **룰루*랄*라**
>
> #### hello *this **is*** a test. *시험* **입**니다. **룰루*랄*라**
>
> ##### hello *this **is*** a test. *시험* **입**니다. **룰루*랄*라**
>
> ###### hello *this **is*** a test. *시험* **입**니다. **룰루*랄*라**

> - one
> - two
>   - ttt

> 1. **one**
>
>     1. one_one
>
>         1. one_one_one *gksk*
>     2. one_two
>     3. one_three
>         1. one_three_one **strong!**
> 2. two **strong!**
>
> 3. three
>
> ------
>
> - one **strong!**
>   - one.one
>   - one.two
>     - one.two.one
>     - one.two.two
>       - one.two.two.one **응뭐야**
>   - one.three *안녕* **강해강해**
>     - one.three.one **thhh!**
> - t**wo**


