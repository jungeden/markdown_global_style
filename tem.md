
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
