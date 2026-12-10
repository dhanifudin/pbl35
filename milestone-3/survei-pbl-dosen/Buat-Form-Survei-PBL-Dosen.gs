/**
 * Membuat Google Form "Survei Pelaksanaan PBL untuk Dosen" (akhir semester, Milestone 3).
 *
 * Tujuan: bahan bagi manajemen jurusan untuk memeriksa pelaksanaan PBL dari sudut pandang dosen
 * pengampu. Hasil dilaporkan kepada manajemen jurusan hanya dalam bentuk gabungan (agregat).
 *
 * Isi diadopsi dari survei monev dosen sebelumnya (monev/Survei-Monev-PBL-Dosen.md dan
 * monev/Prompt-Claude-Chrome-Form-Dosen.md): kode butir, teks pertanyaan, dan pilihan jawaban sama,
 * sehingga hasilnya sebanding. Penyesuaian: judul, batas akhir, rujukan "Milestone 2", dan tambahan bagian pelaksanaan pembelajaran per mata kuliah serta koordinasi dan beban dosen (butir A, B, K).
 *
 * Cara pakai: buka https://script.google.com dengan akun Polinema koordinator, buat proyek baru,
 * tempel berkas ini, jalankan buatFormSurveiPBLDosen, dan beri izin. Tautan form dan tautan edit
 * muncul di Execution log. Lihat README-Survei-PBL-Dosen.md.
 *
 * Nama konstanta dan fungsi berakhiran _DOSEN/Dosen supaya tidak bentrok dengan skrip lain
 * bila ditempel di proyek yang sama.
 */

const BATAS_AKHIR_SURVEI_DOSEN = 'Jumat 25 Desember 2026, pukul 23.59 WIB';
const JUDUL_FORM_SURVEI_DOSEN = 'Survei Pelaksanaan PBL untuk Dosen (Semester Gasal 2026/2027)';

const MK_DOSEN = [
  'TI Sem 3 - Manajemen Proyek', 'TI Sem 3 - Desain dan Pemrograman Web', 'TI Sem 3 - Basis Data Lanjut',
  'TI Sem 3 - Sistem Informasi Manajemen', 'TI Sem 5 - Pemrograman Mobile', 'TI Sem 5 - Pembelajaran Mesin',
  'TI Sem 5 - Penjaminan Mutu Perangkat Lunak', 'SIB Sem 3 - Pemrograman Web', 'SIB Sem 3 - Basis Data Lanjut',
  'SIB Sem 3 - Desain UI/UX', 'SIB Sem 5 - Pemrograman Web Lanjut', 'SIB Sem 5 - Manajemen Proyek Sistem Informasi',
  'SIB Sem 5 - Penjaminan Mutu Perangkat Lunak',
];
const SETUJU_DOSEN = ['1 - Sangat tidak setuju', '2 - Tidak setuju', '3 - Netral', '4 - Setuju', '5 - Sangat setuju', 'Tidak dapat menilai'];

// O1-O12
const O_DOSEN = [
  'Alur PBL dan target setiap milestone jelas bagi saya sebagai dosen pengampu.',
  'SOP dan template laporan membantu mahasiswa dan saya dalam proses bimbingan.',
  'Jadwal dan tenggat milestone realistis.',
  'Waktu yang tersedia bagi saya untuk membimbing mahasiswa memadai.',
  'Materi mata kuliah yang saya ampu mendukung pengerjaan proyek PBL.',
  'Tugas dan penilaian antar-mata kuliah selaras dengan proyek dan tidak tumpang tindih.',
  'Koordinasi dan arahan antar dosen pengampu berjalan konsisten.',
  'Rubrik dan kriteria penilaian PBL jelas dan mudah diterapkan.',
  'Penilaian terhadap kontribusi individu maupun tim dapat dilakukan secara adil.',
  'Saya dapat memberikan umpan balik kepada tim secara tepat waktu.',
  'Umpan balik yang saya berikan membantu tim memperbaiki proyek.',
  'Fasilitas dan sumber daya (perangkat, server, data) memadai.',
];
// L1-L5
const L_DOSEN = [
  'PBL meningkatkan keterampilan teknis mahasiswa.',
  'PBL meningkatkan kemampuan kerja sama dan komunikasi mahasiswa.',
  'PBL membuat mahasiswa lebih siap menghadapi dunia kerja.',
  'Secara keseluruhan saya puas dengan pelaksanaan PBL.',
  'Saya setuju PBL dilanjutkan pada semester berikutnya.',
];
const G1_DOSEN = [
  'Alur dan target milestone jelas', 'SOP dan template laporan membantu', 'Waktu dan model bimbingan',
  'Keselarasan materi kelas dengan proyek', 'Rubrik dan penilaian jelas dan adil', 'Proses umpan balik kepada tim',
  'Kerja sama tim mahasiswa', 'Fasilitas dan sumber daya', 'Keterlibatan mitra atau calon pengguna',
  'Perkembangan keterampilan mahasiswa',
];
const P1_DOSEN = [
  'Kendala teknis mahasiswa (teknologi, kode, bug)', 'Waktu dan beban kerja mahasiswa',
  'Pemahaman materi oleh mahasiswa', 'Koordinasi tim mahasiswa', 'Kontribusi anggota tim tidak seimbang',
  'Kejelasan ketentuan (SOP dan rubrik)', 'Keterbatasan waktu untuk bimbingan atau umpan balik',
  'Keselarasan tugas dan penilaian antar-mata kuliah', 'Fasilitas dan sumber daya (server, data, perangkat)',
  'Mitra atau calon pengguna', 'Penggunaan AI oleh mahasiswa', 'Beban mengampu dan membimbing PBL',
];

