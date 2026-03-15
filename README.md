# Proyek Akhir: Menyelesaikan Permasalahan Human Resource

## Business Understanding

Perusahaan Jaya Jaya Maju merupakan perusahaan multinasional yang telah berdiri sejak tahun 2000 dan memiliki lebih dari 1000 karyawan yang tersebar di berbagai wilayah. Seiring dengan perkembangan perusahaan, departemen Human Resources (HR) menghadapi tantangan dalam mengelola karyawan, khususnya terkait tingginya tingkat attrition atau keluarnya karyawan dari perusahaan.

Attrition yang tinggi dapat berdampak pada stabilitas operasional perusahaan, meningkatkan biaya rekrutmen dan pelatihan karyawan baru, serta berpotensi menurunkan produktivitas tim. Oleh karena itu, perusahaan ingin memahami faktor-faktor yang mempengaruhi attrition agar dapat mengambil langkah strategis untuk meningkatkan retensi karyawan.

Melalui proyek ini, dilakukan analisis data untuk mengidentifikasi faktor-faktor yang berkaitan dengan attrition karyawan serta membangun dashboard yang dapat membantu departemen HR dalam memonitor kondisi tersebut.

---

## Permasalahan Bisnis

Beberapa permasalahan bisnis yang ingin dijawab melalui analisis data dalam proyek ini antara lain:

1. Berapa tingkat attrition yang terjadi di perusahaan?
2. Departemen mana yang memiliki tingkat attrition tertinggi?
3. Posisi pekerjaan apa yang memiliki tingkat attrition paling tinggi?
4. Apakah lembur (overtime) mempengaruhi tingkat attrition karyawan?
5. Apakah tingkat kepuasan kerja berkaitan dengan attrition?
6. Apakah pendapatan bulanan mempengaruhi keputusan karyawan untuk keluar?
7. Apakah work-life balance berhubungan dengan attrition?
8. Apakah masa kerja karyawan mempengaruhi kemungkinan mereka meninggalkan perusahaan?

---

## Cakupan Proyek

Proyek ini mencakup beberapa tahapan analisis data sebagai berikut:

1. **Business Understanding**
   Memahami latar belakang bisnis dan permasalahan yang dihadapi perusahaan terkait attrition karyawan.

2. **Data Understanding**
   Mengeksplorasi dataset untuk memahami struktur data, jenis fitur, serta distribusi data karyawan.

3. **Data Preparation**
   Melakukan pembersihan data, penanganan missing value, serta transformasi data yang diperlukan untuk analisis.

4. **Exploratory Data Analysis (EDA)**
   Melakukan analisis eksploratif untuk mengidentifikasi hubungan antara berbagai faktor dengan attrition karyawan.

5. **Modeling**
   Membangun model machine learning menggunakan algoritma **Random Forest** untuk memprediksi kemungkinan attrition karyawan.

6. **Evaluation**
   Mengevaluasi performa model menggunakan metrik seperti accuracy dan classification report.

7. **Business Dashboard**
   Membuat dashboard menggunakan **Metabase** untuk memvisualisasikan faktor-faktor yang berkaitan dengan attrition sehingga mudah dipahami oleh departemen HR.

8. **Prediction Script**
   Menyediakan script Python sederhana (`prediction.py`) yang dapat digunakan untuk memprediksi kemungkinan attrition karyawan menggunakan model yang telah dilatih.

---

## Persiapan

### Sumber Data

Dataset yang digunakan dalam proyek ini dapat diakses melalui tautan berikut:

