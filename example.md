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

http://**hello**/hello.co

~~~mysql

SELECT * from book;



~~~

~~~ts


console.log("")

~~~

~~~js

console.log("")

~~~

~~~html

<p>hello</p>

~~~

~~~css
.label-dark-purple {
  color: var(--pre-label-light-purple);
  background-color: var(--pre-label-dark);
  border: 1px solid var(--pre-label-light-purple);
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

print("")

~~~

~~~swift

func greeting(_ say:String) {
  let name: String = ""
}

~~~

~~~bash

cd next

python ff 

~~~

~~~json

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

printf("dd");

~~~

~~~

dddddd

~~~

`hello`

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
