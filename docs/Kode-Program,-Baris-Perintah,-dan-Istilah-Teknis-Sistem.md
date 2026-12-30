!!! important "Penting"
    Perubahan di _template_ versi 2:
    - Perintah `\verbinlinesnippet{}` dihapus karena tidak stabil. Gunakan `\inlinesnippet{}` sebagai gantinya.
    - Sisipan blok kode program yang berintegrasi dengan `tcolorbox`. Dapat digunakan dengan _environment_:
      - `lstcode` untuk blok kode tanpa keterangan
      - `lstcodecap` untuk blok kode yang disertai keterangan
    - Style kode bernomor
      - `[style=numbered]` hanya untuk _environment_ `lstlisting`
      - `[style=lstcodenumbered]` hanya untuk _environment_ `lstcode` dan `lstcodecap`

# 1. Istilah Sistem, Baris Perintah, dan Kode Sebaris

## 1.1 Teks _Monospace_ Polos (`\texttt{}`)

Perintah `\texttt` digunakan untuk menulis istilah sistem atau baris perintah yang ramah untuk dilihat & disalin.

**Contoh**

```tex
Sistem operasi Linux berbasis/berturunan dari Debian umumnya menggunakan \texttt{apt} 
sebagai pengelola paket aplikasinya. Dalam \texttt{apt}, daftar repositori kumpulan 
aplikasi tersimpan di \texttt{/etc/apt/sources.list}. Rutinitas yang perlu dilakukan 
setelah beres menginstal sistem operasi ini adalah memperbarui daftar kesediaan 
aplikasi dengan menjalankan perintah \texttt{sudo apt update}, kemudian memperbarui 
semua aplikasi ke versi yang lebih baru dengan perintah \texttt{sudo apt upgrade}. 
Perhatikan bahwa di sini kita tidak lagi memakai \texttt{apt-get} karena perintah itu 
sudah ketinggalan zaman.
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/44f7cc56-742c-4962-a7ca-0996b43f45c2" />
</p>

!!! note "Catatan"
    Perintah `\texttt` hanya mengubah _font_-nya menjadi _monospace_, tetapi tidak mengisolasi karakter yang memicu bentrok dengan bahasa kode LaTeX. Cara lain untuk menyisipkan istilah sistem atau baris perintah yang ramah untuk dilihat & disalin adalah dengan menggunakan perintah `\verb`.

## 1.2 Teks _Monospace_ yang Aman dengan Karakter Kode LaTeX (`\verb`)

Perintah \verb (_verbatim_) dipakai untuk menuliskan karakter khusus (seperti #, %, \, ~) tanpa perlu meng-_escape character_ (seperti `\#`, `\%`, `\textbackslash`, `\textasciitilde`). Namun, kekurangannya adalah tidak mendukung pemutusan baris (_no word-wrap_). Jika perintah yang Anda tulis terlalu panjang hingga melewati batas margin, teks tersebut akan terus memanjang ke samping keluar dari kertas.

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> Format <code>verb</code> <br>⸻⸻⸻⸻<br>
>
> ```tex
> \verb| ... |
> ```
> Simbol `|` digunakan sebagai _delimiter_. Jika _delimiter_ ini bentrok dengan kode Anda, Anda dapat menggantinya dengan karakter lain (kanan kiri harus sama).

**Contoh**

```tex
Untuk mengamankan \textit{server}, Anda bisa mengatur hak akses pada berkas konfigurasi 
kunci dengan perintah \verb|chmod 600 ~/.ssh/id_rsa|. Selain itu, periksa juga apakah 
layanan SSH sudah berjalan dengan memantau log pada berkas \verb|/var/log/auth.log|. 
Perhatikan bahwa perintah \verb|systemctl status ssh| harus memberikan hasil berupa 
\verb|active (running)| agar koneksi jarak jauh dapat dilakukan.
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/8eab6a80-f368-4b7a-b079-cd34f68e1bc0" />
</p>

## 1.3 Teks _Monospace_ yang Aman dengan Karakter Kode LaTeX dan Bisa Memutus Kata (`\lstinline`) ![listings](https://img.shields.io/badge/listings-package?style=flat-square&logo=hackthebox&logoColor=white&color=darkslatewhite)

Jika kurang suka dengan kelemahan perintah _inline verbatim_ di atas, Anda bisa menggunakan perintah `\lstinline` untuk menuliskan perintah _terminal_ atau baris kode yang sangat panjang. Teks yang sudah panjang mencapai margin kanan akan di-_wrap_/diputus supaya dokumen tetap terlihat rapi.

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> Format <code>\lstinline</code> dengan <i>Delimiter</i> <br>⸻⸻⸻⸻⸻⸻⸻⸻⸻⸻<br>
> 
> ```tex
> \lstinline| ... |
> ```
> Simbol `|` digunakan sebagai _delimiter_. Jika _delimiter_ ini bentrok dengan kode Anda, Anda dapat menggantinya dengan karakter lain (kanan kiri harus sama).

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> Format <code>\lstinline</code> Lain <br>⸻⸻⸻⸻⸻⸻⸻<br>
> 
> ```tex
> \lstinline{...}
> ```

**Contoh**

```tex
Dalam pengelolaan Docker, terkadang kita perlu membersihkan semua sumber daya yang 
tidak terpakai (seperti kontainer yang berhenti, jaringan yang tidak digunakan, dan 
cache pembuatan citra) dengan menjalankan perintah yang cukup panjang yaitu 
\lstinline|docker system prune --all --force --volumes|. Jika Anda ingin melihat 
penggunaan penyimpanan secara detail per kontainer, Anda bisa menggunakan perintah 
\lstinline|docker container ls --size --format "table {{.ID}}\t{{.Names}}\t{{.Size}}"|
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/ba927048-3986-4230-87ff-a5b31d3f73fb" />
</p>


## 1.4 Teks _Monospace_ Berbungkus Kotak Seperti _Markdown_ (`\inlinesnippet{}`)

!!! important "Penting"
    `\inlinesnippet` tidak mendukung _word-wrap_. Jadi, perhatikan panjang baris perintah yang Anda masukkan dengan hasil yang tampil di PDF kompilasi LaTeX supaya baris perintah tidak menembus margin kertas.

Istilah sistem dan baris perintah yang ditampilkan akan di-_highlight_ seolah-olah mirip _markdown_ `seperti teks ini`. Gunakan perintah `\inlinesnippet{}` untuk memakainya.

**Contoh**