// ---- Pelaksanaan pembelajaran per mata kuliah yang diampu (blok diulang sampai 3 kali; tiap dosen mengampu maks. 3 mata kuliah PBL)
const BLOK_MK_DOSEN = 3;
const YA_SEBAGIAN_DOSEN = ['Ya', 'Sebagian', 'Tidak'];
const TUGAS_BENTUK_DOSEN = [
  'Hasil kerja proyek tim PBL', 'Latihan dengan konteks proyek', 'Latihan umum di luar proyek',
  'Tugas individu di luar proyek', 'Kuis atau ujian',
];
const TUGAS_PORSI_DOSEN = ['Tidak dinilai dari proyek', '1-25%', '26-50%', '> 50%'];
const TUGAS_FREKUENSI_DOSEN = ['Satu kali di awal', 'Tiap milestone', 'Tiap minggu', 'Tiap pertemuan'];
const TUGAS_DISUSUN_DOSEN = [
  'Saya susun sendiri', 'Disusun bersama dosen mata kuliah lain', 'Mengikuti panduan koordinator PBL',
  'Disesuaikan dengan proyek tiap tim', 'Sama untuk semua tim',
];
const RUBRIK_DOSEN = [
  'Sebelum semester dimulai', 'Di awal semester', 'Menjelang tiap milestone',
  'Setelah tugas dikumpulkan', 'Tidak ada rubrik tertulis',
];
const WAKTU_KELAS_DOSEN = [
  'Penjelasan materi', 'Praktik atau latihan', 'Konsultasi proyek tim', 'Presentasi dan review',
];
const WAKTU_KELAS_KOLOM_DOSEN = ['Hampir tidak ada', 'Sebagian kecil', 'Sekitar separuh', 'Sebagian besar'];
const METODE_DOSEN = [
  'Kuliah tatap muka', 'Demonstrasi atau live coding', 'Studi kasus', 'Diskusi kelompok', 'Konsultasi per tim',
  'Materi dipelajari mahasiswa sebelum kelas', 'Proyek dikerjakan di kelas',
];
const KAITAN_PROYEK_DOSEN = [
  'Materi diberikan sebelum tim membutuhkannya untuk milestone.',
  'Contoh dan latihan memakai konteks proyek tim.',
  'Urutan materi disesuaikan dengan jadwal milestone.',
];
const KONSULTASI_JUMLAH_DOSEN = ['0 kali', '1-2 kali', '3-5 kali', 'Lebih dari 5 kali'];
const KONSULTASI_BENTUK_DOSEN = [
  'Terjadwal, tatap muka', 'Sesuai permintaan tim', 'Daring atau lewat pesan', 'Review tiap milestone',
];
const UMPAN_BALIK_DOSEN = ['Paling lama 1 minggu', '1-2 minggu', 'Lebih dari 2 minggu', 'Hanya saat milestone'];
const KEBIJAKAN_AI_DOSEN = ['Dilarang', 'Boleh dengan pernyataan penggunaan', 'Dibebaskan', 'Belum ada kebijakan'];
const KOORDINASI_DOSEN = [
  'Dosen mata kuliah lain mengetahui progres proyek tim.',
  'Arahan dosen antar mata kuliah konsisten satu sama lain.',
  'Tenggat tugas antar mata kuliah dikoordinasikan.',
  'Tim tahu harus menghubungi dosen siapa ketika ada kendala proyek.',
];
const SERING_DOSEN = ['1 - Tidak pernah', '2 - Jarang', '3 - Kadang-kadang', '4 - Sering', '5 - Selalu'];
const KOORDINASI_FREKUENSI_DOSEN = [
  'Tenggat tugas antar mata kuliah bertabrakan.',
  'Kendala tim baru diketahui dosen saat review milestone.',
];
const WAKTU_PERSIAPAN_DOSEN = ['Kurang dari 1 jam', '1-3 jam', '4-6 jam', 'Lebih dari 6 jam'];
const BENTUK_KOORDINASI_DOSEN = ['Rapat koordinasi', 'Grup WhatsApp', 'Dokumen bersama', 'Tidak ada koordinasi khusus'];