[Employee Attrition Dataset](https://github.com/dicodingacademy/dicoding_dataset/blob/main/employee/employee_data.csv)

Dataset yang digunakan merupakan dataset karyawan yang berisi berbagai informasi mengenai karakteristik karyawan, seperti:

* usia
* departemen
* posisi pekerjaan
* pendapatan bulanan
* lembur
* kepuasan kerja
* work-life balance
* masa kerja

Dataset ini digunakan untuk menganalisis faktor-faktor yang berkaitan dengan attrition karyawan.

### Setup Environment

1. Clone repository atau download folder submission.

2. Install dependencies menggunakan file requirements.txt

`pip install -r requirements.txt`

3. Jalankan notebook untuk melihat proses analisis data

`jupyter notebook Proyek_Perusahaan_Edutech.ipynb`

4. Menjalankan Metabase Dashboard

Jalankan Metabase menggunakan Docker:

`docker run -d -p 3000:3000 --name metabase metabase/metabase`

Setelah itu buka browser dan akses:

`http://localhost:3000`

5. Menjalankan Dashboard Metabase dengan Database yang Disediakan

Setelah menjalankan Metabase menggunakan Docker, hentikan container jika sudah berjalan:

`docker stop metabase`
`docker rm metabase`

Kemudian jalankan Metabase kembali dengan menggunakan file database yang telah disediakan pada proyek ini:

`docker run -d -p 3000:3000 -v "$(pwd)/metabase.db.mv.db:/metabase.db/metabase.db.mv.db" --name metabase metabase/metabase`

Setelah itu buka browser dan akses:

`http://localhost:3000`

Metabase akan otomatis memuat dashboard yang telah dibuat sebelumnya.

6. Menjalankan Prediksi Model

Untuk menjalankan prediksi menggunakan model yang telah dilatih:

`python prediction.py`

---

## Business Dashboard

Dashboard dibuat menggunakan **Metabase** untuk membantu departemen HR dalam memahami kondisi attrition karyawan secara visual.

Dashboard menampilkan beberapa visualisasi utama, antara lain:

* Average Attrition of Employee
* Based on Job Role
* Based on Department
* Based on Overtime
* Based on Work Life Balance
* Based on Job Satisfaction

Dashboard ini membantu HR dalam mengidentifikasi faktor-faktor yang berkaitan dengan tingginya attrition serta memonitor kondisi karyawan secara lebih mudah.

---

## Conclusion

Berdasarkan hasil analisis data yang dilakukan terhadap dataset karyawan perusahaan Jaya Jaya Maju, ditemukan beberapa faktor yang berkaitan dengan attrition karyawan.

Hasil eksplorasi data menunjukkan bahwa beberapa job role seperti Sales Representative memiliki tingkat attrition yang lebih tinggi dibandingkan posisi lainnya. Selain itu, karyawan yang bekerja lembur juga memiliki kemungkinan lebih besar untuk meninggalkan perusahaan.

Faktor lain yang berkaitan dengan attrition adalah work-life balance dan tingkat kepuasan kerja. Karyawan dengan work-life balance yang buruk atau tingkat kepuasan kerja rendah cenderung memiliki risiko attrition yang lebih tinggi.

Model machine learning menggunakan Random Forest berhasil dibangun untuk memprediksi kemungkinan attrition karyawan dengan tingkat akurasi sekitar 84%. Hasil feature importance menunjukkan bahwa faktor seperti MonthlyIncome, OverTime, Age, dan TotalWorkingYears memiliki pengaruh penting dalam memprediksi attrition.

Temuan ini menunjukkan bahwa faktor kompensasi, beban kerja, dan keseimbangan kehidupan kerja merupakan aspek penting yang perlu diperhatikan oleh perusahaan untuk meningkatkan retensi karyawan.

---

## Rekomendasi Action Items

Berdasarkan hasil analisis yang telah dilakukan, beberapa rekomendasi yang dapat dipertimbangkan oleh perusahaan antara lain:

1. Mengevaluasi kebijakan lembur untuk mengurangi beban kerja karyawan.
2. Meninjau kembali sistem kompensasi agar tetap kompetitif dan dapat meningkatkan retensi karyawan.
3. Meningkatkan program employee engagement dan kepuasan kerja karyawan.
4. Mendukung kebijakan work-life balance untuk meningkatkan kesejahteraan karyawan.
5. Memperkuat program onboarding dan pengembangan karir bagi karyawan baru.

Dengan menerapkan langkah-langkah tersebut, perusahaan diharapkan dapat menurunkan tingkat attrition serta meningkatkan kepuasan dan loyalitas karyawan.