```tex
Sistem operasi Linux berbasis/berturunan dari Debian umumnya menggunakan 
\inlinesnippet{apt} sebagai pengelola paket aplikasinya. Dalam \inlinesnippet{apt}, 
daftar repositori kumpulan aplikasi tersimpan di \inlinesnippet{/etc/apt/sources.list}. 
Rutinitas yang perlu dilakukan setelah beres menginstal sistem operasi ini adalah 
memperbarui daftar kesediaan aplikasi dengan menjalankan perintah 
\inlinesnippet{sudo apt update}, kemudian memperbarui semua aplikasi ke versi yang 
lebih baru dengan perintah \inlinesnippet{sudo apt upgrade}. Perhatikan bahwa di sini 
kita tidak lagi memakai \inlinesnippet{apt-get} karena perintah itu sudah ketinggalan zaman.
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/2711a7de-6b49-455a-b9e0-777a7032045f" />
</p>



<br><br>

# 2. Blok Kode

## 2.1 _Verbatim_

_Environment_ `verbatim` digunakan untuk menampilkan teks apa adanya dengan sederhana, menggunakan _font monospace_, dan tidak ada pemrosesan warna atau nomor baris.

!!! note "Catatan"
    _Environment_ `verbatim` tidak mendukung pemutusan baris/_word-wrap_. Perhatikan lagi kode yang ditulis agar jangan terlalu lebar sampai menembus margin.
    
    <picture>
    <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
    <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
    <img width="16" />
    </picture>
    Format <br>⸻⸻⸻<br>
    
    ```tex
    \begin{verbatim}
    ...
    \end{verbatim}
    ```
    `TAB` atau `SPACE` akan ikut terbaca sebagai bagian dari kode. Anda perlu menggeser kodenya ke paling kiri, bahkan jika _environment_ `verbatim` sedang ber-_indent_ jauh.
    ```tex
            % misalnya indent sampai segini
            \begin{verbatim}
    ...
            \end{verbatim}
    ```

**Contoh**

```tex
Lihatlah log/jejak perintah di bawah ini.

\begin{verbatim}
$ cd /var/www/html
$ sudo chown -R www-data:www-data .
$ sudo chmod -R 755 .
$ ls -lh
total 8.0K
-rw-r--r-- 1 www-data www-data 156 Jan 20 2026 index.php
-rw-r--r-- 1 www-data www-data  24 Jan 20 2026 info.php
\end{verbatim}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/a22c3dab-edfb-4bba-9f74-2d74c6885b32" />
</p>


## 2.2 _Listing_ ![listings](https://img.shields.io/badge/listings-package?style=flat-square&logo=hackthebox&logoColor=white&color=darkslatewhite)

_Listings_ bisa memiliki bingkai/_frame_, nomor baris, dan pewarnaan sintaks kode tergantung pengaturan yang diinginkan.

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> <i>Syntax</i> <br>⸻⸻⸻<br>
> 
> ```tex
> \begin{lstlisting}[PENGATURAN]
> ...
> \end{lstlisting}
> ```
> 1. Pengaturan _Listing_ opsional dengan apitan `[]`

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/0b2ba872-84a7-416d-9dd9-db36d25baf7f" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/5e32b29b-e657-4639-aa09-10eb66e67bdf" />
> <img width="16" />
> </picture>
> Pengaturan Bawaan di <i>Template</i> <br>⸻⸻⸻⸻⸻⸻⸻⸻<br>
>
> - Bingkai atas-bawah (`frame={top|bottom}`)
> - Margin kiri (`xleftmargin=24pt`)
> - Margin kanan (`xrightmargin=24pt`)
> - Bagian atas dan bawah berjarak (`aboveskip=\baselineskip`, `belowskip=.9\baselineskip`)
> - Teks keterangan di bawah (`captionpos=b`)

### 2.2.1 _Listing Tanpa Keterangan_

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> Format <br>⸻⸻⸻<br>
>
> ```tex
> \begin{lstlisting}
> ...
> \end{lstlisting}
> ```
> 
> `TAB` atau `SPACE` akan ikut terbaca sebagai bagian dari kode. Anda perlu menggeser kodenya ke paling kiri, bahkan jika _environment_ `lstlisting` sedang ber-_indent_ jauh.
> 
> ```tex
>         % misalnya indent segini
>         \begin{lstlisting}
> ...
>         \end{lstlisting}
> ```

**Contoh**

```tex
Lihatlah isi konfigurasi di bawah ini.

\begin{lstlisting}
# /etc/hostname
server-utama

# /etc/hosts
127.0.0.1   localhost
127.0.1.1   server-utama
192.168.1.10 database-server
\end{lstlisting}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/e7d8d122-3d0f-47a8-8057-12021b805010" />
</p>

### 2.2.2 _Listing yang Disertai Keterangan_

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> Format <br>⸻⸻⸻<br>
> 
> ```tex
> \begin{lstlisting}[caption={ISI_KETERANGAN}, label={KATA_TUNJUK}]
> ...
> \end{lstlisting}
> ```
> - Isilah `ISI_KETERANGAN` dengan keterangan kode.
> - Isilah `KATA_TUNJUK` dengan nama untuk direferensikan silang. Biasanya diawali dengan `code:` seperti `code:nama`
> 
> `TAB` atau `SPACE` akan ikut terbaca sebagai bagian dari kode. Anda perlu menggeser kodenya ke paling kiri, bahkan jika _environment_ `lstlisting` sedang ber-_indent_ jauh.
> ```tex
>         % misalnya indent segini
>         \begin{lstlisting}
> ...
>         \end{lstlisting}
> ```

**Contoh**

```tex
Lihatlah \autoref{code:port-firewall-terbuka}.

\begin{lstlisting}[caption={Daftar \textit{Port} yang Terbuka pada \textit{Firewall}}, label={code:port-firewall-terbuka}]
22/tcp      ALLOW    Anywhere
80/tcp      ALLOW    Anywhere
443/tcp     ALLOW    Anywhere
22/tcp (v6) ALLOW    Anywhere (v6)
\end{lstlisting}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/8a941c16-b2fd-4994-9e81-e239c5522728" />
</p>

