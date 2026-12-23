
~~~
(\d+)\.\n#(.*)\n#(.*)\n#(.*)\n#(.*)\n#(.*)
~~~

~~~css
#_$1_1_$2 {
    background-color: var(--$1-1);
}
#_$1_2_$3 {
    background-color: var(--$1-2);
}
#_$1_3_$4 {
    background-color: var(--$1-3);
}
#_$1_4_$2 {
    background-color: var(--$1-4);
}
#_$1_5_$2 {
    background-color: var(--$1-5);
}
~~~

~~~html
<div>
     <div class="colorChip" id="_$1_1_$2"></div>
      <div class="colorChipCode">#$2</div>
</div>
<div>
     <div class="colorChip" id="_$1_2_$3"></div>
      <div class="colorChipCode">#$3</div>
</div>
<div>
     <div class="colorChip" id="_$1_3_$4"></div>
      <div class="colorChipCode">#$4</div>
</div>
<div>
     <div class="colorChip" id="_$1_4_$5"></div>
      <div class="colorChipCode">#$5</div>
</div>
<div>
     <div class="colorChip" id="_$1_5_$6"></div>
      <div class="colorChipCode">#$6</div>
</div>
~~~

~~~

2.
#384776
#606DA2
#9896B8
#C6C6E5
#F5E6EB

3.
#5d5a53
#959595
#95c8cc
#b9cece
#e5e3de

4.
#0096a5
#4cbad5
#A4C5BF
#BDDAE3
#E4DED7

5.
#0097d0
#5ebfe0
#A8B6DA
#ACCCD0
#CFDAE1

6.
#42574B
#5B786D
#879A87
#C1C0AB
#EFEADB

7.
#1C4763
#3D6075
#616775
#8B8981
#CFC0AC

8.
#5C5C5E
#6E7C7B
#909F97
#BDB19E
#D0CFCB

9.
#A99D90
#898EA2
#D0C29B
#C0CFD3
#E0DECF

10.
#ABC0F6
#C7D6F7
#D5D9F2
#E4E2F8
#E1EDF6

11.
#849AC0
#B6B1D2
#EFD0E7
#E0EAF9
#EEECFA

12.
#282E49
#485386
#6C4B70
#AE9AD6
#E4CCD3

13.
#796380
#677caa
#f38c78
#df9ba8
#e9a9a8

14.
#3C4F6A
#998CA4
#d3889c
#f69d92
#e5c0b9

15.
#393F44
#60696C
#A3B1C6
#C1C3C2
#E5E8EB

16.
#2C313C
#525F7A
#A8B1C2
#BCBCBE
#DFDFDF

17.
#5A5843
#888A80
#B8B6A8
#C5CACA
#E2E2E2

18.
#30251C
#57452A
#9D885D
#A79A84
#D7CBB4


19.
#42401D
#787C49
#8B7534
#ABC1C5
#E0DBCE

20.
#3E4066
#5E5F8B
#141635
#202449
#101126

21.
#2E3840
#75726F
#9DAAB2
#E1D5C8
#E8E6E1

~~~


1. c의 #부분 --gm-red으로
2. python의 .read, .float32, .reshape, .shape 등 . 뒤의 내장 함수들 --gm-bright-green으로
3. python의 f스트링 (예: print(f"안녕 {name}")에서 f부분 --gm-blue로)
4. 그리고 css나 html이나 js? 에서 px, s, %, em 등 --gm-orange로
5. css의 
~~~css
pre:has(code.language-c)::after {
  content: "C";
}
~~~
이 부분 pre, code -> --gm-magenta
:, ., :: -> --gm-gray
has, after -> --gm-yellow
language-c -> --gm-red
(), {} -> --gm-red
content -> --gm-cyan
"c" -> --gm-bright-green
이렇거든?? 그니까 class는 빨강, id는 마젠타, pre, code, has, after는 모르겠지만 앞서 말한 색깔로 표현되게.
6. (선택) js에서 {}, (), []는 사용 단계마다 달라지던데 해줘도 되고 안해도 되고. (단, --gm-red는 색 회전에서 제외)
7. python에서 """부분 --gm-yellow로.
8. json에서 :이 --gm-orange로 나오는 문제. --gm-gray였으면 좋겠다.
9. (선택) html에서 css와 js나올 때 설정된 css, js로 나타내는게 가능한가?
10. 
~~~html
<!doctype html>
~~~
에서 <!> -> --gm-bright-green
doctype -> --gm-orange
html -> --gm-yellow
로 표현하기
11. php에 html부분 html 설정 적용하는게 가능한가?
12. sql에 테이블, 컬럼 이름 적용 안됨. 
~~~sql
$con = mysqli_connect("localhost", "root", "0000", "playlist");
SELECT * from book;

SELECT oid from myword WHERE oid
SELECT songs.id, songs.title, songs.artist, lyrics.lyrics FROM songs LEFT JOIN lyrics ON songs.id = lyrics.song_id
~~~
SELECT, FROM 등은 빨간색 적용되는데 oid는 파랗게 안나오고 하얗게 나오와. 나머지 테이블, 칼럼이름도 하얗게 나와. 
oid등? -> --gm-blue
songs(table) -> --gm-bright-green 
id (colume) -> --gm-cyan


여기 설정은 바꾸지 말고(같은 기능을 깔끔하게 정리하는 것은 가능, 그러나 맨 아래 tr, th, td등 설정 부분 여러개 해보고 안되다가 된거라서 뭐가 기능 안하고 뭐가 제대로 나오는 코드인지 몰라서 다 써 넣음. 뭐가 맞는 코드인지 분별하는 방법 알려줘도 되고, 너가 알고 있으면 그 코드만 남기고 지저분한 중복되는 부분은 지워도 돼.) 아래 말한 것들 보완해줘. 색 설정은 절대 덧입히거나 바꾸지 말고(요구사항에 나와있는 문제 부분은 건들여도 됨. 그러나 한 언어의 요구사항 없는 다른 색상 기능은 수정하지 말것. 요구사항의 요구 색깔? 기능 만 수정하기) 보완할 점이나 개선할 점 있으면 제안해도 좋아.


여기 설정은 바꾸지 말고(같은 기능을 깔끔하게 정리하는 것은 가능) 색 설정 값(이미 색 설정한 것들, 이미 색깔 함수 적용한 것들)은 절대 덧입히거나 바꾸지 말고(요구사항에 나와있는 문제 부분은 건들여도 됨. 그러나 한 언어의 요구사항 없는 다른 색상 기능은 수정하지 말것. 요구사항의 요구 색깔? 기능 만 수정하기) 그리고 새로 만들거나 정리한 것도 최대한 기존과 동일하게 혹은 요구사항과 같게 해줘. 보완할 점이나 개선할 점 있으면 제안해도 좋아.