/** Satu blok pertanyaan untuk satu mata kuliah yang diampu. Mengembalikan {halaman, lanjut}. */
function tambahBlokMkDosen_(form, k) {
  const hal = form.addPageBreakItem().setTitle('Mata Kuliah yang Diampu ' + k + ' dari ' + BLOK_MK_DOSEN)
    .setHelpText('Jawab untuk satu mata kuliah PBL yang Bapak/Ibu ampu: cara memberi tugas dan cara mengajar.');
  form.addListItem().setTitle('Mata kuliah (' + k + ')').setChoiceValues(MK_DOSEN).setRequired(true);

  // Pemberian tugas
  form.addCheckboxItem().setTitle('Bentuk tugas utama pada mata kuliah ini (maksimal 2) (' + k + ')')
    .setChoiceValues(TUGAS_BENTUK_DOSEN).showOtherOption(true).setRequired(true).setValidation(maksimalDosen_(2));
  form.addMultipleChoiceItem().setTitle('Tugas mata kuliah ini merupakan bagian dari proyek tim, bukan tugas tambahan. (' + k + ')')
    .setChoiceValues(YA_SEBAGIAN_DOSEN).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Porsi nilai mata kuliah ini yang berasal dari proyek PBL (' + k + ')')
    .setChoiceValues(TUGAS_PORSI_DOSEN).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Seberapa sering tugas diberikan? (' + k + ')')
    .setChoiceValues(TUGAS_FREKUENSI_DOSEN).showOtherOption(true).setRequired(true);
  form.addCheckboxItem().setTitle('Bagaimana tugas disusun? (' + k + ')')
    .setChoiceValues(TUGAS_DISUSUN_DOSEN).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Kapan rubrik atau kriteria penilaian disampaikan kepada mahasiswa? (' + k + ')')
    .setChoiceValues(RUBRIK_DOSEN).setRequired(true);

  // Cara mengajar
  form.addGridItem().setTitle('Bagaimana waktu kelas dipakai? (' + k + ')')
    .setRows(WAKTU_KELAS_DOSEN).setColumns(WAKTU_KELAS_KOLOM_DOSEN).setRequired(true);
  form.addCheckboxItem().setTitle('Metode mengajar utama (maksimal 3) (' + k + ')')
    .setChoiceValues(METODE_DOSEN).showOtherOption(true).setRequired(true).setValidation(maksimalDosen_(3));
  form.addGridItem().setTitle('Kaitan materi dengan proyek (' + k + ')')
    .setRows(KAITAN_PROYEK_DOSEN).setColumns(YA_SEBAGIAN_DOSEN).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Sejak awal semester, berapa kali Bapak/Ibu berkonsultasi dengan tiap tim di luar jam kuliah? (' + k + ')')
    .setChoiceValues(KONSULTASI_JUMLAH_DOSEN).setRequired(true);
  form.addCheckboxItem().setTitle('Bentuk konsultasi dengan tim (' + k + ')')
    .setChoiceValues(KONSULTASI_BENTUK_DOSEN).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Berapa lama umpan balik atas tugas atau milestone biasanya diberikan? (' + k + ')')
    .setChoiceValues(UMPAN_BALIK_DOSEN).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Kebijakan penggunaan AI pada tugas mata kuliah ini (' + k + ')')
    .setChoiceValues(KEBIJAKAN_AI_DOSEN).setRequired(true);
  form.addParagraphTextItem().setTitle('Apa kendala terbesar saat mengajar mata kuliah ini dalam PBL? (' + k + ')')
    .setHelpText('Jangan menulis nama orang. Contoh: Materi sering terlambat dibanding kebutuhan milestone; tim lebih mengutamakan tugas mata kuliah lain.')
    .setRequired(true);

  let lanjut = null;
  if (k < BLOK_MK_DOSEN) {
    lanjut = form.addMultipleChoiceItem().setTitle('Apakah Bapak/Ibu mengampu mata kuliah PBL lain yang ingin dijawab? (' + k + ')')
      .setRequired(true);
  }
  return { halaman: hal, lanjut: lanjut };
}

