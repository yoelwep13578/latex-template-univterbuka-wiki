!!! note "Catatan"
    Sebagian pengaturan warna tidak bisa langsung diisi dengan nama warna. Jika mengalami _error_ saat mengatur warna di dalam pengaturan perintah atau _environment_ tertentu, bungkuslah dengan `\color{}`.
    
    Contoh:
    - `red` --> `\color{red}`
    - `purple!20` --> `\color{purple!20}`

## Warna Tambahan _Template_

### Warna Abu-Abu

Warna ini dipakai untuk dasar warna _background_ dan _border_ pada:
- kode sebaris _Markdown style_ (`\inlinesnippet{}`)
- blok kode _Listing_ `lstlisting`
- blok kode _Listing_ berintegrasi _Tcolorbox_ (`lstcode` dan `lstcodecap`)

| Warna | Nama | Hex | RGB |
|:-----:|------|-----|-----|
| ![graybg color](https://singlecolorimage.com/get/F9F9F9/50x20) | graybg | #F9F9F9 | (249, 249, 249) |
| ![graybr color](https://singlecolorimage.com/get/CCCCCC/50x20) | graybr | #CCCCCC | (204, 204, 204) |

### Set Warna Monokai-Like

Warna ini digunakan sebagai kumpulan warna _syntax highlighting Listing_. Warna ini mendekati warna Monokai pada versi terang.

| Warna | Nama            | Hex     | RGB             |
|:-----:|-----------------|---------|-----------------|
| ![monokai-bg color](https://singlecolorimage.com/get/FAFAFA/50x20) | monokai-bg | #FAFAFA | (250, 250, 250) |
| ![monokai-comment color](https://singlecolorimage.com/get/75715E/50x20) | monokai-comment | #75715E | (117, 113, 94) |
| ![monokai-purple color](https://singlecolorimage.com/get/8959A8/50x20) | monokai-purple | #8959A8 | (137, 89, 168) |
| ![monokai-green color](https://singlecolorimage.com/get/3A6E3B/50x20) | monokai-green | #3A6E3B | (58, 110, 59) |
| ![monokai-orange color](https://singlecolorimage.com/get/FD971F/50x20) | monokai-orange | #FD971F | (253, 151, 31) |
| ![monokai-blue color](https://singlecolorimage.com/get/519ABA/50x20) | monokai-blue | #519ABA | (81, 154, 186) |


## 19 Warna Dasar _X Color_

Warna-warna dasar yang tersedia pada paket `xcolor` jika hanya dimuat dengan `\usepackage{xcolor}`.

| Warna | Nama | Hex | RGB |
|:-----:|------|-----|-----|
| ![red color](https://singlecolorimage.com/get/FF0000/50x20) | red | #FF0000 | (255, 0, 0) |
| ![green color](https://singlecolorimage.com/get/00FF00/50x20) | green | #00FF00 | (0, 255, 0) |
| ![blue color](https://singlecolorimage.com/get/0000FF/50x20) | blue | #0000FF | (0, 0, 255) |
| ![cyan color](https://singlecolorimage.com/get/00FFFF/50x20) | cyan | #00FFFF | (0, 255, 255) |
| ![magenta color](https://singlecolorimage.com/get/FF00FF/50x20) | magenta | #FF00FF | (255, 0, 255) |
| ![yellow color](https://singlecolorimage.com/get/FFFF00/50x20) | yellow | #FFFF00 | (255, 255, 0) |
| ![black color](https://singlecolorimage.com/get/000000/50x20) | black | #000000 | (0, 0, 0) |
| ![white color](https://singlecolorimage.com/get/FFFFFF/50x20) | white | #FFFFFF | (255, 255, 255) |
| ![gray color](https://singlecolorimage.com/get/808080/50x20) | gray | #808080 | (128, 128, 128) |
| ![darkgray color](https://singlecolorimage.com/get/404040/50x20) | darkgray | #404040 | (64, 64, 64) |
| ![lightgray color](https://singlecolorimage.com/get/BFBFBF/50x20) | lightgray | #BFBFBF | (191, 191, 191) |
| ![brown color](https://singlecolorimage.com/get/BF8040/50x20) | brown | #BF8040 | (191, 128, 64) |
| ![lime color](https://singlecolorimage.com/get/BFFF00/50x20) | lime | #BFFF00 | (191, 255, 0) |
| ![olive color](https://singlecolorimage.com/get/808000/50x20) | olive | #808000 | (128, 128, 0) |
| ![orange color](https://singlecolorimage.com/get/FF8000/50x20) | orange | #FF8000 | (255, 128, 0) |
| ![pink color](https://singlecolorimage.com/get/FFBFBF/50x20) | pink | #FFBFBF | (255, 191, 191) |
| ![purple color](https://singlecolorimage.com/get/BF0040/50x20) | purple | #BF0040 | (191, 0, 64) |
| ![teal color](https://singlecolorimage.com/get/008080/50x20) | teal | #008080 | (0, 128, 128) |
| ![violet color](https://singlecolorimage.com/get/800080/50x20) | violet | #800080 | (128, 0, 128) |

### Mengatur Kepekatan Warna

Kepekatan warna dapat diatur dengan memakai `WARNA!KEPEKATAN`.

- `WARNA` diisi dengan nama 19 Warna Dasar _X Color_ 
- `KEPEKATAN` diisi dengan kepekatan dari 1 sampai 100 (semakin besar akan semakin pekat)

**Contoh**

- `red!20`: Merah dengan kepekatan 20% (80% sisanya bercampur putih)
- `gray!4`: Abu-abu dengan kepekatan 4% (96% sisanya bercampur putih)

### Mengatur Campuran 2 Warna

Warna dapat dicampur dengan warna lainnya menggunakan `WARNA_SATU!KEPEKATAN!WARNA_DUA`

- `WARNA_SATU` dan `WARNA_DUA` diisi dengan nama 19 Warna Dasar _X Color_
- `CAMPURAN` diisi dengan kekuatan campuran warna satu dari 1 sampai 100 (semakin besar akan semakin dominan)

**Contoh**

- `red!50!green`: Campuran merah 50% dengan hijau (50%). Warna yang keluar adalah kuning gelap.
- `green!70!blue`: Campuran hijau 70% dengan biru (30%). Warna yang keluar lebih dominan hijau dan agak kebiruan.


## Sembilan Warna

Kelompok sembilan warna berasal dari paket `ninecolors` yang aktif ketika memuat `xcolor` dengan paket lain yang dibuat oleh pembuat yang sama (seperti `tabularray` atau `codehigh`).

Penamaan warna memakai akhiran angka 1 sampai 9. Semakin kecil angkanya akan mendekati warna hitam, semakin besar angkanya akan mendekati warna putih.

_Warna Ninecolors (Dengan Saturasi Bawaan: Medium)_

| Warna | Nama | Hex | RGB |  | Warna | Nama | Hex | RGB |  | Warna | Nama | Hex | RGB |  | Warna | Nama | Hex | RGB |  | Warna | Nama | Hex | RGB |  | Warna | Nama | Hex | RGB |  | Warna | Nama | Hex | RGB |  | Warna | Nama | Hex | RGB |  | Warna | Nama | Hex | RGB |  | Warna | Nama | Hex | RGB |  | Warna | Nama | Hex | RGB |  | Warna | Nama | Hex | RGB |  | Warna | Nama | Hex | RGB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ![gray1color](https://singlecolorimage.com/get/242424/50x20) | gray1 | #242424 | (36, 36, 36) |  | ![red1color](https://singlecolorimage.com/get/470E0F/50x20) | red1 | #470E0F | (71, 14, 15) |  | ![brown1color](https://singlecolorimage.com/get/36200C/50x20) | brown1 | #36200C | (54, 32, 12) |  | ![yellow1color](https://singlecolorimage.com/get/262609/50x20) | yellow1 | #262609 | (38, 38, 9) |  | ![olive1color](https://singlecolorimage.com/get/192908/50x20) | olive1 | #192908 | (25, 41, 8) |  | ![green1color](https://singlecolorimage.com/get/082C09/50x20) | green1 | #082C09 | (8, 44, 9) |  | ![teal1color](https://singlecolorimage.com/get/082819/50x20) | teal1 | #082819 | (8, 40, 25) |  | ![cyan1color](https://singlecolorimage.com/get/09292A/50x20) | cyan1 | #09292A | (9, 41, 42) |  | ![azure1color](https://singlecolorimage.com/get/0D253D/50x20) | azure1 | #0D253D | (13, 37, 61) |  | ![blue1color](https://singlecolorimage.com/get/161766/50x20) | blue1 | #161766 | (22, 23, 102) |  | ![violet1color](https://singlecolorimage.com/get/331153/50x20) | violet1 | #331153 | (51, 17, 83) |  | ![magenta1color](https://singlecolorimage.com/get/400E41/50x20) | magenta1 | #400E41 | (64, 14, 65) |  | ![purple1color](https://singlecolorimage.com/get/450E2A/50x20) | purple1 | #450E2A | (69, 14, 42) |
| ![gray2color](https://singlecolorimage.com/get/3B3B3B/50x20) | gray2 | #3B3B3B | (59, 59, 59) |  | ![red2color](https://singlecolorimage.com/get/70171A/50x20) | red2 | #70171A | (112, 23, 26) |  | ![brown2color](https://singlecolorimage.com/get/553414/50x20) | brown2 | #553414 | (85, 52, 20) |  | ![yellow2color](https://singlecolorimage.com/get/3C3D0C/50x20) | yellow2 | #3C3D0C | (60, 61, 12) |  | ![olive2color](https://singlecolorimage.com/get/294110/50x20) | olive2 | #294110 | (41, 65, 16) |  | ![green2color](https://singlecolorimage.com/get/0F430F/50x20) | green2 | #0F430F | (15, 67, 15) |  | ![teal2color](https://singlecolorimage.com/get/0E4228/50x20) | teal2 | #0E4228 | (14, 66, 40) |  | ![cyan2color](https://singlecolorimage.com/get/0F423E/50x20) | cyan2 | #0F423E | (15, 66, 62) |  | ![azure2color](https://singlecolorimage.com/get/123A5E/50x20) | azure2 | #123A5E | (18, 58, 94) |  | ![blue2color](https://singlecolorimage.com/get/2522A5/50x20) | blue2 | #2522A5 | (37, 34, 165) |  | ![violet2color](https://singlecolorimage.com/get/501C87/50x20) | violet2 | #501C87 | (80, 28, 135) |  | ![magenta2color](https://singlecolorimage.com/get/651665/50x20) | magenta2 | #651665 | (101, 22, 101) |  | ![purple2color](https://singlecolorimage.com/get/6C1842/50x20) | purple2 | #6C1842 | (108, 24, 66) |
| ![gray3color](https://singlecolorimage.com/get/4D4D4D/50x20) | gray3 | #4D4D4D | (77, 77, 77) |  | ![red3color](https://singlecolorimage.com/get/942020/50x20) | red3 | #942020 | (148, 32, 32) |  | ![brown3color](https://singlecolorimage.com/get/6F4417/50x20) | brown3 | #6F4417 | (111, 68, 23) |  | ![yellow3color](https://singlecolorimage.com/get/4F5012/50x20) | yellow3 | #4F5012 | (79, 80, 18) |  | ![olive3color](https://singlecolorimage.com/get/365813/50x20) | olive3 | #365813 | (54, 88, 19) |  | ![green3color](https://singlecolorimage.com/get/145B15/50x20) | green3 | #145B15 | (20, 91, 21) |  | ![teal3color](https://singlecolorimage.com/get/135936/50x20) | teal3 | #135936 | (19, 89, 54) |  | ![cyan3color](https://singlecolorimage.com/get/125757/50x20) | cyan3 | #125757 | (18, 87, 87) |  | ![azure3color](https://singlecolorimage.com/get/1A5284/50x20) | azure3 | #1A5284 | (26, 82, 132) |  | ![blue3color](https://singlecolorimage.com/get/3331D6/50x20) | blue3 | #3331D6 | (51, 49, 214) |  | ![violet3color](https://singlecolorimage.com/get/6A26B1/50x20) | violet3 | #6A26B1 | (106, 38, 177) |  | ![magenta3color](https://singlecolorimage.com/get/861C87/50x20) | magenta3 | #861C87 | (134, 28, 135) |  | ![purple3color](https://singlecolorimage.com/get/901E57/50x20) | purple3 | #901E57 | (144, 30, 87) |
| ![gray4color](https://singlecolorimage.com/get/626262/50x20) | gray4 | #626262 | (98, 98, 98) |  | ![red4color](https://singlecolorimage.com/get/B72828/50x20) | red4 | #B72828 | (183, 40, 40) |  | ![brown4color](https://singlecolorimage.com/get/8A531D/50x20) | brown4 | #8A531D | (138, 83, 29) |  | ![yellow4color](https://singlecolorimage.com/get/636215/50x20) | yellow4 | #636215 | (99, 98, 21) |  | ![olive4color](https://singlecolorimage.com/get/426B16/50x20) | olive4 | #426B16 | (66, 107, 22) |  | ![green4color](https://singlecolorimage.com/get/177117/50x20) | green4 | #177117 | (23, 113, 23) |  | ![teal4color](https://singlecolorimage.com/get/176E41/50x20) | teal4 | #176E41 | (23, 110, 65) |  | ![cyan4color](https://singlecolorimage.com/get/166B6A/50x20) | cyan4 | #166B6A | (22, 107, 106) |  | ![azure4color](https://singlecolorimage.com/get/2363A4/50x20) | azure4 | #2363A4 | (35, 99, 164) |  | ![blue4color](https://singlecolorimage.com/get/4C4CD9/50x20) | blue4 | #4C4CD9 | (76, 76, 217) |  | ![violet4color](https://singlecolorimage.com/get/8333D4/50x20) | violet4 | #8333D4 | (131, 51, 212) |  | ![magenta4color](https://singlecolorimage.com/get/A623A8/50x20) | magenta4 | #A623A8 | (166, 35, 168) |  | ![purple4color](https://singlecolorimage.com/get/B2256C/50x20) | purple4 | #B2256C | (178, 37, 108) |
| ![gray5color](https://singlecolorimage.com/get/767676/50x20) | gray5 | #767676 | (118, 118, 118) |  | ![red5color](https://singlecolorimage.com/get/D63E3D/50x20) | red5 | #D63E3D | (214, 62, 61) |  | ![brown5color](https://singlecolorimage.com/get/AA6725/50x20) | brown5 | #AA6725 | (170, 103, 37) |  | ![yellow5color](https://singlecolorimage.com/get/797B1B/50x20) | yellow5 | #797B1B | (121, 123, 27) |  | ![olive5color](https://singlecolorimage.com/get/50831B/50x20) | olive5 | #50831B | (80, 131, 27) |  | ![green5color](https://singlecolorimage.com/get/1D871C/50x20) | green5 | #1D871C | (29, 135, 28) |  | ![teal5color](https://singlecolorimage.com/get/1C8653/50x20) | teal5 | #1C8653 | (28, 134, 83) |  | ![cyan5color](https://singlecolorimage.com/get/1B8281/50x20) | cyan5 | #1B8281 | (27, 130, 129) |  | ![azure5color](https://singlecolorimage.com/get/2978C4/50x20) | azure5 | #2978C4 | (41, 120, 196) |  | ![blue5color](https://singlecolorimage.com/get/6566DE/50x20) | blue5 | #6566DE | (101, 102, 222) |  | ![violet5color](https://singlecolorimage.com/get/9753DC/50x20) | violet5 | #9753DC | (151, 83, 220) |  | ![magenta5color](https://singlecolorimage.com/get/C72CC9/50x20) | magenta5 | #C72CC9 | (199, 44, 201) |  | ![purple5color](https://singlecolorimage.com/get/D23484/50x20) | purple5 | #D23484 | (210, 52, 132) |
| ![gray6color](https://singlecolorimage.com/get/8C8C8C/50x20) | gray6 | #8C8C8C | (140, 140, 140) |  | ![red6color](https://singlecolorimage.com/get/DE6565/50x20) | red6 | #DE6565 | (222, 101, 101) |  | ![brown6color](https://singlecolorimage.com/get/C7792A/50x20) | brown6 | #C7792A | (199, 121, 42) |  | ![yellow6color](https://singlecolorimage.com/get/90911D/50x20) | yellow6 | #90911D | (144, 145, 29) |  | ![olive6color](https://singlecolorimage.com/get/5F9B23/50x20) | olive6 | #5F9B23 | (95, 155, 35) |  | ![green6color](https://singlecolorimage.com/get/21A122/50x20) | green6 | #21A122 | (33, 161, 34) |  | ![teal6color](https://singlecolorimage.com/get/219F60/50x20) | teal6 | #219F60 | (33, 159, 96) |  | ![cyan6color](https://singlecolorimage.com/get/219C9B/50x20) | cyan6 | #219C9B | (33, 156, 155) |  | ![azure6color](https://singlecolorimage.com/get/4790D9/50x20) | azure6 | #4790D9 | (71, 144, 217) |  | ![blue6color](https://singlecolorimage.com/get/8383E7/50x20) | blue6 | #8383E7 | (131, 131, 231) |  | ![violet6color](https://singlecolorimage.com/get/A973E0/50x20) | violet6 | #A973E0 | (169, 115, 224) |  | ![magenta6color](https://singlecolorimage.com/get/DC53DC/50x20) | magenta6 | #DC53DC | (220, 83, 220) |  | ![purple6color](https://singlecolorimage.com/get/E05F9D/50x20) | purple6 | #E05F9D | (224, 95, 157) |
| ![gray7color](https://singlecolorimage.com/get/A2A2A2/50x20) | gray7 | #A2A2A2 | (162, 162, 162) |  | ![red7color](https://singlecolorimage.com/get/E58A89/50x20) | red7 | #E58A89 | (229, 138, 137) |  | ![brown7color](https://singlecolorimage.com/get/DA954F/50x20) | brown7 | #DA954F | (218, 149, 79) |  | ![yellow7color](https://singlecolorimage.com/get/A8A923/50x20) | yellow7 | #A8A923 | (168, 169, 35) |  | ![olive7color](https://singlecolorimage.com/get/70B928/50x20) | olive7 | #70B928 | (112, 185, 40) |  | ![green7color](https://singlecolorimage.com/get/28BE27/50x20) | green7 | #28BE27 | (40, 190, 39) |  | ![teal7color](https://singlecolorimage.com/get/28BA72/50x20) | teal7 | #28BA72 | (40, 186, 114) |  | ![cyan7color](https://singlecolorimage.com/get/25B4B4/50x20) | cyan7 | #25B4B4 | (37, 180, 180) |  | ![azure7color](https://singlecolorimage.com/get/6FA8E0/50x20) | azure7 | #6FA8E0 | (111, 168, 224) |  | ![blue7color](https://singlecolorimage.com/get/9D9EEB/50x20) | blue7 | #9D9EEB | (157, 158, 235) |  | ![violet7color](https://singlecolorimage.com/get/BC91E6/50x20) | violet7 | #BC91E6 | (188, 145, 230) |  | ![magenta7color](https://singlecolorimage.com/get/E581E4/50x20) | magenta7 | #E581E4 | (229, 129, 228) |  | ![purple7color](https://singlecolorimage.com/get/E685B6/50x20) | purple7 | #E685B6 | (230, 133, 182) |
| ![gray8color](https://singlecolorimage.com/get/BFBFBF/50x20) | gray8 | #BFBFBF | (191, 191, 191) |  | ![red8color](https://singlecolorimage.com/get/ECAFAF/50x20) | red8 | #ECAFAF | (236, 175, 175) |  | ![brown8color](https://singlecolorimage.com/get/E6B888/50x20) | brown8 | #E6B888 | (230, 184, 136) |  | ![yellow8color](https://singlecolorimage.com/get/C5C52A/50x20) | yellow8 | #C5C52A | (197, 197, 42) |  | ![olive8color](https://singlecolorimage.com/get/85D634/50x20) | olive8 | #85D634 | (133, 214, 52) |  | ![green8color](https://singlecolorimage.com/get/4ED94F/50x20) | green8 | #4ED94F | (78, 217, 79) |  | ![teal8color](https://singlecolorimage.com/get/44D98E/50x20) | teal8 | #44D98E | (68, 217, 142) |  | ![cyan8color](https://singlecolorimage.com/get/31D5D5/50x20) | cyan8 | #31D5D5 | (49, 213, 213) |  | ![azure8color](https://singlecolorimage.com/get/9EC5EA/50x20) | azure8 | #9EC5EA | (158, 197, 234) |  | ![blue8color](https://singlecolorimage.com/get/BBBCF0/50x20) | blue8 | #BBBCF0 | (187, 188, 240) |  | ![violet8color](https://singlecolorimage.com/get/D2B4F0/50x20) | violet8 | #D2B4F0 | (210, 180, 240) |  | ![magenta8color](https://singlecolorimage.com/get/EDA9ED/50x20) | magenta8 | #EDA9ED | (237, 169, 237) |  | ![purple8color](https://singlecolorimage.com/get/EDADCE/50x20) | purple8 | #EDADCE | (237, 173, 206) |
| ![gray9color](https://singlecolorimage.com/get/DEDEDE/50x20) | gray9 | #DEDEDE | (222, 222, 222) |  | ![red9color](https://singlecolorimage.com/get/F7D7D7/50x20) | red9 | #F7D7D7 | (247, 215, 215) |  | ![brown9color](https://singlecolorimage.com/get/F2DAC2/50x20) | brown9 | #F2DAC2 | (242, 218, 194) |  | ![yellow9color](https://singlecolorimage.com/get/E3E47B/50x20) | yellow9 | #E3E47B | (227, 228, 123) |  | ![olive9color](https://singlecolorimage.com/get/C3EB9C/50x20) | olive9 | #C3EB9C | (195, 235, 156) |  | ![green9color](https://singlecolorimage.com/get/ABEDAB/50x20) | green9 | #ABEDAB | (171, 237, 171) |  | ![teal9color](https://singlecolorimage.com/get/A6EDCA/50x20) | teal9 | #A6EDCA | (166, 237, 202) |  | ![cyan9color](https://singlecolorimage.com/get/A0ECEB/50x20) | cyan9 | #A0ECEB | (160, 236, 235) |  | ![azure9color](https://singlecolorimage.com/get/CBE0F4/50x20) | azure9 | #CBE0F4 | (203, 224, 244) |  | ![blue9color](https://singlecolorimage.com/get/DCDCF8/50x20) | blue9 | #DCDCF8 | (220, 220, 248) |  | ![violet9color](https://singlecolorimage.com/get/E8D7F8/50x20) | violet9 | #E8D7F8 | (232, 215, 248) |  | ![magenta9color](https://singlecolorimage.com/get/F5D2F5/50x20) | magenta9 | #F5D2F5 | (245, 210, 245) |  | ![purple9color](https://singlecolorimage.com/get/F6D3E6/50x20) | purple9 | #F6D3E6 | (246, 211, 230) |

