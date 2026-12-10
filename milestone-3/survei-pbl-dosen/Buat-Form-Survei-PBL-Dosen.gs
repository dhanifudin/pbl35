/**
 * Membuat Google Form "Survei Pelaksanaan PBL untuk Dosen" (akhir semester, Milestone 3).
 *
 * Tujuan: bahan bagi manajemen jurusan untuk memeriksa pelaksanaan PBL dari sudut pandang dosen
 * pengampu. Hasil dilaporkan kepada manajemen jurusan hanya dalam bentuk gabungan (agregat).
 *
 * Isi diadopsi dari survei monev dosen sebelumnya (monev/Survei-Monev-PBL-Dosen.md dan
 * monev/Prompt-Claude-Chrome-Form-Dosen.md): kode butir, teks pertanyaan, dan pilihan jawaban sama,
 * sehingga hasilnya sebanding. Penyesuaian hanya judul, batas akhir, dan rujukan "Milestone 2".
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

function maksimalDosen_(n) {
  return FormApp.createCheckboxValidation().setHelpText('Pilih paling banyak ' + n + '.').requireSelectAtMost(n).build();
}

function buatFormSurveiPBLDosen() {
  const form = FormApp.create(JUDUL_FORM_SURVEI_DOSEN);
  form.setDescription(
    'Survei ini bertujuan mengetahui pendapat dosen pengampu tentang pelaksanaan PBL: hal yang sudah baik, hal yang perlu diperbaiki, dan saran untuk semester berikutnya. ' +
    'Hasilnya dipakai manajemen jurusan untuk memeriksa pelaksanaan PBL dari sudut pandang dosen. ' +
    'Pengisian membutuhkan sekitar 8 menit dan diisi satu kali sampai ' + BATAS_AKHIR_SURVEI_DOSEN + '. ' +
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

  // Bagian 2: Opini tentang Pelaksanaan PBL (O1-O12, M1, M2)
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