function maksimalDosen_(n) {
  return FormApp.createCheckboxValidation().setHelpText('Pilih paling banyak ' + n + '.').requireSelectAtMost(n).build();
}

function buatFormSurveiPBLDosen() {
  const form = FormApp.create(JUDUL_FORM_SURVEI_DOSEN);
  form.setDescription(
    'Survei ini bertujuan mengetahui pendapat dosen pengampu tentang pelaksanaan PBL: hal yang sudah baik, hal yang perlu diperbaiki, dan saran untuk semester berikutnya. ' +
    'Hasilnya dipakai manajemen jurusan untuk memeriksa pelaksanaan PBL dari sudut pandang dosen. ' +
    'Pengisian membutuhkan sekitar 15 sampai 18 menit (bagian per mata kuliah diisi untuk tiap mata kuliah PBL yang diampu, maksimal tiga) dan diisi satu kali sampai ' + BATAS_AKHIR_SURVEI_DOSEN + '. ' +
    'Bagi dosen yang mengampu lebih dari satu kelas, jawablah berdasarkan gambaran umum seluruh kelas yang diampu.\n\n' +
    'Privasi. Data yang terkumpul akan disimpan dalam bentuk anonim dan data individu tidak akan ditampilkan kepada siapa pun. ' +
    'Alamat email hanya dipakai untuk memastikan satu dosen mengisi satu kali, lalu dipisahkan dari jawaban sebelum analisis. ' +
    'Hasil dilaporkan kepada manajemen jurusan hanya dalam bentuk gabungan (agregat), sehingga jawaban satu orang tidak dapat dikenali.'
  );
  form.setCollectEmail(true);
  form.setLimitOneResponsePerUser(true);   // butuh login akun Google
  form.setAllowResponseEdits(false);
  form.setShowLinkToRespondAgain(false);
  form.setProgressBar(true);
  form.setConfirmationMessage(
    'Terima kasih telah mengisi survei. Jawaban disimpan secara anonim dan tidak ditampilkan secara individual. ' +
    'Masukan Bapak/Ibu digunakan untuk memperbaiki pelaksanaan PBL untuk semester berikutnya.'
  );
  try { form.setRequireLogin(true); } catch (e) { /* hanya tersedia di akun Workspace */ }

  // Bagian 1: Persetujuan dan Identitas (C0, I2-I6; email dikumpulkan otomatis)
  form.addCheckboxItem().setTitle('Persetujuan').setRequired(true)
    .setChoiceValues(['Saya telah membaca pernyataan privasi dan bersedia mengisi survei ini.']);
  form.addCheckboxItem().setTitle('Program studi yang diampu').setRequired(true)
    .setChoiceValues(['Teknik Informatika (TI)', 'Sistem Informasi Bisnis (SIB)']);
  form.addCheckboxItem().setTitle('Semester yang diampu').setRequired(true).setChoiceValues(['3', '5']);
  form.addCheckboxItem().setTitle('Mata kuliah terintegrasi yang diampu').setRequired(true).setChoiceValues(MK_DOSEN);
  form.addTextItem().setTitle('Kelas yang diampu (contoh: TI-3A, TI-3B)').setRequired(true);
  form.addMultipleChoiceItem().setTitle('Berapa semester Bapak/Ibu telah mengampu PBL sebelum semester ini?').setRequired(true)
    .setChoiceValues(['Belum pernah', '1 semester', '2 semester', '3 semester atau lebih']);

  // Bagian 2: pelaksanaan pembelajaran di mata kuliah yang diampu (maks. 3 blok) lalu koordinasi
  const blok = [];
  for (let k = 1; k <= BLOK_MK_DOSEN; k++) blok.push(tambahBlokMkDosen_(form, k));

  const halKoordinasi = form.addPageBreakItem().setTitle('Koordinasi dan Beban Dosen')
    .setHelpText('Bagian ini sekali saja, berlaku untuk seluruh mata kuliah PBL yang Bapak/Ibu ampu.');
  form.addGridItem().setTitle('Koordinasi antar dosen')
    .setRows(KOORDINASI_DOSEN).setColumns(YA_SEBAGIAN_DOSEN).setRequired(true);
  form.addGridItem().setTitle('Sejak awal semester...')
    .setRows(KOORDINASI_FREKUENSI_DOSEN).setColumns(SERING_DOSEN).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Rata-rata waktu per minggu untuk menyiapkan dan membimbing PBL di luar jam tatap muka')
    .setChoiceValues(WAKTU_PERSIAPAN_DOSEN).setRequired(true);
  form.addCheckboxItem().setTitle('Bentuk koordinasi antar dosen yang berjalan').setChoiceValues(BENTUK_KOORDINASI_DOSEN)
    .showOtherOption(true).setRequired(true);

  // Percabangan: "ada mata kuliah lain?" membuka blok berikutnya, selain itu lanjut ke koordinasi
  blok.forEach(function (b, i) {
    if (!b.lanjut) return;
    b.lanjut.setChoices([
      b.lanjut.createChoice('Ya, ada mata kuliah berikutnya', blok[i + 1].halaman),
      b.lanjut.createChoice('Tidak, hanya mata kuliah ini', halKoordinasi),
    ]);
  });

  // Bagian 3: Opini tentang Pelaksanaan PBL (O1-O12, M1, M2)
  form.addPageBreakItem().setTitle('Opini tentang Pelaksanaan PBL');
  form.addGridItem().setTitle('Seberapa setuju Bapak/Ibu dengan pernyataan berikut?')
    .setRows(O_DOSEN).setColumns(SETUJU_DOSEN).setRequired(true);
  form.addCheckboxItem().setTitle('Mata kuliah mana yang paling membantu pengerjaan proyek? (maksimal 2)')
    .setChoiceValues(MK_DOSEN.concat(['Tidak ada'])).setRequired(true).setValidation(maksimalDosen_(2));
  form.addCheckboxItem().setTitle('Mata kuliah mana yang paling perlu diselaraskan dengan proyek? (maksimal 2)')
    .setChoiceValues(MK_DOSEN.concat(['Tidak ada'])).setRequired(true).setValidation(maksimalDosen_(2));

  // Bagian 3: Opini tentang Manfaat PBL (L1-L5)
  form.addPageBreakItem().setTitle('Opini tentang Manfaat PBL');
  form.addGridItem().setTitle('Seberapa setuju Bapak/Ibu dengan pernyataan berikut?')
    .setRows(L_DOSEN).setColumns(SETUJU_DOSEN).setRequired(true);

  // Bagian 4: Hal yang Baik dan yang Perlu Diperbaiki (G1, P1-P4, G2)
  form.addPageBreakItem().setTitle('Hal yang Baik dan yang Perlu Diperbaiki');
  form.addCheckboxItem().setTitle('Hal apa yang paling baik dari pelaksanaan PBL sejauh ini? (maksimal 3)')
    .setChoiceValues(G1_DOSEN).showOtherOption(true).setRequired(true).setValidation(maksimalDosen_(3));
  form.addCheckboxItem().setTitle('Hal apa yang paling bermasalah dan perlu diperbaiki? (maksimal 3)')
    .setChoiceValues(P1_DOSEN).showOtherOption(true).setRequired(true).setValidation(maksimalDosen_(3));
  form.addMultipleChoiceItem().setTitle('Seberapa besar dampak hal tersebut terhadap kemajuan tim?').setRequired(true)
    .setChoiceValues(['1 - Tidak berdampak', '2 - Kecil', '3 - Sedang', '4 - Besar', '5 - Sangat besar']);
  form.addMultipleChoiceItem().setTitle('Bagaimana beban mengampu dan membimbing PBL dibandingkan dengan beban kerja Bapak/Ibu yang lain?')
    .setRequired(true)
    .setChoiceValues(['1 - Sangat ringan', '2 - Ringan', '3 - Sesuai', '4 - Berat', '5 - Sangat berat']);
  form.addParagraphTextItem().setTitle('Jelaskan hal yang paling bermasalah dan saran perbaikan konkret untuk semester berikutnya.')
    .setHelpText('Jangan menulis nama orang. Contoh: Tenggat laporan dan tugas mata kuliah sering bertabrakan; usulan: kalender milestone bersama yang dibagikan sebelum semester dimulai.')
    .setRequired(true);
  form.addParagraphTextItem().setTitle('Praktik apa yang sudah berjalan baik dan sebaiknya dipertahankan?')
    .setHelpText('Opsional. Contoh: Sesi tinjau proyek 15 menit per tim sangat membantu tim yang tertinggal.');

  Logger.log('Form peserta : ' + form.getPublishedUrl());
  Logger.log('Form edit    : ' + form.getEditUrl());
}