### 2.2.3 _Listing yang Disertai Keterangan dan Sumber_

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> Format <br>⸻⸻⸻<br>
> 
> ```tex
> \begin{lstlisting}[caption={ISI_KETERANGAN}, label={KATA_TUNJUK}]
> ...
> \end{lstlisting}
> \lstsource{SUMBER}
> ```
> - Isilah `ISI_KETERANGAN` dengan keterangan kode.
> - Isilah `KATA_TUNJUK` dengan nama untuk direferensikan silang. Biasanya diawali dengan `code:` seperti `code:nama`
> - Isilah `SUMBER` dengan sumber perolehan kodenya.
> 
> `TAB` atau `SPACE` akan ikut terbaca sebagai bagian dari kode. Anda perlu menggeser kodenya ke paling kiri, bahkan jika _environment_ `lstlisting` sedang ber-_indent_ jauh.
> ```tex
>         % misalnya indent segini
>         \begin{lstlisting}
> ...
>         \end{lstlisting}
> ```

**Contoh**

```tex
Lihatlah \autoref{code:port-firewall-terbuka}.

\begin{lstlisting}[caption={Daftar \textit{Port} yang Terbuka pada \textit{Firewall}}, label={code:port-firewall-terbuka}]
info:    Showing logs for out.js
data:    Mon, 27 Aug 2012 00:32:51 GMT one
data:    Mon, 27 Aug 2012 00:32:53 GMT one
data:    Mon, 27 Aug 2012 00:32:54 GMT one
... 97 more lines
info:    Showing logs for out.js
data:    Mon, 27 Aug 2012 00:32:57 GMT two
data:    Mon, 27 Aug 2012 00:32:59 GMT two
data:    Mon, 27 Aug 2012 00:33:00 GMT two
...97 more lines
\end{lstlisting}
\lstsource{\url{https://gist.github.com/jlank/3484684}}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/8f8f492a-5a43-495e-a584-3b88b4ee733b" />
</p>

!!! important "Penting"
    Dalam aturan penulisan karya tulis ilmiah, sumber kode harus dimasukkan ke dalam daftar pustaka. Untuk memenuhi aturan ini, Anda dapat menuliskan situs/sumber penyedia kode di dalam daftar pustaka, kemudian referensikan silang di dalam `\lstsource` dengan perintah:
    
    - `\citeA` (apacite), `\citet` (natbib), atau `\textcite` (biblatex murni) untuk memunculkan `NAMA (TAHUN)`. Contoh: Fitriani (2024)
    - `\citeauthor` untuk memunculkan `NAMA` saja. Contoh: Fitriani
    - `\citeNP` (apacite), `\citealp` (natbib), atau `\nptextcite` (biblatex murni) untuk memunculkan `NAMA, TAHUN`. Contoh: Fitriani, 2024
    
    **Contoh di `reference.bib`: Sumber Kode dari GitHub Gist**
    ```tex
    @online{jlank-2012:sample-log-output,
        author = {John Lancaster},
        year = 2012,
        month = aug,
        day = 27,
        title = {Sample log output},
        publisher = {GitHub Gist},
        url = {https://gist.github.com/jlank/3484684}
    }
    ```
    
    **Contoh di Isian Dokumen**
    ```tex
    Lihatlah \autoref{code:port-firewall-terbuka}.
    
    \begin{lstlisting}[caption={Daftar \textit{Port} yang Terbuka pada \textit{Firewall}}, label={code:port-firewall-terbuka}]
    info:    Showing logs for out.js
    data:    Mon, 27 Aug 2012 00:32:51 GMT one
    data:    Mon, 27 Aug 2012 00:32:53 GMT one
    data:    Mon, 27 Aug 2012 00:32:54 GMT one
    ... 97 more lines
    info:    Showing logs for out.js
    data:    Mon, 27 Aug 2012 00:32:57 GMT two
    data:    Mon, 27 Aug 2012 00:32:59 GMT two
    data:    Mon, 27 Aug 2012 00:33:00 GMT two
    ...97 more lines
    \end{lstlisting}
    \lstsource{\citeNP{jlank-2012:sample-log-output}} %<-- referensi silang sumber
    ```
    
    <p align="center">
    <img width="70%" src="https://github.com/user-attachments/assets/2f511b1f-29fa-44d8-9ff9-a166381dd238" />
    </p>


## 2.3 _Listing_ Berintegrasi _Tcolorbox_ ![listings](https://img.shields.io/badge/listings-package?style=flat-square&logo=hackthebox&logoColor=white&color=darkslatewhite) ![tcolorbox](https://img.shields.io/badge/tcolorbox-package?style=flat-square&logo=hackthebox&logoColor=white&color=dodgerblue)

_Listing_ dapat dipakaikan di dalam _Tcolorbox_ untuk mendekorasi blok kode dengan lebih bebas lagi. Gunakan blok kode seperti ini untuk menampilkan blok kode yang dikelilingi kotak dan _background_ berwarna samar.

!!! note "Catatan"
    Jika ingin digunakan dalam karya tulis ilmiah, diskusikan terlebih dulu dengan pembimbing Anda, lalu perlihatkan contoh hasil _Listing_ berintegrasi _Tcolorbox_ di bawah ini agar Anda tahu apakah sisipan blok kode seperti ini dibolehkan.

### 2.3.1 _Tanpa Keterangan_

Gunakan _environment_ `lstcode`.

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> Format <br>⸻⸻⸻<br>
>
> ```tex
> \begin{lstcode}
> ...
> \end{lstcode}
> ```
> 
> `TAB` atau `SPACE` akan ikut terbaca sebagai bagian dari kode. Anda perlu menggeser kodenya ke paling kiri, bahkan jika _environment_ `lstcode` sedang ber-_indent_ jauh.
> 
> ```tex
>         % misalnya indent segini
>         \begin{lstcode}
> ...
>         \end{lstcode}
> ```

**Contoh**

```tex
Lihatlah isi konfigurasi di bawah ini.

\begin{lstcode}
# /etc/hostname
server-utama

# /etc/hosts
127.0.0.1   localhost
127.0.1.1   server-utama
192.168.1.10 database-server
\end{lstcode}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/d001420c-2875-473e-bc45-e0560bc93a26" />
</p>

### 2.3.2 _Disertai Keterangan_

Gunakan _environment_ `lstcodecap`. Sintaks dasar yang disediakan pada _template_ ini dapat dilihat di bawah ini.

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> <i>Syntax</i> Khusus <br>⸻⸻⸻⸻<br>
> 
> ```tex
> \begin{lstcodecap}[PENGATURAN_LISTING]{ISI_KETERANGAN}[PENGATURAN_TCOLORBOX]
> ...
> \end{lstcodecap}
> ```
> 1. Pengaturan _Listing_ opsional dengan apitan `[]`
> 2. Isi keterangan (wajib ada) dengan apitan `{}`
> 3. Pengaturan _Tcolorbox_ opsional dengan apitan `[]`

Anda dapat memakai format yang minimalis seperti ini hanya untuk mengisi kode, keterangan, dan nama rujukan referensi silang.

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> Format <br>⸻⸻⸻<br>
> 
> ```tex
> \begin{lstcodecap}{ISI_KETERANGAN}[label=KATA_TUNJUK]
> ...
> \end{lstcodecap}
> ```
> - Isilah `ISI_KETERANGAN` dengan keterangan kode.
> - Isilah `KATA_TUNJUK` dengan nama untuk direferensikan silang. Biasanya diawali dengan `code:` seperti `code:nama`. 
> - Pengisian label ditempatkan di posisi ketiga (pengaturan _Tcolorbox_ opsional) karena hanya bisa ditangani _Tcolorbox_.
> 
> `TAB` atau `SPACE` akan ikut terbaca sebagai bagian dari kode. Anda perlu menggeser kodenya ke paling kiri, bahkan jika _environment_ `lstlisting` sedang ber-_indent_ jauh.
> ```tex
>         % misalnya indent segini
>         \begin{lstcodecap}
> ...
>         \end{lstcodecap}
> ```

**Contoh**

```tex
Lihatlah \autoref{code:port-firewall-terbuka}.

\begin{lstcodecap}{Daftar \textit{Port} yang Terbuka pada \textit{Firewall}}[label=code:port-firewall-terbuka]
22/tcp      ALLOW    Anywhere
80/tcp      ALLOW    Anywhere
443/tcp     ALLOW    Anywhere
22/tcp (v6) ALLOW    Anywhere (v6)
\end{lstcodecap}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/1c6d9cb9-a4b3-46e2-b66f-fda8ae2deb7d" />
</p>



<br><br>

# 3. Pendekorasian Kode Program

## 3.1 Kode Berwarna dengan Penyorotan Sintaks Sesuai Bahasa Program

Tambahkan pengaturan `language` di dalam bagian bertanda siku `[]` seperti format ini.

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> Format <br>⸻⸻⸻<br>
> 
> ```tex
> \begin{lstlisting}[language={BAHASA_PROGRAM}]
> ...
> \end{lstlisting}
> ```
>
> `BAHASA_PROGRAM` diisi dengan nama bahasa pemrograman. 

- Ada nama bahasa program yang bisa ditulis langsung. Misalnya ingin memakai penyorotan sintaks bahasa HTML, maka dapat ditulis `[language={HTML}]` di pengaturan _Listing_.
- Ada nama bahasa program yang perlu ditulis `[DIALEK]NAMA`. Misalnya ingin memakai penyorotan sintaks bahasa LaTeX dan memakai dialek TeX, maka dapat ditulis `[language={[TeX]LaTeX]}` di pengaturan _Listing_.

Bahasa pemrograman (dan dialeknya) yang didukung dan yang ditambahkan _template_ ini dapat dilihat pada tabel di bawah ini.

<details>
<summary>Tabel bahasa pemrograman yang tersedia dalam bawaan <code>lstlisting</code></summary>
<div align="center">

| Dialek | Bahasa Program |
| -----: | :------------- |
| R/2 4.3, R/2 5.0, R/3 3.1, R/3 4.6C, **R/3 6.10** | ABAP |
| - | ACM |
| - | ACMscript |
| - | ACSL |
| **2005**, 83, 95 | Ada |
| 60, **68** | Algol |
| - | Ant |
| Motorola68k, riscv, x86masm | Assembler |
| **gnu**, POSIX | Awk |
| - | bash |
| **Visual** | Basic |
| **ANSI**, Handel, Objective, Sharp | C |
| 11, ANSI, GNU, **ISO**, Visual | C++ |
| **light**, Objective | Caml |
| - | CIL |
| - | Clean |
| - | CMake |
| 1974, **1985**, ibm | Cobol |
| - | Comal 80 |
| **WinXP** | command.com |
| - | Comsol |
| - | csh |
| - | Delphi |
| - | Eiffel |
| - | Elan |
| - | elisp |
| - | erlang |
| - | Euphoria |
| 03, 08, 18, 77, 90, **95** | Fortran |
| - | GAP |
| - | GCL |
| - | Gnuplot |
| - | Go |
| - | hansl |
| - | Haskell |
| - | HTML |
| empty, **CORBA** | IDL |
| - | Inform |
| empty, **AspectJ** | Java |
| - | JVMIS |
| - | ksh |
| - | Lingo |
| empty, **Auto** | Lisp |
| - | LLVM |
| - | Logo |
| 5.0, 5.1, 5.2, **5.3** | Lua |
| empty, **gnu** | make |
| 1.0, **11.0**, 3.0, 5.2 | Mathematica |
| empty, 5.1 | Matlab |
| - | Mercury |
| - | MetaPost |
| - | Miranda |
| - | Mizar |
| - | ML |
| - | Modula-2 |
| - | MuPAD |
| - | NASTRAN |
| - | Oberon-2 |
| **decorative**, **OMG** | OCL |
| - | Octave |
| - | OORexx |
| - | Oz |
| Borland6, **Standard**, XSC | Pascal |
| - | Perl |
| - | PHP |
| - | PL/I |
| - | PostScript |
| - | Plasm |
| - | Prolog |
| - | POV |
| - | PSTricks |
| - | Promela |
| - | R |
| **2**, 3 | Python |
| empty, **VM/XA** | Rexx |
| - | Reduce |
| - | Ruby |
| - | RSL |
| - | SAS |
| empty, PLUS | S |
| - | Scilab |
| empty, 3.0 | Scala |
| - | SHELXL |
| - | sh |
| - | SPARQL |
| **67**, CII, DEC, IBM | Simula |
| - | Swift |
| - | SQL |
| empty, **tk** | tcl |
| AllLaTeX, common, LaTeX, **plain**, primitive | TeX |
| - | Verilog |
| - | VBScript |
| **97** | VRML |
| empty, **AMS** | VHDL |
| - | XSLT |
| - | XML |

_Sumber: Dokumentasi The Listings Package v1.11 bagian 2.4_

</div>
</details>

<details>
<summary>Tabel bahasa program tambahan <code>lstlisting</code> yang ditambahkan <i>template</i> ini</summary>

| Bahasa Program Tambahan | Penulis |
| ----------------------- | ------- |
| JavaScript              | [ghammock](https://github.com/ghammock/LaTeX_Listings_JavaScript_ES6) |
| Rust                    | [denki](https://github.com/denki/listings-rust) |

</details>

**Contoh: Bahasa Python**

```tex
Lihatlah kode di bawah ini.

\begin{lstlisting}[language=Python]
import pandas as pd

def hitung_rata_rata(file_csv):
    df = pd.read_csv(file_csv)
    rata_rata = df['nilai'].mean()
    if rata_rata > 75:
        return f"Lulus dengan nilai {rata_rata}"
    else:
        return "Remedial"

print(hitung_rata_rata('data_mahasiswa.csv'))
\end{lstlisting}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/20e20601-7041-406d-9eb7-95d7c0ad7044" />
</p>


## 3.2 Memunculkan & Mengatur Tampilan Nomor Baris

!!! note "Catatan"
    1. Pilih salah satu cara untuk memunculkan nomor baris `lstlisting` antara: 
       
       - Memakai pengaturan _style_ bernomor yang disediakan _template_, atau
       - Memakai pengaturan `numbers=left` bawaan _Listing_
    
       Jangan menggunakan dua-duanya.
    
    2. Jangan menggunakan pengaturan `numbers=left` untuk _environment_ `lstcode` atau `lstcodecap`

### 3.2.1 _Memunculkan Nomor Baris dengan Pengaturan Style Bernomor yang Disediakan Template (Disarankan)_

#### _Listing_

Tambahkan pengaturan `style=numbered` di dalam bagian bertanda siku `[]` pada _environment_ `lstlisting` seperti format ini.

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> Format <br>⸻⸻⸻<br>
> 
> ```tex
> \begin{lstlisting}[style=numbered]
> ...
> \end{lstlisting}
> ```

**Contoh**

```tex
Lihatlah kode di bawah ini.

\begin{lstlisting}[style=numbered]
import pandas as pd

def hitung_rata_rata(file_csv):
    df = pd.read_csv(file_csv)
    rata_rata = df['nilai'].mean()
    if rata_rata > 75:
        return f"Lulus dengan nilai {rata_rata}"
    else:
        return "Remedial"

print(hitung_rata_rata('data_mahasiswa.csv'))
\end{lstlisting}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/9788ff14-30c8-4f9c-a47b-a9d1fb18bf63" />
</p>

!!! tip "Tips"
    Tip ini hanya berlaku jika Anda mau sepenuhnya menggunakan _Listing_ `lstlisting`
    
    Apabila Anda tertarik untuk menerapkan pengaturan ini ke semua blok kode, buat `\lstset` (jika belum ada), kemudian tambahkan ini di dalam `\lstset` pada _file_ `main.tex`
    
    ```tex
    \lstset{
        % pengaturan lainnya...,
        style=numbered
    }
    ``` 
    
    1. Buka _file_ `main.tex` Anda
    2. _Scroll_ sampai menemui tanda komentar kode "Konfigurasi Sendiri" (sebelum `begin{document}`)
    3. Salin kode di atas ini, atau salin `style=numbered` saja jika sudah ada `\lstset`
    4. _Paste_/tempatkan di situ

#### _Listing_ Berintegrasi _Tcolorbox_

Tambahkan pengaturan `style=lstcodenumbered` di dalam bagian bertanda siku `[]` pada _environment_ `lstcode` atau `lstcodecap` seperti format ini.

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> Format di <code>lstcode</code> <br>⸻⸻⸻⸻⸻<br>
> 
> ```tex
> \begin{lstcode}[style=numbered]
> ...
> \end{lstcode}
> ```

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> Format di <code>lstcodecap</code> <br>⸻⸻⸻⸻⸻⸻<br>
> 
> ```tex
> \begin{lstcodecap}[style=numbered]{ISI_KETERANGAN}[label=KATA_TUNJUK]
> ...
> \end{lstcodecap}
> ```
> - Isilah `ISI_KETERANGAN` dengan keterangan kode.
> - Isilah `KATA_TUNJUK` dengan nama untuk direferensikan silang. Biasanya diawali dengan `code:` seperti `code:nama`. 

**Contoh**

```tex
Lihatlah kode di bawah ini.

\begin{lstcode}[style=lstcodenumbered]
import pandas as pd

def hitung_rata_rata(file_csv):
df = pd.read_csv(file_csv)
rata_rata = df['nilai'].mean()
if rata_rata > 75:
return f"Lulus dengan nilai {rata_rata}"
else:
return "Remedial"

print(hitung_rata_rata('data_mahasiswa.csv'))
\end{lstcode}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/de18194d-b7a1-4bfa-85f9-5b3d53955ae1" />
</p>

!!! tip "Tips"
    Tip ini hanya berlaku jika Anda mau sepenuhnya menggunakan _Listing_ berintegrasi _Tcolorbox_ (`lstcode` atau `lstcodecap`)
    
    Apabila Anda tertarik untuk menerapkan pengaturan ini ke semua blok kode, buat `\lstset` (jika belum ada), kemudian tambahkan ini di dalam `\lstset` pada _file_ `main.tex`
    
    ```tex
    \lstset{
        % pengaturan lainnya...,
        style=lstcodenumbered
    }
    ``` 
    
    1. Buka _file_ `main.tex` Anda
    2. _Scroll_ sampai menemui tanda komentar kode "Konfigurasi Sendiri" (sebelum `begin{document}`)
    3. Salin kode di atas ini, atau salin `style=lstcodenumbered` saja jika sudah ada `\lstset`
    4. _Paste_/tempatkan di situ

### 3.2.2 _Memunculkan Nomor Baris dengan Pengaturan Bawaan Listing_

Gunakan pengaturan `numbers=left` pada _environment_ `lstlisting` seperti format ini.

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/6e1ebaf8-2b21-43d4-8c7c-361563f31e8e" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/f7fb2e1f-3cd0-45bf-a1f5-e32392e404f7" />
> <img width="16" />
> </picture>
> Format <br>⸻⸻⸻<br>
> 
> ```tex
> \begin{lstlisting}[numbers=left]
> ...
> \end{lstlisting}
> ```

**Contoh**

```tex
Lihatlah kode di bawah ini.

\begin{lstlisting}[numbers=left]
import pandas as pd

def hitung_rata_rata(file_csv):
    df = pd.read_csv(file_csv)
    rata_rata = df['nilai'].mean()
    if rata_rata > 75:
        return f"Lulus dengan nilai {rata_rata}"
    else:
        return "Remedial"

print(hitung_rata_rata('data_mahasiswa.csv'))
\end{lstlisting}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/dd279901-70d9-44b3-be61-d75306b89b40" />
</p>

!!! tip "Tips"
    Tip ini hanya berlaku jika Anda mau sepenuhnya menggunakan _Listing_ `lstlisting`
    
    Apabila Anda tertarik untuk menerapkan pengaturan ini ke semua blok kode, buat `\lstset` (jika belum ada), kemudian tambahkan ini di dalam `\lstset` pada _file_ `main.tex`
    
    ```tex
    \lstset{
        % pengaturan lainnya...,
        numbers=left
    }
    ``` 
    
    1. Buka _file_ `main.tex` Anda
    2. _Scroll_ sampai menemui tanda komentar kode "Konfigurasi Sendiri" (sebelum `begin{document}`)
    3. Salin kode di atas ini, atau salin `numbers=left` saja jika sudah ada `\lstset`
    4. _Paste_/tempatkan di situ

### 3.2.3 _Mengatur Ukuran, Jenis Huruf, dan Warna Nomor Baris_

Tampilan nomor baris diatur menggunakan pengaturan `numberstyle` dalam apitan kurung siku `[]`, yang bisa sekalian mengubah ukuran, jenis huruf, dan warna.

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/0b2ba872-84a7-416d-9dd9-db36d25baf7f" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/5e32b29b-e657-4639-aa09-10eb66e67bdf" />
> <img width="16" />
> </picture>
> Pengaturan Bawaan di <i>Template</i> <br>⸻⸻⸻⸻⸻⸻⸻⸻<br>
> 
> - Ukuran huruf `\footnotesize`
> - Jenis huruf mengikuti bawaan _Listing_ (Roman)
> - Warna abu-abu (`gray`)
>
> Ditulis sebaris sebagai pengaturan `numberstyle=\footnotesize\color{gray}`

Ukuran huruf yang wajar digunakan di antaranya:

- \normalsize (bawaan untuk _Listing_)
- \footnotesize (bawaan _template_ untuk _Listing_ berintegrasi _Tcolorbox_)
- \scriptsize

Jenis huruf dalam LaTeX yang bisa digunakan di antaranya:

- \rmfamily untuk huruf utama/roman
- \sffamily untuk huruf _sans-serif_
- \ttfamily untuk huruf _monospace_

Pemformatan huruf yang wajar sesekali digunakan di antaranya:

- `\bfseries` untuk teks tebal
- `\itshape` untuk teks _italic_

<details>
<summary><b>Contoh Nomor Baris Memakai Ukuran Otomatis, Huruf <i>Monospace</i>, dan Warna Tetap Abu-Abu</b></summary>

_Listing_

```tex
\begin{lstlisting}[style=numbered, numberstyle=\ttfamily\color{gray}] %<---
import pandas as pd

def hitung_rata_rata(file_csv):
df = pd.read_csv(file_csv)
rata_rata = df['nilai'].mean()
if rata_rata > 75:
return f"Lulus dengan nilai {rata_rata}"
else:
return "Remedial"

print(hitung_rata_rata('data_mahasiswa.csv'))
\end{lstlisting}
```

_Listing_ Berintegrasi _Tcolorbox_

```tex
\begin{lstcode}[style=lstcodenumbered, numberstyle=\ttfamily\color{gray}] %<---
import pandas as pd

def hitung_rata_rata(file_csv):
df = pd.read_csv(file_csv)
rata_rata = df['nilai'].mean()
if rata_rata > 75:
return f"Lulus dengan nilai {rata_rata}"
else:
return "Remedial"

print(hitung_rata_rata('data_mahasiswa.csv'))
\end{lstcode}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/51d5a7e8-ec26-4388-821a-dedccd92902d" />
</p>

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/44b1542b-034f-4bcf-97da-fcc36a3abcf4" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/eff1c47d-c3bf-401d-bbba-2981a2bbdbb0" />
> <img width="16" />
> </picture>
> Tip <br>⸻⸻<br>
>
> Apabila Anda tertarik untuk menerapkan pengaturan ini ke semua blok kode, buat `\lstset` (jika belum ada), kemudian tambahkan ini di dalam `\lstset` pada _file_ `main.tex`
> 
> ```tex
> \lstset{
>     % pengaturan lainnya...,
>     numberstyle=\ttfamily\color{gray}
> }
> ``` 
>
> 1. Buka _file_ `main.tex` Anda
> 2. _Scroll_ sampai menemui tanda komentar kode "Konfigurasi Sendiri" (sebelum `begin{document}`)
> 3. Salin kode di atas ini, atau salin `numberstyle=\ttfamily\color{gray}` saja jika sudah ada `\lstset`
> 4. _Paste_/tempatkan di situ

</details>


## 3.3 Bingkai/_Frame Listing_

### 3.3.1 _Jenis Bingkai/Frame Listing_

Jenis bingkai/_frame Listing_ (`lstlisting`) diatur menggunakan pengaturan `frame` di dalam kurung siku `[]` dengan pilihan berikut:

| Pilihan `frame` | Keterangan |
|-----------------|------------|
| `frame=none` | Tidak ada bingkai/_frame_ (bawaan di _Listing_ murni) |
| `frame=single` | Bingkai/_frame_ di semua sisi |
| `frame=shadowbox` | Bingkai/_frame_ di semua sisi dan ada bayangannya |
| `frame=lines` | Bingkai/frame di atas dan bawah saja (bawaan _template_ ini) |

Jika lebih suka memakai garis polos, sisi yang mau diberi garis bingkai/_frame listing_ dapat diatur menggunakan pilihan kombinasi `tbrl` atau `TBRL` sebagai berikut:

| Pilihan `frame` Kustom | Keterangan |
|------------------------|------------|
| `t` | Garis atas |
| `b` | Garis bawah |
| `l` | Garis kiri |
| `r` | Garis kanan |
| `T` | Garis _double_ atas |
| `B` | Garis _double_ bawah |
| `L` | Garis _double_ kiri |
| `R` | Garis _double_ kanan |

> Misalnya ingin memakai garis bingkai/_frame_ di atas, kiri, dan bawah, maka bisa gunakan `frame=tlb`.

<details>
<summary><b>Contoh <i>Listing</i> Tanpa Bingkai</b></summary>

```tex
\begin{lstlisting}[frame=none]
import pandas as pd

def hitung_rata_rata(file_csv):
df = pd.read_csv(file_csv)
rata_rata = df['nilai'].mean()
if rata_rata > 75:
return f"Lulus dengan nilai {rata_rata}"
else:
return "Remedial"

print(hitung_rata_rata('data_mahasiswa.csv'))
\end{lstlisting}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/26f7b460-eb0f-4fad-a073-ecbf82cfc86a" />
</p>
</details>

<details>
<summary><b>Contoh <i>Listing</i> Berbingkai Garis Kotak</b></summary>

```tex
\begin{lstlisting}[frame=single] %<-- atau boleh saja frame=tblr
import pandas as pd

def hitung_rata_rata(file_csv):
df = pd.read_csv(file_csv)
rata_rata = df['nilai'].mean()
if rata_rata > 75:
return f"Lulus dengan nilai {rata_rata}"
else:
return "Remedial"

print(hitung_rata_rata('data_mahasiswa.csv'))
\end{lstlisting}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/f35f41d6-d02c-454e-a8b8-a3b94a1c8844" />
</p>
</details>

<details>
<summary><b>Contoh <i>Listing</i> Berbingkai Garis Kotak dan Berbayang</b></summary>

```tex
\begin{lstlisting}[frame=shadowbox]
import pandas as pd

def hitung_rata_rata(file_csv):
df = pd.read_csv(file_csv)
rata_rata = df['nilai'].mean()
if rata_rata > 75:
return f"Lulus dengan nilai {rata_rata}"
else:
return "Remedial"

print(hitung_rata_rata('data_mahasiswa.csv'))
\end{lstlisting}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/7d221de7-dfa5-4fd3-8dcd-11999f09458f" />
</p>

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/44b1542b-034f-4bcf-97da-fcc36a3abcf4" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/eff1c47d-c3bf-401d-bbba-2981a2bbdbb0" />
> <img width="16" />
> </picture>
> Tip <br>⸻⸻<br>
>
> Apabila Anda tertarik untuk menerapkan pengaturan ini ke semua blok kode, buat `\lstset` (jika belum ada), kemudian tambahkan ini di dalam `\lstset` pada _file_ `main.tex`
> 
> ```tex
> \lstset{
>     % pengaturan lainnya...,
>     frame=none
> }
> ``` 
>
> 1. Buka _file_ `main.tex` Anda
> 2. _Scroll_ sampai menemui tanda komentar kode "Konfigurasi Sendiri" (sebelum `begin{document}`)
> 3. Salin kode di atas ini, atau salin `frame=none` saja jika sudah ada `\lstset`
> 4. _Paste_/tempatkan di situ

</details>

<details>
<summary><b>Contoh <i>Listing</i> Berbingkai Garis Atas dan Bawah</b></summary>

```tex
\begin{lstlisting}[frame=lines] %<-- atau boleh saja frame=tb
import pandas as pd

def hitung_rata_rata(file_csv):
df = pd.read_csv(file_csv)
rata_rata = df['nilai'].mean()
if rata_rata > 75:
return f"Lulus dengan nilai {rata_rata}"
else:
return "Remedial"

print(hitung_rata_rata('data_mahasiswa.csv'))
\end{lstlisting}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/eefa30b0-2f3a-476b-b8f1-09c1320c381c" />
</p>
</details>

### 3.3.2 _Ketebalan Garis Bingkai/Frame Listing_

Gunakan pengaturan `framerule=UKURAN` dalam kurung siku `[]` di _Listing_ untuk mengubah ketebalan garisnya. Gantilah `UKURAN` dengan ukuran ketebalan yang Anda mau, biasanya dengan satuan _point_ (pt).

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/0b2ba872-84a7-416d-9dd9-db36d25baf7f" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/5e32b29b-e657-4639-aa09-10eb66e67bdf" />
> <img width="16" />
> </picture>
> Pengaturan Bawaan di <i>Listing</i> <br>⸻⸻⸻⸻⸻⸻⸻⸻<br>
>
> Ketebalan garis bingkai bawaan 0,4 _point_ (`framerule=0.4pt`)

<details>
<summary><b>Contoh Bingkai Garis Atas-Bawah (<code>lines</code>) dan Ketebalan 1 <i>point</i></b></summary>

```tex
\begin{lstlisting}[frame=lines, framerule=1pt] %<-- frame=lines sebetulnya sudah dipilih otomatis oleh template
import pandas as pd

def hitung_rata_rata(file_csv):
df = pd.read_csv(file_csv)
rata_rata = df['nilai'].mean()
if rata_rata > 75:
return f"Lulus dengan nilai {rata_rata}"
else:
return "Remedial"

print(hitung_rata_rata('data_mahasiswa.csv'))
\end{lstlisting}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/4e9da8ab-be6d-4834-81f0-e56b3397e0e7" />
</p>

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/44b1542b-034f-4bcf-97da-fcc36a3abcf4" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/eff1c47d-c3bf-401d-bbba-2981a2bbdbb0" />
> <img width="16" />
> </picture>
> Tip <br>⸻⸻<br>
>
> Apabila Anda tertarik untuk menerapkan pengaturan ini ke semua blok kode, buat `\lstset` (jika belum ada), kemudian tambahkan ini di dalam `\lstset` pada _file_ `main.tex`
> 
> ```tex
> \lstset{
>     % pengaturan lainnya...,
>     framerule=1pt
> }
> ``` 
>
> 1. Buka _file_ `main.tex` Anda
> 2. _Scroll_ sampai menemui tanda komentar kode "Konfigurasi Sendiri" (sebelum `begin{document}`)
> 3. Salin kode di atas ini, atau salin `framerule=1pt` saja jika sudah ada `\lstset`
> 4. _Paste_/tempatkan di situ

</details>

<details>
<summary><b>Contoh Bingkai Garis Atas-Bawah (<code>lines</code>) dan Ketebalan 5 <i>point</i></b></summary>

```tex
\begin{lstlisting}[frame=lines, framerule=5pt] %<-- frame=lines sebetulnya sudah dipilih otomatis oleh template
import pandas as pd

def hitung_rata_rata(file_csv):
df = pd.read_csv(file_csv)
rata_rata = df['nilai'].mean()
if rata_rata > 75:
return f"Lulus dengan nilai {rata_rata}"
else:
return "Remedial"

print(hitung_rata_rata('data_mahasiswa.csv'))
\end{lstlisting}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/49f872b6-f2c4-4ea4-ae1a-83364988b4d4" />
</p>

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/44b1542b-034f-4bcf-97da-fcc36a3abcf4" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/eff1c47d-c3bf-401d-bbba-2981a2bbdbb0" />
> <img width="16" />
> </picture>
> Tip <br>⸻⸻<br>
>
> Apabila Anda tertarik untuk menerapkan pengaturan ini ke semua blok kode, buat `\lstset` (jika belum ada), kemudian tambahkan ini di dalam `\lstset` pada _file_ `main.tex`
> 
> ```tex
> \lstset{
>     % pengaturan lainnya...,
>     framerule=5pt
> }
> ``` 
>
> 1. Buka _file_ `main.tex` Anda
> 2. _Scroll_ sampai menemui tanda komentar kode "Konfigurasi Sendiri" (sebelum `begin{document}`)
> 3. Salin kode di atas ini, atau salin `framerule=5pt` saja jika sudah ada `\lstset`
> 4. _Paste_/tempatkan di situ

</details>

### 3.3.3 _Warna Garis Bingkai/Frame Listing_

Warna garis bingkai _Listing_ dapat diatur menggunakan pengaturan `rulecolor={\color{WARNA}}` dalam apitan kurung siku `[]`. Gantilah `WARNA` dengan  nama warna sesuai penamaan [19 warna dasar _X Color_](https://github.com/yoelwep13578/Latex-Template-UnivTerbuka/wiki/Warna%E2%80%90Warna-di-LaTeX#19-warna-dasar-x-color) atau [_Ninecolors_](https://github.com/yoelwep13578/Latex-Template-UnivTerbuka/wiki/Warna%E2%80%90Warna-di-LaTeX#sembilan-warna).

<details>
<summary>Ringkasan 19 Warna Dasar <code>xcolor</code></summary>

| Warna | Nama | Hex | RGB |
|--|--|--|--|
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

Kepekatan warna dapat diatur dengan menulis `WARNA!ANGKA` (0 sampai 100). Misalnya ingin memakai warna merah yang sedikit, maka bisa dicoba dengan `red!20` (merah 20%).

</details>

!!! note "Catatan"
    Pemilihan warna untuk membuat karya tulis ilmiah sebaiknya dibatasi dan jangan terlalu nge-jreng atau mencolok. Bila tidak yakin, pilih saja rentang warna dari hitam (`black`) sampai abu-abu yang sangat samar (`black!1` atau `gray!2`).

<details>
<summary><b>Contoh <i>Listing</i> Berbingkai Garis Atas dan Bawah, Warna Merah, Kepekatan 20%</b></summary>

```tex
\begin{lstlisting}[frame=lines, rulecolor={\color{red!20}}] %<-- frame=lines sebenarnya otomatis di template ini
import pandas as pd

def hitung_rata_rata(file_csv):
df = pd.read_csv(file_csv)
rata_rata = df['nilai'].mean()
if rata_rata > 75:
return f"Lulus dengan nilai {rata_rata}"
else:
return "Remedial"

print(hitung_rata_rata('data_mahasiswa.csv'))
\end{lstlisting}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/f750a47d-5fa0-476b-8093-05be126c5662" />
</p>

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/44b1542b-034f-4bcf-97da-fcc36a3abcf4" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/eff1c47d-c3bf-401d-bbba-2981a2bbdbb0" />
> <img width="16" />
> </picture>
> Tip <br>⸻⸻<br>
>
> Apabila Anda tertarik untuk menerapkan pengaturan ini ke semua blok kode, buat `\lstset` (jika belum ada), kemudian tambahkan ini di dalam `\lstset` pada _file_ `main.tex`
> 
> ```tex
> \lstset{
>     % pengaturan lainnya...,
>     rulecolor={\color{red!20}}
> }
> ``` 
>
> 1. Buka _file_ `main.tex` Anda
> 2. _Scroll_ sampai menemui tanda komentar kode "Konfigurasi Sendiri" (sebelum `begin{document}`)
> 3. Salin kode di atas ini, atau salin `rulecolor={\color{red!20}}` saja jika sudah ada `\lstset`
> 4. _Paste_/tempatkan di situ

</details>


## 3.4 Latar Belakang/_Background Listing_

Gunakan pengaturan `backgroundcolor=\color{WARNA}` dalam apitan kurung siku `[]` untuk mengubah warna _background Listing_. Gantilah `WARNA` dengan nama warna seperti [19 Warna Dasar X Color](https://github.com/yoelwep13578/Latex-Template-UnivTerbuka/wiki/Warna%E2%80%90Warna-di-LaTeX#19-warna-dasar-x-color) atau [_Ninecolors_](https://github.com/yoelwep13578/Latex-Template-UnivTerbuka/wiki/Warna%E2%80%90Warna-di-LaTeX#sembilan-warna).

<details>
<summary><b>Contoh <i>Listing</i> dengan Warna <i>Background</i> Abu-Abu <i>Template</i></b></summary>

Misalnya ingin diseragamkan dengan warna abu-abu khusus _background_ (`graybg`) yang disediakan _template_ ini.

```tex
\begin{lstlisting}[backgroundcolor=\color{graybg}]
import pandas as pd

def hitung_rata_rata(file_csv):
df = pd.read_csv(file_csv)
rata_rata = df['nilai'].mean()
if rata_rata > 75:
return f"Lulus dengan nilai {rata_rata}"
else:
return "Remedial"

print(hitung_rata_rata('data_mahasiswa.csv'))
\end{lstlisting}
```

<p align="center">
<img width="70%" src="https://github.com/user-attachments/assets/e07a3408-fe48-431e-9622-ab48e3ea9ace" />
</p>

> <picture>
> <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/44b1542b-034f-4bcf-97da-fcc36a3abcf4" />
> <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/eff1c47d-c3bf-401d-bbba-2981a2bbdbb0" />
> <img width="16" />
> </picture>
> Tip <br>⸻⸻<br>
>
> Tip ini hanya berlaku jika Anda sepenuhnya menggunakan _Listing_ `lstlisting`.
>
> Apabila Anda tertarik untuk menerapkan pengaturan ini ke semua blok kode, buat `\lstset` (jika belum ada), kemudian tambahkan ini di dalam `\lstset` pada _file_ `main.tex`
> 
> ```tex
> \lstset{
>     % pengaturan lainnya...,
>     backgroundcolor=\color{graybg}
> }
> ``` 
>
> 1. Buka _file_ `main.tex` Anda
> 2. _Scroll_ sampai menemui tanda komentar kode "Konfigurasi Sendiri" (sebelum `begin{document}`)
> 3. Salin kode di atas ini, atau salin `backgroundcolor=\color{graybg}` saja jika sudah ada `\lstset`
> 4. _Paste_/tempatkan di situ

</details>